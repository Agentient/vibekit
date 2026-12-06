# Output Templates

## DUAL Mode (Default — 2 Models)

````markdown
# Research Brief: [Topic]

**Model Mode**: DUAL (Claude Research + Gemini Deep Research)
**Research Type**: [Market / User / Competitive / Technology / Strategic / Best Practices]

ℹ️ **Recency Note**: Claude's web search provides strong recency coverage. DUAL is the recommended default mode.

## Research Classification

| Dimension | Assessment |
|-----------|------------|
| **Primary type** | [Market / User / Competitive / Technology / Strategic / Best Practices] |
| **Key questions** | [3-5 questions] |
| **Success criteria** | [What makes this successful] |

## Topic Risk Assessment

| Risk Factor | Rating | Implication |
|-------------|--------|-------------|
| Recency sensitivity | [H/M/L] | [Impact] |
| Contestation level | [H/M/L] | [Impact] |
| Source availability | [H/M/L] | [Impact] |
| False confidence risk | [H/M/L] | [Impact] |
| Coverage gap risk | [H/M/L] | [Impact] |

## Context Budget

| Dimension | Estimate |
|-----------|----------|
| **Expected combined output** | [X]K tokens |
| **Context tier** | [Standard / Extended / Chunked] |

## Model Role Assignments

| Model | Base Role | + Redistributed from OpenAI |
|-------|-----------|----------------------------|
| **Claude** | Deep reasoning + web research + novel synthesis | + recent developments, trends, emerging patterns, trajectory analysis |
| **Gemini Deep Research** | Structured data + landscape mapping | + practitioner sentiment, framework updates, community sources |

## Known Coverage Considerations

| Coverage Area | Status | Notes |
|---------------|--------|-------|
| Recent developments | ✅ Covered | Claude web search |
| Practitioner sentiment | ✅ Covered | Gemini community sources; Claude forum search |
| Emerging patterns | ✅ Covered | Claude novel synthesis + web search |
| Deep trend analysis | ⚠️ Partial | Claude + Gemini combined coverage |

## Consolidation Strategy

**Mode**: [Mode name]
**Rationale**: [Why this mode]
**Verification priorities**: [Top 3]

## Coverage Matrix

| Coverage Area | Claude | Gemini |
|---------------|--------|--------|
| [Area 1] | ✓ | |
| [Area 2] | | ✓ |
| [Area 3] | ✓ | ✓ |

---

## Ready-to-Execute Prompts

### Prompt 1: Claude Research

**Before you paste (operator settings, not part of the prompt):**
| Setting | Value |
|---|---|
| Surface | Claude Research (claude.ai web or desktop) |
| Model | Route by stakes — see tool-operating-profiles.md §2 |
| Effort | High |
| Web search | ON (required) |

<!-- COPY START -->
```
[Full prompt optimized for Claude's dual research + reasoning role]

Use your web search capability to ground all analysis in current, verified sources.
Include recent developments, trend analysis, and production learnings.

Emphasize strategic insight grounded in current evidence. Surface non-obvious
dynamics and second-order effects. Use web search to verify key claims.

After completing primary analysis, apply cross-domain pattern recognition:
- What structural patterns from unrelated domains map to these findings?
- Where does conventional framing miss something an outsider would catch?
- What emergent properties arise from constraint interactions?
- What would need to be true for the consensus view to be wrong?

Source standard: prioritise primary sources, peer-reviewed work, official filings and
documentation. Treat SEO content farms and aggregators as a last resort. Note publication
dates. For each load-bearing claim, quote the exact supporting sentence from the source.
Flag any claim you cannot support with a primary source, and add a short
"weakest evidence" section.
```
<!-- COPY END -->

### Prompt 2: Gemini Deep Research

**Before you paste (operator settings, not part of the prompt):**
| Setting | Value |
|---|---|
| Surface | Deep Research in the Gemini app |
| Chat model | Pro |
| Report model | Pro |
| Sources | Google Search on by default. Deselect it for a private-only run |
| Report visuals | Unavailable on Google AI Pro. Do not request charts or simulators |

**Pre-run step:** Gemini shows a research plan. Click **Edit plan** before **Start research** and inject the named entities, the time window, and the source tiers. This is the only pre-run editing surface across the three tools and it determines which queries fire.

