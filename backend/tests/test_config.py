########################################################################
#                                                                      #
#                     backend/tests/test_config.py                     #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-10-29
Last modified on:  2026-12-24

Tests config/config.toml lists every setting at its default and holds
no secret, and that a weak approver token is refused.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

import tomllib
from typing import Any

# Third-party
import pytest
from kds.logs import get_logger
from kds.settings.toml import flatten, is_secret
from pydantic import SecretStr, ValidationError

# Local
from grounded_qa.config import AppSettings
from support import REPO

########################################################################
#                                                                      #
#                           Global constants                           #
#                                                                      #
########################################################################
log = get_logger(__name__)


########################################################################
#                                                                      #
#                            Settings tests                            #
#                                                                      #
########################################################################
# log.debug("Defines how the repository's settings file is read")
def _file_values() -> dict[str, Any]:
    """Returns config/config.toml as flat field names and values.

    Returns:
        Each setting's field name mapped to the file's value.
    """
    # log.debug("Reads and flattens the file")
    return flatten(tomllib.loads((REPO / "config" / "config.toml").read_text(encoding="utf-8")))


# log.debug("Defines the test that the file matches the code's defaults")
def test_settings_file_lists_every_default() -> None:
    """Every setting but secrets is in the file, at its default."""
    # log.debug("Reads the file")
    values = _file_values()
    # log.debug("Lists every field that is not a secret")
    fields = {n: f for n, f in AppSettings.model_fields.items() if not is_secret(f)}
    # log.debug("Checks the file names each one except the commented endpoint")
    assert set(values) == set(fields) - {"azure_openai_endpoint"}
    # log.debug("Checks each value, once validated, equals the field's default")
    for name, value in values.items():
        # log.debug("Validates the value through the settings and compares")
        assert getattr(AppSettings(**{name: value}), name) == (
            AppSettings.model_fields[name].default
        ), name


# log.debug("Defines the test that the file holds no secret")
def test_settings_file_holds_no_secret() -> None:
    """Secret fields are never set in config.toml."""
    # log.debug("Checks no secret field is in the file")
    assert not [n for n in _file_values() if is_secret(AppSettings.model_fields[n])]


# log.debug("Defines the test that a weak approver token is refused")
def test_short_approver_token_is_refused() -> None:
    """A token under 32 characters fails with how to make one."""
    # log.debug("Expects the validation error")
    with pytest.raises(ValidationError, match="token_urlsafe"):
        # log.debug("Builds settings with a short token")
        AppSettings(approver_token=SecretStr("short"))


# log.debug("Defines the test that neither server listens beyond this machine")
@pytest.mark.parametrize("field", ["api_host", "dashboard_host"])
def test_servers_refuse_to_listen_beyond_this_machine(field: str) -> None:
    """Asking and the dashboard need no sign-in, so both stay local.

    Args:
        field: The host setting under test.
    """
    # log.debug("Names an address every machine on the network can reach")
    values: dict[str, Any] = {field: "0.0.0.0"}  # noqa: S104 - the address the check must refuse
    # log.debug("Expects the validation error")
    with pytest.raises(ValidationError, match="must stay on this machine"):
        # log.debug("Builds the settings")
        AppSettings(**values)
