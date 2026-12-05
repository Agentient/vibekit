---
name: "create-research-brief"
description: "Design multi-model research strategies for Claude, Gemini, and ChatGPT deep research. Generates per-model prompts and the merge prompt that consolidates one run's outputs into a single report; owns that within-run consolidation. Recommends which models to use for the topic, generates app/chat (not API) prompts with the exact per-model settings to select for the user's plan, strips obsolete prompt scaffolding, and asks via AskUserQuestion when anything is ambiguous. Accepts specs from research-interviewer. Use whenever the user wants a research brief, research plan, best practices for a technology, multi-model research, per-model deep-research prompts, or to merge one run's model outputs. Triggers: \"research brief\", \"research plan\", \"best practices for [tech]\", \"multi-model research\", \"prompts for Claude and Gemini\", \"merge my model outputs\". Not for synthesizing across multiple completed reports (use research-report).\n"
---

# Create Research Brief

Design multi-model research strategies for **Claude Research**, **Gemini Deep Research**, and **ChatGPT Deep Research** across their **web / chat / desktop apps**. This skill names *roles and surfaces*, not pinned versions — current model versions and the exact settings to select live in [references/tool-operating-profiles.md](references/tool-operating-profiles.md).

> **Version-freshness guardrail.** Model versions, capability claims, settings, and any figures live in **one place**, [references/tool-operating-profiles.md](references/tool-operating-profiles.md), which carries a refresh trigger. Re-verify there before generating prompts. **No model version string may appear anywhere else in this skill**; every other file names roles (mid tier, top judgment model, largest model). **Never hardcode benchmark numbers, pricing, or quotas into a brief**; they decay and are the reason this skill previously rotted.

## Operating Assumptions

Apply these unless the user says otherwise.

1. **App, not API.** Assume the user runs research in the **web / chat / desktop apps**. Generate app-oriented instructions (model pickers, plan editors, UI toggles), never API config (no model strings, effort params, or token budgets). Switch to API framing only if the user explicitly says they are scripting.
2. **Tiers come from the user's plan, not a guess.** The plan the user holds decides which settings exist. Ask which plan they hold for each tool (once per session, unless they already said), then read the **User plan profile** in [references/tool-operating-profiles.md](references/tool-operating-profiles.md) §2 before recommending any setting. Never promise Gemini report visuals unless the user is on a plan that has them.
3. **Recommend the model set.** Do not default blindly to two models. Recommend which models to use based on the topic and any context the user provides (see Model Recommendation), then confirm.
4. **Ask before generating prompts if anything material is ambiguous.** Run the Clarification Gate first. Prefer the **AskUserQuestion** tool for the questions; fall back to plain text only when a question is genuinely open-ended and options cannot be enumerated.
5. **The picker is a hint; the prompt is the lever.** Neither Anthropic nor OpenAI documents whether a deep-research run honours the model or effort you selected, and Claude Research is a multi-agent harness that assigns its own roles. State the settings to select, but **never claim an effort dial will change a research run**, and put the alignment load where it works: Claude = the first prompt, Gemini = the editable plan, **ChatGPT = the first prompt**. ChatGPT's plan-edit, clarifying-question, and Sites-scoping steps are no longer reliably present; the run starts on a 30-second countdown. See §0 and §1 of [references/tool-operating-profiles.md](references/tool-operating-profiles.md).
6. **Generate lean prompts.** Every prompt passes the **Prompt Hygiene** delete list (§3 of [references/tool-operating-profiles.md](references/tool-operating-profiles.md)) before it is emitted. Legacy scaffolding (verification steps, "think step by step", "show your reasoning", exhaustiveness language, tool-forcing, repeated instructions) is now inert at best and degrading at worst. State each instruction once.
7. **Settings go above the prompt, never inside it.** App settings, model choice, effort level, toggles, and pre-run steps are **operator instructions**, not model instructions. Put them in a short labelled block **before** the copy block. Nothing between `<!-- COPY START -->` and `<!-- COPY END -->` may be a setting, a `# Settings:` comment line, or a steering note. The copy block contains only what the model should read. A settings line pasted into a prompt is wasted tokens the model may try to act on.

## Workflow

### Phase 1: Research Design

