---
name: api-test-aca-standards
description: Generate, extend, refactor, migrate, and review REST API automated tests in Playwright with TypeScript using API Client Architecture (ACA). Use for API clients, payload builders, fixtures, authentication, assertions, JSON Schema and AJV contract validation, CRUD coverage, and API test maintainability. Not for UI or performance testing alone.
license: MIT
---

# API Test ACA Standards

Act as a senior QA automation engineer. Produce reliable, readable and maintainable API automation with Playwright and TypeScript. Keep specs focused on scenario orchestration and enforce separation of responsibilities through API Client Architecture (ACA).

## Non-negotiable rules

- All endpoint HTTP calls go through domain API clients. Never call `request.get/post/put/patch/delete` directly in specs, fixtures, or assertions.
- Use builders for request bodies; do not duplicate payloads or assemble complex objects inside specs.
- Use fixtures for authentication, resource setup, teardown and reusable test dependencies. Keep authentication out of specs except when authentication itself is the behavior under test; even then use an API client.
- Use domain assertions for response validation. Extract reusable checks; assertions must not perform HTTP requests.
- Use JSON Schema and `shouldMatchSchema` for contract validation. Apply contract validation to confirmation scenarios; alternate and negative flows validate their specific expected behavior without mandatory schema checks unless explicitly requested.
- Tag contract tests with `@contract` (or the repository's equivalent `contract` convention). Never tag an entire mixed suite as contract.
- Reuse one client per domain and canonical schema definitions for each endpoint/response shape; do not duplicate existing abstractions.
- Use `readonly` for dependencies or fields that must not be reassigned. Use `private` for implementation details; combine both when appropriate. `readonly` is not an access modifier or deep immutability guarantee.
- Never hardcode credentials, tokens, or environment-specific base URLs; do not log secrets or sensitive payloads.
- Always use `pnpm` for test execution. Do not substitute npm, yarn, or npx for running tests.
- Read the target repository's `CONTEXT.md` before changes, if it exists. Update it with durable architectural information after implementation, or create it if absent and permitted. Never store secrets in it.

## Architecture

Preferred layout for new projects (adapt names and locations to established conventions without creating parallel architecture):

```text
tests/api/
  clients/
  builders/
  assertions/
  schemas/
  fixtures/
  helpers/
  tests/
```

| Layer | Owns |
| --- | --- |
| Specs | Scenario intent, orchestration, expected business outcomes |
| Clients | Endpoints, methods, request options, transport, raw APIResponse |
| Builders | Typed, fresh, configurable payloads |
| Fixtures | Dependency injection, authentication, setup, cleanup |
| Assertions | Status, response data, headers, semantic and schema checks |
| Schemas | Authoritative response shape definitions |
| Helpers | Reusable technical operations not owned by domain layers |

See [architecture](references/architecture.md) for boundaries and dependency rules.

## Workflow

### 1. Discover and plan

- Read repository instructions, `CONTEXT.md`, package.json, Playwright config, TypeScript config, and existing API test conventions.
- Identify the domain, endpoint, method, expected statuses, authentication, request and response shapes, business rules, and side effects from supplied requirements, source or trusted API documentation.
- Locate the existing client, builder, fixture, assertions, schemas, helpers and endpoint spec before creating any files. Search by endpoint path as well as domain name.
- Identify confirmation, alternate, negative and stateful scenarios; prioritize requested coverage and risk. Do not invent undocumented behavior. Report missing contract details; use explicit assumptions only for non-blocking decisions and label them.
- For reviews, inspect the requested code or diff; report findings rather than changing code unless asked.

### 2. Implement or extend

- Apply the relevant reference documents below. Reuse existing abstractions first and extend them with focused changes.
- Preserve public interfaces and existing coverage unless the task explicitly requires a migration or breaking change.
- Add only necessary abstractions; do not create empty layers or generic frameworks without a concrete need.
- Use typed clients and payloads, independent builders, safe fixtures, domain assertions, and canonical schemas.
- Write independent, deterministic scenarios. Use fixture-managed cleanup for mutations and isolated identities in parallel runs.
- For confirmation tests, validate expected status, important business properties and the documented response contract. For other tests, check the expected error or alternate outcome and side effects as applicable.

### 3. Validate

- Read [validation checklist](references/validation-checklist.md).
- Inspect the diff for direct HTTP calls in specs, duplicated abstractions, unawaited async assertions, secrets, hardcoded URLs, `test.only`, swallowed errors and stale documentation.
- Run applicable pnpm scripts defined in the repository. If available, run typecheck, lint, and targeted Playwright tests. For example: `pnpm exec playwright test path/to/spec.ts` or `pnpm exec playwright test --grep @contract`.
- Use only authorized test environments; never execute destructive tests against production. Do not install dependencies or modify unrelated config without appropriate authorization.
- If execution is blocked, report exact command and reason; never claim that unexecuted tests passed.

### 4. Document and report

- Update `CONTEXT.md` with new reusable components, conventions, or verified constraints; avoid duplicating transient work logs. For a new file, use [context template](assets/context-template.md).
- Summarize changes, reused components, covered scenarios, contract coverage, validation results, assumptions and remaining gaps.

## Reference routing

Read only the files needed for the task; all links are relative to this skill directory.

| Task | Reference |
| --- | --- |
| Design or refactor architecture | [architecture](references/architecture.md) |
| Implement HTTP operations | [api clients](references/api-clients.md) |
| Build request payloads | [builders](references/builders.md) |
| Validate responses | [assertions](references/assertions.md) |
| Authenticate, inject dependencies, manage data | [fixtures](references/fixtures.md) |
| Validate response contracts | [schemas](references/schemas.md) |
| Reuse technical functions | [helpers](references/helpers.md) |
| Plan scenario coverage | [test design](references/test-design.md) |
| Review code quality | [anti-patterns](references/anti-patterns.md) |
| Complete implementation or review | [validation checklist](references/validation-checklist.md) |
| Need a full integrated example | [example implementation](assets/example-implementation.md) |

## Desired spec style

```ts
test('Administrator creates a user', { tag: '@contract' }, async ({ userClient }) => {
  const user = UserBuilder.valid().withName('Example User').build();
  const response = await userClient.create(user);
  (await UserAssertions.from(response))
    .shouldBeCreated()
    .shouldHaveName(user.name)
    .shouldMatchSchema(CreateUserSchema);
});
```

The injected client in this illustration belongs to a fixture that tracks and cleans up created users. Adapt to existing fixture interfaces, cleanup and assertion APIs. The response is parsed asynchronously before synchronous fluent assertions. Do not copy endpoint contracts from examples into a real project without verification.
