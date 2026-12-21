# ADR-0001: GCP with Cloud Run Jobs and keyless deployment from GitHub Actions

- Status: accepted
- Date: 2026-12-21

## Context

The pipeline runs on a schedule (weekly ranking, daily or weekly ingestion) and is idle the rest
of the time. Data volume is small: a few hundred tickers, daily prices, quarterly fundamentals
and a few dozen announcements a day. The project should cost close to nothing once the student
credits run out, and the repository is public.

Options considered:

1. **Everything in GitHub Actions** (scheduled workflows, data in a bucket). Free for public
   repositories, but mixes CI with production runtime, has no proper data warehouse and caps
   job duration.
2. **GCP: Cloud Run Jobs + BigQuery + Cloud Scheduler.** Pay-per-use, scales to zero, fits the
   free tier at this volume. BigQuery gives SQL over the history and a direct connection to a
   dashboard. Vertex AI covers the LLM part without a separate API key.
3. **A small VM** (any provider). Simple, but always-on cost, manual patching and no
   infrastructure-as-code benefit.

For GitHub-to-GCP authentication:

- **Service account JSON key in a GitHub secret.** Long-lived credential; leaks through logs,
  forks or a compromised action are hard to detect and stay valid until rotated.
- **Workload Identity Federation.** GitHub issues a short-lived OIDC token per workflow run; GCP
  exchanges it for an access token only if the token comes from this repository.

## Decision

Use GCP (option 2) with all resources in `europe-central2` and managed by Terraform. GitHub
Actions is the delivery pipeline only; production workloads run in Cloud Run Jobs.

Authenticate with Workload Identity Federation. The provider's attribute condition restricts it
to `QbaRet/nc-value-radar`, and the deployer service account gets only the roles the current
stage needs.

Split Terraform into two modules: `infra/bootstrap`, applied manually because it creates the
state bucket and the identity federation that CI itself depends on, and `infra/terraform`,
applied by CI with a plan on every pull request and a manual approval before apply.

## Consequences

- No credentials are stored in the repository or in GitHub secrets.
- Adding a GCP service takes two steps: enable the API and grant the deployer role in
  bootstrap (applied locally), then add the resources in the main module (applied by CI).
- Steady-state cost depends on staying within free-tier limits; a budget alert catches
  mistakes such as unbounded BigQuery scans.
- The project is tied to GCP. Pipeline code reads and writes through small storage interfaces
  so that local runs (DuckDB/Parquet) and tests do not need cloud access.
