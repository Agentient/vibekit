# DevOps — research source map

This is a research-routing map, not a dated factual snapshot. Resolve vendor,
platform, and benchmark sources at run time, and cite the edition or year when
the source changes periodically.

Covers: CI/CD, observability, release management, platform engineering.

## Primary sources to check first

- DORA / State of DevOps reports for benchmark metrics — cite the year, they
  update annually and last year's numbers get stale fast.
- CI/CD vendor docs directly (GitHub Actions, GitLab) over blog tutorials.
- CNCF landscape for observability and platform-engineering tooling.
- When the active platform is Google Cloud, use its current SRE books and site
  for reliability practices.

## Common pitfall categories

- Deploy pipeline treated as an afterthought built after the application,
  instead of designed alongside it.
- Rollback path that exists in the runbook but has never actually been
  exercised.
- Alert fatigue from unfiltered monitoring — real incidents get lost in
  noise.
- Environment drift between staging and production that only surfaces at
  deploy time.
- Platform engineering effort building generic self-service tooling before
  any team has repeated the workflow it's meant to serve.
