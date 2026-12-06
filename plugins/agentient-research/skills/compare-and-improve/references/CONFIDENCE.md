# Confidence, support, readiness, and quality

## Correction to the conceptual draft

Arbitrary weighted sums of evidence authority, logic, and model agreement are not
calibrated probabilities of correctness. Version 1.0.0 deliberately does **not**
implement the draft's numerical "proposition confidence" or labels such as 0.93
"exceptional certainty." There is no mathematical guarantee that synthesis C is
better than every input. No externally measured calibration dataset is bundled.

The package separates four concepts:

**Semantic classification certainty:** clear / tentative / unclear. This is a
judgment about the relation or extraction, not a truth probability.

**Proposition support profile:** support_level, applicability, assumption_status,
basis_summary and limitations. Evidence links retain support and refutation
separately. Correlated agreement never raises factual support automatically.

**Work-priority readiness:** an explicitly uncalibrated engineering heuristic:

`readiness = 0.50 * support + 0.30 * applicability + 0.20 * assumptions`

Value maps live in workflows/policy.json. Cluster priority is:

`min(1, importance * (1 - lowest_unit_readiness) + uncertain_relation_penalty)`

The uncertain-relation penalty is 0.25. This is a scheduling hint only. The current
controller emits it for visibility; it processes clusters in aligned order rather
than promising an optimized research schedule. A high readiness number cannot
bypass an evidence, contradiction, dependency, or release gate.

**Answer quality:** anchored criterion scores from 0–4; a weighted sum normalized
to 0–1. It is an ordinal-rubric summary, not a probability or statistically
significant estimate. No negative critical-criterion regression is permitted by
the default rule. Review must identify concrete gains before an improvement label
is emitted. Returning a qualified/no-material-gain result is valid.

## Evidence gates

Accepted supplied facts require direct applicable evidence from an actual supplied
context source. Accepted external facts require a genuinely accessed source and
appropriate freshness, authority, directness, and claim-specific support.
Applicable direct refuting evidence prevents unconditional acceptance. New scoped
units can distinguish outdated/context-specific contrary evidence rather than
pretending it disappeared. Unopened sources and shared model assertions do not pass.

Deductions and judgments still require semantically valid premises and reasoning.
The arithmetic evidence type is machine-recomputed. Other reasoning checks are not
formal proofs and must be identified as model/human judgments.

## Calibration extension, not shipped behavior

Only introduce probability estimates after collecting held-out, adjudicated cases
for a defined task distribution and evaluating calibration and decision utility.
Track model/prompt version, base rates, class balance, source dependence, and drift;
report calibration error with uncertainty. Do not repurpose the readiness heuristic
as a confidence score by renaming its field. No probability-pooling or calibration
service is included in this release.
