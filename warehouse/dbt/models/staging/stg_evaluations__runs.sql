-- Grain: one row per saved run of the questions.
select
    run_id,
    name,
    model,
    provider,
    provider = 'fake' as offline,
    mode,
    cast(started_at as timestamp) as started_at,
    cast(finished_at as timestamp) as finished_at,
    cast(prices_as_of as date) as prices_as_of,
    cases as questions,
    failures,
    cast(loaded_at as timestamp) as loaded_at
from {{ source('evaluations', 'runs') }}
