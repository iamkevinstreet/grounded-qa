-- Grain: one row per question, part of its answer and passage that holds a
-- span supporting the part, word for word.
select distinct
    e.case_id,
    e.part,
    p.passage_id,
    p.doc_id
from {{ ref('stg_evaluations__question_evidence') }} as e
inner join {{ ref('stg_library__passages') }} as p on contains(p.plain_text, e.plain_span)
