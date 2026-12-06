# Patterns

Nine synthesis patterns, inherited from the earlier multi-model merge design and kept intact. A pattern sets the *body structure* of the evidence layer and how axes are sourced. It does **not** set whether the report makes a recommendation; that is the mode, which defaults to findings for every pattern and is switched to decision only on an explicit choice/recommendation request.

Pattern selection: take it from the input manifest if present; otherwise infer from the reports' content and topics, and confirm if ambiguous.

| Pattern | What it synthesizes | Comparison axes come from | Default mode | Body notes |
|---------|---------------------|---------------------------|--------------|------------|
| `landscape_mapping` | The shape of a space or category | Taxonomy categories (declared or derived) | findings | Every category populated; thin/empty categories flagged as findings |
| `comparative_evaluation` | Entities measured against shared criteria | `evaluation_criteria` (declared) or derived dimensions | findings; decision on explicit "which/pick/decide" | Entities × criteria matrix → per-axis insight → divergence; decision-mode adds weighted selection rationale |
| `implementation_pattern` | Build approaches for a given architecture | The stated constraints + quality dimensions | findings | Approaches with tradeoffs; flag any that violate a hard constraint |
| `best_practices` | A knowledge base for a technology | The relevant dimensions (idiomatic, anti-patterns, ops, etc.) | findings | KB by dimension; route to project-instructions-writer for installable rules |
| `competitive_intelligence` | Competitor positioning | moat, positioning, pricing, features, strategy (or declared) | findings | Per-competitor blocks → differentiation → white space no one owns |
| `market_research` | Market sizing and dynamics | Segments, growth drivers, structure | findings | Sizing + segments + dynamics; segment prioritization as findings, not a directive |
| `user_research` | Personas and jobs-to-be-done | JTBD dimensions, need categories | findings | One block per persona; cross-persona shared-vs-distinct needs section |
| `economic_analysis` | A financial model | Model inputs, assumptions, sensitivity variables | findings | Lead with assumptions (they hold the uncertainty); then model + sensitivity ranges |
| `compliance_requirements` | A requirements/constraint set | Requirement categories, jurisdictions | findings | Requirements register + constraint map; gaps and ambiguities flagged |

## Pattern × mode quick notes

- The most common cross-brief jobs map to `comparative_evaluation` (vendors) and `user_research` (personas). Both default to findings; `comparative_evaluation` is also the most likely to be flipped to decision when the reader is choosing.
- `best_practices` is effectively always findings-mode: a KB is a reference artifact, not a recommendation. Its natural downstream is `project-instructions-writer` (rules) or skill-creator (a new skill).
- For any pattern in findings-mode, the WHERE THIS FEEDS slot should name the downstream consumer (a skill, a formal document, a blog post, or a pending decision), since the findings report is the source of truth those steps build on.

## Inheriting fuller detail

Where a pattern needs richer body structure than the notes above, adapt it in `references/output-templates.md`. Those templates carry per-pattern downstream-actionability tables and detailed section layouts that remain valid; this skill changes the engine and the top layer, not the per-pattern body conventions.
