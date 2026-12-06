# Compare and Improve 1.0.0

**A Claude Cowork skill for evidence-gated, claim-routed response synthesis.**

Upload the provided ZIP as a custom skill. The package contains the instructions,
strict schemas, a local Python stage controller, specialist prompts, regression
fixtures, and expected artifacts. Claude does the semantic analysis; Python handles
validation, routing, checkpointing, and release gates. No model API client is bundled.

Start with [installation](references/INSTALL.md) and [SKILL.md](SKILL.md).
The main test report is [reports/build-test-results.json](reports/build-test-results.json).
See [testing boundaries](references/TESTING.md) before interpreting a green test run.

## First use

Give Cowork the original request plus two complete answers, select a working folder,
and ask it to use `compare-and-improve`. It creates a resolved knowledge model,
then reconstructs one answer and validates it against all input responses.

A normal run exports seven files: synthesis.md, resolved-knowledge.json,
decision-ledger.md, validation-report.json, uncertainties.md, candidate.json,
and run-state.json. The answer can be completed, qualified, or provisional/needs-review.
The workflow does not force a winner or call unsupported conclusions verified.

## Local verification

```bash
python scripts/run_tests.py
python scripts/egcrs.py demo --fixture complementary --workdir /tmp/egcrs-demo-new
```

The demo replays authored fixture decisions; it does not generate new model analysis.
Use a new directory. Runtime dependency: Python 3.10+ and jsonschema. See
requirements-dev.txt for the additional YAML mirror check.

## Layout

```text
compare-and-improve/
  SKILL.md
  schemas/          Canonical ontology, stage contracts, equivalent YAML
  workflows/        Executable routing policy and ordered stage manifest
  prompts/          Scoped stage prompts and conflict-specific methods
  scripts/          Controller, test runner and package-integrity checker
  assets/           Valid input template
  fixtures/         Synthetic inputs, stage replays and expected outputs
  tests/            Automated regression tests and live evaluation definitions
  references/       Installation, ontology, rules, confidence, security, testing
  reports/          Actual local build/test results
```

EGCRS is a designed method, not an empirically established optimum. Readiness numbers
are heuristics, not calibrated probabilities. Structural tests cannot establish
semantic truth or live Cowork compatibility. These limitations are explicit in the
entrypoint, reference documents, output status, and build report.
