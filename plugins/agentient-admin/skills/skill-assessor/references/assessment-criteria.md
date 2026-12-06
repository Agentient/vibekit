# Assessment Criteria

87 rules: 72 across 8 dimensions (12 Critical, 33 Important, 27 Best Practice) plus 15 anti-patterns. For each rule: evaluate condition → record PASS or FAIL → note evidence. Rules marked (N/A-eligible) are excluded from the denominator when not applicable to the skill under assessment.

Sources: Anthropic skill authoring best practices (platform.claude.com, "Skill authoring best practices"), skill-creator patterns.

Rules marked [script] are checked by `scripts/check_structure.py`. Use its evidence; confirm WARN results by judgment.

## Contents

- D1: Metadata (9 Critical, 6 Important)
- D2: Instructions & Workflow (3 Critical, 6 Important, 6 Best Practice)
- D3: Context Window Efficiency (7 Important, 6 Best Practice)
- D4: Resources & Structure (4 Important, 4 Best Practice)
- D5: Portability (3 Important, 3 Best Practice)
- D6: State & Multi-Turn (3 Important, 3 Best Practice)
- D7: Composability & Integration (2 Important, 4 Best Practice)
- D8: Script Quality (2 Important, 1 Best Practice) — N/A-eligible
- Anti-Patterns (A1–A15)
- Quantitative Scoring (formulas, thresholds, example)
- Conservative Bias Principle
- Decision Logging Template

---

## D1: Metadata (9 Critical, 6 Important)

**Critical:**

| ID | Rule | Test |
|----|------|------|
| R1.1 | YAML frontmatter exists [script] | File starts with `---` block containing `name:` and `description:` |
| R1.2 | `name` is kebab-case [script] | Lowercase letters, digits, single hyphens only |
| R1.3 | `name` matches directory name [script] | Skill directory name equals `name` value |
| R1.4 | `description` is valid [script] | More than 20 characters, at most 1,024 characters, no XML tags. Source: Anthropic spec |
| R1.5 | `description` is third-person [script: WARN] | No "I", "you", "we" outside quoted user phrases. Source: Anthropic "always write in third person" |
| R1.9 | Description contains WHAT | Explains what the skill produces or does |
| R1.10 | Description contains WHEN | Includes trigger conditions, keywords, or context signals |
| R1.14 | `name` ≤ 64 characters [script] | Character count. Source: Anthropic spec |
| R1.15 | `name` has no XML tags or reserved words [script] | No `<`, `>` characters; does not contain "anthropic" or "claude". Source: Anthropic spec |

**Important:**

| ID | Rule | Test |
|----|------|------|
| R1.6 | Description length 40-120 words | Word count within range. Anthropic max: 1024 chars |
| R1.7 | Description front-loads key terms | First 30 words state what the skill does with the terms a user would type. Leading with WHAT then triggers, or with triggers then WHAT, both pass. Background narrative fails |
| R1.8 | Description has NOT-for boundaries | At least one "Not for" clause routing to another skill |
| R1.11 | NOT-for boundaries are complete | Every adjacent/overlapping skill has a routing statement |
| R1.12 | Name and description avoid jargon and vague terms | No private acronyms. Name is not vague or generic (helper, utils, tools, documents, data, files). Source: Anthropic naming conventions |
| R1.13 | Description is "pushy" for triggering | Errs toward over-triggering rather than under-triggering |

---

## D2: Instructions & Workflow (3 Critical, 6 Important, 6 Best Practice)

**Critical:**

| ID | Rule | Test |
|----|------|------|
| R2.1 | Has numbered workflow steps | Sequentially numbered steps (Step 1, Step 2...) |
| R2.2 | Workflow covers entry to exit | First step handles input; last step handles output |
| R2.3 | XML structure used for major sections | `<workflow>`, `<output_structure>`, `<quality_gates>` tags present |

**Important:**

| ID | Rule | Test |
|----|------|------|
| R2.4 | Decision gates between steps | At least one explicit IF/THEN or decision point |
| R2.5 | Degrees of freedom appropriate | High-variation tasks allow latitude; deterministic tasks constrain tightly. Offers one default plus an escape hatch, not a menu of equal options. Source: Anthropic "narrow bridge vs. open field" and "avoid offering too many options" |
| R2.6 | No human-time metaphors | No "minutes"/"hours" as depth indicators |
| R2.7 | Mode-specific behavior defined | Each mode's behavioral adaptation is explicit |
| R2.8 | Entry points are unambiguous | Multiple invocation paths have explicit routing |
| R2.13 | Consistent terminology throughout | Same concept uses same term everywhere. No synonym drift (e.g., "field"/"box"/"element" for same thing). Source: Anthropic CG-2. Flag with LOW confidence when borderline — let user decide. |

