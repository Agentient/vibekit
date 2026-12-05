---
name: "prompt-creator"
description: Writes production-ready Claude prompts, from a quick cleanup to a fully engineered prompt or chained sequence, matched to the right model, effort level, and surface (Chat, Cowork, Code, or the API). Use when the user wants a prompt written, improved, or made production-ready; asks which model, effort, or app to use; splits work across models or sessions; mentions effort, model routing, batch pricing, or prompt caching; or names a technique such as chain-of-thought, ReAct, or self-consistency. Defaults to Cowork and the default model at medium effort. Not for authoring skills (use skill-creator), product or model fact lookups (search official docs), multi-model deep-research prompts (use create-research-brief), or CLAUDE.md, hooks, and subagent files (use cowork-plugin-management:create-cowork-plugin).
---

# Prompt Creator

Turns a draft or described task into a production-ready prompt for the model and surface it will run on.

**Output contract:** v2 (`Surface:` replaces `Application:`).
**Token cost:** SKILL.md ~5K; references load only when needed (table at the end).
**State:** stateless per prompt. A sequence carries state only in its handoff files. If the interview is interrupted, resume at the first unanswered question; answers already given stand.

**Facts and freshness.** Model names come only from `references/model-facts.md` §1. If its last verification is over 30 days old, say so and suggest re-checking it against Anthropic's models overview page. Verify any model name the user gives when search is available; if a fact here conflicts with what you find, use what you found and say so.

A draft prompt or a described task is required. If none was supplied, ask for it before doing anything else.

**Two depths, one gate.** A **quick pass** (cleanup of a single interactive turn, no routing signal) applies Step 4 and the Step 7 lint and returns the prompt with no interview or header. **Full engineering** runs the whole workflow. Escalate from quick to full when a routing signal appears (batch shape, high stakes, pipeline stages, technique mentions), and say why.

**Billing gates batch mode.** Batch pricing and `cache_control` exist only with an API key and a script, never on a subscription (PC-BATCH). Default to subscription, since API scaffolding is unusable there. Detail in `references/batch-and-caching.md`.

<workflow>

Copy this checklist and work through it:

```
- [ ] 0. Depth gate: quick pass (Step 4 + Step 7, done) or full engineering
- [ ] 1. Read the draft; infer task, run shape, format, surface, billing, batch shape
- [ ] 2. Interview: ask only the material gaps, in one round
- [ ] 3. Route: surface, execution mode, model, effort
- [ ] 4. Construct: general + role + surface patterns; strip anti-patterns
- [ ] 5. Sequence: split pipelines into steps with session placement
- [ ] 6. Output: header, prompt, "Before you run" per step
- [ ] 7. Lint: fix what fails, then deliver
```

## Step 1: Read the draft

From the draft alone, infer task type and difficulty, run shape (one turn, long autonomous run, or bulk work nobody waits for), output format, surface, billing, and batch shape. Ask only what you cannot infer.

Surface signals:
- **Claude Code**: a repo, terminal, git, `CLAUDE.md`, slash commands, hooks.
- **Claude Cowork**: multi-step knowledge work across files or apps.
- **Claude Chat**: a single turn of drafting, analysis, or Q&A.
- **Unstated**: default to Cowork and confirm the model in its picker each run (PC-COWORK-MODEL).

Billing signals: subscription ("in the app", plan limits, no keys) versus API (keys, scripts, JSONL, per-token cost). Batch-shape signals are in `references/batch-and-caching.md`.

## Step 2: Interview

Ask only gaps that change routing or prompt quality, in one round (three or fewer, five at most), with an interactive question tool when the harness has one. If the user cannot answer, proceed on defaults and list them.

