# Implementation sources and verification scope

Official documentation checked September 14, 2026. These sources concern packaging
and execution conventions. They do not validate EGCRS as an optimal synthesis method.

1. Anthropic, **How to create custom skills** — root skill-folder ZIP packaging,
   custom resources/scripts, and testing guidance.
   https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
2. Anthropic, **Use skills in Claude** — current Customize > Skills upload flow,
   code-execution prerequisites, and organization restrictions.
   https://support.claude.com/en/articles/12512180-use-skills-in-claude
3. Anthropic, **Skill authoring best practices** — concise entrypoint, progressive
   disclosure, scoped references, and model-specific evaluation.
   https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
4. Agent Skills, **Specification** — SKILL.md frontmatter, directory conventions,
   supported optional metadata and progressive-disclosure recommendations.
   https://agentskills.io/specification
5. Anthropic, **Extend Claude with skills** — optional Claude Code filesystem
   installation; do not infer that Cowork uses the same filesystem discovery path.
   https://code.claude.com/docs/en/skills

Documentation differs in casing examples and description-length guidance. This
package uses uppercase SKILL.md, a matching lowercase-hyphenated folder/name, and
a description under 200 characters, satisfying the stricter common conventions.
Installation/UI behavior can change after the verification date. No specific model
version is pinned or promised. No hidden dependencies on other installed skills are assumed.

Design provenance: the user's supplied Gemini/Claude responses and the EGCRS
concept developed in this conversation. The packaged ontology and rules are a
concrete implementation design, not an official Anthropic methodology.
