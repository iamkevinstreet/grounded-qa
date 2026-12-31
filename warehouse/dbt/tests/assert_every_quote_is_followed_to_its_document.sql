-- The service's promise, checked again: every quote of every saved answer is
-- in the passage it cites, word for word, the passage is still the library's,
-- and the document holds it.
select
    citation_key,
    run_id,
    case_id,
    passage_id
from {{ ref('fct_citations') }}
where not (quote_in_passage and passage_in_library and passage_in_document)
