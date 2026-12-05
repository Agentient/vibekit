---
name: create-documentation
description: >
  Create Diátaxis-aligned documentation (Tutorials, How-tos, Explanations,
  References) with research-backed frameworks and cognitive load minimization.
  Triggers: "create documentation", "tutorial", "how-to guide", "reference
  docs", "document how to". Not for thought leadership (use content-writer).
  Not for book chapters. Not for co-writing a proposal or spec with the user
  section by section (use doc-coauthoring). Not for code-level engineering docs
  generated from a repository (use engineering:documentation).
---

# Create Documentation Skill

Create professional documentation using Diátaxis principles and research-backed writing frameworks optimized for cognitive load minimization.

Prescriptive on Diátaxis type classification and mode boundary enforcement. Flexible on framework selection within each type and depth of scaffolding.

## Prerequisites

Before entering the main workflow, verify:

1. **Identify Diátaxis type** from the request. If the user specifies a type
   (tutorial, how-to, explanation, reference) → proceed to Step 1. If ambiguous
   → proceed to Step 3 (Recommend Type) before writing.
2. **Check scope boundary**: If the request is for thought leadership, a LinkedIn
   post, an insight essay, or branded content → redirect to content-writer.
   If for a book chapter → say this skill does not cover book chapters.
   Documentation = teaches how to DO or UNDERSTAND something. Content = builds
   authority or distributes ideas.
3. **Verify subject matter access**: Does the conversation contain enough technical
   detail to write accurate documentation? If not → ask for source material,
   specs, or key details before proceeding.

## Workflow

### Step 1: Load Cognitive Foundations

Before any documentation work, read `references/cognitive-load.md` for shared principles:
- Working memory constraints (3-4 items, 7 steps max)
- Context → Action → Verification pattern
- Phantom link technique
- Split-attention effect mitigation

### Step 2: Detect Documentation Type

Use the **Diátaxis 2x2 Matrix** for type selection:

```
                ACQUISITION (Learning)
                       │
      Tutorial         │        Explanation
   (Practice+Learn)    │      (Theory+Learn)
                       │
PRACTICE ──────────────┼────────────── THEORY
                       │
     How-to            │        Reference
  (Practice+Work)      │       (Theory+Work)
                       │
                APPLICATION (Working)
```

**Quick Classification Tests:**

| Test | Result |
|------|--------|
| **Bath test**: Can you read it in the bath? | Yes → Explanation |
| **About prefix**: Does title work with "About..."? | Yes → Explanation |
| **Work mode**: Would someone use this mid-task? | Yes → How-to or Reference |
| **Branching needed**: Multiple valid paths? | Yes → NOT a Tutorial |
| **Completeness required**: Must cover everything? | Yes → Reference |

**Parse user request for explicit type indicators:**

| Trigger Phrase | Type | User State | Framework |
|----------------|------|------------|-----------|
| "tutorial", "learn", "teach me", "getting started" | Tutorial | At study (learning) | Merrill-SAM + Gagné |
| "how to", "how do I", "steps to", "guide for" | How-to | At work (doing) | Carroll Minimalism |
| "explain", "what is", "why does", "understand" | Explanation | At study (reflecting) | Feynman + Schema Theory |
| "reference", "API", "all options", "complete list" | Reference | At work (looking up) | Horn Information Mapping |

If type unclear, proceed to Step 3.

### Step 3: Recommend Type (When Not Specified)

Analyze the subject matter to recommend a type:

```
RECOMMENDATION LOGIC:

Subject involves learning a new skill/concept from scratch?
  → Tutorial: "I recommend a Tutorial—it'll walk them through hands-on."

Subject involves completing a specific task they'll do repeatedly?
  → How-to: "I recommend a How-to Guide—task-focused, scannable steps."

Subject involves understanding concepts, principles, or "why"?
  → Explanation: "I recommend an Explanation—builds mental model."

Subject involves looking up specifications, options, or definitions?
  → Reference: "I recommend Reference docs—quick lookup, structured entries."
```

**Output format for recommendations:**

