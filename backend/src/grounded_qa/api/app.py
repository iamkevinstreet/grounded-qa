########################################################################
#                                                                      #
#                  backend/src/grounded_qa/api/app.py                  #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-10-29
Last modified on:  2026-12-24

Builds the HTTP app: startup, request ids, security headers, size
limits, CORS and errors. Every response carries the request id and the
security headers; every request is logged as one JSON line; oversized
bodies are refused before they are read; and errors come back as JSON
with the request id and nothing from inside the service.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

import logging
import re
import time
from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import AbstractAsyncContextManager, asynccontextmanager
from typing import Any, Final, cast

# Third-party
from fastapi import FastAPI, Request, Response, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from kds.args import required
from kds.llm import BudgetExceededError, ModelAdapter, TransientError
from kds.logs import (
    current_request_id,
    flush_spans,
    get_logger,
    log_event,
    new_request_id,
    setup_logging,
    setup_spans,
)
from kds.settings import describe
from mcp.server.mcpserver import MCPServer

# Local
from grounded_qa import __version__
from grounded_qa.api import admin, routes
from grounded_qa.api.state import Services, build_services
from grounded_qa.config import SETTINGS, AppSettings, get_app_settings
from grounded_qa.core.embed import Embedder
from grounded_qa.mcp_server.server import build_server

########################################################################
#                                                                      #
#                           Global constants                           #
#                                                                      #
########################################################################
log = get_logger(__name__)
# log.debug("Takes the API's path prefix from the config")
PREFIX: Final = SETTINGS.api_prefix
# log.debug("Takes the header that carries the request id, from the config")
REQUEST_ID: Final = SETTINGS.api_request_id_header
# log.debug("Takes the milliseconds in a second, from the config")
MS: Final = SETTINGS.time_ms_per_second

########################################################################
#                                                                      #
#                           Local constants                            #
#                                                                      #
########################################################################
# log.debug("Matches a request id a client may supply")
REQUEST_ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
# log.debug("Sets the headers every response carries")
SECURITY_HEADERS = {
    "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'",
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Cache-Control": "no-store",
    "Cross-Origin-Resource-Policy": "same-origin",
}
# log.debug("Sets the room for JSON fields beside a source's text")
BODY_SLACK_BYTES = 16_384
# log.debug("Lists the methods that carry a body, which must declare its length")
BODY_METHODS = frozenset({"POST", "PUT", "PATCH"})
# log.debug("Names the header that declares a body's length")
CONTENT_LENGTH = "content-length"
# log.debug("Names the header of a body sent in chunks, whose size no header can be trusted for")
CHUNKED = "transfer-encoding"
# log.debug("Sets the key error bodies carry their message under")
DETAIL = "detail"
# log.debug("Names the key an operation in the API schema keeps its description under")
DESCRIPTION = "description"
# log.debug("Matches the blank line that opens a doc block's Args, Returns, Raises or Yields")
DOC_SECTIONS_RE = re.compile(r"\n\s*\n(?:Args|Returns|Raises|Yields):\n")
# log.debug("Describes the next step in the middleware chain")
Next = Callable[[Request], Awaitable[Response]]


########################################################################
#                                                                      #
#                               HTTP app                               #
#                                                                      #
########################################################################
# log.debug("Defines the app, whose API schema describes each route by its summary")
class App(FastAPI):
    """FastAPI, describing each route in the schema by its summary.

    FastAPI describes a route in the schema with its handler's whole doc
    block. The Args, Returns and Raises sections there are written for
    readers of the code, not callers of the API, so the schema keeps
    only the summary above them.
    """

    # log.debug("Defines the schema: FastAPI's, each description cut to its summary")
    def openapi(self) -> dict[str, Any]:
        """Returns the API schema, each route described by its summary.

        Returns:
            The schema FastAPI builds, built once, with each operation's
            description cut above its first doc block section.
        """
        # log.debug("Builds the schema, or takes the one already built")
        schema = super().openapi()
        # log.debug("Walks the operations of every path")
        for operations in schema.get("paths", {}).values():
            # log.debug("Walks the path's operations")
            for operation in operations.values():
                # log.debug("Cuts a description above its first section")
                if DESCRIPTION in operation:
                    # log.debug("Keeps the text above the section")
                    operation[DESCRIPTION] = DOC_SECTIONS_RE.split(
                        operation[DESCRIPTION], maxsplit=1
                    )[0]
        # log.debug("Returns the schema")
        return schema


