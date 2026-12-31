########################################################################
#                                                                      #
#                  warehouse/pipelines/evaluations.py                  #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

The dlt source for the evaluations: the questions with their answer key
(pipelines/questions.py), and every saved run of them
(pipelines/runs.py).

The questions are written whole each time, since the file holds the
answer key as it stands. A saved run never changes, so its rows merge on
their keys: loading the same files again changes nothing, and a new run
adds its own.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

from datetime import UTC, datetime
from typing import Final

# Third-party
import dlt
from dlt.extract.resource import DltResource
from kds.args import required
from kds.logs import get_logger, log_event
from kds.pipelines import load
from pydantic import BaseModel

# Local
from pipelines.config import AppSettings
from pipelines.questions import question_rows
from pipelines.rows import (
    AnswerRow,
    CitationRow,
    EvidenceRow,
    FigureRow,
    PhraseRow,
    QuestionRow,
    RunRow,
    ScoreRow,
    SearchRow,
    ShownRow,
    TagRow,
)
from pipelines.runs import run_rows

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
# log.debug("Sets the pipeline's name, which names its state under data/generated/dlt")
PIPELINE: Final = "evaluations"
# log.debug("Names each table of the answer key, its row model and its key")
QUESTIONS: Final[dict[str, tuple[type[BaseModel], tuple[str, ...]]]] = {
    "questions": (QuestionRow, ("case_id",)),
    "question_tags": (TagRow, ("case_id", "position")),
    "question_phrases": (PhraseRow, ("case_id", "fact", "position")),
    "question_evidence": (EvidenceRow, ("case_id", "part", "position")),
}
# log.debug("Names each table of the saved runs, its row model and its key")
RUNS: Final[dict[str, tuple[type[BaseModel], tuple[str, ...]]]] = {
    "runs": (RunRow, ("run_id",)),
    "run_figures": (FigureRow, ("run_id", "metric")),
    "answers": (AnswerRow, ("run_id", "case_id")),
    "scores": (ScoreRow, ("run_id", "case_id", "metric")),
    "shown_passages": (ShownRow, ("run_id", "case_id", "rank")),
    "citations": (CitationRow, ("run_id", "case_id", "number")),
    "searches": (SearchRow, ("run_id", "mode", "case_id", "measure")),
}


########################################################################
#                                                                      #
#                           The evaluations                            #
#                                                                      #
########################################################################
# log.debug("Defines the dlt source")
@dlt.source(name="evaluations", max_table_nesting=0)
def evaluations(
    settings: AppSettings | None = None, *, loaded_at: datetime | None = None
) -> list[DltResource]:
    """Returns the answer key's four tables and the runs' seven.

    Args:
        settings: The file of questions, the app's settings and the
            folder of saved runs. Required.
        loaded_at: When this load started. Required.

    Returns:
        The resources, one per table.
    """
    # log.debug("Takes the settings, which the caller must give")
    settings = required(settings=settings)
    # log.debug("Takes the load's time, which the caller must give")
    loaded_at = required(loaded_at=loaded_at)
    # log.debug("Reads the questions and their answer key")
    asked = question_rows(settings.evaluations_cases, settings.evaluations_app_config, loaded_at)
    # log.debug("Reads every saved run")
    runs = run_rows(settings.evaluations_results, loaded_at)
    # log.debug("Logs what was read")
    log_event(
        log,
        "evaluations.read",
        questions=len(asked["questions"]),
        runs=len(runs["runs"]),
        answers=len(runs["answers"]),
    )
    # log.debug("Returns the tables, the answer key whole and the runs merged on their keys")
    return [
        *_resources(asked, QUESTIONS),
        *_resources(runs, RUNS, added=True),
    ]


# log.debug("Defines the load of the evaluations")
def load_evaluations(settings: AppSettings | None = None) -> None:
    """Loads the questions and runs, as `load evaluations` runs it.

    Args:
        settings: The files and the warehouse. Required.
    """
    # log.debug("Takes the settings, which the caller must give")
    settings = required(settings=settings)
    # log.debug("Loads the source, stamped with this load's time")
    load(
        settings,
        name=PIPELINE,
        dataset=settings.evaluations_dataset,
        source=evaluations(settings, loaded_at=datetime.now(UTC)),
    )


# log.debug("Defines the resource of each table")
def _resources(
    rows: dict[str, list[BaseModel]] | None = None,
    tables: dict[str, tuple[type[BaseModel], tuple[str, ...]]] | None = None,
    *,
    added: bool = False,
) -> list[DltResource]:
    """Returns a resource per table, under its contract and its key.

    Args:
        rows: Each table's rows. Required.
        tables: Each table's row model and key. Required.
        added: Whether a load adds to the tables, merging on their
            keys; it writes them whole when not.

    Returns:
        The resources.
    """
    # log.debug("Takes the rows, which the caller must give")
    rows = required(rows=rows)
    # log.debug("Takes the tables, which the caller must give")
    tables = required(tables=tables)
    # log.debug("Makes each table's resource")
    return [
        dlt.resource(
            rows[name],
            name=name,
            primary_key=key,
            write_disposition="merge" if added else "replace",
            columns=model,
        )
        for name, (model, key) in tables.items()
    ]
