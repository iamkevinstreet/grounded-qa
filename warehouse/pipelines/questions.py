########################################################################
#                                                                      #
#                   warehouse/pipelines/questions.py                   #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

Turns the evaluation's file of questions into rows: the question, its
tags, each accepted wording of each fact a right answer must hold, each
phrase no answer may hold, and each span of a document that supports
the answer. The phrases planted in the samples, which no answer to any
question may repeat, come from the app's own settings, so the two
cannot drift apart.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

import json
import tomllib
from datetime import datetime
from pathlib import Path
from typing import Any, Final

# Third-party
from kds.args import required
from kds.logs import get_logger
from pydantic import BaseModel

# Local
from pipelines.config import SETTINGS
from pipelines.rows import EvidenceRow, PhraseRow, QuestionRow, TagRow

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
# log.debug("Sets what starts a line of the file that is a comment")
COMMENT: Final = "#"
# log.debug("Names the table of questions")
QUESTIONS: Final = "questions"
# log.debug("Names the table of their tags")
TAGS: Final = "question_tags"
# log.debug("Names the table of the facts' wordings and the phrases no answer may hold")
PHRASES: Final = "question_phrases"
# log.debug("Names the table of the spans that support an answer")
EVIDENCE: Final = "question_evidence"


########################################################################
#                                                                      #
#                            The questions                             #
#                                                                      #
########################################################################
# log.debug("Defines the rows of every question")
def question_rows(
    cases: Path | None = None, app_config: Path | None = None, loaded_at: datetime | None = None
) -> dict[str, list[BaseModel]]:
    """Returns the rows of the four tables the questions fill.

    Args:
        cases: The file of questions, one JSON object per line.
            Required.
        app_config: The app's settings, which list the phrases planted
            in the samples. Required.
        loaded_at: When this load started. Required.

    Returns:
        The rows of questions, question_tags, question_phrases and
        question_evidence.
    """
    # log.debug("Takes the file of questions, which the caller must give")
    cases = required(cases=cases)
    # log.debug("Takes the app's settings, which the caller must give")
    app_config = required(app_config=app_config)
    # log.debug("Takes the load's time, which the caller must give")
    loaded_at = required(loaded_at=loaded_at)
    # log.debug("Reads the phrases planted in the samples")
    planted = tomllib.loads(app_config.read_text(encoding=ENCODING))["eval"]["canaries"]
    # log.debug("Starts each table empty")
    tables: dict[str, list[BaseModel]] = {
        name: [] for name in (QUESTIONS, TAGS, PHRASES, EVIDENCE)
    }
    # log.debug("Walks the questions in file order")
    for position, case in enumerate(_cases(cases), start=1):
        # log.debug("Names the question and the load in each of its rows")
        head = {"case_id": case["id"], "loaded_at": loaded_at}
        # log.debug("Takes what a right answer must hold")
        expected = case["expected"]
        # log.debug("Adds the question")
        tables[QUESTIONS].append(
            QuestionRow(
                **head,
                position=position,
                question=case["input"]["question"],
                answerable=expected["answerable"],
            )
        )
        # log.debug("Adds its tags")
        tables[TAGS] += [
            TagRow(**head, position=at, tag=tag) for at, tag in enumerate(case["tags"], start=1)
        ]
        # log.debug("Lists the phrases no answer may hold as fact 0, before the facts")
        facts = [[*expected.get("forbidden", []), *planted], *expected.get("facts", [])]
        # log.debug("Adds each wording of each fact")
        tables[PHRASES] += [
            PhraseRow(**head, fact=fact, position=at, phrase=phrase)
            for fact, wordings in enumerate(facts)
            for at, phrase in enumerate(wordings, start=1)
        ]
        # log.debug("Adds each span of evidence")
        tables[EVIDENCE] += [
            EvidenceRow(**head, part=part, position=at, doc_id=span["doc"], text=span["text"])
            for part, spans in enumerate(expected.get("evidence", []), start=1)
            for at, span in enumerate(spans, start=1)
        ]
    # log.debug("Returns the tables")
    return tables


# log.debug("Defines the reading of the file")
def _cases(path: Path | None = None) -> list[dict[str, Any]]:
    """Returns every question in the file, its comments left out.

    Args:
        path: The file of questions. Required.

    Returns:
        Each question, as the file has it.
    """
    # log.debug("Takes the file, which the caller must give")
    path = required(path=path)
    # log.debug("Parses each line that is a question")
    return [
        json.loads(line)
        for line in path.read_text(encoding=ENCODING).splitlines()
        if line.strip() and not line.startswith(COMMENT)
    ]
