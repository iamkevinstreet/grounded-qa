-- Grain: one row per run, question and passage the model was shown: its rank,
-- whether it held evidence, and whether the answer cited it.
with evidence as (
    select distinct
        case_id,
        passage_id
    from {{ ref('int_evidence__passages') }}
),

cited as (
    select distinct
        answer_key,
        passage_id
    from {{ ref('stg_evaluations__citations') }}
)

select
    {{ surrogate_key(['s.answer_key', 's.passage_id']) }} as shown_key,
    s.answer_key,
    s.run_id,
    s.case_id,
    s.rank,
    s.passage_id,
    s.doc_id,
    s.search_score,
    e.passage_id is not null as holds_evidence,
    c.passage_id is not null as cited
from {{ ref('stg_evaluations__shown_passages') }} as s
left join evidence as e on e.case_id = s.case_id and e.passage_id = s.passage_id
left join cited as c on c.answer_key = s.answer_key and c.passage_id = s.passage_id
