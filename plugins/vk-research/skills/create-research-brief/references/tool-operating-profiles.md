# Tool Operating Profiles, Settings & Version-Freshness Guardrail

> **Purpose.** Single source of truth for **volatile facts** in this skill: current model versions, the **settings to select in each app**, capability claims, and operating quirks. Everything else in the skill references roles, not versions.
>
> **Surface assumption.** All guidance here is for the **web / chat / desktop apps**, not the APIs. Generate app-oriented instructions (UI toggles, model pickers, plan editors) unless the user explicitly says they are scripting against an API.
>
> **Excluded by design.** Pricing, quotas, benchmark scores, and eval deltas are **not** load-bearing here. They decay fastest and were the original decay vector. Describe capability qualitatively; verify any number live.
>
> **Version strings live in this file only.** If a model version appears anywhere else in this skill, that is a decay bug: update it here and de-version there.

---

## 0. The routing rule that governs everything else

**The model picker is a hint. The prompt (or plan) is the lever.**

| Tool | Does your picker choice govern the research run? | Evidence |
|---|---|---|
| **Claude Research** | **Undocumented.** Research is a multi-agent orchestrator-worker harness: a lead agent plans, parallel subagents search with their own context windows, a separate pass attaches citations. Anthropic's published description used a stronger lead plus cheaper subagents and never says the assignment follows the app picker. | VERIFIED that the harness is multi-agent and that picker-to-Research routing is undocumented; INFERRED that the harness sets its own roles |
| **ChatGPT Deep Research** | **Undocumented, and there is now no pre-run control surface.** OpenAI's Help Center says only that Deep Research is powered by the latest models and does not name the backing variant. As of the operator's 2026-08-22 observation the run also starts on a **30-second countdown** with no clarifying questions and no Sites scoping, so there is nothing to steer before execution. | VERIFIED that the backing model is unnamed (Help Center, updated 2026-07-14); OPERATOR-OBSERVED for the countdown behaviour, and it **conflicts with current OpenAI docs** — see §1 |
| **Gemini Deep Research** | **Partly, and the plan is a real control.** The editable pre-run plan is the documented steering surface. | VERIFIED (product docs) |

**Consequences for every brief this skill generates:**

1. Put alignment load where it still works: **Claude = the first prompt**, **Gemini = the editable plan**, **ChatGPT = the first prompt**. ChatGPT's plan-edit and clarifying-question surfaces are no longer reliably present, so its prompt now carries the same full alignment load as Claude's. Mid-run interruption remains the only in-flight control.
2. State the settings to select, but **never promise that an effort dial changes a research run**. Frame effort as a usage/latency choice with an unverified quality effect inside deep-research harnesses.
3. Because routing is unverified, **model-specific behavioural guidance is a tilt, not a guarantee**. Prompt structure and post-hoc citation verification do most of the real work.

---

## 1. Version-Freshness Guardrail

**Current surfaces (Claude and Gemini rows partly re-checked 2026-12-05; ChatGPT row carried from 2026-10-08 and stale; re-verify before relying):**

