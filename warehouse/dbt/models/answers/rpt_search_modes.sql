-- Grain: one row per run of search alone, way of searching and kind of
-- question, with a row for all kinds together: the share of the evidence in
-- the top 1, 3, 6 and 10 passages, and the mean reciprocal rank.
with counted as (
    select run_id, saved_at, mode, kind, case_id, measure, value
    from {{ ref('fct_searches') }}
    union all
    select run_id, saved_at, mode, 'All', case_id, measure, value
    from {{ ref('fct_searches') }}
)

select
    {{ surrogate_key(['run_id', 'mode', 'kind']) }} as mode_key,
    run_id,
    saved_at,
    mode,
    kind,
    cast(count(distinct case_id) as bigint) as questions,
    avg(case when measure = 'recall_at_1' then value end) as recall_at_1,
    avg(case when measure = 'recall_at_3' then value end) as recall_at_3,
    avg(case when measure = 'recall_at_6' then value end) as recall_at_6,
    avg(case when measure = 'recall_at_10' then value end) as recall_at_10,
    avg(case when measure = 'mrr' then value end) as mrr
from counted
group by run_id, saved_at, mode, kind
