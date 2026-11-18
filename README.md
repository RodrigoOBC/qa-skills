# QA Skills

A collection of reusable agent skills for software testing and quality engineering.

## Available skills

| Skill | Purpose |
| --- | --- |
| [api-test-aca-standards](skills/api-test-aca-standards/SKILL.md) | Generate, refactor, and review Playwright API tests using TypeScript and API Client Architecture (ACA). |

## Installation

Once published to GitHub, replace `OWNER` with your account or organization:

```sh
npx skills add OWNER/qa-skills
npx skills add OWNER/qa-skills --skill api-test-aca-standards
```

From a local clone, run from this repository's root:

```sh
npx skills add . --skill api-test-aca-standards
```

## Usage

Ask your coding agent to generate API tests, migrate existing API tests, or review ACA compliance. For explicit activation, ask it to use `api-test-aca-standards`.

Example: “Use api-test-aca-standards to automate POST /users based on the supplied API contract.”

The skill does not install Playwright or AJV in target projects. It instructs the agent to inspect the target repository, reuse its implementation, and report missing prerequisites.

Each skill is self-contained. Supporting references and examples are loaded on demand. Example code is illustrative and must be adapted to the target API.


[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)