# Remediation Patterns

Fix patterns keyed by rule ID. Apply them to the copy in `remediated/<skill-name>/`, never to the source.

## Contents

- Fix table by rule
- Before/after: description
- Before/after: oversized SKILL.md
- Before/after: option overload
- Before/after: time-sensitive content
- Fixes that need the user

## Fix table by rule

| Rule | Fix pattern |
|------|-------------|
| R1.1 | Add a `---` block with `name:` and `description:` as the first lines. |
| R1.2, R1.3, R1.14, R1.15 | Rename to lowercase kebab-case, 64 chars or less, no "anthropic" or "claude". Rename the folder to match. Flag as breaking: other skills may route to the old name. |
| R1.4 | Cut to 1,024 chars or less. Remove XML tags. Keep WHAT, WHEN, and NOT-for. |
| R1.5, A4 | Rewrite in third person: "Generates…", "Use when…". |
| R1.6, R1.7 | Lead with one sentence of WHAT plus key terms, then trigger phrases. Target 40 to 120 words. |
| R1.8, R1.11 | Add "Not for X (use Y)." for each adjacent skill found in the inventory. |
| R1.12 | Replace private acronyms and vague words (helper, utils, data) with the terms a user would type. |
| R2.1, R2.2 | Number the steps. First step validates input. Last step delivers output. |
| R2.3 | Wrap major sections in `<workflow>`, `<output_structure>`, `<quality_gates>`. |
| R2.4 | Add an explicit IF/THEN gate where a wrong input or result should stop the flow. |
| R2.5 | Fragile step: give the exact command and say not to vary it. Open-ended step: state the goal and the heuristics. Give one default plus one escape hatch, not a menu. |
| R2.7, R2.8, A10 | Add a routing block: trigger phrases to mode, first match wins, one default. |
| R2.13 | Pick one term per concept and replace the synonyms. |
| R2.14 | Add a copyable progress checklist for workflows over 5 steps. |
| R2.15 | Add validate, fix, repeat. Prefer a script as the validator; otherwise a reference file used as the checklist. |
| R3.1, R3.12, A2 | Move detail into `references/<topic>.md`. Leave a pointer with a load condition. |
| R3.3 | Replace "read all references" with a table: file, load when, content. |
| R3.4, A3 | Keep the content in one place. Replace the copy with a one-line pointer. |
| R3.6 | Add a Contents list at the top of any reference over 100 lines. |
| R3.11 | Move what the nested file holds into the file SKILL.md points to, or link it from SKILL.md directly. |
| R3.13 | Delete explanations of things Claude already knows. Keep only project-specific facts. |
| R4.2, A1, A5 | Create the missing file, or remove the reference. Make link text match the target. |
| R4.3 | Name the tools the skill needs. Write MCP tools as `ServerName:tool_name`. |
| R4.4 | Reference the file from SKILL.md with a load condition, or delete it. |
| R4.9 | Catch expected errors in the script and print a specific message: what failed, what was found, what to do. Comment every constant with its reason. |
| R4.10 | Write "Run `scripts/x.py`" for execution or "See `scripts/x.py`" for reading. |
| R4.11 | List packages and the install command before first use. |
| R5.1, A14 | Replace absolute paths with paths relative to the skill folder. Use forward slashes. |
| R5.2, R5.3, R5.5, A9 | Add one table: environment, what works, fallback. |
| R6.1 | Add one line: stateless, session-scoped, or stateful, plus how to resume. |
| A7 | Add one concrete input and output pair for the main path. |
| A8 | Replace "takes 10 minutes" with depth names (quick, standard, deep). |
| A11 | Define each HIGH/MED/LOW level by a test. |
| A12 | Remove sections a simple skill does not need. |
| A15 | Keep the current method in the body. Move old methods to a collapsed "Old patterns" section with the date. |

## Before/after: description

Before (fails R1.5, R1.8, R1.10):

```yaml
description: I help you review architecture documents and diagrams.
```

After:

```yaml
description: >
  Reviews enterprise architecture documents and diagrams against ArchiMate
  and TOGAF conventions and returns a findings table. Use when the user asks
  to review, check, or critique an architecture doc, ADR, or capability map.
  Not for drafting new documents (use create-documentation).
```

## Before/after: oversized SKILL.md

Before: 720-line SKILL.md with the full rule table inline (fails R3.1, A2).

After: SKILL.md keeps the workflow and a pointer.

```markdown
## Step 4: Check rules
Evaluate every rule in `references/rules.md` (load in standard and deep depth).
```

## Before/after: option overload

Before (fails R2.5): "Use pypdf, pdfplumber, PyMuPDF, or pdf2image depending on the file."

After: "Use pdfplumber for text extraction. For scanned PDFs, use pdf2image with pytesseract."

## Before/after: time-sensitive content

Before (fails A15):

```
If before August 2025, call the v1 endpoint.
```

After: the body says "Call the v2 endpoint." A collapsed "Old patterns" section records the v1 endpoint and its deprecation date.

## Fixes that need the user

Do not apply these silently. Present them as decisions:

- Renames (R1.2, R1.3, R1.14, R1.15): other skills and saved prompts may use the old name.
- Removing a mode or capability (R7.6, A12): the user may rely on it.
- Routing to a skill that does not exist in the inventory (R1.11, R7.2): confirm the target name.
