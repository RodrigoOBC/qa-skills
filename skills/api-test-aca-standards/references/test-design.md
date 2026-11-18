# API test design

Derive coverage from requirements, API documentation, source and existing tests. Use risk-based selection rather than generating every permutation. Record gaps when evidence is missing.

| Category | Typical checks | Contract tag |
| --- | --- | --- |
| Confirmation | Expected successful status, business fields, documented response shape | Yes when contract is checked |
| Alternate | Valid optional fields, filters, empty results, alternative states | No by default |
| Negative | Missing/invalid values, invalid IDs, duplicates, documented errors | No by default |
| Authorization | Missing/invalid credentials, forbidden roles, cross-owner access | No by default |
| Stateful | Create/read/update/delete transitions, persistence, side effects | Only if intentionally validating a confirmation contract |

Consider equivalence partitioning, boundaries, null versus omitted versus empty, pagination, sorting, and documented idempotency. For unauthorized or rejected mutations, check relevant absence of side effects when observable. Use exact documented status/error codes; do not assume 400 vs 422 or 401 vs 403. Keep one primary behavior per test, with supporting assertions. Use explicit titles and tags. Avoid duplicate coverage of the same contract across all alternate scenarios.

For CRUD, seed prerequisites via fixtures, execute the operation through the client and verify persisted state through a follow-up client call when required. Do not make a suite dependent on execution order. Do not use production or unauthorized targets. Use bounded polling for eventual consistency; avoid arbitrary sleeps.

Prefer data-driven cases when inputs share identical intent and checks; use separate descriptive tests when behavior differs. Never generate live destructive cases or mass enumeration without explicit authorization.
