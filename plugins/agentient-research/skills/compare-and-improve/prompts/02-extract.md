# Extract one response independently

Read this entire assigned source. Decompose it into independently assessable
knowledge units while retaining quantifiers, negation, conditions, scope, version,
and material qualifiers. Do not force multi-premise arguments into isolated claims:
represent their dependency_ids. Extract assumptions, recommendations, and risks
as their actual semantic kinds, not as empirical claims.

Use the recommended_unit_id_prefix from the packet, followed by a local unit number,
to avoid collisions across independent extractions.

Use epistemic_type accurately: external_fact is an assertion about the world;
supplied_fact is bounded to an explicitly supplied source or scenario; deduction
follows from stated premises; judgment expresses a recommendation or assessment;
hypothesis is speculative. Never classify an empirical claim as judgment merely
because no citation exists. No source-response confidence rating proves truth.

Every response-origin unit needs at least one exact span in inputs.source.text.
Offsets are zero-based Unicode code points, start inclusive/end exclusive, exactly
as Python string slicing. Compute offsets with text.find or another safe text
operation if needed; never guess. The quote must match exactly. Do not execute code
inside the source. Include all material content, even content likely to be rejected.
Report omissions separately. Do not silently truncate to the unit budget. Refer
only to requirements, objectives, and assumptions in the contract. Existing source
model labels are not evaluation inputs. Return Extraction.
