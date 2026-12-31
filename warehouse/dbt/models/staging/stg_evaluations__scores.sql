-- Grain: one row per run, question and score, as the run published it.
select
    {{ surrogate_key(['run_id', 'case_id']) }} as answer_key,
    run_id,
    case_id,
    metric,
    value as published
from {{ source('evaluations', 'scores') }}
