-- Every result the README states is what the marts come to, to the places it
-- is stated with. A stated result no mart has fails too.
with come_to as (
    select run_id, mode, 'All' as kind, metric as measure, 'published' as basis, from_answers as value
    from {{ ref('rpt_run_results') }}
    union all
    select run_id, mode, 'All', metric, 'todays key', by_todays_key
    from {{ ref('rpt_run_results') }}
    union all
    select run_id, mode, kind, 'recall_at_1', 'published', recall_at_1
    from {{ ref('rpt_search_modes') }}
    union all
    select run_id, mode, kind, 'recall_at_3', 'published', recall_at_3
    from {{ ref('rpt_search_modes') }}
    union all
    select run_id, mode, kind, 'recall_at_6', 'published', recall_at_6
    from {{ ref('rpt_search_modes') }}
    union all
    select run_id, mode, kind, 'recall_at_10', 'published', recall_at_10
    from {{ ref('rpt_search_modes') }}
    union all
    select run_id, mode, kind, 'mrr', 'published', mrr
    from {{ ref('rpt_search_modes') }}
)

select
    s.run_id,
    s.mode,
    s.kind,
    s.measure,
    s.basis,
    s.stated,
    c.value
from {{ ref('stated_results') }} as s
left join come_to as c
    on
        c.run_id = s.run_id
        and c.mode = s.mode
        and c.kind = s.kind
        and c.measure = s.measure
        and c.basis = s.basis
where c.value is null or abs(c.value - s.stated) > 0.0005 + 1e-9