```
Based on "[subject]", I recommend creating a **[Type]**.

**Why**: [1-2 sentences explaining fit]

**Alternative**: If the goal is [alternative use case], a [other type] might work better.

Should I proceed with [recommended type], or would you prefer a different approach?
```

Wait for user confirmation before proceeding.

### Step 4: Gather Required Context

Before writing, verify you have sufficient context. Required information varies by type:

**Tutorial Requirements:**
- [ ] Clear learning outcome (what will they be able to do?)
- [ ] Target audience skill level (beginner/intermediate)
- [ ] Any prerequisites (prefer zero)
- [ ] Access to example/sample data if needed

**How-to Guide Requirements:**
- [ ] Specific task to accomplish (framed as user goal, not tool operation)
- [ ] Trigger condition (when would someone need this?)
- [ ] Any tool/system requirements
- [ ] Common failure points

**Explanation Requirements:**
- [ ] Core concept to explain
- [ ] Guiding "why" question to bound scope
- [ ] Related concepts for context
- [ ] Trade-offs to discuss

**Reference Requirements:**
- [ ] Complete list of items to document (completeness is mandatory)
- [ ] Attributes/properties for each item
- [ ] Template type (API, CLI, Configuration)
- [ ] Error codes and edge cases

**If context is insufficient, ask clarifying questions:**

```
Before I create this [type], I need to clarify:

1. [Most critical missing information]
2. [Second priority question]
3. [Optional: Third question if truly needed]

[Brief explanation of why these matter]
```

Limit to 2-3 questions. Do not overwhelm.

### Step 5: Read Framework and Write

Load the appropriate reference file based on type:

| Type | Reference to Load |
|------|-------------------|
| Tutorial | `references/tutorial-framework.md` |
| How-to | `references/howto-framework.md` |
| Explanation | `references/explanation-framework.md` |
| Reference | `references/reference-framework.md` |

Also load:
- `references/style-guide.md` for writing rules (load for every type)
- `references/cognitive-load.md` for shared constraints (loaded in Step 1)

Follow the template structure exactly. Apply style rules throughout.

### Step 6: Quality Check

Before presenting output, verify against checklist in `references/checklists.md`.

**Key validations (all types):**
- Average sentence ≤20 words
- No passive voice in procedures
- Key info in first paragraph
- Scannable headings
- 8th-grade vocabulary

**Type-specific validations:**
- Tutorial: Single path, max 7 steps, scaffolding fades, "try it yourself" at end
- How-to: Context → Action → Verification pattern, max 7 steps, no inline explanations
- Explanation: Bath test passes, one analogy with limits stated, trade-offs discussed
- Reference: Complete coverage, all parameters documented (Type+Required+Default+Constraints+Semantic), examples present

**Anti-pattern detection:**
- Check mode boundary violations (content slipping into wrong type)
- Apply phantom link technique for any inline explanations
- Verify no type contamination

## Output Format

Present completed documentation as:

1. **Markdown file** saved to outputs (for download)
2. **Brief summary** of what was created
3. **Offer next steps**: related documentation that would complement this piece

## Quick Reference: The Four Types

| Type | Reader's Question | Reader's State | Time Budget | Success Criterion |
|------|-------------------|----------------|-------------|-------------------|
| Tutorial | "How do I learn X?" | At study (learning) | 10-20 min | Confidence to return |
| How-to | "How do I do X?" | At work (doing) | 2-5 min | Task completed |
| Explanation | "Why does X work?" | At study (reflecting) | 5-15 min | Mental model formed |
| Reference | "What are the details of X?" | At work (looking up) | 30 sec | Fact retrieved |

## Critical Principles

**Every word is a cognitive tax.** Target audience is busy, stressed, context-switching founders. Front-load value. Eliminate ruthlessly. If they can't get what they need in 2 minutes, simplify further.

**Mode boundaries matter.** Content slipping from one type to another is the most common documentation failure. Use the anti-pattern detection in checklists to catch this.

**Link, don't embed.** When tempted to explain something inline, create a link to an Explanation document instead. This keeps procedural content focused.

