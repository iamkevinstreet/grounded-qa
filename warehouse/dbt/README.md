# dbt

One dbt project, built in DuckDB. Run it through `python -m pipelines dbt <command>`, which points
`profiles.yml` at the warehouse the loaders used; `make build` and `make docs` do.

| Folder | Layer | Built as |
| --- | --- | --- |
| `models/staging/` | One view per raw table, `stg_<source>__<table>`: renamed and cast, texts put in the plain form they are compared in, nothing joined | Views in `staging` |
| `models/intermediate/` | Each question's kind, the passages that hold its evidence, each quote followed to its document, and every score worked out again | Views in `intermediate` |
| `models/answers/` | The mart: `fct_`, `dim_` and `rpt_` tables, each with an enforced contract, in the `answers` group, public | Tables in `answers` |
| `seeds/` | `question_kinds`, the word for each kind of question; `answer_key_changes`, each change to the key that can turn a score; `stated_results`, the results the README states | Tables in `reference` |
| `macros/` | The schema names, a surrogate key, `plain`, the service's plain form of a text, and two generic tests: a unique combination of columns, and a value between two bounds | |
| `tests/` | Every quote followed to its document, every score against the published one, every run's figures against its answers, every stated result, and no passage of a document held back | |

The code standard allows this folder one level more than the repository's root, as a project of its
own, so the published mart sits in a folder directly under `models/`, beside the staging and
intermediate layers.

Each source's raw tables are declared in `models/staging/_<source>__sources.yml`, with a freshness
limit, so `make freshness` reports how long ago each was loaded. The mart's YAML gives each table's
grain and its columns with their types, which the contract enforces; unit tests check a question's
kind, a quote's place, an answer's markers and the six ways a question can end on hand-written rows.
Anonymous usage reporting and the version check are off in `dbt_project.yml`.

`profiles.yml` also names a Databricks and a Snowflake target, which come with the project template.
Nothing here has been built on either, and `plain` is written for DuckDB.
