# QA Skills

[![Skill validation](https://github.com/RodrigoOBC/qa-skills/actions/workflows/validate-skills.yml/badge.svg?branch=main)](https://github.com/RodrigoOBC/qa-skills/actions/workflows/validate-skills.yml)
[![Skill security scan](https://github.com/RodrigoOBC/qa-skills/actions/workflows/scan-skills.yml/badge.svg?branch=main)](https://github.com/RodrigoOBC/qa-skills/actions/workflows/scan-skills.yml)

A collection of reusable agent skills for software testing and quality engineering.

## Available skills

| Skill | Purpose |
| --- | --- |
| [api-test-aca-standards](skills/api-test-aca-standards/SKILL.md) | Generate, refactor, and review Playwright API tests using TypeScript and API Client Architecture (ACA). |
| [gherkin-qa-design](skills/gherkin-qa-design/SKILL.md) | Design declarative Gherkin from business requirements or review existing scenarios for gaps, duplicates, unsupported expectations, and unclear wording. |
| [test-case-qa-design](skills/test-case-qa-design/SKILL.md) | Design or review step-by-step test cases with an observable expected result for each action. |
| [playwright-pom-standards](skills/playwright-pom-standards/SKILL.md) | Generate or review Playwright TypeScript UI tests with page-owned locators and workflows (POM). |
| [playwright-cpom-standards](skills/playwright-cpom-standards/SKILL.md) | Generate or review Playwright TypeScript UI tests with reusable, scoped UI components composed by Page Objects (CPOM). |
| [playwright-pr-review](skills/playwright-pr-review/SKILL.md) | Review Playwright API and UI test changes for coverage, correctness, reliability, architecture, and CI risks. |

## Installation

```sh
npx skills add RodrigoOBC/qa-skills
npx skills add RodrigoOBC/qa-skills --skill api-test-aca-standards
npx skills add RodrigoOBC/qa-skills --skill gherkin-qa-design
npx skills add RodrigoOBC/qa-skills --skill test-case-qa-design
npx skills add RodrigoOBC/qa-skills --skill playwright-pom-standards
npx skills add RodrigoOBC/qa-skills --skill playwright-cpom-standards
npx skills add RodrigoOBC/qa-skills --skill playwright-pr-review
```

From a local clone, run from this repository's root:

```sh
npx skills add . --skill api-test-aca-standards
npx skills add . --skill gherkin-qa-design
npx skills add . --skill test-case-qa-design
npx skills add . --skill playwright-pom-standards
npx skills add . --skill playwright-cpom-standards
npx skills add . --skill playwright-pr-review
```

## Usage

### API Test ACA Standards

Ask your coding agent to generate API tests, migrate existing API tests, or review ACA compliance. For explicit activation, ask it to use `api-test-aca-standards`.

Example: “Use api-test-aca-standards to automate POST /users based on the supplied API contract.”

The skill does not install Playwright or AJV in target projects. It instructs the agent to inspect the target repository, reuse its implementation, and report missing prerequisites.

### Gherkin QA Design

- **Design:** “Use gherkin-qa-design to derive examples from this ticket. Link each scenario to its rules and flag open questions.”
- **Review:** “Use gherkin-qa-design to check these scenarios against the acceptance criteria. Report findings only.”

For either mode, specify manual testing, automation, or both if you need execution guidance. See the [coupon example](skills/gherkin-qa-design/assets/coupon-example.md) for both modes.

### Test Case QA Design

Use this skill for an execution sequence in a **Step | Expected result** table. Use `gherkin-qa-design` for declarative Given/When/Then examples.

- **Design:** “Use test-case-qa-design to write test cases for this ticket. Include preconditions, test data, and the expected result of each step.”
- **Review:** “Use test-case-qa-design to check these cases against the acceptance criteria. Cite the case and step for each finding.”

See the [food ordering example](skills/test-case-qa-design/assets/food-order-example.md) for a successful order, a rejected submission, and a review.

### Playwright UI: POM or CPOM

- **POM:** start here when locators and interactions naturally belong to one page. Example: “Use playwright-pom-standards to automate this recorded task-filter flow.”
- **CPOM:** use it when cohesive widgets are reused or need their own interaction boundary. Example: “Use playwright-cpom-standards to automate this recorded flow and reuse the existing filter panel component.”

Use one architecture per change, following the target suite. Both skills separate flow validation from maintainable implementation and keep assertions in specs. Compare the same scenario in [POM](skills/playwright-pom-standards/assets/task-filter-example.md) and [CPOM](skills/playwright-cpom-standards/assets/task-filter-example.md).

### Playwright PR Review

Use this skill to review test automation changes before merging. It supports API (ACA), Web (POM or CPOM), and mixed Playwright suites. It reports actionable findings with severity, evidence, file locations and verification limits; it does not change code or publish comments by default.

- **Review:** “Use playwright-pr-review to review this PR for false positives, lost coverage and flaky tests. Report findings only.”
- **Description:** “Use playwright-pr-review to review this branch against main and generate a PR description.”

## Supporting material

Each skill is self-contained. Supporting references and examples are loaded on demand. Adapt examples to the target project's requirements and conventions.

## Quality checks

GitHub Actions runs on pull requests into main and pushes to main (plus CI development branches). The checks require no AI provider credentials or token budget.

- **Structure:** the [Agent Skills reference validator](https://github.com/agentskills/agentskills/tree/main/skills-ref) checks skill metadata; a local script checks relative Markdown links.
- **Examples:** extract the actual TypeScript snippets from the published ACA, POM and CPOM examples, type-check them and run smoke tests against a synthetic local API/UI. The mock is not a real application or an agent behavior evaluation.
- **Security:** [Cisco Skill Scanner](https://github.com/cisco-ai-defense/skill-scanner) scans skill packages locally, with no LLM or cloud analyzers. High and critical findings fail the check; lower-severity findings are visible in the workflow log. Static findings need review, and a passing scan is not a security certification.

See [validation instructions](validation/README.md) for local execution.

## Security

Please review the [Security Policy](SECURITY.md) before reporting a vulnerability.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
