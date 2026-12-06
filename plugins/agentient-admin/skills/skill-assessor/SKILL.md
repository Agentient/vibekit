---
name: "skill-assessor"
description: "Audits Claude skills against an 87-rule quality checklist aligned to Anthropic's skill authoring best practices, with quantitative scoring, token-efficiency analysis, and a prioritized fix backlog. Three modes: audit (report only), remediate (report plus a fixed copy for approval), and evaluate (test the skill against scenarios). Handles one skill or a batch. Use when the user says \"assess skill\", \"audit skill\", \"skill health check\", \"skill quality\", \"remediate skill\", \"test skill\", or asks whether a skill follows best practices, and after creating or significantly editing any skill, even if they do not name this skill. Not for creating a skill, running iterative eval loops, or optimizing trigger descriptions (use skill-creator). Not for Claude Code hooks or plugins (use cowork-plugin-management:create-cowork-plugin).\n"
---

# Skill Assessor

Scores a skill against `references/assessment-criteria.md` and reports what to fix first.

**Rule set:** v2.1 (87 rules: 12 Critical, 33 Important, 27 Best Practice, 15 anti-patterns).
**Requires:** file read, directory listing, and a shell with Python 3 (standard library only) for `scripts/check_structure.py`. Remediate mode also writes files.
**Token cost (measured):** SKILL.md ~2.9K. Audit adds criteria (~4.3K). Evaluate adds protocol (~3.7K) plus criteria. Remediate adds patterns (~1.3K). The script runs without entering context.

**Boundaries:** Never edits the source skill; remediation goes to a copy and nothing returns to the source without user approval. Eval Readiness is reported separately from the Quality Score, never folded in.

<workflow>

Copy this checklist and check off steps as you go:

```
Assessment Progress:
- [ ] Step 0: Mode, scope, and depth routed
- [ ] Step 1: Skill located
- [ ] Step 2: Structural check run
- [ ] Step 3: References loaded
- [ ] Step 4: Content assessed (D1-D8, A1-A15)
- [ ] Step 5: Scores calculated and verified
- [ ] Step 6: Report generated
- [ ] Step 7: Remediation applied (remediate only)
- [ ] Step 8: Evaluation run (evaluate only)
- [ ] Step 9: Decision logged
```

## Step 0: Route mode, scope, and depth

```
MODE (first match wins):
  remediate → "remediate", "fix", "improve", "upgrade"
  evaluate  → "test skill", "run the scenarios", "behavioral test", "evaluate skill-assessor"
  audit     → everything else, including "assess", "audit", "review", "check",
              and "evaluate" when it means judging quality rather than running tests

SCOPE:
  single → a skill name or path is given
  batch  → "all skills", "my skills", "everything"

DEPTH:
  quick    → "quick check", "fast audit". Audit mode only; remediate and evaluate
             always run at standard. Minimum checks only, no Quality Score.
  standard → default. Every rule.
  deep     → "deep audit", "thorough", or a skill about to ship widely.
             Every rule, plus section-by-section duplication measurement
             and cited evidence for every LOW-confidence finding.
```

## Step 1: Locate the skill

- A path must be a folder containing `SKILL.md`. If not, report the error and stop.
- A name alone: search for `**/<name>/SKILL.md` under the working directory and any skills roots present (for example `/mnt/skills/` or `~/.claude/skills/`). One match: use it. Several: ask which. None: ask for a path or pasted content.
- Batch: enumerate every user-writable skill folder. Skip read-only, vendor-maintained skills unless asked. Sort by bundle size, smallest first. If interrupted, resume at the first skill without a report.
- Pasted content: no folder exists, so do Step 2's checks by hand on the text.

## Step 2: Run the structural check

Run (do not read) the script from this skill's folder:

```bash
python3 <skill-assessor-dir>/scripts/check_structure.py <target-skill-dir>
```

