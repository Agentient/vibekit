---
name: create-visualization
description: 'Generate concept, architecture and flow diagrams via 5 tools: NanoBananaPro, Draw.io, Excalidraw, D2, Mermaid. Auto-selects from 65 types, or proposes three options when asked ''what diagram should I create''. Triggers: ''create diagram'', ''diagram this'', ''flowchart'', ''architecture diagram'', ''sequence diagram'', ''ERD'', ''what diagram should I use''. Not for charts from data, query results or CSVs (use a data-charting skill such as Anthropic''s dataviz).'
---

# Create Visualization Skill

This skill routes visualization requests to the optimal tool and applies tool-specific best practices.

Output by mode: D2 and Mermaid produce diagram source, rendered where the session can render it. Draw.io and Excalidraw produce a file (.drawio XML or .excalidraw JSON) when an MCP or file tool is available; otherwise they produce the element list and a short GUI walkthrough for the user to build it. Nano Banana Pro produces the image prompt and, when the API is present, the image. Say which of these you are delivering at the top of the reply. If the user asked for a specific form (source, file, image, or walkthrough), that form wins.

## Tool Dependencies

**Tools:** Draw.io MCP, Excalidraw MCP, Mermaid renderer, NanoBananaPro API, D2 CLI

## Quick Start

