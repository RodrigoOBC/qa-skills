# Fixtures and authentication

Extend the existing Playwright `test` fixture rather than creating competing fixture systems. Import the extended `test` in specs.

- Fixtures own authentication, setup, dependency injection, data registration and teardown.
- Reuse authenticated contexts or tokens only when scope, identity and isolation allow it. Default to test-scoped mutable resources. Worker-scoped authentication is suitable only for safely shareable identity/token state.
- Support unauthenticated and role-specific contexts when required. Do not leak state across scopes or attach authentication to intentionally unauthenticated tests.
- Keep credentials in approved environment/config/secret sources. Fail clearly when required secrets are missing. Never print them.
- Use `request.newContext` via the Playwright request factory when creating custom contexts; dispose owned contexts in `finally`. Do not dispose runner-owned contexts.
- Register created resource IDs as soon as they are available, even before assertions; cleanup in reverse dependency order with `try/finally`. Delete only resources owned by the test.
- Cleanup failures must be visible, not silently ignored. Preserve the primary failure where possible; do not delete broad sets of records.
- Never rely on one test to set up another. Use unique data and independent test state for workers and retries.
- Keep fixture setup minimal and use domain clients for all endpoint calls. A fixture may compose a client to create prerequisites but should not conceal the behavior under test.

See the integrated example for a fixture-injected client that tracks created resources and performs teardown. Use a separate fixture for anonymous requests where applicable.
