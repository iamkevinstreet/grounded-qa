########################################################################
#                                                                      #
#                    warehouse/tests/test_build.py                     #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

Tests the whole build on the committed documents, questions and runs:
every seed, model, contract, unit test and data test passes, in a
process of its own as in production, and the mart comes to what the
app's own files for Tableau say, question by question and quote by
quote.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

import csv
import os
import subprocess
import sys
from typing import Final

# Third-party
import pytest
from kds.logs import get_logger

# Local
from pipelines.config import AppSettings
from pipelines.evaluations import load_evaluations
from pipelines.library import load_library
from support import REPO, rows_in, settings_in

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
# log.debug("Sets the folder of the files the app writes for Tableau")
EXPORT: Final = REPO.parent / "data" / "export"


########################################################################
#                                                                      #
#                             Build tests                              #
#                                                                      #
########################################################################
# log.debug("Defines the built warehouse every test here reads")
@pytest.fixture(scope="module")
def built(tmp_path_factory: pytest.TempPathFactory) -> AppSettings:
    """Loads both sources into a warehouse of its own, then builds it.

    Args:
        tmp_path_factory: pytest's maker of temporary folders.

    Returns:
        The built warehouse's settings.
    """
    # log.debug("Makes the warehouse's folder")
    folder = tmp_path_factory.mktemp("build")
    # log.debug("Moves to the repository, whose settings name the files read")
    with pytest.MonkeyPatch.context() as patch:
        # log.debug("Moves there")
        patch.chdir(REPO)
        # log.debug("Builds the settings")
        settings = settings_in(folder)
        # log.debug("Loads the documents and their passages")
        load_library(settings)
        # log.debug("Loads the questions and the runs")
        load_evaluations(settings)
    # log.debug("Points the command at the test's warehouse")
    env = os.environ | {"WAREHOUSE_PATH": str(settings.warehouse_path)}
    # log.debug("Names dbt's command, its output kept in the test's folder")
    command = ["-m", "pipelines", "dbt", "build", "--target-path", str(folder / "target")]
    # log.debug("Builds every seed, model and test, as the DAG does")
    build = subprocess.run(  # noqa: S603
        [sys.executable, *command],
        cwd=REPO,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    # log.debug("Checks the build passed, showing its output when it did not")
    assert build.returncode == 0, build.stdout[-3000:]
    # log.debug("Returns the settings")
    return settings


# log.debug("Defines a file the app writes for Tableau")
def _exported(name: str = "") -> list[dict[str, str]]:
    """Returns the rows of one of the app's CSV files.

    Args:
        name: The file's name, without its folder.

    Returns:
        Each row, by column.
    """
    # log.debug("Opens the file")
    with (EXPORT / name).open(encoding="utf-8", newline="") as file:
        # log.debug("Returns its rows")
        return list(csv.DictReader(file))


# log.debug("Defines the test of every question's ending")
def test_every_question_ends_as_the_app_says_but_where_the_key_changed(built: AppSettings) -> None:
    """The one question scored by a stricter key today ends otherwise.

    Args:
        built: The built warehouse's settings.
    """
    # log.debug("Reads how the app says each question ended")
    app = {(r["run_id"], r["case_id"]): r["outcome"] for r in _exported("questions.csv")}
    # log.debug("Reads how the mart says each ended")
    rows = rows_in(built, "select run_id, case_id, ending from answers.fct_answers")
    # log.debug("Lists the questions the two tell apart, in the runs the app exports")
    differ = {(run, case) for run, case, ending in rows if app.get((run, case), ending) != ending}
    # log.debug("Reads which scores were given before their question's key changed")
    changed = rows_in(
        built,
        "select run_id, case_id from answers.fct_scores"
        " where key_changed_since and published != rebuilt",
    )
    # log.debug("Checks they are the same few, in runs the app exports")
    assert (differ, len(differ)) == (set(changed), 4)


# log.debug("Defines the test of every quote")
def test_every_quote_is_found_and_marked_as_the_app_marks_it(built: AppSettings) -> None:
    """Found word for word, and evidence or not, as the app exports it.

    Args:
        built: The built warehouse's settings.
    """
    # log.debug("Reads what the app says of each quote")
    app = {
        (r["run_id"], r["case_id"], int(r["n"])): (r["quote_found"], r["evidence"])
        for r in _exported("citations.csv")
    }
    # log.debug("Reads what the mart says of each")
    rows = rows_in(
        built,
        "select run_id, case_id, number, quote_in_passage, holds_evidence"
        " from answers.fct_citations",
    )
    # log.debug("Lines the mart up with the runs the app exports")
    mart = {
        (run, case, number): (str(found), str(evidence))
        for run, case, number, found, evidence in rows
        if (run, case, number) in app
    }
    # log.debug("Checks they agree on every quote")
    assert (len(app) > 0, mart) == (True, app)
