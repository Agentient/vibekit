# Consolidation Reference (Phase 2)

## Consolidation Workflow

### Step 1: Receive & Match Outputs

1. Identify which content came from Claude, Gemini, (OpenAI if FULL)
2. Recall coverage matrix and consolidation mode from Phase 1
3. Confirm completeness; proceed with available if missing outputs
4. **Assess combined token volume** → Select context tier

### Step 1.5: Adversarial Merge Discipline (apply throughout)

These guardrails apply across every step below. They are the core of what this skill does that a naive merge does not.

1. **Down-weight self-claims.** No model's self-assessment is taken at face value. Where a model rated its own capability, backbone, or output, tag it `[self-reported]` and require external corroboration before trusting it. Models oversell themselves — in practice this catches a model "confirming" its own model version or asserting its own depth.
2. **Hunt divergence, not convergence.** Treat agreement as *suspect*, not corroborating — all models can share one stale source. Surface the disagreements to investigate; do not report consensus as truth without checking it.
3. **Asymmetric verification.** When a claim hinges on a gap between two entities, verify the **faster-changing side first**. Corollary: an official-source-bound model is **not** automatically the freshest — release notes lag overview/help pages during transitions, so a "disciplined" source can still be stale.
4. **Spot-check against independent live sources.** Pick the load-bearing claims (prioritize "model X backs workflow Y" and any control/version claim) and re-verify each against an **independent current source — not the inputs' own citations.** Model deep-research outputs often carry non-resolvable citation tokens (research-tool artifacts, not URLs), so a claim-to-source check against them is impossible.
5. **Bias-direction flags.** Before trusting a model's framing, flag and down-weight: (a) **self-promotion** (a model overselling itself), (b) **under-selling rivals**, (c) **spec-padding** (output padded with out-of-scope tables — a signal it optimized for tabulation over the asked focus).
6. **No citation is verification-free.** Verify 2–3 citations per load-bearing claim by hand regardless of source.

### Step 1.6: Judge Discipline (bias controls on the merger itself)

The merger is one vendor's model judging legs that include its own vendor's output. These four rules go into every merge prompt, in this order of importance (evidence: arXiv:2604.23178, TMLR Jun 2026; Panickssery et al. NeurIPS 2024; arXiv:2605.29800, May 2026).

1. **Reason on the rubric before any verdict.** Score each leg on factual accuracy, citation accuracy, completeness, and source quality, with the reasoning written out, before comparing legs. Chain-of-thought before judging is the best-supported single debiasing step; a rubric alone did little.
2. **Formatting is not a quality signal.** Style bias (a preference for markdown over identical plain prose) is the largest measured judge bias, 0.40 to 0.76 on four of five judges tested, against a 57% human preference. Gemini Deep Research often pastes as collapsed plain text. Instruct the merger to judge as if every leg were plain prose, and paste plain text where the app offers it.
3. **Score the merger's own vendor leg last.** Vendor tags stay (the [SELF] audit needs them), so the merger knows which leg is its own. Self-preference is established on 2024-era judges and heterogeneous on 2025-era ones; scoring own-vendor last on the same written rubric is the cheap control.
4. **Length and order carry no weight.** Verbosity bias runs in different directions by family (Claude prefers shorter, Gemini Pro longer, GPT-4o neutral). Position bias is now negligible (0.04 or less), so one line is enough; **do not use swap-and-tie**, which hurts on hard cases by 3 to 13 points.

**Wrong-is-expensive merges:** use a blind two-pass merge. Pass 1 wraps legs as `<leg_a>`, `<leg_b>`, `<leg_c>` and runs the full merge with the four rules. Pass 2 supplies the vendor key and runs only the self-claim (Step 1.5 rule 1) and false-confidence (Step 5) audits on the pass 1 draft. A second merge on a different vendor is a diff to investigate, never a second vote: nine frontier judges from seven families gave about two independent votes' worth of information, and the best single judge matched the panel.

**Majority is not resolution.** With three heterogeneous legs, about one in four divergent cases has the minority correct (arXiv:2606.29270). A 2-of-3 split is routed to source verification, not settled by count.

### Step 2: Triage Claims