1. **Detect input type** → Direct request OR Research Request Specification (from research-interviewer)
2. **Name the job type** → Pick one of the 17 job types in [references/job-types.md](references/job-types.md) and state its decision in one line at the top of the brief. Take collection mode (SINGLE, DUAL, FULL, PRIMARY, HYPOTHESIS_FIRST, AUDIT), leg roles, merge mode, verification target, deliverable and quality gates from that record. If no decision sits behind the request, ask what the user will decide before going further
3. **Assess topic risks** → Recency, contestation, source availability, false confidence, coverage gaps. Load [references/risk-assessment.md](references/risk-assessment.md).
4. **Recommend model set + settings** → Use the Model Recommendation rubric (below) plus the capability axes and per-model settings in [references/tool-operating-profiles.md](references/tool-operating-profiles.md). Recommend *which* models to use from the topic + context. **ChatGPT defaults to Plus-tier settings.**
5. **Clarification Gate** → If any material dimension is ambiguous, **or** to confirm the recommended model set/tier, ask via the **AskUserQuestion** tool **before** generating prompts. Skip only if a Research Request Specification is present and unambiguous. (See Clarification Gate.)
6. **If Best Practices** → Load [references/best-practices-dimensions.md](references/best-practices-dimensions.md) and [references/technology-profiles.md](references/technology-profiles.md) for the 8-dimension framework and technology family profiles
7. **Plan context budget** → Estimate combined output size, select context tier
8. **Design strategy** → Map each leg role to an app with §4a of tool-operating-profiles.md, and confirm the merge mode from the job-type record. Load [references/tool-operating-profiles.md](references/tool-operating-profiles.md) for current surfaces, settings, per-tool idiomatic prompting patterns, and the version-freshness guardrail.
9. **Generate prompts** → **App-framed (no API config, no model strings, no effort params)**, each prompt written to its tool's alignment surface (Claude = first prompt; Gemini = editable plan; **ChatGPT = first prompt**). **Settings go in a labelled block above the copy block, never inside the prompt.** Use templates from [references/model-profiles.md](references/model-profiles.md); for Best Practices, dimension fragments from [references/best-practices-dimensions.md](references/best-practices-dimensions.md)
9a. **Prompt hygiene pass** → Before emitting, run every prompt against the delete list in [references/tool-operating-profiles.md](references/tool-operating-profiles.md) §3. Confirm each prompt still carries the keep-list elements: source tiering, required sections, exclusions, uncertainty flags, per-claim supporting-quote requirement, and any named private source.
10. **Produce brief** → Use output template from [references/output-templates.md](references/output-templates.md)
11. **Include merge prompt** → Append the ready-to-use merge prompt from [references/output-templates.md](references/output-templates.md) so the user can consolidate outputs after execution

### Phase 2: Consolidation (after user executes prompts)

12. **Receive outputs** → User pastes/attaches research results
13. **Consolidate** → Follow workflow in [references/consolidation.md](references/consolidation.md)

---

Load [references/model-profiles.md](references/model-profiles.md) when assigning model roles.

---

## Model Recommendation

**Recommend the model set from the topic + context; do not default blindly.** Use the capability axes and per-model settings in [references/tool-operating-profiles.md](references/tool-operating-profiles.md). Present the recommendation in the Clarification Gate and let the user adjust.

### Recommend by topic signal

| Topic / context signal | Recommend | Why |
|---|---|---|
| Freshness-critical, breaking, broad live crawl, multimodal / large doc sets, **or scope must be constrained before the queries fire**, needs audio | **Gemini** (lead) | Index breadth, and the **editable plan is now the only pre-run control on any tool**. Operator is on Google AI Pro, so no report visuals |
| Format-strict, must export cleanly to Markdown / Word / PDF with surviving citations, mixed private + web via connectors | **ChatGPT** (lead) | Format discipline, exports, mid-run interruption. **Do not pick ChatGPT for domain restriction** — Sites scoping is no longer dependable |
| Expensive-to-be-wrong, calibration-critical, document-grounded synthesis, "why/how", contested/nuanced | **Claude** (lead) | Calibration, depth dial, long-doc synthesis |
| Most strategic research (cross-validation matters) | **Claude + Gemini** (default pair) | Complementary depth + breadth |
| High-stakes / due diligence / contested where a third read adds value | **All three** | Triangulation; ChatGPT adds scoped recency + audit |
| Single fact or one interdependent reasoning thread | **None — not deep research** | Use plain chat / search |

> **Maps to the skill's model modes** (used in the reference files): Claude + Gemini = **DUAL**, all three = **FULL**, one model = **SINGLE**. The recommendation chooses the set; the mode is just shorthand for its size, and the DUAL-redistribution rules in [references/model-profiles.md](references/model-profiles.md) apply whenever the set is Claude + Gemini.

