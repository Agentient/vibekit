---
name: "project-instructions-writer"
description: "Write, distill, or audit Claude Project instructions: short, reasoned rules plus reference files. Use to create, rewrite, tighten, or score project instructions."
---

# Project Instructions Writer

Produce short, high-signal instructions for a Claude Project, plus the files that should hold everything else. Two modes:

- Write: the user wants new instructions, or wants an existing set rewritten. Run Steps 1 to 5.
- Audit: the user pastes existing instructions and asks to review, score, check, or audit them, or asks what is wrong with them. Run Steps 1, 3, and 6. Do not rewrite unless asked; offer the rewrite at the end.

If the request could be either, ask once: audit only, or audit and rewrite.

## Step 1: Check current guidance

Prompting guidance for Claude changes with each model generation. Before drafting or scoring, search for Anthropic's newest guidance on context engineering and Project instructions (claude.com/blog, support.claude.com, platform.claude.com/docs). If a newer source contradicts a principle below, follow the newer source and tell the user what changed.

Baseline used to write this skill: "The new rules of context engineering for Claude 5 generation models" (Anthropic, July 24, 2026). Its core points: let Claude use judgment instead of rigid rules, examples can narrow output, load detail only when needed, say things once, memory is automatic, rich references beat thin specs.

## Step 2: Gather inputs (Write mode)

You need three things:
1. The goal of the project: what work happens in it.
2. The audience and tone of the outputs.
3. The files the user has or plans to upload.

Pull these from what the user already gave you. Ask only for what is missing, in one round. If the user pasted a long existing prompt, treat it as the input to distill. Do not ask questions it already answers.

If the user has global preferences or account-level instructions, ask to see them or check them. Project instructions stack on top of those layers. Conflicts between layers make Claude spend effort reconciling them on every turn.

## Step 3: Sort every candidate instruction

Run each rule through these tests, in order. Stop at the first test that applies.

1. Derivable: could Claude work this out from the request, the files, or general competence? Cut. Typical cuts: "be accurate", "think step by step", "double-check your work", "be concise and helpful", anything obvious from the uploaded files.
2. Covered: does a global preference, memory, skill, or file already say it? Cut here.
3. Conflicting: does it pull against another rule, in this set or another layer? Merge into one rule.
4. Heavy: is it a procedure, style guide, template, data, or long list? Move to a reference file and add a pointer.
5. Silent failure: if Claude got this wrong, would the error go unnoticed until it cost something? Keep and state plainly. These are the non-derivable rules: audience, voice, decision boundaries, confidentiality, money, legal limits, and what "done" means.

If the user wants Claude to end answers with follow-up or review questions, use [references/closing-questions.md](references/closing-questions.md) instead of drafting that rule from scratch. Its skip rules are the part people leave out.

Also flag these style problems wherever they appear: rules with no reason, rigid if-then rules where judgment would do, worked examples, repeated rules, ALL CAPS or "IMPORTANT", and memory instructions such as "remember that I prefer".

## Step 4: Draft (Write mode)

Default structure. Drop a section if it would be empty. Never pad one.

```
## Role and context
Who Claude is working for, and the setting the work happens in.

## Objective
What this project exists to produce.

## Working rules
3 to 5 rules. Each states the behavior and, in one clause, why.

## Reference files
exact-filename.ext: consult when [task].
```

Writing rules for the draft:
- Length: aim for 150 to 350 words, hard cap 400. Instructions load into every conversation in the project, so each line competes for attention with the actual task.
- Give every rule its reason. Claude generalizes from the reason to cases the rule never named.
- Prefer judgment over if-then rules. "Match the register of the source document" beats a list of banned words. Use a hard rule only where a mistake is costly: privacy, money, legal, brand.
- No examples by default. Examples narrow the space of outputs. Use one only when a format must be exact, and put it in a reference file.
- Say each thing once. No repetition, no ALL CAPS, no "IMPORTANT".
- No memory instructions. Projects keep their own memory.
- Name reference files by exact filename and the task that should trigger reading them.
- Plain declarative sentences. Markdown headers are fine.

## Step 5: Output (Write mode)

Return, in this order:

1. The instructions in one fenced code block, ready to paste. Put the word count on the line after the block.
2. Upload as project knowledge: a table with columns `File | Contents | Why a file, not an instruction`. Include files the user should create from material moved out of the instructions.
3. What was cut, and why: one line per cut. Only when distilling an existing prompt.
4. Test before trusting: two prompts to run in the project. One ordinary task and one ambiguous edge case. For each, one sentence on what a good response does.

Keep commentary around these four parts to a few sentences.

## Step 6: Audit report (Audit mode)

Return, in this order:

1. Verdict, one line: Keep as is, Trim, or Rewrite. Rewrite when more than half the words are cut or move to files, or when any conflict touches a silent-failure rule.
2. Scorecard:

| Check | Result |
|---|---|
| Word count | [n], target 150 to 350, cap 400 |
| Rules with a reason | [x of y] |
| Derivable rules (cut) | [n] |
| Covered elsewhere (cut) | [n] |
| Conflicts | [n] |
| Heavy content (move to files) | [n] |
| Silent-failure rules kept | [n] |
| Style flags | [n] |

3. Line-by-line findings: a table with columns `Rule (short quote) | Test that applied | Action | Why`. Keep, Cut, Merge, Move, or Add reason. Cover every rule; group trivial cuts in one row.
4. Missing non-derivable rules: anything the project's goal implies but the instructions never state, such as audience, confidentiality, or what "done" means. Phrase each as a question only the user can answer.
5. Estimated size after fixes: word count if all actions are applied.

End with one line offering to produce the rewritten version through Write mode.