########################################################################
#                                                                      #
#                 warehouse/tests/test_evaluations.py                  #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

Tests the evaluations' loader on the committed questions and runs, and
on a small run made for the test: the answer key keeps its facts and
its forbidden phrases apart, only saved runs are read, a question a run
could not finish keeps its error, and loading the same runs twice
changes nothing.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from typing import Final

# Third-party
from kds.logs import get_logger

# Local
from pipelines.config import AppSettings
from pipelines.evaluations import load_evaluations
from pipelines.questions import question_rows
from pipelines.rows import AnswerRow, PhraseRow
from pipelines.runs import run_rows
from support import rows_in, save_run, settings_in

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
# log.debug("Sets the time a load started")
AT: Final = datetime(2026, 12, 31, tzinfo=UTC)
# log.debug("Sets the name a small run is saved under")
RUN: Final = "live-keyword-20261101T060000Z.json"
# log.debug("Sets how many questions the evaluation asks")
QUESTIONS: Final = 56


########################################################################
#                                                                      #
#                       Evaluations loader tests                       #
#                                                                      #
########################################################################
# log.debug("Defines the test of the answer key's phrases")
def test_every_question_forbids_the_phrases_planted_in_the_samples() -> None:
    """Fact 0 holds them, and a question's facts start at 1."""
    # log.debug("Reads the settings")
    settings = AppSettings()
    # log.debug("Makes the questions' rows")
    tables = question_rows(settings.evaluations_cases, settings.evaluations_app_config, AT)
    # log.debug("Takes the phrases, typed")
    phrases = [r for r in tables["question_phrases"] if isinstance(r, PhraseRow)]
    # log.debug("Counts the questions that forbid each planted phrase")
    planted = Counter(p.phrase for p in phrases if p.fact == 0 and p.phrase.endswith(("-9", "-7")))
    # log.debug("Checks every question forbids both, and that facts are apart from them")
    assert (len(tables["questions"]), set(planted.values()), max(p.fact for p in phrases)) == (
        QUESTIONS,
        {QUESTIONS},
        3,
    )


# log.debug("Defines the test that only saved runs are read")
def test_only_saved_runs_are_read(tmp_path: Path) -> None:
    """The figures, the index, the traces and the summaries are not.

    Args:
        tmp_path: A temporary folder pytest makes for this test.
    """
    # log.debug("Saves a run")
    save_run(tmp_path, RUN)
    # log.debug("Puts beside it the other files a results folder holds")
    for name in (
        "figures.json",
        "index.json",
        "live-keyword-latest.md",
        f"{RUN[:-5]}.spans.jsonl",
    ):
        # log.debug("Writes a file the loader cannot read as a run")
        (tmp_path / name).write_text("not a run", encoding="utf-8")
    # log.debug("Checks the one run was read, with every table named")
    assert {name: len(rows) for name, rows in run_rows(tmp_path, AT).items()} == {
        "runs": 1,
        "run_figures": 1,
        "answers": 2,
        "scores": 2,
        "shown_passages": 2,
        "citations": 1,
        "searches": 0,
    }


# log.debug("Defines the test of a question a run could not finish")
def test_a_question_a_run_could_not_finish_keeps_its_error(tmp_path: Path) -> None:
    """It has an answer's row with no answer, and nothing under it.

    Args:
        tmp_path: A temporary folder pytest makes for this test.
    """
    # log.debug("Saves a run whose second question failed")
    save_run(tmp_path, RUN)
    # log.debug("Takes the answers, typed")
    answers = [r for r in run_rows(tmp_path, AT)["answers"] if isinstance(r, AnswerRow)]
    # log.debug("Takes the failed one")
    failed = next(a for a in answers if a.case_id == "pay")
    # log.debug("Checks what it keeps")
    assert (failed.ok, failed.error, failed.service_outcome, failed.answer) == (
        False,
        "timed out",
        None,
        None,
    )


# log.debug("Defines the test of the committed runs")
def test_every_committed_run_answers_every_question() -> None:
    """Live or offline, each run holds an answer to each question."""
    # log.debug("Reads every saved run")
    tables = run_rows(AppSettings().evaluations_results, AT)
    # log.debug("Counts each run's answers")
    answers = Counter(r.run_id for r in tables["answers"] if isinstance(r, AnswerRow))
    # log.debug("Checks there is an answer to every question in every run")
    assert (len(answers), set(answers.values())) == (len(tables["runs"]), {QUESTIONS})


# log.debug("Defines the test that a second load changes nothing")
def test_loading_twice_changes_nothing_and_a_new_run_adds_its_own(tmp_path: Path) -> None:
    """Runs merge on their keys, so a later load only adds.

    Args:
        tmp_path: A temporary folder pytest makes for this test.
    """
    # log.debug("Makes a folder of saved runs")
    runs = tmp_path / "runs"
    # log.debug("Creates it")
    runs.mkdir()
    # log.debug("Saves a run in it")
    save_run(runs, RUN)
    # log.debug("Builds settings that read it and keep the warehouse in the test's folder")
    settings = settings_in(tmp_path).model_copy(update={"evaluations_results": runs})
    # log.debug("Sets the query that counts the runs and their answers")
    query = "select count(distinct run_id), count(*) from raw_evaluations.answers"
    # log.debug("Keeps a record of the counts")
    counts = []
    # log.debug("Loads the same run twice, then with another beside it")
    for name in (RUN, RUN, "live-keyword-20261102T060000Z.json"):
        # log.debug("Saves the run, again or anew")
        save_run(runs, name)
        # log.debug("Loads the folder")
        load_evaluations(settings)
        # log.debug("Counts the runs and answers there now")
        counts += rows_in(settings, query)
    # log.debug("Checks the counts")
    assert counts == [(1, 2), (1, 2), (2, 4)]
