# Reconstruct the candidate

Answer the original request from the plan and approved units. Do not concatenate
source passages or reopen rejected alternatives unless they are required to explain
an uncertainty. Match the section IDs and order in the plan. Preserve the user's
requested depth and format while keeping one coherent argument.

For every material statement, create an assertion record whose text occurs exactly
in its section. Map it to the units and accessed evidence actually supporting it.
One assertion may cite multiple units when it truly combines them. Empirical fact
assertions need their supporting evidence IDs. Add readable [E-ID] citation markers
in the section text for factual statements; the exporter provides the evidence list.
Never invent a marker, source, or retrieved fact. Record recommendations as such;
do not turn judgment into fact through a fluent rewrite.

If any supporting unit is conditional, conditional=true and the prose must visibly
preserve its condition. Put all plan.uncertainties_to_disclose strings, verbatim,
in candidate.limitations. Extra legitimate limitations are allowed. Do not erase
uncertainty merely to improve readability. New factual claims belong in a new
adjudication run, not this stage. Return Candidate.
