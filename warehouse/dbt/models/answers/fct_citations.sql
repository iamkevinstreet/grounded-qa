-- Grain: one row per citation of an answer, followed to its source.
select
    citation_key,
    answer_key,
    run_id,
    case_id,
    number,
    passage_id,
    doc_id,
    quote,
    quote_in_passage,
    passage_in_library,
    passage_in_document,
    holds_evidence
from {{ ref('int_citations__traced') }}
