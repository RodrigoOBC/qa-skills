---
name: playwright-cpom-standards
description: Generate, extend, or review Playwright TypeScript UI tests using Component Page Object Model (CPOM). Use when the project uses CPOM or the user requests scoped, reusable UI components composed by Page Objects (tables, dialogs, widgets). Accepts playwright-cli recordings as evidence. Not for API-only tests.
---

# Playwright Component Page Object Model (CPOM)

Use this architecture only when requested or supported by the target project. If both patterns are installed and the project convention is unclear, ask which to use. Do not combine them in the same change or migrate existing tests without authorization. For review-only requests, report findings with file references without editing.

## Architecture

- **Components** own locators and interactions for cohesive reusable UI regions (for example, a dialog or table) or repeated controls with common interaction behavior (for example, a combobox or textbox). Root them in a `Locator` supplied by the page; resolve descendants inside that root when needed. A control component may use the supplied locator directly when it is the interactive element. Accept dependencies through constructors. Keep components independent of owning Page Objects, test fixtures, and assertions.
- **Page Objects** represent a screen or workflow. Compose components and expose business-level actions. Own page-specific locators that do not belong to a component, and wire component roots. Do not wrap every isolated button or input. Extract meaningful regions and shared control behavior, including repeated controls found within a single page or test flow.
- Reuse an existing component method before adding one; reuse or extend the Page Object that owns the flow before creating another. Never depend on a second Page Object just to share a widget.
- **Fixtures** own reusable setup, authentication, data, teardown, and dependency injection. Isolate data and clean up only resources created for the test. If login is the subject of the test, use a fresh unauthenticated context and perform login in the scenario.
- **Specs** own intent, orchestration, and assertions. Call Page Object methods; put Playwright web-first assertions in the spec. Expose an observation as a read-only locator or method from the Page Object, rather than rebuilding its selector in the test. Do not put assertions in components or pages.
- Declare stable locators in constructors. For data-dependent lookup, derive a scoped match from a constructor-owned locator instead of introducing a new selector inside the spec. Prefer accessible role/name and labels; use existing test IDs where appropriate. Never persist transient CLI element references.

## Best practices and bad practices

| Best practice | Bad practice to avoid |
| --- | --- |
| Model cohesive UI regions and repeated controls with shared behavior as components. Let the Page Object select and inject each root. | Wrap isolated controls without meaningful reuse, duplicate the same control class per field, or make a component reach into its owning Page Object or accept the whole `Page` to find its own root. |
| Resolve descendants within the component root. If two dialogs contain `Save`, scope the button to the intended dialog. | Use a page-wide lookup, `first()`, or a positional index to silence ambiguity instead of identifying the correct instance. |
| Reuse the same component class across screens. Let each Page Object compose it and expose a screen-level action such as `filterByStatus('Done')`. | Duplicate a filter implementation per screen, import a second Page Object for its widget, or make a spec orchestrate component internals. |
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
- Read target repository instructions, the existing `CONTEXT.md`, Playwright and TypeScript configs, package scripts, relevant specs, Page Objects, components, fixtures, and any supplied recordings in `playwright-cli/`. Adapt to established directories; do not build a second test tree.
- Identify the scenario, allowed environment, starting state, data, and observable outcome from the request and available evidence. A recording shows what happened, not what should happen. Ask when a missing requirement could change the assertion.
- Extend a spec for the same feature when it can safely cover the scenario. Create a spec, Page Object, Component, or fixture only when no existing one can be reused or safely extended. Follow the repository's actual paths, not a fixed test directory. Reuse a recording where it matches the scenario. If a reusable YAML flow is requested and no equivalent exists, use the project's format under `playwright-cli/<entity>_<action>.yml` (or its established path). Store only sanitized steps; do not assume a YAML note is native executable CLI output.