| Tool | In-app surface and selectable models | Depth / effort controls | Backbone status | Confidence |
|------|----------------------------------------|--------------------------|-----------------|------------|
| **Claude** | **Research** in claude.ai web/desktop. Current models: **Fable 5.2** (released 2026-11-09, on Pro, Max, Ultra, Team and Enterprise), **Opus 5.5**, **Sonnet 5.5**, **Haiku 5.5**. Older models (Fable 5.1, Fable 5, Opus 5, Sonnet 5, 4.x) may still appear under More models; that list was not re-checked. When Fable flags a prompt, the permitted fallback targets are **Opus 4.8** and **Opus 5** | Effort **Low / Medium / High / Extra high / Max**. Thinking is adaptive and always on for Fable 5.2 and Opus 5.5 | Whether Research honours the picked model or effort is **not officially stated** | High on the current model list and fallback targets (Anthropic models overview and Fable 5.2 what's-new page, checked 2026-12-05); Medium on picker labels (carried from 2026-10-08); Low on routing |
| **Gemini** | **Deep Research** in the Gemini app, listed on every plan including Free. Since November 2026 the app runs the **Gemini 4** family: **Hydrogen** on every plan, **Neon** on Google AI Pro and Ultra, **Carbon** on Ultra only (Google describes Carbon as for "long-horizon projects and deep research"). Models have configurable thinking levels | Depth and report-model choice inside Deep Research were **not re-checked** after the Gemini 4 launch. Usage limits rise with plan | Which Gemini 4 model writes Deep Research reports is **not stated** on Google's plans page | High on which plan gets which Gemini 4 model (gemini.google/subscriptions and Google's November 2026 recap, checked 2026-12-05); **Low on everything about Deep Research report models** until re-checked |
| **ChatGPT** | **Deep Research** (web/desktop). **STALE: secondary sources report GPT-6, 6.1 and 6.2 models (Luna, Terra, Sol, Astra) since September 2026; OpenAI's release notes could not be loaded on 2026-12-05, so the labels below are from 2026-10-08 and likely out of date.** Picker labels on paid plans: **Instant / Medium / High / Extra High / Pro**. **GPT-5.6 Sol** powers Instant, Medium, High and Extra High; **GPT-5.6 Sol Pro** powers Pro, and **GPT-6 Pro** does on eligible plans. Free and Go run GPT-5.6 Luna. **Terra and Luna are not selectable in standard chat** (they appear in Work, Codex and the API). **No pre-run controls:** submitting starts a **30-second countdown** and then executes. No clarifying questions, no plan to edit, no Sites scoping | Effort is chosen by **picker label on all paid tiers**. Depth otherwise comes from the prompt alone | Deep Research backing model **not named** by OpenAI ("powered by the latest models") | High on picker labels; **Medium on the no-pre-run-controls behaviour — operator-observed 2026-08-22 and it contradicts live OpenAI docs** |

> **Open conflict, ChatGPT pre-run controls.** An operator report (2026-08-22) says that Deep Research now starts on a 30-second countdown with no clarifying questions and no site scoping. OpenAI's Help Center ("Deep research in ChatGPT", re-checked 2026-10-08) and the Feb 10 2026 update to the deep research launch post both still describe clarifying questions, an editable plan, and restricting search to trusted sites. Most likely a staged rollout with lagging docs, but it is unresolved.
>
> **Handle it by not depending on either.** Write the ChatGPT prompt so it is complete and correct with **zero** pre-run interaction. If a plan or a clarifying question does appear, it is a bonus, not a load-bearing step. **Never generate a brief whose ChatGPT leg requires Sites scoping to work.** Re-verify on the next flagship release or if the operator reports the controls returning.

**Retirement and naming traps.** Do not name "GPT-5.5 Thinking" (superseded label). Do not name a Deep Research variant model for ChatGPT or Claude: OpenAI and Anthropic both decline to. ChatGPT's older **legacy deep research mode** was removed 2026-03-26, while a **legacy model** option still exists in the current product copy; those are different things.

**Refresh trigger.** Re-verify this table on **any flagship release (~every 2 to 3 months)**, and immediately if a generated brief names a model that is not in this table.

**Hard rule for generated prompts.** Name the *current* surface and the *settings to select*. **Never hardcode benchmark scores, pricing, quotas, or eval deltas** into a brief or role description.

---

## 2. Recommended Settings Per Model (app / chat)

State these explicitly in every generated brief so the user knows exactly what to select.

### Claude — Research

**Model choice matters more than effort. Route by stakes, not by ranking:**

| Pick | When | Why |
|---|---|---|
| **Sonnet 5.5** | Well-specified everyday research | Fastest of the three; Anthropic's pick for everyday speed and capability. Literal instruction-following is inherited from Sonnet 5 and not restated for 5.5, so still spell out required sections and scope. Its guide documents that it adds unrequested extras, so state what is out of scope |
| **Opus 5.5** | Default for most research, and anything wrong-is-expensive: calibration-critical, heavy cross-source synthesis, contested claims, and **the merge step** | Where Anthropic says most workloads start. Its guide documents fewer wrong figures and wrong citations and better error-catching in large inputs. Runs biology and cybersecurity classifiers, so the topic-risk caveat below applies to it too |
| **Fable 5.2** | Sprawling, long-horizon, huge-corpus jobs, or when Opus 5.5 at higher effort falls short | Highest capability, with the highest cost and latency. **Safeguards can route flagged prompts to a fallback model** (Opus 4.8 or Opus 5), a real risk for legitimate biomedical or security topics. Anthropic's Fable 5.2 notes say a turn can end before the work is done (a list of what remains, or an offer to continue), more often at low and medium effort; ask for the complete report in one turn and run at High |

