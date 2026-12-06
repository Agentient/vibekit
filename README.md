# vibekit

Skills for founders and builders, organized by the domains of Agentient. Each plugin holds the skills for one domain. Skills cover common day-to-day work; Agentient's agents handle longer and background tasks.

## Install (Claude Code)

```bash
/plugin marketplace add Agentient/vibekit
/plugin install agentient-research@vibekit
```

Install only the domains you need. Plugin names start with `agentient-` so they do not clash with Anthropic's own `marketing`, `product-management`, `design` and `engineering` plugins.

## Domains and skills

| Domain | Plugin | Skills |
|---|---|---|
| Strategy | agentient-strategy | think-with-me, agent-opportunity-brief |
| Research | agentient-research | create-research-brief, research-report, compare-and-improve, architecture-tech-research, research-interviewer, expert-panel-deliberation |
| Product | none yet | |
| Design | agentient-design | ooux |
| Architecture | agentient-architecture | architecture-discovery |
| Build | none yet | |
| Marketing | none yet | Content strategy is next |
| Sales | none yet | |
| Support | none yet | |
| Documents and content | agentient-documents | create-documentation, create-visualization, content-writer |
| Admin | agentient-admin | deepen-prompt, prompt-creator, project-instructions-writer, skill-assessor, detox |

Start with these eight: think-with-me, create-research-brief, research-report, compare-and-improve, deepen-prompt, create-visualization, create-documentation and skill-assessor.

Content is split in three layers. Each domain keeps its own brief skill (what to say, to whom, and why), such as content strategy in marketing. The shared production skills (how to make it) live in agentient-documents and serve every domain. Storing, scheduling and publishing content is platform software, not a skill.

## Research flow

```
research-interviewer  ->  create-research-brief  ->  research-report
   (frame the question)     (prompts for Claude,       (one report a
                             Gemini, ChatGPT, plus      person can act on)
                             the merge prompt)
```

Model and tool facts live in one file, `plugins/agentient-research/skills/create-research-brief/references/tool-operating-profiles.md`. Each row carries the date it was last checked. Re-check it after any major model release.

## Skills from others

Vendor-maintained skills cover cloud, Firebase, agents, security and file formats better than a copy would. See [RECOMMENDED.md](RECOMMENDED.md).

## Writing a skill for this repo

1. Put it under `plugins/agentient-<domain>/skills/<skill-name>/SKILL.md`.
2. Frontmatter: `name` and `description` only, so the skill ports to Codex and Antigravity later.
3. Write "ask the user", not a tool name, where a step needs input.
4. Keep model names in one reference file per skill.
5. Run `claude plugin validate plugins/agentient-<domain>` and test the skill on one real project before merging.
