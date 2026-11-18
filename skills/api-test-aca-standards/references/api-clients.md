# API clients

Create or extend one client per API domain. Search for the endpoint path and client names before adding a class.

- Accept an injected `APIRequestContext`; do not create a context per method.
- Encapsulate paths, HTTP verbs, query parameters, headers and request serialization. Use the configured baseURL. Encode dynamic path segments where appropriate.
- Return `Promise<APIResponse>` without automatically asserting success or parsing JSON. Negative scenarios must be able to inspect 4xx/5xx responses. Avoid `failOnStatusCode: true` for tested requests.
- Obtain authentication via fixture-configured contexts or injected credentials when the API requires request-level authentication. Never acquire secrets in specs.
- Type request bodies and query parameters. For intentionally invalid bodies, use a narrowly named negative-case method or an explicit boundary type; do not weaken all valid payload types or use blanket `any`.
- Do not retry mutating operations by default; a repeated POST may create duplicate resources. Report unexpected transport errors rather than swallowing them.
- Make methods small and named for intent: `create`, `getById`, `list`, `update`, `delete`.

```ts
export class UserClient {
  constructor(protected readonly request: APIRequestContext) {}
  create(payload: CreateUserPayload): Promise<APIResponse> {
    return this.request.post('/users', { data: payload });
  }
  getById(id: string): Promise<APIResponse> {
    return this.request.get(`/users/${encodeURIComponent(id)}`);
  }
}
```

Do not add business assertions, fixture lifecycle management, or arbitrary sleeps inside transport methods. Prefer explicit request options over generic `sendAnything` APIs.