### 2. Validate the flow before structuring it
- If the flow is new or unverified, use the supplied Playwright CLI evidence, or capture/replay it with the authorized test browser. When a runnable spike is needed, use an ignored `.playwright-temp/` workspace or a temporary directory outside the repository. Keep it out of the official suite, and delete only the spike files you created after validation. Do not modify permanent discovery config just to run a spike.
- Confirm the flow and outcome before converting it. If execution is unavailable or fails, report the blocker and unverified behavior. Do not present a draft as validated.
- Never open `.env`, print environment variables, log credentials, or commit auth state. Use environment/fixture injection or the project's approved login workflow. If using a supplied or Playwright CLI-captured `storageState`, keep it out of Git in an existing ignored auth directory (for example, `playwright-cli/auth/` only after checking it is ignored). Do not embed tokens, cookies, or real identities in YAML or examples.

### 3. Build and check the final spec
1. Put interactions that belong to a cohesive reusable UI region in a scoped Component, then compose it in the Page Object. Keep screen-specific interactions in the Page Object. Extend existing objects first.
2. Reuse fixtures for setup and test data. Translate recorded interactions into object methods; never paste raw CLI output into the final spec. Keep scenario orchestration, fixture usage, Page Object calls, and assertions in the spec. Do not rebuild selectors or perform UI actions directly there.
3. Prefer Playwright auto-waiting and web-first assertions. Use a targeted URL or response wait only when it is necessary for the behavior; register any one-shot wait before the action. No arbitrary sleeps, forced clicks as a workaround, `test.only`, test order dependencies, or hardcoded secrets.
4. Run the project's targeted test command in the authorized environment, plus lint/typecheck where available. Do not introduce dependencies or modify CI solely to validate a sample. Record the initial validation results for the final report; proceed to the mandatory extraction and self-review steps before reporting completion.

### 4. Extract repeated controls before completion (mandatory)

- Throughout flow discovery, temporary validation, and test execution, identify repeated UI control types and interaction patterns in the exercised UI, Page Objects, Component classes, and specs. Do not require repetition across multiple pages or tests: repeated instances within one page, form, class, or scenario are sufficient.
- After the independent scenario passes, perform a mandatory component-extraction pass over the touched flow. If execution is blocked, still review available evidence for repetition but explicitly mark the result unverified. If repeated controls share interaction behavior, reuse an existing appropriate Component or extract one reusable Component class, then refactor the affected instances to use it before declaring the implementation complete. Do not defer extraction to another task merely because the test already passes.
- For example, multiple comboboxes on one page must share a suitable `ComboBox` component; multiple textboxes in one form must share a suitable `TextBox` component. Instantiate each with its own stable, scoped locator (such as its label within the form). Preserve business-specific Page Object methods, component boundaries, and the distinct identity of each control. Controls with different behavior must not be forced into an incompatible abstraction just because they have the same role or HTML tag.
- Do not duplicate an existing compatible component, make a class per field, or just hide raw selectors in generic helpers. Specs must continue to call Page Object methods and assert outcomes rather than interacting with components or selectors directly.
- Keep the refactor within the affected flow; do not redesign unrelated pages. Preserve assertions, test coverage, and observable behavior. Run the affected tests again after extraction, plus lint/typecheck where available. If execution is blocked, report the blocker and do not claim the refactor has been validated.

### 5. Self-review before reporting

- Confirm that repeated control behavior discovered during execution has been extracted into or consolidated in reusable, scoped Components, even if the repetition was confined to one page, form, class, or spec. Verify affected tests were rerun after any extraction.
- Check the diff for duplicate specs, components, Page Objects, and fixtures.
- Verify that selectors stay with the Page Object or scoped Component that owns them.
- Confirm that the final assertion proves the requested user-visible outcome. If the targeted run was blocked, report the reason and what remains unverified.

For a side-by-side-ready example scenario, see [the task-filter example](assets/task-filter-example.md). Its fictional UI is illustrative; verify the target application's names and behavior before reuse.