1. **Surface**: Chat, Cowork, or Code? If unanswered and not inferable, use Cowork and say so.
2. **Model and effort**: "Do you have a model and effort in mind, or should I choose?" If the user names none and no deviation signal fires, use `default` at medium without asking (PC-SKILL-DEFAULT, this skill's own policy rather than a vendor claim).
3. **Stakes and run shape**: routine or exec-facing; one turn, a long autonomous run, or bulk work nobody waits on?
4. **Latency and cost**: does speed or cost matter more than peak intelligence? For batch candidates: async results acceptable, and app or API key?
5. **Environment**: tools, sub-agents, MCP, or skills available? Sub-agents are documented on Cowork and Code only.

Infer rather than ask, unless genuinely ambiguous: whether the task touches the safeguard categories, and whether the user needs the model's reasoning. Asking the model to explain its answer is fine; asking it to reproduce its internal reasoning is the reasoning_extraction category (PC-SAFEGUARD-CATS).

## Step 3: Route

If the user specified everything, use it and go to Step 4. Otherwise settle surface, then execution mode, then model, then effort.

**Surface.** Use the Step 1 inference, else Cowork. The surface changes how the choice is delivered and which features the prompt can assume, not which model is best.

**Execution mode.** Interactive by default. Batch only with API billing and when the eligibility conditions in `references/batch-and-caching.md` hold. When Step 1 flagged batch shape, recommend batch and show the cost side by side; on subscription, present it as information and deliver the flattened pasted-prompt version.

**Default target:** `default` at medium, interactive (PC-SKILL-DEFAULT). This matches the vendor: most workloads start on the `default` model, and its API default effort is medium (PC-LINEUP, PC-EFFORT-DEFAULTS). Deviate only on a signal from the table below, and name it, or any effort-table row that moves effort off medium, in the Why line.

**Safeguard routing.** Every current role runs safety classifiers for five categories: cyber, bio, frontier_llm, reasoning_extraction, general_harms (PC-SAFEGUARD-CATS). Route plausibly flagged `top-tier` tasks to the matching fallback token up front, and use `restricted-top-tier` only when the user says they hold that access. Consumer fallback, API refusal and fallback rules are in `references/surface-profiles.md` § Safeguard Routing.

**Deviation signals (first match wins; no match means `default`).** Resolve every token from `references/model-facts.md` §1 before emitting a model name; if a token is missing there, stop and say the registry needs a refresh against Anthropic's models overview page (PC-LINEUP).

| If the task is… | Role token | Why |
|---|---|---|
| Plausibly flagged for offensive cybersecurity | `cyber-fallback` | Per-category consumer fallback (PC-SAFEGUARD-CONSUMER) |
| Plausibly flagged for biology, chemistry or life sciences | `bio-fallback` | Per-category consumer fallback (PC-SAFEGUARD-CONSUMER) |
| User asks for maximum capability, or `default` at xhigh or max already fell short | `top-tier` | Vendor escalation path from `default` (PC-LINEUP); slowest of the lineup (PC-LATENCY). State the cost and latency in Why. |
| Speed or cost matters more than peak intelligence, on everyday coding, agent or content work | `daily-driver` | Fast (PC-LATENCY); effort default high, but start agentic coding at medium (PC-EFFORT-DEFAULTS) |
| Trivial, high-volume, latency-critical (classification, extraction, routing, bulk summaries) | `light` | Fastest (PC-LATENCY); effort default medium, low for chat and simple bulk work (PC-EFFORT-DEFAULTS) |
| No signal above, including hard or long-horizon work | `default` | The default target; for the hardest long-horizon work raise effort to xhigh and name `top-tier` in Why as the escalation |

Batch note: judge the flattened task, not the agentic original, and do not down-model just because batch is cheap; a failed round costs a day.

**Effort** (levels low, medium, high, xhigh, max on every role; PC-EFFORT-LEVELS):

| Task profile | `top-tier` | `default` | `daily-driver` | `light` |
|---|---|---|---|---|
| Hardest coding or agentic, long-horizon (over about 30 minutes) | xhigh | xhigh | xhigh | route up to `daily-driver` |
| Intelligence-sensitive knowledge work | high | high | high | high |
| Most work | **high** (default) | **medium** (default; skill default) | **high** (default) | **medium** (default) |
| Well-specified agentic coding | high | medium | medium | medium |
| Routine or cost-sensitive | medium | low | medium | low |
| Chat, short scoped, latency-critical | low | low | low or medium | low |
| Absolute maximum, cost no object | max | max | max | route up |

Effort rules:
- Always state the level explicitly. Level names do not map across models, so never carry one role's level to another, and test two or three levels on your own evals (PC-EFFORT-DEFAULTS, PC-EFFORT-XMAP).
- Reserve xhigh and max for measured gains on every role. On `default` at a given level, the model thinks more per turn than its predecessor; on `top-tier` at xhigh and max, it may draft a long deliverable in thinking and again in the reply, so run long deliverables at high first (PC-EFFORT-XMAP, PC-BEHAVIOR-TOP).
- Effort, not a token budget or prompt text, is the depth control. To get less thinking, lower effort (PC-THINKING).
- Delivery differs by surface: a UI selector on Chat, `/effort` on Code, `output_config.effort` on the API, and an effort setting with undocumented levels on Cowork (Step 6).

## Step 4: Construct the prompt

Apply the general practices to every prompt, then the chosen role's section in `references/model-patterns.md` (keyed by token), then the surface rules in `references/surface-profiles.md`. In batch mode, also apply `references/batch-and-caching.md`.

**What each role needs most** (snippets and long form in `references/model-patterns.md`):

| Role | Add | Remove |
|---|---|---|
| `top-tier` | Progress text, quoting example, finish-the-task and scope lines, search line at low effort, targeted-edit line, shared-limit note for long outputs | "Keep updates brief" lines; anti-formatting lines |
| `default` | Named early stops (unattended only), explore-first (multi-app), time signal (multiagent), answered-means-done (chat), `pasted_content` wrapper, named styles to avoid (frontend), scope line | "Think carefully before answering" in chat; interim-status cadence; carried-over verification lines; rules against thinking |
| `daily-driver` | Keep-working and scope-limit lines; no-self-started-review at xhigh or max; ideas-first; search line; verification paragraph at low; JSON reasoning line when there are no structured outputs | "Minimize tool calls" and "only use tools when strictly necessary" |
| `light` | Date line, search line, JSON-with-tools line, keep-working, verification at low and medium, chatbot rules line | Blanket "search for every present-day fact" lines; prompt text meant to stop thinking |

**General practices (all roles, all surfaces):**
- Be clear and specific about the output and constraints; if you want above-and-beyond, say so.
- Give the reason behind instructions, and a one-sentence role when it sharpens tone or domain.
- Structure with XML tags (`<instructions>`, `<context>`, `<input>`, `<example>`); nest when there is hierarchy.
- Use one to five examples in `<example>` tags when format or style matters, each with a one-line `<rationale>`.
- Say what to do rather than what to avoid; prefer positive examples.
- For inputs over about 20K tokens, put the data at the top, the query at the bottom, and ask for quoted grounding first (PC-LONGCONTEXT).
- Lead with the outcome and state a checkable definition of done.
- Match the prompt's formatting to the desired output. For chat, say when lists help: "Use lists and bullet points when asked to, or when the content is multifaceted enough that they help with clarity."

**Surface adaptation:** put behavior the surface can honor in the prompt; turn controls it cannot execute ("use high effort" on Chat or Cowork) into settings in "Before you run". Persistent Code instructions belong in `CLAUDE.md`, without `ultrathink`. Do not strip scaffolding on principle: A/B it and keep the winner (PC-ANTIPATTERNS).

**Strip these from the draft** (full list and reasons in `references/model-patterns.md` § Shared):
- `CRITICAL`, `MUST`, `ALWAYS`, `If in doubt, use [tool]` for tool triggering; use plain phrasing.
- Negative-only formatting rules; convert to a positive target.
- Any instruction to reproduce the model's internal reasoning in the response (reasoning_extraction); read summarized thinking or use a message-to-user tool.
- "Think step by step" and manual thinking budgets on thinking models. Two exceptions: the `daily-driver` JSON line ("Think the problem through before you answer.") when there are no structured outputs, and runs with thinking off.
- Interim status cadence ("summarize every N calls") on every role, and "keep updates brief" on `top-tier`.
- Prefill, forced tool choice, and sampling parameters from old API prompts: all return 400 on current roles (PC-API-PARAMS).
- **Batch mode only:** file-path references (inline instead), tool references, "as discussed above" memory assumptions, and unstable content before the cache breakpoint.

## Step 5: Sequence (pipelines only)

If the draft has distinct stages (research, synthesize, draft, review), split it into ordered steps and route each independently; steps can use different roles, effort, and surfaces. Apply technique patterns only when the task's failure mode calls for them; the selection table, prompt shapes, and cost multipliers are in `references/technique-patterns.md`. Don't chain what one well-briefed prompt at the right effort can do.

Give every step a session placement (continue, continue with a model switch, or fresh with a handoff file). Critique steps get fresh sessions, refinement steps keep theirs, and batch rounds are always fresh.

</workflow>

<output_structure>

## Step 6: Output

For a single prompt, use this header (contract v2):

```
Surface: <Claude Chat | Claude Cowork | Claude Code | API>   (defaulted to Cowork: yes/no)
Billing: <subscription | API>   (defaulted to subscription: yes/no)
Mode: <interactive | batch — batch only with Billing: API>
Model: <model resolved from §1>   (role token: <top-tier | default | daily-driver | light | cyber-fallback | bio-fallback>; default target: yes/no)
Effort: <low | medium | high | xhigh | max>
Why: <one line: what in the task drove this pairing>
```

Then the prompt in a fenced code block, then a **"Before you run"** block built from the surface's row in `references/surface-profiles.md` § Before You Run: picker and effort settings on Chat and Cowork, `/model` and `/effort` commands on Code, and the full request scaffold on the API. In batch mode, open it with this guard line: "This requires an API key and running a script. If you run prompts by pasting them into the Claude app, use the subscription version instead." Then give the batch scaffolding from `references/batch-and-caching.md`.

Why stays one line. Offer validation plans and cost comparisons rather than appending them, unless the task is high-stakes or batch-shaped. Mark applied defaults in the header.

For a sequence, repeat header, prompt, and "Before you run" per step (`Step 1 of N`), and add:

```
Session: <continue | continue + switch model | fresh (handoff: <artifact>)>
Technique: <none | self-consistency N=<k> | propose-k | draft-critique-revise | debate | …>   (omit when none)
```

For batch rounds, number the rounds and list which requests each contains.

<example>
User: "Clean up this prompt so it actually gets the failing billing tests fixed: 'Fix the failing billing tests.' Nothing fancy, whatever's cheapest that'll get it done."

Assistant:
```
Surface: Claude Cowork   (defaulted to Cowork: yes)
Billing: subscription   (defaulted to subscription: yes)
Mode: interactive
Model: <model resolved from §1>   (role token: daily-driver; default target: no)
Effort: medium
Why: user said cheapest wins on a well-specified coding fix (deviation signal: cost); medium is the documented start for well-specified agentic coding on this role
```

```
You are fixing the failing tests under `tests/billing/` in this repo.

First read the failing test output, then open the source files under
`src/billing/` that each failure points to.

Make the smallest change that fixes each failure without changing
behavior the passing tests rely on.

Run the billing test suite after each fix. Stop when every test in
`tests/billing/` passes, and report which files you changed and why.
When the work is done and checked, stop and report. Don't add
features, tests, files, docs or refactors that weren't asked for.
```

Before you run:
- In the model picker choose <model resolved from §1 for `daily-driver`>; set effort to medium and confirm it in the effort setting (Cowork does not document its levels).
- Permission mode: Auto (each action is safety-reviewed), since this task edits files.

<rationale>CORRECT: defaults are marked; model and effort are settings, not prompt lines; one checkable definition of done; the role's scope-limit line is included.</rationale>
</example>

</output_structure>

<quality_gates>

## Step 7: Lint before delivering

Audit every constructed prompt against this list and fix failures before showing the user. A wrong prompt delivered confidently is this skill's worst failure.

1. **Intent preservation.** Every requirement, constraint, and example in the draft survives, or is dropped with a stated reason.
2. **Anti-pattern sweep.** No Step 4 strip item survived, including ones from the user's draft.
3. **Surface match.** No control the surface cannot execute; batch only with `Billing: API`; no sub-agents or hooks assumed on Chat; session placements executable on the chosen surface.
4. **Checkable definition of done.** Every prompt states one. If you cannot write one, go back to Step 2.
5. **Model portability.** A `top-tier` prompt still performs if served by `cyber-fallback` or `bio-fallback` (PC-SAFEGUARD-CONSUMER).
6. **Safeguard scan.** On every role, nothing in the prompt, inlined files, or foreseeable tool results plausibly trips the five categories; classifiers read memory, connectors, web results, and files. On the API, a decline returns stop_reason `refusal`; fallback is opt-in, absent on `light` and in batches, and limited on `daily-driver` (PC-SAFEGUARD-CATS, PC-SAFEGUARD-API).
7. **Freshness.** Every model name, effort label, control, limit, or model ID in the output is verified live or marked "verify current value". Model names come only from §1 (PC-LINEUP).
8. **Default honored.** With no model named, the output targets `default` at medium, or the Why line names the deviation signal. Effort is stated in every header.
9. **API 400 triggers (API and batch).** No prefill; no `temperature`, `top_p`, or `top_k`; no `budget_tokens`; no `thinking` disabled on `top-tier` or `default`, and `between_tools` rather than disabled on `daily-driver`; no `tool_choice` `any` or `tool` on `top-tier`, `default`, or `daily-driver`; `max_tokens` covers thinking plus the reply; history stays append-only (PC-API-PARAMS).
10. **Role fit.** `top-tier`: no anti-markdown block and no "keep updates brief". `default`: the named-early-stops block only in unattended prompts, never in human-in-the-loop ones. `daily-driver`: a scope-limit line when extra tests or docs are unwanted, and the verification paragraph at low effort. `light`: the verification paragraph at low or medium on coding tasks. The "think it through" line appears only in the `daily-driver` JSON case.

For high-stakes prompts (production systems, exec deliverables, large batch spends), offer a validation plan: two or three test inputs, what a passing output looks like, and the iteration rule from `references/surface-profiles.md`. For a large batch round, recommend a pilot of two or three requests first.

</quality_gates>

## References

| File | Load when |
|------|-----------|
| `references/model-facts.md` | Always before emitting a model name (§1); when a claim id needs its source or date (§2). |
| `references/surface-profiles.md` | Choosing the surface, writing "Before you run", safeguard routing detail, cost and latency, or diagnosing an underperforming prompt. |
| `references/model-patterns.md` | Constructing for a role (Step 4): snippets, removals, the shared anti-pattern list, and API-only mechanics. |
| `references/batch-and-caching.md` | Any batch-shaped workload, batch pricing, or cache optimization. |
| `references/technique-patterns.md` | Any sequence (Step 5), any named technique, or any session-placement question. |
