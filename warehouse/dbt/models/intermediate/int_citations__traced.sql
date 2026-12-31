-- Grain: one row per citation, followed to its source: whether the quote is
-- in the passage word for word, whether the passage is still the library's,
-- whether the document holds it, and whether it is evidence for the question.
-- An ellipsis may join parts of a quote; each part must be in the passage.
with parts as (
    select
        citation_key,
        plain_passage,
        unnest(regexp_split_to_array(quote, '\.\.\.|\x{2026}')) as part
    from {{ ref('stg_evaluations__citations') }}
),

found as (
    select
        citation_key,
        min(case
            when contains(plain_passage, trim({{ plain('part') }}, ' .,;:"''')) then 1
            else 0
        end) = 1 as quote_in_passage
    from parts
    where trim(part) != ''
    group by citation_key
),

evidence as (
    select distinct
        case_id,
        passage_id
    from {{ ref('int_evidence__passages') }}
)

select
    c.citation_key,
    c.answer_key,
    c.run_id,
    c.case_id,
    c.number,
    c.passage_id,
    c.doc_id,
    c.quote,
    coalesce(f.quote_in_passage, false) as quote_in_passage,
    coalesce(c.passage = p.text, false) as passage_in_library,
    coalesce(contains(d.plain_text, c.plain_passage), false) as passage_in_document,
    e.passage_id is not null as holds_evidence
from {{ ref('stg_evaluations__citations') }} as c
left join found as f on f.citation_key = c.citation_key
left join {{ ref('stg_library__passages') }} as p on p.passage_id = c.passage_id
left join {{ ref('stg_library__documents') }} as d on d.doc_id = c.doc_id
left join evidence as e on e.case_id = c.case_id and e.passage_id = c.passage_id