- **Effort:** **High** is the correct research default. Anthropic positions High as the best balance and **Extra high as designed for long-running coding and agentic work, not research synthesis**. Step to **Extra high or Max** only when a run comes back thin and you want more breadth. **The effect of the effort dial inside a Research run is unverified**; do not promise it.
- **Web search:** **ON** (hard dependency; Research will not function otherwise).
- **Thinking:** adaptive. It is always on for Fable 5.2 and Opus 5.5 and cannot be turned off in the apps. Never request manual thinking budgets, step-by-step narration, or reasoning written into the report.
- **Literalism note (Sonnet 5.5, inherited):** vague asks get minimal answers, and an instruction is not generalised across sections unless you say so. Write "apply this to every section" when you mean it.
- **Reserve Research for genuinely multi-source questions.** A multi-agent run costs roughly an order of magnitude more tokens than a chat. Single facts belong in plain chat with web search.

### Gemini — Deep Research

> **Stale (2026-12-05):** the steps below describe the Gemini 3 app (checked 2026-10-08). The app moved to the Gemini 4 family (Hydrogen, Neon, Carbon) in November 2026. The Edit plan step is likely unchanged, but re-check model names and report-model options before giving them to the user.

- **Model picker (chat):** **Flash-Lite**, **Flash**, or **Pro**, plus a separate thinking level (Standard or Extended; Deep Think needs Ultra). Select them in the text box before starting. The Deep Research page still calls its report models Thinking and Pro.
- **Report model:** **Pro** (Google AI Pro or Ultra) for higher quality; **Thinking** is available to all users. There is no depth slider.
- **Start the run:** Add Files, then **Deep Research**, then **Sources**, then submit. Gemini produces a research plan; use **Edit plan** before clicking **Start research**. Editing the plan is the highest-leverage move on this tool, and it is a documented control rather than a trick.
- **Sources:** Google Search is included by default. **Deselect Google Search** to restrict the run to your other selected sources. Gmail and Drive appear only if the **Google Workspace app is connected** to Gemini Apps, so check the connection before promising a private-source run. Uploaded files and NotebookLM notebooks can also be added.
- **Visuals require Google AI Ultra**, and are unavailable if any Workspace source is included. Do not promise charts, diagrams, or interactive simulators on a lower plan.
- **Review the source list** before trusting a Workspace-grounded answer (it may use a stale source).
- **Limits:** a daily request cap and a concurrent-run cap, both higher on Pro and Ultra, with a warning as the daily cap approaches. Re-scope before re-running rather than spending a run on a vague prompt.
- **Output:** the report opens in Canvas, where **Audio Overview**, custom visualisations, **Export to Docs**, and copy are available.
- **Not** Deep Think. That is an Ultra-only chat thinking level used with Pro, not Deep Research.

### ChatGPT — Deep Research — settings follow the user's plan
- **On Pro**, the full picker is available. Default to **High** for research runs and step to **Extra High** when a run comes back thin. **Pro** (GPT-5.6 Sol Pro, or GPT-6 Pro on eligible plans) is for the hardest single-shot reasoning, not routine research sweeps.
- **Start Deep Research** by typing **`/Deepresearch`**, choosing Deep research from the tools menu, or from the sidebar.
- **Select the level explicitly.** On Plus and Pro, Instant no longer escalates to a higher thinking level on its own (ChatGPT may still switch for safety). On Business, a **Higher intelligence** setting under Settings > General controls this instead.
- **A reasoning limit does not stop the run.** ChatGPT may continue on another available model (on the top Pro tier, a GPT-6 Pro limit drops to GPT-5.6 Thinking at Medium), which degrades a long research session silently. Watch for it rather than assuming a hard stop.
- **Safeguards:** higher-risk biological and cybersecurity requests may be refused or get additional checks, and OpenAI notes this occasionally affects legitimate requests. Same class of risk as the Claude fallback caveat; factor it into topic routing.
- **When generating for someone on Plus:** standard chat exposes **Medium** and **High** only. Do not instruct a Plus user to select Extra High or Pro.
- **There is no pre-run control step.** Submitting starts a **30-second countdown**, then the run executes. Do not write brief instructions that say "answer the clarifying questions", "review and edit the plan", or "scope sources via Sites → Manage sites". Those steps may not appear. The 30 seconds is a cancel window, not an editing window.
- **Source scoping must move into the prompt body.** Where a brief previously used Sites scoping, name the priority domains as a **source-tiering instruction inside the prompt** instead ("prioritise docs.example.com and official release notes; treat undated listicle sites as last resort"). This is weaker than a hard restriction and the brief should say so rather than implying the sweep is bounded.
- **Steer:** the only remaining in-flight control is **interrupting mid-run** to refine focus. Everything else is front-loaded.
- **Prompt content:** OpenAI's own advice is that a good deep research prompt states the **question**, the **desired outcome**, and the **constraints**. With the plan step gone, the prompt must also carry required sections, exclusions, source tiering, and uncertainty flags. Treat it like the Claude prompt: a complete commissioning brief.
- **Output:** completed reports open in a fullscreen view with table of contents, sources used, and activity history, and download as Markdown, Word, or PDF.
- **Quota:** usage varies by plan and the in-product counter shows remaining tasks. **Do not quote a numeric quota**; OpenAI does not publish one for every plan. Re-scope before re-running rather than burning a run on a vague prompt.

