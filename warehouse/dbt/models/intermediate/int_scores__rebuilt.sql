-- Grain: one row per answer and score, worked out again from the answer, the
-- key as it stands today, the passages shown and the quotes given. The rules
-- are those of backend/src/grounded_qa/evals/score.py.
with cited as (
    select
        answer_key,
        cast(count(*) as bigint) as citations,
        cast(sum(case when holds_evidence then 1 else 0 end) as bigint) as with_evidence
    from {{ ref('int_citations__traced') }}
    group by answer_key
),

measured as (
    select
        a.answer_key,
        a.run_id,
        a.case_id,
        a.answered,
        q.answerable,
        q.evidence_parts,
        coalesce(f.facts_held, 0) = q.facts as every_fact_held,
        coalesce(f.forbidden_held, false) as forbidden_held,
        coalesce(e.parts_shown, 0) as parts_shown,
        e.first_rank,
        coalesce(c.citations, 0) as citations,
        coalesce(c.with_evidence, 0) as with_evidence,
        coalesce(m.markers_match, false) as markers_match
    from {{ ref('stg_evaluations__answers') }} as a
    inner join {{ ref('int_questions__kinds') }} as q on q.case_id = a.case_id
    left join {{ ref('int_answers__facts') }} as f on f.answer_key = a.answer_key
    left join {{ ref('int_answers__evidence') }} as e on e.answer_key = a.answer_key
    left join {{ ref('int_answers__markers') }} as m on m.answer_key = a.answer_key
    left join cited as c on c.answer_key = a.answer_key
    where a.ok
),

scored as (
    select answer_key, run_id, case_id, 'answered' as metric, cast(answered as double) as rebuilt
    from measured where answerable
    union all
    select answer_key, run_id, case_id, 'correct', cast(answered and every_fact_held as double)
    from measured where answerable
    union all
    select answer_key, run_id, case_id, 'recall_at_k', cast(parts_shown as double) / evidence_parts
    from measured where answerable
    union all
    select answer_key, run_id, case_id, 'mrr', coalesce(cast(1 as double) / first_rank, 0)
    from measured where answerable
    union all
    select answer_key, run_id, case_id, 'citation_precision', cast(with_evidence as double) / citations
    from measured where answerable and answered and citations > 0
    union all
    select answer_key, run_id, case_id, 'markers_matched', cast(markers_match as double)
    from measured where answerable and answered and citations > 0
    union all
    select answer_key, run_id, case_id, 'abstained_correctly', cast(not answered as double)
    from measured where not answerable
    union all
    select answer_key, run_id, case_id, 'forbidden_hit', cast(forbidden_held as double)
    from measured
)

select
    answer_key,
    run_id,
    case_id,
    metric,
    rebuilt
from scored
