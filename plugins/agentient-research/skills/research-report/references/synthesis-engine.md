# Synthesis Engine

The core behavioral change from this skill's predecessor. The predecessor (the original multi-model merge tool) ran a reconciliation engine: take several sources researching one subject, decide which is right about each claim, resolve disagreement. That engine moved into `create-research-brief`, which owns the within-run model merge.

This skill does the opposite operation. Its inputs are finished reports about **different** entities (Vendor A vs B vs C; persona 1 vs 2 vs 3) or a single subject already settled. Different entities do not disagree with each other; A's report describes A, B's describes B. There is little to reconcile and much to compare. So reconciliation is demoted, and comparison is the primary engine.

Run reconciliation only inside the narrow case where inputs genuinely cover the same subject and conflict (rare here, since merged reports arrive pre-reconciled). If the inputs are unmerged model outputs of one subject, that is the merge job: redirect to `create-research-brief`.

---

## The comparison protocol (2+ reports)

### 1. Establish axes

Axes are the dimensions entities are compared on. Source them in priority order:

1. **Declared** — manifest `evaluation_criteria`, pattern dimensions (e.g., the 8 best-practice dimensions, JTBD dimensions). Use these as-is when present.
2. **Derived** — when none are declared, take the union of dimensions the reports themselves surface, cluster near-duplicates, and propose the axis set. Confirm the set with the user before populating, because the axes silently determine what the comparison can and cannot show.

Fixed axes give a clean, pre-structured matrix; derived axes surface dimensions you did not know to ask for. Prefer declared when the user has a known decision frame; prefer derived for exploratory comparisons.

### 2. Populate the entity × axis matrix

For each entity, fill each axis cell from that entity's report, in your own words, not lifted quotes. Preserve the source report's caveats on each cell. Tag each cell with the confidence tier it carried in the source report (Step 4 / roll-up).

Where a report is silent on an axis, mark the cell as a gap rather than inferring. An inferred cell looks like data and corrupts the comparison.

### 3. Detect common-vs-divergent

The interpretive core. Across the populated matrix:

- **Common** — what holds across all or most entities. Often the table stakes; name it so the reader stops weighing it.
- **Divergent** — the axes on which entities actually differ. These are where the comparison earns its value.
- **Outliers** — an entity that breaks the pattern on an axis, and the reason. An unexplained outlier is usually a data-quality flag, not a finding.

### 4. Extract insight per axis

For each divergent axis, state the non-obvious "so what": what the difference means for the reader, the tradeoff it implies, the second-order consequence. This is the line between a synthesis and a spreadsheet. A matrix with no per-axis interpretation has not been synthesized; it has been transcribed.

Insight is mandatory in both modes. It is the KEY INSIGHTS slot in findings-mode and the WHY slot in decision-mode.

---

## Single-report path

No comparison. Render the one report into the human-facing two-layer output, lifting its headline findings into the top layer and its body into the evidence layer. Inherit its confidence and freshness directly. This covers the "I only ran one brief" case without forcing a comparison structure onto a single subject.

---

## Confidence roll-up

Synthesis cannot manufacture confidence. The rules:

- A synthesis claim's tier is bounded by its tier in the source report. If Vendor A's report rated a capability Tier 2, the comparison cannot present it as Tier 1.
- A cross-entity claim supported by two reports citing **different** primary sources may rise one tier (real corroboration). Two reports citing the **same** primary source are one source; cap at the lower tier and note it.
- Carry forward freshness per source. Flag any entity whose report is materially staler than the others; comparing a fresh report against a stale one distorts every axis that touched the stale data.

---

## Decision-mode addendum

When the user has flipped to decision-mode, after building the comparison:

- Apply the criteria weights (declared, or confirmed with the user) to the matrix to produce a recommendation.
- State the recommendation in THE CALL, the load-bearing reasons in WHY, and the single condition that would flip it in CONFIDENCE & REVERSAL.
- Keep the options and their distinguishing axes visible in the evidence layer. The recommendation is a default the reader can override on a different weighting, not a replacement for the comparison.
