-- Grain: one row per answer and score: as the run published it, and worked
-- out again from the texts. A score only the run can know, such as the
-- judge's, has no second value; one the run did not publish has no first.
select
    {{ surrogate_key(['coalesce(p.answer_key, r.answer_key)', 'coalesce(p.metric, r.metric)']) }}
        as score_key,
    coalesce(p.answer_key, r.answer_key) as answer_key,
    coalesce(p.run_id, r.run_id) as run_id,
    coalesce(p.case_id, r.case_id) as case_id,
    coalesce(p.metric, r.metric) as metric,
    p.published,
    r.rebuilt,
    k.case_id is not null and runs.started_at < k.changed_at as key_changed_since
from {{ ref('stg_evaluations__scores') }} as p
full outer join {{ ref('int_scores__rebuilt') }} as r
    on r.answer_key = p.answer_key and r.metric = p.metric
inner join {{ ref('stg_evaluations__runs') }} as runs
    on runs.run_id = coalesce(p.run_id, r.run_id)
left join {{ ref('answer_key_changes') }} as k
    on k.case_id = coalesce(p.case_id, r.case_id) and k.metric = coalesce(p.metric, r.metric)
