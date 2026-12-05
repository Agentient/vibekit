---
name: "deepen-prompt"
description: "Rewrite a prompt to be deeper, not bigger: names the expert role, raw sources, methods and outside proof, then rewrites it. Use for 'deepen this prompt' or 'make it expert-level'."
---

# Deepen a prompt

This skill makes a prompt deeper without making it bigger. Depth means better inputs, better methods and outside checks. It does not mean more sections. The deliverable and scope of the original prompt stay the same.

## Step 1: Get the input (required, do this first)

The one required input is the text of the original prompt or task.

Look for it in this order:
1. Text the user pasted with the request, including text in `<task>` tags.
2. An attached file that contains the prompt.
3. A prompt the user clearly points to earlier in this conversation, such as "deepen the prompt above".

If none of these gives you one clear prompt, stop and ask for it before you do anything else. Use AskUserQuestion if it is available. Otherwise, ask in plain text. Ask only this:

> Paste the prompt or task you want deepened. If you have source material the work should start from (data, documents, specs), attach that too.

Do not guess the task, make up an example, or start the analysis while you wait. If the conversation has two or more possible prompts, ask which one.

Do not ask for these optional inputs up front:
- **Field.** Work it out in Step 2. Ask only if you can't tell.
- **Run or stop.** By default, stop after the rewrite. Run the new prompt only if the user said to.

## Step 2: Check whether depth is needed

If the prompt is a quick lookup, a simple transformation, or already names its raw sources, methods and checks, say so in one line. Then suggest only the changes that matter. Do not add depth that isn't needed.

## Step 3: Analyze

Answer these five questions in order. For each one, give up to 3 items, ranked by how much they would change the quality of the result.

1. **Field and role.** Name the specific profession that does this work for a living and is judged on the outcome. For example, say "sell-side equity analyst", not "finance expert". If the task spans two fields, name both. If you can't tell, ask the user before going further.
2. **What they would do that the user is not asking for.** For each item, say what goes wrong in the result if it is skipped.
3. **Rawest material.** Name the primary sources they would start from, instead of summaries, articles or AI output. For each source, say whether you can reach it now, whether the user needs to supply it, or whether neither of you can get it. Give the best fallback.
4. **Methods and tools.** Name each method or tool and the error it catches that a generalist approach would miss. If you can't say what it catches, leave it out.
5. **Outside proof.** Name what, other than the model or the user, would show the result is right: a dataset, a test, a market signal, a published standard or a reproducible calculation. Say what result would show it is wrong. If no outside check exists, say so plainly.

Label every item either **standard practice** (you can point to where it comes from) or **my judgment**.

## Step 4: Rewrite

Rewrite the user's prompt so it asks for exactly what Step 3 found.
- Keep the original deliverable and scope. Every addition must replace something or clearly change the result.
- List what you added and what you cut, one line each.
- Put the rewritten prompt in one code block, ready to paste. Use placeholders only where the user must supply material named in Step 3, item 3.

Stop after the rewrite unless the user asked you to run it.

## Output format

```
**Field and role:** [role(s)]

**What they'd do that you're not asking for**
1. [item] ([label]). If skipped: [consequence]

**Rawest material**
1. [source] ([label]). Access: [now / you supply / unavailable]. Fallback: [fallback]

**Methods and tools**
1. [method] ([label]). Catches: [error]

**Outside proof**
1. [check] ([label]). Shows it's wrong if: [result]

**Rewritten prompt**
[code block]

**Added:** [one line each]
**Cut:** [one line each]
```

## Rules

- Depth, not size. If the rewritten prompt is much longer than the original, cut until each line earns its place.
- Do not invent sources, standards, tools or credentials. If you can't say where a practice comes from, label it "my judgment".
- Outside proof must come from outside: not the model checking its own work and not the user's opinion.
- Use plain, literal language in the rewritten prompt. No metaphors or filler.