# Operating guide

## Execution boundary

Claude orchestrates the workflow; the Python CLI validates and advances it. There
is no hidden LLM client, no vendor API adapter, no autonomous multi-model panel,
and no guarantee that prompt instructions force correct judgments. The package is
executable as a Claude skill, not as a standalone semantic reasoning program.

Resolve the installed skill path and a user-authorized output directory. On every
stage run `next`, perform the semantic task in `task.json`, write the JSON envelope,
and call `submit`. The controller generates a minimal closed output schema and
scoped inputs. It performs structural/referential checks before committing a new
checkpoint. Code must not be replaced by an LLM's claim that validation succeeded.

## Input preparation

Use assets/input-template.json as a structural example, not as evidence. Change the
sample request and texts to real inputs. `responses` requires at least two entries;
`context_sources` is for provided evidence, scenario constraints, or authoritative
excerpts. `as_of` is the task's comparison date, not necessarily today's date.
Sources have stable IDs and exact text. Labels may identify their origin for the
user, but labels are omitted from semantic evaluation packets. The content itself
is not edited to hide identities, since that would destroy quote fidelity.

The controller stores an immutable input snapshot. Text offsets use zero-based
Unicode code points and end-exclusive slicing. Normalize neither line endings nor
Unicode after capturing offsets. Use one consistent source representation.

## Modes and budgets

`standard`: all eight stage types, empirical evidence gates, and bounded revisions.
`rigorous`: the same deterministic gates plus a genuinely isolated/external critic
for release. It is not a claim that more tokens or additional models guarantee truth.

Policy sets maximum revisions (default 2), units per source (default 120), clusters
(default 200), evidence items (default 80), and schema retries (default 2).
These are engineering safeguards, not empirically optimal settings. No API calls
are made, so the CLI does not meter model tokens or research requests. Claude must
respect available context/usage limits and explicitly report unavailable work.
Do not turn an omitted source or truncated response into a completed job.

Schema retries permit the initial attempt plus the configured number of corrections.
Accepted prior stages are retained. Syntax failures do not advance a stage. A failed
review may revisit plan -> compose -> critique. It cannot alter the frozen contract,
raw sources, or earlier adjudication. New evidence or a changed contract requires a
new job ID/input version; preserve the prior run for comparison.

## N-way comparison

Each source is extracted independently. Units form clusters; pairwise relationships
form a connected graph within each multi-unit cluster. This represents mixed groups
without an ambiguous single 'consensus' label. In a large cluster, a connected graph
reduces mandatory comparisons, but the semantic reviewer must look for conflicts on
uncompared pairs. No majority vote or model-count confidence boost is implemented.

## Resume and audit

`status` reads the current checkpoint; `next` regenerates the current packet.
`submit` accepts only the current task ID and archives the accepted envelope in
submissions/. Stage boundaries are checkpointed. A SHA-256 seal catches accidental
state/input edits, not malicious users who can rewrite the entire working folder.
Rejected submission contents are not archived by default; only their attempt count
is retained. The caller still owns the submitted result file.

A process interruption between writing a new checkpoint and its seal can leave a
mismatch. Preserve the folder and reconstruct from input.json and the accepted
submissions in a new directory; do not simply alter the seal. No distributed lock
or multi-writer coordination is provided. Use one controller writer per job.

## Outputs and honest completion

`synthesis.md`: readable answer with a status banner and evidence references.
`resolved-knowledge.json`: original request, source registry, policy, contract, units,
relations, decisions, evidence, and plan; validated as ResolvedKnowledge.
`decision-ledger.md`: source-neutral resolution decisions and retained conditions.
`validation-report.json`: release gate results and comparative rubric findings.
`uncertainties.md`: explicit uncertainty, qualifications, and unresolved blockers.
`candidate.json`: assertion-level structured rendering.
`run-state.json`: final checkpoint and concise event history.

`completed` means the encoded gates passed; it is not proof of truth or optimality.
`completed_qualified` means a usable result has disclosed review/evidence limitations.
`needs_review` means material issues remain; the answer is provisional and not
cleared for consequential action. Automatic scripts cannot certify semantic truth.
A score difference is not a statistical significance test.
