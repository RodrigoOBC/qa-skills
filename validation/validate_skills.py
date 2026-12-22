"""Validate published skills and their Markdown links without running them."""
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def main():
    errors = []
    skills = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not skills:
        raise SystemExit("No skill directories found")
    for skill in skills:
        if subprocess.run(["skills-ref", "validate", str(skill)]).returncode:
            errors.append(f"{skill.name}: invalid skill")
    # Check actual inline links, not illustrative paths in fenced code.
    markdown = [ROOT / "README.md", *SKILLS.rglob("*.md")]
    for document in markdown:
        fenced = None
        for number, line in enumerate(document.read_text(encoding="utf-8").splitlines(), 1):
            fence = re.match(r"^\s*(`{3,}|~{3,})", line)
            if fence:
                mark = fence.group(1)
                if fenced is None:
                    fenced = mark
                elif mark[0] == fenced[0] and len(mark) >= len(fenced):
                    fenced = None
                continue
            if fenced:
                continue
            for match in re.finditer(r"\]\(([^\s)]+)\)", line):
                link = urlsplit(match.group(1))
                if link.scheme or link.netloc or not link.path:
                    continue
                target = (document.parent / unquote(link.path)).resolve()
                if not target.is_relative_to(ROOT) or not target.exists():
                    errors.append(f"{document.relative_to(ROOT)}:{number}: invalid link {link.path}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(skills)} skills and {len(markdown)} Markdown files.")


if __name__ == "__main__":
    main()
