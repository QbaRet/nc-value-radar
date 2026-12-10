# Roadmap

| Stage | Scope | Done when |
|---|---|---|
| 0. Foundations | uv, pre-commit, CI, branch protection, GCP bootstrap via Terraform, Workload Identity Federation | PRs are gated by CI; `terraform plan` is posted on infra PRs; no keys in the repo |
| 1. Data | Universe incl. delisted tickers, daily prices (stooq), fundamentals with publication dates, schema validation, scheduled ingest on Cloud Run | Point-in-time dataset in BigQuery refreshed on schedule |
| 2. Baseline | Valuation vs. sector and own history, drawdown, momentum, liquidity filter; rule-based ranking; dashboard and weekly report | Ranking published weekly |
| 3. ML | Label definition, LightGBM, walk-forward validation with embargo, cost-aware backtest, MLflow, retraining workflow with a quality gate | Model beats the stage-2 baseline out of sample, or the gap is documented |
| 4. GenAI | ESPI/EBI ingest, LLM structured extraction (event type, tone, materiality), hand-labelled eval set, eval workflow on prompt changes, ablation | LLM features evaluated and their contribution measured |
| 5. Polish | Drift monitoring, model card, README results, ADRs | Project is self-explanatory to an outside reader |

## Known pitfalls

- Look-ahead bias: fundamentals are usable only from their publication date.
- Survivorship bias: delisted companies stay in the history.
- Illiquidity: "cheap" signals on untradeable stocks are filtered out before ranking.
- Scraped data is not committed to the repo.