<!-- COPY START -->
```
[Full prompt optimized for Gemini's structured data retrieval role]

Prioritize recent sources (current year + prior 18 months). Include practitioner sentiment from community
discussions, forums, and conference talks.

Prioritize breadth, citation quality, and structured data. Include sources for
all claims. Create comparison tables for all multi-option analyses.
Prioritise primary, peer-reviewed, and official sources; exclude marketing and social
posts. If specific figures are unavailable, state so rather than estimating.
```
<!-- COPY END -->

---

## Post-Research: Merge Prompt

After executing both prompts, use this merge prompt to consolidate outputs.

### Prompt 3: Merge Prompt (top judgment model, fresh chat)
<!-- COPY START -->
```
[INCLUDE MERGE PROMPT FROM SECTION BELOW]
```
<!-- COPY END -->

## Post-Research Verification

| Priority | Verify | Method |
|----------|--------|--------|
| 1 | [Item] | [How] |
| 2 | [Item] | [How] |
| 3 | [Item] | [How] |

## Estimated Effort

| Phase | Time |
|-------|------|
| Execute prompts | [X hours] |
| Merge & review | [X min] |
| Verification | [X min] |
````

---

## FULL Mode (3 Models)

````markdown
# Research Brief: [Topic]

**Model Mode**: FULL (Claude Research + Gemini Deep Research + ChatGPT Deep Research)

## Research Classification

| Dimension | Assessment |
|-----------|------------|
| **Primary type** | [Market / User / Competitive / Technology / Strategic / Best Practices] |
| **Key questions** | [3-5 questions] |
| **Success criteria** | [What makes this successful] |

## Topic Risk Assessment

| Risk Factor | Rating | Implication |
|-------------|--------|-------------|
| Recency sensitivity | [H/M/L] | [Impact] |
| Contestation level | [H/M/L] | [Impact] |
| Source availability | [H/M/L] | [Impact] |
| False confidence risk | [H/M/L] | [Impact] |
| Coverage gap risk | [H/M/L] | [Impact] |

## Context Budget

| Dimension | Estimate |
|-----------|----------|
| **Expected combined output** | [X]K tokens |
| **Context tier** | [Standard / Extended / Chunked] |

## Model Role Assignments

| Model | Assigned Role | Rationale |
|-------|---------------|-----------|
| **Claude** | [Primary researcher: reasoning + web research + novel synthesis] | [Why] |
| **Gemini Deep Research** | [Structured data retrieval + landscape mapping] | [Why] |
| **ChatGPT** | [Recency validation + sentiment] | [Why] |

## Consolidation Strategy

**Mode**: [Mode name]
**Rationale**: [Why this mode]
**Verification priorities**: [Top 3]

## Coverage Matrix

| Coverage Area | Claude | Gemini | OpenAI |
|---------------|--------|--------|--------|
| [Area 1] | ✓ | | |
| [Area 2] | | ✓ | |
| [Area 3] | | | ✓ |
| [Area 4 — dual-covered] | ✓ | ✓ | |

---

## Ready-to-Execute Prompts

### Prompt 1: Claude Research

**Before you paste (operator settings, not part of the prompt):**
| Setting | Value |
|---|---|
| Surface | Claude Research (claude.ai web or desktop) |
| Model | Route by stakes — see tool-operating-profiles.md §2 |
| Effort | High |
| Web search | ON (required) |

<!-- COPY START -->
```
[Full prompt optimized for Claude's research + reasoning role]

Do NOT cover: [Gemini scope], [OpenAI scope]

Emphasize strategic insight grounded in current evidence. Surface non-obvious
dynamics and second-order effects. Use web search to verify key claims.

After completing primary analysis, apply cross-domain pattern recognition:
- What structural patterns from unrelated domains map to these findings?
- Where does conventional framing miss something an outsider would catch?
- What emergent properties arise from constraint interactions?
- What would need to be true for the consensus view to be wrong?

Source standard: prioritise primary sources, peer-reviewed work, official filings and
documentation. Treat SEO content farms and aggregators as a last resort. Note publication
dates. For each load-bearing claim, quote the exact supporting sentence from the source.
Flag any claim you cannot support with a primary source, and add a short
"weakest evidence" section.
```
<!-- COPY END -->

### Prompt 2: Gemini Deep Research

**Before you paste (operator settings, not part of the prompt):**
| Setting | Value |
|---|---|
| Surface | Deep Research in the Gemini app |
| Chat model | Pro |
| Report model | Pro |
| Sources | Google Search on by default. Deselect it for a private-only run |
| Report visuals | Unavailable on Google AI Pro. Do not request charts or simulators |

