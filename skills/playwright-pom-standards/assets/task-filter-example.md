# Task filter example (POM)

Fixture contract: `isolatedTasks` provisions an isolated board accessible at `/tasks` for this test, seeds one pending task and one completed task with distinct names, returns their names as `pendingTitle` and `doneTitle`, and cleans up the board. The custom fixture module is project-specific; the example assumes Playwright's `baseURL` is configured. The list exposes one list item per task title.

The page owns both the filter controls and the list; there is no component class. The spec does not need to know how the controls are implemented.

```ts
// pages/tasks.page.ts
import type { Locator, Page } from '@playwright/test';

export class TasksPage {
  private readonly status: Locator;
  private readonly applyButton: Locator;
  readonly visibleTasks: Locator;

  constructor(private readonly page: Page) {
    const filters = page.getByRole('region', { name: 'Task filters' });
    this.status = filters.getByLabel('Status');
    this.applyButton = filters.getByRole('button', { name: 'Apply filters' });
    this.visibleTasks = page.getByRole('list', { name: 'Tasks' }).getByRole('listitem');
  }

  async open(): Promise<void> {
    await this.page.goto('/tasks');
  }

  async filterByStatus(status: 'pending' | 'done'): Promise<void> {
    await this.status.selectOption(status);
    await this.applyButton.click();
  }
}
```

```ts
// tasks.spec.ts
import { expect } from '@playwright/test';
import { test } from './fixtures';
import { TasksPage } from './pages/tasks.page';

test('shows only pending tasks after filtering by status', async ({ page, isolatedTasks }) => {
  const tasks = new TasksPage(page);
  await tasks.open();
  await expect(tasks.visibleTasks).toHaveText([isolatedTasks.pendingTitle, isolatedTasks.doneTitle]);
  await tasks.filterByStatus('pending');
  await expect(tasks.visibleTasks).toHaveText([isolatedTasks.pendingTitle]);
});
```

The fixture supplies the initial order for this illustrative case. If the order is not part of the real contract, assert that both initial titles are present without requiring order.
