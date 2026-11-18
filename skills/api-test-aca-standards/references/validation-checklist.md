# Definition of done

Before completion, verify applicable items and report failures or blockers.

- [ ] Existing CONTEXT.md and project conventions were read before edits.
- [ ] Existing clients, builders, fixtures, assertions, schemas and specs were searched and reused where appropriate.
- [ ] Specs only orchestrate scenarios; all endpoint calls go through clients.
- [ ] Payloads use typed builders; no shared mutable data or duplicated bodies.
- [ ] Fixtures own authentication, prerequisite setup and resource cleanup.
- [ ] Mutations are isolated, registered for cleanup and safe for retries and parallel runs.
- [ ] Reusable validations are encapsulated; async operations are awaited.
- [ ] Status and business outcomes are verified; confirmation contracts are checked using canonical schemas where available.
- [ ] Only actual contract tests carry the contract tag; alternate flows have targeted assertions.
- [ ] Schema rules reflect authoritative contracts; no silent weakening or mutation of response data.
- [ ] No hardcoded credentials/base URLs, secret logs, test.only, hidden failures or unnecessary sleeps.
- [ ] Code is typed, cohesive, readable and follows existing conventions and SOLID.
- [ ] Relevant typecheck/lint/targeted tests run with pnpm when possible.
- [ ] CONTEXT.md updated with durable information (or reason not updated documented).
- [ ] Final report separates passed, failed, not run, and blocked checks and identifies remaining gaps.

Review-only tasks do not modify files, execute unsafe mutations or update CONTEXT.md unless requested. Mark irrelevant checklist items N/A rather than claiming they passed.
