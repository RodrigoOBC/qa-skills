import { defineConfig } from '@playwright/test';

process.env.API_TEST_TOKEN = 'example-only';
export default defineConfig({
  testDir: './generated',
  workers: 1,
  retries: 0,
  forbidOnly: true,
  use: {
    baseURL: 'http://127.0.0.1:4173',
    browserName: 'chromium',
    launchOptions: process.env.CHROMIUM_EXECUTABLE_PATH
      ? { executablePath: process.env.CHROMIUM_EXECUTABLE_PATH }
      : {},
  },
  webServer: {
    command: 'node mock-api.mjs',
    url: 'http://127.0.0.1:4173/health',
    reuseExistingServer: false,
    timeout: 15000,
  },
});