### User plan profile

Which plan the user holds decides which settings can even be selected, so a subscription change breaks instructions exactly the way a vendor rename does. **Ask the user which plan they hold for each tool before generating settings**, unless they already said. Do not assume a plan.

| Tool | Ask | What changes |
|---|---|---|
| **ChatGPT** | Free, Go, Plus, Pro, or a business plan? | Which picker levels exist. Plus users got Medium and High only in standard chat as of 2026-10-08 (stale, re-check) |
| **Claude** | Pro, Max, Team or Enterprise? | Fable 5.2 is on Pro, Max, Ultra, Team and Enterprise (checked 2026-12-05). Usage headroom differs by plan |
| **Google** | Free, AI Plus, AI Pro or AI Ultra? | Gemini 4 Neon needs AI Pro or Ultra; Carbon needs Ultra (checked 2026-12-05). Deep Research report visuals needed Ultra as of 2026-10-08 (not re-checked) |

---

## 3. Prompt Hygiene: What to Delete (apply to every generated prompt)

The highest-value edit to any prompt carried over from an earlier model generation is **subtractive**. Both vendors now publish this direction: OpenAI tells developers to state each instruction once and strip redundant scaffolding, and Anthropic states that legacy verification and thoroughness instructions degrade current models rather than help them.

| Delete | Why it is now obsolete or harmful | Applies to |
|---|---|---|
| Verification scaffolding: "double-check your work", "include a verification step", "review your reasoning and revise before finalizing" | Current top models self-verify; carried-over instructions cause **over-verification and add cost without improving results** | Claude especially; all |
| "Think step by step", manual thinking budgets, "use extended thinking" | Adaptive thinking is on by default and the model sets its own depth. Redundant in-app | All |
| "Show your reasoning", "echo your thinking", "print your chain of thought" | **Actively risky.** Can trip the reasoning-extraction safeguard on Fable 5.2 and other models with classifiers (it covers asking the model to reproduce its internal reasoning in the response text) and force a fallback. If you want visibility, ask for a summary of what was done and why, never the internal chain | Claude (hard rule); all |
| Thoroughness and anti-laziness language: "be exhaustive", "leave no stone unturned", "do not be lazy" | Current models already default to long, thorough output. Over-specification **overrides better default behaviour**. The live risk is over-length, which you constrain rather than encourage | All |
| Aggressive tool-forcing: "you MUST search", "run at least 20 searches" | Suppresses the model's own search strategy, and the harness already runs an extensive search loop. Absolutes are weighted as suggestions when they conflict with the apparent goal | All |
| Repeated instructions, duplicated constraints, redundant examples, irrelevant tool descriptions | Stating an instruction once performs better and costs less. Instruction-following degrades as instruction count rises, so a bloated prompt makes **every** instruction less reliable | All, ChatGPT most measurably |
| Generic "be concise" boilerplate | Current models are more concise by default. Specify **what content must be preserved** instead of asking for brevity | ChatGPT especially |
| Stating today's date | The model already knows the current date. Specify the **time window you care about** instead | All |