| Claim Type | Handling |
|------------|----------|
| Factual assertions | Require cross-validation |
| Causal claims | Map reasoning chains; note divergence |
| Quantitative data | Flag discrepancies >10% |
| Recommendations | Tag as model interpretation |
| Unique insights | Preserve; flag provenance |

### Step 3: Apply Consolidation Mode

Execute selected mode per rules below.

### Step 4: Disagreement Protocol

```
Conflict detected
├── Can claims coexist? → Yes → Preserve both with context
├── Better sourced? → Yes → Favor; note alternative
├── [FULL] 2 of 3 agree? → Yes → Note majority; preserve dissent; verify against a source (majority is not resolution)
├── [DUAL] Both disagree? → Yes → Flag "contested; requires verification"
└── All diverge? → Flag "unresolved; requires verification"
```

### Step 5: False Confidence Audit

For unanimous claims on high-risk topics:
- Citation diversity: Different primary sources?
- Specificity: Verifiable or vague?
- Recency: Could this have changed?
- Contrarian check: Does credible dissent exist?
- Mechanism clarity: Do sources explain WHY?

### Step 6: Structured Output Checks (not generic self-review)

> These are **content checks with defined outputs**, not the generic "review your reasoning and revise" scaffolding that current models make redundant. Keep them. Do **not** re-add generic verification language to any prompt (see Prompt Hygiene in [tool-operating-profiles.md](tool-operating-profiles.md) §3).

After drafting, run these checks before finalizing:

1. **Internal contradiction scan**: Claims in one section contradicting another?
2. **Confidence tier audit**: Did any claim's confidence shift during writing? Update tier.
3. **Reasoning chain validation**: Do causal claims survive scrutiny?
4. **Coverage matrix check**: Compare actual coverage against Phase 1 plan. Flag gaps.
5. **Cross-domain synthesis check**: Were structural patterns from unrelated domains attempted?
6. **Constraint interaction scan**: Non-obvious interactions creating emergent implications?

### Step 7: Generate Output

Apply the consolidated output template below.

---

## Consolidation Mode Details

### Standard
**Process**: Triage → Reconcile conflicts → Synthesize with confidence tiers → Self-review
**When**: Moderate stakes, stable topics, good source availability

### Adversarial
**Process**:
1. Complete standard research
2. Feed Claude's output to ChatGPT for critique
3. Feed ChatGPT's output to Gemini for critique
4. Feed Gemini's output to Claude for critique
5. Claude self-reviews synthesis incorporating valid critiques

**When**: High stakes, contested topics, initial outputs seem too aligned

### Gap-Driven
**Process**:
1. Define expected coverage matrix BEFORE research
2. Run standard research
3. Audit coverage against matrix (Claude self-reviews)
4. Run targeted prompts for gaps
5. Include explicit gap analysis in output

**When**: Comprehensive requirements, due diligence, completeness paramount

### Confidence-Weighted
**Citation Quality Rubric**:
- 5: Primary authoritative (SEC filings, peer-reviewed, official stats)
- 4: High-quality secondary (Gartner, Forrester, quality journalism)
- 3: General secondary (industry pubs, news, press releases)
- 2: Tertiary/aggregated (Wikipedia, blogs)
- 1: Unsourced/model assertion
- 0: Unverifiable/suspicious

**Confidence**: `(Σ citation scores) / (max possible)` → Tier 1 (>75%), Tier 2 (50-75%), Tier 3 (<50%)

**When**: Executive-facing, investment decisions, evidence quality paramount

### Depth-First
**Process**: Lead with Claude → Validate with Gemini/ChatGPT → Fill gaps → Structured checks
**When**: Strategic decisions, nuanced topics, insight > coverage

### Breadth-First
**Process**: Lead with Gemini → Add depth + web verification with Claude → Update recency with ChatGPT
**When**: Landscape mapping, unfamiliar domains, coverage > depth

### Agentic
**Process**:
1. Ingest all outputs in single context pass (leverage 1M context if needed)
2. Autonomously build claims matrix and identify conflicts
3. Execute targeted web searches to resolve contested claims
4. Draft consolidated report with cross-domain synthesis
5. Self-review: contradictions, tier shifts, reasoning validation, coverage check
6. Revise and produce final output