### User overrides (always win)

| User signal | Effect |
|---|---|
| "all three" / "full research" / "include ChatGPT/OpenAI" / "comprehensive" | All three models |
| "Claude and Gemini only" / "skip ChatGPT/OpenAI" | Two models (Claude + Gemini) |
| "Claude only" / "quick" / "fast" | Single model |
| names specific models | Use exactly those |

### ChatGPT tier

**Read the tier from the user's plan.** On **Pro**, select **High** for research runs, step to **Extra High** when a run comes back thin, and reserve **Pro** for the hardest single-shot reasoning. On **Plus**, Medium and High only. Start Deep Research with `/Deepresearch`, the tools menu, or the sidebar. ChatGPT picker labels were last checked 2026-10-08 and are likely stale; confirm them with the user.

**The run starts on a 30-second countdown with no pre-run controls.** No clarifying questions, no editable plan, no Sites scoping. Consequences for every generated brief:

- Never write "answer the clarifying questions", "review and edit the plan", or "scope via Sites → Manage sites" into a ChatGPT brief.
- Move source scoping into the prompt body as a **tiering** instruction naming priority domains, and say in the brief that this prioritises rather than restricts.
- The ChatGPT prompt now carries the same full alignment load as the Claude prompt: required sections, exclusions, source tiering, time window, uncertainty flags.
- The 30 seconds is a cancel window. Tell the user to check the prompt before submitting, because there is no fixing it after.

Two behaviours still to state: on Plus and Pro, Instant no longer escalates on its own, so tell the user to select the level explicitly; and hitting a reasoning limit continues on another available model rather than stopping. For anyone on **Plus**, only Medium and High exist in standard chat. Current picker labels and settings: [references/tool-operating-profiles.md](references/tool-operating-profiles.md).

---

## Clarification Gate

**Before generating any prompts, decide whether to ask.** Goal: never generate prompts on a materially ambiguous brief, never ask reflexively.

**Skip the gate** only when a Research Request Specification (from research-interviewer) is present and unambiguous.

**Otherwise, ask if any of these is materially ambiguous** (would change the prompts, model set, scope, or precision):

- **Objective** — specific enough to derive key questions?
- **Research type** — Market / User / Competitive / Technology / Strategic / Best Practices?
- **Model set** — confirm the recommendation, or does the user want a different set?
- **Plan tiers** — which plan the user holds for each tool, unless already known this session.
- **Depth vs breadth** — deep on a narrow question, or broad landscape?
- **Scope / exclusions** — time window, geography, segment, what to leave out.
- **Output use + deadline** — what decision it feeds, when it is needed.

**How to ask:** use the **AskUserQuestion** tool, one structured question per ambiguous dimension (2–4 options each, plus the model-set recommendation as a confirm/adjust choice). Fall back to plain-text questions **only** when a dimension is genuinely open-ended and options cannot be enumerated (e.g., "state your core objective in one sentence"). Do not mix: if you can enumerate options, use the tool.

**After answers:** restate the resolved brief in one or two lines, then proceed to prompt generation. Do not re-ask resolved items.

---

## Research Type Classification

The job type from [references/job-types.md](references/job-types.md) drives the method. The broad types below only set the prompt's focus. Map them like this: Market = market-research, pricing-research. User = user-research-secondary, primary-user-research. Competitive = competitive-intelligence, landscape-mapping. Technology = comparative-evaluation, implementation-pattern, economic-analysis. Strategic = strategic-novel, process-methodology-research, disconfirmation. Best Practices = best-practices-pitfalls.

| Type | Trigger Signals | Primary Focus |
|------|----------------|---------------|
| **Market** | market size, TAM, growth, segments | Market dynamics, sizing, competitive landscape |
| **User** | users, customers, JTBD, pain points | Jobs-to-be-done, behavioral patterns, unmet needs |
| **Competitive** | competitors, alternatives, positioning | Strategic positioning, feature comparison, moats |
| **Technology** | architecture, stack, implementation | Architecture trade-offs, adoption, integration |
| **Strategic** | strategy, options, scenarios, risk | Option analysis, scenario planning, risk assessment |
| **Best Practices** | best practices, patterns, anti-patterns, how to build with, idiomatic | 8-dimension technology knowledge base (see below) |

### Best Practices Type

