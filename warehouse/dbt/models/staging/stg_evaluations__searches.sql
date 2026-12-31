-- Grain: one row per run of search alone, way of searching, question and
-- measure.
select
    run_id,
    cast(saved_at as timestamp) as saved_at,
    mode,
    case_id,
    measure,
    value
from {{ source('evaluations', 'searches') }}
