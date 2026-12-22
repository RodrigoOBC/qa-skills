# Skill quality checks

These checks do not invoke an AI agent or require any API keys. The examples intentionally use a synthetic service on the loopback interface. Do not supply real credentials.

## Structure and security

From the repository root, with Python 3.12:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install 'git+https://github.com/agentskills/agentskills.git@83021e2be457a9b6679148719c1f6074f0ad975e#subdirectory=skills-ref' cisco-ai-skill-scanner==2.3.4
python validation/validate_skills.py
skill-scanner scan-all skills --recursive --fail-on-severity high --format markdown --detailed
```

## Example smoke tests

With Node.js 24 and pnpm 11.25.0:

```sh
cd validation/examples
pnpm install --frozen-lockfile
python prepare.py
pnpm typecheck
pnpm exec playwright install chromium
pnpm test
```

For a local environment with an already installed compatible Chromium, set `CHROMIUM_EXECUTABLE_PATH` instead of downloading the browser. CI uses the Playwright-managed browser.

The extractor materializes the source snippets into the ignored `generated/` directory. The test harness provides a local mock for the contract described in each example, rather than duplicating the documented implementation.

A failing scan should be reviewed before changing the skills or suppressing a finding. A passing workflow checks selected deterministic properties only; it does not prove that an agent will always follow instructions or that a skill is safe.
