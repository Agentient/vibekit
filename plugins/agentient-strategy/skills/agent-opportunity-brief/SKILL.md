---
name: agent-opportunity-brief
description: >
  Elaborate AI agent opportunities into implementation briefs with build/no-build verdicts. Triggers: "elaborate agent", "agent brief", "should we build this agent", "expand on that opportunity", "tell me more about that agent". Not for general analysis (use expert-panel-deliberation). Not for scoring a product idea's value and effort. Not for agent code generation.
---

# Agent Opportunity Brief

Transform AI agent automation opportunities into structured implementation briefs that enable quick build/no-build decisions.

## Workflow

### Step 1: Capture the Opportunity Context

Extract from conversation or user prompt:
- **Problem being solved**: What manual/cognitive task would be automated?
- **Trigger pattern**: What signals or events would invoke this agent?
- **Current pain**: Time spent, errors made, decisions delayed
- **Existing context**: Related systems, data sources, workflows

### Step 2: Classify Agent Form

Recommend the optimal implementation form. The table and decision factors below are the complete form guide; there is no reference file to load.

| Form | Best For |
|------|----------|
| **Claude Desktop Skill** | Interactive analysis, document generation, structured workflows |
| **Claude Code Skill/Subagent** | Development workflows, code generation, local file manipulation, Obsidian vault |
| **ADK Agent (Firebase)** | Persistent state, multi-user, real-time triggers, web UI |
| **ADK Agent (Vertex AI RAG)** | Knowledge retrieval, semantic search, large document corpus |
| **MCP Tool** | External API integration, stateless, composable across agents |
| **Scheduled Cloud Function** | Periodic scanning, batch processing, autonomous monitoring |

Decision factors:
- User interaction required? → Skill or interactive agent
- Persistent state needed? → ADK with Firebase
- Large knowledge base? → Vertex AI RAG
- API integration? → MCP Tool
- Autonomous operation? → Scheduled function
- Local files/Obsidian? → Claude Code Skill

Treat this table as a local architecture taxonomy, not a guarantee of current
vendor capabilities. Before recommending a named platform, compare the required
interaction, state, retrieval, integration, and scheduling capabilities with the
tools and approved services available for this project. If a capability cannot
be verified, recommend the abstract form (for example, persistent service or
scheduled job) and name the unresolved platform choice in Agent Classification.

### Step 3: Generate Implementation Brief

Write the brief in this order. Keep each section to two to four sentences unless a table carries the content.

1. Problem Statement: the task, who does it today, how often, what it costs.
2. Agent Classification: the recommended form from Step 2 and the runner-up, with the deciding factor.
3. Purpose and Value: what changes for the user when this exists, and the payback (time saved per week against build size).
4. Architecture: trigger, inputs, processing, outputs, and the systems it touches.
5. Inputs and Outputs: a two-column table.
6. Complexity Assessment: S, M, or L for the build, plus a one-line maintenance note.
7. Build Decision Matrix: score the opportunity against the five Principles below, 1 to 5 each, and show the total.
8. Recommendation: build or no-build, with the reason and what would change it.
9. Quick Start: the first three things to do if the verdict is build.

<example>
Recommendation: No-build for now. Value is real (two hours a week, every week) but the trigger depends on a calendar integration that does not exist yet. Revisit when that integration ships; if the task is already being done by hand more than five times a week, build now.
<rationale>Correct because the verdict is one of the two the brief promises, the reason is one fact, and the condition that changes it is observable.</rationale>
</example>

## Principles

1. **Honest assessment** - Don't inflate value or minimize complexity
2. **ROI focus** - Every agent must pay back build investment
3. **Incremental** - Always define MVP that delivers value quickly
4. **Composable** - Prefer agents that integrate with existing systems
5. **Maintainable** - Factor ongoing maintenance into complexity

## Clarification Questions

Ask these before writing when the opportunity has no task, no frequency, or no trigger. Otherwise write the brief and state each assumption in the section it affects.
- What specific task would this automate?
- How often does this situation occur?
- What data/context would the agent need?
- What would "success" look like?
- Does this need to interact with other systems?

## State & Multi-Turn

**Entry Point**: Agent opportunity callout in conversation or verbal description
**Exit Point**: Build/no-build brief with implementation assessment
**Stateless**: Each opportunity is independent assessment
**Multi-turn**: Can refine based on new constraints or "what if we build this differently"

## Platform Notes

Works the same in claude.ai, Cowork, and Claude Code. No external calls. Read config.yaml for the org name when it is available; otherwise write the brief without it.

## Graceful Degradation

Fully offline — no external dependencies or API calls required. All assessment is reasoning and structuring work.

## Expected Behaviors

**Given**: Agent opportunity callout from conversation → Build/no-build brief with complexity assessment, payback estimate, decision matrix scoring
**Given**: Verbal description of agent need → Structured assessment clarifying problem scope, agent form recommendation, value proposition
**Given**: Vague request ("we need an agent for X") → One batched round of questions before the brief, or a brief with stated assumptions when the gaps are small
