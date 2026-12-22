"""Extract the published TypeScript snippets; keep only the mock support here."""
import re
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1] / "skills"
OUTPUT = HERE / "generated"


def extract(path, destination, pattern, expected_count):
    data = path.read_text(encoding="utf-8")
    files = re.findall(pattern, data, re.MULTILINE)
    if len(files) != expected_count:
        raise ValueError(f"{path}: expected {expected_count} snippets, found {len(files)}")
    for filename, code in files:
        target = (destination / filename).resolve()
        if not target.is_relative_to(destination.resolve()) or target.suffix != ".ts":
            raise ValueError(f"Invalid example path {filename}")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(code + "\n", encoding="utf-8")


def main():
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir()
    for architecture in ("pom", "cpom"):
        assets = SKILLS / f"playwright-{architecture}-standards" / "assets"
        destination = OUTPUT / architecture
        extract(assets / "task-filter-example.md", destination,
                r"^```ts\n// ([^\n]+\.ts)\n([\s\S]*?)^```$", 2)
        extract(assets / "settings-example.md", destination,
                r"^```ts\n// ([^\n]+\.ts)\n([\s\S]*?)^```$", 1)
        shutil.copyfile(HERE / "fixtures.ts", destination / "fixtures.ts")
    extract(SKILLS / "api-test-aca-standards/assets/example-implementation.md",
            OUTPUT / "aca", r"^## `([^\n]+\.ts)`\n\n```ts\n([\s\S]*?)^```$", 7)


if __name__ == "__main__":
    main()