When research type is **Best Practices**, activate the 8-dimension framework:

1. **Environmental Context** — Runtime, config, auth, secrets, project structure
2. **Idiomatic Patterns** — How practitioners write it vs. how it merely works
3. **Anti-Patterns & Guardrails** — What fails at scale, root cause reasoning
4. **Testing & Validation** — Emulators, mocks, integration tests, gaps
5. **Dependencies & Versions** — Compatibility matrices, packages to avoid
6. **Operational Awareness** — Cost drivers, scaling, cold starts, monitoring
7. **Decision Trees** — When to use which approach, architectural boundaries
8. **Escape Hatches** — Known bugs, workarounds with expiration, when to eject

**Weight dimensions by technology family.** Not all dimensions apply equally. Load [references/technology-profiles.md](references/technology-profiles.md) to get pre-built weighting for serverless, databases, frontend frameworks, IaC, API development, CI/CD, AI/ML SDKs, and mobile.

**Generate prompts using dimension fragments.** Load [references/best-practices-dimensions.md](references/best-practices-dimensions.md) for per-dimension Claude and Gemini prompt fragments. Assemble by selecting relevant dimensions, weighting by technology family, and combining into two unified prompts.

---

## Input Detection

### Research Request Specification (from research-interviewer)

Detect by: YAML block with `research_request:` root containing `objective:`, `questions:`, `scope:`, `constraints:`.

