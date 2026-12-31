-- Grain: one row per passage the service cuts from a document.
select
    passage_id,
    doc_id,
    position,
    section,
    words,
    text,
    {{ plain('text') }} as plain_text,
    cast(loaded_at as timestamp) as loaded_at
from {{ source('library', 'passages') }}
