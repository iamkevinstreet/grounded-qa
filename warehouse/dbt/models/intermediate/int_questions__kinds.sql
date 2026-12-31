-- Grain: one row per question: its kind, from the first of its tags that
-- names one, and how much a right answer must hold.
with named as (
    select
        t.case_id,
        k.kind,
        k.kind_order,
        row_number() over (partition by t.case_id order by t.position) as place
    from {{ ref('stg_evaluations__question_tags') }} as t
    inner join {{ ref('question_kinds') }} as k on k.tag = t.tag
),

facts as (
    select
        case_id,
        cast(count(distinct fact) as bigint) as facts
    from {{ ref('stg_evaluations__question_phrases') }}
    where not forbidden
    group by case_id
),

parts as (
    select
        case_id,
        cast(count(distinct part) as bigint) as evidence_parts
    from {{ ref('stg_evaluations__question_evidence') }}
    group by case_id
)

select
    q.case_id,
    q.question_order,
    q.question,
    q.answerable,
    n.kind,
    n.kind_order,
    coalesce(f.facts, 0) as facts,
    coalesce(p.evidence_parts, 0) as evidence_parts
from {{ ref('stg_evaluations__questions') }} as q
inner join named as n on n.case_id = q.case_id and n.place = 1
left join facts as f on f.case_id = q.case_id
left join parts as p on p.case_id = q.case_id