**When**: All models completed, topic well-bounded, minimal human intervention
**Settings**: top judgment model at **High** effort (**Max** only for contested or high-stakes merges), web search ON, in a **fresh chat** (app/chat, not API). Paste legs as plain text where the app offers it; the merge prompt carries the Step 1.6 judge-discipline rules.
**In Claude Code**: the judge can be a fresh subagent with its own context, and the verification step (fetch live sources for the top N load-bearing claims) can run with web fetch before the report is written. The Gemini and ChatGPT legs stay manual in their apps. Untested against a hand-run fresh-chat judge; compare the two on the first real DUAL job.

### Premortem
Used by: disconfirmation.
**Process**:
1. State the expected answer or the decision about to be made, in one sentence.
2. Assume it failed one year from now. Each leg lists the most likely reasons, with evidence.
3. Rank the reasons by likelihood and by cost if true.
4. For each top reason, name the signal that would show it early (a kill criterion).
5. Find a published base rate for the reference class, or say none was found.
**Output**: Go or no-go, kill criteria, and the three decision-log fields.
**When**: Before a commitment that costs more than a week to reverse, or when a comparison came back unanimous on a contested topic.

### Per-Claim Verdict
Used by: tool-fact-audit, domain-finding-refresh.
**Process**:
1. Load the pinned claim table (claim, source, date, stale-by).
2. Check only claims past their stale-by date or named by a trigger.
3. For each, fetch the official source and give one verdict: still true, changed, or cannot verify. Quote the source and date.
4. Never re-stamp a claim without a fetched source. Abstain instead.
**Output**: A delta table (unchanged, changed, cannot verify) and the decision each change affects. Changes are proposed, then applied only when the user approves.

### None
Used by: outcome-retrospective, and any SINGLE job with one leg.
There is nothing to merge. Apply Steps 5 and 6 (false confidence audit, structured checks) to the single output, then add the decision-log fields.

---

## Context Optimization Patterns

**Two-Layer Narrative Architecture** — Layer 0 uses structural reliability encoding (prose form signals confidence) for human readers. Layer 2 uses YAML provenance maps for machine consumption. This replaces XML semantic isolation tags in the human-facing output.

**Layer 2 Structural Tags** — Within the Layer 2 appendix, YAML blocks with clear keys serve the same attention-anchoring function that XML tags previously served in the body. The provenance map, quality metrics, and freshness model are parseable by downstream skills.

**Context Capacity** — Leverage 1M context (beta) and 128K output:
- Include FULL unabridged outputs, never pre-summarize
- Produce comprehensive reports without artificial truncation
- strong long-context retrieval means model attends throughout context window

**Middle-Loss: Largely Resolved** — strong verified long-context retrieval:
- Executive summary at TOP still aids orientation
- Layer 2 appendix at END serves as structural anchor
- Section headers useful for navigability

**Self-Correction** — Self-review now includes narrative layer verification (no XML tags in Layer 0, structural reliability encoding applied, scene mode for tensions)

**Cross-Domain Synthesis** — Include Cross-Domain Synthesis section in Layer 0; the top judgment model's novel synthesis enables genuine cross-domain insight

---

## Consolidated Output Template

````markdown
# Consolidated Research: [Topic]

**Research Period**: [Date range]

---

## Executive Summary

[2-3 paragraphs following Todorov arc:
- DISRUPTION: What this research reveals that challenges or extends prior understanding
- TENSION: Key areas of disagreement or uncertainty
- RESOLUTION: Consolidated position, what's settled, what remains open

Use structural reliability encoding — declarative syntax for high-confidence findings, conditional for medium, focalization shift for low. No tier labels or XML tags.]

**Key findings:**
1. **[Finding 1]** — [One-line summary]
2. **[Finding 2]** — [One-line summary]
3. **[Finding 3]** — [One-line summary]

---

## [Major Topic Area 1]

### [Subtopic]

[High-confidence claims in declarative syntax. Present as established fact.]

[Medium-confidence claims in conditional syntax: "X holds if [condition]. Otherwise Y."]

#### Where the Evidence Splits: [Tension Topic]

[Scene-mode deliberation for contested claims. Attribute via analytical lens, not model name.]

Through a [first lens] perspective, [position + reasoning + evidence].

Through a [second lens] perspective, [counter-position + reasoning + evidence].

