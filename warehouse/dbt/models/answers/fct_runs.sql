-- Grain: one row per saved run, with what its answers cost and how many of
-- them ended right by the key as it stands today.
with answers as (
    select
        run_id,
        cast(count(*) as bigint) as answers,
        cast(sum(case when ending in ('Right', 'Refused rightly') then 1 else 0 end) as bigint)
            as ended_right,
        sum(cost_usd) as cost_usd,
        cast(sum(calls) as bigint) as model_calls,
        cast(sum(citations) as bigint) as citations
    from {{ ref('fct_answers') }}
    group by run_id
)

select
    r.run_id,
    r.name,
    r.model,
    r.provider,
    r.offline,
    r.mode,
    r.started_at,
    r.finished_at,
    r.prices_as_of,
    r.questions,
    r.failures,
    a.answers,
    a.ended_right,
    a.citations,
    a.model_calls,
    a.cost_usd
from {{ ref('stg_evaluations__runs') }} as r
inner join answers as a on a.run_id = r.run_id
