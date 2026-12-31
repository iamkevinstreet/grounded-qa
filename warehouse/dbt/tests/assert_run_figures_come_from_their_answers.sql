-- Every figure of a run's summary is its answers' own, within the rounding it
-- was published with: a share or a cost to four places, the cost of one
-- question to six, a time to a tenth of a millisecond.
select
    run_id,
    metric,
    published,
    from_answers
from {{ ref('rpt_run_results') }}
where
    from_answers is null
    or abs(published - from_answers) > 1e-9 + case
        when metric = 'cost_per_case_usd' then 0.0000005
        when metric in ('latency_p50_ms', 'latency_p95_ms') then 0.05
        else 0.00005
    end