**Completeness varies by type.** Reference must be exhaustive. Tutorials and How-tos can be selective.

**Scaffolding must fade.** Tutorials that never reduce support create "Tutorial Hell"—learners who can follow along but can't build independently.

**RAG/AI readiness.** Well-structured documentation serves as ground truth for AI assistants. Consistent structure enables accurate retrieval; mixed content types confuse AI responses.

## References

Load as needed during documentation creation:

| Reference | When to Load |
|-----------|--------------|
| `references/cognitive-load.md` | Always — Step 1, before any writing |
| `references/tutorial-framework.md` | When type = Tutorial |
| `references/howto-framework.md` | When type = How-to |
| `references/explanation-framework.md` | When type = Explanation |
| `references/reference-framework.md` | When type = Reference |
| `references/style-guide.md` | Always — Step 5, during writing |
| `references/checklists.md` | Always — Step 6, quality check |

Dependencies:
- No external tools required. Works with conversation context alone.
- File output tools needed for markdown delivery (Step 6). If unavailable → output to conversation.

## State & Multi-Turn

- This skill is stateless — each invocation produces a complete document
- Step 3 (Recommend Type) may span one turn if the user needs to confirm type selection;
  the subsequent turn proceeds from Step 4 with confirmed type
- Step 4 (Gather Context) may span one turn if clarifying questions are needed
- **Entry**: Documentation request with subject matter specified or inferable
- **Exit**: Complete documentation file delivered with quality check passed

## Delivery

The output of this skill is a document the user will reopen, revise, or share, so deliver it as a persisted artifact whenever the harness offers one (Cowork and Claude Code publish artifacts; claude.ai renders them inline). Publish it once at the end of the run, not at every draft, and when the user has a folder connected write the same file there so the copy on their computer matches the artifact. If no artifact mechanism exists, deliver the Markdown file directly. Keep the artifact self-contained: a reader who opens only the artifact should not need the chat.

## Platform Notes

- **Claude.ai**: Full functionality. References loaded via view tool. Output delivered as markdown artifact.
- **Claude Code**: Full functionality. References loaded from skill directory. Output written to file.
- **API**: Skill content must be included in system prompt. Reference content must be inlined
  if progressive disclosure is unavailable. Prioritize loading the type-specific framework
  file and style-guide over cognitive-load and checklists if context budget is constrained.

## Graceful Degradation

- If type-specific reference can't load → use the Quick Reference table (in this file) plus
  the type-specific validation rules in Step 6 as a minimal framework. Quality will be reduced
  but the Diátaxis structure will hold.
- If style-guide can't load → apply inline principles: ≤20 word sentences, 8th-grade vocabulary,
  no passive voice in procedures, front-load value.
- If checklists can't load → use Step 6 key validations (in this file) as the quality check.
- If file output unavailable → output complete documentation as formatted markdown in conversation.

## Expected Behaviors

- Given "create a tutorial for setting up Firebase Auth" → loads tutorial-framework.md,
  produces hands-on walkthrough with scaffolding fade, max 7 steps, "try it yourself" section
- Given "document our API endpoints" → classifies as Reference, loads reference-framework.md,
  produces exhaustive parameter documentation with Type+Required+Default+Constraints+Semantic
- Given "explain how our caching layer works" → classifies as Explanation, loads
  explanation-framework.md, builds mental model with analogy and trade-offs
- Given "write documentation about X" (ambiguous type) → enters Step 3, recommends type
  with rationale, waits for confirmation before proceeding
- Given "write a LinkedIn post about our new feature" → redirects to content-writer
  (prerequisite boundary check)

## Config

```yaml
create_documentation:
  target_reading_level: "8th grade"         # Flesch-Kincaid target
  cognitive_load_budget: "7±2 concepts"     # Max concepts per section
  default_type: "how-to"                    # When type truly cannot be inferred
  max_steps_per_procedure: 7                # Hard limit for tutorials and how-tos
  target_audience: "startup founders"       # Adjustable per invocation
  include_next_steps: true                  # Suggest complementary documentation
```

Customize per invocation. Defaults optimized for cognitively overloaded startup founders.