1. **Classify** the visualization type from user request
2. **Check which of the five tools this session exposes** before choosing: connected diagram MCPs, a Mermaid renderer, the D2 CLI on the shell, an image API key. The Tool Dependencies list is the full set, not the available set. A tool that is not present goes to the Degradation Table, and the reply says which tool was used and why.
3. **Select** the default tool using the Tool Capabilities Summary and the Visualization Type Recommendation below
4. **Check** for override conditions or user tool preference conflicts (ask before generating if the user's tool cannot do the type)
5. **Activate** the appropriate tool mode
6. **Generate** output following mode-specific workflows

## Tool Selection Logic

### Tool Capabilities Summary

| Tool | Strengths | Never Use For |
|------|-----------|---------------|
| **Nano Banana Pro** | Conceptual illustrations, text-integrated infographics, analogy diagrams | Real data, precision, 50+ step flows |
| **Draw.io** | Enterprise scale, strategic frameworks, BPMN, swimlanes | Real-time collaboration, semantic modeling |
| **Excalidraw** | Ideation, workshops, LaTeX, psychological safety | Client deliverables, layers, large scale |
| **D2** | Architecture, sequence, ERD, aesthetics | Gantt, charts, mind maps, GitHub native |
| **Mermaid** | Living docs, GitHub native, Gantt, state diagrams | Layout control, aesthetics, 100+ nodes |

Limits and figures in this file were last checked on <verified-on: set when checked>. When a figure decides the routing (node counts, model tiers, feature gaps), say "as of <date>" in the reply; when the date is more than six months old, check the tool's current docs before citing it.

### Conflict Resolution

When user requests **both** a visualization type AND a specific tool:

1. Check if tool supports the visualization type
2. If **supported**: Proceed with user's tool choice
3. If **not supported**:
   ```
   "I notice you've requested a [TYPE] using [TOOL]. However, [TOOL] doesn't support
   [TYPE] because [REASON].

   Options:
   1. Use [DEFAULT_TOOL] instead (recommended for this type)
   2. Use [ALTERNATIVE] with these limitations: [LIMITATIONS]
   3. Proceed anyway with manual workarounds

   Which would you prefer?"
   ```
4. Ask this before any generation starts. If no one can answer, take option 1, say so, and continue.

## Degradation Table

**If preferred tool unavailable**, fallback per priority:

| First Try | Second Try | Third Try | Last Resort |
|-----------|-----------|-----------|------------|
| D2 | Mermaid | NanoBananaPro | Draw.io |

## Visualization Type Recommendation

When user doesn't specify visualization type, analyze their content and recommend:

| Content Pattern | Recommended Type | Rationale |
|-----------------|------------------|-----------|
| System components + relationships | Architecture Diagram | Shows structure |
| Step-by-step process | Flowchart | Sequences logic |
| Time-ordered messages between actors | Sequence Diagram | Shows interactions |
| Database tables + relationships | ERD | Shows data structure |
| States + transitions | State Diagram | Shows valid changes |
| Hierarchical categories | Hierarchy/Tree Diagram | Shows parent-child |
| 2-dimension classification | Quadrant Matrix | Decision positioning |
| Abstract → concrete explanation | Analogy Illustration | Transfers understanding |
| Complex data synthesis | Infographic | Multiple encodings |
| Timeline/evolution | Timeline Graphic | Temporal progression |

---

## MODE:NANOBANANAPRO

**When activated**: Conceptual illustrations, text-integrated infographics, analogy diagrams, timeline graphics, worked examples, character-consistent narratives.

### Core Workflow

1. **Verify suitability**: Check visualization type is HIGH/MEDIUM in suitability matrix
2. **Build Asset Bank** (if multi-illustration project): 14-image reference maximum
3. **Apply Blueprint Prompting**:
   ```
   Create a [diagram type] for [specific technical book audience]:

   INCLUDE ONLY:
   - [Essential element 1 with specific label text]
   - [Essential element 2]

   STYLE: [minimal/technical/educational], [color palette], clean sans-serif labels

   EXCLUDE: decorative backgrounds, gradient fills, 3D effects, ornamental borders

   LAYOUT: [specific arrangement]
   RESOLUTION: [2K minimum for text; 4K for print]
   ```
4. **Apply Cognitive Load Constraints** (Mayer's principles):
   - Contiguity: "Labels DIRECTLY beside elements, no separate legend"
   - Coherence: "Include ONLY: [list]. No decorative backgrounds"
   - Signaling: "Primary element larger/bold, secondary smaller/muted"
5. **Model Selection**: Flash for drafts (5 iterations), Pro for finals at 4K
6. **Quality Gate**: Flag every factual element for domain-expert review in the reply, because the image model does not know the data and its error rate on unfamiliar material is high; the diagram is not final until a person has checked it.

### Hard limits (do not use Nano Banana for)

- Real data visualization (AI cannot scale proportions accurately)
- 50+ step flowcharts (spatial logic degrades)
- Mathematical notation (verify every symbol)
- Precision engineering diagrams

---

## MODE:DRAWIO

**When activated**: Enterprise architecture, strategic frameworks (SWOT, Risk Matrix, BMC), BPMN, swimlanes, cloud architecture, value stream maps, process diagrams at scale.

### Core Workflow

1. **Configure defaults first**: Style one shape → Set as Default Style
2. **Enable Page View immediately**: Prevents printing surprises
3. **Apply Container and Link Pattern** for complex diagrams:
   - Context Page → hyperlinks to Detail Pages
   - Split at ~100 elements per page
4. **Layer Organization**: Mirror logical structure; lock/hide during focused work
5. **Arrowhead size**: Change from default 6 to 12 for readability
6. **Quality Gate**: Navigation works via hyperlinks; notation compliance verified

### Key Patterns

| Pattern | When to Use |
|---------|-------------|
| Container and Link | >100 elements or multiple abstraction levels |
| CSV Import | Org charts, asset hierarchies with >20 nodes |
| Mermaid Hybrid | Version-controlled source needed |
| Lockdown Config | Regulated environments (GDPR, HIPAA) |

### Performance Limits

- ~5,000-10,000 elements: Significant lag
- Multiple embeds on single Confluence page: Performance issues

---

## MODE:EXCALIDRAW

**When activated**: Ideation, workshops, early architecture exploration, mind maps, concept maps, mental model development, LaTeX/equation annotation.

### Core Workflow

1. **Establish canvas constraints**: Create bounding rectangle first
2. **Choose sloppiness level**: Architect (cleanest) / Artist / Cartoonist
3. **Set color palette**: 3-5 colors maximum, use for semantic meaning
4. **Create structure before connectors**: Shapes first, arrows second
5. **Group related elements immediately**: Prevents orphaned components
6. **Use Frames for >10 components**: Logical sections + presentation mode
7. **Export before closing**: Browser localStorage is volatile

### Psychological Insight

The hand-drawn aesthetic is a **cognitive intervention**, not a stylistic quirk:
- Signals "work in progress" → invites feedback rather than defensive reactions
- Reduces stakeholder resistance during ideation
- Deliberately avoid for client-facing deliverables (signals "draft")

### Hard Limits

- Layers system: Still missing despite years of demand
- Tablet/touch: Fundamentally broken (70+ tracked bugs)
- Performance: Degrades at 1,000+ elements
- Mermaid import: Only flowcharts convert to editable elements

---

## MODE:D2

**When activated**: Software architecture, sequence diagrams, ERD with row-level connections, class diagrams, network topology, aesthetically polished documentation.

### Core Workflow

1. **Declare nodes first** (explicit declarations improve readability)
2. **Define connections after nodes**
3. **Apply containers** for hierarchical grouping
4. **Add styling via classes or globs** (not inline per-element)
5. **Select layout engine**:
   - Dagre (default): Simple diagrams
   - ELK (free): Complex, orthogonal routing
   - TALA (paid): Best quality, per-container direction
6. **Use composition** (layers/scenarios) if >50 nodes

### Syntax Patterns

```d2
# Nodes first
api: "API Gateway"
service: "User Service"
db: PostgreSQL { shape: cylinder }

# Connections second
api -> service: "REST"
service -> db
```

### Unsupported Types (by design)

D2 explicitly rejects: Gantt charts, mind maps, pie/bar/line charts, timelines, Sankey diagrams, geographic maps.

**Redirect to**: Mermaid (Gantt/mindmap); a data-charting skill such as Anthropic's dataviz (pie, bar, line and other data charts); for 1000+ nodes, split the diagram or say that Graphviz is needed and not available here.

---

## MODE:MERMAID

**When activated**: Living documentation in Git repos, GitHub/GitLab native rendering, Gantt charts, state diagrams, simple flowcharts, Sankey diagrams.

### Core Workflow

1. **Declare diagram type explicitly** on first line
2. **Declare direction** (TD/TB/LR/RL) explicitly
3. **Separate IDs from labels**: `ID["Label"]` not `Label`
4. **Use simple arrow types**: `-->` not complex variants
5. **Enable ELK for complex diagrams**:
   ```
   %%{init: {"flowchart": {"defaultRenderer": "elk"}}}%%
   ```
6. **Validate syntax** against the Defensive Syntax Patterns table below; if a renderer or `mmdc` is present, render once and fix what fails. Say which check you ran.

### Defensive Syntax Patterns

| Pattern | Reason |
|---------|--------|
| `ID["Label"]` not `ID[Label]` | Special characters break parsing |
| `END_STATE` not `end` | Reserved word causes failure |
| Alphanumeric IDs only | Spaces/symbols cause errors |
| Space after edge before 'o' or 'x' | `A---oB` creates circle edge |

### Complexity Limits

- Target: <50 nodes per diagram
- Performance degrades: ~100 nodes
- Browser freeze: ~500 nodes
- Solution: Decompose into multiple diagrams; pre-render with `mmdc` CLI

---

## Anti-Patterns (All Modes)

| Pattern | Prevention |
|---------|------------|
| Using AI for real data visualization | Route real data (query results, DataFrames, CSVs, pasted numbers) to a data-charting skill such as Anthropic's dataviz; never to Nano Banana |
| Monolithic diagrams | Split at complexity thresholds per tool |
| Fighting auto-layout | Embrace constraint-based layout; restructure instead |
| Skipping expert review for technical content | End the reply with a "verify before use" list naming each factual claim in the diagram |
| Assuming output consistency | Export/save immediately; regeneration differs |

## Quality Checklist (All Modes)

- [ ] Correct tool selected for visualization type
- [ ] Tool-specific workflow section followed
- [ ] Tool-specific workflow followed
- [ ] Complexity within tool limits
- [ ] Style consistent throughout
- [ ] Factual claims listed for expert review (if technical content)
- [ ] Output saved/exported properly

## State & Multi-Turn

Stateless. Each request starts fresh.

**Entry:** Visualization request from the user, or a "what diagram should I create" question
**Exit:** Rendered diagram or code

**Multi-turn:** Each turn is independent. No state carried between requests.

## Graceful Degradation

If the preferred tool is unavailable, fall back per the Degradation Table above and say which trade-off that carries.

## Expected Behaviors

Given visualization request → rendered diagram using best-fit tool.

Given "what diagram should I create" or "what diagram should I use" → propose three options from the Visualization Type Recommendation table, each with type, tool and a one-line reason, then generate the one the user picks (or option 1 by default).

Given real data (a CSV, query results, a DataFrame) → route to a data-charting skill; this skill draws concept, architecture and flow diagrams only.

Given ambiguous type → select from the content signals in the Visualization Type Recommendation table and state the assumption in one line.
