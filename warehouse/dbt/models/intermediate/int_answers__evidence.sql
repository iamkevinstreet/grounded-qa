-- Grain: one row per answer whose model was shown any evidence: how many parts
-- of the answer the passages supported, and the rank of the first that did.
select
    s.answer_key,
    cast(count(distinct e.part) as bigint) as parts_shown,
    min(s.rank) as first_rank
from {{ ref('stg_evaluations__shown_passages') }} as s
inner join {{ ref('int_evidence__passages') }} as e
    on e.case_id = s.case_id and e.passage_id = s.passage_id
group by s.answer_key
