-- Grain: one row per run, question and citation: a quote, and the passage it
-- is said to be from as the run saved it.
select
    {{ surrogate_key(['run_id', 'case_id', 'number']) }} as citation_key,
    {{ surrogate_key(['run_id', 'case_id']) }} as answer_key,
    run_id,
    case_id,
    number,
    passage_id,
    doc_id,
    quote,
    passage,
    {{ plain('passage') }} as plain_passage
from {{ source('evaluations', 'citations') }}
