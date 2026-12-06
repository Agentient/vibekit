# Integration — research source map

This is a research-routing map, not a dated factual snapshot. Resolve the
accepted integration platform, protocol version, and current governing source
at run time.

Covers: APIs, API management, event-driven integration, protocols (MCP/A2A),
enterprise integration patterns.

## Primary sources to check first

- When the accepted architecture uses Apigee, start with its current vendor
  documentation and release notes. Do not infer capability from an older ADR.
- Use the current MCP and A2A specifications and their current governance
  pages, not a blog summary. Pin the version used by the brief.
- For Kafka-adjacent questions, use the relevant distribution's current
  documentation; add Confluent's documentation when its APIs or operating
  model are in scope.
- Gregor Hohpe's Enterprise Integration Patterns for pattern vocabulary and
  vendor-neutral tradeoff framing.

## Common pitfall categories

- Synchronous request/response coupling dressed up as "integration" when the
  actual need is decoupled and eventual.
- Missing idempotency on retries — a network blip causes a duplicate side
  effect instead of a safe no-op.
- No versioning strategy until a breaking change actually ships and a
  consumer breaks in production.
- Unbounded fan-out from an event bus: one publish triggers a cascade nobody
  sized for.
- Protocol version assumed stable without checking its status; pin the version
  and track the changelog rather than assuming today's behavior will hold.
