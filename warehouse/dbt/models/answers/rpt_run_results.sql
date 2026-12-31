-- Grain: one row per run and figure of its summary: as published, from the
-- published scores of its answers, and by the key as it stands today.
with scored as (
    select
        run_id,
        metric,
        cast(count(published) as bigint) as answers,
        avg(published) as from_answers,
        avg(rebuilt) as by_todays_key
    from {{ ref('fct_scores') }}
    group by run_id, metric
),

measured as (
    select
        run_id,
        cast(count(*) as bigint) as answers,
        sum(cost_usd) as cost_total_usd,
        avg(cost_usd) as cost_per_case_usd,
        cast(percentile_disc(0.5) within group (order by latency_ms) as double) as latency_p50_ms,
        cast(percentile_disc(0.95) within group (order by latency_ms) as double) as latency_p95_ms,
        avg(case when ending = 'Failed' then 1.0 else 0.0 end) as failure_rate
    from {{ ref('fct_answers') }}
    group by run_id
),

worked_out as (
    select run_id, metric, answers, from_answers, by_todays_key from scored
    union all
    select run_id, 'cost_total_usd', answers, cost_total_usd, cost_total_usd from measured
    union all
    select run_id, 'cost_per_case_usd', answers, cost_per_case_usd, cost_per_case_usd from measured
    union all
    select run_id, 'latency_p50_ms', answers, latency_p50_ms, latency_p50_ms from measured
    union all
    select run_id, 'latency_p95_ms', answers, latency_p95_ms, latency_p95_ms from measured
    union all
    select run_id, 'failure_rate', answers, failure_rate, failure_rate from measured
)

select
    {{ surrogate_key(['f.run_id', 'f.metric']) }} as result_key,
    f.run_id,
    r.name,
    r.mode,
    r.offline,
    r.started_at,
    f.metric,
    w.answers,
    f.published,
    w.from_answers,
    w.by_todays_key
from {{ ref('stg_evaluations__run_figures') }} as f
inner join {{ ref('stg_evaluations__runs') }} as r on r.run_id = f.run_id
left join worked_out as w on w.run_id = f.run_id and w.metric = f.metric
