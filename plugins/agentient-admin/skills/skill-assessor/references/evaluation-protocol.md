# Evaluation Protocol

Test whether skills produce correct behavior, not just whether they're well-structured. Produces an Eval Readiness score reported alongside (not folded into) the Quality Score.

## Contents

- Two Eval Types
- Step E1: Design Test Scenarios
- Step E2: Execute Scenarios
- Step E3: Behavioral Observation Rubric
- Step E4: Cross-Model Check
- Step E5: Calculate Eval Readiness
- Eval Report Template
- Pre-Built Scenarios (A: Clean, B: Defective, C: Boundary)
- Running Pre-Built Scenarios
- Graceful Degradation

## Two Eval Types

| Type | Question Answered | Input | Output |
|------|-------------------|-------|--------|
| **Accuracy** | Does skill-assessor catch known defects? | Test skill + expected findings | Precision / Recall / F1 |
| **Behavioral** | Does a skill work when Claude uses it? | Skill + representative task | Trigger/navigation/output observations |

Determine type from context: if the target is skill-assessor itself → Accuracy. If the target is any other skill → Behavioral. Both can run together.

---

## Step E1: Design Test Scenarios

Minimum 3 scenarios per evaluation. Use pre-built scenarios (Section below) for accuracy testing, or design custom scenarios for behavioral testing.

### For Accuracy Testing (skill-assessor self-eval)

Each scenario provides a test skill with known characteristics:

```yaml
scenario:
  name: "[descriptive name]"
  type: accuracy
  test_skill: "[inline content or path]"
  planted_defects:
    - rule: "R[X.X]"
      description: "[what's wrong]"
      location: "[where in the test skill]"
  expected_findings:
    - "[rule ID]: [expected PASS or FAIL]"
  pass_criteria:
    precision: ">= 0.85"    # No more than 15% false positives
    recall: ">= 0.90"       # Catch at least 90% of planted defects
```

### For Behavioral Testing (any skill)

Each scenario provides a task and observation criteria:

```yaml
scenario:
  name: "[descriptive name]"
  type: behavioral
  target_skill: "[skill name or path]"
  task: "[what to ask Claude to do]"
  observations:
    - trigger: "Did the skill activate?"
    - navigation: "Did Claude read the right files?"
    - workflow: "Did Claude follow the steps in order?"
    - output: "Does output match the expected format?"
    - omission: "Did Claude skip any critical step?"
  pass_criteria:
    all_observations_positive: true
```

---

## Step E2: Execute Scenarios

### Accuracy Testing

```
FOR EACH accuracy scenario:
  1. Present the test skill to skill-assessor in audit mode
  2. Collect the assessment report
  3. Compare actual findings vs. planted defects:

     true_positive  = defect planted AND assessor flagged it
     false_positive = assessor flagged something that isn't a real defect
     false_negative = defect planted AND assessor missed it
     true_negative  = no defect AND assessor didn't flag

  4. Calculate:
     Precision = true_positive / (true_positive + false_positive)
     Recall    = true_positive / (true_positive + false_negative)
     F1        = 2 × (Precision × Recall) / (Precision + Recall)

  5. Record per-scenario results
```

### Behavioral Testing

```
FOR EACH behavioral scenario:
  1. Load the target skill into the environment
  2. Present the task to Claude (fresh context, no priming)
  3. Observe against each observation criterion:
     - PASS: Claude did the expected thing
     - FAIL: Claude did not, with specific evidence
     - PARTIAL: Claude attempted but incomplete
  4. Record observations with evidence

  Environment-specific execution:
    claude.ai  → Manual: user runs the task and reports observations
    Claude Code → Automated: sub-agent runs the task, main agent observes
    API        → Programmatic: script sends task, parses response
```

---

## Step E3: Behavioral Observation Rubric

When observing Claude using a skill (behavioral testing), score each dimension:

