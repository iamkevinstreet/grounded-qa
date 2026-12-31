-- Grain: one row per run of search alone, way of searching, question and
-- measure, with the question's kind.
select
    {{ surrogate_key(['s.run_id', 's.mode', 's.case_id', 's.measure']) }} as search_key,
    s.run_id,
    s.saved_at,
    s.mode,
    s.case_id,
    q.kind,
    s.measure,
    s.value
from {{ ref('stg_evaluations__searches') }} as s
inner join {{ ref('int_questions__kinds') }} as q on q.case_id = s.case_id
