########################################################################
#                                                                      #
#                     backend/tests/test_served.py                     #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-23
Last modified on:  2026-12-23

Tests the check that stops a live run the provider never served: which
runs it stops, which it lets through, which file it reads and what the
command says.

Each test builds its runs from the made-up run in support.py and writes
them under tmp_path.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

# Third-party
import anthropic
import openai
import pytest
from kds.args import required
from kds.evals import RunResult
from kds.logs import get_logger

# Local
from grounded_qa.config import get_app_settings
from grounded_qa.evals.served import PROVIDER_ERRORS, main, problems, unserved
from support import RUN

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
# log.debug("Sets the error a case is saved with when the provider refuses the key")
REFUSED = (
    "AuthenticationError: Error code: 401 - {'type': 'error', 'error': "
    "{'type': 'authentication_error', 'message': 'invalid x-api-key'}}"
)
# log.debug("Sets the error a case is saved with when the provider cannot be reached")
UNREACHED = "APIConnectionError: Connection error."
# log.debug("Sets the error a case is saved with once the run's budget is spent")
OVER_BUDGET = "BudgetExceededError: spent $5.0012 of the $5.00 budget"
# log.debug("Names a results file from before the key ended")
EARLIER = "live-hybrid-20261109T171424Z.json"
# log.debug("Names a results file from after it")
LATER = "live-hybrid-20261222T151002Z.json"


########################################################################
#                                                                      #
#                            Unserved runs                             #
#                                                                      #
########################################################################
# log.debug("Defines a run in which some cases failed")
def _run(errors: dict[int, str] | None = None, uncalled: tuple[int, ...] = ()) -> dict[str, Any]:
    """Returns the made-up run with the given cases failed or uncalled.

    Args:
        errors: The error each failed case raised, by the case's place
            in the run. Required.
        uncalled: The places of cases that ended without a model call,
            as when nothing in the sources matched.

    Returns:
        The run as a results file holds it: a failed case has no
        scores, no output and no model call.
    """
    # log.debug("Takes the errors, which the caller must give")
    errors = required(errors=errors)
    # log.debug("Copies the run")
    run = copy.deepcopy(RUN)
    # log.debug("Fails each case named, as the runner records a failure")
    for place, error in errors.items():
        # log.debug("Leaves the case its id and tags alone")
        run["results"][place] |= {
            "ok": False,
            "scores": {},
            "output": None,
            "error": error,
            "cost_usd": 0.0,
            "calls": 0,
        }
    # log.debug("Takes the model call from each case that made none")
    for place in uncalled:
        # log.debug("Leaves the case ok")
        run["results"][place] |= {"cost_usd": 0.0, "calls": 0}
    # log.debug("Counts the failures")
    run["failures"] = len(errors)
    # log.debug("Returns the run")
    return run


# log.debug("Defines why a made-up run is not published")
def _reason(run: dict[str, Any] | None = None) -> str | None:
    """Returns what the check says of the run, saved as LATER.

    Args:
        run: The run, as a results file holds it. Required.

    Returns:
        The check's line, or None when the run may be published.
    """
    # log.debug("Takes the run, which the caller must give")
    run = required(run=run)
    # log.debug("Returns the check's answer")
    return unserved(RunResult.model_validate(run), LATER)


# log.debug("Defines a results folder holding the runs given")
def _folder(tmp_path: Path | None = None, runs: dict[str, dict[str, Any]] | None = None) -> Path:
    """Writes each run under its file name; returns the folder.

    Args:
        tmp_path: The test's temporary folder. Required.
        runs: Each run, by the name of its results file. Required.

    Returns:
        The results folder.
    """
    # log.debug("Takes the test's folder, which the caller must give")
    tmp_path = required(tmp_path=tmp_path)
    # log.debug("Takes the runs, which the caller must give")
    runs = required(runs=runs)
    # log.debug("Names the results folder")
    results = tmp_path / "results"
    # log.debug("Creates it")
    results.mkdir()
    # log.debug("Writes each run")
    for name, run in runs.items():
        # log.debug("Writes one run")
        (results / name).write_text(json.dumps(run), encoding="utf-8")
    # log.debug("Returns the folder")
    return results


# log.debug("Defines the test of a run whose every case the provider refused")
def test_a_run_the_provider_refused_whole_is_stopped() -> None:
    """Every case 401: one line with the counts, not the message."""
    # log.debug("Refuses all three cases")
    line = _reason(_run({0: REFUSED, 1: REFUSED, 2: REFUSED}))
    # log.debug("Checks the line names the file, the counts, the provider and the error's type")
    assert line == (
        f"{LATER}: 3 of 3 cases failed with an error from anthropic (AuthenticationError first) "
        "and no model call succeeded"
    )


# log.debug("Defines the test of a run saved only by a case that called no model")
def test_a_case_that_called_no_model_does_not_make_a_run_served() -> None:
    """55 of 56 on Dec 22: the case left ok never asked the model."""
    # log.debug("Refuses two cases, and leaves the third ok without a model call")
    line = _reason(_run({0: REFUSED, 1: REFUSED}, uncalled=(2,)))
    # log.debug("Checks the run is stopped, counting the two")
    assert line is not None and "2 of 3 cases failed" in line


