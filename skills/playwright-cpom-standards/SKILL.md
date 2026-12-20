---
name: playwright-cpom-standards
description: Generate, extend, or review Playwright TypeScript UI tests using Component Page Object Model (CPOM). Use when the project uses CPOM or the user requests scoped, reusable UI components composed by Page Objects (tables, dialogs, widgets). Accepts playwright-cli recordings as evidence. Not for API-only tests.
---

# Playwright Component Page Object Model (CPOM)

Use this architecture only when requested or supported by the target project. If both patterns are installed and the project convention is unclear, ask which to use. Do not combine them in the same change or migrate existing tests without authorization. For review-only requests, report findings with file references without editing.

## Architecture

- **Components** own locators and interactions for cohesive reusable UI regions (for example, a dialog or table). Root them in a `Locator` supplied by the page; resolve descendants inside that root. Accept dependencies through constructors. Keep components independent of owning Page Objects, test fixtures, and assertions.
- **Page Objects** represent a screen or workflow. Compose components and expose business-level actions. Own page-specific locators that do not belong to a component, and wire component roots. Do not make a wrapper for every button or input: extract a component only when it models a meaningful region, reuse, or behavior.
- Reuse an existing component method before adding one; reuse or extend the Page Object that owns the flow before creating another. Never depend on a second Page Object just to share a widget.
- **Fixtures** own reusable setup, authentication, data, teardown, and dependency injection. Isolate data and clean up only resources created for the test. If login is the subject of the test, use a fresh unauthenticated context and perform login in the scenario.
- **Specs** own intent, orchestration, and assertions. Call Page Object methods; put Playwright web-first assertions in the spec. Expose an observation as a read-only locator or method from the Page Object, rather than rebuilding its selector in the test. Do not put assertions in components or pages.
- Declare stable locators in constructors. For data-dependent lookup, derive a scoped match from a constructor-owned locator instead of introducing a new selector inside the spec. Prefer accessible role/name and labels; use existing test IDs where appropriate. Never persist transient CLI element references.

## Environment settings

- When environment variables are needed for the Playwright suite, reuse its existing central settings module. If there is none, create `config/settings.ts` by default. Read and map all variables used by the suite in that one module and export one typed, read-only `settings` instance. Preserve existing variable names and the repository's configuration conventions.
- Import `settings` in Playwright config, setup, or fixtures. Pass values or dependencies into Page Objects and components as needed. Do not scatter `process.env` reads or env-file loaders across specs, Page Objects, components, or fixtures.
- Use the existing loading mechanism. If the project already uses `dotenv` and needs local env-file loading, initialize it once in the settings module without overriding injected CI/shell values. Adapt path resolution to ESM or CommonJS; do not add `dotenv` if the runtime or project already injects configuration.
- Validate required values at the boundary where they become necessary; report the missing key name, never the value. Do not silently replace missing URLs or credentials with `''`. Keep optional or flow-specific keys from blocking unrelated runs. See [the settings example](assets/settings-example.md).

## Repository context

- Before changing tests, read the target repository's `CONTEXT.md` if it exists, alongside its instructions. Treat it as a handoff, not as a substitute for verified code or user requirements.
- After implementation and validation, update the existing `CONTEXT.md` or create one at the target repository root if none exists, unless repository rules or the user say otherwise. Preserve existing useful content and update stale entries rather than appending a run log. For review-only work, report suggestions without editing.
- Record durable information useful to the next agent: architecture decisions, reusable Pages/components/fixtures and where they live, test commands, environment variable **names and purposes**, and known constraints or verified gotchas. Do not store secrets, actual credentials, auth state, sensitive data, or environment-specific values. Label unresolved constraints rather than recording them as facts.

## Workflow

### 1. Discover the target and reuse what exists
- Read target repository instructions, the existing `CONTEXT.md`, Playwright and TypeScript configs, package scripts, relevant specs, Page Objects, components, fixtures, and any supplied recordings in `playwright-cli/`. Adapt to established directories; do not build a second test tree.
- Identify the scenario, allowed environment, starting state, data, and observable outcome from the request and available evidence. A recording shows what happened, not what should happen. Ask when a missing requirement could change the assertion.
- Extend the relevant spec and reuse a recording where it matches the scenario. If a reusable YAML flow is requested and no equivalent exists, use the project's format under `playwright-cli/<entity>_<action>.yml` (or its established path). Store only sanitized steps; do not assume a YAML note is native executable CLI output.

### 2. Validate the flow before structuring it
- If the flow is new or unverified, use the supplied Playwright CLI evidence, or capture/replay it with the authorized test browser. When a runnable spike is needed, use an ignored `.playwright-temp/` workspace or a temporary directory outside the repository. Keep it out of the official suite, and delete only the spike files you created after validation. Do not modify permanent discovery config just to run a spike.
- Confirm the flow and outcome before converting it. If execution is unavailable or fails, report the blocker and unverified behavior. Do not present a draft as validated.
- Never open `.env`, print environment variables, log credentials, or commit auth state. Use environment/fixture injection or the project's approved login workflow. If using a supplied or Playwright CLI-captured `storageState`, keep it out of Git in an existing ignored auth directory (for example, `playwright-cli/auth/` only after checking it is ignored). Do not embed tokens, cookies, or real identities in YAML or examples.

### 3. Build and check the final spec
1. Implement the smallest necessary component interactions, then compose them in Page Objects.
2. Reuse fixtures for setup and data. Write the spec around an observable expected result. Do not copy recorded selectors or direct browser interactions wholesale into the spec.
3. Prefer Playwright auto-waiting and web-first assertions. Use a targeted URL or response wait only when it is necessary for the behavior; register any one-shot wait before the action. No arbitrary sleeps, forced clicks as a workaround, `test.only`, test order dependencies, or hardcoded secrets.
4. Run the project's targeted test command in the authorized environment, plus lint/typecheck where available. Do not introduce dependencies or modify CI solely to validate a sample. Report what changed, what was reused, the commands and results, and what remains unverified.

For a side-by-side-ready example scenario, see [the task-filter example](assets/task-filter-example.md). Its fictional UI is illustrative; verify the target application's names and behavior before reuse.
