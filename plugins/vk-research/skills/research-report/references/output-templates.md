# Output Templates

Table of contents:
- The two-layer architecture
- Findings-mode top layer (default)
- Decision-mode top layer (opt-in)
- Evidence layer (shared)
- Layer 2 appendix (shared)
- Per-pattern body templates

---

## The two-layer architecture

Every report has the same shape: a short top layer read every time, a hard divider, then an evidence layer skipped by default. Only the top layer changes by mode. The skim/deep split is what protects an overloaded reader: the decision or the headline lives at the top and survives forwarding; the depth waits below for whoever needs it.

The two top layers are slot-for-slot parallel. The same evidence layer supports either, so switching modes swaps only the top five slots.

---

## Findings-mode top layer (default)

```
═══════════════════════════════════════════════
FINDINGS LAYER  (read every time; ~200 words; forwardable as-is)
═══════════════════════════════════════════════
1. WHAT WE LEARNED                       [3–4 sentences, ~60 words]
   The headline findings, written to survive being forwarded alone with zero
   context above. The "so what" of the research, not a topic list.
2. KEY INSIGHTS                          [exactly 3 lines, ~15 words each]
   The three non-obvious takeaways. Each carries its own "so what." Patterns
   and implications across the inputs, not restated facts.
3. CONFIDENCE & GAPS                     [2–3 lines, ~30 words]
   What is well-established vs contested vs unknown. Honest epistemic status,
   inherited from the source reports' tiers.
4. BIGGEST UNKNOWN                       [1–2 lines, ~25 words]
   The single most important open question, and the cheapest way to close it.
   One, not a list.
5. WHERE THIS FEEDS                      [1 line, ~15 words]
   What this synthesis is for / which downstream artifact or skill consumes it
   (skill, best-practice rules, formal document, blog, or a decision).
6. WORTH CHECKING                        [2 lines, ~25 words]
   Two questions the reader could send back as written, each naming the
   weakest load-bearing claim, figure, or missing context above. See below.
───────────────────────────────────────────────  ← hard divider
EVIDENCE LAYER  (skipped by default; no length cap — see below)
───────────────────────────────────────────────
```

Findings-mode never advises. If a recommendation appears in WHAT WE LEARNED or KEY INSIGHTS, remove it or confirm the user wanted decision-mode. KEY INSIGHTS is the guard against a flat data dump: if a line restates a cell value, replace it with the pattern behind the value.

---

### WORTH CHECKING rules (both modes)

This slot turns the gaps above into a next question the reader can act on. It helps a founder tell advice that is only sourced from advice that has been tested.

- Write each line in the first person, as a question the reader could paste back verbatim. Keep it under about 120 characters.
- Tie each line to something concrete in the top layer: a named figure, a reasoning step, or context the research had to assume. Generic lines such as "verify these facts" fail the slot.
- Aim the two lines at the lowest-tier claims the conclusion depends on. Draw from four checks: is this fact sourced, does this step follow, what context was assumed, and has anyone actually done this or is it only sourced?
- Leave the slot out when the user already asked for verification or citations inline, asked for the quick version, or the report only restructures material the user supplied. Write "None: verification was done inline" instead of padding.

---

## Decision-mode top layer (opt-in)

```
═══════════════════════════════════════════════
DECISION LAYER  (read every time; ~200 words; forwardable as-is)
═══════════════════════════════════════════════
1. THE CALL                              [3–4 sentences, ~60 words]
   The recommendation + what it commits you to. Written so it survives being
   forwarded alone, with zero context above it.
2. WHY                                   [exactly 3 lines, ~15 words each]
   Three load-bearing reasons. Each line carries its own "so what." Reasons to
   act, not findings.
3. CONFIDENCE & REVERSAL                 [2–3 lines, ~30 words]
   High / Med / Low + the one assumption it rests on + "Reverses if: [specific
   evidence]."
4. BIGGEST RISK                          [1–2 lines, ~25 words]
   The single thing most likely to make the call wrong, and the cheapest way to
   de-risk it. One risk, not a register.
5. NEXT ACTION                           [1 line, ~15 words]
   One verb, doable today. The next irreversible step, not a plan.
6. WORTH CHECKING                        [2 lines, ~25 words]
   Two questions the reader could send back as written, each naming the
   assumption or figure the call leans on hardest. See below.
───────────────────────────────────────────────  ← hard divider
EVIDENCE LAYER  (skipped by default; no length cap — see below)
───────────────────────────────────────────────
```

Decision-mode does not over-collapse. THE CALL is a recommendation, but the evidence layer still presents the real options and what distinguishes them, so the reader can override on a different weighting. A recommendation with no visible alternatives is a failure mode, not concision.

---

## Evidence layer (shared)

No length cap. Organize MECE by the active pattern (see per-pattern bodies below). Whatever the pattern, include:

```
6. EVIDENCE & DETAIL

   ## [Pattern-structured body]
   Full synthesis. Every entity covered on every axis (or the gap named).
   High-confidence claims in declarative prose; medium in conditional prose
   ("X holds if [condition]"); low with the authority handed to the reader.
   Preserve each source report's caveats. Attribute contested points to an
   analytical lens, not a model name.

   ## Where Entities Diverge        (2+ reports)
   The differentiating axes and why each entity sits where it does. Outliers
   and their cause.

   ## Open Questions & Gaps
   What no report covered; what only one report covered (single-source, capped
   confidence); cheapest next step to close each.
```

---

## Layer 2 appendix (shared)

Machine-readable, for downstream skills and audit. Separate under a clear header.

```yaml
synthesis_layer_2:
  inputs:
    - research_id: "..."
      pattern: "..."
      entity: "..."
      source_freshness: "YYYY-MM-DD"
  comparison_matrix:                 # 2+ reports
    axes: ["...", "..."]
    entities: ["...", "..."]
    cells:
      - entity: "..."
        axis: "..."
        value: "..."
        confidence_tier: 1|2|3       # inherited from source report
        source_report: "research_id"
  rolled_up_confidence:
    corroborated_claims: []          # supported across reports from different primaries
    single_source_claims: []         # capped at source tier
  freshness:
    stalest_input: "research_id"
    refresh_recommended: "YYYY-MM-DD"
  routing:
    mode: "findings|decision"
    feeds: "skill|rules|doc|blog|decision"
```

---

## Per-pattern body templates

Each shapes section 6. The essentials:

- **comparative_evaluation** — Entities × criteria matrix first, then per-axis insight, then the divergence section. In decision-mode, add a selection rationale tied to the criteria weights; in findings-mode, stop at the matrix + insight (neutral).
- **landscape_mapping** — Taxonomy with every category populated; note empty or thin categories explicitly (the gaps are findings).
- **user_research** — One block per persona (context, jobs-to-be-done, ranked unmet needs); a cross-persona section for shared vs distinct needs.
- **competitive_intelligence** — Per-competitor positioning; a differentiation section; what no competitor owns (the white space).
- **best_practices** — KB organized by dimension; idiomatic patterns with reasoning, anti-patterns with root cause, decision trees. Almost always findings-mode; route to project-instructions-writer for installable rules.
- **market_research** — Sizing, segments, dynamics; segment prioritization as findings, not a directive (unless decision-mode).
- **implementation_pattern** — Approaches with tradeoffs against the stated constraints; flag constraint violations.
- **economic_analysis** — Model summary, key assumptions, sensitivity ranges; lead with assumptions since they carry the uncertainty.
- **compliance_requirements** — Requirements register + constraint map; gaps and ambiguities flagged for follow-up.
