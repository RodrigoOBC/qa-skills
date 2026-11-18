# Integrated example: Users API

Illustrative end-to-end architecture for a hypothetical API: POST /users returns 201 with id, name, email, role; DELETE /users/:id returns 204 or 404. POST /users with an empty name returns 400 and creates no resource. The target project must supply an authorized test environment and real contract. This example assumes Playwright, TypeScript, AJV 8 and ajv-formats are installed and a bearer token is provided via environment. Adapt to the existing project; do not copy its assumed status codes or authentication blindly.

## `clients/UserClient.ts`

```ts
import type { APIRequestContext, APIResponse } from '@playwright/test';

export interface CreateUserPayload {
  name: string;
  email: string;
  role: 'user' | 'admin';
}

export class UserClient {
  constructor(private readonly request: APIRequestContext) {}

  create(payload: CreateUserPayload): Promise<APIResponse> {
    return this.request.post('/users', { data: payload });
  }

  getById(id: string): Promise<APIResponse> {
    return this.request.get(`/users/${encodeURIComponent(id)}`);
  }

  delete(id: string): Promise<APIResponse> {
    return this.request.delete(`/users/${encodeURIComponent(id)}`);
  }
}
```

## `builders/UserBuilder.ts`

```ts
import { randomUUID } from 'node:crypto';
import type { CreateUserPayload } from '../clients/UserClient';

export class UserBuilder {
  private readonly payload: CreateUserPayload = {
    name: 'Example User',
    email: `${randomUUID()}@example.test`,
    role: 'user',
  };

  static valid(): UserBuilder { return new UserBuilder(); }
  withName(name: string): this { this.payload.name = name; return this; }
  withEmail(email: string): this { this.payload.email = email; return this; }
  withRole(role: CreateUserPayload['role']): this {
    this.payload.role = role; return this;
  }
  build(): CreateUserPayload { return { ...this.payload }; }
}
```

## `schemas/UserSchemas/CreateUserSchema.ts`

```ts
export const CreateUserSchema = {
  type: 'object',
  required: ['id', 'name', 'email', 'role'],
  properties: {
    id: { type: 'string', format: 'uuid' },
    name: { type: 'string' },
    email: { type: 'string', format: 'email' },
    role: { enum: ['user', 'admin'] },
  },
  additionalProperties: false,
} as const;
```

## `helpers/schemaValidator.ts`

```ts
import Ajv, { type AnySchema } from 'ajv';
import addFormats from 'ajv-formats';
const ajv = new Ajv({ allErrors: true, strict: true });
addFormats(ajv);

export function validateSchema(schema: AnySchema, body: unknown): string[] {
  const validate = ajv.compile(schema);
  if (validate(body)) return [];
  return (validate.errors ?? []).map(error =>
    `${error.instancePath || '/'}: ${error.keyword} (${error.message ?? 'invalid'})`,
  );
}
```

## `assertions/UserAssertions.ts`

```ts
import { expect, type APIResponse } from '@playwright/test';
import type { AnySchema } from 'ajv';
import { validateSchema } from '../helpers/schemaValidator';

export class UserAssertions {
  private constructor(
    private readonly response: APIResponse,
    private readonly body: unknown,
  ) {}

  static async from(response: APIResponse): Promise<UserAssertions> {
    return new UserAssertions(response, await response.json());
  }

  static status(response: APIResponse, expected: number): void {
    expect(response.status()).toBe(expected);
  }

  shouldBeCreated(): this {
    UserAssertions.status(this.response, 201); return this;
  }

  shouldHaveName(name: string): this {
    expect(this.body).toHaveProperty('name', name); return this;
  }

  shouldHaveEmail(email: string): this {
    expect(this.body).toHaveProperty('email', email); return this;
  }

  shouldMatchSchema(schema: AnySchema): this {
    const errors = validateSchema(schema, this.body);
    expect(errors, `Contract violations: ${errors.join('; ')}`).toEqual([]);
    return this;
  }
}
```

## `fixtures/apiFixtures.ts`

```ts
import { test as base, expect, type APIResponse } from '@playwright/test';
import { UserClient, type CreateUserPayload } from '../clients/UserClient';

// Test-specific wrapper registers created IDs before assertions run.
class TrackedUserClient extends UserClient {
  constructor(
    request: ConstructorParameters<typeof UserClient>[0],
    private readonly createdIds: Set<string>,
  ) { super(request); }

  override async create(payload: CreateUserPayload): Promise<APIResponse> {
    const response = await super.create(payload);
    if (response.ok()) {
      const body: unknown = await response.json();
      if (typeof body !== 'object' || body === null ||
          !('id' in body) || typeof body.id !== 'string' || !body.id) {
        throw new Error('Successful create returned no usable ID; cleanup may require intervention');
      }
      this.createdIds.add(body.id);
    }
    return response;
  }
}

export const test = base.extend<{ userClient: UserClient }>({
  userClient: async ({ playwright, baseURL }, use) => {
    const token = process.env.API_TEST_TOKEN;
    if (!baseURL || !token) throw new Error('Missing test baseURL or API_TEST_TOKEN');
    const request = await playwright.request.newContext({
      baseURL,
      extraHTTPHeaders: { Authorization: `Bearer ${token}` },
    });
    const ids = new Set<string>();
    const client = new TrackedUserClient(request, ids);
    try {
      await use(client);
    } finally {
      const failures: string[] = [];
      try {
        for (const id of [...ids].reverse()) {
          try {
            const response = await client.delete(id);
            if (![204, 404].includes(response.status())) {
              failures.push(`User cleanup returned HTTP ${response.status()}`);
            }
          } catch {
            failures.push('User cleanup request failed');
          }
        }
      } finally {
        await request.dispose();
      }
      expect(failures, 'Fixture cleanup failures').toEqual([]);
    }
  },
});
```

The wrapper is fixture-local and does not introduce a competing domain client. Prefer an existing resource tracker if present. This example assumes rejected creates do not persist data and successful creates return IDs; if the real service violates those assumptions, use an authorized reconciliation mechanism based on unique test identities. Do not hide that cleanup gap. Use the target project's test environment allowlist before execution.

## `tests/users/create-user.spec.ts`

```ts
import { test } from '../../fixtures/apiFixtures';
import { UserBuilder } from '../../builders/UserBuilder';
import { UserAssertions } from '../../assertions/UserAssertions';
import { CreateUserSchema } from '../../schemas/UserSchemas/CreateUserSchema';

test('Administrator creates a user', { tag: '@contract' }, async ({ userClient }) => {
  const user = UserBuilder.valid().withName('Example User').build();
  const response = await userClient.create(user);
  (await UserAssertions.from(response))
    .shouldBeCreated()
    .shouldHaveName(user.name)
    .shouldHaveEmail(user.email)
    .shouldMatchSchema(CreateUserSchema);
});

test('Rejects an empty user name', async ({ userClient }) => {
  const user = UserBuilder.valid().withName('').build();
  const response = await userClient.create(user);
  UserAssertions.status(response, 400);
});
```

The alternate test intentionally does not carry the contract tag or perform schema validation. Add documented error-code and no-side-effect assertions where the API exposes them. For additional CRUD examples, use independent setup fixtures and domain clients, not interdependent tests.

## Execution

```sh
pnpm exec playwright test tests/api/tests/users/create-user.spec.ts
pnpm exec playwright test --grep @contract
```

These are illustrative files, not an executable project. Adapt imports, configuration, dependencies and contracts to the actual repository, then run the project's checks.
