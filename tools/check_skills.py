"""Validate every skill in this repo.

A skill is a folder under skills/ containing a SKILL.md whose frontmatter
declares a name matching the folder and a non-trivial description.
Exits non-zero and prints every problem found.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"


def parse_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fields = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        if ":" in line:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return None


def main():
    problems = []
    skill_dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not skill_dirs:
        problems.append("no skills found under skills/")
    for skill in skill_dirs:
        skill_md = skill / "SKILL.md"
        if not skill_md.exists():
            problems.append(f"{skill.name}: missing SKILL.md")
            continue
        fields = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        if fields is None:
            problems.append(f"{skill.name}: SKILL.md has no frontmatter")
            continue
        if fields.get("name") != skill.name:
            problems.append(
                f"{skill.name}: frontmatter name {fields.get('name')!r} "
                "does not match folder name"
            )
        if len(fields.get("description", "")) < 20:
            problems.append(f"{skill.name}: description missing or too short")
    if problems:
        for problem in problems:
            print(f"FAIL {problem}")
        return 1
    print(f"OK {len(skill_dirs)} skills valid: "
          + ", ".join(p.name for p in skill_dirs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