It prints JSON with token economics and PASS, FAIL, or WARN for every rule tagged [script] in the criteria. Use its evidence for those rules rather than recounting by hand. WARN is a heuristic hit: confirm or dismiss it with a reason in Step 4. If the script exits 2, fix the input it names. If Python is unavailable, check the [script] rules by hand.

**Gate:** bundle over 80K tokens → tell the user before continuing.

## Step 3: Load references

| Mode and depth | Load |
|----------------|------|
| quick (audit only) | Nothing. Use the Minimum Checks table below. |
| audit or remediate, standard or deep | `references/assessment-criteria.md` |
| evaluate | `references/evaluation-protocol.md` and `references/assessment-criteria.md` |
| remediate, after the report | `references/remediation-patterns.md` |

If the criteria file fails to load, fall back to Minimum Checks and mark the report "Partial audit, criteria unavailable." If the protocol fails to load, evaluate mode is unavailable; audit and remediate still work. If the patterns file fails to load, derive fixes from the rule tests.

## Step 4: Assess content

Work D1 to D8, then A1 to A15, per the criteria. For each rule record PASS or FAIL with evidence: a quote, a line number, or a script result. Mark D8 N/A when the script reports `"has_scripts": false`.

Conservative bias: uncertain between PASS and FAIL → FAIL. Uncertain severity → Important. Subjective rules (R2.13, R3.13) need a specific example, not a blanket judgment.

**Gate:** duplication over 30% or Token Efficiency under 0.40 → mark for priority remediation.

## Step 5: Calculate scores

Use the Quality Score, Token Efficiency, and Rating formulas in the criteria. Compute the arithmetic in Python rather than by hand, then check that the Rating matches both the score and the tier conditions (for example, Production Ready needs C = 1.0 and I ≥ 0.80, not just QS ≥ 0.70). If they disagree, recompute before reporting.

## Step 6: Generate the report

Use the template in `<output_structure>`. Batch of more than 5 skills: after each skill, show the running summary and ask whether to continue.

## Step 7: Remediate (remediate mode only)

1. Copy the skill to `remediated/<skill-name>/` in the working directory.
2. For each failure, Critical first, then Important, then Best Practice: apply the matching pattern to the copy. Record the original text, the rule, and the replacement.
3. Rerun Step 2 on the copy and recompute Step 5. If a fixed rule still fails, fix and rerun. Stop after 3 rounds and list anything still failing as unresolved.
4. Present before and after scores and the fix list. Hold back the items under "Fixes that need the user" in the patterns file as decisions. The user picks which fixes to keep.

## Step 8: Evaluate (evaluate mode only)

Follow steps E1 to E5 in `references/evaluation-protocol.md`. Append the eval section to the report and give Eval Readiness as its own score.

## Step 9: Log the decision

Fill the decision log template from the criteria and present it for the user's tracking system.

</workflow>

<output_structure>

## Report Format

Use this template for standard and deep depth:

```markdown
# Skill Assessment: [skill-name]

**Date:** [YYYY-MM-DD]  **Mode:** [audit | remediate | evaluate]  **Depth:** [standard | deep]

## Scores

| Dimension | Score | Details |
|-----------|-------|---------|
| 🔴 Critical | X/12 | [failures] |
| 🟡 Important | X/[N] | [N/A: X excluded] |
| 🟢 Best Practice | X/[N] | [N/A: X excluded] |
| ⚫ Anti-Patterns | X/15 detected | [list] |
| **Quality Score** | **X.XXX** | |
| **Token Efficiency** | **X.XX** | [bundle: XK tokens] |
| **Eval Readiness** | **X.XX** | [evaluate mode only] |
| **Rating** | **[rating]** | |

## Critical Issues
- **R[X.X] [Rule]**: [Evidence]. **Fix:** [Remediation.]

## Important Findings
### D[N]: [Dimension]
- **R[X.X] [Rule]**: [Evidence]. **Fix:** [Remediation.]

## Anti-Patterns Detected
- **A[X] [Name]**: [Evidence]. Confidence: [HIGH | MED | LOW].

## Best Practice Opportunities
1. **R[X.X]**: [What to do and expected impact]

## Token Economics
- **SKILL.md body**: [X] lines / ~[Y]K tokens
- **References**: [N] files / ~[Y]K tokens
- **Duplication**: ~[X]%
- **Token Efficiency**: [X.XX] [PASS | FAIL]

## Prioritized Remediation Backlog
| # | Issue | Rule | Effort | Impact |
|---|-------|------|--------|--------|
| 1 | [desc] | R[X.X] | [L/M/H] | [L/M/H] |

## Decision Log Entry
[Filled from the template]

## Evaluation Results (evaluate mode only)
[From the protocol's report template]
```

