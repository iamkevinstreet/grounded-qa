-- Grain: one row per question, fact and accepted wording. Fact 0 holds the
-- phrases no answer may hold.
select
    case_id,
    fact,
    position,
    fact = 0 as forbidden,
    phrase,
    {{ plain('phrase') }} as plain_phrase
from {{ source('evaluations', 'question_phrases') }}
