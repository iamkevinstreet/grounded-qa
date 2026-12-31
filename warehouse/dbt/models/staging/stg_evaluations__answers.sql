-- Grain: one row per run and question: what the service answered.
select
    {{ surrogate_key(['run_id', 'case_id']) }} as answer_key,
    run_id,
    case_id,
    ok,
    error,
    service_outcome,
    coalesce(service_outcome = 'answered', false) as answered,
    answer,
    coalesce({{ plain('answer') }}, '') as plain_answer,
    dropped,
    latency_ms,
    cost_usd,
    calls
from {{ source('evaluations', 'answers') }}
