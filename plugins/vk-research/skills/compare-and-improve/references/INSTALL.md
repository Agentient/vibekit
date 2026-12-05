# Install and run

## Claude / Cowork installation

The ZIP contains exactly one top-level `compare-and-improve/` folder and its
`SKILL.md`. It uses the common Agent Skills directory format rather than a
Claude-specific plugin manifest. Anthropic's current help documents a custom-skill
upload through **Customize > Skills**, the **+ / Create skill** control, then
**Upload a skill**. Upload the ZIP and enable it. Code execution/file creation
must be enabled; organization controls may restrict uploads. UI labels can change.
These installation facts were checked against official documentation on
September 14, 2026; see SOURCES.md. Installation in your account was not performed.

Start a Cowork task, provide the original request and two or more complete responses,
and say: "Use compare-and-improve to reconcile these responses. Save the synthesized
answer, decision ledger, resolved knowledge, and validation report in this folder."
Give Cowork access only to the intended working folder.

## Runtime dependencies

Python 3.10 or newer and `jsonschema>=4.18,<5` are required for the deterministic
controller. The skill does not install dependencies, open sockets, execute source
response code, or call a model API. Claude performs the semantic stages with the
capabilities available in the current product. No API key is required by this package.
Product usage and limits still apply; no claim of unlimited or free usage is made.

If the environment lacks jsonschema, use an environment with the dependency already
available or explicitly approve an installation. For an ordinary local development
machine, from the extracted skill directory:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python scripts/run_tests.py
```

The development command installs PyYAML for JSON/YAML consistency tests. Runtime
reads JSON only; it does not require PyYAML. Package installation is a separate
user-authorized setup action, not part of skill execution.

## Claude Code (optional)

For a project-specific installation, copy the skill directory to
`.claude/skills/compare-and-improve/`; for a personal installation, use
`~/.claude/skills/compare-and-improve/`. This is an alternative documented for
Claude Code, not an assumed Cowork filesystem discovery mechanism. The same Python
commands can be used after finding the installed path. Do not assume skill uploads
automatically synchronize across Claude products.

## Uninstall

Disable/remove the uploaded skill in the Skills UI. Working folders are separate
artifacts; preserve or delete them according to your data retention requirements.
Removing a skill does not constitute deletion of previously created job artifacts.