**Best Practice:**

| ID | Rule | Test |
|----|------|------|
| R2.9 | Workflow includes error recovery | At least one step addresses failure scenarios |
| R2.10 | Steps are independently testable | Each step produces a verifiable intermediate output |
| R2.11 | Workflow is scannable | Step titles alone convey the process |
| R2.12 | Instruction density appropriate | No single step exceeds ~100 words |
| R2.14 | Checklist for complex workflows | Workflows >5 steps provide a copy-paste checklist Claude can track progress against. Source: Anthropic WF-2 |
| R2.15 | Feedback loop for quality-critical ops | Validate → fix → repeat pattern present where operations are destructive or quality-critical. Batch or destructive changes use plan → validate plan → execute → verify. Source: Anthropic feedback loops and plan-validate-execute |

---

## D3: Context Window Efficiency (7 Important, 6 Best Practice)

**Important:**

| ID | Rule | Test |
|----|------|------|
| R3.1 | SKILL.md body ≤ 500 lines [script] | Line count of body excluding frontmatter. Source: Anthropic "under 500 lines for optimal performance" |
| R3.2 | Progressive disclosure implemented | Content stratified: metadata → body → references |
| R3.3 | References loaded conditionally | Specifies WHEN to load each reference, not "always load all" |
| R3.4 | Content duplication ≤ 15% | No concept explained in full in both SKILL.md and a reference |
| R3.5 | Total skill bundle ≤ 80K tokens [script] | Sum of all files (~4 chars/token) |
| R3.11 | References max one level deep [script] | No reference file references another reference file. SKILL.md → reference is OK; reference → reference is a FAIL. Source: Anthropic PD-7 |
| R3.12 | SKILL.md body ≤ 5K tokens [script] | Estimated token count of body (~4 chars/token). Source: Anthropic "Level 2: under 5k tokens" |

**Best Practice:**

| ID | Rule | Test |
|----|------|------|
| R3.6 | References >100 lines have TOC [script] | Table of contents or section index present. Exactly 100 lines does not need one. Source: Anthropic threshold is 100 lines |
| R3.7 | YAML/JSON for structured data | Config and templates use parseable formats, not prose |
| R3.8 | No redundant examples | Examples not repeated across files |
| R3.9 | Token cost documented | Approximate token cost per invocation noted |
| R3.10 | Conditional loading per depth | Quick/Standard/Deep modes load different subsets |
| R3.13 | No content Claude already knows | No sections explaining fundamental concepts (what a PDF is, how APIs work, etc.). Only add context Claude doesn't already have. Source: Anthropic CP-2/CP-3. Flag with LOW confidence — inherently subjective. |

---

## D4: Resources & Structure (4 Important, 4 Best Practice)

**Important:**

| ID | Rule | Test |
|----|------|------|
| R4.1 | Directory structure follows convention | Uses `references/`, `scripts/`, `assets/` as appropriate |
| R4.2 | All referenced paths exist [script] | Every path in SKILL.md resolves to an actual file |
| R4.3 | Required tools declared | Required or prohibited tools are stated. MCP tools use fully qualified `ServerName:tool_name`. Source: Anthropic MCP tool references |
| R4.4 | No orphaned files [script] | Every file in directory is referenced somewhere |

**Best Practice:**

| ID | Rule | Test |
|----|------|------|
| R4.5 | Scripts executable without loading | Scripts run without being read into context |
| R4.6 | Files descriptively named | Every file and folder name says what it holds (`form_validation_rules.md`, not `doc2.md`). Source: Anthropic PD-9 |
| R4.7 | Reference files have consistent format | All references follow same structural conventions |
| R4.8 | Skill is self-contained | No external dependencies that could break |

---

## D5: Portability (3 Important, 3 Best Practice)

**Important:**

| ID | Rule | Test |
|----|------|------|
| R5.1 | No hardcoded absolute paths | Uses `[working_directory]` or relative references |
| R5.2 | Platform compatibility documented | Behavior differences across claude.ai, Claude Code, API stated |
| R5.3 | Graceful degradation defined | Fallback behavior when references/tools unavailable |

**Best Practice:**

| ID | Rule | Test |
|----|------|------|
| R5.4 | Configuration separated from logic | Tunable parameters in config section, not embedded in steps |
| R5.5 | Environment assumptions explicit | Assumptions about tools, models, capabilities stated |
| R5.6 | Works with pasted content | Can operate when content is copy-pasted (claude.ai) |

---

## D6: State & Multi-Turn (3 Important, 3 Best Practice)

**Important:**

| ID | Rule | Test |
|----|------|------|
| R6.1 | Statefulness explicitly declared | States whether stateless, stateful, or session-scoped |
| R6.2 | Multi-turn behavior defined | If stateful, continuation protocol specified |
| R6.3 | Scope boundaries explicit | Declares what it owns vs. callers/users own |

