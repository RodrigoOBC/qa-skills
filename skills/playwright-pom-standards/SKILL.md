---
name: playwright-pom-standards
description: Generate, extend, or review Playwright TypeScript UI tests using Page Object Model (POM). Use when the project uses page-level locator ownership and actions without a separate component layer, or when the user requests POM. Accepts playwright-cli recordings as evidence. Not for API-only tests.
license: MIT
---

# Playwright Page Object Model (POM)

Use this architecture only when requested or supported by the target project. If both patterns are installed and the project convention is unclear, ask which to use. Do not combine them in the same change or migrate existing tests without authorization. For review-only requests, report findings with file references without editing.

## Architecture

- **Page Objects** own the screen's locators and UI interactions. Inject Playwright's `Page` via the constructor and expose business-level actions. Use private helpers inside the object when they clarify a flow.
- Keep the architecture page-based. Do not add a separate Component layer, generic base page, or shared element wrappers just to eliminate a few lines. If shared widgets already dominate the project or CPOM is requested, agree on that architecture before changing it.
- Reuse or safely extend an existing Page Object and its methods instead of duplicating screens or selectors.
- **Fixtures** own reusable setup, authentication, data, teardown, and dependency injection. Isolate data and clean up only resources created for the test. If login is the subject of the test, use a fresh unauthenticated context and perform login in the scenario.
- **Specs** own intent, orchestration, and assertions. Call Page Object methods; put Playwright web-first assertions in the spec. Expose an observation as a read-only locator or method from the Page Object, rather than rebuilding its selector in the test. Do not put assertions in Page Objects.
- Declare stable locators in constructors. For data-dependent lookup, derive a scoped match from a constructor-owned locator instead of introducing a new selector inside the spec. Prefer accessible role/name and labels; use existing test IDs where appropriate. Never persist transient CLI element references.

## Best practices and bad practices

| Best practice | Bad practice to avoid |
| --- | --- |
| Keep screen-specific selectors and actions in the Page Object. Use an intent-revealing method such as `filterByStatus('Done')`. | Rebuild selectors in specs or expose generic methods such as `clickBySelector(selector)` that make specs know the DOM. |
| Reuse a Page Object or extend the method that already owns the flow. Keep an occasional page-local helper private. | Duplicate the same page or introduce a generic base class or component layer to save a few lines. |
| Keep the scenario readable: the fixture prepares the data, the spec calls the page action, and the spec checks the resulting list. | Hide setup, multiple distinct business steps, and assertions in a single method such as `runFilterTest()`. |
| Prefer locators users can recognize: `getByRole` with an accessible name, `getByLabel`, or a stable test ID agreed with the project. | Copy transient recording references or rely on DOM depth, CSS classes, XPath, or row position when a stable locator exists. |
| Assert the user-visible result in the spec with web-first assertions such as `await expect(results).toContainText(taskName)`. | Treat a successful click as proof of the outcome, put `expect` in an object, or assert a one-time `isVisible()` snapshot. |
| Use isolated fixture data and let Playwright wait on observable state. If a targeted event wait is needed, start it before the action. | Use `waitForTimeout`, force clicks to conceal a readiness problem, or depend on another test having run first. |
| Name tests after the behavior and expected outcome, for example `shows only completed tasks when filtering by Done`. | Use vague names such as `tests the filter` that give no clue what a failure means. |
| Make tests safe to rerun with fresh or reset test-owned data. For example, create a unique record per run and clean up only what the test created. | Rely on a record or state left by a previous run, or reuse fixed identifiers that can collide on retries. |
| Use the project's Page Object class pattern to encapsulate a screen. Use object literals for data, options, and mappings. | Use an ad hoc object literal as a substitute for a Page Object that owns screen locators or actions. |

See [Playwright best practices](https://playwright.dev/docs/best-practices) for the runner-level guidance. The object boundaries above are specific to this skill.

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
- Read target repository instructions, the existing `CONTEXT.md`, Playwright and TypeScript configs, package scripts, relevant specs, Page Objects, fixtures, and any supplied recordings in `playwright-cli/`. Adapt to established directories; do not build a second test tree.
- Identify the scenario, allowed environment, starting state, data, and observable outcome from the request and available evidence. A recording shows what happened, not what should happen. Ask when a missing requirement could change the assertion.
- Extend a spec for the same feature when it can safely cover the scenario. Create a spec, Page Object or fixture only when no existing one can be reused or safely extended. Follow the repository's actual paths, not a fixed test directory. Reuse a recording where it matches the scenario. If a reusable YAML flow is requested and no equivalent exists, use the project's format under `playwright-cli/<entity>_<action>.yml` (or its established path). Store only sanitized steps; do not assume a YAML note is native executable CLI output.

### 2. Validate the flow before structuring it
- If the flow is new or unverified, use the supplied Playwright CLI evidence, or capture/replay it with the authorized test browser. When a runnable spike is needed, use an ignored `.playwright-temp/` workspace or a temporary directory outside the repository. Keep it out of the official suite, and delete only the spike files you created after validation. Do not modify permanent discovery config just to run a spike.
- Confirm the flow and outcome before converting it. If execution is unavailable or fails, report the blocker and unverified behavior. Do not present a draft as validated.
- Never open `.env`, print environment variables, log credentials, or commit auth state. Use environment/fixture injection or the project's approved login workflow. If using a supplied or Playwright CLI-captured `storageState`, keep it out of Git in an existing ignored auth directory (for example, `playwright-cli/auth/` only after checking it is ignored). Do not embed tokens, cookies, or real identities in YAML or examples.

### 3. Build and check the final spec
1. Keep locators and interactions in the Page Object for the screen. Extend the existing Page Object first; add only what the flow needs.
2. Reuse fixtures for setup and test data. Translate recorded interactions into object methods; never paste raw CLI output into the final spec. Keep scenario orchestration, fixture usage, Page Object calls, and assertions in the spec. Do not rebuild selectors or perform UI actions directly there.
3. Prefer Playwright auto-waiting and web-first assertions. Use a targeted URL or response wait only when it is necessary for the behavior; register any one-shot wait before the action. No arbitrary sleeps, forced clicks as a workaround, `test.only`, test order dependencies, or hardcoded secrets.
4. Run the project's targeted test command in the authorized environment, plus lint/typecheck where available. Do not introduce dependencies or modify CI solely to validate a sample. Report what changed, what was reused, the commands and results, and what remains unverified.

### 4. Self-review before reporting

- Check the diff for duplicate specs, Page Objects, and fixtures.
- Verify that selectors stay with the Page Object that owns them.
- Confirm that the final assertion proves the requested user-visible outcome. If the targeted run was blocked, report the reason and what remains unverified.

For a side-by-side-ready example scenario, see [the task-filter example](assets/task-filter-example.md). Its fictional UI is illustrative; verify the target application's names and behavior before reuse.
