# AI/ML — research source map

This is a research-routing map, not a dated factual snapshot. The named
authorities are non-exclusive starting points. At run time, use current primary
documentation and add any current vendor or specification body implicated by
the request.

Covers: model selection, agent architectures, MLOps, evaluation, AI
governance.

## Primary sources to check first

- Model vendor docs directly (Anthropic, Google, OpenAI) — this space
  changes fast enough that anything more than a few months old needs a
  freshness check before it's treated as current. Cross-check against
  the pinned tool facts in `create-research-brief/references/tool-operating-profiles.md` if the claim overlaps with
  deep-research tool capabilities specifically.
- The MCP and A2A specs for anything agent-to-agent or agent-to-tool.
- NIST AI RMF for governance and risk framing.
- Practitioner postmortems on agent trust and permission boundaries — the
  vendor docs describe capability, not where teams actually got burned.

## Common pitfall categories

- No eval harness before production — quality regressions ship silently.
- Prompt or model drift untracked after a vendor model update changes
  behavior underneath a stable prompt.
- Cost-per-call unmodeled at production scale — a demo-cheap pattern becomes
  expensive at volume.
- Hallucination risk untreated in a user-facing flow that has no
  verification or citation step.
- Agent trust and permission boundaries left implicit — an agent ends up
  able to take actions nobody explicitly authorized it for.
- Treating a single successful demo as proof of a repeatable capability,
  rather than testing the failure modes.
