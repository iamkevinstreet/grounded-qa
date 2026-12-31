-- Grain: one row per answer with a marker or a citation: whether its [n]
-- markers name exactly its citations, each of them and no other.
with marked as (
    select
        answer_key,
        unnest(regexp_extract_all(answer, '\[(\d+(?:\s*,\s*\d+)*)\]', 1)) as marker
    from {{ ref('stg_evaluations__answers') }}
),

markers as (
    select distinct
        m.answer_key,
        cast(trim(n.number) as bigint) as number
    from marked as m, unnest(string_split(m.marker, ',')) as n (number)
),

lined_up as (
    select
        coalesce(m.answer_key, c.answer_key) as answer_key,
        m.number is not null and c.number is not null as both_name_it
    from markers as m
    full outer join {{ ref('stg_evaluations__citations') }} as c
        on c.answer_key = m.answer_key and c.number = m.number
)

select
    answer_key,
    min(case when both_name_it then 1 else 0 end) = 1 as markers_match
from lined_up
group by answer_key
