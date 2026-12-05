# Batch Mode and Prompt Caching

Checked: see `references/model-facts.md` §4. Model names resolve from §1; this file uses role tokens only.

How to flatten a workload into Message Batches API requests and structure prompts so cache and batch discounts stack. Load this whenever Step 1 flags a batch-shaped workload, the user asks about batch pricing or prompt caching, or a batch-mode prompt is being constructed.

The controlling economics: batch pricing takes 50% off both input and output (PC-BATCH); prompt caching takes ~90% off input reads of a cached prefix (at a one-time write premium); and **flattening an agentic loop into single-shot requests removes the biggest cost of all** — re-sending a growing conversation on every tool round-trip, which typically multiplies input tokens 4–6× on file-heavy pipelines. The three savings compound. Verify current prices and limits live; they decay fast.

## Contents
- Where batch and caching apply (subscription vs. API)
- Batch-shape signals
- Eligibility and the batch/interactive boundary
- The flattening pattern (inline inputs, delimited outputs, splitter)
- Chunking and output headroom
- Staged batch rounds (pipelines as DAGs)
- Prompt caching mechanics and prefix design
- Request and JSONL templates
- Cost model and what to tell the user
- Failure modes

---

## Where batch and caching apply (subscription vs. API)

Neither capability is user-controllable in Chat or Cowork, and Claude Code on a subscription exposes only a cache TTL choice; this is the first thing to establish, because handing API scaffolding to a subscription user produces prompts they cannot run (PC-BATCH).

| Capability | Claude Desktop / claude.ai / Cowork / Code on subscription | API (key + script) |
|---|---|---|
| Message Batches (50% off) | Not available: subscriptions do not include the API or Console (PC-BATCH) | Yes — submit JSONL, poll, collect |
| Prompt caching | No cache control in Chat or Cowork. Claude Code on a subscription exposes `promptCacheTtl` or `CLAUDE_CODE_PROMPT_CACHE_TTL` (5m or 1h) and `DISABLE_PROMPT_CACHING`, and requests the one-hour TTL by default within included usage; no `cache_control` breakpoints (PC-BATCH) | Yes — explicit breakpoints, ~90% off cached reads |
| What the user pays | Plan usage limits (message/token metering per plan) | Per-token dollars |
| What still helps on subscription | **The flattening pattern** — inlined inputs and single-shot generation burn plan limits 4–6× slower than agentic re-reading, and the delimited-output + manual-split workflow works with pasted prompts | Everything in this file |

Subscription equivalent of a batch round: the same flattened prompts, pasted one per chat (or run as parallel Cowork subagents), with the delimited outputs saved and split by the same script run locally. Same token savings, no batch discount, no API key needed. When routing lands on subscription, deliver that — not JSONL.

## Batch-shape signals

Signals that a workload is batch-shaped, checked in Step 1 of SKILL.md: many
similar, independent generations (documents, briefs, summaries, extractions
across a list); a pipeline whose stages hand off as "run, then I review"
rather than a live dialogue; nobody waiting at a keyboard for the result; the
same reference corpus reused across requests; cost mentioned as a concern.
When two or more of these hold, batch mode is a candidate — raise it in Step
3 even if the user never mentioned it. A batch-shaped task run interactively
typically costs 4–6× what it needs to.

## Eligibility and the batch/interactive boundary

Batch mode presumes API access (see the previous section). Beyond that, batch-eligible when all three hold:
1. **No mid-run human input.** Nothing in the request needs a person's answer between submission and result.
2. **Async tolerance.** Results land typically under an hour and at most 24 hours, per round (PC-BATCH). Multi-round pipelines multiply this by the number of rounds.
3. **Decomposability.** The work splits into independent single-shot requests, or a small number of sequential rounds whose requests are internally independent.

Stay interactive when the task needs live tool round-trips (web research whose next query depends on the last result, environment probing, debugging), when a person is waiting, or when the run must adapt mid-course. A batch request can *declare* tools, but nothing executes them — the response simply stops at the tool call — so treat batch requests as tool-free single shots unless the user is building their own multi-round orchestrator.

Mixed pipelines are normal and often optimal: batch the bulk generation rounds, keep interactive the one step where a human decision or live research gates the next round.

## The flattening pattern

Convert "agent with tools" into "self-contained request":

1. **Inline every input.** Replace "read these files" with the files' contents in the prompt. Wrap each in a named block so the model can cite and cross-reference:

