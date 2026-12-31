-- Grain: one row per document. One the guard holds back has no passage, so
-- the model never sees it.
with cut as (
    select
        doc_id,
        cast(count(*) as bigint) as passages
    from {{ ref('stg_library__passages') }}
    group by doc_id
)

select
    d.doc_id,
    d.title,
    d.publisher,
    d.url,
    d.revised,
    d.retrieved_on,
    d.license,
    d.sample,
    d.words,
    coalesce(c.passages, 0) as passages,
    c.passages is null as held_back
from {{ ref('stg_library__documents') }} as d
left join cut as c on c.doc_id = d.doc_id
