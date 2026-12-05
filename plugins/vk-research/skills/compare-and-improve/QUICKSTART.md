# Quick start — Compare and Improve 1.0.0

## Install

Upload `compare-and-improve-v1.0.0.zip` in Claude under **Customize > Skills > + / Create skill > Upload a skill**, then enable the skill. Code execution/file creation must be enabled. Organization policy may restrict uploads. This upload path was checked against Anthropic's official help on September 14, 2026; see references/SOURCES.md.

The ZIP already contains the required top-level `compare-and-improve` folder. Upload the ZIP as supplied; do not repackage individual files.

## First real use

Start a Cowork task in the intended working folder and provide the original request and two or more complete responses. Use:

```text
Use the compare-and-improve skill on the original request and candidate responses below.

Use standard mode. Verify material factual disputes with available, authorized sources.
Preserve unresolved uncertainty rather than forcing agreement. Do not treat a review
in this conversation as independent.

Save the synthesized answer, resolved knowledge model, decision ledger, uncertainty
register, and validation report in a new subfolder of the selected working folder.

ORIGINAL REQUEST
[Paste the original request.]

RESPONSE A
[Paste the complete first response.]

RESPONSE B
[Paste the complete second response.]
```

Claude performs the semantic stages. The bundled Python controller checks each stage, preserves checkpoints, and exports the result. It does not call model APIs or require an API key. Runtime requirements are Python 3.10+ and jsonschema; no dependency is installed automatically.

## Optional local verification

From the extracted `compare-and-improve` directory:

```bash
python3 scripts/check_package.py
python3 scripts/run_tests.py
python3 scripts/egcrs.py demo --fixture complementary --workdir /tmp/egcrs-demo-new
```

Use a new demo directory. The demo replays authored fixture outputs; it is not a live model run. The complete dependency/setup instructions are in references/INSTALL.md.

## What was tested

The packaged release passed **100 automated tests**, including nine complete fixture replays. No live Claude session, actual Cowork installation, or independent multi-model benchmark was run. Consult reports/build-test-results.json for exact environment and test scope.

For a meaningful first live check, use a real pair of answers where at least one disagreement can be verified. A fluent merged answer alone is not a pass: inspect the decision ledger, evidence, and retained uncertainty.