**When detected**: Skip validation. Extract `objective`, `questions.primary/secondary`, `scope.in_scope/out_of_scope`, `constraints.model_mode`, `constraints.depth_vs_breadth`, `context.prior_knowledge`, `metadata.suggested_research_type` (verify, don't blindly accept).

### Direct Request Validation

**Required**: Research objective specific enough to derive key questions.

**Optional (with defaults)**: Research type (infer), context (none), timeline (standard), output use (general decision support). Model set is **recommended from the topic** (see Model Recommendation), not defaulted; ChatGPT tier defaults to **Plus**.

When the objective or any material dimension is ambiguous and no Specification is present, **run the Clarification Gate** (ask via the AskUserQuestion tool) before generating prompts. A user can also say "interview me about [topic]" to clarify needs first.

---

Load [references/risk-assessment.md](references/risk-assessment.md) to assess topic risks.

---

## Context Budget Planning

Estimate combined output volume before generating prompts:

| Combined Output Size | Tier | Strategy |
|---------------------|------|----------|
| < 200K tokens | **Standard** | All outputs unabridged, single pass. Standard pricing. |
| 200K–1M tokens | **Extended** (beta) | Use 1M context. Include ALL outputs unabridged. Premium above 200K. |
| > 1M tokens | **Chunked** | Consolidate per-topic first, then meta-consolidate. |

**Default**: DUAL mode with 2 outputs → expect 100K–300K tokens. Most research fits Standard or Extended.

**Principle**: Always prefer full unabridged outputs over pre-summarized versions. Current top-model long-context retrieval attends to content throughout the window; verify any live figure in [references/tool-operating-profiles.md](references/tool-operating-profiles.md) rather than quoting a number here.

---

## Consolidation Modes

| Mode | When to Use |
|------|-------------|
| **Standard** | Moderate stakes, stable topics |
| **Adversarial** | High stakes, contested topics, outputs seem too aligned |
| **Gap-Driven** | Comprehensive requirements, due diligence |
| **Confidence-Weighted** | Executive-facing, evidence quality paramount |
| **Depth-First** | Strategic decisions, insight > coverage |
| **Breadth-First** | Landscape mapping, unfamiliar domains |
| **Agentic** | All models completed, topic well-bounded, minimal human intervention |
| **Premortem** | Disconfirmation: before a commitment that is costly to reverse |
| **Per-Claim Verdict** | Tool-fact audits and refreshes of past findings |
| **None** | One leg, nothing to merge (outcome-retrospective, SINGLE jobs) |

The job-type record names the default mode. The user can override it.

For mode details and the full consolidation workflow: [references/consolidation.md](references/consolidation.md)

---

## Recommended Settings (app / chat)

State the settings to select for each model in the generated brief. These are **app UI settings, not API parameters**. Full, current settings live in [references/tool-operating-profiles.md](references/tool-operating-profiles.md); summary:

| Model | Select | Effort / depth | Notes |
|---|---|---|---|
| **Claude** Research | Route by stakes: **mid tier** (well-specified default), **top judgment model** (wrong-is-expensive, heavy synthesis, and the merge), **largest model** (sprawling huge-corpus only). Current names: [tool-operating-profiles.md](references/tool-operating-profiles.md) §2 | **High** is the research default | Web search **ON** (required); adaptive thinking (no manual budget). The largest model's safety classifiers can bounce biology/cyber topics to a fallback model |
| **Gemini** Deep Research | Gemini 4 model by plan: **Hydrogen** (all plans), **Neon** (AI Pro, Ultra), **Carbon** (Ultra). Report-model options not re-checked since the Gemini 4 launch; confirm in the app | depth by model and thinking level | **Edit plan** before Start research — the only pre-run control left on any tool; select sources; deselect Google Search for private-only; Gmail and Drive need the Workspace app connected. **Report visuals needed Ultra** as of 2026-10-08 |
| **ChatGPT** Deep Research (**on Pro**) | **High** in the picker, then `/Deepresearch`; **Extra High** when a run is thin | High default, Extra High available | **No pre-run controls.** 30-second countdown, then it runs. No clarifying Qs, no plan edit, no Sites scoping. Front-load everything; scope via in-prompt source tiering; interrupt mid-run if it drifts; check **Configure** for automatic switching |
| **ChatGPT** (when generating for someone on **Plus**) | **High** only | Plus has no Extra High or Pro | Same steering; do not name unavailable controls |

**High, not Max, is the Claude research default.** Anthropic positions High as the best quality-to-speed balance and Extra as built for long-running coding and agentic work rather than research synthesis. Step up only when a run comes back thin.

**Do not promise the effort dial changes a research run.** Its effect inside the Claude Research and ChatGPT Deep Research harnesses is undocumented. Frame it as a usage and latency choice. Depth comes from the brief: scope, required sections, and source tiering.

---

## Quality Gates

### Before completing research brief:
- [ ] Job type named, with the one-line decision it feeds, at the top of the brief
- [ ] Collection mode, leg roles, merge mode and verification N match the job-type record, or the override is stated
- [ ] Input type detected (direct OR Specification)
- [ ] If Specification: fields extracted, interview_confidence noted
- [ ] If direct: objective is specific and actionable
- [ ] **Model set recommended from the topic** and confirmed (or Specification present)
- [ ] **Clarification Gate run** (asked via the AskUserQuestion tool) if any material dimension was ambiguous
- [ ] **Tier matches the plan the user named**, not assumed; no Gemini report visuals promised unless their plan has them
- [ ] If Best Practices: 8 dimensions assessed, technology family identified, dimension weights applied
- [ ] Risk assessment completed (5 factors)
- [ ] Context budget estimated, tier selected
- [ ] **Prompts are app-framed** — no API config, model strings, or effort params
- [ ] Each prompt written to its tool's alignment surface (Claude = first prompt, Gemini = plan, **ChatGPT = first prompt**)
- [ ] **Settings live above the copy block, not inside it.** No `# Settings:` line, no steering note, and no operator instruction appears between COPY START and COPY END
- [ ] **Prompt hygiene pass run** — no verification scaffolding, "think step by step", "show your reasoning", exhaustiveness language, tool-forcing, or repeated instructions
- [ ] **Every prompt carries the keep-list**: source tiering, required sections, exclusions, uncertainty flags, per-claim supporting-quote requirement, named private sources
- [ ] **Claude model routed by stakes** (mid tier / top judgment / largest), not defaulted to the top model, and named from the reference file
- [ ] **No effort-dial quality promise** made for any deep-research run
- [ ] Claude prompt includes: web search ON, disconfirming-evidence pass, cross-domain synthesis
- [ ] Gemini prompt includes: structured data directives, citation requirements, table/matrix requests. Edit-the-plan note appears **above** the copy block
- [ ] ChatGPT prompt includes: question + desired outcome + constraints, **required sections, exclusions, and in-prompt source tiering with named priority domains**. It must be complete with zero pre-run interaction
- [ ] **No brief instructs the user to edit a ChatGPT plan, answer ChatGPT clarifying questions, or scope via Sites**
- [ ] **Merge prompt wraps each pasted output in XML tags** (`<claude>`, `<gemini>`, `<chatgpt>`)
- [ ] Coverage matrix covers all key questions
- [ ] Consolidation mode matches topic characteristics
- [ ] If from research-interviewer: prior_knowledge included in prompt context
- [ ] **Merge prompt included** at end of brief

### Before completing consolidation:
- [ ] All outputs processed (full, unabridged if within budget)
- [ ] Claims triaged by type
- [ ] **Self-claims down-weighted** (no model's self-assessment taken at face value)
- [ ] Disagreements resolved per protocol; **divergence hunted, not convergence trusted**
- [ ] False confidence audit applied to unanimous high-risk claims
- [ ] **Load-bearing claims spot-checked against independent live sources** (not the inputs' own citations)
- [ ] **Bias-direction flags applied** (self-promotion, under-selling rivals, spec-padding)
- [ ] Confidence tiers assigned (Tier 1 >75%, Tier 2 50-75%, Tier 3 <50%)
- [ ] Self-review pass completed
- [ ] Cross-domain synthesis section populated
- [ ] Gaps documented with recommended actions
- [ ] Merge run in a **fresh chat** on the top judgment model at **High** effort (**Max** only for contested or high-stakes merges)
- [ ] Context tier documented in methodology

---

## References

| File | Load When | Contents |
|------|-----------|----------|
| [references/tool-operating-profiles.md](references/tool-operating-profiles.md) | Before generating prompts; recommending models; checking versions/settings; running the hygiene pass | **Single source of truth for volatile facts.** Harness-routing rule, version-freshness guardrail, **per-model app settings (ChatGPT Plus default)**, **Prompt Hygiene delete/keep lists**, model-recommendation axes, per-tool operating profiles, idiomatic patterns, anti-patterns, steering vs fresh run |
| [references/job-types.md](references/job-types.md) | Phase 1 step 2, naming the job type | 17 job-type records: decision fed, triggers, collection mode, leg roles, merge mode, verification, deliverable, quality gates, decay, sequence |
| [references/model-profiles.md](references/model-profiles.md) | Generating prompts, assigning roles | Model strengths/weaknesses, research type specs, prompt templates, DUAL redistribution rules |
| [references/output-templates.md](references/output-templates.md) | Producing the research brief | DUAL mode template, FULL mode template, Best Practices template, **merge prompt** |
| [references/consolidation.md](references/consolidation.md) | Phase 2: consolidating research outputs | Consolidation workflow, disagreement protocol, self-review, output template, consolidation prompt |
| [references/best-practices-dimensions.md](references/best-practices-dimensions.md) | Research type = Best Practices | 8-dimension framework, per-dimension Claude & Gemini prompt fragments, prompt assembly instructions |
| [references/technology-profiles.md](references/technology-profiles.md) | Research type = Best Practices | Pre-built scope templates and dimension weighting for 7 technology families |

---

## State & Multi-Turn

Stateless. Entry: research objective or Research Request Spec. Exit: per-model prompts + merge prompt + manifest.

## Platform Notes

- **Claude.ai**: Full functionality. References loaded via view tool.
- **Claude Code**: Full functionality. References loaded from skill directory.
- **API**: Skill content must be included in system prompt. Progressive disclosure unavailable — inline all critical instructions.

## Graceful Degradation

If model-specific info missing → generic researcher prompt. Offline-capable (generates prompts for external execution).

## Expected Behaviors

Given a research objective → recommends a model set from the topic, runs the Clarification Gate via the AskUserQuestion tool if anything material is ambiguous, then produces **app-framed**, hygiene-checked per-model prompts + merge prompt. Given a Research Request Spec → validates and generates. Given a vague or ambiguous request → asks via AskUserQuestion **before** generating prompts.

## Config

```yaml
surface: "app"            # web / chat / desktop apps, not the API
model_set: "recommend"    # recommend from topic; Claude + Gemini if no signal
chatgpt_tier: "<plan>"    # the plan the user named
chatgpt_pre_run_controls: false  # 30s countdown, no clarifying Qs, no plan edit, no Sites scoping
google_plan: "ai_pro"     # Pro report model available; report visuals are NOT (Ultra only)
settings_placement: "above_copy_block"  # never inside the prompt
merge_input_format: "xml" # wrap each pasted output in <claude>/<gemini>/<chatgpt>
claude_model: "by_stakes" # mid tier default; top judgment model when wrong-is-expensive + merge; largest for huge-corpus
claude_effort: "high"     # High default; Max only for contested or high-stakes merges
prompt_hygiene: true      # run the delete list before emitting any prompt
context_budget: "Tier 2"
ask_when_ambiguous: true  # run the Clarification Gate via the AskUserQuestion tool
```

Customize parameters before use. Defaults work for most cases.
