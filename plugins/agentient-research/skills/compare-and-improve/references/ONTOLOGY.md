# Canonical ontology and schema map

**Version:** 1.0.0. Normative structural definitions live in
schemas/core.schema.json. core.schema.yaml is an equivalent human-readable
serialization, not a second independently maintained contract. The small schema
wrappers have URN references; scripts/egcrs.py bundles definitions locally and
never resolves remote schemas. External validators must register core.schema.json
under `urn:egcrs:1.0.0:core` or use the controller's bundled schema.

| Entity / definition | Semantics and relationships |
|---|---|
| Input / Source / Policy | Frozen request, N response sources, provided context and bounded execution policy |
| Contract | Request-derived objective, requirements, criteria, assumptions, objectives, exclusions |
| Requirement | Must/should/could, explicit/inferred/domain origin, importance and acceptance test |
| Criterion | Anchored 0–4 quality assessment with weight and critical flag; never a truth vote |
| Assumption / Objective | Explicit context and value choices; stable IDs referenced by units |
| Unit | Typed semantic contribution, scope, epistemic type, dependencies, provenance and assessment |
| Span | Exact source text location: Unicode code points, start-inclusive/end-exclusive |
| Assessment | Classification certainty, support, applicability, assumption status, limitations |
| Cluster | Topic grouping whose membership partitions extracted units exactly once |
| Relation | Directed pairwise semantic relationship; N-way clusters may have mixed relationships |
| Evidence / EvidenceLink | Source record separated from claim-specific support/refutation/applicability |
| Resolution / Disposition | Case decision partitioning units into accepted/rejected/conditional/unresolved |
| Gap | Request-relevant omission with materiality, status, and resolution units |
| Insight | Joint-analysis inference linked to >=2 units and one new generated unit |
| Discovery | Gap scan, new contributions and their evidence/dispositions |
| Plan / SectionPlan | Approved-unit selection, dependency closure, explicit exclusions and disclosure obligations |
| Candidate / Section / Assertion | Reconstructed answer with exact assertion text and unit/evidence mappings |
| Review | Model/human semantic checks, A/B/.../C scores, coverage and reviewer limitations |
| ResolvedKnowledge | Self-contained canonical result including original request, source registry, policy, knowledge, decisions and plan |
| State / Event | Checkpoint and append-only accepted-submission event history |
| ValidationResult | Controller release result; distinct from the model's desired outcome |

## Typed contribution semantics

`kind` records the contribution's role: claim, recommendation, assumption,
definition, constraint, risk, tradeoff, method, example, structure, metric,
prediction, qualification, or reasoning.

`epistemic_type` is orthogonal: external_fact (empirical claim), supplied_fact
(bounded assertion about explicit user context), deduction (premise-derived),
judgment (assessment/recommendation), or hypothesis (speculative). A recommendation
can contain empirical premises, which need separate fact units. Semantic labels
are model judgments; mislabeling a fact as judgment can bypass a mechanical gate
and is therefore a mandatory live-review failure case.

Generated units must carry a derivation summary; extracted units require source
spans. `dependency_ids` means truth/decision dependency, not merely inspiration.
Insight.derived_from_unit_ids expresses provenance of the comparison, including
source ideas that may later be rejected. Do not make a corrected conclusion
logically depend on a rejected premise.

## Relationship semantics

Equivalent is semantic interchangeability under matching scope. Complementary adds
compatible coverage. Refines is directed: left is a supported refinement of right.
Contradicts means both cannot be accepted as stated under the normalized frame.
Tradeoff means different objectives can justify different choices. Depends_on is
directed left-to-right. Different_scope/time/abstraction is a normalization trigger,
not automatically an error. Unique content is a singleton cluster, not `unique_a`.

## Cross-record invariants

JSON Schema checks shapes, types, enums, required fields and bounds. The controller
also checks ID uniqueness, dangling references, weight sum, exact source quotes,
cluster partition/connectivity, disjoint dispositions, dependency cycles/closure,
provided-evidence excerpts, arithmetic, uncertainty retention, citation references,
review coverage, task sequence, and input immutability. None of these proves that a
paragraph actually entails a claim. That remains a semantic reviewer responsibility.

Evidence IDs begin with E (for example E1 or E-DOC-01) so rendered citation markers
can be checked deterministically.

Model identities do not appear as ontology authority. Evidence independence groups
record shared provenance but are not counted as numerical independent votes.
No consensus object manufactures a probability from model agreement.
