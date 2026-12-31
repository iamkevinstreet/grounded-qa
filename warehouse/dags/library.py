########################################################################
#                                                                      #
#                      warehouse/dags/library.py                       #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

Loads every approved fact sheet and made-up sample each day, its text
checked against its SHA-256, with every passage the service cuts from
them, and updates the raw_library asset, which starts the warehouse
build.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

# Third-party
from airflow.sdk import DAG
from kds.logs import get_logger

# Local
from defaults import DAG_DEFAULTS, RAW_LIBRARY, pipelines_task

########################################################################
#                                                                      #
#                           Global constants                           #
#                                                                      #
########################################################################
log = get_logger(__name__)

########################################################################
#                                                                      #
#                                 DAG                                  #
#                                                                      #
########################################################################
# log.debug("Defines the daily load")
with DAG(
    dag_id="load_library",
    schedule="7 6 * * *",
    tags=["qa", "load"],
    doc_md=__doc__,
    **DAG_DEFAULTS,
):
    # log.debug("Runs the load, updating its raw schema's asset")
    pipelines_task("load_documents", "load library", outlets=[RAW_LIBRARY])
