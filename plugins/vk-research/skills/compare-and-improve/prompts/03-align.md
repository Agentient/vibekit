# Align and classify

Partition all extracted units into topic clusters. Singleton clusters are valid;
uniqueness is derived from membership, not an A/B-specific relationship enum.
Within each multi-unit cluster, create a connected comparison graph of pairwise
relations. Preserve minority and outlier claims; do not majority-vote away disputes.

Normalize definitions, versions, timeframe, scope, and objectives first. Classify
relations as equivalent, complementary, refines, contradicts, tradeoff,
depends_on, different_scope, different_time, or different_abstraction. For refines,
left refines right; for depends_on, left depends on right. Only contradicts uses a
non-none conflict_type. Multiple relationship records may explain a complex topic,
but each directed pair must appear once. Choose the most decision-relevant relation.

A claim being more specific is not automatically a valid refinement. A fact and a
recommendation are not equivalent simply because their nouns match. Record
uncertain classifications as tentative/unclear so normalization receives attention.
Do not omit units that appear irrelevant: cluster them so the resolution stage can
reject them explicitly. Return Alignment.
