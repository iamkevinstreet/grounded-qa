########################################################################
#                                                                      #
#                     warehouse/pipelines/runs.py                      #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

Turns the evaluation's saved files into rows. A run of answers, live or
offline, gives the run, its published figures, and for each question
the answer, its published scores, the passages the model was shown and
the quotes it gave. A run of search alone gives each question's
measures under each way of searching. The files are told apart by
name; the summaries, traces and figures beside them are left alone.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

import json
import re
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Final

# Third-party
from kds.args import required
from kds.logs import get_logger
from pydantic import BaseModel

# Local
from pipelines.config import SETTINGS
from pipelines.rows import (
    AnswerRow,
    CitationRow,
    FigureRow,
    RunRow,
    ScoreRow,
    SearchRow,
    ShownRow,
)

########################################################################
#                                                                      #
#                           Global constants                           #
#                                                                      #
########################################################################
log = get_logger(__name__)
# log.debug("Takes the encoding every file is read in, from the config")
ENCODING: Final = SETTINGS.files_encoding

########################################################################
#                                                                      #
#                           Local constants                            #
#                                                                      #
########################################################################
# log.debug("Matches the name of a saved run: its kind, and when it was saved")
FILE_RE: Final = re.compile(r"^(live|offline|retrieval)(?:-[a-z]+)*-(\d{8}T\d{6}Z)\.json$")
# log.debug("Sets how the time in a file's name is written")
STAMP: Final = "%Y%m%dT%H%M%SZ"
# log.debug("Names the kind of file that holds a run of search alone")
SEARCH: Final = "retrieval"
# log.debug("Names the key of a file that holds each question's results")
RESULTS: Final = "results"
# log.debug("Names the key of a question's results that holds what the service returned")
OUTPUT: Final = "output"
# log.debug("Names the way passages were searched for")
MODE: Final = "mode"
# log.debug("Names the key of a question's results that holds its scores, and their table")
SCORES: Final = "scores"
# log.debug("Names the key of an answer that holds its citations, and their table")
CITATIONS: Final = "citations"
# log.debug("Names the question of an answer")
CASE_ID: Final = "case_id"
# log.debug("Names the question of a run of search alone")
ID: Final = "id"
# log.debug("Lists the tables the files fill")
TABLES: Final = (
    "runs",
    "run_figures",
    "answers",
    SCORES,
    "shown_passages",
    CITATIONS,
    "searches",
)


########################################################################
#                                                                      #
#                            The saved runs                            #
#                                                                      #
########################################################################
# log.debug("Defines the rows of every saved run")
def run_rows(
    folder: Path | None = None, loaded_at: datetime | None = None
) -> dict[str, list[BaseModel]]:
    """Returns the rows of the seven tables the saved runs fill.

    Args:
        folder: The folder of saved runs. Required.
        loaded_at: When this load started. Required.

    Returns:
        The rows, by table, in the order of the files' names.
    """
    # log.debug("Takes the folder, which the caller must give")
    folder = required(folder=folder)
    # log.debug("Takes the load's time, which the caller must give")
    loaded_at = required(loaded_at=loaded_at)
    # log.debug("Starts each table empty")
    tables: dict[str, list[BaseModel]] = {name: [] for name in TABLES}
    # log.debug("Walks the folder's files in name order")
    for path in sorted(folder.iterdir()):
        # log.debug("Reads the file's name")
        named = FILE_RE.match(path.name)
        # log.debug("Leaves a file that is no saved run alone")
        if named is None:
            # log.debug("Goes on to the next file")
            continue
        # log.debug("Names the run and the load in each of its rows")
        head = {"run_id": path.stem, "loaded_at": loaded_at}
        # log.debug("Parses the file")
        saved = json.loads(path.read_text(encoding=ENCODING))
        # log.debug("Picks the reader by the kind of run")
        if named[1] == SEARCH:
            # log.debug("Adds the measures of search alone")
            tables["searches"] += _searches(head, saved, _saved_at(named[2]))
        else:
            # log.debug("Adds the run and everything under it")
            for name, row in _answers(head, saved):
                # log.debug("Adds the row to its table")
                tables[name].append(row)
    # log.debug("Returns the tables")
    return tables


# log.debug("Defines the time in a file's name")
def _saved_at(stamp: str | None = None) -> datetime:
    """Returns the time a file's name gives.

    Args:
        stamp: The time as the name has it. Required.

    Returns:
        The time, in UTC.
    """
    # log.debug("Takes the stamp, which the caller must give")
    stamp = required(stamp=stamp)
    # log.debug("Reads it as UTC")
    return datetime.strptime(stamp, STAMP).replace(tzinfo=UTC)