**Not scaffolding. Keep these.** They are content, not ceremony, and each is evidenced:
- **Source tiering** ("prioritise primary sources, peer-reviewed work, official filings and documentation; treat SEO content farms and aggregators as last resort; note publication dates"). Anthropic's own engineers credited source-quality heuristics with fixing an observed bias toward content farms. This is the single highest-value prompt element.
- **Required output sections and format.**
- **Explicit exclusions and scope boundaries.**
- **Uncertainty flags** ("flag any claim you cannot support with a primary source; label confidence").
- **Per-claim quote requirement** ("for each key claim, quote the exact supporting sentence from the source").
- **Named private sources** (Drive, Gmail, Calendar, NotebookLM). No tool auto-consults an internal source without direction.

**Prompt density budget.** One instruction, stated once. If a generated prompt exceeds roughly 25 distinct directives, cut before adding. Prefer goals plus constraints over a search script.

---

## 4. Model Recommendation Axes (drive the "which models" step)

Durable capability axes for recommending a model set. The *mapping* decays with capability; the *axes* are stable.

| Tool | Durable strength | Recommend when the topic is… |
|------|------------------|------------------------------|
| **Gemini** | Breadth (Google index), pre-run **editable plan** (now the only surviving pre-run control on any tool), source-off private runs, Audio Overview | Freshness, breaking news, broad live crawl; large multimodal or document sets; an audio summary; **any run where you need to constrain scope before execution**. Report visuals depend on the user's Google plan (see the User plan profile in §2) |
| **ChatGPT** | Format-strict output, cleanest exports, decent audit trail, mid-run interruption | Format-strict reports that must survive export; mixed private and web reconciliation via connectors. **No longer the scoping tool** — Sites restriction is not reliably present, so stop recommending ChatGPT on the strength of domain restriction |
| **Claude** | Strongest self-calibration, long-document synthesis, fewer wrong figures and citations (Opus 5.5), literal instruction-following (Sonnet 5.5, inherited) | Expensive-to-be-wrong, calibration-critical, document-grounded synthesis, contested or nuanced questions |
| **(none)** | — | A single fact or one interdependent reasoning thread is **not deep research**; use plain chat with search |

**Each tool has a different alignment surface. Write each prompt to its surface:**
- **Claude:** the **first prompt**. There is no editable plan, so it carries the full alignment load: audience and decision, deliverable and required sections, source tiering, exclusions, named private sources, uncertainty flags.
- **Gemini:** the **editable plan**. The plan, not prompt length, determines the queries. Inject named entities, market, time window, source tiers, and exclusions there. This is now the **only** pre-run editing surface across the three tools, which raises Gemini's value on any scope-sensitive topic.
- **ChatGPT:** the **first prompt**, same as Claude. The plan and clarifying-question steps are no longer reliably present, and a 30-second countdown is not an editing window. Mid-run interruption is the only remaining in-flight control.

### 4a. Leg roles to apps (used by job-types.md)

Job-type records name a leg's role and source class, never an app. This table is the only place that maps them. Mapping set 2026-12-05 from the axes in §4 and §9 and from the app choices in the September 2026 job-type ontology. It is a judgment from this file, not a new tool check. Re-check when §4 changes.

| Leg role | Default app | Why | If the user lacks it |
|---|---|---|---|
| breadth | Gemini | Widest live index and the only editable pre-run plan, so scope can be set before queries fire | ChatGPT |
| depth | Claude | Best calibration and long-document reasoning | ChatGPT |
| recency | Gemini | Freshness and recent events (§9) | ChatGPT |
| status | ChatGPT, with the allowed domains written into the prompt as source tiers | Format-strict, cited tables of official state (GA, pricing, SLA) | Gemini, same domain list |
| verifier | Claude, or the judge's verification step in Claude Code | Checks claims against official pages | Any leg with web fetch |
| interviewer | A person | Primary research needs people | None |

Two legs on the same app are fine when they differ by source class. A SINGLE job runs on the depth app.

---

## 5. Per-Tool Operating Profiles (durable)

