-- Grain: one row per question of the evaluation.
select
    case_id,
    position as question_order,
    question,
    answerable,
    cast(loaded_at as timestamp) as loaded_at
from {{ source('evaluations', 'questions') }}
