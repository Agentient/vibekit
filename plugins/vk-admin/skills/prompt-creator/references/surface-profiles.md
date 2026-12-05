# Surface Profiles: Control Map, Before You Run, Safeguard Routing

Checked: see `references/model-facts.md` §4. Model names resolve from §1; this file uses role tokens only.

How prompting differs across the Claude surfaces, and what a constructed prompt can and cannot control on each. Load this when choosing the surface, writing the "Before you run" block, routing a task near the safeguard categories, or diagnosing an underperforming prompt.

## Contents
- Surface Control Map
- Before You Run (per-surface output contract)
- Safeguard Routing
- Cost, Latency, and Overthinking
- Prompt Iteration Decision Rule
- Items to Verify, Not Assume

The controlling fact: **on Claude Chat, model, effort and thinking are UI settings; on Claude Cowork the model picker and the effort setting are UI settings; the prompt owns only behavior within them. On Claude Code, they are commands the prompt package can include** (PC-CHAT-CONTROLS, PC-COWORK-MODEL, PC-CODE-CONTROLS). Never write a control directive a surface cannot execute; on Chat and Cowork it becomes a recommended setting in the output instead.

Surfaces in scope: Claude Chat (claude.ai web and Desktop), Claude Cowork, Claude Code, and the API for scripted use. On the API the `model` parameter selects the model by its dateless ID from §1; aliases exist only for pre-4.6 models, there are no `-latest` aliases, and there is no run or permission mode (PC-API-MODEL-IDS).

---

## Surface Control Map

Legend: **UI** = set in the interface. **Cmd** = slash command or CLI flag. **Prompt** = influenceable by prompt text. **Config** = settings or admin. **n/d** = not documented on the page reached. **none** = not available.