### Claude — Research
- **Commission it, do not prompt-engineer it.** The first message behaves like a brief to a freelance analyst you cannot interrupt: audience, decision, deliverable, sourcing standard, out of scope. Then get out of the way.
- **Force the tool if it answers shallowly:** "use the Research tool to investigate…". **Name the private source**; it will not auto-consult one.
- **Best at:** calibrated uncertainty and abstaining over guessing; document-grounded synthesis; connected internal context. **Weak at:** freshness on fast-moving topics; produces fewer citations; may rely on search snippets rather than full-page reads (single-practitioner finding, low confidence, but it is a reason to spot-check citations against full source text).
- **Scope drift**: Sonnet 5.5's guide documents unrequested additions, and scope expansion is inherited on Opus 5.5 at medium confidence. If the report answers a subtly different question, that is the signal.

### Gemini — Deep Research
- **Do not over-engineer the first prompt. EDIT THE PLAN.** Injecting a competitor name, market, time window, or source tier into the plan forces those terms into the queries. Highest-leverage single move on this tool.
- **Tier sources explicitly.** Default source discrimination is weak and over-indexes social.
- **Add geographic and demographic specificity** to reach regional indexes.
- **Best at:** freshness, breadth, multimodal, own-data grounding, web-off proprietary runs, native charts and Audio Overview. **Weak at:** citation-to-claim mapping; latency; export degrades citations to unlinked footnotes.

### ChatGPT — Deep Research
- **Write a spec, not a question:** persona, objective, required sections, source tiering, exclusions, format. With no plan step, the spec is the only constraint the run ever receives.
- **Assume zero pre-run interaction.** Submit starts a 30-second countdown and then executes. A prompt that assumes a plan review or a clarifying question will run unaligned.
- **Source scoping lives in the prompt.** Name priority domains as a tiering instruction. Say in the brief that this prioritises rather than restricts, so the user does not over-trust the boundary.
- **Request inline citations and tables.** They survive export better than Gemini's.
- **Interrupt mid-run** if it drifts. That is the only in-flight lever left.
- **Best at:** format-strict reports; narrative polish; clean exports. **Weak at:** vague prompts (deep research magnifies them, and there is no longer a plan step to catch it); over-instruction suppresses search strategy; "lost in the middle" on long threads, so put load-bearing instructions in the **final paragraph**.

---

## 6. Idiomatic Prompting Patterns (apply when generating prompts)

| Pattern | Tools | Mechanism |
|---|---|---|
| **Source tiering as a first-class prompt element** | All (Claude evidenced) | Explicit source-quality heuristics measurably shift the agent off content farms and onto primary sources |
| **Commissioning brief, not prompt engineering** | Claude esp. | Audience, deliverable, sourcing standard, out of scope. The multi-agent architecture rewards brief-and-delegate, not clever phrasing |
| **Edit the plan; inject named entities plus time window** | **Gemini only** | The plan, not prompt length, determines the queries fired. ChatGPT no longer reliably shows a plan, so this pattern does not transfer |
| **Front-load everything ChatGPT used to get from the plan** | ChatGPT | Required sections, exclusions, source tiering, and time window go in the prompt body, because there is no pre-run editing step |
| **Spec, not question** (Role + Task + Scope + Output format + Source instruction) | All | Verbs map to structure; nouns seed queries |
| **Name the tool and name the private source** | Claude | Forces tool use and the intended internal source |
| **"Quote the exact supporting sentence for each key claim"** | All | Converts an unverifiable citation into a checkable one |
| **"State when data is unavailable rather than estimating"** | Gemini, ChatGPT | Pre-empts confident fabrication of missing figures |
| **Disconfirming-evidence / competing-hypotheses directive** | Claude esp. | Counters anchor and homogeneity bias |
| **State the objective clearly; do not over-instruct or over-script** | All | Rigid prompts suppress the model's own search strategy, and instruction reliability falls as instruction count rises |
| **Steer, do not restart** | All | Preserves context; avoids re-burning a run. See §8 |

---

## 7. Anti-Patterns to Counter (build defenses into generated prompts)

