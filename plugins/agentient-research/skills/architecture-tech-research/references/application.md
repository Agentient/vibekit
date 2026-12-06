# Application — research source map

This is a research-routing map, not a dated factual snapshot. Select current
primary sources for the framework, deployment, and standards in scope; the
categories below are starting points rather than a frozen source inventory.

Covers: application frameworks, service design, UX-adjacent technical
constraints.

## Primary sources to check first

- Framework vendor docs directly, current major version — check the
  migration guide before assuming an older pattern still applies.
- OWASP for application-layer security specifically (distinct from the
  broader security domain's infra/identity focus).
- WCAG when the application is user-facing and accessibility is in scope.
- Practitioner writeups on service-boundary decisions (monolith-to-service
  splits) over generic "microservices best practices" content, which tends
  to be pattern-name-dropping without the tradeoff reasoning.

## Common pitfall categories

- Business logic leaking into the presentation layer, making it hard to
  reuse or test independently.
- No idempotency on user-facing writes — a double-click or a retried
  request creates a duplicate.
- Tech debt from skipped tests compounding until a refactor becomes too
  risky to attempt.
- Monolith-to-microservices split done by team boundary or file structure
  rather than by actual data ownership and change cadence.
- Framework defaults kept past the point where they stopped matching the
  application's actual scale or shape.