# log.debug("Defines the app factory")
def create_app(
    settings: AppSettings | None = None,
    *,
    adapter: ModelAdapter | None = None,
    embedder: Embedder | None = None,
) -> FastAPI:
    """Builds the app; tests pass settings, an adapter, an embedder.

    Args:
        settings: The settings to run with; the configured ones when
            None.
        adapter: The model adapter; built from the settings when None.
        embedder: The embedding model; built from the settings when
            None and the retrieval mode needs one.

    Returns:
        The app, ready for a server or a test client.
    """
    # log.debug("Uses the given settings or the configured ones")
    config = settings or get_app_settings()
    # log.debug("Sets up JSON logging first, so the MCP SDK adds no console logging of its own")
    setup_logging(config)
    # log.debug("Builds the MCP server, which reads the services once they exist")
    server = build_server(lambda: cast(Services, app.state.services))
    # log.debug("Creates the app, with its schema under the API prefix")
    app = App(
        title="Grounded Q&A",
        version=__version__,
        lifespan=_lifespan(config, adapter, embedder, server),
        docs_url=None,
        redoc_url=None,
        openapi_url=f"{PREFIX}/openapi.json",
    )
    # log.debug("Keeps the settings for the approver check")
    app.state.settings = config
    # log.debug("Refuses requests for any other host name; added first, so it sits innermost")
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=list(config.api_allowed_hosts))
    # log.debug("Allows only the configured browser origins")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=list(config.api_allowed_origins),
        allow_methods=["GET", "POST", "DELETE"],
        allow_headers=["Authorization", "Content-Type", REQUEST_ID],
        expose_headers=[REQUEST_ID],
    )
    # log.debug("Adds the request id, size limit, headers and request log")
    app.middleware("http")(_edge(config.api_max_source_bytes + BODY_SLACK_BYTES))
    # log.debug("Adds the open routes")
    app.include_router(routes.router)
    # log.debug("Adds the approver routes")
    app.include_router(admin.router)
    # log.debug("Answers 503 when the model cannot be reached or paid for")
    app.add_exception_handler(TransientError, _model_unavailable)
    # log.debug("Treats a spent budget the same way")
    app.add_exception_handler(BudgetExceededError, _model_unavailable)
    # log.debug("Serves the MCP server over Streamable HTTP at its own path")
    app.router.routes.extend(
        server.streamable_http_app(
            streamable_http_path=config.mcp_path, host=config.api_host
        ).routes
    )
    # log.debug("Returns the app")
    return app


# log.debug("Defines the startup and shutdown of the app")
def _lifespan(
    config: AppSettings | None = None,
    adapter: ModelAdapter | None = None,
    embedder: Embedder | None = None,
    server: MCPServer | None = None,
) -> Callable[[FastAPI], AbstractAsyncContextManager[None]]:
    """Returns the app's lifespan: logs, spans, services, MCP sessions.

    Args:
        config: The settings the app runs with. Required.
        adapter: The model adapter; built from the settings when None.
        embedder: The embedding model; built from the settings when
            None and the retrieval mode needs one.
        server: The MCP server, whose sessions run while the app does.
            Required.

    Returns:
        The lifespan, for FastAPI.
    """
    # log.debug("Takes the settings, which the caller must give")
    config = required(config=config)
    # log.debug("Takes the MCP server, which the caller must give")
    server = required(server=server)

    # log.debug("Defines startup: logging, spans, the settings record, the services")
    @asynccontextmanager
    async def lifespan(app: FastAPI | None = None) -> AsyncIterator[None]:
        """Sets up logs and spans, logs the settings, builds services.

        Every setting is logged once, secrets masked. The MCP server's
        sessions run while the app serves requests.

        Args:
            app: The app that is starting. Required.

        Yields:
            Nothing; the app serves requests until it shuts down.
        """
        # log.debug("Takes the app, which the caller must give")
        app = required(app=app)
        # log.debug("Sets up JSON logging")
        setup_logging(config)
        # log.debug("Turns spans on, when they have somewhere to go")
        setup_spans(config, service=config.spans_service, version=__version__)
        # log.debug("Logs the version and every setting, secrets masked")
        log_event(log, "service.start", version=__version__, settings=describe(config))
        # log.debug("Builds the library, model adapter and answerer")
        app.state.services = build_services(config, adapter, embedder)
        # log.debug("Runs the MCP server's sessions while requests are served")
        async with server.session_manager.run():
            # log.debug("Serves requests until shutdown")
            yield
        # log.debug("Sends any spans still waiting")
        flush_spans()

    # log.debug("Returns the lifespan")
    return lifespan