| Failure mode | Tool(s) | Defense to inject |
|---|---|---|
| Deep research for a single-fact lookup | All | Reserve for multi-step synthesis; a multi-agent run costs roughly an order of magnitude more than a chat |
| Confident synthesis over thin evidence | All | Require inline citations on load-bearing claims, a "weakest evidence" section, and explicit confidence labels |
| Citation resolves but does not support the claim | All | Require the exact supporting sentence per key claim; spot-check 3 to 5 against the live source. Independent tests find no vendor's citations safe to use unchecked, and a fabricated citation from this class of tool has already been struck in federal court |
| Trusting a report unverified for formal use | All | Never paste a model-produced citation into anything formal without independent verification |
| Cross-tool agreement mistaken for corroboration | Merge | Hunt divergence to investigate, not convergence to trust |
| Homogeneity / anchor bias | Claude | Disconfirming-evidence directive |
| Research run without web search ON | Claude | Confirm web search is enabled |
| Over-instruction suppresses search | ChatGPT, all | Goals and constraints, not a search script. Apply the §3 delete list |
| Legacy verification or "think harder" scaffolding carried over | All | Apply the §3 delete list before generating |
| "Show your reasoning" in a Claude prompt | Claude | Remove. It can be declined as reasoning extraction on Fable 5.2, Opus 5.5 and Sonnet 5.5 |
| Weak citation mapping; export link degradation | Gemini | Per-claim sourcing; verify in-app before export |
| Rich visuals requested alongside Workspace sources | Gemini | Choose visuals OR private-source grounding, not both in one run |
| Workspace-grounded answer trusted unchecked | Gemini | Review the source list (may be stale) |
| Naming a Deep Research backing model | ChatGPT, Claude | Neither vendor names it. Name the surface and the settings instead |
| Instructing Plus users to select Extra High or Pro | ChatGPT | Plus gets Medium and High only in standard chat. Check the user's plan before assuming a tier |
| Telling the user to edit the plan, answer clarifying questions, or scope via Sites | ChatGPT | Those steps are no longer reliably present. The run starts on a 30-second countdown. Front-load everything into the prompt |
| Recommending ChatGPT *because* it can restrict to named domains | ChatGPT | That was its main differentiator and it is not dependable now. Recommend it for format-strict output and exports instead. For hard pre-run scope control, recommend Gemini and edit the plan |
| Promising Gemini report visuals | Gemini | Visuals require Google AI Ultra. Check the user's plan first; on AI Pro and below visuals were unavailable as of 2026-10-08. They are also disabled when Workspace sources are included |
| Assuming a reasoning limit stops the run | ChatGPT | It may continue on another available model; degradation is silent |
| Leaving the picker on Instant and expecting deeper reasoning | ChatGPT | On Plus and Pro, Instant no longer escalates on its own. Select High or Extra High explicitly |
| Promising that the effort dial changes a research run | Claude, ChatGPT | Unverified inside both harnesses. State it as a usage and latency choice |
| Researching and writing the final deliverable in one thread | All | Use deep research for gathering, then a fresh chat to write from the findings |

---

## 8. Steering Turn vs Fresh Run

| Situation | Do |
|---|---|
| Core scope was right; a section needs depth, correction, added sources, or tighter format | **Follow-up steering turn**, referencing the specific section ("strengthen the competitor-analysis section using these three sources") |
| ChatGPT run is drifting while executing | **Interrupt mid-run** and refine focus or sources |
| Scope was wrong from the start, the thread has gone foggy, or you are switching models to escalate | **Fresh run** in a clean window |
| Report is done and you need the deliverable written | **New chat.** Do not research and write the final artifact in the same thread |

---

## 9. Tool-Selection Quick Reference

- Freshness, current prices, recent events → **Gemini**
- Broad multimodal, competitive scan, large document sets, presentation visuals → **Gemini** (not with private Workspace sources in the same run)
- Format-strict, shareable with citations, clean Markdown/Word/PDF export → **ChatGPT**
- **Hard pre-run scope control** (restrict the queries before they fire) → **Gemini**, and edit the plan. ChatGPT can no longer do this
- Expensive-to-be-wrong, document-grounded, calibration matters → **Claude** (Opus 5.5, High effort)
- Well-specified everyday research on Claude → **Sonnet 5.5**, High effort
- Sprawling, huge-corpus, long-horizon → **Claude Fable 5.2** (unless the topic risks a safeguard fallback)
- Mixed private and web reconciliation → **ChatGPT** (broadest read-only connectors) or **Claude** (Workspace plus long-document synthesis)
- Quick fact or single interdependent reasoning thread → **not deep research**

---

## 10. Change Log

