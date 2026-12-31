-- Every score a run published that can be worked out again comes to the same
-- value, but where the answer key was changed after the run.
select
    score_key,
    run_id,
    case_id,
    metric,
    published,
    rebuilt
from {{ ref('fct_scores') }}
where abs(published - rebuilt) > 1e-9 and not key_changed_since
