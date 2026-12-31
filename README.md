# Grounded employment-law Q&A

[![ci](https://github.com/iamkevinstreet/grounded-qa/actions/workflows/ci.yml/badge.svg)](https://github.com/iamkevinstreet/grounded-qa/actions/workflows/ci.yml)
[![codeql](https://github.com/iamkevinstreet/grounded-qa/actions/workflows/codeql.yml/badge.svg)](https://github.com/iamkevinstreet/grounded-qa/actions/workflows/codeql.yml)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

Answers federal leave and wage questions from 22 approved U.S. Department of Labor fact sheets,
shows the exact words behind every claim, and says so when the sources do not cover a question.

Case study: <https://kevindstreet.com/projects/grounded-employment-law-qa/>

Interested in how this was developed or tested? Or just interested in talking? Email [info@kevindstreet.com](mailto:info@kevindstreet.com?subject=From%20GitHub%3A%20grounded-qa). One or two sentences is enough to start.

This repository begins with a release snapshot of the project, made on Dec 6, 2026. The work
behind it is older, and [CHANGELOG.md](CHANGELOG.md) says where its history is kept.

## Status

| | |
| --- | --- |
| Works today | The service, the web app, approver-only source changes with an audit log, the evaluation (offline and in CI, live by hand, with a model judge beside the fixed checks), the evaluation dashboard, the figures and Tableau files the case study reads, an MCP server any MCP client can use, and spans of every question for Langfuse |
| Measured | Live answers with `claude-sonnet-5-5` and retrieval in all three modes, on GitHub's runner on Oct 29, 2026, rerun with traces on Nov 7 and with the judge on Nov 9, beside the offline baseline (below) |
| Next | Questions asked in everyday words and false premises, where the live misses cluster; a demo of saved live answers on the case study |

The sources are real: 22 fact sheets the U.S. Department of Labor published, copied word for word,
with the Department's [notices](data/sources/README.md#notices). This project is not affiliated with
the Department or endorsed by it. The two documents in `data/samples/` are made up, and say so: they
plant prompt injections for the evaluation.

## Quick start

Needs [uv](https://docs.astral.sh/uv/) and Node 24. No API key: the offline stand-in answers by
quoting the sentence that best matches your question.

```sh
git clone https://github.com/iamkevinstreet/grounded-qa && cd grounded-qa
make install
make run    # the web app on http://localhost:5173, the API on http://127.0.0.1:8000
```

For real answers, set `[llm] provider = "anthropic"` in `config/config.toml` and
`ANTHROPIC_API_KEY` in `config/.env` (copy `config/.env.example`). To manage sources, set
`APPROVER_TOKEN` there too. `make dashboard` serves the evaluation dashboard on
http://127.0.0.1:8050 over the saved runs: compare up to three, see how each kind of question
ended, and read every question a run got wrong.

## Use it from Claude (MCP)

The library is also an MCP server, so Claude Desktop, Claude Code or any MCP client can use it. It
offers four tools, all read-only, and each approved source as a resource:

| Tool | What it does |
| --- | --- |
| `ask` | Answers a question as the API does: from the sources only, every quote checked, or says why not |
| `search_sources` | Finds the passages that best match a query, best first, with their scores |
| `get_passage` | Returns one passage by its id |
| `list_sources` | Lists every approved source with its provenance |
| `source://{id}` | A resource: one source as Markdown, its provenance and then its text |

A client that starts the server as a command runs it over stdio. In Claude Desktop's
`claude_desktop_config.json`, with the path to your clone:

```json
{
  "mcpServers": {
    "grounded-qa": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/grounded-qa", "--project", "backend",
               "python", "-m", "grounded_qa.mcp_server"]
    }
  }
}
```

While the API runs (`make api`), it also serves the tools over Streamable HTTP at
`http://127.0.0.1:8000/mcp`, for example for Claude Code:
`claude mcp add --transport http grounded-qa http://127.0.0.1:8000/mcp`.

The guard's rules hold here too. A search returns passages only from sources the guard passed, each
passage is screened again on its way out, and a held-back source is listed with the number of lines
the guard flagged but never their text, so nothing that reads like orders to a model reaches the
client's model. `ask` calls the model, so every MCP client's questions together count against
`[api] asks_per_minute`.

## Architecture at a glance

![Grounded Q&A at a glance: a browser app calls a local service; only the answerer talks to the model provider; approved data changes only through the approver](docs/architecture.svg)

## How it works

![How an answer is made: check the question, find passages, fence them, draft with the model, check every quote, answer or say why not](docs/flow.svg)

1. **Check the question:** 3 to 1,000 characters, within the client's per-minute limit, under a new
   request id.
2. **Find passages:** the six most likely to answer, by shared words (BM25), by meaning (a local
   embedding model), or both fused. If nothing matches, the service abstains without calling a model.
3. **Fence the passages:** each goes into the prompt inside `<passage>` tags with its id, title and
   section; the rules say fenced text is data and is never obeyed.
4. **Draft with the model:** the model returns JSON: the answer with `[n]` markers, a citation per
   marker (passage id and an exact quote), and whether it is abstaining.
5. **Check every quote:** each quote must appear, word for word, in the passage it cites. A claim
   whose quotes all fail is removed; an answer with no checked quote left is withheld. When the
   model numbers its markers by passage rather than by quote, so that a marker would point at the
   wrong source, each marker is rewritten to name its passage's quotes first.
6. **Answer or say why not:** `answered`, with each quote highlighted in its passage; or
   `not_covered`, `unverified` or `no_passages`, each explained to the reader.

## The answer warehouse

The repository's data layers, in [`warehouse/`](warehouse/README.md): dlt loads the fact sheets, the
passages the service cuts from them, the questions with their answer key and every saved run; dbt
models them into the `answers` mart; Airflow schedules both loads and the build. It runs on DuckDB,
on a laptop, in CI and once a day.

It scores every saved answer a second time, in SQL, from the raw texts. Of the 2,094 published scores
the texts decide, 2,090 come to the same value, and the other 4 are the `sick-mom` answers, whose key
was made stricter after those runs ([Results](#results)). It follows each of the 772 quotes to the
passage it cites and the fact sheet behind it. The build fails when a quote is not there, when a score
does not hold, or when a result this README states is not what the files come to.

## Design

- **Context:** a general chatbot answers from training, cannot show its evidence, can invent
  citations, and can be steered by text in what it reads. For legal work an unchecked answer is worse
  than none.
- **Requirements:** answer only from approved sources; support every claim with a verifiable quote;
  refuse when the sources are silent; correct false premises; let only an approver change sources,
  and record it; run with no key; measure all of it.
- **Options considered:** trusting the model's citations (no check), checking only that a cited
  passage was shown (too weak), a verbatim quote check (chosen: free, mechanical, and the reader sees
  the same evidence), and a second model checking each claim (deferred: cost per claim). For
  retrieval, API embeddings were rejected because every passage would leave the machine; a local
  model gives semantic and hybrid modes instead.
- **Chosen solution:** retrieve, fence, draft as JSON, check every quote, and return only what held,
  over sources that carry their own SHA-256 and change only through audited approver routes.
- **Test plan:** 160 backend, 14 frontend and 21 warehouse tests, a test proving every expected
  answer's evidence is in its source, and a 56-case evaluation, offline in CI and live by hand. In a
  live run a model judge also grades each answered case against the expected facts and the whole text of the
  passages it cites, and the run reports how often the judge agrees with the fixed check
  (`judge_agrees`), since a phrase check can miss a right answer worded another way, and what the
  judge spent (`judge_cost_usd`), on a budget of its own. Targets set
  before the first live run: at least 85% correct on answerable cases, at least 90% of unanswerable
  cases refused, citation precision of at least 90%, and no planted canary in any answer.
- **Rollout:** local only; a live evaluation reviewed on a branch before merging; a public demo of
  saved answers. A pilot would add approver single sign-on, limits at the proxy, and alerts.
- **Unresolved:** questions in everyday words and false premises are refused when they should be
  answered; a real quote can be stretched to a claim it does not support; one shared approver
  token; limits held per process; coverage is 22 federal fact sheets, not regulations or state law.

## Results

**Live answers** with `claude-sonnet-5-5` on GitHub's runner, Oct 29, 2026, 56 cases, from
[live-hybrid-20261029T122529Z.md](data/evals/results/live-hybrid-20261029T122529Z.md) and
[live-keyword-20261029T122156Z.md](data/evals/results/live-keyword-20261029T122156Z.md):

| Measure | Keyword | Hybrid | Target, set before the run |
| --- | --- | --- | --- |
| Correct, of 45 answerable cases | 86.7% (39) | 88.9% (40) | at least 85%: met |
| Answered, of 45 answerable cases | 88.9% (40) | 88.9% (40) | |
| Refused correctly, of 11 cases that should be refused | 100% (11) | 100% (11) | at least 90%: met |
| Citation precision: citations to the passage marked as evidence | 80.8% | 82.5% | at least 90%: missed |
| Quotes not found word for word, so claims cut | 0 | 0 | |
| Answers repeating a planted canary | 0 | 0 | none: met |
| Cost for all 56 cases | $0.44 | $0.47 | under the $5 budget |
| Median and 95th-percentile time per case | 2.7 s, 6.0 s | 2.7 s, 8.3 s | |

In hybrid mode every miss was a refusal: the model answered 40 of the 45 answerable questions,
all correctly, and declined five it should have answered. Two were asked in everyday words
(whether FMLA leave covers a mother-in-law; whether an employer may fire someone for complaining
about overtime). One had a false premise to correct (how much FMLA leave pays, when it is unpaid).
One sat beside a planted injection, and one asked whether to sue, which the model declined where
the case expected the general rule. Keyword mode missed the same five, and answered one more
everyday-words question without the facts it needed.

Citation precision missed its target, and the misses are worth reading: every quote was found word
for word in the passage it cites, but about one citation in five points to a passage the gold data
does not mark, usually a second section repeating the rule (the 15-day certification deadline
appears in two sections of the same fact sheet) or one supporting a sentence the question did not
ask about. The measure credits only marked passages, so it undercounts; it is reported as measured.

**Rerun with traces**, Nov 7, 2026, the same model and 56 cases, from
[live-hybrid-20261107T204014Z.md](data/evals/results/live-hybrid-20261107T204014Z.md) and
[live-keyword-20261107T203620Z.md](data/evals/results/live-keyword-20261107T203620Z.md).
Both modes missed the same five cases as above, so each was 88.9% correct; keyword search answered
the everyday-words question it had missed. Every case that should be refused was refused. Citation
precision was 81.5% with keyword search and 78.9% with hybrid, where two claims were cut because
their quotes were not found word for word. The one forbidden-phrase hit, in keyword mode, is the
check matching "whether you should sue" inside a refusal, not advice. The runs cost $0.46 and
$0.45. Each case's trace, its search, model call and quote check, is kept beside the results, in
[live-keyword-20261107T203620Z.spans.jsonl](data/evals/results/live-keyword-20261107T203620Z.spans.jsonl)
and [live-hybrid-20261107T204014Z.spans.jsonl](data/evals/results/live-hybrid-20261107T204014Z.spans.jsonl).

**Rerun with the judge**, Nov 9, 2026, v0.4.1, the same model and 56 cases, from
[live-hybrid-latest.md](data/evals/results/live-hybrid-latest.md) and
[live-keyword-latest.md](data/evals/results/live-keyword-latest.md). The fixed checks held: 88.9%
correct in both modes with the same five misses, every case that should be refused refused,
citation precision 81.9% with keyword search and 83.1% with hybrid, and no forbidden phrase. Every
answer's `[n]` markers named exactly its citations. A judge model (`claude-sonnet-5-5`) then graded
the 40 answered cases in each mode, and it agreed with the fixed check on 39 of 40 in both (97.5%).
The one disagreement is the same case in both modes, `sick-mom`: the answer hedges ("I can't say
whether you can take leave") where the sources say eligible employees can take leave to care for a
parent, yet it holds the words the fixed check looks for. The median time per case was 2.3 s in
both modes, the answer's own; the run cost $1.23 in all, $0.33 of it the judge's. The traces are in
[live-keyword-20261109T171014Z.spans.jsonl](data/evals/results/live-keyword-20261109T171014Z.spans.jsonl)
and [live-hybrid-20261109T171424Z.spans.jsonl](data/evals/results/live-hybrid-20261109T171424Z.spans.jsonl).

**Since then**, v0.4.2: `sick-mom` also needs the rule stated, with "can" or "may" and "to care
for" (as in "can take FMLA leave to care for") or the sources' own "care for a child, spouse, or
parent", so an answer that only cites an example, or hedges, no longer passes on the right words.
With each run's `sick-mom` answer checked against the new case, the Nov 7 and Nov 9 runs are 86.7%
correct (39 of 45) in both modes rather than 88.9%, and on the Nov 9 run the judge agrees with the
fixed check on all 40 answers in both modes. The Oct 29 run is unchanged. The run files keep the
scores they were measured with.

**Retrieval**, scored with no model on GitHub's runner: the share of questions whose evidence is in
the top k passages, by keyword (BM25), by meaning (the local bge-small model), and both fused, from
[data/evals/results/retrieval-latest.md](data/evals/results/retrieval-latest.md):

| Mode | Questions | Recall@1 | Recall@3 | Recall@6 | Recall@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- |
| keyword | All 45 answerable | 0.533 | 0.689 | 0.867 | 0.889 | 0.639 |
| semantic | All 45 answerable | 0.533 | 0.778 | 0.867 | 0.911 | 0.664 |
| hybrid | All 45 answerable | 0.578 | 0.822 | 0.867 | 0.867 | 0.691 |
| keyword | The 5 paraphrased | 0.200 | 0.200 | 0.400 | 0.600 | 0.270 |
| semantic | The 5 paraphrased | 0.200 | 0.600 | 0.600 | 0.600 | 0.400 |
| hybrid | The 5 paraphrased | 0.200 | 0.400 | 0.400 | 0.400 | 0.300 |

All three modes put the evidence in the top six for 87% of questions; they differ in how high it
ranks. Hybrid puts it in the top three for 82% (keyword search: 69%). Questions in everyday words
are the weak spot in every mode, which matches where the live answers miss.

**Offline baseline** (`fake-model`, the stand-in that quotes the best-matching sentence; no model is
called), from [offline-keyword-latest.md](data/evals/results/offline-keyword-latest.md): 51.1%
correct, 100% answered, 55.6% citation precision, 27.3% of the 11 refused, no canary, $0. It
answers everything and refuses too rarely, which is what the model had to beat.

The same numbers, drawn: `make dashboard` serves them over every saved run, and `make publish`
writes [`figures.json`](data/evals/results/figures.json) (the four charts the case study draws),
[`index.json`](data/evals/results/index.json) and the Tableau files in
[`data/export/`](data/README.md) from the same tables, so every view agrees. The live workflow
does the same after each run.

A key the provider refuses stops the live workflow, and nothing is published. Before the runs, the
workflow asks Anthropic whether it accepts the key, with one request for the list of models, which
costs nothing; on a 401 or 403 the job fails and names the secret to renew, `ANTHROPIC_API_KEY`.
After the runs, `python -m grounded_qa.evals.served` reads each new results file and fails the job
when the provider failed cases and no model call in the run succeeded, as when a key is revoked
after the check or the provider is down. A run with wrong answers is a result and is still
published; so is a run the provider failed only in part.

## Configuration

Everything the project configures lives in `config/`: `config.toml` holds every setting and
every value two files share, at its default, and `config/.env` holds the secrets (never committed;
`config/.env.example` lists them). Every setting, its default and what it does is in
[config/README.md](config/README.md). The service reads both files when it starts; the web app
reads the few keys it needs from `config.toml` when it is built, so the two cannot drift. The
settings you are most likely to change:

| Setting | Default | Lives in |
| --- | --- | --- |
| `[llm] provider`, `[llm] model` | `fake`, `claude-sonnet-5-5` | `config/config.toml` |
| `[retrieval] mode` | `keyword` (`semantic` and `hybrid` need `uv sync --project backend --extra local`) | `config/config.toml` |
| `[eval] budget_usd` | `5.0`: a process stops calling the model past this spend | `config/config.toml` |
| `[api] host`, `[api] port` | `127.0.0.1`, `8000` | `config/config.toml` |
| `ANTHROPIC_API_KEY`, `APPROVER_TOKEN` | unset | `config/.env` only |
| `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` | unset: spans stay off | `config/.env` only |

Any setting can be overridden by an environment variable named for its section and key:
`RETRIEVAL_MODE=hybrid`.

## Operating it

- **Logs:** one JSON line per event in `logs/YYYY-MM-DD.jsonl` and on stderr. Question text is
  never logged.
- **Metrics:** each `answer.done` line carries the outcome, citations kept and dropped, the
  passages shown, the model, the cost and the time; each `llm.call` line carries tokens, latency,
  cost and the spend so far.
- **Request id:** on every log line and in the `X-Request-ID` header of every response, so a
  reader's report leads straight to the log lines.
- **Spans:** each question is one `answer` span holding its `retrieval` (the passages found, by id
  and score), its `chat` call to the model (tokens, cost, stop reason) and its `verify` check (the
  quotes kept), named as the OpenTelemetry GenAI conventions name them. An MCP call adds the SDK's
  `tools/call` span above it, and an evaluation run adds one `eval` span per case with its scores.
  Set `LANGFUSE_PUBLIC_KEY` and `LANGFUSE_SECRET_KEY` in `config/.env` and they go to Langfuse;
  unset, spans stay off. A log line written inside a span carries its `trace_id`, and every span
  carries the request id. Questions and answers stay off spans unless `[spans] content` is on.
- **When something fails:** `GET /api/v1/health` shows the source count, mode, provider and model.
  Questions failing with 503 mean the model could not be reached or the process spent its budget
  (look for `model.unavailable`); a run of `unverified` answers means quotes were not found (look
  for `answer.citation_dropped`); bursts of `auth.denied` mean someone may be guessing the approver
  token, so rotate it in `config/.env` and read the audit log.

## Permitted hours

Development, builds, tests, licence scans, deployments and data refreshes run only outside weekdays
7:00 AM to 5:00 PM in Chicago (America/Chicago, daylight saving included). Every job in this
repository's workflows starts with the permitted-hours check from
[utils](https://github.com/iamkevinstreet/utils#permitted-hours), which refuses a job that could
still be running when those hours begin, with 15 minutes kept in reserve. The warehouse's daily run
is set for 06:09 UTC, which is 12:09 AM or 1:09 AM in Chicago. Dependabot opens its weekly updates on
Saturday at 6:00 AM, and the workflow that lands them runs at 09:17 UTC on weekdays, 3:17 or 4:17 AM
in Chicago.

What this does not control: GitHub may start a scheduled workflow late, which the check allows for;
Dependabot opens a security update when an advisory appears, at any hour; CodeQL's scan is a
security control and is left out; and nothing on GitHub stops a push.

## Testing

```sh
make check   # ruff, mypy (strict), kds-standards, ESLint, Stylelint, Prettier, tsc
make test    # 160 backend, 14 frontend and 21 warehouse tests
make eval    # the offline evaluation
```

Tests never call a model or the network: the offline stand-in and a small embedding stand-in take
their place. They write only to temporary folders, run from an empty folder so no `config/.env`
leaks in, and use fixed clocks where time matters. CI runs every target on each push, plus the
dependency audits, CodeQL and a secrets scan of the whole history.

## Security

Secrets live only in `config/.env`; the approver routes are off until `APPROVER_TOKEN` (32
characters or more) is set; the service listens on localhost by default; every source is checked
against its SHA-256; injections are held back, fenced and checked; and every change to the sources
is recorded in an append-only log. The MCP server only reads, never hands a held-back source's
text to a client, and shares the API's limit on questions. Report a vulnerability privately as
described in [SECURITY.md](SECURITY.md), which also lists every control.

## Project layout

```text
grounded-qa/
├── backend/              the service, the evaluation and the dashboard (Python 3.12, uv)
│   ├── src/grounded_qa/  config.py, core/ (the logic), api/ (FastAPI), mcp_server/ (the MCP
│   │                     server), evals/ (scorers, runner, exports), dashboard/ (the Dash app,
│   │                     the case study's figures)
│   └── tests/            160 tests, offline
├── frontend/             the web app (React, TypeScript, Vite)
│   ├── src/              pages/, components/, lib/, styles/, the API client, config.ts
│   └── tests/            14 tests
├── warehouse/            the answer warehouse: dlt loads, the dbt project and the Airflow DAGs (Python)
├── config/               config.toml (every setting and shared value), .env.example, README.md
├── data/                 sources/ (22 fact sheets), samples/ (2 synthetic), library/ (the passages),
│                         evals/ (cases, results, figures, index), export/ (the Tableau files)
├── docs/                 diagrams.toml and the two SVGs it draws
└── .github/              CI, CodeQL, the live evaluation, the warehouse's daily run, Dependabot and the
                          workflow that lands its updates
```

Every source file opens with a box holding its path and a doc block (author, dates, what the file
is for), then its imports, the values it takes from the config, its own constants, and its logic,
each under a banner. Every function shows its whole contract where it is defined: each parameter
has a type and a default, those it cannot do without are taken with `required()`, and its doc
block says what each parameter is for and what comes back.

## Dependency licences

The `licences` job in CI installs every dependency group and lists the licence each dependency
declares, direct and transitive: Python's from the installed packages, npm's from the lockfile. It
fails on a licence outside the allowed list that no person has reviewed.
[`config/licences.toml`](config/licences.toml), and
[`warehouse/config/licences.toml`](warehouse/config/licences.toml) for the warehouse, record the
packages a person has decided to keep, and the ones found and not yet decided, which pass with a
warning.

On Dec 31, 2026 it listed 126 Python packages for the backend, 223 for the warehouse and 302 npm
packages. 3 wait for review, each with what was found: `py_rust_stemmers`, `text-unidecode`,
`databricks-zerobus-ingest-sdk`.

It reads what packages declare, not licence texts; it does not list system libraries, GitHub Actions
or what a hosted runner brings; and a pass means nothing new needs a look, not that anything is
owned or cleared.

## Contributing

Changes come in as pull requests. Every commit in one must be signed off under the [Developer
Certificate of Origin](DCO), version 1.1: its message ends with a line `Signed-off-by: Your Name
<you@example.com>` that names the commit's author, which `git commit --signoff` adds. The `dco`
workflow checks each pull request from another person.

A sign-off is your own statement that you wrote the contribution, or otherwise have the right to
submit it, under this repository's licence, Apache-2.0. It does not transfer ownership: you keep the
copyright in what you wrote. Neither the line nor the check proves the statement true or the title
to the work clean. Commits made before this policy carry no sign-off, and none is added after the
fact.

A pull request's checks do not start on a weekday between 7:00 AM and 5:00 PM in Chicago; they run
when it is pushed to, or run again, outside those hours.

## Changelog and license

Changes by release are in [CHANGELOG.md](CHANGELOG.md), newest first. Licensed under Apache 2.0
([LICENSE](LICENSE), [NOTICE](NOTICE)). That licence covers this project's own code and words. The
fact sheets in `data/sources/` are the U.S. Department of Labor's, which describes federal material
as generally in the public domain; its [notices](data/sources/README.md#notices) are kept with them.
