-- Grain: one row per question, part of its answer and span of a document
-- that supports the part.
select
    case_id,
    part,
    position,
    doc_id,
    text as span,
    {{ plain('text') }} as plain_span
from {{ source('evaluations', 'question_evidence') }}
