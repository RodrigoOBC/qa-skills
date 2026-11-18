# Payload builders

Use typed Test Data Builders to express intent and produce fresh request data. A builder should provide valid defaults, chainable overrides, and a `build()` method.

- `valid()` returns a new builder each time.
- Generate unique values for constrained fields (email, external identifiers) so parallel runs do not collide. Prefer the project's existing data factory; use synthetic data only.
- Return a fresh snapshot; shallow copies are sufficient only for flat payloads. Clone nested structures or construct them immutably.
- Use explicit domain methods such as `withName`, `withRole`, `withoutEmail`; distinguish omitted, null and empty values.
- For negative cases, use a separate invalid builder or a clearly typed invalid variant that permits exactly the targeted invalid property.
- Keep builders deterministic where possible and retain generated values for assertions. Avoid random inputs for boundaries where a fixed value is necessary.
- Do not perform HTTP, authentication, logging, assertions or cleanup.

```ts
export class UserBuilder {
  private readonly payload: CreateUserPayload = {
    name: 'Example User', email: `${randomUUID()}@example.test`, role: 'user',
  };
  static valid(): UserBuilder { return new UserBuilder(); }
  withName(name: string): this { this.payload.name = name; return this; }
  build(): CreateUserPayload { return { ...this.payload }; }
}
```

`readonly` prevents replacing the payload reference; it does not prevent modifying its fields. This controlled mutation is appropriate inside a builder.