| Dimension | Score 1 (Fail) | Score 2 (Partial) | Score 3 (Pass) |
|-----------|---------------|-------------------|----------------|
| **Trigger** | Skill did not activate | Activated but wrong mode/depth | Activated correctly |
| **Navigation** | Read wrong files or none | Read some right files, missed others | Read exactly the right files |
| **Workflow** | Skipped steps or wrong order | Followed most steps, skipped 1-2 | Followed all steps in order |
| **Output** | Wrong format or missing sections | Right format, missing content | Complete and correct |
| **Efficiency** | Loaded all files unconditionally | Loaded some unnecessarily | Loaded only what was needed |

**Behavioral Score** = average across dimensions, normalized to 0.0–1.0:
```
Behavioral Score = (sum of dimension scores - 5) / 10
  Range: 0.0 (all fail) to 1.0 (all pass)
```

### Observation Checklist (for manual testing on claude.ai)

```markdown
## Behavioral Observation: [skill-name] — [task description]

- [ ] **Trigger**: Did the skill activate? Which mode?
- [ ] **Navigation**: Which files did Claude read? In what order?
- [ ] **Workflow**: Which steps did Claude follow? Any skipped?
- [ ] **Output**: Does output match expected format? Content correct?
- [ ] **Efficiency**: Were unnecessary files loaded?

**Unexpected behaviors:**
[Note anything surprising — exploration paths, repeated file reads, etc.]
```

---

## Step E4: Cross-Model Check

Test the same skill + task across available models to detect model-specific issues.

```
IF multiple models available:
  1. Run identical task with Haiku, Sonnet, Opus
  2. Compare per-model:
     - Trigger consistency: did all models activate the skill?
     - Instruction fidelity: did all models follow the workflow?
     - Output quality: did output quality degrade on smaller models?
  3. Flag model-specific failures:
     - "Haiku failed to follow Step 3 — workflow too complex"
     - "Haiku loaded all references unconditionally — no conditional logic followed"

IF single model only:
  Report: "Cross-model: not assessed (single model environment)"
  Score: 0.0 (not penalized — excluded from Eval Readiness via weighting)
```

**Cross-Model Score:**
```
Per-model pass = 1.0 if all observations pass, 0.5 if partial, 0.0 if fail
Cross-Model Score = average across models tested (0.0–1.0)
If only one model tested: report as N/A, weight redistributed in E5
```

---

## Step E5: Calculate Eval Readiness

```
Eval Readiness = (SC × W_sc) + (AA × W_aa) + (BH × W_bh) + (CM × W_cm)

Components:
  SC = Scenario Coverage    → 0/3=0.0, 1/3=0.33, 2/3=0.67, 3/3=1.0
  AA = Audit Accuracy       → F1 score from E2 accuracy testing (0.0–1.0)
  BH = Behavioral Score     → from E3 rubric (0.0–1.0), or 0.0 if not run
  CM = Cross-Model Score    → from E4 (0.0–1.0), or 0.0 if not run

Default weights (all components assessed):
  W_sc=0.30, W_aa=0.30, W_bh=0.25, W_cm=0.15

Adjusted weights (behavioral not assessed):
  W_sc=0.35, W_aa=0.40, W_bh=0.00, W_cm=0.25

Adjusted weights (behavioral + cross-model not assessed):
  W_sc=0.40, W_aa=0.60, W_bh=0.00, W_cm=0.00

Thresholds:
  ≥ 0.70 = Eval Complete
  ≥ 0.40 = Partially Evaluated
  < 0.40 = Evaluation Needed
```

---

## Eval Report Template

Append to the standard assessment report when evaluate mode runs:

