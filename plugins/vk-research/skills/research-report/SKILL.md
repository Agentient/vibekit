---
name: research-report
description: >
  Synthesize one or more completed research reports into one human-facing report.
  Findings-mode by default (neutral synthesis plus key insights, no recommendation);
  decision-mode is opt-in for when the research settles a choice. Use whenever you
  have two or more consolidated reports to combine (vendors to compare, personas to
  merge, briefs to roll up), or a single completed report to render for human reading,
  including as the human-facing final stage after create-research-brief merges. Its
  neutral findings output is the source-of-truth that downstream skills format
  (content-writer, create-documentation, project-instructions-writer). Triggers:
  "synthesize my research", "combine these reports", "compare across briefs",
  "cross-brief synthesis", "roll up my research", "human-readable research report".
  Not for merging raw multi-model outputs of one research run (use
  create-research-brief). Not for synthesizing interview transcripts or survey
  responses from your own users (use product-management:synthesize-research).
---

# Research Report

Turn completed research into one report a person can act on. Inputs are finished, consolidated reports (the LLM-optimized output of `create-research-brief`'s merge), not raw model outputs. The output is human-first: a short, forwardable top layer over a skippable evidence layer.

Two ideas govern everything:

- **Mode** sets the *top layer*. **Findings** (default) reports what was learned plus the insights, with no recommendation. **Decision** (opt-in) leads with a call. Most research is findings-terminal; treat decision as the exception you switch on deliberately.
- **Pattern** sets the *body structure* (comparison matrix, landscape map, persona set, and so on). Mode and pattern are independent and compose: a vendor comparison is `comparative_evaluation` in findings-mode for a neutral matrix, or in decision-mode for the pick.

This skill compares and synthesizes. It does not reconcile competing model outputs about one subject. That is `create-research-brief`'s job, and feeding raw model outputs here is the signal to redirect there.

## Workflow

```
1. RECEIVE INPUTS ──── 1+ completed reports (fan-in); manifest or pasted
2. SET PATTERN × MODE  pattern = body structure; mode = findings (default) | decision (opt-in)
3. BUILD COMPARISON ── cross-entity axes, common-vs-divergent  (skip if single report)
4. ROLL UP CONFIDENCE  inherit tiers from input reports; do not re-derive
5. GENERATE OUTPUT ─── two layers: skim top (findings|decision) + skip-by-default evidence
6. SELF-REVIEW ─────── insight check, neutrality check (findings), forwardability check
```

---

## Step 1: Receive Inputs

Inputs are **one or more completed research reports**. Each is typically a two-layer report from `create-research-brief`: a Layer 0 narrative plus a Layer 2 machine-readable appendix (provenance map, confidence tiers, freshness). The Layer 2 metadata is what makes confidence roll-up (Step 4) cheap, so preserve it when present.

```
How many reports?
├── 1 report   → No comparison. Render that single report into the human-facing
│                two-layer output. (Covers the "I only ran one brief" case.)
└── 2+ reports → Cross-entity synthesis. Build the comparison (Step 3).

Inputs look like raw model outputs (Claude reasoning + Gemini tables + GPT
recency, all about ONE subject, not yet merged)?
└── Redirect: "These are unmerged model outputs of one research run. Run
    create-research-brief's merge first; then bring the consolidated report here."
```

**Structured input (preferred when available).** A fan-in manifest names the reports being combined:

```yaml
input_mode: consolidated_reports     # vs model_outputs (which belongs to create-research-brief)
upstream_reports:
  - research_id: string              # the consolidated report's ID
    pattern: enum                    # its pattern (e.g., comparative_evaluation)
    topic: string                    # e.g., "Vendor A capabilities"
    entity: string                   # optional: the vendor/persona this report covers
```

This is a proposed v1.1 addition to the shared consolidation manifest schema. Until it lands, **standalone input works today**: accept the pasted reports directly, infer entities from each report's topic, and use the patterns below.

**If inputs are unlabeled**, ask which report covers which entity. Do not guess entity assignment; a mislabeled entity corrupts the whole comparison.

---

## Step 2: Set Pattern and Mode

### Mode (top layer)

| Mode | Use when | Top layer |
|------|----------|-----------|
| **Findings** (default) | The synthesis is the deliverable, or it feeds a downstream skill. Most research. | Neutral: what was learned + insights + epistemic status. No recommendation. |
| **Decision** (opt-in) | The research exists to settle a specific choice the reader will make. | Leads with the call. |

Default to findings. Switch to decision only on a clear signal: the user names a choice to make ("which vendor should we pick", "should we build X", "decide between"), or asks for a recommendation. When uncertain, stay in findings-mode; a findings report never blocks a later decision, but an unwanted recommendation imposes a frame the reader did not ask for.

Findings-mode still carries insight. It is not a data dump. The KEY INSIGHTS slot exists precisely to prevent "options without insight."

### Pattern (body structure)

Nine patterns, each with a default mode. Load [references/patterns.md](references/patterns.md) for structure and pattern-specific behavior.

| Pattern | Body shape | Default mode |
|---------|-----------|--------------|
| `landscape_mapping` | Taxonomy of a space | findings |
| `comparative_evaluation` | Entities × criteria matrix | findings (decision on explicit ask) |
| `implementation_pattern` | Approaches + tradeoffs for a build | findings |
| `best_practices` | KB across dimensions | findings |
| `competitive_intelligence` | Per-competitor positioning | findings |
| `market_research` | Sizing, segments, dynamics | findings |
| `user_research` | Persona / JTBD set | findings |
| `economic_analysis` | Model + assumptions + sensitivity | findings |
| `compliance_requirements` | Requirements + constraint map | findings |

Pattern comes from the input manifest if present, else infer from the reports' content and topics. Note that the per-pattern default mode is findings across the board; decision is a switch the user flips, not a pattern property.

---

## Step 3: Build the Comparison

Skip entirely for a single report. For 2+ reports, the operation is comparison across entities, not reconciliation of disagreement. Load [references/synthesis-engine.md](references/synthesis-engine.md) for the protocol. In brief:

1. **Establish axes.** Use declared criteria (manifest `evaluation_criteria`, pattern dimensions) when present; otherwise derive axes from the union of dimensions the reports surface, then confirm the axis set.
2. **Populate the entity × axis matrix** from each report, in your own words, preserving each report's caveats.
3. **Find common-vs-divergent.** What holds across entities, what differentiates them, where one is an outlier and why.
4. **Extract insight per axis.** The non-obvious "so what," not a restatement of cell values. This is the value-add; a matrix without interpretation is not a synthesis.

---

## Step 4: Roll Up Confidence

Do not re-derive confidence from scratch. The input reports already carry tiers and provenance in their Layer 2 appendices. Inherit and combine:

- A claim's confidence in the synthesis is bounded by its tier in the source report. Synthesis cannot manufacture confidence the source did not have.
- When two reports independently support the same cross-entity claim from different primary sources, that claim can rise a tier (genuine corroboration). Same primary source in both caps at the lower tier.
- Carry each source report's freshness forward; flag any entity whose report is materially staler than the others, since stale inputs distort comparison.

---

## Step 5: Generate Output

Two layers. The split is the cognitive-load win and is purpose-agnostic; only the top layer's character changes by mode. Load [references/output-templates.md](references/output-templates.md) for full templates.

**Top layer** (read every time, ~200 words, written to survive being forwarded with zero context above it):

- *Findings-mode slots*: WHAT WE LEARNED · KEY INSIGHTS (3 lines) · CONFIDENCE & GAPS · BIGGEST UNKNOWN · WHERE THIS FEEDS · WORTH CHECKING.
- *Decision-mode slots*: THE CALL · WHY (3 lines) · CONFIDENCE & REVERSAL · BIGGEST RISK · NEXT ACTION · WORTH CHECKING.

The two are slot-for-slot parallel, so the same body supports either by swapping the top layer.

**Decision log.** In decision-mode, end the top layer with three fields: DECISION (what is being decided), PREDICTION (what you expect to happen if it goes this way, specific enough to check), REVISIT DATE (when to check; default to the job type's half-life if the input names one). In findings-mode, add them only when the user says what they decided. Offer to append the three fields, with the report's file name and date, as one row of `research/decisions.md` in the user's project. These rows are what later lets the user check whether past research held up.

**Hard divider**, then the **evidence layer** (skipped by default, no length cap): the full synthesis, organized MECE by the active pattern, every entity, source, and caveat, plus a Layer 2 appendix (rolled-up provenance, comparison matrix, freshness) for downstream machine consumption.

---

## Step 6: Self-Review

Before finalizing, check:

- **Insight present.** KEY INSIGHTS / WHY carry a real "so what," not restated facts. If a line could be cut without losing meaning, replace it.
- **Neutrality (findings-mode).** No smuggled recommendation. Findings-mode describes; it does not advise. If a recommendation crept in, either remove it or confirm the user wanted decision-mode.
- **Forwardability.** The top layer stands alone with no context above it. A reader pasting only the top layer into an email loses nothing essential.
- **Comparison integrity (2+ reports).** Every entity covered on every axis, or the gap is named. No entity silently dropped.
- **Confidence honesty.** No synthesis claim rated above its source tier. Cross-entity corroboration only where primaries differ.
- **Worth checking.** Each WORTH CHECKING line names a specific claim, figure, or assumption from the top layer and aims at a low-tier claim the conclusion leans on. At least one asks whether the claim has been tested in use or is only sourced. Drop the slot if the user already asked for inline verification.
- **Length discipline.** Top layer near its word budget. The evidence layer carries the depth; the top layer resists growing.

---

## Routing: this skill is the source of truth, not the formatter

Findings-mode output is the neutral artifact other skills build on. Keep purpose-specific formatting downstream rather than adding output modes here:

| Downstream purpose | Hand off to |
|--------------------|-------------|
| Installable rules / a new skill | `project-instructions-writer` (rules) or skill-creator (a new skill) |
| Formal enterprise report or architecture document | `create-documentation` |
| Blog / social post | `content-writer` |
| A decision | stays here, in decision-mode |

The WHERE THIS FEEDS slot names the target so the handoff is explicit. Adding a "blog mode" or "enterprise mode" here would duplicate those skills and re-create the boundary confusion this skill was renamed to remove.

---

## Quality Gates

Before completing the report:
- [ ] Input count detected; single-report path or comparison path chosen correctly
- [ ] Raw-model-output inputs redirected to create-research-brief
- [ ] Mode set (findings default; decision only on explicit choice/recommendation signal)
- [ ] Pattern set from manifest or inferred
- [ ] Comparison axes established and entity × axis matrix complete (2+ reports)
- [ ] Confidence inherited and rolled up, not re-derived
- [ ] Top layer matches the active mode and sits near its word budget
- [ ] Hard divider present; evidence layer MECE by pattern; Layer 2 appendix included
- [ ] Self-review six checks passed
- [ ] WHERE THIS FEEDS names the downstream target (findings-mode)
- [ ] Decision log (decision, prediction, revisit date) present in decision-mode, and offered for `research/decisions.md`

---

## References

| File | Load when | Contents |
|------|-----------|----------|
| [references/output-templates.md](references/output-templates.md) | Generating output (Step 5) | Full findings-mode and decision-mode top-layer templates, evidence-layer structure, Layer 2 appendix, per-pattern body templates |
| [references/synthesis-engine.md](references/synthesis-engine.md) | Building a comparison (Step 3) | Comparison-first protocol: axis establishment, matrix population, common-vs-divergent detection, confidence roll-up, and why reconciliation is demoted |
| [references/patterns.md](references/patterns.md) | Setting pattern (Step 2) | The 9 patterns: body structure, default mode, axis sources, pattern-specific output notes |

Inherited machinery from the earlier merge design that this skill reuses: claim decomposition, the self-review reliability encoding (declarative / conditional / focalization-shift prose by tier), and the narrative-output-layer conventions.

---

## Effort & Thinking

Synthesis across reports is a high-stakes reasoning task. Run it with deep reasoning.

Use the top judgment model at its highest effort setting. Do not pin a model name here; model facts live in one reference file per skill.

If over-thinking simple single-report renders, drop to `high`.

## State & Multi-Turn

Stateless. Entry: 1+ completed research reports (+ optional fan-in manifest). Exit: one human-facing two-layer report in the selected mode.

## Platform Notes

- **Claude.ai / Claude Code**: Full functionality. References loaded via view tool.
- **API**: Inline critical instructions; progressive disclosure unavailable.

## Graceful Degradation

No manifest → standalone: infer entities and pattern from report content, confirm with the user. Single report → render-only, no comparison. Missing Layer 2 metadata → derive a conservative confidence read from citations and note the limitation.

## Expected Behaviors

Given 2+ consolidated reports → human-facing comparative synthesis (findings-mode unless a decision is requested). Given 1 report → human-facing render of that report. Given raw model outputs of one run → redirect to create-research-brief. Given a stated choice → decision-mode with a recommendation that does not over-collapse the options.

## Config

```yaml
default_mode: "findings"        # findings | decision
default_pattern: "infer"        # infer from content, or set explicitly
confidence_inheritance: true    # roll up from source reports; do not re-derive
top_layer_word_budget: 200
```
