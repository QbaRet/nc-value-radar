# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Portfolio project: weekly screener ranking sWIG80 and liquid NewConnect stocks as "temporarily
undervalued". Ranking/classification, not price forecasting. Staged plan in `docs/ROADMAP.md`;
currently at stage 0 (foundations).

## Working agreement

The owner is a junior data scientist using this project to learn.
- Claude owns DevOps/infra: GitHub Actions, Terraform, GCP, Docker, tooling config. Explain each
  change briefly so the owner can follow.
- The owner writes the data/feature/labeling/model/LLM code in `src/`. Guide and review there;
  do not write large chunks unless asked.
- Keep files lean: no filler comments, no boilerplate docstrings, no speculative abstractions.

## Commands

```bash
uv sync                                   # install deps from uv.lock
uv run pytest                             # tests + coverage
uv run pytest tests/test_config.py::test_name   # single test
uv run ruff check . --fix && uv run ruff format .
uv run mypy                               # strict, checks src/ and tests/
pre-commit run --all-files
uv add <pkg> / uv add --dev <pkg>         # never edit uv.lock by hand
```

CI (`.github/workflows/ci.yml`) runs `uv sync --locked`, ruff, mypy and pytest; the lockfile must
be in sync with `pyproject.toml`.

## Architecture

Package `src/nc_value_radar/`, one subpackage per pipeline step:
`ingest` -> `validation` -> `features` -> `labeling` -> `models` -> `serving`, with `llm` producing
announcement-derived features. Settings live in `config.py`.

Target runtime: Cloud Run Jobs triggered by Cloud Scheduler, data in BigQuery/GCS, infra in
Terraform under `infra/`:
- `infra/bootstrap`: applied manually from a laptop. State bucket, APIs, WIF pool,
  `github-deployer` service account and its roles. New GCP services need their API and deployer
  role added here first.
- `infra/terraform`: everything else, applied by `.github/workflows/infra.yml`. Plan is posted as
  a PR comment; apply runs on merge to `main` after approval in the `production` environment.

GitHub Actions authenticates to GCP via Workload Identity Federation only (repo variables
`GCP_WIF_PROVIDER`, `GCP_DEPLOYER_SA`); no service-account keys anywhere.

## Rules that matter for correctness

- Fundamentals must be joined on publication date, not reporting period (look-ahead bias).
- Delisted tickers stay in historical data (survivorship bias).
- Model evaluation is walk-forward with an embargo; results are compared against the rule-based
  baseline and include transaction costs and a liquidity filter.
- Data files (`data/`, parquet, csv, duckdb) are never committed; test fixtures go in
  `tests/fixtures/`.
