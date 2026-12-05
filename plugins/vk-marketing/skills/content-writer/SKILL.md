---
name: content-writer
description: >
  Generate distribution content with epistemic frameworks and calibrated voice.
  Types: insight essays, micro-posts, research briefs, public thinking, strong
  opinions. Triggers: "LinkedIn post", "article", "hot take", "thought
  leadership". Not for documentation (use create-documentation). Not for
  analysis (use research-report).
---

# Content Writer Skill

## Purpose

Generate distribution content that:
1. Captures {brand_name}'s reasoning patterns as trainable epistemic assets
2. Enforces framework compliance per content type
3. Applies calibrated John Oliver–style humor where permitted
4. Maintains voice consistency across all outputs

**This is NOT documentation.** If content teaches product usage → use Diátaxis.
If content expresses positioning, analysis, or public reasoning → use this skill.

## Content Type Detection

**Step 0: Detect content type. If ambiguous → ask.**

Auto-detect content type from request signals. If ambiguous, ask one clarifying question.

| Content Type | Primary Triggers | Reference File |
|-------------|------------------|----------------|
| **Insight Essay** | "Why X matters", "The future of", "Most founders misunderstand", "The structural flaw in" | `references/insight-essays.md` |
| **Tactical Micro-Post** | "LinkedIn post", "Short version", "Condense this", "One idea" | `references/tactical-micro-posts.md` |
| **Research Brief** | "Analyze recent", "Compare", "Current state", "What changed in the last 12 months" | `references/research-briefs.md` |
| **Public Thinking** | "I'm experimenting with", "Still thinking through", "What might change my mind" | `references/public-thinking.md` |
| **Strong Opinion** | "Hot take", "The industry misunderstands", "This is wrong", "Contrarian take" | `references/strong-opinion.md` |

**Before generating content**: Read the appropriate reference file for detailed best practices, structural requirements, and anti-patterns.

## Output Metadata

Every piece of content must include this metadata block (for epistemic asset logging):

```yaml
---
content_type: [insight_essay|tactical_micro_post|research_brief|public_thinking|strong_opinion]
governing_framework: [framework name]
thesis: [one sentence]
pillars: [if applicable]
humor_ratio: [percentage]
confidence_level: [if analytical]
audience: [executives|founders|practitioners|general]
---
```

## Pre-Flight Checklist (Universal)

Before outputting any content, verify:

- [ ] Content type correctly identified
- [ ] Reference file read for detailed best practices
- [ ] Governing framework applied
- [ ] BLUF present in first 1-2 sentences
- [ ] Sentence length varies (15-25 words average, not monotonous)
- [ ] No banned phrases ("delve into", "tapestry", "crucial", etc.)
- [ ] One idea per paragraph
- [ ] Specificity over abstraction throughout
- [ ] Humor within permitted ratio for content type
- [ ] Humor targets systems, not individuals
- [ ] External uncertainty framing (not internal)
- [ ] Metadata block included
- [ ] Word count within range

## Quick Start

1. **Detect content type** from user request
2. **Read the reference file** for that content type
3. **Apply governing framework** and structure requirements
4. **Draft content** following evidence and specificity requirements
5. **Apply humor** if permitted and within ratio
6. **Run pre-flight checklist**
7. **Output with metadata block**

If uncertain about content type, ask: "Is this for social media (micro-post), thought leadership (essay), executive briefing (research), public exploration (thinking), or challenging a narrative (strong opinion)?"

## Boundary with create-documentation

**Thought leadership, social media, branded content → this skill.** Tutorials, how-tos, reference docs → create-documentation.

## State & Multi-Turn

**Stateless.** Entry: content type detected or specified. Exit: content + metadata block.

## Delivery

The output of this skill is a document the user will reopen, revise, or share, so deliver it as a persisted artifact whenever the harness offers one (Cowork and Claude Code publish artifacts; claude.ai renders them inline). Publish it once at the end of the run, not at every draft, and when the user has a folder connected write the same file there so the copy on their computer matches the artifact. If no artifact mechanism exists, deliver the Markdown file directly. Keep the artifact self-contained: a reader who opens only the artifact should not need the chat.

## Platform Notes
- **Claude.ai**: Full functionality. References loaded via view tool.
- **Claude Code**: Full functionality. References loaded from skill directory.
- **API**: Skill content must be included in system prompt. Progressive disclosure unavailable — inline all critical instructions.

## Graceful Degradation

If voice references can't load → use Quick Start section as minimum voice guide.

## Expected Behaviors

**Given content type → complete content + metadata.** Given topic only → detects type then produces. Given "LinkedIn" → micro-post format.

## Config

```yaml
brand_name: "Agentient"
default_style: "Self + Clarity"
humor_ceiling: 0.15
target_audience: "startup founders"
```

Customize parameters before use. Defaults work for most cases.
