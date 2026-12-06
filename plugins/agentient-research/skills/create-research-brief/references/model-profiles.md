# Model Profiles & Research Type Reference

> **Version-freshness guardrail.** This file describes model *roles* (stable) and pins *versions* (volatile). The current versions and any capability figures live in [tool-operating-profiles.md](tool-operating-profiles.md), which carries a refresh trigger. **Do not hardcode benchmark scores, pricing, or quotas in role descriptions** — that is what caused this file to decay previously. Describe capabilities qualitatively; verify numbers live.

Current surfaces (verify in [tool-operating-profiles.md](tool-operating-profiles.md) before use — **app/chat, not API**):
- **Claude** → Research; model routed by stakes (see the routing table there); web search ON; effort **High** default
- **Gemini** → Deep Research; Gemini 4 model depends on plan (Hydrogen on all plans, Neon on AI Pro and Ultra, Carbon on Ultra); report visuals needed Ultra as of 2026-10-08; consumer Deep Research backbone is **not officially named**, so do not pin it
- **ChatGPT** → Deep Research; tier comes from the user's plan (see the **User plan profile** in [tool-operating-profiles.md](tool-operating-profiles.md) §2; on Pro select **High**, step to **Extra High** when thin)

> **Two rules override anything below.** (1) The picker is a hint, not a guarantee: deep-research harness routing is undocumented, so the prompt and plan carry the alignment load. (2) Run the **Prompt Hygiene** delete list in [tool-operating-profiles.md](tool-operating-profiles.md) §3 before emitting any prompt.

---

## Claude Research

**Strengths**: Strong agentic web research and novel synthesis; tuned to flag uncertainty and abstain rather than fabricate (calibration is a real differentiator); unprompted self-verification on the top judgment model; literal instruction-following on the mid tier, so required sections and exclusions are honoured precisely; long-document synthesis; connected private sources.

**Weaknesses**: Freshness on fast-moving topics can trail Gemini; produces fewer total citations; multi-agent runs are token-expensive; there is **no editable plan**, so the first prompt carries the full alignment load; scope drift (answering a subtly different question) is the characteristic failure of the top model.

**Model routing (pick by stakes, not ranking)**: mid-tier for well-specified everyday research, top judgment model when wrong-is-expensive or synthesis is heavy and for the merge, largest model only for sprawling huge-corpus work. Exact current model names: [tool-operating-profiles.md](tool-operating-profiles.md) §2.

**Role**: **Primary researcher** — searches AND thinks. Handles deep strategic reasoning AND web-grounded research. In DUAL mode (default): most complex analytical dimensions + web-verified grounding + recency + trend analysis. In FULL mode: most complex analytical dimensions + web-verified grounding.

**Optimal For**: Strategic analysis, cross-domain synthesis, web-grounded reasoning, "why/how" questions, controversial/nuanced topics, calibrated-uncertainty work, long-form consolidation.

**Settings (app/chat):** route the model by stakes (see [tool-operating-profiles.md](tool-operating-profiles.md) §2); effort **High** by default; web search **ON** (required); adaptive thinking (no manual budget, no step-by-step request). Not the API.

---

## Gemini Deep Research

**Strengths**: Freshness and breadth via full-page browsing grounded in Google's index; multimodal ingestion (PDF/CSV/image/audio/video, YouTube URLs, large uploads); own-data/Workspace grounding; can disable web access entirely and run over proprietary repos; native charts; comprehensive citation volume and structured comparison matrices.

**Weaknesses**: Citation-to-claim mapping is the recurring complaint (sources sometimes attached at end, snippet-based not full-read — verify synthesized vs sourced segments); latency unsuitable for real-time; can include tangential sources for volume; less calibrated on novel synthesis than Claude.

**Thinking vs Pro (app)**: **Thinking** is available to all tiers; **Pro** (paid, Google AI Pro) is the higher-quality report model. There is no consumer depth slider, and "Deep Research Max" is an API-only agent, not a consumer control. **Deep Think (Ultra) is a separate chat-reasoning mode, not Deep Research.**

**Role**: **Structured data retrieval and landscape mapping** — the quantitative/breadth backbone that grounds Claude's strategic analysis. In DUAL mode (default): also absorbs practitioner sentiment and framework-update coverage.

**Optimal For**: Market sizing, competitive landscapes, structured data, multimodal source sets, "what/who" questions, comparison matrices, freshness-critical scans.

---

## ChatGPT Deep Research — Plus (default) / Pro

