# Security — research source map

This is a research-routing map, not a dated factual snapshot. Select the
current standards, platform guidance, advisories, and internal controls for the
architecture in scope.

Covers: application security, identity, network security, compliance,
secrets management.

## Primary sources to check first

- NIST (especially the AI RMF when the tech touches AI/ML), OWASP ASVS and
  Top 10, CIS Benchmarks — treat these as the baseline before vendor
  marketing claims.
- Use the active cloud provider's current security guidance. When the accepted
  architecture uses Google Cloud, include its Security Best Practices Center.
- Vendor security advisories and CVE feeds directly, not aggregator
  summaries — check for the specific version in scope.
- If the user supplies an approved control catalog, map findings to that exact
  version rather than starting a parallel taxonomy. Do not assume its version,
  control count, or domains from this reference.

## Common pitfall categories

- Secrets committed to code or left in plain config instead of a secrets
  manager.
- Service accounts and IAM roles granted broad scope "to unblock" and never
  narrowed afterward.
- Security treated as a Design-stage bolt-on instead of present from Frame —
  by the time it's added, the coupling is already baked in.
- Compliance treated as a one-time checkbox exercise instead of a
  continuously-verified control.
- Threat modeling skipped because "we'll do it after the MVP" — the MVP's
  architecture then constrains what threat modeling can still fix.
