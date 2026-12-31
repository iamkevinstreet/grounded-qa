-- A text in the plain form the service compares texts in
-- (backend/src/grounded_qa/core/text.py): plain quote marks and dashes, no
-- Markdown marks, lower case, one space between words. A quote and the
-- passage it is from read the same in it, however either was typed.
{% macro plain(column) -%}
    trim(regexp_replace(
        regexp_replace(
            lower(translate(
                {{ column }},
                chr(8216) || chr(8217) || chr(8220) || chr(8221)
                    || chr(8211) || chr(8212) || chr(160) || chr(8239),
                '''''""--  '
            )),
            '(?m)^\s*(?:[-*]|#{1,6})\s+|\|', ' ', 'g'
        ),
        '\s+', ' ', 'g'
    ))
{%- endmacro %}
