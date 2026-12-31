########################################################################
#                                                                      #
#                    warehouse/pipelines/library.py                    #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

The dlt source for the library: every approved fact sheet and made-up
sample, read from its Markdown file, and every passage the service cuts
from them, read from the file `make library` writes at the root of the
repository.

A document's text is checked against the SHA-256 in its front matter
before any row is made, as the service checks it, so a fact sheet that
was changed fails the load. Both tables are written whole each time: a
passage that is no longer cut is no longer there.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Final

# Third-party
import dlt
from dlt.extract.resource import DltResource
from kds.args import required
from kds.logs import get_logger, log_event
from kds.pipelines import load

# Local
from pipelines.config import SETTINGS, AppSettings
from pipelines.rows import DocumentRow, PassageRow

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
# log.debug("Sets the pipeline's name, which names its state under data/generated/dlt")
PIPELINE: Final = "library"
# log.debug("Sets what a document's front matter starts with")
OPEN: Final = "---\n"
# log.debug("Sets what stands between the front matter and the text")
CLOSE: Final = "\n---\n\n"
# log.debug("Sets what stands between a key of the front matter and its value")
KEY_SEP: Final = ": "
# log.debug("Names the file in each folder that is no document")
README: Final = "README.md"
# log.debug("Names a document's key in both tables")
DOC_ID: Final = "doc_id"
# log.debug("Names the column that holds when a row was loaded")
LOADED_AT: Final = "loaded_at"
# log.debug("Sets how both tables are written: whole, so what is gone from the files is gone")
WHOLE: Final = "replace"
# log.debug("Names the front matter's keys, with the column each fills")
FIELDS: Final = {
    "title": "title",
    "publisher": "publisher",
    "source": "url",
    "revised": "revised",
    "retrieved": "retrieved",
    "license": "license",
    "sha256": "sha256",
}


########################################################################
#                                                                      #
#                             The library                              #
#                                                                      #
########################################################################
# log.debug("Defines the dlt source")
@dlt.source(name="library", max_table_nesting=0)
def library(
    settings: AppSettings | None = None, *, loaded_at: datetime | None = None
) -> list[DltResource]:
    """Returns the two tables, each written whole.

    Args:
        settings: The two folders and the file of passages. Required.
        loaded_at: When this load started. Required.

    Returns:
        The resources: the documents and their passages.
    """
    # log.debug("Takes the settings, which the caller must give")
    settings = required(settings=settings)
    # log.debug("Takes the load's time, which the caller must give")
    loaded_at = required(loaded_at=loaded_at)
    # log.debug("Reads and checks every document, the approved ones first")
    documents = [
        *read_documents(settings.library_sources, loaded_at),
        *read_documents(settings.library_samples, loaded_at, sample=True),
    ]
    # log.debug("Reads every passage")
    passages = read_passages(settings.library_passages, loaded_at)
    # log.debug("Logs what was read")
    log_event(log, "library.read", documents=len(documents), passages=len(passages))
    # log.debug("Returns a resource per table")
    return [
        dlt.resource(
            documents,
            name="documents",
            primary_key=DOC_ID,
            write_disposition=WHOLE,
            columns=DocumentRow,
        ),
        dlt.resource(
            passages,
            name="passages",
            primary_key="passage_id",
            write_disposition=WHOLE,
            columns=PassageRow,
        ),
    ]


# log.debug("Defines the load of the library")
def load_library(settings: AppSettings | None = None) -> None:
    """Loads the documents and passages, as `load library` runs it.

    Args:
        settings: The folders, the file and the warehouse. Required.
    """
    # log.debug("Takes the settings, which the caller must give")
    settings = required(settings=settings)
    # log.debug("Loads the source, stamped with this load's time")
    load(
        settings,
        name=PIPELINE,
        dataset=settings.library_dataset,
        source=library(settings, loaded_at=datetime.now(UTC)),
    )


# log.debug("Defines the reading of a folder of documents")
def read_documents(
    folder: Path | None = None, loaded_at: datetime | None = None, *, sample: bool = False
) -> list[DocumentRow]:
    """Returns a row for every document of a folder, in name order.

    Args:
        folder: The folder of Markdown files. Required.
        loaded_at: When this load started. Required.
        sample: Whether the folder's documents are made up.

    Returns:
        The rows, each document's text checked against its hash.
    """
    # log.debug("Takes the folder, which the caller must give")
    folder = required(folder=folder)
    # log.debug("Takes the load's time, which the caller must give")
    loaded_at = required(loaded_at=loaded_at)
    # log.debug("Reads every document but the folder's README")
    return [
        read_document(path, loaded_at, sample=sample)
        for path in sorted(folder.glob("*.md"))
        if path.name != README
    ]


# log.debug("Defines the reading of one document")
def read_document(
    path: Path | None = None, loaded_at: datetime | None = None, *, sample: bool = False
) -> DocumentRow:
    """Returns the document's row, its text checked against its hash.

    Args:
        path: The document's file, named for its id. Required.
        loaded_at: When this load started. Required.
        sample: Whether the document is made up.

    Returns:
        The row.

    Raises:
        ValueError: When the front matter lacks a key, or the text is
            not the one its SHA-256 was taken from.
    """
    # log.debug("Takes the file, which the caller must give")
    path = required(path=path)
    # log.debug("Takes the load's time, which the caller must give")
    loaded_at = required(loaded_at=loaded_at)
    # log.debug("Splits the file into its front matter and its text")
    head, _, text = path.read_text(encoding=ENCODING).removeprefix(OPEN).partition(CLOSE)
    # log.debug("Reads the front matter, one key to a line")
    meta = dict(line.split(KEY_SEP, 1) for line in head.splitlines() if KEY_SEP in line)
    # log.debug("Lists the keys it lacks")
    missing = [key for key in FIELDS if not meta.get(key, "").strip()]
    # log.debug("Refuses a document without its provenance")
    if missing:
        # log.debug("Raises, naming the file and the keys")
        raise ValueError(f"{path.name}: its front matter lacks {', '.join(missing)}")
    # log.debug("Refuses a document whose text was changed")
    if hashlib.sha256(text.encode(ENCODING)).hexdigest() != meta["sha256"].strip():
        # log.debug("Raises, naming the file")
        raise ValueError(f"{path.name}: its text does not match its SHA-256")
    # log.debug("Returns the row")
    return DocumentRow.model_validate(
        {column: meta[key].strip() for key, column in FIELDS.items()}
        | {
            DOC_ID: path.stem,
            "sample": sample,
            "words": len(text.split()),
            "text": text,
            LOADED_AT: loaded_at,
        }
    )


# log.debug("Defines the reading of the passages")
def read_passages(path: Path | None = None, loaded_at: datetime | None = None) -> list[PassageRow]:
    """Returns a row for every passage in the file `make library` wrote.

    Args:
        path: The file, one passage per line. Required.
        loaded_at: When this load started. Required.

    Returns:
        The rows, in the file's order.
    """
    # log.debug("Takes the file, which the caller must give")
    path = required(path=path)
    # log.debug("Takes the load's time, which the caller must give")
    loaded_at = required(loaded_at=loaded_at)
    # log.debug("Reads each line against the contract")
    return [
        PassageRow.model_validate(json.loads(line) | {LOADED_AT: loaded_at})
        for line in path.read_text(encoding=ENCODING).splitlines()
    ]