> **Tier (app):** ask which plan the user holds rather than assuming. On **Pro**, select **High** and step to **Extra High** when a run comes back thin. For anyone on **Plus**, standard chat exposes **Medium** and **High** only. The exact Deep Research backing model is not officially named; treat "Deep Research" as a *workflow* and verify live.

**Strengths**: Format-obedient analytical reports; professional narrative polish; report view with table of contents, sources used, and activity history; cleanest **Markdown/Word/PDF export** of the three; mid-run interruption.

**No pre-run controls (operator-observed 2026-08-22).** Submitting starts a **30-second countdown**, then the run executes. No clarifying questions, no editable plan, no Sites scoping. This removes what used to be ChatGPT's main differentiator, so **stop selecting it for domain restriction** — send scope-sensitive legs to Gemini and edit the plan there. Its prompt now carries the same full alignment load as the Claude prompt. See the open conflict note in [tool-operating-profiles.md](tool-operating-profiles.md) §1.

**Weaknesses**: Most sensitive to vague prompting (deep research magnifies standard ChatGPT's weaknesses); over-instruction suppresses search strategy and redundant instructions now measurably hurt; "lost in the middle" on long threads, so put critical instructions in the final paragraph. OpenAI's own prompt advice is narrow: state the question, the desired outcome, and the constraints.

**Role**: **Format-strict recency + export**: independent recency check delivered as the cleanest shareable cited artifact. Scope the depth by how much recency matters: a **focused** run for a quick pulse, an **extended** run for deep recency investigation.

**Optimal For**: Scoped/format-strict reports, named-domain restriction, recent developments, sentiment, "what's changing".

---

## Research Type Specifications

> Pins below name current versions; describe focus qualitatively. Example angles are templates — fill brackets per topic.

### Market Research

| Model | Focus | Example Angle |
|-------|-------|---------------|
| **Claude** | Market dynamics, competitive moats, strategic implications + web-verified data | "Research structural factors determining winner-take-all vs. fragmented outcomes. Verify market-size claims and recent competitive moves via web search. Surface disconfirming evidence first." |
| **Gemini** | Market sizing, player landscape, segment coverage | "Comprehensively map [market]: size, growth rates, segments, major players with citations. If specific figures are unavailable, state so rather than estimating." |
| **ChatGPT (focused recency)** | Recent entrants, funding rounds, sentiment | "What notable funding or pivots occurred in [market] recently?" |
| **ChatGPT (extended recency)** | Emerging entrants, strategic pivots, detailed momentum | "What new entrants or strategic pivots in [market] in the past 12 months?" |

### User Research

| Model | Focus | Example Angle |
|-------|-------|---------------|
| **Claude** | Jobs-to-be-done, unmet needs, behavioral drivers + web-verified patterns | "What underlying jobs are users hiring [solution] for? Search recent user research, forums, reviews to identify where solutions fail." |
| **Gemini** | Demographics, usage patterns, survey/study synthesis | "Synthesize available research on [segment]: demographics, behaviors, pain points. State when data is unavailable." |
| **ChatGPT (focused recency)** | Quick behavioral shifts, recent sentiment | "What behavioral shifts are [segment] showing in recent discussions?" |
| **ChatGPT (extended recency)** | Emerging behaviors, community sentiment | "What behavioral shifts in [segment] based on recent discussions and forums?" |

### Competitive Research

| Model | Focus | Example Angle |
|-------|-------|---------------|
| **Claude** | Strategic positioning, differentiation sustainability + web-verified moves | "How defensible is [competitor]'s position? Search recent launches, pricing changes. What would force a strategic pivot? What evidence would contradict the consensus?" |
| **Gemini** | Competitive matrix, feature comparison, financials | "Create detailed competitive analysis: players, positioning, features, pricing, funding. Tables for all comparisons." |
| **ChatGPT (focused recency)** | Recent moves, quick competitive pulse | "Any recent strategic moves from [competitor]?" |
| **ChatGPT (extended recency)** | Recent moves, hiring signals, launches | "What strategic moves has [competitor] made in the last 6 months?" |

### Technology Research

| Model | Focus | Example Angle |
|-------|-------|---------------|
| **Claude** | Architecture trade-offs, adoption barriers, integration implications + web-verified | "What are the fundamental trade-offs in [tech]? Search recent benchmarks, adoption cases, production lessons. Surface failure modes, not just success stories." |
| **Gemini** | Capability comparison, vendor landscape, implementation patterns | "Compare [tech] options: capabilities, limitations, pricing, adoption. State when figures are projections or unavailable." |
| **ChatGPT (focused recency)** | Recent releases, adoption signals | "What's the latest major release or adoption news for [tech]?" |
| **ChatGPT (extended recency)** | Emerging capabilities, recent releases | "What new capabilities in [tech] in the past year?" |

### Strategic Research

| Model | Focus | Example Angle |
|-------|-------|---------------|
| **Claude** | Option analysis, scenario planning, risk + cross-domain synthesis | "What are the strategic options for [situation]? Search analogous situations in other industries. What structural patterns from unrelated domains apply? What would make the consensus wrong?" |
| **Gemini** | Precedent research, case studies, data | "What precedents exist for [strategy]? What outcomes from similar approaches?" |
| **ChatGPT (focused recency)** | Recent strategic shifts | "Any recent pivots in how organizations approach [challenge]?" |
| **ChatGPT (extended recency)** | Recent shifts, emerging approaches | "How are leading orgs approaching [challenge] differently now?" |

### Best Practices Research

| Model | Focus | Example Angle |
|-------|-------|---------------|
| **Claude** | Idiomatic patterns with reasoning, anti-patterns with root cause, decision trees, escape hatches, cross-domain insights | "Research how experienced practitioners write [TECHNOLOGY]. Focus on WHY patterns exist, what fails at scale, and decision criteria for architectural choices. Search production incidents, post-mortems, community workarounds." |
| **Gemini** | Documentation state, version matrices, community issues, benchmark data, practitioner sentiment | "Catalog current documentation, version compatibility, known issues from GitHub/StackOverflow, and benchmark comparisons for [TECHNOLOGY]. Structured tables for all comparisons. State when data is unavailable rather than estimating." |
| **ChatGPT (focused recency)** | Recent breaking changes, deprecations, community sentiment shifts | "What recent changes or deprecations in [TECHNOLOGY] have caught developers off guard?" |
| **ChatGPT (extended recency)** | Detailed recent ecosystem evolution | "How has the [TECHNOLOGY] ecosystem evolved in the past 12 months?" |

**For Best Practices prompts**: Load dimension-specific fragments from [best-practices-dimensions.md](best-practices-dimensions.md), assembled by technology-family weighting from [technology-profiles.md](technology-profiles.md).

---

## Prompt Templates

> All templates use the **5-part frame**: Role + Task + Scope (time/geo/segment) + Output format + Source instruction. The plan a tool generates, not prompt length, determines the searches it fires, so keep the objective clear and avoid over-instruction.
>
> **Before emitting any assembled prompt, run the Prompt Hygiene delete list** ([tool-operating-profiles.md](tool-operating-profiles.md) §3). These templates deliberately contain **no** verification scaffolding, no "think step by step", no "show your reasoning", and no exhaustiveness language. Do not add them back.

### Claude (Primary Researcher)

**Settings (set these in the app before pasting; not part of the prompt):** Claude Research, model routed by stakes, effort **High**, web search **ON**.

```
You are researching and analyzing [TOPIC] to [PURPOSE].

Use your web search capability to ground all analysis in current, verified sources.
Cite load-bearing claims. Where you cannot verify a figure, say so rather than estimating.

Focus your research and analysis on:

1. [STRATEGIC DIMENSION 1]
   - [Specific question]
   - Search for: [specific evidence to find]

2. [STRATEGIC DIMENSION 2]
   - [Specific question]
   - Search for: [specific evidence to find]

3. [IMPLICATION ANALYSIS]
   - [What to derive]

4. [DISCONFIRMING EVIDENCE]
   - What evidence would contradict the leading conclusion? Search for it explicitly.
   - Lay out competing hypotheses and rate the evidence against each (counters anchor/homogeneity bias).

5. [CROSS-DOMAIN SYNTHESIS]
   After completing primary analysis:
   - What structural patterns from unrelated domains map to these findings?
   - Where does conventional framing miss something?
   - What emergent properties arise from constraint interactions?
   - What would need to be true for consensus to be wrong?

Source standard: prioritise primary sources, peer-reviewed work, official filings and
documentation. Treat SEO content farms and aggregators as a last resort. Note publication
dates. For each load-bearing claim, quote the exact supporting sentence from the source.

Flag any claim you cannot support with a primary source, and include a short
"weakest evidence" section. Emphasize strategic insight grounded in evidence.
```

### Gemini Deep Research

**Settings (set these before pasting; not part of the prompt):** chat picker **Pro**; report model **Pro**. **No report visuals** — those need Ultra. Disable web / use File Search for proprietary-only runs.

**Pre-run step:** Gemini shows a research plan. Click **Edit plan** before **Start research** and inject the named entities, the time window, and the source tiers. This is the only pre-run editing surface across the three tools and it determines which queries fire.

```
Conduct a comprehensive, data-driven analysis of [TOPIC].

Provide systematic coverage of:

1. [COVERAGE AREA 1]
   - [Specific elements]
   - [Data points needed]

2. [COVERAGE AREA 2]
   Create a detailed comparison table including:
   - [Dimension 1]
   - [Dimension 2]

3. [COVERAGE AREA 3]
   For each [entity], document:
   - [Attribute 1]
   - [Attribute 2]

Prioritize breadth, citation quality, and structured data. Include sources for all claims.
Tables for all comparisons. If specific figures are unavailable, explicitly state they are
projections or unavailable rather than estimating.
```

### ChatGPT Deep Research — focused recency (FULL mode only)

**Settings (set these before pasting; not part of the prompt):** select **High** in the picker, then start Deep Research. No pre-run controls — a **30-second countdown**, then it runs.

```
Provide a recency validation check on [TOPIC], focusing on [ASPECT].

Cover:
1. Most notable recent developments (last 6 months)
2. Current sentiment/momentum signals
3. Emerging concerns or opportunities
4. Where the current situation differs from 12 months ago

Keep focused and efficient. Flag information age. Include sources.
```

### ChatGPT Deep Research — extended recency (FULL mode only)

**Settings (set these before pasting; not part of the prompt):** select **High** in the picker (if on Pro), then start Deep Research. There are no pre-run controls — a **30-second countdown**, then it runs. Interrupting mid-run is the only in-flight lever. On long threads put the load-bearing instruction in the final paragraph.

```
Analyze recent developments (last 12 months) in [TOPIC], emphasizing [ASPECT].

Focus on:
1. [RECENT CATEGORY 1] — [What to look for, signals to identify]
2. [RECENT CATEGORY 2] — [What to look for, patterns to surface]
3. [EMERGING SIGNALS] — [Early indicators, trend directions]

Prioritize recency. Flag information age. Include sources.

Source standard: prioritise [named priority domains], official documentation, and
primary sources. Treat undated aggregators as a last resort. Note publication dates.
Where a figure is unavailable, state that rather than estimating.
```

---

## DUAL Mode Prompt Guidelines (Default)

DUAL mode is the default. When generating DUAL prompts:

1. **No "Do NOT cover" exclusions** — overlap between Claude and Gemini is beneficial for cross-validation.
2. **Claude absorbs recency/trend roles** — add explicit web search directives for recent developments, trajectory analysis, emerging patterns, and production learnings.
3. **Gemini absorbs practitioner sentiment** — add community source surveying, framework updates, and recent practitioner discussions.
4. **Both models get full scope** — differentiated by HOW they research, not WHAT they cover.

### DUAL Redistribution from ChatGPT

| ChatGPT Coverage | Redistribute To | Rationale |
|----------------|-----------------|-----------|
| Recent developments | **Claude** | Strong agentic web research |
| Production learnings | **Claude** | Web search + deep reasoning |
| Practitioner sentiment | **Gemini** | Better at surveying at scale |
| Emerging patterns | **Claude** | Novel synthesis + web search |
| Trend analysis | **Claude** (primary) | Searches AND reasons about trends |
| What's changing | **Split** | Claude (dynamics), Gemini (structured facts) |

### DUAL Prompt Modifications

- Claude: Add explicit web search directives for recency dimensions + a disconfirming-evidence pass.
- Claude: Add trajectory + production pattern + trend synthesis.
- Gemini: Add "Prioritize recent sources (current year + prior 18 months)".
- Gemini: Add practitioner sentiment survey dimension + "state when unavailable".

### DUAL Recency Assessment

With current Claude web search, DUAL has significantly reduced recency risk. Use ℹ️ informational (not ⚠️ warning) for most topics. Only flag ⚠️ for rapidly evolving regulatory environments or live market events.

---

## FULL Mode Prompt Guidelines

When user explicitly requests FULL mode (all three models):

1. **Add "Do NOT cover" exclusions** to reduce redundancy across 3 models.
2. **Claude**: Most complex analytical dimensions + web-verified grounding + disconfirming-evidence pass.
3. **Gemini**: Structured data retrieval + landscape mapping (Pro report model for depth).
4. **ChatGPT** (tier per the user's plan; select High, Extra High if thin): Scoped recency + audit. Focused or extended run, with Sites scoping and mid-run steering.
