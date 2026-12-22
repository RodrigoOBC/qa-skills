# API review

For ACA projects, verify that clients own HTTP calls, builders manage payload construction, fixtures manage setup/authentication/cleanup, reusable assertions and schemas have clear ownership, and specs orchestrate the scenario. Identify direct request calls that bypass the project convention.

- Validate the intended status code and relevant response data; a 2xx alone is not sufficient when the behavior promises more.
- Check assertions for alternate flows, invalid input, missing or invalid auth, access boundaries, and persistence only where required by the scenario.
- Review contract tags and schema coverage according to the repository's test strategy. For projects using `@contract` for confirmation flows, do not require contract validation on every negative or alternate flow unless the project requires it.
- Confirm schema changes distinguish required fields, nullability, types and formats without accepting every response or rejecting legitimate responses. Verify against the approved OpenAPI or contract source when available.
- Check that clients preserve response and error information, and that no retry or catch silently converts a failure into success. Keep values centralized in the project's typed settings module; do not inspect or expose secret values.
