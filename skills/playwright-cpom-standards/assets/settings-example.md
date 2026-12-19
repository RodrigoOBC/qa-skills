# Centralized settings example

Use this example only when `config/settings.ts` is at the project root's `config/` directory and the project uses ESM and already uses `dotenv`. Otherwise keep the existing env loading mechanism and adapt the file path to the repository. In CI, prefer injected variables. The env file, if used, should be ignored; do not open or print it during agent work.

```ts
// config/settings.ts
import dotenv from 'dotenv';
import { fileURLToPath } from 'node:url';

dotenv.config({
  path: fileURLToPath(new URL('../.env', import.meta.url)),
  override: false,
});

function requireEnv(name: string): string {
  const value = process.env[name];
  if (!value?.trim()) throw new Error(`Missing required environment variable: ${name}`);
  return value;
}

class Settings {
  get BASEURL(): string {
    return requireEnv('BASEURL');
  }

  get EMAIL_USER(): string {
    return requireEnv('EMAIL_USER');
  }

  get PASSWORD_USER(): string {
    return requireEnv('PASSWORD_USER');
  }
}

export const settings = new Settings();
```

Use `settings.BASEURL` in Playwright config as `use.baseURL`. Read `settings.EMAIL_USER` and `settings.PASSWORD_USER` in an authentication fixture only when needed; the getters keep tests without login from requiring login credentials. Rename the sample keys to match the repository. Include only keys the suite actually uses, and never dump the settings object or use real credentials in examples.