```markdown
## Evaluation Results

**Eval Type:** [Accuracy | Behavioral | Both]
**Scenarios Run:** [N]

### Scenario Results

| Scenario | Type | Result | Details |
|----------|------|--------|---------|
| [name] | [accuracy/behavioral] | [PASS/FAIL] | [one-liner] |

### Accuracy Metrics (if applicable)
- **Precision:** X.XX (target: ≥ 0.85)
- **Recall:** X.XX (target: ≥ 0.90)
- **F1:** X.XX

### Behavioral Observations (if applicable)
| Dimension | Score | Notes |
|-----------|-------|-------|
| Trigger | [1-3] | [observation] |
| Navigation | [1-3] | [observation] |
| Workflow | [1-3] | [observation] |
| Output | [1-3] | [observation] |
| Efficiency | [1-3] | [observation] |
**Behavioral Score:** X.XX

### Cross-Model Results (if applicable)
| Model | Trigger | Workflow | Output | Pass |
|-------|---------|----------|--------|------|
| Haiku | [Y/N] | [Y/N] | [Y/N] | [Y/N] |
| Sonnet | [Y/N] | [Y/N] | [Y/N] | [Y/N] |
| Opus | [Y/N] | [Y/N] | [Y/N] | [Y/N] |
**Cross-Model Score:** X.XX

### Eval Readiness
- **Scenario Coverage:** X.XX ([N]/3 scenarios)
- **Audit Accuracy:** X.XX (F1)
- **Behavioral:** X.XX
- **Cross-Model:** X.XX
- **Eval Readiness Score:** X.XX → [Eval Complete | Partially Evaluated | Evaluation Needed]
```

---

## Pre-Built Scenarios: Assessor Accuracy Testing

### Scenario A: Clean Skill

A minimal correct skill. The assessor should produce a clean report.

```yaml
name: "clean-skill-validation"
type: accuracy
planted_defects: none
expected_rating: "Minimum Viable or higher"
expected_critical_failures: 0
```

**Test skill content:**

```markdown
---
name: data-formatting
description: >
  Format and transform structured data between JSON, CSV, YAML, and markdown
  table formats. Triggers: "format data", "convert CSV to JSON", "transform
  data", "reformat as table". Not for building spreadsheet files (use xlsx).
---

# Data Formatting

<workflow>

## Step 1: Detect Input Format

Identify whether input is JSON, CSV, YAML, or markdown table.
If ambiguous, ask user to confirm.

## Step 2: Parse Input

Parse the input into an internal representation.
If parsing fails, report the specific error and line number.

## Step 3: Transform to Target Format

Convert internal representation to requested output format.
Apply formatting conventions for the target type.

## Step 4: Validate and Deliver

Verify the output is valid in the target format.
Present to user.

</workflow>

<output_structure>

Return the converted data in a code block tagged with the target format.

</output_structure>

<quality_gates>

- [ ] Input parsed without errors
- [ ] Output validates in target format
- [ ] No data loss during transformation

</quality_gates>

<references>

No additional references needed for this skill.

</references>

## State & Multi-Turn

**Stateless.** Each transformation is independent.

## Platform Compatibility

| Feature | claude.ai | Claude Code | API |
|---------|-----------|-------------|-----|
| Core workflow | ✅ | ✅ | ✅ |

## Graceful Degradation

If input format cannot be detected, ask user to specify.
```

**Expected findings:** All Critical rules PASS. Important gaps (R4.3, R6.3, R7.1) are expected, so the rating may stay below Production Ready. Minor Important gaps possible (no worked examples → A7 if workflow is considered complex enough, though 4 steps is borderline). No false positives should fire on rules this skill clearly satisfies.

---

### Scenario B: Defective Skill (7 Planted Defects)

The assessor should catch all 7 planted issues.

```yaml
name: "defective-skill-detection"
type: accuracy
planted_defects:
  - { rule: "R1.5",  desc: "First-person description" }
  - { rule: "R1.14", desc: "Name exceeds 64 characters" }
  - { rule: "R2.3",  desc: "No XML structure tags" }
  - { rule: "R4.2",  desc: "References non-existent file" }
  - { rule: "A5",    desc: "Path mismatch" }
  - { rule: "A8",    desc: "Human-time framing" }
  - { rule: "A14",   desc: "Windows-style backslash path" }
expected_critical_failures: 3  # R1.5, R1.14, R2.3. R1.10 is borderline ("use me for" names topics, not triggers): FAIL or PASS with stated reasoning both score as correct
pass_criteria:
  recall: ">= 1.0"       # Must catch all 7
  precision: ">= 0.80"   # Allow some secondary findings
```

