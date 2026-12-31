########################################################################
#                                                                      #
#                    warehouse/pipelines/config.py                     #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

Every setting this project's loaders, build and DAGs read. The shared
ones (the warehouse, dlt's state, dbt, Databricks and Snowflake) come
from kds.pipelines; each source adds its own here, and
config/config.toml lists them all at their defaults. SETTINGS holds
the settings loaded once at import; functions that take settings still
take them, so tests can pass their own.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Final

# Third-party
from kds.logs import get_logger
from kds.pipelines import PipelineSettings

########################################################################
#                                                                      #
#                           Global constants                           #
#                                                                      #
########################################################################
log = get_logger(__name__)


########################################################################
#                                                                      #
#                               Settings                               #
#                                                                      #
########################################################################
# log.debug("Defines this project's settings, the shared ones and its own")
class AppSettings(PipelineSettings):
    """Every setting the loaders, the build and the DAGs read."""

    # log.debug("Holds the schema the documents and their passages load into")
    library_dataset: str = "raw_library"
    # log.debug("Holds the folder of approved fact sheets")
    library_sources: Path = Path("../data/sources")
    # log.debug("Holds the folder of made-up documents only the evaluation reads")
    library_samples: Path = Path("../data/samples")
    # log.debug("Holds the file of passages the service cuts from both folders")
    library_passages: Path = Path("../data/library/passages.jsonl")

    # log.debug("Holds the schema the questions and the runs load into")
    evaluations_dataset: str = "raw_evaluations"
    # log.debug("Holds the file of questions with what a right answer must hold")
    evaluations_cases: Path = Path("../data/evals/cases.jsonl")
    # log.debug("Holds the folder of saved runs, one JSON file each")
    evaluations_results: Path = Path("../data/evals/results")
    # log.debug("Holds the app's own settings, which list the phrases no answer may repeat")
    evaluations_app_config: Path = Path("../config/config.toml")


# log.debug("Defines how the settings are read")
@lru_cache(maxsize=1)
def get_app_settings() -> AppSettings:
    """Returns the settings, read once per process.

    Returns:
        The settings from config/config.toml, config/.env and the
        environment.
    """
    # log.debug("Reads the settings")
    return AppSettings()


# log.debug("Reads the settings once, for the values modules bind at import")
SETTINGS: Final = get_app_settings()
