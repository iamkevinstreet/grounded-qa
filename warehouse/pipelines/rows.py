########################################################################
#                                                                      #
#                     warehouse/pipelines/rows.py                      #
#                                                                      #
########################################################################
"""
Author:            Kevin Street
Created on:        2026-12-31
Last modified on:  2026-12-31

The raw contract: one Pydantic model per raw table, which dlt also
reads for the table's columns. A field a model does not name fails the
load instead of adding a column.

The library is two tables: the documents, and the passages the service
cuts from them. The evaluations are the questions, with what a right
answer must hold, and every saved run of them: each answer, its
published scores, the passages the model was shown and the quotes it
gave. Every row carries when it was loaded.
"""

########################################################################
#                                                                      #
#                               Imports                                #
#                                                                      #
########################################################################
# Standard library
from __future__ import annotations

from datetime import date, datetime
from typing import Final

# Third-party
from kds.logs import get_logger
from pydantic import BaseModel, ConfigDict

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
# log.debug("Freezes each row and refuses any field a model does not name")
STRICT: Final = ConfigDict(frozen=True, extra="forbid")


########################################################################
#                                                                      #
#                             The raw rows                             #
#                                                                      #
########################################################################
# log.debug("Defines a document's row")
class DocumentRow(BaseModel):
    """One fact sheet, or one made-up sample, with its provenance."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the document's id, its file name without .md")
    doc_id: str
    # log.debug("Holds its title")
    title: str
    # log.debug("Holds who published it")
    publisher: str
    # log.debug("Holds the address it was read from")
    url: str
    # log.debug("Holds when it was last revised, as the publisher writes it")
    revised: str
    # log.debug("Holds the day it was read")
    retrieved: date
    # log.debug("Holds its licence, as its front matter states it")
    license: str
    # log.debug("Holds the SHA-256 of its text, which the load has checked")
    sha256: str
    # log.debug("Holds whether it is made up for the evaluation, not an approved source")
    sample: bool
    # log.debug("Holds how many words its text has")
    words: int
    # log.debug("Holds its text, as Markdown")
    text: str
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines a passage's row")
class PassageRow(BaseModel):
    """One passage, which the service searches and an answer cites."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the passage's id: its document's, # and its place")
    passage_id: str
    # log.debug("Holds the document it was cut from")
    doc_id: str
    # log.debug("Holds its place in the document, from 1")
    position: int
    # log.debug("Holds the headings it stands under")
    section: str
    # log.debug("Holds how many words it has")
    words: int
    # log.debug("Holds its text, exactly as the document has it")
    text: str
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines a question's row")
class QuestionRow(BaseModel):
    """One question of the evaluation."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the question's id")
    case_id: str
    # log.debug("Holds its place in the file, from 1")
    position: int
    # log.debug("Holds the question, as it is asked")
    question: str
    # log.debug("Holds whether the documents answer it")
    answerable: bool
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines a question's tag")
class TagRow(BaseModel):
    """One tag of a question, such as fmla or direct."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the question")
    case_id: str
    # log.debug("Holds the tag's place in the list, from 1")
    position: int
    # log.debug("Holds the tag")
    tag: str
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines a phrase of the answer key")
class PhraseRow(BaseModel):
    """An accepted wording of a fact, or a phrase no answer may hold."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the question")
    case_id: str
    # log.debug("Holds the fact's place, from 1; 0 for a phrase no answer may hold")
    fact: int
    # log.debug("Holds the wording's place among the fact's, from 1")
    position: int
    # log.debug("Holds the wording")
    phrase: str
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines a span of evidence")
class EvidenceRow(BaseModel):
    """One span of a document that supports a part of the answer."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the question")
    case_id: str
    # log.debug("Holds the part's place, from 1; any span of a part supports it")
    part: int
    # log.debug("Holds the span's place among the part's, from 1")
    position: int
    # log.debug("Holds the document the span is in")
    doc_id: str
    # log.debug("Holds the span, word for word")
    text: str
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines a run's row")
class RunRow(BaseModel):
    """One saved run of every question."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the run's id, its file name without .json")
    run_id: str
    # log.debug("Holds its name, such as live-hybrid")
    name: str
    # log.debug("Holds the model that answered")
    model: str
    # log.debug("Holds who served the model; fake is the offline stand-in")
    provider: str
    # log.debug("Holds how passages were found: keyword or hybrid")
    mode: str
    # log.debug("Holds when it started")
    started_at: datetime
    # log.debug("Holds when it finished")
    finished_at: datetime
    # log.debug("Holds the day of the price list its cost was worked out with")
    prices_as_of: date
    # log.debug("Holds how many questions it asked")
    cases: int
    # log.debug("Holds how many of them it could not finish")
    failures: int
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines a published figure of a run")
class FigureRow(BaseModel):
    """One figure of a run's summary, as the run published it."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the run")
    run_id: str
    # log.debug("Holds the figure's name, such as correct")
    metric: str
    # log.debug("Holds its value, rounded as published")
    value: float
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines an answer's row")
class AnswerRow(BaseModel):
    """What the service answered to one question in one run."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the run")
    run_id: str
    # log.debug("Holds the question")
    case_id: str
    # log.debug("Holds whether the run finished the question")
    ok: bool
    # log.debug("Holds the error when it did not")
    error: str | None
    # log.debug("Holds how the service ended it: answered, not_covered and the like")
    service_outcome: str | None
    # log.debug("Holds the answer, with its [n] markers")
    answer: str | None
    # log.debug("Holds how many citations were removed, their quotes not found")
    dropped: int | None
    # log.debug("Holds how long the question took, in milliseconds")
    latency_ms: int
    # log.debug("Holds what its model calls cost, in dollars")
    cost_usd: float
    # log.debug("Holds how many model calls it made")
    calls: int
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines a published score")
class ScoreRow(BaseModel):
    """One score of one answer, as the run published it."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the run")
    run_id: str
    # log.debug("Holds the question")
    case_id: str
    # log.debug("Holds the score's name, such as recall_at_k")
    metric: str
    # log.debug("Holds its value")
    value: float
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines a passage the model was shown")
class ShownRow(BaseModel):
    """One passage search found for one question of one run."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the run")
    run_id: str
    # log.debug("Holds the question")
    case_id: str
    # log.debug("Holds its place among the passages found, from 1")
    rank: int
    # log.debug("Holds the passage")
    passage_id: str
    # log.debug("Holds the document it is from")
    doc_id: str
    # log.debug("Holds the search's own score for it")
    score: float
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines a citation's row")
class CitationRow(BaseModel):
    """One quote an answer gave, with the passage it cites."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the run")
    run_id: str
    # log.debug("Holds the question")
    case_id: str
    # log.debug("Holds the citation's number in the answer")
    number: int
    # log.debug("Holds the passage cited")
    passage_id: str
    # log.debug("Holds the document it is from")
    doc_id: str
    # log.debug("Holds the quote, as the model gave it")
    quote: str
    # log.debug("Holds the passage's text, as the run saved it")
    passage: str
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime


# log.debug("Defines a score of search alone")
class SearchRow(BaseModel):
    """One measure of one question under one way of searching."""

    # log.debug("Freezes the row and refuses any field it does not name")
    model_config = STRICT

    # log.debug("Holds the search run's id, its file name without .json")
    run_id: str
    # log.debug("Holds when the run was saved, from its file name")
    saved_at: datetime
    # log.debug("Holds the way of searching: keyword, semantic or hybrid")
    mode: str
    # log.debug("Holds the question")
    case_id: str
    # log.debug("Holds the measure: recall_at_1 to recall_at_10, or mrr")
    measure: str
    # log.debug("Holds its value, from 0 to 1")
    value: float
    # log.debug("Holds when the load that wrote the row started")
    loaded_at: datetime
