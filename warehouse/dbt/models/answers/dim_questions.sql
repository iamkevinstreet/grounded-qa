-- Grain: one row per question, with its kind and what a right answer holds.
with tagged as (
    select
        case_id,
        string_agg(tag, '|' order by position) as tags
    from {{ ref('stg_evaluations__question_tags') }}
    group by case_id
)

select
    q.case_id,
    q.question_order,
    q.question,
    q.kind,
    q.kind_order,
    t.tags,
    q.answerable,
    q.facts,
    q.evidence_parts
from {{ ref('int_questions__kinds') }} as q
inner join tagged as t on t.case_id = q.case_id