The tension resolves around [specific condition]. If [A], then [position 1]. If [B], then [position 2].

### [Subtopic]
[Continue pattern...]

---

## Cross-Cutting Analysis

### Comparison Matrix

| Dimension | [Option A] | [Option B] | [Option C] | Best For |
|-----------|------------|------------|------------|----------|
| [Dim 1] | [Value] | [Value] | [Value] | [Rec] |

### Decision Matrix

| Task/Scenario | Optimal Choice | Decisive Factor |
|---------------|----------------|-----------------|
| [Scenario 1] | [Choice] | [Why] |

### Cross-Domain Synthesis

[Pause temporal mode — interpretive reframing.]

1. **[Pattern]** (from [domain]): [How it maps, where analogy holds/breaks, actionable insight]
2. **[Pattern]** (from [domain]): [Same structure]

**Emergent constraint interactions**: [Non-obvious interactions creating implications not in any individual section]
**What conventional framing misses**: [Blind spots in standard thinking]

---

## For Downstream

[Actionable outputs for consuming skills/workflows]

**Key constraints established:**
- [Constraint]
- [Constraint]

**Would change conclusions if**: [Key assumptions that could invalidate findings]

---

## Coverage Gaps

| Expected Coverage | Status | Impact | Recommended Action |
|-------------------|--------|--------|-------------------|
| [Area] | [Limited / Missing] | [H/M/L] | [Action] |

### Unique Insights (Single-Source, High-Value)

[Integrate into narrative using Tier 3 encoding — focalization shift: "One analysis surfaced [insight], grounded in [evidence]. This hasn't been independently corroborated but warrants attention because [reason]."]

---

## Appendix A: Quick Reference

```
KEY FACTS: [Essential facts]
CONSTRAINTS: [Known limitations]
BEST FOR: [Primary use cases]
AVOID WHEN: [Contraindications]
```

### Decision Tree
```
[Primary question]?
├─ [Condition A] → [Recommendation A]
├─ [Condition B] → [Recommendation B]
└─ [Condition C] → [Recommendation C]
```

---

## Layer 2: Quality Infrastructure

> Machine-readable metadata for audit, downstream skill consumption, and quality
> verification. Consult when verifying a specific claim's evidence basis or
> checking overall research quality.

### Provenance Map

```yaml
provenance_map:
  claims:
    - id: "C-001"
      text: "[claim as stated in Layer 0]"
      layer_0_location: "[section]"
      confidence_tier: 1|2|3
      confidence_score: 0.XX
      sources:
        - model: "[model]"
          channel: "[channel]"
          citation_quality: 0-5
          key_citations: ["[source]"]
      same_primary_check: true|false
      dependency_chain: []
```

### Quality Metrics

```yaml
quality_metrics:
  coverage_ratio: [0.0-1.0]
  conflict_resolution_rate: [0.0-1.0]
  provenance_depth: [0.0-1.0]
  actionability_score: [0.0-1.0]
  staleness_risk: [0.0-1.0]
  dependency_chain_integrity: [0.0-1.0]
  cross_domain_synthesis_yield: [N]
```

### Freshness Model

```yaml
freshness_model:
  topic_volatility: high|medium|low
  estimated_half_life: 3_months|6_months|12_months
  recommended_refresh: "YYYY-MM-DD"
  staleness_indicators: ["[trigger]"]
  source_dates: {oldest: "YYYY-MM-DD", newest: "YYYY-MM-DD"}
```

### Self-Review Results

| # | Check | Result |
|---|-------|--------|
| 1 | Contradiction scan | [Result] |
| 2 | Confidence tier adjustments | [Result] |
| 3 | Dependency chain validation | [Result] |
| 4 | Coverage vs. plan | [Result] |
| 5 | Cross-domain synthesis | [Result] |
| 6 | Quality metrics consistent | [Result] |
| 7 | Freshness check | [Result] |

### Methodology Notes