# log.debug("Defines the test of an outage")
def test_an_outage_stops_a_run_as_a_refused_key_does() -> None:
    """A dropped connection on every case is a provider's error too."""
    # log.debug("Fails every case to reach the provider")
    line = _reason(_run({0: UNREACHED, 1: UNREACHED, 2: UNREACHED}))
    # log.debug("Checks the run is stopped, naming the error's type")
    assert line is not None and "(APIConnectionError first)" in line


# log.debug("Defines the test that real results still pass")
def test_wrong_answers_and_a_run_served_in_part_pass() -> None:
    """A wrong answer is a result; so is a run with one call served."""
    # log.debug("Checks the made-up run, which refuses one question wrongly")
    assert _reason(_run({})) is None
    # log.debug("Checks a run the provider failed twice and served once")
    assert _reason(_run({0: REFUSED, 1: UNREACHED})) is None


# log.debug("Defines every type of error a library raises for a failed call")
def _family(kind: type[Exception] | None = None) -> set[str]:
    """Returns the names of an error type and all that descend from it.

    Args:
        kind: The error type the others descend from. Required.

    Returns:
        The type's name and the name of every subclass, at any depth.
    """
    # log.debug("Takes the type, which the caller must give")
    kind = required(kind=kind)
    # log.debug("Returns its name with those of its subclasses, and theirs")
    return {kind.__name__}.union(*(_family(sub) for sub in kind.__subclasses__()))


# log.debug("Defines the test that holds the list of errors to the installed libraries")
def test_every_error_the_installed_libraries_raise_for_a_call_is_listed() -> None:
    """An update that adds an error type fails here, not in a run."""
    # log.debug("Checks the list is the two libraries' API errors, and no other")
    assert _family(anthropic.APIError) | _family(openai.APIError) == PROVIDER_ERRORS | {"APIError"}


# log.debug("Defines the test that only a provider's error counts")
def test_failures_that_are_not_the_providers_pass() -> None:
    """A spent budget fails every case, and is not the provider's."""
    # log.debug("Fails every case on the budget")
    assert _reason(_run({0: OVER_BUDGET, 1: OVER_BUDGET, 2: OVER_BUDGET})) is None


# log.debug("Defines the test of which file is read")
def test_the_newest_file_of_each_run_named_is_read(tmp_path: Path) -> None:
    """The latest time wins; another run's files are left alone.

    Args:
        tmp_path: A temporary folder pytest makes for this test.
    """
    # log.debug("Builds a run the provider refused whole")
    refused = _run({0: REFUSED, 1: REFUSED, 2: REFUSED})
    # log.debug("Writes a good run, a later refused one, and a refused run with a longer name")
    results = _folder(
        tmp_path,
        {
            EARLIER: RUN,
            LATER: refused,
            "live-hybrid-rerun-20261223T010000Z.json": refused,
            "live-keyword-20261222T150611Z.json": RUN,
        },
    )
    # log.debug("Checks both runs named")
    lines = problems(results, ["live-keyword", "live-hybrid", "live-semantic"])
    # log.debug("Checks the later hybrid file is the one stopped, and the missing run is said")
    assert (len(lines), lines[0].startswith(f"{LATER}: 3 of 3"), lines[1]) == (
        2,
        True,
        "live-semantic: no results file, so there is nothing to check",
    )


# log.debug("Defines the test of the command")
def test_command_fails_on_an_unserved_run_and_keeps_the_error_to_its_type(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Exit 1 with the reason; exit 0 for a run that was served.

    Args:
        tmp_path: A temporary folder pytest makes for this test.
        monkeypatch: pytest's helper for patching the environment and
            objects.
        capsys: pytest's capture of what the test prints.
    """
    # log.debug("Writes a served keyword run and a hybrid run the provider refused whole")
    results = _folder(
        tmp_path,
        {
            "live-keyword-20261222T150611Z.json": RUN,
            LATER: _run({0: REFUSED, 1: REFUSED, 2: REFUSED}),
        },
    )
    # log.debug("Points [data] results at them")
    monkeypatch.setenv("DATA_RESULTS", str(results))
    # log.debug("Forgets any cached settings, so the command reads these")
    get_app_settings.cache_clear()
    # log.debug("Checks the command passes the served run alone")
    assert main(["live-keyword"]) == 0
    # log.debug("Forgets what that printed")
    capsys.readouterr()
    # log.debug("Checks the command fails when the refused run is named too")
    assert main(["live-keyword", "live-hybrid"]) == 1
    # log.debug("Reads what it printed")
    out = capsys.readouterr().out
    # log.debug("Checks it names the file and says nothing is published, without the message")
    assert (LATER in out, "Nothing is published" in out, "invalid x-api-key" in out) == (
        True,
        True,
        False,
    )
