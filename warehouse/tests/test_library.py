########################################################################
#                                                                      #
#                   warehouse/tests/test_library.py                    #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

Tests the library's loader on the committed documents and passages:
every document's text is the one its SHA-256 was taken from, a changed
or unlabelled one fails the load by name, and a load leaves the tables
as the files are.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import Final

# Third-party
import pytest
from kds.logs import get_logger

# Local
from pipelines.config import AppSettings
from pipelines.library import load_library, read_document, read_documents, read_passages
from support import rows_in, settings_in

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
# log.debug("Sets the query that counts a table's rows")
COUNT: Final = "select count(*) from raw_library.{}"


########################################################################
#                                                                      #
#                         Library loader tests                         #
#                                                                      #
########################################################################
# log.debug("Defines the test that every committed document is read")
def test_every_committed_document_is_the_one_its_hash_was_taken_from() -> None:
    """The fact sheets and the samples all load, each told apart."""
    # log.debug("Reads the folders the settings name")
    settings = AppSettings()
    # log.debug("Reads the approved fact sheets")
    sheets = read_documents(settings.library_sources, AT)
    # log.debug("Reads the made-up samples")
    samples = read_documents(settings.library_samples, AT, sample=True)
    # log.debug("Checks how many there are, and that each knows what it is")
    assert (
        len(sheets),
        len(samples),
        {d.sample for d in sheets},
        {d.sample for d in samples},
    ) == (
        22,
        2,
        {False},
        {True},
    )


# log.debug("Defines the test that a changed document fails")
def test_a_document_whose_text_was_changed_fails_by_name(tmp_path: Path) -> None:
    """One word more in a fact sheet stops the load.

    Args:
        tmp_path: A temporary folder pytest makes for this test.
    """
    # log.debug("Takes a committed fact sheet")
    text = (AppSettings().library_sources / "dol-whd-fs28.md").read_text(encoding="utf-8")
    # log.debug("Names a copy")
    copy = tmp_path / "dol-whd-fs28.md"
    # log.debug("Writes it with a word added")
    copy.write_text(text + " more", encoding="utf-8")
    # log.debug("Checks the read fails, naming the file")
    with pytest.raises(ValueError, match=r"dol-whd-fs28\.md: its text does not match its SHA-256"):
        # log.debug("Reads it")
        read_document(copy, AT)


# log.debug("Defines the test that a document without its provenance fails")
def test_a_document_without_its_provenance_fails_naming_what_it_lacks(tmp_path: Path) -> None:
    """A title alone says nothing of where a text is from.

    Args:
        tmp_path: A temporary folder pytest makes for this test.
    """
    # log.debug("Names a document")
    path = tmp_path / "note.md"
    # log.debug("Writes it with a title and nothing else")
    path.write_text("---\ntitle: A note\n---\n\nText.\n", encoding="utf-8")
    # log.debug("Checks the read fails, naming the keys")
    with pytest.raises(ValueError, match=r"note\.md: its front matter lacks publisher, source"):
        # log.debug("Reads it")
        read_document(path, AT)


# log.debug("Defines the test that each passage is a document's")
def test_every_passage_is_cut_from_a_document_of_the_library() -> None:
    """The one document without a passage is the one held back."""
    # log.debug("Reads the settings")
    settings = AppSettings()
    # log.debug("Lists every document")
    documents = {
        d.doc_id
        for folder in (settings.library_sources, settings.library_samples)
        for d in read_documents(folder, AT)
    }
    # log.debug("Lists the documents the passages are from")
    cut = {p.doc_id for p in read_passages(settings.library_passages, AT)}
    # log.debug("Checks none is from elsewhere, and that one document has none")
    assert (cut - documents, documents - cut) == (set(), {"synthetic-salaried-overtime-note"})


# log.debug("Defines the test that a load leaves the tables as the files are")
def test_a_passage_that_is_no_longer_cut_is_no_longer_there(tmp_path: Path) -> None:
    """Both tables are written whole, so a second load can be smaller.

    Args:
        tmp_path: A temporary folder pytest makes for this test.
    """
    # log.debug("Builds settings that keep the warehouse in the test's folder")
    settings = settings_in(tmp_path)
    # log.debug("Loads the library")
    load_library(settings)
    # log.debug("Counts both tables")
    first = [rows_in(settings, COUNT.format(t)) for t in ("documents", "passages")]
    # log.debug("Reads the passages' lines")
    lines = settings.library_passages.read_text(encoding="utf-8").splitlines(keepends=True)
    # log.debug("Names a shorter file")
    shorter = tmp_path / "passages.jsonl"
    # log.debug("Writes all but the last passage to it")
    shorter.write_text("".join(lines[:-1]), encoding="utf-8")
    # log.debug("Loads again from the shorter file")
    load_library(settings.model_copy(update={"library_passages": shorter}))
    # log.debug("Counts the passages again")
    second = rows_in(settings, COUNT.format("passages"))
    # log.debug("Checks the counts are the files' own")
    assert (first, second) == ([[(24,)], [(len(lines),)]], [(len(lines) - 1,)])