- **Model mode**: [FULL/DUAL/SINGLE]
- **Models**: [Claude, Gemini, ChatGPT — name current versions per tool-operating-profiles.md]
- **Consolidation mode**: [Mode]
- **Context tier**: [Standard/Extended/Chunked]
- **Effort level**: [Claude Max for merge]
- **Research period**: [Dates]
- **Sources processed**: [Count and types]
- **Key conflicts resolved**: [Summary]
- **Remaining uncertainties**: [What couldn't be resolved]
````

---

## Consolidation Prompt Template

Use this prompt when ready to consolidate research outputs:

**Settings (select these before pasting; not part of the prompt):** a **fresh chat**, never the thread that ran the research. Top judgment model (see [tool-operating-profiles.md](tool-operating-profiles.md) §2). Effort **High**, Max only for contested or high-stakes merges. Web search **ON**. Paste each research output unabridged inside its own XML tag (`<claude>`, `<gemini>`, `<chatgpt>`), as plain text where the app offers it (Copy Contents in Gemini, Markdown export in ChatGPT). For wrong-is-expensive merges use the blind two-pass variant in Step 1.6.

```
I have research outputs from [models used] on [topic]. Consolidate into a
two-layer report: Layer 0 (human-facing narrative) + Layer 2 (machine-readable
quality appendix).

**Layer 0 — Executive Narrative (primary output):**
1. Executive Summary following disruption → tension → resolution arc
2. Confidence encoded through PROSE STRUCTURE, not labels or XML tags:
   - High confidence: declarative syntax, single position stated as fact
   - Medium confidence: conditional syntax, two paths with conditions named
   - Low confidence: hand authority back to reader ("Your context decides this")
3. When sources disagree, present as a deliberation SCENE:
   - Attribute via analytical lens ("Through a cost lens..."), NOT model name
   - Name what type of disagreement it is (factual, interpretive, optimization target)
   - State the resolution condition the reader needs to break the tie
4. NO XML tags (<high_confidence>, <contested>, <from_claude>, etc.) in Layer 0
5. Tables for comparisons and matrices — these are fine in Layer 0
6. Cross-Domain Synthesis: structural patterns from unrelated domains,
   emergent constraint interactions, conventional framing blind spots
7. For Downstream section: actionable outputs for consuming skills
8. Coverage Gaps: brief table of what's missing

**Layer 2 — Quality Infrastructure (appendix, separated by clear header):**
1. Provenance Map: per-claim YAML with model attribution, citation quality,
   tier scores, dependency chains, same-primary-source check
2. Quality Metrics: coverage_ratio, conflict_resolution_rate, provenance_depth,
   actionability_score, staleness_risk, dependency_chain_integrity,
   cross_domain_synthesis_yield
3. Freshness Model: volatility, half-life, refresh triggers
4. Self-Review Results: 7-check outcomes
5. Methodology Notes: mode, sources, conflicts, limitations

**Output checks (mandatory, these produce content):**
Report internal contradictions found, confidence tiers that shifted during writing,
coverage gaps versus the plan, and cross-domain patterns attempted. Confirm no XML
confidence tags in Layer 0, structural reliability encoding applied, scene mode for
all tensions.

**Judge discipline (mandatory, apply before triage and throughout):**
1. Reason on the rubric (factual accuracy, citation accuracy, completeness,
   source quality) for each leg, in writing, before comparing legs or stating
   any verdict.
2. Formatting is not a quality signal. Judge as if every leg were plain prose;
   do not reward markdown, headers, tables, or bold.
3. You are the same vendor as one of the legs. Score that leg last, on the same
   rubric, with the same written reasoning.
4. Length and paste order carry no weight. Do not use swap-and-tie. A 2-of-3
   split goes to source verification, not to a count.

**Citation integrity (mandatory):** for each load-bearing claim carried into the
consolidated report, quote the exact supporting sentence from the underlying source.
Flag any claim whose citation resolves but does not actually support it, and any
claim you cannot support from a primary source.

**Consolidation mode**: [Standard/Adversarial/Gap-Driven/Confidence-Weighted/
Depth-First/Breadth-First/Agentic]

**For contested claims**: Present as scene-mode deliberation with focalization
tags. Model attribution in Layer 2 provenance map only. In Agentic mode,
use web search to attempt resolution before presenting tension.

---

**Research outputs (INCLUDE FULL, do not pre-summarize):**

[Paste Claude output here]

---

[Paste Gemini output here]

---

[Paste ChatGPT output here] (if FULL mode)
```
