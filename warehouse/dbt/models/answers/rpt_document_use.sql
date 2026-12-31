-- Grain: one row per document: how much of it the live runs drew on, and how
-- many questions it holds evidence for.
with live as (
    select run_id
    from {{ ref('stg_evaluations__runs') }}
    where not offline
),

shown as (
    select
        s.doc_id,
        cast(count(distinct s.passage_id) as bigint) as passages_shown,
        cast(count(distinct case when s.cited then s.passage_id end) as bigint) as passages_cited
    from {{ ref('fct_shown_passages') }} as s
    inner join live on live.run_id = s.run_id
    group by s.doc_id
),

cited as (
    select
        c.doc_id,
        cast(count(*) as bigint) as citations,
        cast(count(distinct c.answer_key) as bigint) as answers_citing
    from {{ ref('fct_citations') }} as c
    inner join live on live.run_id = c.run_id
    group by c.doc_id
),

needed as (
    select
        doc_id,
        cast(count(distinct case_id) as bigint) as questions
    from {{ ref('int_evidence__passages') }}
    group by doc_id
)

select
    d.doc_id,
    d.title,
    d.sample,
    d.held_back,
    d.passages,
    coalesce(n.questions, 0) as evidence_for,
    coalesce(s.passages_shown, 0) as passages_shown,
    coalesce(s.passages_cited, 0) as passages_cited,
    coalesce(c.answers_citing, 0) as answers_citing,
    coalesce(c.citations, 0) as citations
from {{ ref('dim_documents') }} as d
left join needed as n on n.doc_id = d.doc_id
left join shown as s on s.doc_id = d.doc_id
left join cited as c on c.doc_id = d.doc_id