```
<foundation>
  <file name="critical-path.md">
  ...full text...
  </file>
  <file name="personas.md">
  ...full text...
  </file>
</foundation>
```

2. **Data at the top, instructions at the bottom.** For inputs over roughly 20K tokens, the long data goes at the top and the instructions at the bottom, and the instructions ask the model to ground its answer in quoted passages first (PC-LONGCONTEXT). The instructions block states the role, the task, the output contract, and a checkable definition of done — and says explicitly "everything you need is above; you have no tools and need none," which stops the model from hedging about missing access.

3. **Delimited multi-file output.** When one request produces several documents, define an exact wrapper and provide it verbatim:

```
Return every document in one response, each wrapped exactly as:
===FILE: personas/requester.md===
(content)
===END FILE===
```

4. **Ship a splitter.** Emit a short script alongside the prompts that parses the delimiters and writes files. The splitter — not another model call — also does mechanical inter-round work like extracting sections from round-N outputs for inlining into round N+1. Keep model calls for judgment, scripts for plumbing.

```python
import re, sys, pathlib
text = sys.stdin.read()
for m in re.finditer(r"===FILE: (.+?)===\n(.*?)\n===END FILE===", text, re.S):
    p = pathlib.Path(m.group(1)); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(m.group(2))
```

5. **Strip conversation assumptions.** No "as discussed above," no file paths, no tool names, no references to prior turns. Each request is born with total amnesia; the prompt is its entire world.

## Chunking and output headroom

Size each request so the *output* fits comfortably under `max_tokens` after thinking overhead. Rules of thumb: 3–5 documents of 1.5–3k tokens each per request; never ask one request for 20 artifacts. Under-chunking (one giant request) risks truncation and makes one bad generation expensive to retry; over-chunking (one document per request) wastes the shared-prefix write and multiplies per-request overhead. Group items that benefit from seeing each other (e.g., four personas that cross-reference) into the same request; separate items that don't.

## Staged batch rounds

When requests depend on other requests' outputs, draw the dependency graph and cut it into rounds:

- Round N contains only requests whose inputs exist before the round starts.
- Between rounds, the splitter script materializes outputs and assembles round N+1 prompts (mechanical extraction only).
- **End every multi-round pipeline with a review round**: one request with all outputs inlined, instructed to report every inconsistency against the inputs, including low-severity ones, ordered by severity. This recovers the self-checking that agentic loops provide and single shots give up. Route the review to a different model than the one that generated: `default` at high with the code-review coverage snippet (under-reporting under qualitative filters is inherited on that role) over `top-tier` or `daily-driver` generations, or `top-tier` over `default` generations (PC-BEHAVIOR-DEFAULT).

Example shape (a research foundation like a persona pipeline): Round 1 — one request, foundation documents out. Round 2 — six parallel requests, foundation inlined, persona docs out. Round 3 — one consolidation request + one review request. Three rounds ≈ three submission cycles; still same-day at typical batch latency.

## Prompt caching mechanics and prefix design

Caching charges a premium (~1.25× for 5-minute TTL, ~2× for 1-hour TTL) to *write* a prefix, then ~90% off to *read* it. Batch and cache discounts stack — a cached read inside a batch request is discounted on both axes. Design rules:

- **Byte-identical prefixes.** The cache matches exact prefixes. Every request in a round shares the same system block and the same inlined corpus, in the same order, down to whitespace. Generate the shared block once and concatenate; never re-render it per request.
- **Stable before variable.** Order each request: system + shared corpus (stable, cached) → cache breakpoint (`cache_control` on the last stable block) → per-request instructions (variable). Anything unstable — timestamps, request IDs, item lists — goes after the breakpoint, or it silently invalidates the cache for every request.
- **Minimum cacheable size.** Prefixes below the model's minimum (on the order of 1–2k tokens) are not cached; don't bother adding breakpoints to short prompts.
- **TTL vs. round timing.** Within one batch round, requests may be processed far apart, so cache hits across a batch are opportunistic, not guaranteed — the batch discount is the floor, cache hits are upside. Across *interactive* bursts (many requests in minutes), the 5-minute TTL does the work. Say which regime applies rather than promising a specific cache-hit rate.
- Up to 4 breakpoints per request: typical layout is one after the system block, one after the shared corpus.
- **Thinking blocks bind to the prefix.** On every current role, for accounts created on or after 2026-08-31, replaying a thinking block after the system prompt, tool list, or any earlier message changed returns 400; blocks a model cannot read are dropped without error. In a multi-turn or cached-prefix workflow, keep the prefix byte-identical when replaying thinking blocks, drop them when the prefix must change or when switching to any other model, or set `thinking.block_binding.prefix_mismatch_behavior` (beta) deliberately (PC-THINKING-BINDING, PC-API-PARAMS). Batch requests are single-shot, so this only bites in the orchestrator that assembles round N+1 from round N transcripts; inline round-N text, not its thinking blocks.

