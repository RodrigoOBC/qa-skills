# Architecture and dependency boundaries

ACA is the convention defined by this skill, not a formal industry specification. Apply SOLID and clean code pragmatically.

- Specs depend on clients (prefer injected clients), builders, assertions, schemas and fixtures.
- Clients depend on Playwright APIRequestContext, payload types and transport helpers. No assertions, fixtures or test orchestration inside clients.
- Builders depend on payload types and data helpers only. No HTTP, assertions or fixtures.
- Assertions depend on APIResponse, Playwright expect, schemas and validation helpers. No HTTP or setup.
- Fixtures compose clients, auth helpers, builders and cleanup. Do not import specs.
- Schemas describe data, without importing clients, fixtures or specs.
- Helpers provide small reusable technical functions without reverse dependencies into specs or fixtures.

Prefer composition to inheritance. Introduce a shared base client only when repeated transport behavior justifies it; do not force a base class. Keep domain boundaries explicit. Use existing naming and path conventions; avoid a second architecture tree. Colocate endpoint specs according to established conventions. Keep domain DTOs near their owning layer or in an existing types directory. Distinguish transport success (HTTP status), contract shape and business behavior. Do not let one substitute for another.

When migrating from another framework, migrate one domain or endpoint at a time, map original coverage to new tests, preserve assertions and tags, and retire old tests only after verification and authorization.
