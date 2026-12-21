# nc-value-radar

[![CI](https://github.com/QbaRet/nc-value-radar/actions/workflows/ci.yml/badge.svg)](https://github.com/QbaRet/nc-value-radar/actions/workflows/ci.yml)
[![Infra](https://github.com/QbaRet/nc-value-radar/actions/workflows/infra.yml/badge.svg)](https://github.com/QbaRet/nc-value-radar/actions/workflows/infra.yml)

Weekly screener that ranks sWIG80 and liquid NewConnect stocks by how likely they are to be
*temporarily* undervalued. It does not forecast prices. It combines valuation and market
features with LLM-scored ESPI/EBI company announcements in a gradient-boosted ranking model.

**Status:** stage 0 of 5 (infrastructure and delivery pipeline) is complete; data ingestion is
next. See [docs/ROADMAP.md](docs/ROADMAP.md).

## Architecture

```mermaid
flowchart LR
  subgraph GitHub
    PR[Pull request] --> CI[CI: ruff, mypy, pytest, terraform validate]
    PR --> Plan[terraform plan<br/>posted as PR comment]
    Main[Merge to main] --> Gate{Manual approval<br/>production env}
    Gate --> Apply[terraform apply]
  end

  subgraph GCP ["GCP (europe-central2)"]
    AR[(Artifact Registry)]
    BQ[(BigQuery)]
    GCS[(GCS: Terraform state)]
    Jobs[Cloud Run Jobs:<br/>ingest, features, predict]:::planned
    Sched[Cloud Scheduler]:::planned
    LLM[Vertex AI:<br/>announcement scoring]:::planned
    Sched -.-> Jobs
    Jobs -.-> BQ
    LLM -.-> BQ
  end

  Plan -- Workload Identity Federation --> GCS
  Apply -- Workload Identity Federation --> AR
  Apply --> BQ

  classDef planned stroke-dasharray: 5 5
```

Dashed boxes are planned for later stages.

## Delivery pipeline

- Every change goes through a pull request; `main` is protected and requires the `lint`,
  `test` and `terraform` checks.
- Infrastructure is Terraform. Pull requests touching `infra/terraform` get a plan comment;
  merging to `main` runs `apply` after manual approval in the `production` environment.
- GitHub Actions authenticates to GCP with short-lived OIDC tokens (Workload Identity
  Federation). The repository holds no credentials, and only this repository can assume the
  deployer service account. See [ADR-0001](docs/adr/0001-gcp-and-keyless-deployment.md).
- `infra/bootstrap` (state bucket, APIs, identity federation, deployer permissions) is applied
  once from a workstation; everything else is applied by CI.
- Dependabot keeps Python packages, GitHub Actions and Terraform providers up to date.

## Development

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
pre-commit install
uv run pytest
uv run ruff check . && uv run mypy
```

## Repository layout

| Path | Contents |
|---|---|
| `src/nc_value_radar/` | Pipeline code: `ingest`, `validation`, `features`, `labeling`, `models`, `llm`, `serving` |
| `infra/bootstrap/` | One-time GCP setup |
| `infra/terraform/` | Infrastructure managed by CI |
| `docs/adr/` | Architecture decision records |

## Disclaimer

Educational project. Nothing here is investment advice.
