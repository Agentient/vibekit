# Technique Patterns and Session Topology

Checked: see `references/model-facts.md` §4. Model names resolve from §1; this file uses role tokens only.

How classic prompt-engineering techniques (CoT, ReAct, Self-Consistency, ToT, Prompt Chaining) apply to current reasoning models, and how to place a multi-prompt pipeline across sessions and models. Load this when a task is complex enough to warrant more than one prompt, when the user names one of these techniques, or when a Step 5 sequence needs session placement.

The governing shift: **on reasoning models, techniques have moved from inside the prompt to across prompts.** What used to be scaffolding text (think step by step, explore branches) is now either handled by adaptive thinking — where prompting it is redundant or harmful — or survives as *pipeline topology*: multiple requests with defined roles, handoffs, and session boundaries. Choose techniques by failure mode and verifiability, not by name recognition.

## Contents
- Technique selection table
- Technique details and prompt shapes
- Session topology: continuity vs. independence
- Placement rules per surface
- Handoff artifact contract
- Combining techniques, topology, and billing mode

---

## Technique selection table

| Failure mode / need | Technique (modern form) | Cost multiplier | Topology |
|---|---|---|---|
| Answer must be auditable by a human | Worked justification in the output (CoT's survivor) | ~1× | Single prompt |
| Run with thinking off reasons shallowly | Explicit reasoning instruction (CoT for non-thinking runs) | ~1× | Single prompt, thinking-off runs only |
| One-shot answer too unreliable, output verifiable | Self-Consistency: N independent attempts → reconcile | ~N+1× | Parallel round + judge |
| Solution space has genuinely divergent directions | Propose-k → prune → develop (ToT's survivor) | ~1.5–2× | Chain with a judgment gate |
| Output quality below bar on first pass | Draft → critique → revise (self-correction) | ~2–3× | Chain; critique in a fresh session |
| Task too big or heterogeneous for one prompt | Decompose → parallel solve → assemble → review | varies | The pipeline pattern (Step 5) |
| Needs live tools / environment interaction | ReAct = the native agentic harness; steer, don't scaffold | ~1× | Interactive Cowork/Code only |
| Two defensible positions need stress-testing | Debate: two advocates (fresh sessions) → judge | ~3× | Parallel + judge |

## Technique details and prompt shapes

**CoT (Chain-of-Thought).** Do not prompt "think step by step" on any current role: thinking is adaptive and effort, not a token budget or prompt text, is the depth control (PC-THINKING; see model-patterns anti-patterns). One documented exception: on `daily-driver` with adaptive thinking and no structured outputs, "Think the problem through before you answer." at the end of the system prompt raises JSON accuracy on reasoning tasks (PC-ANTIPATTERNS). Never instruct any model to reproduce its internal reasoning in the response text; that is the reasoning_extraction safeguard category, while asking it to explain its answer is not flagged (PC-SAFEGUARD-CATS). Explicit behavioural instructions are not the same as reasoning scaffolding: the `top-tier` guide prescribes many of the former, so "less scaffolding always wins" is not a safe rule (PC-ANTIPATTERNS). Two legitimate uses remain:
- *Auditability:* ask for worked justification as part of the answer — "show the calculation and cite which input each figure came from." This requests output content, not internal reasoning; it is safe and useful for exec-facing or compliance-facing deliverables.
- *Non-thinking runs:* where thinking is actually off (`light` with thinking disabled, or `daily-driver` on `between_tools` for a request without tools), asking the model to think through the problem before answering, with the final answer in `<answer>` tags, is still a valid fallback. At low effort with thinking on, raise effort instead.

**ReAct (Reason + Act).** The Cowork/Code agentic loop *is* ReAct — the harness interleaves reasoning and tool calls natively. Do not write observe/think/act scaffolding; instead steer within it: tool-eagerness up or down, parallel-vs-sequential tool calls, and the grounded-progress snippet ("audit each claim against a tool result"). On the bare API there is no executor, so ReAct-shaped tasks cannot run there (this is the same constraint that forces batch flattening). Verify this before ruling the API out; the claim is dated with this file. If a user asks for "a ReAct prompt," translate: interactive agentic surface + steering snippets.

**Self-Consistency.** Run N (3–7) independent generations of the same task and reconcile. Requirements: attempts must be *independent* (fresh sessions / separate requests — same-session retries anchor on each other), and reconciliation must be defined (majority vote for discrete answers; a judge prompt with an explicit rubric for open-ended output). Non-default sampling parameters are rejected on every current role (PC-API-PARAMS), so induce variety through the prompt: vary the role, the starting angle, or the worked example across attempts, not the instructions. Maps directly to one batch round of N requests plus one reconcile request; on subscription, N parallel subagents in Cowork. Reserve for high-stakes answers where being wrong costs more than N× tokens.

**ToT (Tree of Thoughts).** Explicit tree-search scaffolding inside one prompt is subsumed by the models' internal reasoning — don't request it. The structural survivor is **propose-k → prune → develop**: prompt 1 produces k distinct directions with a one-line rationale each (k=3–5, forced distinct: "each direction must differ in its core mechanism, not its polish"); a gate prunes (human pick for taste-driven work, judge prompt with rubric for criteria-driven work); prompt 2 develops only the winner. Depth beyond one branch level rarely pays — prefer a second propose-k round on the winner over a deep tree.

**Prompt Chaining.** Alive and primary — Step 5 of the skill. The techniques above are chain *shapes*; what makes a chain work is the contract between links: each link's prompt states what it receives, what it must emit (structured, parseable), and what the next link needs. Chain when: stages need different models/effort, a judgment gate sits between stages, output of one stage must be verified before the next spends tokens, or context would otherwise bloat past the point of reliability. Don't chain what one well-briefed prompt at the right effort can do — every link adds latency, cost, and a handoff-loss risk.

**Debate.** Two advocate prompts argue opposing positions in *separate fresh sessions* (sharing a session lets them converge politely), then a judge prompt with both transcripts inlined rules with reasons. Use for genuinely two-sided decisions (architecture A vs. B); skip for questions with a checkable answer — verification beats debate.

## Session topology: continuity vs. independence

The placement question for every link in a chain: does this step need the previous step's *working memory*, or does it need to *not have it*? Three topologies:

**1. Same session, same model.** Use when the next step depends on accumulated understanding that artifacts don't capture — iterative refinement, "now apply that same treatment to section 3," follow-up questions on an analysis. Cheapest continuity; the risks are context bloat (quality sags as the transcript grows) and self-agreement (a model is a poor critic of work sitting in its own context). Refinement: yes. Review: no.

**2. Same session, different model.** Use when the *transcript itself* is the input — re-serializing it to files would be lossy — but the next step needs different intelligence or cost: a cheap model does bulk extraction, then a strong model synthesizes with everything in view; or a strong model unblocks one hard step in an otherwise-cheap session. Mechanics: model picker mid-conversation (Chat/Cowork), `/model` (Code), different `model` param on the same message list (API). The new model reads the full transcript but prior thinking blocks may not inform it; expect it to re-derive, not remember. On the API, thinking blocks bind to the model and the exact prefix on every current role: unreadable blocks are dropped without error, and a block replayed after the prefix changed returns 400 for accounts created on or after 2026-08-31. Keep history append-only and switch models by changing the `model` parameter, not by editing earlier turns (PC-THINKING-BINDING).

**3. Fresh session, handoff via files.** Use when independence is the value: critique/grading/blind comparison (fresh eyes, no anchoring on how the draft was made); recovery from a contaminated or bloated context; parallel fan-out (subagents are fresh sessions by definition); reproducibility (the handoff file is the complete input — the run can be repeated or batched). Requires externalizing state — see the handoff contract below. **Default rule: critique steps get fresh sessions; refinement steps keep their session; every session boundary gets an explicit handoff artifact.**

## Placement rules per surface

| Surface | Same-session model switch | Fresh session + files | Notes |
|---|---|---|---|
| Claude Chat | Yes (picker mid-conversation) | New chat; handoff = pasted summary or Project knowledge (no filesystem) | Long handoffs strain paste; consider Projects |
| Claude Cowork | Yes (picker; sticky — confirm) | New session or subagents; handoff = workspace files | Richest option: parallel fresh subagents + shared folder |
| Claude Code | Yes (`/model`) | New session or sub-agents; handoff = repo files, `CLAUDE.md` for persistent context | `/compact` is a degraded alternative to a clean fresh session |
| API | Same message list, different `model` param | "Session" is just the messages you resend; fresh = new list with handoff content inlined | Topology reduces to message-list construction; batch rounds are always fresh |

## Handoff artifact contract

A handoff file exists so the next session can proceed *without* the previous transcript. Minimum contents: BLUF (what was produced and its status), the decisions made with one-line rationales (so the next session doesn't re-litigate), the open questions or known weaknesses (so a reviewer knows where to press), and pointers to the artifacts themselves. Write it at the end of the producing step ("before finishing, write handoff.md covering: …") rather than reconstructing it later. For critique steps, the handoff deliberately *excludes* the production narrative — the reviewer gets the artifact and the acceptance criteria, not the author's justifications.

## Combining techniques, topology, and billing mode

These three axes compose. Worked example — a high-stakes design document:
1. **Propose-k** (1 request, `top-tier` high, fresh): three structurally distinct approaches → human picks (interactive gate).
2. **Develop** (1 request, `top-tier` high, fresh, winner + source material inlined): full draft + handoff file.
3. **Critique** (1 request, `default` high, fresh: different role *and* fresh session for maximal independence, with the "report every issue" coverage instruction because `default` under-reports under qualitative filters, PC-BEHAVIOR-DEFAULT): findings list.
4. **Revise** (same session as step 2 if interactive — the author's working memory helps apply findings; or fresh with draft + findings inlined if batched).

On API billing, steps 1–3 are batchable as three rounds (the human gate after step 1 splits round boundaries); on subscription, the same chain runs as pasted prompts or Cowork subagents. Self-consistency variant: replace step 3 with N=3 parallel critiques and a reconcile request when a single reviewer's judgment isn't trusted.