**Best Practice:**

| ID | Rule | Test |
|----|------|------|
| R6.4 | Re-entry points defined | If interrupted, how to resume is specified |
| R6.5 | Output preserves context for downstream | Output includes enough context for next skill/human |
| R6.6 | Batch behavior specified | If multi-input capable, batch protocol defined |

---

## D7: Composability & Integration (2 Important, 4 Best Practice)

**Important:**

| ID | Rule | Test |
|----|------|------|
| R7.1 | Integration contracts are concrete | Request/response formats are schema-level, not illustrative |
| R7.2 | Caller references are current | All referenced callers/callees exist in current inventory |

**Best Practice:**

| ID | Rule | Test |
|----|------|------|
| R7.3 | Input validation specified | Valid input defined; invalid input handling specified |
| R7.4 | Output format is parseable | Uses YAML, JSON, or consistently-formatted markdown |
| R7.5 | Integration contract versioned | Version indicator for breaking change detection |
| R7.6 | Single responsibility maintained | Does one thing well; no unrelated capabilities combined |

---

## D8: Script Quality (2 Important, 1 Best Practice)

Rules in this dimension are N/A-eligible: exclude from denominator if skill has no bundled scripts.

**Important:**

| ID | Rule | Test |
|----|------|------|
| R4.9 | Scripts handle errors explicitly | Scripts catch expected errors and print specific messages. Every constant has a stated reason (no "voodoo constants"). Source: Anthropic "solve, don't punt" |
| R4.10 | Execute vs. read intent clear | SKILL.md specifies for each script whether Claude should "run X" (execute) or "see X" (read as reference). Source: Anthropic SC-4 |

**Best Practice:**

| ID | Rule | Test |
|----|------|------|
| R4.11 | Required packages explicitly listed | If scripts import packages, SKILL.md lists them with the install command and notes platform limits (no runtime installs on the Claude API). Source: Anthropic dependencies guidance |

---

## Anti-Patterns (A1–A15)

