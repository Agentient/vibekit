# vibekit

Skills for founders and builders, organized by Agentient's 11 domains: strategy, research, product, design, architecture, build, marketing, sales, support, documents (documents and content, shared by all domains), admin. See README.md for the skill list and RECOMMENDED.md for vendor skills that vibekit deliberately does not copy.

## Layout

```
.claude-plugin/marketplace.json   catalog of the agentient-* plugins
plugins/agentient-<domain>/
  .claude-plugin/plugin.json
  skills/<skill-name>/SKILL.md     plus references/, templates/, scripts/ as needed
```

A domain gets a plugin only once it has a skill. Do not add placeholder skills.

## Rules for skills in this repo

1. No employer, client or personal content. No names of real people or companies the author works for. Skills must work for any founder or builder.
2. Frontmatter holds `name` and `description` only, so skills can later ship to Codex and Antigravity unchanged.
3. Every "use X" pointer names a skill that exists in this repo or a vendor skill listed in RECOMMENDED.md.
4. Model names and tool settings live in one reference file per skill, each fact with the date it was checked. Check them by search, not memory.
5. Run `claude plugin validate plugins/agentient-<domain>` before committing.
6. Test a new or changed skill on one real project before calling it done.
7. Before adding a skill, check whether an existing skill or a vendor skill already covers it. Extend before creating.
8. A skill reads only files inside its own folder. Point to another skill by its name, never by a path such as `../other-skill/`. Paths break when skills are served over MCP or copied to another platform.
9. Skill names are unique across the whole repo, not just within a plugin. Over MCP, one server serves every skill under a single prefix.
10. Keep test fixtures and build files out of a skill folder where possible. Claude's skills-over-MCP beta scans skills of up to 400 KB, with text files up to 100 KB (secondary source, checked 2026-12-05).
