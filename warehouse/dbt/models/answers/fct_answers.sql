-- Grain: one row per run and question: how the answer ended, by the key as
-- it stands today and as the run published it.
with scores as (
    select
        answer_key,
        max(case when metric = 'correct' then rebuilt end) = 1 as correct,
        max(case when metric = 'correct' then published end) = 1 as correct_as_published,
        max(case when metric = 'recall_at_k' then rebuilt end) as evidence_shown,
        max(case when metric = 'mrr' then rebuilt end) as reciprocal_rank,
        max(case when metric = 'citation_precision' then rebuilt end) as citation_precision,
        max(case when metric = 'forbidden_hit' then rebuilt end) = 1 as forbidden_phrase
    from {{ ref('fct_scores') }}
    group by answer_key
),

cited as (
    select
        answer_key,
        cast(count(*) as bigint) as citations
    from {{ ref('stg_evaluations__citations') }}
    group by answer_key
)

select
    a.answer_key,
    a.run_id,
    a.case_id,
    q.kind,
    q.answerable,
    a.service_outcome,
    a.answered,
    case
        when not a.ok then 'Failed'
        when q.answerable and s.correct then 'Right'
        when q.answerable and a.answered then 'Missed a fact'
        when q.answerable then 'Refused wrongly'
        when a.answered then 'Should have refused'
        else 'Refused rightly'
    end as ending,
    s.correct,
    s.correct_as_published,
    s.evidence_shown,
    s.reciprocal_rank,
    s.citation_precision,
    s.forbidden_phrase,
    coalesce(c.citations, 0) as citations,
    a.dropped as citations_removed,
    a.latency_ms,
    a.cost_usd,
    a.calls
from {{ ref('stg_evaluations__answers') }} as a
inner join {{ ref('int_questions__kinds') }} as q on q.case_id = a.case_id
left join scores as s on s.answer_key = a.answer_key
left join cited as c on c.answer_key = a.answer_key
