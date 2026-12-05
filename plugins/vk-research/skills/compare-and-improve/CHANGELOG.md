# Changelog

## Package name update

The skill is now **Compare and Improve** (`compare-and-improve`). The archive,
root folder, frontmatter, workflow metadata, documentation, test expectations,
and package-manifest metadata use this name. The EGCRS methodology, controller
behavior, schema identifiers, and data format remain at version 1.0.0.

## 1.0.0 — 2026-09-14

First packaged implementation. Replaces the earlier conceptual specification with
strict, executable contracts rather than pretending the sketch was already complete.

- N-source Source/Unit/Cluster/Relation model; no accept_a/unique_b coupling.
- Authoritative JSON Schema definitions, equivalent YAML, and offline scoped bundles.
- A real local stage controller with checkpoints, validation, evidence gates, routing,
  bounded revisions, and final artifact export; Claude supplies semantic operations.
- Distinguishes uncalibrated readiness from confidence/probability; removes arbitrary
  probability formulas and consensus-based truth claims from the earlier draft.
- Replaces guaranteed-dominance expectations with honest rubric-supported comparison,
  qualified completion, no-material-gain, and needs-review outcomes.
- Explicit uncertainty, source-span fidelity, claim-specific evidence, N-way relations,
  conditional dependency handling, and adversarial fixtures.
- Scoped prompts, no API billing integration, no automatic dependency installation,
  and no dependency on unverified user-owned skills.

Known boundaries: semantic judgments can still be wrong; no formal entailment prover,
calibrated probability estimator, evidence-fetching client, multi-model orchestrator,
distributed scheduler, autonomous knowledge-layer revision, or tamper-proof ledger.
Cowork installation and live-model behavioral performance must be tested separately.
