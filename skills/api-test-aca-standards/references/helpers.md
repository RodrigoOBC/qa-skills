# Helpers

Use small reusable technical helpers for token formatting, dates, file handling, schema validation and data generation. Keep domain functionality in its owning layer.

- A helper should have one clear purpose, typed inputs/outputs and predictable errors.
- Favor pure functions for value transformations. Inject clocks or random sources if exact deterministic behavior is required.
- An AuthHelper may format or interpret credentials, but endpoint calls belong to AuthenticationClient; fixture code composes them.
- Use a shared schema validation helper to centralize AJV setup and diagnostics.
- Avoid generic dumping grounds (`Utils`, `CommonHelper`) and duplicate functions already offered by standard libraries or the repo.
- Do not hide test assertions or API scenario orchestration in helpers; validation utilities may report validation errors for domain assertions to consume.
- Avoid unrelated state, filesystem writes, global configuration changes or secrets in logs.
