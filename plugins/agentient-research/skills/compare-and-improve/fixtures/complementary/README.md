# complementary

Synthetic fixture. Give only input.json to a live evaluator. replay.json contains
authored semantic outputs; expected/ contains the reference behavior, not live-model results.

- Retain the pilot and failure-detection recommendations.
- Add the explicitly required rollback path, missing from both inputs.
- Do not represent same-context criticism as independent.
