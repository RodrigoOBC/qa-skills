import { test as base } from '@playwright/test';

export const test = base.extend<{ isolatedTasks: { pendingTitle: string; doneTitle: string } }>({
  isolatedTasks: async ({ page }, use) => {
    const pendingTitle = 'Pending example';
    const doneTitle = 'Completed example';
    await page.route('http://127.0.0.1:4173/tasks', route => route.fulfill({
      contentType: 'text/html',
      body: `<!doctype html>
        <section aria-label="Task filters">
          <label for="status">Status</label>
          <select id="status"><option value="all">All</option><option value="pending">Pending</option></select>
          <button onclick="document.querySelector('#done').hidden = document.querySelector('#status').value === 'pending'">Apply filters</button>
        </section>
        <ul aria-label="Tasks"><li>${pendingTitle}</li><li id="done">${doneTitle}</li></ul>`,
    }));
    await use({ pendingTitle, doneTitle });
  },
});
