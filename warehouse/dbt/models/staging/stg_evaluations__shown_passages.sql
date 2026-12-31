-- Grain: one row per run, question and passage the model was shown.
select
    {{ surrogate_key(['run_id', 'case_id']) }} as answer_key,
    run_id,
    case_id,
    rank,
    passage_id,
    doc_id,
    score as search_score
from {{ source('evaluations', 'shown_passages') }}