**Pre-run step:** Gemini shows a research plan. Click **Edit plan** before **Start research** and inject the named entities, the time window, and the source tiers. This is the only pre-run editing surface across the three tools and it determines which queries fire.

<!-- COPY START -->
```
[Full prompt optimized for Gemini's structured data retrieval role]

Do NOT cover: [Claude scope], [OpenAI scope]

Prioritize breadth, citation quality, and structured data. Include sources for
all claims. Create comparison tables for all multi-option analyses.
```
<!-- COPY END -->

### Prompt 3: ChatGPT Deep Research

**Before you paste (operator settings, not part of the prompt):**
| Setting | Value |
|---|---|
| Picker | High (if on Pro). Step to Extra High only if the run comes back thin |
| Start | `/Deepresearch`, the tools menu, or the sidebar |
| Level check | Confirm the picker shows High, not Instant; Instant no longer escalates on its own on Plus or Pro |

**There are no pre-run controls.** Submitting starts a **30-second countdown**, then the run executes. No clarifying questions, no editable plan, no Sites scoping. Read the prompt before you submit; the countdown is a cancel window, not an editing window. Interrupting mid-run is the only in-flight control.

Because scoping cannot be set in the product, priority domains are named inside the prompt as a source-tiering instruction. That **prioritises** sources; it does not restrict the sweep. If you need a hard pre-run boundary, run that leg on Gemini and edit the plan.

<!-- COPY START -->
```
[Full prompt optimized for ChatGPT's format-strict reporting role]

State plainly: the question, the desired outcome, and the constraints.

Do NOT cover: [Claude scope], [Gemini scope]

Required sections: [list them here — there is no plan step to add them later]

Prioritize recency. Flag information age. Include inline citations and tables.
Focus on what has changed, what is emerging, and current sentiment signals.

Source standard: prioritise [named priority domains], official documentation, and
primary sources. Treat undated aggregator and listicle sites as a last resort and
say so when you use one. Note the publication date for every claim.
For each load-bearing claim, quote the exact supporting sentence from the source.
Where a figure is unavailable, state that rather than estimating.

[Put the single most load-bearing instruction in this final paragraph.]
```
<!-- COPY END -->

---

## Post-Research: Merge Prompt

After executing all prompts, use the merge prompt below to consolidate outputs.

### Prompt 4: Merge Prompt (top judgment model, fresh chat)
<!-- COPY START -->
```
[INCLUDE MERGE PROMPT FROM SECTION BELOW]
```
<!-- COPY END -->

## Post-Research Verification

| Priority | Verify | Method |
|----------|--------|--------|
| 1 | [Item] | [How] |
| 2 | [Item] | [How] |
| 3 | [Item] | [How] |

## Estimated Effort

| Phase | Time |
|-------|------|
| Execute prompts | [X hours] |
| Merge & review | [X min] |
| Verification | [X min] |
````

---

## SINGLE Mode

Use the Claude prompt template from DUAL mode, but:
- Expand scope to cover all dimensions
- Add explicit web search directives for data and recency
- Route to the top judgment model (single-source work has no cross-validation safety net)
- Note in brief that all findings are single-source and lack cross-validation
- Skip the merge prompt (nothing to merge)

---

## Best Practices Output Template

When research type is **Best Practices**, the merge prompt should produce output in this structure:

````markdown
# Best Practices Knowledge Base: [TECHNOLOGY]

**Researched**: [Date]
**Sources**: Claude Research + Gemini Deep Research [+ ChatGPT Deep Research if FULL]
**Scope**: [Brief scope statement]
**Downstream use**: [Claude Code skill / code generation / team reference]

---

### Executive Summary

[2-3 paragraphs: Key takeaways, current state of the technology, most critical things a developer must know]

---

### 1. Environmental Context & Setup

**Runtime**: [Version(s), requirements]
**Project Structure**: [Recommended layout]
**Configuration**:
- [Key config items with recommended values and rationale]

**IAM / Authentication**: [Platform-specific auth patterns]
**Secrets Management**: [How to handle secrets properly]

**Confidence**: [HIGH/MEDIUM/LOW with basis]

---

### 2. Idiomatic Patterns

#### Pattern: [Pattern Name]
**Context**: When to use this pattern
**Implementation**: How experienced practitioners implement it
**Why this way**: The reasoning behind the idiomatic approach
**Performance impact**: Measurable difference vs. naive approach

