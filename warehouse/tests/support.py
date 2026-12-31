########################################################################
#                                                                      #
#                      warehouse/tests/support.py                      #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

What the tests share: the repository's root, settings that keep a
test's warehouse, dlt's state and its logs in a folder of its own, a
query over a warehouse, and a small run of one question, saved as the
evaluation saves them.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Final

# Third-party
import duckdb
from kds.args import required
from kds.logs import get_logger

# Local
from pipelines.config import AppSettings

########################################################################
#                                                                      #
#                           Global constants                           #
#                                                                      #
########################################################################
log = get_logger(__name__)

########################################################################
#                                                                      #
#                           Local constants                            #
#                                                                      #
########################################################################
# log.debug("Sets the repository's root, where config/ and dbt/ are")
REPO: Final = Path(__file__).resolve().parents[1]
# log.debug("Sets what the service returned for one question, with one quote")
OUTPUT: Final[dict[str, Any]] = {
    "answer": "Up to 12 workweeks [1].",
    "outcome": "answered",
    "mode": "keyword",
    "dropped": 0,
    "retrieved": [
        {"passage_id": "leave#1", "doc_id": "leave", "score": 2.5},
        {"passage_id": "leave#2", "doc_id": "leave", "score": 1.5},
    ],
    "citations": [
        {
            "n": 1,
            "passage_id": "leave#1",
            "doc_id": "leave",
            "quote": "up to 12 workweeks of leave",
            "passage": "Employees may take up to 12 workweeks of leave.",
        }
    ],
}


########################################################################
#                                                                      #
#                             Test helpers                             #
#                                                                      #
########################################################################
# log.debug("Defines settings that keep a test's files in its own folder")
def settings_in(folder: Path | None = None) -> AppSettings:
    """Returns settings with the warehouse, state and logs in folder.

    Args:
        folder: A temporary folder. Required.

    Returns:
        The settings, everything else as configured.
    """
    # log.debug("Takes the folder, which the caller must give")
    folder = required(folder=folder)
    # log.debug("Returns the settings")
    return AppSettings(
        warehouse_path=folder / "warehouse.duckdb",
        warehouse_state=folder / "dlt",
        log_dir=folder / "logs",
    )


# log.debug("Defines a query over a warehouse")
def rows_in(settings: AppSettings | None = None, query: str | None = None) -> list[Any]:
    """Returns the query's rows, the warehouse opened to read only.

    Args:
        settings: The settings that name the warehouse. Required.
        query: The SQL to run. Required.

    Returns:
        Every row.
    """
    # log.debug("Takes the settings, which the caller must give")
    settings = required(settings=settings)
    # log.debug("Takes the query, which the caller must give")
    query = required(query=query)
    # log.debug("Opens the warehouse")
    with duckdb.connect(str(settings.warehouse_path), read_only=True) as db:
        # log.debug("Returns the rows")
        return db.execute(query).fetchall()


# log.debug("Defines a saved run of two questions, one of them failed")
def save_run(folder: Path | None = None, name: str | None = None) -> Path:
    """Writes a run as the evaluation saves one, and returns its file.

    Args:
        folder: The folder of saved runs. Required.
        name: The file's name. Required.

    Returns:
        The file.
    """
    # log.debug("Takes the folder, which the caller must give")
    folder = required(folder=folder)
    # log.debug("Takes the name, which the caller must give")
    name = required(name=name)
    # log.debug("Sets what the two questions share")
    shared = {"tags": ["direct"], "latency_ms": 900, "cost_usd": 0.01, "calls": 1}
    # log.debug("Sets the run, its first question answered and its second failed")
    run = {
        "name": "live-keyword",
        "model": "test-model",
        "provider": "test",
        "started_at": "2026-11-01T06:00:00+00:00",
        "finished_at": "2026-11-01T06:01:00+00:00",
        "prices_as_of": "2026-10-15",
        "cases": 2,
        "failures": 1,
        "summary": {"correct": 1.0},
        "results": [
            shared
            | {
                "case_id": "weeks",
                "ok": True,
                "error": None,
                "scores": {"correct": 1.0, "dropped": 0},
                "output": OUTPUT,
            },
            shared
            | {
                "case_id": "pay",
                "ok": False,
                "error": "timed out",
                "scores": {},
                "output": None,
            },
        ],
    }
    # log.debug("Names the file")
    path = folder / name
    # log.debug("Writes it")
    path.write_text(json.dumps(run), encoding="utf-8")
    # log.debug("Returns it")
    return path