Quick depth uses a short form: the Minimum Checks table with PASS or FAIL and evidence per row, then the top 3 fixes. No Quality Score, since most rules were not checked.

### Batch Summary

```markdown
# Batch Summary: [YYYY-MM-DD]

| Skill | Rating | QS | Token Eff | Critical Fails | Top Issue |
|-------|--------|----|-----------|----------------|-----------|
| [name] | [rating] | [X.XXX] | [X.XX] | [N] | [one line] |

**Portfolio:** [N] Excellence, [N] Production Ready, [N] Minimum Viable, [N] Needs Work
**Average QS:** [X.XXX]  **Total footprint:** ~[X]K tokens
```

</output_structure>

<quality_gates>

## Pre-Completion Checklist

- [ ] Every target skill fully assessed, or the partial scope stated
- [ ] Every Critical rule has evidence
- [ ] Every script WARN confirmed or dismissed with a reason
- [ ] Anti-pattern scan complete (A1-A15)
- [ ] Scores computed in code; Rating matches score and tier conditions
- [ ] Token figures come from the script, not estimates
- [ ] N/A rules excluded from both numerator and denominator
- [ ] Backlog ordered by impact, then effort
- [ ] Decision log entry included

</quality_gates>

<references>

## Bundled Files

| File | Use | When |
|------|-----|------|
| `scripts/check_structure.py` | Run | Step 2, every mode except pasted content |
| `references/assessment-criteria.md` | Read | Standard or deep audit and remediate; evaluate. Rules, formulas, worked scoring examples, decision log template |
| `references/evaluation-protocol.md` | Read | Evaluate mode only. Scenario design, observation rubric, cross-model check, Eval Readiness, pre-built scenarios A to C |
| `references/remediation-patterns.md` | Read | Remediate mode, after the report. Fix pattern per rule, before/after examples, fixes that need the user |
| `references/eval-runs.json` | Read | Only when evaluating skill-assessor itself. Eval prompts, expected results, past cross-model runs |

</references>

## Minimum Checks

Used at quick depth or when the criteria file is unavailable.

| Rule | Check |
|------|-------|
| R1.1-R1.4, R1.14, R1.15 | Script: frontmatter, name, description limits |
| R1.9 | Description says WHAT the skill does |
| R1.10 | Description says WHEN to use it |
| R2.1 | Workflow has numbered steps |
| A1, A5 | Script: no missing or mismatched paths |
| A2 | Not everything in one file over 500 lines |
| A4 | Description not first person |

## Platform Notes

| Environment | Difference |
|-------------|-----------|
| Claude Code, Cowork | Full workflow. Evaluate mode can run scenarios in subagents. |
| claude.ai | Script runs in the code tool. Without folder access, ask for pasted content. Behavioral evals need the user to observe. |
| Claude API | No network or package installs; the script needs none. |

**State:** stateless. Each assessment stands alone. Batch keeps a running summary within the conversation.

## Known Deviations

| Rule | Deviation | Reason |
|------|-----------|--------|
| Naming | Noun phrase (`skill-assessor`) rather than gerund (`assessing-skills`) | Anthropic lists noun phrases as acceptable. Renaming would break routing in other skills. |
| D8 IDs | Script rules keep IDs R4.9 to R4.11 though they sit in D8 | Changing IDs would break past reports and decision logs. |
