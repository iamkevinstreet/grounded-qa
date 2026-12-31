-- Grain: one row per document: an approved fact sheet, or a made-up sample.
select
    doc_id,
    title,
    publisher,
    url,
    revised,
    cast(retrieved as date) as retrieved_on,
    license,
    sha256,
    sample,
    words,
    {{ plain('text') }} as plain_text,
    cast(loaded_at as timestamp) as loaded_at
from {{ source('library', 'documents') }}