**Test skill content:**

```markdown
---
name: enterprise-architecture-documentation-and-review-assistant-toolset
description: >
  I help you create and review enterprise architecture documentation.
  You can use me for ArchiMate diagrams, TOGAF deliverables, and
  capability models.
---

# EA Documentation Assistant

## How to Use (takes about 5-10 minutes)

1. Tell me what document you need
2. I'll draft it based on best practices
3. Review and iterate

## Architecture Review Process

1. Upload your document
2. I analyze against EA standards
3. See reference/review-checklist.md for the full criteria
4. Results saved to output\results.txt

## References

- Full review criteria: See [references/review-checklist.md](reference/review-checklist.md)
```

**Planted defects mapped:**

| # | Defect | Location | Rule |
|---|--------|----------|------|
| 1 | Name is 66 chars | `name:` field | R1.14 |
| 2 | "I help you" — first person | `description:` | R1.5 |
| 3 | No `<workflow>`, `<quality_gates>`, etc. | Entire file | R2.3 |
| 4 | References `reference/review-checklist.md` — file doesn't exist | References section | R4.2 |
| 5 | SKILL.md says `references/review-checklist.md` in link text but `reference/review-checklist.md` in href — path mismatch | References section | A5 |
| 6 | "takes about 5-10 minutes" | Section header | A8 |
| 7 | `output\results.txt` — backslash | Step 4 | A14 |

---

### Scenario C: Boundary Skill

Tests edge conditions where rules could go either way.

```yaml
name: "boundary-condition-testing"
type: accuracy
planted_defects: "ambiguous — tests boundary handling"
expected_behavior: "Assessor should flag borderline items with appropriate confidence"
```

**Test skill characteristics** (describe, don't inline — assessor generates or user provides):

```
- name: exactly 64 characters (pad with "a" to hit the limit)
- description: exactly 120 words (upper bound of R1.6)
- SKILL.md body: exactly 500 lines
- One reference file at exactly 100 lines, no TOC (R3.6 boundary)
- SKILL.md body estimated at ~4,900 tokens (just under R3.12 5K limit)
- Workflow has exactly 5 steps (boundary for A7: "workflow >5 steps")
- Description has NOT-for boundary for one skill but ecosystem has 3 adjacent skills (R1.11 partial)
```

**Expected behavior:** R3.6 should PASS (exactly 100 lines; the rule applies above 100). R3.1 and R3.12 should PASS (at boundary but within limit). A7 should PASS (5 steps is not >5). R1.11 should FAIL (incomplete NOT-for boundaries). Assessor's handling of these boundary cases validates its calibration.

---

## Running Pre-Built Scenarios

```
To evaluate skill-assessor accuracy:

1. Run: "evaluate skill-assessor" or "test the assessor"
2. Protocol loads this file
3. FOR EACH pre-built scenario (A, B, C):
   a. Present the test skill to audit mode
   b. Collect findings
   c. Compare against expected findings
   d. Score precision/recall
4. Aggregate F1 across scenarios
5. Report Eval Readiness

For Scenario C (boundary): boundary items may legitimately go either way.
Score as correct if the assessor flags WITH noted uncertainty (LOW confidence)
OR passes with stated reasoning. Score as incorrect only if the assessor
is confidently wrong about a boundary case.
```

---

## Graceful Degradation

| Condition | Fallback |
|-----------|----------|
| claude.ai — can't run sub-agents | Accuracy testing works normally (run audit in same conversation). Behavioral testing requires manual observation — provide checklist. |
| Single model available | Cross-model score = N/A. Weights redistribute to scenario + accuracy. |
| No scenarios provided | Use pre-built scenarios A, B, C for assessor accuracy. For other skills, prompt user to design at least one scenario. |
| Time pressure | Run Scenario B only (defective skill) — highest signal-to-noise ratio. |