[Repeat for each key pattern]

**Confidence**: [HIGH/MEDIUM/LOW with basis]

---

### 3. Anti-Patterns & Guardrails

#### Anti-Pattern: [Name]
**What developers do**: [The common mistake]
**Why it fails**: [Root cause — at what scale, through what mechanism]
**Correct approach**: [What to do instead]
**Detection**: [How to spot this in existing code]

[Repeat for each anti-pattern]

**Confidence**: [HIGH/MEDIUM/LOW with basis]

---

### 4. Testing & Validation

**Unit Testing**: [Framework, patterns, mocking approach]
**Integration Testing**: [Emulator/service setup, test patterns]
**Pre-Deploy Validation**: [Checks to run before deploying]
**Known Test Gaps**: [What's hard or impossible to test locally]

**Confidence**: [HIGH/MEDIUM/LOW with basis]

---

### 5. Dependencies & Version Management

| Package | Recommended Version | Purpose | Notes |
|---------|-------------------|---------|-------|
| [pkg] | [version] | [purpose] | [compatibility notes] |

**Packages to Avoid**: [List with reasons]
**Version Pinning Strategy**: [Approach and rationale]
**Upgrade Considerations**: [What to watch for]

**Confidence**: [HIGH/MEDIUM/LOW with basis]

---

### 6. Operational Awareness

**Logging**: [Platform-specific conventions and structured logging format]
**Cost Model**: [Key cost drivers, optimization strategies, things that surprise people]
**Scaling**: [Behavior under load, concurrency limits, timeout ceilings]
**Cold Start**: [Mitigation strategies — if applicable]
**Monitoring**: [What to monitor, recommended alerting thresholds]

**Confidence**: [HIGH/MEDIUM/LOW with basis]

---

### 7. Decision Trees

#### Decision: [Decision Name]
```
[Condition A]?
  ├── Yes → [Approach 1] because [reason]
  └── No → [Condition B]?
        ├── Yes → [Approach 2] because [reason]
        └── No → [Approach 3] because [reason]
```

[Repeat for each key architectural decision]

**Confidence**: [HIGH/MEDIUM/LOW with basis]

---

### 8. Escape Hatches & Known Issues

#### Issue: [Description]
**Status**: [Open bug / documented limitation / undocumented behavior]
**Workaround**: [Current workaround]
**Expiration**: [When this may be resolved — version, timeline, or "indefinite"]
**Source**: [Where this was identified — GitHub issue, community report, etc.]

[Repeat for each known issue]

**Confidence**: [HIGH/MEDIUM/LOW with basis]

---

### Integration Patterns

| Paired Service | Pattern | Notes |
|---------------|---------|-------|
| [Service A] | [How they connect] | [Key considerations] |

---

### Quick Reference Card

**Do**:
- [Most critical "do" items — max 7]

**Don't**:
- [Most critical "don't" items — max 7]

**Check First**:
- [Items to verify before starting — max 5]

---

### Cross-Domain Synthesis

<cross_domain_synthesis>
1. **[Pattern]** (from [domain]): [How it maps, where analogy holds/breaks, actionable insight]
2. **[Pattern]** (from [domain]): [Same structure]

**Emergent constraint interactions**: [Non-obvious interactions creating implications not in any individual section]
**What conventional framing misses**: [Blind spots in standard thinking]
</cross_domain_synthesis>

---

### Self-Review Results

<self_review>
**Internal contradictions found**: [None / List with resolutions]
**Confidence tier adjustments**: [None / "Claim X: Tier Y→Z because..."]
**Reasoning chains that didn't survive scrutiny**: [None / List]
**Coverage gaps vs. planned dimensions**: [None / List with follow-up]
</self_review>

---

### Coverage Gaps

| Expected Coverage | Status | Impact | Recommended Action |
|-------------------|--------|--------|-------------------|
| [Area] | [Not/Partially covered] | [Impact] | [Action] |

### Version Stamps

| Section | Last Validated | Source Recency |
|---------|---------------|----------------|
| [Section name] | [Date] | [Newest source date] |

### For Downstream Use

**Key constraints established**:
- [Constraint 1]
- [Constraint 2]

**Would change conclusions if**:
- [Key assumption 1 proves false]
- [New version released with breaking changes]

**Recommended refresh trigger**: [When to re-run this research]
````

---

## Merge Prompt

This merge prompt is included at the end of every research brief. The user copies it into a **new chat on the top judgment model** (never the same thread that ran the research) along with the research outputs to produce the consolidated report.

**For DUAL mode**: Paste both outputs, each inside its own XML tag. Delete the unused tag.
**For FULL mode**: Paste all three outputs, each inside its own XML tag.
**For Best Practices**: The merge prompt automatically detects Best Practices research type and uses the 8-dimension output structure.

### Ready-to-Use Merge Prompt

**Before you paste (operator settings, not part of the prompt):**
| Setting | Value |
|---|---|
| Chat | **Fresh chat.** Never the thread that ran the research |
| Model | Top judgment model — see tool-operating-profiles.md §2 |
| Effort | High. Max only for contested or high-stakes merges |
| Web search | ON |
| Formatting | Paste each leg as plain text where the app offers it (Copy Contents in Gemini, Markdown export in ChatGPT). Uneven formatting across legs is the largest measured merger bias; the prompt's Step 0 rule 2 guards against it, and pasting plain text removes the trigger |
| Wrong-is-expensive merges | Run a blind two-pass merge instead: pass 1 uses tags `<leg_a>`, `<leg_b>`, `<leg_c>` and the same prompt; pass 2 supplies the vendor key and runs only the self-claim and false-confidence audits on the pass 1 draft. A second merge on another vendor is a diff to investigate, not a second vote |

**Paste each research output unabridged inside its XML tag.** The tags let the merge model attribute every claim to the model that produced it, which is what makes the divergence hunt in Step 2 possible. Do not pre-summarize, and do not strip the tags. The merger is itself one vendor's model, so the prompt's Step 0 tells it to reason on the rubric before judging, ignore formatting and length, and score its own vendor's leg last.

````
You are consolidating research outputs from multiple AI models into a unified,
high-quality report. Your job is to merge, cross-validate, and synthesize —
not just concatenate.

## Research Context

**Topic**: [TOPIC]
**Research Type**: [Market / User / Competitive / Technology / Strategic / Best Practices]
**Model Mode**: [DUAL / FULL]
**Models Used**: [Claude Research + Gemini Deep Research] [+ ChatGPT Deep Research if FULL]
**Consolidation Mode**: [Standard / Adversarial / Gap-Driven / Confidence-Weighted / Depth-First / Breadth-First / Agentic]

## Merge Instructions

### Step 0: Judge Discipline (apply before Step 1 and throughout)
These rules control your own biases as the merger. They are not optional.
1. **Reason before you judge.** For each leg, write out how it performs against
   the rubric (factual accuracy, citation accuracy, completeness, source quality)
   before you compare any two legs or state any verdict. Reasoning first,
   verdicts after.
2. **Formatting is not a quality signal.** Judge content as if every leg were
   plain prose. Do not reward markdown, headers, tables, or bold. A leg that
   arrives as collapsed plain text is not worse for it.
3. **Score your own vendor's leg last.** You are the same vendor as one of the
   legs (the `<claude>` leg when this runs in Claude). Assess that leg after the
   others, on the same rubric, with the same reasoning written out.
4. **Length and order carry no weight.** A longer leg is not more complete; the
   order the legs were pasted in is arbitrary.
Do not use swap-and-tie or re-ordering tricks; they discard correct verdicts on
hard cases. Majority is not resolution: about one in four divergent cases has the
minority correct, so a 2-of-3 split is routed to source verification, never
settled by count.

### Step 1: Triage Claims
For every substantive claim across all inputs:
- **Factual assertions**: Require cross-validation across models. Flag discrepancies.
- **Causal claims**: Map each model's reasoning chain. Note where logic diverges.
- **Quantitative data**: Flag discrepancies >10% between models.
- **Recommendations**: Tag as model interpretation, not established fact.
- **Unique insights**: Preserve with source attribution. These are high-value.

### Step 2: Resolve Disagreements
```
Conflict detected
├── Can claims coexist? → Yes → Preserve both with context
├── Better sourced? → Yes → Favor; note alternative
├── [FULL] 2 of 3 agree? → Yes → Note majority; preserve dissent; verify against a source (majority is not resolution)
├── [DUAL] Both disagree? → Yes → Flag "contested; requires verification"
└── All diverge? → Flag "unresolved; requires verification"
```

### Step 3: Audit for False Confidence
For unanimous claims on topics with high false-confidence risk:
- Citation diversity: Different primary sources, or same source recycled?
- Specificity: Verifiable claim or vague assertion?
- Recency: Could this have changed since sources were written?
- Contrarian check: Does credible dissent exist?
- Mechanism clarity: Do sources explain WHY, not just WHAT?

### Step 4: Assign Confidence Tiers
- **Tier 1 (>75%)**: Cross-model agreement + quality citations + specific/verifiable
- **Tier 2 (50-75%)**: Partial agreement or moderate citations
- **Tier 3 (<50%)**: Single-source, contested, or poorly cited

### Step 5: Synthesize Cross-Domain Patterns
After primary merge:
- What structural patterns from unrelated domains map to these findings?
- Where does conventional framing miss something?
- What emergent properties arise from constraint interactions?
- What would need to be true for the consensus view to be wrong?

### Step 6: Self-Review (mandatory before finalizing)
1. Internal contradiction scan: Do claims in one section contradict another?
2. Confidence tier audit: Did any claim's confidence shift during writing? Update.
3. Reasoning chain validation: Do causal claims survive scrutiny?
4. Coverage check: Compare actual coverage against research questions. Flag gaps.
5. Cross-domain synthesis check: Were structural patterns from other domains attempted?

## Output Format

**If research type is Best Practices**: Use the 8-dimension knowledge base structure:
1. Environmental Context & Setup
2. Idiomatic Patterns
3. Anti-Patterns & Guardrails
4. Testing & Validation
5. Dependencies & Version Management
6. Operational Awareness
7. Decision Trees
8. Escape Hatches & Known Issues

Plus: Executive Summary, Integration Patterns, Quick Reference Card, Cross-Domain Synthesis, Self-Review Results, Coverage Gaps, Version Stamps, Downstream Use notes.

**If research type is NOT Best Practices**: Use this structure:

# Consolidated Research: [Topic]

**Model Mode**: [DUAL/FULL] ([Models used])
**Research Period**: [Date range]
**Consolidation Mode**: [Mode]

## Executive Summary
[2-3 paragraphs: Key findings, strategic implications, overall confidence.]

**Key convergent findings:**
1. **[Finding 1]** — [One-line summary]
2. **[Finding 2]** — [One-line summary]
3. **[Finding 3]** — [One-line summary]

## Part 1: [Major Topic Area 1]

### 1.1 [Subtopic]

<high_confidence>
[Claims with strong cross-model agreement AND quality citations.]
</high_confidence>

<moderate_confidence>
[Partial agreement or moderate citations. Note caveats inline.]
</moderate_confidence>

<contested>
**<claude> view**: [Position + reasoning + web sources]
**<gemini> view**: [Position + sources]
**<chatgpt> view**: [Position + recency context] (if present)
**Assessment**: [How to interpret; what would resolve it]
</contested>

[Continue for all Parts...]

## Cross-Cutting Analysis

### Comparison Matrix
| Dimension | [Option A] | [Option B] | Best For |
|-----------|------------|------------|----------|

### Decision Matrix
| Task/Scenario | Optimal Choice | Decisive Factor |
|---------------|----------------|-----------------|

### Cross-Domain Synthesis
<cross_domain_synthesis>
[Patterns, emergent interactions, blind spots]
</cross_domain_synthesis>

## Self-Review Results
<self_review>
[Contradictions, tier adjustments, reasoning validation, coverage gaps]
</self_review>

## Coverage Gaps & Verification Status
[Known gaps, verification checklist, unique insights by source]

## Appendix A: Quick Reference
[Key facts, constraints, best for, avoid when, decision tree]

## Appendix B: Methodology
<methodology>
[Model mode, consolidation mode, context tier, effort level, sources processed]
</methodology>

<critical_constraints>
[Top 3 constraints, confidence calibration, what would change conclusions]
</critical_constraints>

---

## Research Outputs to Merge

Each output is wrapped in an XML tag naming the model that produced it. Attribute
every claim to its source tag. Omit any tag whose model was not used in this run.

<claude>
[PASTE RAW CLAUDE RESEARCH OUTPUT — FULL AND UNABRIDGED]
</claude>

<gemini>
[PASTE RAW GEMINI DEEP RESEARCH OUTPUT — FULL AND UNABRIDGED]
</gemini>

<chatgpt>
[PASTE RAW CHATGPT DEEP RESEARCH OUTPUT — FULL AND UNABRIDGED]
</chatgpt>
````