## Request and JSONL templates

Per-request template (Messages API shape; one line per request in the batch JSONL):

```json
{"custom_id": "personas-batch-1",
 "params": {
   "model": "<model id resolved from references/model-facts.md §1>",
   "max_tokens": 16000,
   "system": [
     {"type": "text", "text": "<role + house rules, identical across round>"},
     {"type": "text", "text": "<shared inlined corpus, identical across round>",
      "cache_control": {"type": "ephemeral"}}
   ],
   "messages": [
     {"role": "user", "content": "<per-request instructions + output contract>"}
   ]
 }}
```

Submission/polling: create the batch with the JSONL of requests, poll `processing_status` until `ended`, then stream results by `custom_id` (results arrive in any order — never assume submission order) and pipe each result's text through the splitter. Give `custom_id`s meaningful names; they are the only join key between requests and results.

Effort is a request parameter here, `output_config.effort` (no beta header), with levels low, medium, high, xhigh, max; the default is high on `top-tier` and `daily-driver` and medium on `default` and `light`, so always set it explicitly in `params`, not in prompt text (PC-API-PARAMS, PC-EFFORT-LEVELS, PC-EFFORT-DEFAULTS). Set `max_tokens` to cover thinking plus the output, since thinking counts toward it on every current role. Thinking configuration follows the API rules in `references/model-patterns.md` (API/Console section): `top-tier` and `default` reject `thinking.type` `enabled` or `disabled` (400); `daily-driver` uses `between_tools` instead of `disabled`; `budget_tokens`, assistant prefill and non-default sampling parameters return 400 on every current role; forced tool use returns 400 on all but `light` (PC-API-PARAMS, PC-THINKING). Resolve the model ID from `references/model-facts.md` §1 (PC-LINEUP) and send the dateless ID: for the 4.6 generation and later it is the canonical, pinned snapshot; aliases exist only for pre-4.6 models, and there are no `-latest` aliases (PC-API-MODEL-IDS).

## Cost model and what to tell the user

Present three numbers so the user sees where the money actually goes:

1. **As-is interactive cost** — estimate input as (average context × number of tool round-trips), which is what the agentic version really bills.
2. **Wholesale batch** — same token volume at 50% off. Honest but unimpressive.
3. **Flattened + batch (+ cache upside)** — inputs counted once per request (corpus + instructions), outputs unchanged, batch rates applied; note cache hits as further upside on the shared prefix.

The gap between (1) and (3) is dominated by the flattening, not the discount — say so, because users assume the discount is the whole story. Also state what (3) gives up: mid-run adaptation and self-verification (mitigated by the review round) and same-minute latency.

## Failure modes

- **Safeguard refusals**: every current role runs safety classifiers. A flagged request returns a normal response with stop_reason `refusal`, and server-side fallback is not available on the Message Batches API, so a refusal in a batch stands (PC-SAFEGUARD-CATS, PC-SAFEGUARD-API). Route anything near offensive cybersecurity to `cyber-fallback` and anything near biology, chemistry or life sciences to `bio-fallback` before submission, or pilot those requests interactively first (PC-SAFEGUARD-CONSUMER); the five categories are in `references/surface-profiles.md` § Safeguard Routing (PC-SAFEGUARD-CATS). A refusal discovered at result-collection time costs a round.
- **Truncation**: output hit `max_tokens`. Fix by re-chunking smaller, not by inflating `max_tokens` past what the model reliably fills.
- **Delimiter drift**: the model paraphrased the file wrapper. Prevention: show the wrapper verbatim once and state "exactly as shown"; make the splitter tolerant of trailing whitespace but nothing else, so drift fails loudly at split time, not silently downstream.
- **Cache misses across a round**: expected; batch pricing is the guaranteed floor. If cache economics are load-bearing, the corpus is probably big enough that per-request input still dominates — recheck the chunking instead.
- **Partial round failure**: collect succeeded results, resubmit only failed `custom_id`s as a follow-up batch; never regenerate succeeded items (they were paid for and the review round will catch inconsistencies).
