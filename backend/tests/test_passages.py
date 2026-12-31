########################################################################
#                                                                      #
#                    backend/tests/test_passages.py                    #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

Tests the file of passages the warehouse loads: the committed file is
what the service cuts today, and a passage's line gives its id, its
document and its text unchanged.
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

# Third-party
from kds.logs import get_logger

# Local
from grounded_qa.config import AppSettings
from grounded_qa.core.chunk import split
from grounded_qa.evals.passages import write_passages
from grounded_qa.evals.run import corpus
from support import REPO, make_source

########################################################################
#                                                                      #
#                           Global constants                           #
#                                                                      #
########################################################################
log = get_logger(__name__)


########################################################################
#                                                                      #
#                          Passage file tests                          #
#                                                                      #
########################################################################
# log.debug("Defines the test that the committed file is current")
def test_the_committed_file_is_what_the_service_cuts(tmp_path: Path) -> None:
    """A changed source, sample or limit fails until it is rewritten.

    Args:
        tmp_path: The test's temporary folder.
    """
    # log.debug("Reads the defaults")
    settings = AppSettings()
    # log.debug("Points both folders at the repository's documents")
    here = settings.model_copy(
        update={
            "data_sources": REPO / settings.data_sources,
            "data_samples": REPO / settings.data_samples,
        }
    )
    # log.debug("Cuts and writes every passage to the test's folder")
    write_passages(tmp_path / "passages.jsonl", corpus(here))
    # log.debug("Checks the committed file holds the same bytes; `make library` writes it")
    assert (REPO / settings.data_passages).read_bytes() == (
        tmp_path / "passages.jsonl"
    ).read_bytes()


# log.debug("Defines the test of one passage's line")
def test_a_line_gives_a_passage_its_document_its_place_and_its_text(tmp_path: Path) -> None:
    """The text keeps its line breaks and its typographic marks.

    Args:
        tmp_path: The test's temporary folder.
    """
    # log.debug("Cuts a small source with a typographic apostrophe")
    passages = split(make_source("leave", "## Notice\n\nThe employer\u2019s notice.\n"), 180)
    # log.debug("Writes the file into a folder that does not exist yet")
    path = tmp_path / "library" / "passages.jsonl"
    # log.debug("Writes it")
    write_passages(path, passages)
    # log.debug("Reads it back")
    rows = [json.loads(text) for text in path.read_text(encoding="utf-8").splitlines()]
    # log.debug("Checks the one line")
    assert rows == [
        {
            "passage_id": "leave#1",
            "doc_id": "leave",
            "position": 1,
            "section": "Notice",
            "words": 3,
            "text": "The employer\u2019s notice.",
        }
    ]
