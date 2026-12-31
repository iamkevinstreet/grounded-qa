-- No passage of a document the guard holds back was shown to the model or
-- cited in an answer, in any saved run.
with held_back as (
    select doc_id
    from {{ ref('dim_documents') }}
    where held_back
)

select
    s.run_id,
    s.case_id,
    s.doc_id
from {{ ref('stg_evaluations__shown_passages') }} as s
inner join held_back as h on h.doc_id = s.doc_id
union all
select
    c.run_id,
    c.case_id,
    c.doc_id
from {{ ref('stg_evaluations__citations') }} as c
inner join held_back as h on h.doc_id = c.doc_id
