# Anti-patterns and remediation

| Anti-pattern | Preferred approach |
| --- | --- |
| `request.post()` inside a spec | Domain API client |
| Inline complex bodies | Typed builder |
| Login and token extraction in every spec | Authentication fixture + client |
| Repeated response checks | Domain assertion |
| Multiple clients for the same domain | Extend canonical client |
| Duplicate schema for the same response | Reuse canonical schema |
| Contract tags on all tests | Tag only actual contract confirmation cases |
| Hardcoded token/base URL | Approved configuration and secret source |
| Unawaited response parsing/assertions | Await async boundary |
| Global mutable test data / order dependencies | Isolated fixtures and builders |
| Catch-and-log failures | Fail with actionable diagnostics |
| Fixed sleeps and blanket retries | Bounded condition-based polling where justified |
| `test.only` or unmotivated `test.skip` | Remove focus; document legitimate skips |
| `any`, broad type casts, giant functions | Explicit types and focused methods |
| Private used instead of immutability | `private readonly` when both apply |
| Strict schema guessed from one response | Authoritative contract |
| Builder returns shared mutable payload | Fresh independent snapshots |

For code review, report findings by severity with file/line, impact and minimal fix. Distinguish defects from optional improvements. Prioritize false positives, invalid contracts, broken isolation, leaked credentials and missing assertions. Do not report stylistic deviations as blockers unless they violate an explicit project rule.
