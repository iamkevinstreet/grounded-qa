-- Grain: one row per passage, with how many questions it holds evidence for.
with evidence as (
    select
        passage_id,
        cast(count(distinct case_id) as bigint) as questions
    from {{ ref('int_evidence__passages') }}
    group by passage_id
)

select
    p.passage_id,
    p.doc_id,
    p.position,
    p.section,
    p.words,
    coalesce(e.questions, 0) as evidence_for
from {{ ref('stg_library__passages') }} as p
left join evidence as e on e.passage_id = p.passage_id
