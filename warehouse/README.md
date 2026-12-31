# Grounded Q&A warehouse

[![ci](https://github.com/iamkevinstreet/grounded-qa/actions/workflows/ci.yml/badge.svg)](https://github.com/iamkevinstreet/grounded-qa/actions/workflows/ci.yml)
[![daily](https://github.com/iamkevinstreet/grounded-qa/actions/workflows/daily.yml/badge.svg)](https://github.com/iamkevinstreet/grounded-qa/actions/workflows/daily.yml)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](../LICENSE)

Every answer of the Q&A scored again from the raw files, down to the passage and the fact sheet each
quote is from: dlt loads the library and the evaluations, dbt models them, and Airflow schedules both.

These are the repository's data layers, in a folder of their own beside the app. Run every command
below from this folder.

## In the blueprint

Every project follows the same seven layers, and fills only the ones its problem needs.

| Layer | Here |
| --- | --- |
| Sources | The repository's own files: 22 fact sheets and two made-up samples, the passages the service cuts from them, the 56 questions with their answer key, and every saved run |
| Ingestion | dlt: each document checked against its SHA-256 before a row is made; the library and the answer key written whole, the runs merged on their keys |
| Storage | `raw_library` and `raw_evaluations` in one DuckDB file |
| Modeling | Staging and intermediate views, then the `answers` mart, every table under a contract |
| Serving | The mart, and the dbt docs site with its lineage graph |
| Intelligence | Upstream, in the app: the search, the answers and the quote check |
| Product | Not yet: the case study's charts read the run files themselves |

## Status

| | |
| --- | --- |
| Works today | Both loads and the build on DuckDB: 13 staging and 7 intermediate views, 13 tables, 3 seeds, 4 unit tests and 247 data tests. The three DAGs run end to end through Airflow 3.4. 21 offline tests |
| Measured | The 392 answers of the 7 saved runs, scored again in SQL: 2,090 of 2,094 published scores come to the same value, and the other 4 are one question whose answer key was made stricter after its runs. All 772 quotes are in the passage they cite, word for word, and every passage is in its document |
| Every day | The `daily` workflow runs each DAG end to end through Airflow and keeps the warehouse and its docs as an artifact for 30 days |
| Not run | Databricks and Snowflake. Their settings and adapters come with the project template, and no job here uses them |
| Next | The next live run: once its file is committed, the daily load takes it in |

## Why score the answers again

The evaluation in `backend/` scores each answer as it is given, in Python, and saves the scores
beside it. The figures on the case study rest on them. Here the same rules are written a second
time, in SQL, over the raw texts: the answer, the key, the passages the model was shown and the
quotes it gave. When two separate readings of the same files agree on 2,090 scores, neither has a
slip the other lacks. When a rule or the key changes later, the build says which published scores
no longer hold, and `fct_scores` keeps both values.

It also follows each quote to its source. A quote has to be in the passage it cites, word for word;
the passage has to be the one the service cuts today; and the document has to hold it, and be the
one its SHA-256 was taken from.

## Quick start

You need [uv](https://docs.astral.sh/uv/). Nothing else: no key, no account, no server.

```bash
make install   # the locked environment
make load      # the documents, their passages, the questions and every saved run
make build     # every seed, model, contract, unit test and data test, on DuckDB
make docs      # the dbt docs site with its lineage graph, in dbt/target/static_index.html
make test      # 21 tests, offline (4 of them skipped without install-airflow)
make check     # lint, format and strict types; the repository's root runs the code standard
```

To run the DAGs through Airflow, `make install-airflow` then `make dags-test`.

## The mart

| Model | One row per |
| --- | --- |
| `fct_answers` | Run and question: how it ended (right, missed a fact, refused wrongly and so on), its scores, time and cost |
| `fct_scores` | Answer and score: as the run published it, and as the texts give it |
| `fct_citations` | Quote: whether it is in its passage, the passage in the library, and the library's document behind both |
| `fct_shown_passages` | Passage the model was shown: its rank, whether it held evidence, whether the answer cited it |
| `fct_searches` | Question and measure of a run of search alone, by way of searching |
| `fct_runs` | Saved run: its model, its cost, how many answers ended right |
| `dim_documents`, `dim_passages`, `dim_questions` | Document, with whether the guard holds it back; passage; question, with its kind |
| `rpt_run_results` | Run and figure: as published, from its answers, and by the key as it stands today |
| `rpt_endings_by_kind` | Run, kind of question and ending |
| `rpt_document_use` | Document: how much of it the live runs were shown and cited |
| `rpt_search_modes` | Run of search alone, way of searching and kind of question: recall and mean reciprocal rank |

## What the build refuses

Each of these is a test in [`dbt/tests/`](dbt/tests/), and any one of them fails the build:

- a quote that is not in the passage it cites, or a passage that is not in its document;
- a published score the texts do not give, unless the answer key changed after the run;
- a figure of a run's summary that is not its answers' own;
- a result the [README](../README.md#results) states that the mart does not come to;
- a passage of a document the guard holds back, shown to the model or cited.

## Design

- **The files are the source.** The app writes its runs to `data/evals/results/` and its sources sit
  in `data/sources/`, so the load reads both as they are committed and needs no key and no network.
- **The app cuts the passages.** `make library`, at the root, writes every passage with the service's
  own code, and a backend test fails when a source, a sample or the limit changed and the file was
  not written again. A second copy of the cutting rules here could drift; the file cannot.
- **Whole or added.** A passage that is no longer cut, or a wording taken out of the answer key, must
  be gone from its table, so those tables are written whole. A saved run never changes, so runs
  merge on their keys: loading them twice changes nothing.
- **One plain form.** Texts are compared in lower case, with plain quote marks and dashes and no
  Markdown marks, as the service compares them. The `plain` macro is that rule in SQL.
- **The key has a history.** `answer_key_changes` lists each change that can turn a score. A run
  scored before the change keeps the score it published, and the mart shows both.

## Configuration

Every setting is in [`config/config.toml`](config/config.toml), at its default, and a test keeps it
equal to the defaults in code. A load to DuckDB needs no secret. See
[`config/README.md`](config/README.md).

## Testing

`make test` runs 21 tests with no network: every committed document against its hash, a changed one
refused by name, a document without its provenance refused; the answer key's rows; the run files
told apart from what lies beside them; a load done twice; the settings, the command, and the DAGs as
Airflow parses them. One test builds everything on the committed files and holds the mart against the
CSV files the app writes for Tableau: every question's ending and every quote.

## Project layout

| Path | What it holds |
| --- | --- |
| `pipelines/` | The two dlt sources, the raw contract, and `python -m pipelines`, which the Makefile, CI and the DAGs run |
| `dbt/` | The dbt project: staging, intermediate and the mart, seeds, macros and tests ([`dbt/README.md`](dbt/README.md)) |
| `dags/` | The Airflow 3 DAGs ([`dags/README.md`](dags/README.md)) |
| `config/` | Every setting and the secrets template ([`config/README.md`](config/README.md)) |
| `tests/` | The tests, offline |
| `data/` | Only `generated/`, ignored: the warehouse, dlt's state, Airflow's home ([`data/README.md`](data/README.md)) |

The files it loads are the repository's own: [`data/sources/`](../data/sources/README.md),
[`data/samples/`](../data/samples/README.md), `data/library/` and `data/evals/`
([`data/README.md`](../data/README.md)).

## Changelog and license

[CHANGELOG.md](../CHANGELOG.md). Apache 2.0: see [LICENSE](../LICENSE) and
[NOTICE](../NOTICE). Security reports: [SECURITY.md](../SECURITY.md).
