-- Grain: one row per answer: how many of the facts it must hold it holds, in
-- any accepted wording, and whether it holds a phrase no answer may.
with held as (
    select
        a.answer_key,
        p.fact,
        p.forbidden,
        max(case when contains(a.plain_answer, p.plain_phrase) then 1 else 0 end) as held
    from {{ ref('stg_evaluations__answers') }} as a
    inner join {{ ref('stg_evaluations__question_phrases') }} as p on p.case_id = a.case_id
    group by a.answer_key, p.fact, p.forbidden
)

select
    answer_key,
    cast(sum(case when not forbidden then held else 0 end) as bigint) as facts_held,
    max(case when forbidden then held else 0 end) = 1 as forbidden_held
from held
group by answer_key
