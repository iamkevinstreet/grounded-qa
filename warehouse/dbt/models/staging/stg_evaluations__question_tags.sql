-- Grain: one row per question and tag, in the question's own order.
select
    case_id,
    position,
    tag
from {{ source('evaluations', 'question_tags') }}