| ID | Name | Test |
|----|------|------|
| A1 | Phantom References [script] | SKILL.md references files that don't exist |
| A2 | Single-Layer Trap | Everything in SKILL.md, no progressive disclosure; >500 lines with no references |
| A3 | Echo Chamber | Content duplicated across SKILL.md and references (>80% section similarity) |
| A4 | First-Person Description [script: WARN] | Description uses "I", "my", "we" |
| A5 | Path Mismatch [script] | Documented paths don't match actual file locations |
| A6 | Stale Integration | References skills or systems that no longer exist |
| A7 | Missing Examples | Workflow >5 steps and zero worked examples |
| A8 | Human-Time Framing | "Minutes"/"hours" as depth indicators for LLM execution |
| A9 | Implicit Assumptions | Undeclared tool, model, or context dependencies |
| A10 | Monolithic Workflow | Single path for all modes, no branching |
| A11 | Weight Without Calibration | Scoring terms (HIGH/MED/LOW) without defined thresholds |
| A12 | Over-Engineering | Excessive structure for simple skill |
| A13 | Documentation Drift | Purpose section describes behavior workflow doesn't implement |
| A14 | Windows-Style Paths [script] | Backslash path separators (`\`) anywhere in skill files. Source: Anthropic CG-3 |
| A15 | Time-Sensitive Content [script: WARN] | Dates, "before/after [date]", version-conditional logic that will become stale. Source: Anthropic CG-1 |

---

## Quantitative Scoring

### Rule Counts and Tier Pass Rates

```
Critical (🔴):      X/12  — D1: R1.1-R1.5, R1.9, R1.10, R1.14, R1.15; D2: R2.1-R2.3
Important (🟡):     X/33  — D1: R1.6-R1.8, R1.11-R1.13; D2: R2.4-R2.8, R2.13;
                             D3: R3.1-R3.5, R3.11, R3.12; D4: R4.1-R4.4;
                             D5: R5.1-R5.3; D6: R6.1-R6.3; D7: R7.1-R7.2;
                             D8: R4.9, R4.10
Best Practice (🟢): X/27  — D2: R2.9-R2.12, R2.14, R2.15; D3: R3.6-R3.10, R3.13;
                             D4: R4.5-R4.8; D5: R5.4-R5.6; D6: R6.4-R6.6;
                             D7: R7.3-R7.6; D8: R4.11
Anti-Pattern (⚫):  X/15  — A1-A15 (each detected = -1)

N/A-eligible rules: D8 rules (R4.9, R4.10, R4.11) when skill has no scripts.
Exclude N/A rules from BOTH numerator and denominator for that skill.
```

### Quality Score Formula

```
Quality Score = (C × 0.40) + (I × 0.30) + (B × 0.15) + (AP × 0.15)

Where:
  C  = Critical pass rate      (passes / 12)                    Range: 0.0–1.0
  I  = Important pass rate     (passes / applicable_important)   Range: 0.0–1.0
  B  = Best Practice pass rate (passes / applicable_bp)          Range: 0.0–1.0
  AP = Anti-Pattern clean rate (1 - detections / 15)             Range: 0.0–1.0

  applicable_important = 33 - (N/A count in Important tier)
  applicable_bp        = 27 - (N/A count in Best Practice tier)
```

### Rating Thresholds

Check rows top to bottom. The first row whose conditions all hold is the rating.

| Rating | Tier conditions | Quality Score |
|--------|-----------------|---------------|
| Excellence | C = 1.0, I ≥ 0.92, B ≥ 0.76 | ≥ 0.85 |
| Production Ready | C = 1.0, I ≥ 0.80 | ≥ 0.70 |
| Minimum Viable | C = 1.0 | ≥ 0.55 |
| Needs Work | Anything else, including any C < 1.0 at any QS | any |

### Token Efficiency Sub-Score

```
Token Efficiency = 1.0 - (Duplication% × 0.5) - (Unconditional_Load_Penalty)

Where:
  Duplication%              = estimated % of content duplicated across files (0.0–1.0)
  Unconditional_Load_Penalty = 0.1 per reference file loaded unconditionally

Threshold: Token Efficiency ≥ 0.60 for production use
```

### Worked Examples

Example 1, Excellence (`content-writer`, hypothetical post-remediation, no scripts):

```
Critical:      12/12 = 1.000
Important:     31/31 = 1.000  (D8 N/A: 2 rules excluded)
Best Practice: 25/26 = 0.962  (D8 N/A: 1 rule excluded)
Anti-Patterns: 0/15 detected = 1.000
QS = (1.0 × 0.40) + (1.0 × 0.30) + (0.962 × 0.15) + (1.0 × 0.15) = 0.994
Token Efficiency = 0.82 → Rating: Excellence
```

Example 2, Needs Work (`expert-panel-deliberation`, actual audit, no scripts):

```
Critical:      11/12 = 0.917  (FAIL: R2.3 no XML)
Important:     22/31 = 0.710
Best Practice: 16/26 = 0.615
Anti-Patterns: 4/15 detected (A3, A5, A7, A8) → clean rate 0.733
QS = 0.367 + 0.213 + 0.092 + 0.110 = 0.782
Token Efficiency = 0.35 → Rating: Needs Work (one Critical fix from Production Ready)
```

Example 3, Minimum Viable (`teach-back`, hypothetical single file):

```
Critical:      12/12 = 1.000
Important:     17/31 = 0.548
Best Practice:  2/26 = 0.077
Anti-Patterns: 2/15 detected (A2, A7) → clean rate 0.867
QS = 0.40 + 0.164 + 0.012 + 0.130 = 0.706
Token Efficiency = 0.90 → Rating: Minimum Viable (QS ≥ 0.70, but I = 0.548 misses the Production Ready floor of I ≥ 0.80)
```

---

## Conservative Bias Principle

- **Uncertain between PASS and FAIL → record FAIL.** False negatives cost more than false positives.
- **Uncertain between Important and Best Practice → escalate to Important.**
- **Uncertain whether anti-pattern applies → record with LOW confidence.** Let the user decide.
- **Subjective rules (R2.13, R3.13) → flag with specific examples, not blanket judgments.** Cite the exact synonym cluster or over-explained concept.

---

## Decision Logging Template

```markdown
### Skill Assessment: [skill-name] — [YYYY-MM-DD]

**Assessed By:** skill-assessor [platform: claude.ai | Claude Code | API]
**Mode:** [audit | remediate | evaluate]

**Scores:**
- 🔴 Critical: X/12
- 🟡 Important: X/[applicable] (N/A: [count] rules excluded)
- 🟢 Best Practice: X/[applicable] (N/A: [count] rules excluded)
- ⚫ Anti-Patterns: X/15 detected
- **Quality Score:** X.XXX
- **Token Efficiency:** X.XX
- **Eval Readiness:** X.XX (if evaluate mode run)
- **Rating:** [Excellence | Production Ready | Minimum Viable | Needs Work]

**Top 3 Findings:**
1. [Most impactful finding]
2. [Second most impactful]
3. [Third most impactful]

**Recommendation:** [PASS | REMEDIATE | REBUILD]
**User Decision:** [APPROVED | DEFERRED | REJECTED]
**Decision Date:** [YYYY-MM-DD]
**Next Review:** [YYYY-MM-DD or "after remediation"]
```