# log.debug("Defines the check of a body's declared size")
def _refusal(request: Request | None = None, max_body: int | None = None) -> Response | None:
    """Refuses a body with no declared length or one over the limit.

    A chunked body could only be measured by reading it, so it is
    refused instead, even beside a Content-Length: the server reads the
    chunks and ignores the length.

    Args:
        request: The request to check. Required.
        max_body: The largest request body accepted, in bytes.
            Required.

    Returns:
        A 411 or 413 answer; None when the body may be read.
    """
    # log.debug("Takes the request, which the caller must give")
    request = required(request=request)
    # log.debug("Takes the body size limit, which the caller must give")
    max_body = required(max_body=max_body)
    # log.debug("Reads the declared body size")
    length = request.headers.get(CONTENT_LENGTH)
    # log.debug("Refuses a body sent in chunks, or one that does not declare its length")
    if CHUNKED in request.headers or (length is None and request.method in BODY_METHODS):
        # log.debug("Answers 411")
        return JSONResponse(
            {DETAIL: "send the body with a Content-Length"}, status.HTTP_411_LENGTH_REQUIRED
        )
    # log.debug("Refuses a body over the limit before reading it")
    if length is not None and (not length.isdigit() or int(length) > max_body):
        # log.debug("Answers 413")
        return JSONResponse({DETAIL: "request body too large"}, status.HTTP_413_CONTENT_TOO_LARGE)
    # log.debug("Lets the request through")
    return None


# log.debug("Defines the middleware every request passes through")
def _edge(max_body: int | None = None) -> Callable[[Request, Next], Awaitable[Response]]:
    """Returns middleware that ids, limits, logs and secures requests.

    Args:
        max_body: The largest request body accepted, in bytes.
            Required.

    Returns:
        The middleware, for app.middleware("http").
    """
    # log.debug("Takes the body size limit, which the caller must give")
    max_body = required(max_body=max_body)

    # log.debug("Defines the middleware itself")
    async def edge(request: Request | None = None, call_next: Next | None = None) -> Response:
        """Runs the request under its id; refuses a body out of bounds.

        Args:
            request: The incoming request. Required.
            call_next: The rest of the app, which answers the request.
                Required.

        Returns:
            The response, with the security headers and the request id.
        """
        # log.debug("Takes the request, which the caller must give")
        request = required(request=request)
        # log.debug("Takes the rest of the app, which the caller must give")
        call_next = required(call_next=call_next)
        # log.debug("Takes the client's request id only if it is well formed")
        given = request.headers.get(REQUEST_ID, "")
        # log.debug("Starts the clock")
        started = time.perf_counter()
        # log.debug("Runs the request under its id")
        with new_request_id(given if REQUEST_ID_RE.fullmatch(given) else None) as request_id:
            # log.debug("Refuses a body whose size is not declared or over the limit")
            refused = _refusal(request, max_body)
            # log.debug("Passes any other request on")
            response = await call_next(request) if refused is None else refused
            # log.debug("Adds the security headers and the request id")
            response.headers.update({**SECURITY_HEADERS, REQUEST_ID: request_id})
            # log.debug("Logs the request as one JSON line")
            log_event(
                log,
                "http.request",
                method=request.method,
                path=request.url.path,
                status=response.status_code,
                ms=int((time.perf_counter() - started) * MS),
            )
        # log.debug("Returns the response")
        return response

    # log.debug("Returns the middleware")
    return edge


# log.debug("Defines the reply when the model is unavailable")
async def _model_unavailable(
    request: Request | None = None, error: Exception | None = None
) -> Response:
    """Returns 503 with the request id; logs only the error's type.

    Args:
        request: The request the error stopped. Required.
        error: The error the model adapter raised. Required.

    Returns:
        The 503 response.
    """
    # log.debug("Takes the request, which the caller must give")
    request = required(request=request)
    # log.debug("Takes the error, which the caller must give")
    error = required(error=error)
    # log.debug("Logs which error it was, without its message")
    log_event(log, "model.unavailable", logging.ERROR, error=type(error).__name__)
    # log.debug("Returns 503 with the request id")
    return JSONResponse(
        {
            DETAIL: "the model is unavailable right now; try again later",
            "request_id": current_request_id(),
        },
        status.HTTP_503_SERVICE_UNAVAILABLE,
    )
