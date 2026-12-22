---
name: gherkin-qa-design
description: Use to design declarative Gherkin examples of expected business behavior from requirements, or to review existing scenarios against business rules and acceptance criteria.
license: MIT
---

# Gherkin QA Design

Start with the business decision: what changes the outcome for whom? A criterion may describe several behaviors, and one example may depend on several criteria.

## 1. Identify the task

- **Design:** Given a story, ticket, or requirements, derive representative scenarios.
- **Review:** Given requirements and existing scenarios, assess coverage and wording. Return findings only unless the requester explicitly asks for a rewrite.

Ask for missing source material if it prevents the requested comparison. Treat the suite as evidence of what is tested, not as authority for expected behavior.

Use the requested **testing perspective** in either mode. If unspecified, ask “Manual testing, automation, or both?” only when the answer materially changes the deliverable, such as an execution plan. Otherwise proceed with tool-neutral examples or findings and leave the choice open.

## 2. Establish the rules

Identify the actors, starting state, event, and observable effects. Preserve criterion IDs or assign short labels tied to quoted source passages. Distinguish:

- **Explicit rule:** Cite what the source states, including conditions and exceptions.
- **Logical deduction:** Cite the premises and briefly explain why the outcome necessarily follows. It can support a scenario.
- **Open question:** If sources conflict or multiple outcomes fit, cite the affected rule and ask which behavior applies. Leave that expectation out of scenarios and continue with supported behavior.

Vary the facts that affect the decision. Keep a case if it could expose a failure the others would miss. For ranges, combinations, state changes, or exceptions, use the [coverage guide](references/coverage.md). Include a variant map only when it clarifies a coverage decision.

## 3. Deliver in the requested mode

Match the requester's language and project conventions. Default to readable Markdown. Use domain terms and name the actors when more than one is involved. Keep UI instructions outside Gherkin unless the interaction itself is required behavior.

**Design:** Write one behavior per scenario: **Given** the relevant state, **When** an actor acts or an event occurs, **Then** an observable result follows. Link each scenario to its rules and explain any deduction. Check that every in-scope criterion has coverage or a stated gap. Include unresolved questions. Use the [design template](assets/design-template.md) for structured specifications.

**Review:** Follow the [review checks and findings template](references/review.md). Check every criterion against the suite and every expectation against the source. Cite the affected criterion and scenario for each gap, duplicate, unsupported expectation, or unclear phrase.

For a worked example of a calculated outcome, an unresolved boundary, or a missing criterion, see the [coupon example](assets/coupon-example.md).

## 4. Apply the chosen perspective

When a perspective is specified, attach notes to the relevant scenarios in Design or findings in Review. Distinguish execution needs from missing business rules.

- **Manual:** Supply useful test data, preconditions, and what the tester can observe when needed for execution.
- **Automation:** Identify a suitable test layer, data and setup needs, and observable assertions without assuming a framework.
- **Both:** Share one set of behaviors and distinguish the execution notes for each perspective.

Generate executable `.feature` files or test code only on explicit request. For Playwright API test implementation, use `api-test-aca-standards`.
