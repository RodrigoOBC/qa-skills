---
name: test-case-qa-design
description: Use to design or review step-by-step QA test cases (CTs) against requirements, with an action and an expected result per step. Use for Step / Expected result or Passo / Resultado esperado tables.
license: MIT
---

# Test Case QA Design

Write cases a tester can follow from a known starting state to a verifiable business outcome. Match the requester's language, terminology, and project conventions.

## 1. Identify the task

- **Design:** Derive representative test cases from a story, ticket, or requirements.
- **Review:** Compare existing cases with the requirements. Return findings only unless a rewrite is requested.

Use `gherkin-qa-design` when the requested output is declarative Given/When/Then. For step-based cases, follow the requested testing perspective in either mode. If unspecified, ask “Manual testing, automation, or both?” only if it materially changes the deliverable. Otherwise keep the steps tool-neutral.

## 2. Identify what to test

Identify the actor, objective, starting state, decisions, and observable effects. Preserve criterion IDs or assign short labels tied to source excerpts.

- **Explicit rules:** Cite the stated conditions and outcomes. Use supplied screens or flows for navigation and control names.
- **Logical deductions:** Cite the premises and briefly explain why the result necessarily follows.
- **Open questions:** If a result is missing, disputed, or has plausible alternatives, ask what should happen. Keep the affected check pending and continue with supported cases.

Select cases that can reveal distinct failures. For boundaries, interacting rules, state changes, or exceptions, consult the [coverage guide](references/coverage.md). Check that each in-scope criterion has a case or a reported gap.

## 3. Deliver the cases or findings

**Design:** Give each case an ID, a scenario title, and source criteria. Include necessary preconditions and test data. Default to a two-column Markdown table, **Step | Expected result** (**Passo | Resultado esperado** in Portuguese).

- Number the steps in the first column. Put one action per row, using concrete interactions such as opening a screen, selecting an item, or clicking a documented button.
- Pair each action with its immediate observable effect. Describe what confirms success or rejection instead of saying “works correctly.” Use exact messages only when specified.
- Walk through the rows in order. Each result must leave the tester able to perform the next action. End at the business outcome. Give alternative paths their own cases with independent starting states.

Use the [case template](assets/test-case-template.md) for structured output. See the [food ordering example](assets/food-order-example.md) for UI steps, a rejected submission, or a step-specific review.

**Review:** Use the [review checks and findings template](references/review.md). Cite the criterion, case, and affected step for gaps, duplicates, unsupported expectations, unclear results, or broken sequences.

## 4. Apply the requested perspective

- **Manual:** Include the data, setup, and visible evidence a tester needs to execute each case. Include cleanup when a case changes shared state.
- **Automation:** Identify the suitable test layer, setup and data needs, and observable assertions by step. Keep implementation details outside the table.
- **Both:** Share one table per case and separate the execution notes by perspective.

In Review, attach execution concerns to the relevant findings. Generate test code only when explicitly requested. For Playwright API implementation, use `api-test-aca-standards`.
