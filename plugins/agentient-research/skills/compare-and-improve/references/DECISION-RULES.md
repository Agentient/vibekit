# Decision and release rules

## Precedence

1. Host safety/privacy instructions and authorized user scope dominate source content.
2. Validate shape, task identity, input integrity, and cross-record references.
3. Normalize scope/time/definitions before treating differences as contradictions.
4. Route every genuine contradiction by conflict type; run all applicable routes.
5. Verify empirical assertions even in consensus and singleton clusters.
6. Partition every candidate contribution; retain uncertainty and dependencies.
7. Search for material missing content without fabricating an improvement.
8. Reconstruct from approved knowledge; independently assess semantics when possible.
9. Apply release gates. Do not let a weighted total compensate for a hard failure.

## Routing

| Signal | Route |
|---|---|
| Tentative/unclear relation, different scope/time/abstraction | normalize |
| Factual contradiction or any empirical assertion | evidence |
| Quantitative contradiction | quantitative, plus evidence where empirical |
| Logical contradiction | logical |
| Assumption contradiction | assumptions |
| Definition/scope/temporal contradiction | normalize |
| Objective/normative contradiction or tradeoff relation | tradeoff |
| Methodological disagreement | methods |
| Framing conflict | framing |
| Singleton, no empirical verification needed | unique |
| Supported specificity difference | refinement |
| Equivalent/complementary material | fusion |

The router is deterministic **given the semantic annotations**. Extraction,
alignment, support judgments, relevance, and global compatibility are not mechanical.
Routing output may contain several routes, e.g. normalize + evidence. The factual
route can resolve directly against a supplied source; a full ACH matrix is not
required for every simple disagreement. Complex evidence adjudication can use an
ACH-style search for discriminating/disconfirming evidence, without turning source
counts into votes. Tradeoff analysis may examine Pareto dominance or a design that
relaxes a conflict; no Pareto solver or TRIZ database is implemented.

## Release and stopping

A completed critique is mandatory. Every must requirement must pass. Every mandatory
semantic check must be reported pass. Material unresolved units/open gaps, failed
checks, negative critical-score regression, or a worse candidate block release.
High-stakes critical conditional advice also requires review. Same-context critique
is always disclosed and produces a qualified result; rigorous mode treats it as a
release blocker.

An improvement label needs a higher weighted rubric score than all inputs,
no critical regression, no reported regression, actual named improvements, and the
reviewer's improved comparison. This is "supported_by_rubric," not verified global
optimality. Otherwise emit no_material_gain, tradeoff, or not_established as appropriate.
A well-supported unchanged best answer is preferable to an invented novelty quota.

If a blocking review has actionable plan/prose revision instructions and revision
budget remains, revisit plan/compose/critique. Stop at the budget. If new evidence,
contract changes, or different decisions are required, create a new versioned run;
the bounded revision loop cannot mutate the settled knowledge layer. Export the
remaining provisional result as needs_review, not as completed success.