| Control | Claude Chat | Claude Cowork | Claude Code |
|---|---|---|---|
| Model selection | UI (picker next to the send button; "More models" for the full list). PC-CHAT-CONTROLS | UI (picker; its default is unverified for the current lineup, so confirm it each run; Team and Enterprise can set an org default, and Cowork remembers each member's last selection). PC-COWORK-MODEL | Cmd (`/model`, `/model <id>`, `--model`; aliases `best`, `fable`, `opus`, `sonnet`, `haiku`, `sonnet[1m]`, `opus[1m]`, `opusplan`; `default` clears any override rather than naming a model). Default model: `default` on every plan and the API. PC-CODE-CONTROLS |
| Effort | UI (selector on every current role; tiers Low, Medium, High, Extra high, Max; each model's recommended level is marked "Default" in the menu; `top-tier` defaults to Medium here). PC-CHAT-CONTROLS, PC-EFFORT-DEFAULTS | UI (effort setting; levels not documented, so name the level and ask the user to confirm it; `top-tier` defaults to Medium). PC-COWORK-MODEL | Cmd (`/effort low\|medium\|high\|xhigh\|max`; no argument opens a slider; `/effort auto` clears the saved level; `max` is session-only unless `CLAUDE_CODE_EFFORT_LEVEL` sets it). Model defaults: `default`, `daily-driver` and `light` start at medium, `top-tier` at high. `ultracode` is a setting that has Claude orchestrate dynamic workflows and leaves effort unchanged; `--effort ultracode` turns it on and sets xhigh. PC-CODE-CONTROLS, PC-EFFORT-LEVELS |
| Thinking | UI ("Thinking" or "Extended" toggle; cannot be turned off on any current role). PC-THINKING | none documented. PC-COWORK-MODEL | Cmd / Config (`ultrathink` in the prompt for one turn, without changing the effort sent; `alwaysThinkingEnabled`; Option+T or Alt+T; `MAX_THINKING_TOKENS=0`). PC-CODE-CONTROLS, PC-CODE-PERMISSIONS |
| Tools / MCP / Skills | UI (web search and Research in the "+" menu; Artifacts, chat search and memory are settings toggles; **no hooks or sub-agents**). PC-CHAT-CONTROLS | Subagent coordination documented; plugins bundle skills, connectors and sub-agents; hooks n/d. PC-COWORK-CONTROLS | Config / Prompt (MCP, skills, sub-agents, hooks; `.mcp.json`, `/mcp`, `CLAUDE.md`) |
| Context / files | UI (Projects; Memory) | Runs on Anthropic's servers in an isolated environment, reaching local files, browser and computer through the Claude desktop app. PC-COWORK-CONTROLS | `CLAUDE.md` and auto-memory persist; compaction re-attaches the first 5,000 tokens of each invoked skill within a 25,000-token combined budget; `context: fork` runs a skill in a subagent. PC-SKILLS |
| Permission / run mode | none. PC-CHAT-CONTROLS | UI: Manual (approve each action), Auto (each action safety-reviewed, unsafe ones blocked; uses more of the usage limit), Skip (no pause, no automatic check). The new experience shows only Auto and Manual, with Manual the default. PC-COWORK-CONTROLS | UI / Cmd (Shift+Tab, or `claude --permission-mode <mode>`; modes default (Manual; `manual` also accepted), acceptEdits, plan, auto, dontAsk, bypassPermissions; auto is the starting mode for interactive sessions on current versions). PC-CODE-PERMISSIONS |
| What the prompt owns | Verbosity, scope, tone, tool eagerness within the chosen model and effort | Same; permission mode is a UI choice | Behavior via prompt, `CLAUDE.md` and skills; `ultrathink` is the one keyword that shifts thinking, for one turn |

Coverage note: Chat documents its effort tiers but not per-plan availability; Cowork documents an effort setting but not its levels, and no Cowork thinking control.

---

## Before You Run (per-surface output contract)

What the prompt can carry, and what Step 6 hands back as a setting.

**Claude Chat.** The prompt cannot set model or effort. Write: "In the model picker (next to the send button; 'More models' for the full list) choose `<model resolved from §1>`; set Effort to `<Low | Medium | High | Extra high | Max>`." Thinking is always on for every current role, so say "thinking: on (cannot be turned off)" (PC-CHAT-CONTROLS, PC-THINKING). Mention web search or Research in the "+" menu when the prompt needs them.

**Claude Cowork.** Write: "In the model picker choose `<model resolved from §1>`; set effort to `<level>` and confirm it." The default model may not be the role you want, so always state it; on Team and Enterprise an org default and last-selection memory apply (PC-COWORK-MODEL). State the permission mode: Manual or Auto (Skip only where the user's version shows it). Recommend Auto only when the task changes files or system state and the user accepts that, and for scheduled or unattended runs, where Manual stalls with nobody to approve (PC-COWORK-CONTROLS).

**Claude Code.** Give the commands to run first: `/model <model resolved from §1>` (or an alias that resolves to it on the Anthropic API) and `/effort <level>`. Always emit both: Claude Code's own default is `default` at medium, which may not be the routed pairing. `max` applies to the session only unless `CLAUDE_CODE_EFFORT_LEVEL` sets it. `ultracode` is not an effort level; suggest it only for wide, dynamic multi-step work. `ultrathink` in one message asks for deeper reasoning on that turn; keep it out of `CLAUDE.md`. Permission mode is a UI or CLI choice the prompt does not set (PC-CODE-CONTROLS, PC-CODE-PERMISSIONS). Put persistent behavior in `CLAUDE.md`.

**API (interactive scripts).** Emit the request scaffold rather than settings: `model` (dateless ID from §1), `max_tokens` covering thinking plus the reply, `output_config.effort`, the `thinking` setting allowed for the role, and any beta headers the prompt relies on (model-patterns.md § API/Console only).

**Batch (Billing: API only).** Emit the full scaffolding: a per-round request template, a JSONL or submission snippet, the splitter script, and a cost estimate at batch rates showing the cached-prefix effect and the interactive comparison. Open with the subscription guard line from SKILL.md Step 6, then give the subscription-equivalent pasted-prompt sequence. Templates in `references/batch-and-caching.md`.

Default surface: when unstated and not inferable, use Claude Cowork and say so. A Cowork-shaped prompt degrades gracefully if the user is actually in Chat; the reverse can assume capabilities Chat lacks.

---

## Safeguard Routing

Checked: see `references/model-facts.md` §2 rows PC-SAFEGUARD-CATS, PC-SAFEGUARD-CONSUMER, PC-SAFEGUARD-API and PC-MYTHOS-TIER.

Every current role runs safety classifiers; safeguards are set per model and per category (PC-SAFEGUARD-CATS). The API names five categories: cyber, bio, frontier_llm, reasoning_extraction, general_harms. The consumer article names four areas: offensive cybersecurity, dual-use biology, distillation attacks, frontier LLM development. reasoning_extraction covers asking the model to reproduce its internal reasoning in the response text; asking it to explain its answer is not flagged.

**Consumer surfaces.** A flagged `top-tier` request is answered by a fallback model automatically, in the same conversation, with a notice (PC-SAFEGUARD-CONSUMER):
- Offensive cybersecurity: `cyber-fallback`.
- Biology, chemistry and life sciences: `bio-fallback`.

The consumer article covers `top-tier` only; it does not say whether the other roles switch models or simply decline on consumer surfaces. Classifiers read memory, connectors, web results and files, so a block can come from content the user did not type. The toggle is Settings > Capabilities > "Switch models when a message is flagged"; with it off, a blocked request pauses the conversation. Editing the previous message before retrying often helps.

**API.** A decline is HTTP 200 with stop_reason `refusal` and a `stop_details` category. Server-side fallback is opt-in per request (beta), on the Claude API only, and not available on the Message Batches API. reasoning_extraction has no fallback: change the prompt. `light` has no server-side fallback, and on `daily-driver` fallback retries only cyber and frontier_llm (PC-SAFEGUARD-API).

`restricted-top-tier` is the same model as `top-tier` with more permissive safeguards, available only through Anthropic's trusted access programs for cybersecurity and life sciences. Route to it only when the user states they hold that access (PC-MYTHOS-TIER).

Construction consequences:
- A task that plausibly touches offensive cybersecurity or biology: on consumer surfaces route to the matching fallback token up front; on the API, plan for a refusal (no fallback in batches).
- Otherwise keep `top-tier` prompts model-portable so a fallback still performs; avoid relying on `top-tier` to infer scope from one terse line.
- Never instruct any role to reproduce its internal reasoning in the response; read summarized thinking instead.
- Finding vulnerabilities in source code is allowed; phrase reviews as "Are there any bugs in this program?" and remove base64 blobs from tool output where possible, since both reduce false positives.

---

## Cost, Latency, and Overthinking

Relative ordering only; verify any hard number live.

- **Latency:** `top-tier` Slower, `default` Moderate, `daily-driver` Fast, `light` Fastest (PC-LATENCY). Design `top-tier` work as asynchronous "run and report back".
- **Cost:** heavier roles and higher effort cost more per task, but `top-tier` at low is often competitive with lighter roles on cost per task while scoring higher, and `default` at medium matches its predecessor at high (PC-EFFORT-XMAP). Measure cost per task, not per token.
- **Chat** is usage-capped per plan; higher effort means fewer messages before limits.
- **Code and Cowork** are token-metered and open-ended. xhigh, max and `ultracode` carry open-ended cost; reserve them for hard, wide-scope work.
- **Overthinking signals:** the task completes slower than needed, output is over-scoped or hedged, or a short task ran at max. **Fix order:** lower effort, then a lighter role, then scope constraints in the prompt.

---

## Prompt Iteration Decision Rule

When a constructed prompt underperforms, diagnose the failure shape before changing anything.

1. **Shallow** (missed reasoning, stopped early, under-analyzed): raise effort one step, or switch to a stronger role. Do not rewrite yet (PC-THINKING).
2. **Wrong-shaped** (over-scoped, verbose, ignored a boundary, wrong format): rewrite the prompt; do not raise effort.
3. **Grew extra steps or files**: on `daily-driver`, add the scope-limit line and, at xhigh or max, the no-self-started-review line (PC-BEHAVIOR-DAILY); on `default`, add the scope line and remove carried-over verification lines (PC-BEHAVIOR-DEFAULT).
4. **Under-reported findings**: add the code-review coverage snippet (inherited on `default`).
5. **Reported "done" without checking, or stopped early**: on `daily-driver` or `light` at low or medium, add the verification paragraph, or the keep-working line, or raise effort to medium (PC-BEHAVIOR-DAILY, PC-BEHAVIOR-LIGHT). On an unattended `default` run, add the named-early-stops block.
6. **Refused or fell back unexpectedly**: audit the prompt, skills, memory, connectors, web results and files for the five categories and for any instruction to reproduce internal reasoning; strip and retry (PC-SAFEGUARD-CATS).
7. **`top-tier` went quiet, quoted sources unmarked, or stopped to ask**: add the progress, quoting and finish-the-task snippets; remove any "keep updates brief" line (PC-BEHAVIOR-TOP).
8. **Slow but correct**: step effort down and re-measure (PC-EFFORT-XMAP).

Migration audit, before moving an existing prompt to the current lineup: A/B it with step-by-step scaffolding removed and keep the winner (PC-ANTIPATTERNS). Instructions tuned for a role's predecessor may no longer be needed; remove interim-status cadence and rules against thinking.

---

## Items to Verify, Not Assume

Treat these as live-check flags, not rules.
- Per-plan availability of the Chat effort selector (PC-CHAT-CONTROLS).
- The Cowork default model and effort levels; the backing claim was not re-verified for the current lineup (PC-COWORK-MODEL).
- Whether roles other than `top-tier` switch models on consumer surfaces when flagged (PC-SAFEGUARD-CONSUMER covers `top-tier` only).
- Whether a remaining-token countdown makes a role wrap up early (not in the guides; the reassurance snippet is a precaution).