| Date | Change | Trigger |
|---|---|---|
| 2026-12-05 | Added §4a leg roles to apps, so the 17 job-type records in job-types.md name roles only. Removed the last operator-plan assumption in §4 (Gemini report visuals) | Research job types wired into this skill |
| 2026-12-05 | Partial update for vibekit. Claude: Fable 5.2 (2026-11-09) replaces Fable 5.1 as the top model; fallback targets Opus 4.8 and Opus 5 (Anthropic models overview and Fable 5.2 what's-new page). Gemini: app moved to Gemini 4 Hydrogen (all plans), Neon (AI Pro and Ultra), Carbon (Ultra) per gemini.google/subscriptions and Google's November 2026 recap; Deep Research report models not re-checked. ChatGPT: row marked stale; secondary sources report GPT-6.x, OpenAI release notes not reachable. Operator profile replaced by a user plan question so the skill works for anyone | Fable 5.2 and Gemini 4 releases; skill moved into the public vibekit repo |
| 2026-10-08 | Full re-verification, all 22 claims. Claude: picker now Fable 5.1 / Opus 5.5 / Sonnet 5.5 / Haiku 5.5, routing table moved to Opus 5.5 (default and merge) and Sonnet 5.5 (everyday); thinking cannot be turned off on any current model; Opus 5.5, Sonnet 5.5 and Haiku 5.5 also run classifiers; reasoning-extraction declines apply beyond Fable. ChatGPT: Instant now backed by GPT-5.6 Sol, GPT-6 Pro behind Pro on eligible plans, Instant auto-escalation removed on Plus and Pro, reasoning-limit fallback now 'another available model'. Gemini: picker moved to Flash-Lite / Flash / Pro with separate thinking levels; Deep Think is an Ultra thinking level. Operator plans re-confirmed. Open ChatGPT pre-run conflict unchanged. Carried, not re-verified: whether Research combines with extended thinking. audit_gate.py PASS | Opus 5.5 / Sonnet 5.5 / Haiku 5.5 release; 65 days since ChatGPT and Gemini rows were verified |
| 2026-09-03 | Claude rows only: picker adds **Fable 5.1** as the largest model (Fable 5 and Opus 4.8 remain selectable); effort label **Extra** corrected to **Extra high**; thinking cannot be turned off on Fable 5.1 or Opus 5; single safety-fallback target replaced by the per-category fallback (Opus 5 bio, Opus 4.8 cyber); reasoning-extraction scope narrowed. Gemini and ChatGPT rows untouched and keep their 2026-08-04 dates. Sources: support.claude.com articles 8664678 (effort and thinking) and 15363606 (model switching), fetched 2026-09-03 | Fable 5.1 release; model-release-audit run on prompt-creator surfaced the same pages |
| 2026-08-22 | **Google plan confirmed as Google AI Pro** (Pro report model yes, report visuals no). **ChatGPT pre-run controls removed**: 30-second countdown, no clarifying questions, no plan edit, no Sites scoping. ChatGPT's alignment surface moved from plan-plus-steering to the first prompt; source scoping moved into the prompt body as tiering. ChatGPT demoted from "the scoping tool"; Gemini promoted as the only tool with a pre-run editing surface. Open conflict logged against live OpenAI docs | Operator observation, 2026-08-22 |
| 2026-08-04 | Claude picker updated to Opus 5 / Sonnet 5 / Fable 5 with per-model research routing. ChatGPT updated to GPT-5.6 Sol picker labels (Plus = Medium and High only). Added §0 harness-routing rule, §3 prompt-hygiene delete list, §8 steering vs fresh run. Effort claims downgraded to unverified inside research harnesses. Gemini re-checked, no material change found | Claude and ChatGPT deep-research prompting research (2026-07-26 and 2026-08-04) |
| 2026-08-04 | Gemini re-verified against Gemini Apps Help: picker Fast/Thinking/Pro on the Gemini 3 family, report models confirmed, Workspace connection prerequisite, Edit plan flow, **visuals are Ultra-only**, request limits. ChatGPT gained auto-switching, reasoning-limit fallback, and safeguards rows. Operator profile added: ChatGPT Pro $100 and Claude Max $200 replace the Plus default | Gemini was the least-verified leg; operator subscription change |
| 2026-06-28 | Centralised volatile facts here; ChatGPT Plus default; app-not-API framing | Prior refresh cycle |
