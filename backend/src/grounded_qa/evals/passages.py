########################################################################
#                                                                      #
#              backend/src/grounded_qa/evals/passages.py               #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

Writes every passage the evaluation searches to one file, for the
warehouse to load.

    python -m grounded_qa.evals.passages

An answer names the passage behind each quote by its id, and a run
saves the ids of the passages the model was shown. The file gives each
id its document, its section and its text, cut by the service's own
code, so the warehouse can follow a quote to its source without a
second copy of that code. A document the guard holds back has no
passage here, as it has none in the service.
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
from typing import Final

# Third-party
from kds.args import required
from kds.logs import get_logger

# Local
from grounded_qa.config import SETTINGS, get_app_settings
from grounded_qa.core.chunk import Passage
from grounded_qa.core.text import word_count
from grounded_qa.evals.run import corpus

########################################################################
#                                                                      #
#                           Global constants                           #
#                                                                      #
########################################################################
log = get_logger(__name__)
# log.debug("Takes the encoding every file is written in, from the config")
ENCODING: Final = SETTINGS.text_encoding


########################################################################
#                                                                      #
#                         The file of passages                         #
#                                                                      #
########################################################################
# log.debug("Defines the line of one passage")
def line(passage: Passage | None = None) -> str:
    """Returns the passage as one line of JSON.

    Args:
        passage: The passage. Required.

    Returns:
        Its id, document, place in it, section, words and text.
    """
    # log.debug("Takes the passage, which the caller must give")
    passage = required(passage=passage)
    # log.debug("Takes its place in the document: what its id adds to the document's, less a mark")
    position = int(passage.id[len(passage.doc_id) + 1 :])
    # log.debug("Returns the line, its text kept as the document has it")
    return json.dumps(
        {
            "passage_id": passage.id,
            "doc_id": passage.doc_id,
            "position": position,
            "section": passage.section,
            "words": word_count(passage.text),
            "text": passage.text,
        },
        ensure_ascii=False,
    )


# log.debug("Defines the writing of the file")
def write_passages(path: Path | None = None, passages: list[Passage] | None = None) -> None:
    """Writes the passages to the file, one per line.

    Args:
        path: The file; its folder is created if missing. Required.
        passages: The passages, in order. Required.
    """
    # log.debug("Takes the file, which the caller must give")
    path = required(path=path)
    # log.debug("Takes the passages, which the caller must give")
    passages = required(passages=passages)
    # log.debug("Creates the folder")
    path.parent.mkdir(parents=True, exist_ok=True)
    # log.debug("Writes a line per passage, with a final newline")
    path.write_text("".join(f"{line(p)}\n" for p in passages), encoding=ENCODING)


# log.debug("Defines the command line")
def main() -> None:
    """Writes `[data] passages` and says how many it holds."""
    # log.debug("Reads the settings")
    settings = get_app_settings()
    # log.debug("Cuts every passage as the service does")
    passages = corpus(settings)
    # log.debug("Writes them")
    write_passages(settings.data_passages, passages)
    # log.debug("Says what was written")
    print(f"wrote {settings.data_passages}: {len(passages)} passages")


# log.debug("Runs only as a program")
if __name__ == "__main__":
    # log.debug("Calls main")
    main()
