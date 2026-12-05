# Data — research source map

This is a research-routing map, not a dated factual snapshot. Choose current
primary sources for the accepted data architecture and vendors in scope.

Covers: data platforms, pipelines, modeling, governance, lineage.

## Primary sources to check first

- Platform vendor docs directly: BigQuery, Snowflake, Databricks — read the
  "best practices" and "limits" pages, not just the getting-started guide.
- DAMA-DMBOK for governance and modeling vocabulary when a term needs a
  precise definition.
- Data mesh / data fabric vendor and practitioner whitepapers — this space
  moves fast and the vendor docs often lag the pattern in practice.
- When the active architecture uses Google Cloud, check its current data
  governance and lineage documentation specifically.

## Common pitfall categories

- Schema drift between producer and consumer that goes undetected until a
  downstream job breaks.
- No data contract between producer and consumer — the schema is implicit
  and nobody owns compatibility.
- PII sprawl without lineage: sensitive fields propagate into derived tables
  with no record of where they came from.
- Batch pipeline built for a use case that actually needed streaming
  latency, or vice versa — mismatch discovered after launch.
- Unbounded or unindexed queries that are cheap in dev and expensive at
  production data volume.
- Governance policy defined but not enforced at the platform layer, so it
  depends on every engineer remembering it.
