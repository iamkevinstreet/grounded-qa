########################################################################
#                                                                      #
#                               Makefile                               #
#                                                                      #
########################################################################
# Author:            Kevin Street
# Created on:        2026-10-14
# Last modified on:  2026-12-31
#
# One command for each routine task: install, run, dashboard, check,
# test, eval, publish, library, audit, diagrams, build and the warehouse.
# CI runs the same targets. Run them from the repository root, where
# config/config.toml and data/ are found; the warehouse's own targets
# run in warehouse/.

########################################################################
#                                                                      #
#                           Local constants                            #
#                                                                      #
########################################################################
UV := uv run --project backend --no-sync
NPM := npm --prefix frontend
WAREHOUSE := $(MAKE) --no-print-directory -C warehouse
# Our own packages install from git, not PyPI, so the PyPI audit leaves them out.
KDS := kds-args kds-settings kds-logs kds-llm kds-evals kds-standards kds-diagrams
AUDIT_FILE := data/generated/requirements-audit.txt
# Pillow 13.0.0, which only fastembed asks for: ImageMath's integer divide or modulo of INT32_MIN
# by -1 crashes the process (GHSA-rr9w-vmjp-9cg9), and no release mends it yet. Only ImageMath
# reaches that code, and no package installed here imports it: fastembed takes Image, ImageOps
# and ExifTags. Drop this once a mended Pillow is out.
AUDIT_IGNORES := CVE-2026-137940

########################################################################
#                                                                      #
#                            Routine tasks                             #
#                                                                      #
########################################################################
.PHONY: install run api web dashboard check check-backend check-frontend check-warehouse test \
	test-backend test-frontend test-warehouse eval eval-retrieval publish library audit \
	audit-backend audit-frontend audit-warehouse diagrams build warehouse

install:  ## The backend (with the dashboard), the frontend and the warehouse, each from its lockfile
	uv sync --project backend --locked --all-extras
	$(NPM) ci
	$(WAREHOUSE) install

run:  ## The API on :8000 and the web app on :5173 together; Ctrl-C stops both
	$(MAKE) -j2 api web

api:  ## The API alone
	$(UV) python -m grounded_qa.api

web:  ## The web app alone; it proxies /api to :8000
	$(NPM) run dev

dashboard:  ## The evaluation dashboard on :8050
	$(UV) python -m grounded_qa.dashboard

check: check-backend check-frontend check-warehouse  ## Every linter, formatter, type check and the code standard

check-backend:
	$(UV) ruff check backend
	$(UV) ruff format --check backend
	cd backend && uv run --no-sync mypy src tests
	$(UV) kds-standards check .

check-frontend:
	$(NPM) run lint
	$(NPM) run format:check
	$(NPM) run typecheck

test: test-backend test-frontend test-warehouse  ## Every test, offline and deterministic

test-backend:
	cd backend && uv run --no-sync pytest -W error

test-frontend:
	$(NPM) test

eval:  ## The offline evaluation: the stand-in answers every case; no key, no network
	$(UV) python -m grounded_qa.evals.run answers --mode keyword --name offline-keyword
	$(UV) python -m grounded_qa.evals.run retrieval --modes keyword

eval-retrieval:  ## Retrieval in all three modes; needs the local extra
	$(UV) python -m grounded_qa.evals.run retrieval --modes keyword semantic hybrid

publish:  ## After a live run: the figures, the Tableau CSV files and the index the case study reads
	$(UV) python -m grounded_qa.dashboard --export-figures
	$(UV) python -m grounded_qa.evals.export
	$(UV) python -m grounded_qa.evals.index

library:  ## Every passage as the service cuts it, into data/library, for the warehouse to load
	$(UV) python -m grounded_qa.evals.passages

audit: audit-backend audit-frontend audit-warehouse  ## Known vulnerabilities in every locked dependency

audit-backend:
	mkdir -p data/generated
	uv export --project backend --locked --all-extras --all-groups --no-emit-project \
		$(addprefix --no-emit-package ,$(KDS)) --format requirements.txt -o $(AUDIT_FILE) --quiet
	$(UV) pip-audit --strict --require-hashes --disable-pip -r $(AUDIT_FILE) \
		$(addprefix --ignore-vuln ,$(AUDIT_IGNORES))

audit-frontend:
	$(NPM) audit --audit-level=moderate

diagrams:  ## Redraw docs/architecture.svg and docs/flow.svg from docs/diagrams.toml
	$(UV) kds-diagrams docs/diagrams.toml

build:  ## The production web app, in frontend/dist
	$(NPM) run build

check-warehouse:
	$(WAREHOUSE) check

test-warehouse:
	$(WAREHOUSE) test

audit-warehouse:
	$(WAREHOUSE) audit

warehouse:  ## Load the documents, the questions and every run, then build and test every model
	$(WAREHOUSE) load build
