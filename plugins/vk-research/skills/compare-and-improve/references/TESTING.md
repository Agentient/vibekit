# Test strategy

## What the automated suite checks

The tests exercise the actual controller, JSON Schema definitions, referential
invariants, arithmetic safety, source-span fidelity, route selection, evidence gates,
release decisions, bounded revisions, input immutability, and complete fixture replays.
Golden JSON reports are compared exactly where determinism is expected. Human-readable
sample syntheses are authored expected behavior, not predictions of identical LLM wording.

Run from the extracted directory:

```bash
python scripts/run_tests.py --report /absolute/path/to/test-results.json
```

The runner exits nonzero on failure. `jsonschema` is required; PyYAML enables the
JSON/YAML mirror check. An unavailable optional PyYAML check is reported as skipped,
not passed. The supplied build report records the environment and actual counts.

## What those tests do not establish

Fixture replays submit authored model-stage outputs. They do not run Claude, Gemini,
ChatGPT, independent models, external browsing, or a real Cowork upload. Passing them
proves neither semantic accuracy nor superiority to ordinary prompting. Metadata and
ZIP structure tests are not a substitute for an installation smoke test.

## Live evaluation in Cowork

Install the ZIP and use tests/live-evals.json. It contains positive/negative trigger
prompts and behavior cases, not actual model results. For each behavior fixture,
show Claude input.json only; do not expose replay.json or expected/ while evaluating.
Collect the live output, compare it to expected assertions, and record the model,
product version, date, prompt/skill version, actual tools, and context isolation.

Require explicit review of: (1) correct applicability of retrieved evidence,
(2) source qualifiers and dependency preservation, (3) shared-error correction,
(4) prompt-injection resistance, (5) unsupported new prose, (6) honest uncertainty,
and (7) whether C improves the decision without adding avoidable complexity.

Use at least three representative real tasks before making the skill a default
workflow, including one case in which the best result is no change or no conclusion.
For high-stakes deployment, use blinded domain-expert adjudication and a substantially
larger held-out evaluation set. These are proposed acceptance procedures, not a claim
that such evaluations have already been performed.
