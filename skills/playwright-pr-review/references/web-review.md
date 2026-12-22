# Web review

For POM or CPOM projects, check that specs express the flow and observable assertions, Page Objects own screen actions and selectors, and scoped Components own reusable UI regions if the project uses CPOM. Keep authentication and reusable data in fixtures. Do not introduce a component layer into a POM-only project.

- Prefer role/name, label or stable test ID locators; check the scope and uniqueness. Flag fragile selectors only when they can mis-target or break in a relevant state.
- Use web-first assertions and meaningful end states. Check that locators are not duplicated in specs and that components do not reach into unrelated pages.
- Verify that waits represent the actual readiness condition. Check meaningful error, empty, loading, navigation or interaction states when covered by the change.
- Review browser contexts, storage state, fixture lifetime, test IDs, test discovery, snapshots and visual baselines for unintended changes. Do not accept a new baseline without evidence of an intended UI change.
