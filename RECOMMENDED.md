# Skills to install alongside vibekit

vibekit does not copy skills that a vendor maintains. Install these instead. Checked 5 December 2026.

| Need | Install | Notes |
|---|---|---|
| Word, PDF, PowerPoint, Excel files | Anthropic's built-in docx, pdf, pptx, xlsx skills | Built in on claude.ai and Claude Code |
| Writing or testing a skill | Anthropic skill-creator | vibekit's skill-assessor audits a finished skill |
| Building an MCP server | Anthropic mcp-builder | |
| Follow-up questions that help you check an AI answer before acting on it | Anthropic `discernment-nudge` skill (github.com/anthropics/skills, Apache 2.0) | Checked 6 December 2026. Skip it if your own instructions already end answers with questions. vibekit's research-report has its own WORTH CHECKING slot, and project-instructions-writer has a paste-in version |
| Security review of code | Claude Security plugin (Anthropic plugin directory) | |
| Specs, roadmaps, user-research synthesis | Anthropic `product-management` plugin | Use product-management:synthesize-research for your own interviews and surveys |
| Code review, architecture decision records, debugging | Anthropic `engineering` plugin | |
| Engineering habits (TDD, bug diagnosis, specs, handoffs) | `claude plugin install mattpocock-skills@claude-plugins-official` | MIT. Small, composable skills |
| Firebase (Firestore, Auth, rules, App Hosting, AI Logic) | https://github.com/firebase/agent-skills | Official Firebase skills |
| Google ADK agents (scaffold, code, eval, deploy) | https://github.com/google/agents-cli | Official ADK skills |
| Google Cloud (Cloud Run, IAM, Terraform CI/CD, logging, monitoring) | `npx skills add google/skills`, then pick only what you use | Apache 2.0, 233 skills. Do not install all of them |
| React and Next.js performance | Vercel's react-best-practices and composition-patterns skills | |
| Presentation-quality diagrams as HTML and SVG | `npx skills add cathrynlavery/diagram-design` | MIT. vibekit's create-visualization covers editable Mermaid, Draw.io, Excalidraw and D2 |
| Diagrams on a Miro board | Miro plugin (`/plugin marketplace add miroapp/miro-ai`) | Only if your team works in Miro |
