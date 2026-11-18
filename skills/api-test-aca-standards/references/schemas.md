# JSON Schema and contract validation

Use JSON Schema with AJV when consistent with the repository. Inspect its installed AJV version and schema dialect (draft-07, 2019-09, 2020-12) before selecting an implementation.

- Confirmation scenarios verify the documented successful response contract. Tag those tests `@contract`. Alternate/negative scenarios focus on behavior and do not require schema validation unless explicitly requested.
- Maintain one canonical definition per endpoint and response shape. Reuse shared definitions with `$ref` where useful; distinct statuses or representations may require separate schemas.
- Base schemas on OpenAPI, documented contracts or authoritative DTOs, not one observed sample. Do not invent mandatory fields or silently loosen failing schemas.
- Specify `type`, `properties`, `required`, array `items`, enum, nullability and formats according to the contract. Use `additionalProperties: false` only when the contract prohibits extra fields. Use `ajv-formats` when required and supported by the project.
- For arrays, distinguish item validation from collection-level constraints. For optional fields, distinguish omission from a value of null. Use the configured dialect's nullability rules.
- Keep validation non-mutating: avoid coercion, default insertion and removal of additional properties. Compile and reuse validators per stable schema object where appropriate.
- Use `shouldMatchSchema(schema)` in domain assertions; report AJV paths and keywords on failure, without dumping sensitive payloads.
- For 204/no-body contracts, validate status and absence of body instead of applying a JSON object schema.
- Do not silently install or replace validation packages. Report missing dependencies or follow authorized project dependency workflows.

Example (draft-07, illustrative):

```ts
export const CreateUserSchema = {
  type: 'object',
  properties: { id: { type: 'string', format: 'uuid' }, name: { type: 'string' } },
  required: ['id', 'name'],
  additionalProperties: false,
} as const;
```

Schema validation does not replace assertions for persistence, authorization, identity, side effects or business-specific values.