# log.debug("Defines the rows of a run of answers")
def _answers(
    head: dict[str, Any] | None = None, saved: dict[str, Any] | None = None
) -> Iterator[tuple[str, BaseModel]]:
    """Yields every row of a run of answers, with its table's name.

    Args:
        head: The columns every row of the run shares. Required.
        saved: The run's file, parsed. Required.

    Yields:
        The run, its published figures, then each question's rows.
    """
    # log.debug("Takes the shared columns, which the caller must give")
    head = required(head=head)
    # log.debug("Takes the file, which the caller must give")
    saved = required(saved=saved)
    # log.debug("Takes how passages were found from the first answer")
    mode = next(c[OUTPUT][MODE] for c in saved[RESULTS] if c[OUTPUT])
    # log.debug("Yields the run")
    yield (
        "runs",
        RunRow(
            **head,
            mode=mode,
            **{name: saved[name] for name in RunRow.model_fields if name not in {*head, MODE}},
        ),
    )
    # log.debug("Yields each figure the run published")
    for metric, value in saved["summary"].items():
        # log.debug("Yields it")
        yield "run_figures", FigureRow(**head, metric=metric, value=value)
    # log.debug("Walks the questions")
    for case in saved[RESULTS]:
        # log.debug("Yields the question's rows")
        yield from _case(head | {CASE_ID: case[CASE_ID]}, case)


# log.debug("Defines the rows of one question of a run")
def _case(
    head: dict[str, Any] | None = None, case: dict[str, Any] | None = None
) -> Iterator[tuple[str, BaseModel]]:
    """Yields the answer to a question and everything under it.

    Args:
        head: The columns every row of the question shares. Required.
        case: The question's results, from the run's file. Required.

    Yields:
        The answer, its scores, the passages shown and its citations.
    """
    # log.debug("Takes the shared columns, which the caller must give")
    head = required(head=head)
    # log.debug("Takes the results, which the caller must give")
    case = required(case=case)
    # log.debug("Takes what the service returned, nothing when the question failed")
    output = case[OUTPUT] or {}
    # log.debug("Yields the answer")
    yield (
        "answers",
        AnswerRow(
            **head,
            **{name: case[name] for name in ("ok", "error", "latency_ms", "cost_usd", "calls")},
            service_outcome=output.get("outcome"),
            answer=output.get("answer"),
            dropped=output.get("dropped"),
        ),
    )
    # log.debug("Yields each score the run published")
    for metric, value in case[SCORES].items():
        # log.debug("Yields it")
        yield SCORES, ScoreRow(**head, metric=metric, value=value)
    # log.debug("Yields each passage the model was shown, by its rank")
    for rank, found in enumerate(output.get("retrieved", []), start=1):
        # log.debug("Yields it")
        yield "shown_passages", ShownRow(**head, rank=rank, **found)
    # log.debug("Yields each quote the answer gave")
    for cited in output.get(CITATIONS, []):
        # log.debug("Yields it, with the passage as the run saved it")
        yield (
            CITATIONS,
            CitationRow(
                **head,
                number=cited["n"],
                **{name: cited[name] for name in ("passage_id", "doc_id", "quote", "passage")},
            ),
        )


# log.debug("Defines the rows of a run of search alone")
def _searches(
    head: dict[str, Any] | None = None,
    saved: dict[str, Any] | None = None,
    saved_at: datetime | None = None,
) -> list[BaseModel]:
    """Returns every measure of every question, by way of searching.

    Args:
        head: The columns every row of the run shares. Required.
        saved: The run's file, parsed. Required.
        saved_at: When the run was saved. Required.

    Returns:
        A row per way of searching, question and measure.
    """
    # log.debug("Takes the shared columns, which the caller must give")
    head = required(head=head)
    # log.debug("Takes the file, which the caller must give")
    saved = required(saved=saved)
    # log.debug("Takes the time, which the caller must give")
    saved_at = required(saved_at=saved_at)
    # log.debug("Makes a row of each measure")
    return [
        SearchRow(
            **head, saved_at=saved_at, mode=mode, case_id=case[ID], measure=name, value=value
        )
        for mode, cases in saved[RESULTS].items()
        for case in cases
        for name, value in case.items()
        if name not in {ID, "tags"}
    ]
