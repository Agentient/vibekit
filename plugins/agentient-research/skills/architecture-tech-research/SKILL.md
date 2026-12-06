---
name: "architecture-tech-research"
description: "Deep-dive research on a technology, tool, or vendor product, or on an entire domain's tech stack in a system architecture. Produces a tech-research brief covering four facets: vendor guidance, best practices, known limitations plus workarounds, and common pitfalls, each dated and sourced. Runs the full loop and returns a finished, dated brief, not prompts. Trigger on \"tech research brief on X\", \"deep dive on Y for the architecture\", \"pitfalls with Z\", \"sweep the integration stack\" (or any of the seven domains: infrastructure, data, integration, security, AI/ML, devops, application), or any research request framed as a system-architecture choice. Not for scoring one named vendor against others (use create-research-brief with the comparative-evaluation approach). Not when the user wants the research prompts themselves or research outside an architecture decision (use create-research-brief). Not for writing a deep-dive paper or point of view (use create-documentation). Merges the run's outputs with create-research-brief's merge prompt."
---

# Architecture Tech Research

Research feeds decisions. This skill exists so a Decide-stage choice in an
architecture is backed by dated, sourced evidence instead of Claude's
training-data memory of a tool that may have shipped three major versions
since.

## What this produces

A tech-research brief per technology, four sections, every claim sourced and
dated:

1. **Vendor guidance** — what the vendor or standards body says to do, and
   explicitly warns against.
2. **Best practices** — patterns that hold up in production, beyond what the
   vendor's own docs say.
3. **Known limitations + workarounds** — where the tech breaks down in
   practice, and what practitioners actually do about it.
4. **Common pitfalls** — mistakes teams make adopting or operating it, and
   how to avoid them.

One claim per paragraph, one or two sentences each, with its source on the
same line. Facet length follows what the research found.

## Two entry modes

### Single-technology deep dive

Trigger: The user names one technology ("research Apigee for MCP", "deep dive
on Kafka", "what are the pitfalls with Terraform Cloud").

Steps 1 through 4 run without pausing; the two stops are handing the user the
prompts and waiting for the model outputs.

1. Identify which domain(s) it belongs to — a message broker can touch
   integration and devops both. Read the matching reference file(s).
2. Assemble the four-facet topic brief for that technology.
3. Set depth per the escalation rule below.
4. Call `create-research-brief` to generate the per-model research prompts
   at that depth.
5. Hand the user the prompts. They run in the model apps create-research-brief
   currently recommends, not inside this skill.
6. When the user returns with the model outputs, hand them and the merge prompt
   supplied by `create-research-brief` to its merge prompt (FINDINGS
   mode), which executes the merge and produces the provenance-tiered report.
   Then reshape the merged result into the four-facet brief format below. Do
   not skip the reshape step; the merged form is organized by source
   agreement, not by these four facets.

### Domain-batch sweep

Trigger: The user names a domain, not a single technology ("sweep the
integration domain", "research the data stack for this architecture").

1. Read the domain's reference file.
2. Determine the technology list: pull it from an architecture draft if one
   is in context (no architecture-drafting skill is installed; skip this handoff), or
   from a stack the user has already named. If neither exists, propose the domain's typical stack
   from the reference file and confirm the list with the user before running
   anything — do not silently research a long list the user didn't ask for.
3. Run the single-technology flow per item. Batched means the calls for the
   whole list go out in one turn, so the user gets every prompt set at once
   rather than one technology per turn. Lean depth for all of them by
   default; escalate only the ones the user flags.
4. Roll the individual briefs into one domain-sweep document, same
   four-facet structure, one section per technology. Save that one document
   where the handoff section below says. Do not also save the per-technology
   briefs unless the user asks.

## Depth escalation rule

Lean (`create-research-brief` SINGLE or DUAL mode) is the default for every
technology, every time. These mode names are create-research-brief's, as
checked on 2026-09-02. Use whatever names that skill
currently defines, and say so if they differ from the ones here. Escalate
to FULL only when one of these holds:

- The user explicitly flags the technology as decision-critical.
- The technology is the subject of an active Decide-stage choice in an
  architecture draft, picking between it and a real alternative
  (no architecture-drafting skill is installed; skip this handoff).
- Lean-mode research surfaces a direct conflict between sources that a
  second or third model is actually needed to resolve — not just "more
  detail would be nice."

State the depth used at the top of every brief. Never silently upgrade to
FULL — ask first, since it's a real cost difference, not a formality.

## Output format

```markdown
---
title: <Technology> — Tech Research Brief
technology: <name>
domain: <one or more of: infrastructure, data, integration, security, ai-ml, devops, application>
researched: <YYYY-MM-DD>
depth: <the create-research-brief mode used, by its current name>
sources: <count>
status: draft
---

# <Technology> — Tech Research Brief

## Vendor guidance
...

## Best practices
...

## Known limitations + workarounds
...

## Common pitfalls
...

## Sources
- [Title](url) — date accessed
```

Every claim in every section carries an inline source. If
`create-research-brief`'s consolidated output doesn't source a claim, mark it
**"unsourced — verify before relying on it"** rather than presenting it as
fact. These briefs become evidence for a Decide-stage architecture choice; an
unsourced claim there is doing load-bearing work on a real decision, not
background color.

When you keep a source's wording, mark it as a quote and name the source in
the same sentence. Otherwise reword. A brief that repeats a vendor doc's
paragraphs without marks reads as the model's own finding, and the reader
cannot tell what was checked.

## Where the brief goes

Save the finished brief as a Markdown file in the project's `research/` folder (create it if missing), named `tech-research-<topic>-<YYYY-MM-DD>.md`, and tell the user where it is. If the project keeps a knowledge base with its own ingest process, hand the file to that process instead of writing into the knowledge base directly. A brief can name vendors under contract or people, so do not copy it into any shared or public location without the user's say-so.

## Domain reference files

Read only the one(s) relevant to the current technology or domain — don't
load all seven for a single-technology request.

- `references/infrastructure.md`
- `references/data.md`
- `references/integration.md`
- `references/security.md`
- `references/ai-ml.md`
- `references/devops.md`
- `references/application.md`

Each covers the canonical vendor/standards-body sources to check first for
that domain, and the pitfall categories that show up most often. A head
start on facets 1 and 4, not a substitute for the actual research. Facts in
these files (platform choices, GA status, spec governance, catalog versions)
were true when the file was last edited. Treat each as a claim to verify in
the research, not as a finding to copy into the brief.

## Not this skill

- Scoring one named vendor/product against a maturity archetype →
  create-research-brief (comparative evaluation).
- Writing the architecture document itself: this skill's output is the
  evidence for it (no architecture-drafting skill is installed; skip this handoff).
- Generating the raw multi-model prompts → `create-research-brief` (this
  skill calls it, it doesn't reimplement it).
- Keeping the pinned model/tool facts inside `create-research-brief` current
  → re-check the pinned tool facts in create-research-brief against vendor docs.