# Domain assertions

Own status, headers, business fields and contract checks in domain assertion classes. Reuse existing assertion entry points before introducing new ones.

- Prefer expressive methods (`shouldBeCreated`, `shouldHaveName`, `shouldHaveErrorCode`) that reflect business intent.
- Parse JSON once for fluent assertions, or parse lazily where appropriate. Await asynchronous factories and assertions. Synchronous chain methods return `this`; do not chain unresolved promises.
- For empty responses (204), redirects, binary payloads or plain text, use status/header/body-specific assertions instead of assuming JSON.
- Check status explicitly; JSON validity does not imply HTTP success.
- Assert expected values from requirements and inputs, never compare response data to itself.
- Use strict equality for exact values and appropriate order-independent assertions when order is unspecified. Validate collections and persistence when required.
- Error messages should identify endpoint/field/status without exposing tokens or personal data.
- Use polling only for documented eventual consistency, with an explicit bound and client calls in the orchestration layer.

```ts
const checks = await UserAssertions.from(response);
checks.shouldBeCreated().shouldHaveName(expectedName).shouldMatchSchema(CreateUserSchema);
```

A status-only assertion must be available for bodyless responses. Avoid `try/catch` that converts failed assertions into logs. Do not hide HTTP calls in assertions.
