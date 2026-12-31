-- Grain: one row per run, kind of question and ending: how many ended so.
select
    {{ surrogate_key(['a.run_id', 'a.kind', 'a.ending']) }} as ending_key,
    a.run_id,
    r.started_at,
    r.mode,
    r.offline,
    a.kind,
    q.kind_order,
    a.ending,
    cast(count(*) as bigint) as answers
from {{ ref('fct_answers') }} as a
inner join {{ ref('stg_evaluations__runs') }} as r on r.run_id = a.run_id
inner join {{ ref('int_questions__kinds') }} as q on q.case_id = a.case_id
group by a.run_id, r.started_at, r.mode, r.offline, a.kind, q.kind_order, a.ending
