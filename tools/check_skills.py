"""Validate every skill in this repo.

A skill is a folder under skills/ containing a SKILL.md whose frontmatter
declares a name matching the folder and a usable description: 20-280
characters, no placeholder text, not ALL CAPS, and saying when to use the
skill (a "when" trigger, e.g. "Use when ...") so a model picking skills
can tell whether this one applies.

Every relative markdown link in the repo's markdown files (SKILL.md
files, templates, README, docs, CHANGELOG) must point at a file or
directory that exists. External links (http/https/mailto/any scheme),
protocol-relative links, and pure #anchors are ignored; a #fragment on
a relative target is stripped before checking. Links inside fenced
code blocks or inline code spans are examples, not links, and are
skipped.

Exits non-zero and prints every problem found, one FAIL line each.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

MIN_DESCRIPTION = 20
MAX_DESCRIPTION = 280

# Placeholder markers that mean a description was never really written.
PLACEHOLDER_RE = re.compile(
    r"\b(TODO|TBD|FIXME|XXX|placeholder|lorem ipsum)\b"
    r"|description (goes )?here|<[^>]+>",
    re.IGNORECASE,
)
# A description must say when the skill applies.
TRIGGER_RE = re.compile(r"\bwhen(ever)?\b", re.IGNORECASE)

# Inline link/image: [text](target), [text](<target>), [text](target "title")
INLINE_LINK_RE = re.compile(
    r"!?\[[^\]]*\]\(\s*(?:<([^<>]+)>|([^\s()]+))"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)"
)
# Reference definition: [label]: target  (optionally <target> / "title")
REFERENCE_LINK_RE = re.compile(
    r"^\s{0,3}\[[^\]]+\]:\s*(?:<([^<>]+)>|(\S+))"
)
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
FENCE_RE = re.compile(r"^\s*(```|~~~)")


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


def description_problems(name, description):
    """Quality checks on one skill's frontmatter description."""
    problems = []
    if len(description) < MIN_DESCRIPTION:
        problems.append(f"{name}: description missing or too short")
        return problems
    if len(description) > MAX_DESCRIPTION:
        problems.append(
            f"{name}: description is {len(description)} characters "
            f"(max {MAX_DESCRIPTION}); trim it to what it does and "
            "when to use it"
        )
    if PLACEHOLDER_RE.search(description):
        problems.append(
            f"{name}: description contains placeholder text: "
            f"{description!r}"
        )
    letters = [c for c in description if c.isalpha()]
    if len(letters) >= 10 and all(c.isupper() for c in letters):
        problems.append(
            f"{name}: description is ALL CAPS; write it in normal case"
        )
    if not TRIGGER_RE.search(description):
        problems.append(
            f"{name}: description does not say when to use the skill; "
            "add a trigger such as 'Use when ...'"
        )
    return problems


def iter_link_targets(text):
    """Yield (line_number, raw_target) for each markdown link in text.

    Fenced code blocks and inline code spans are skipped: links shown
    as examples there are not required to resolve.
    """
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        line = INLINE_CODE_RE.sub("", line)
        for match in INLINE_LINK_RE.finditer(line):
            yield lineno, match.group(1) or match.group(2)
        match = REFERENCE_LINK_RE.match(line)
        if match:
            yield lineno, match.group(1) or match.group(2)


def is_external(target):
    return (
        target.startswith("#")
        or target.startswith("//")
        or bool(SCHEME_RE.match(target))
    )


def link_problems(root, md_file, text):
    """Broken relative links in one markdown file, as FAIL strings."""
    problems = []
    checked = 0
    for lineno, target in iter_link_targets(text):
        if is_external(target):
            continue
        # Strip fragment/query: only the path part must exist.
        path_part = unquote(target.split("#", 1)[0].split("?", 1)[0])
        if not path_part:
            continue
        checked += 1
        if not (md_file.parent / path_part).exists():
            try:
                shown = md_file.relative_to(root)
            except ValueError:
                shown = md_file
            problems.append(
                f"{shown}:{lineno}: broken relative link {target!r}"
            )
    return problems, checked


def iter_markdown_files(root):
    """All markdown under root, skipping hidden dirs (.git, caches)."""
    return sorted(
        p for p in root.rglob("*.md")
        if not any(part.startswith(".")
                   for part in p.relative_to(root).parts[:-1])
    )


def check_repo(root):
    """Return (problems, skill_names, markdown_count, link_count)."""
    root = Path(root)
    problems = []
    skills_dir = root / "skills"
    skill_dirs = (sorted(p for p in skills_dir.iterdir() if p.is_dir())
                  if skills_dir.is_dir() else [])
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
        problems.extend(
            description_problems(skill.name, fields.get("description", ""))
        )

    markdown_files = iter_markdown_files(root)
    link_count = 0
    for md_file in markdown_files:
        found, checked = link_problems(
            root, md_file, md_file.read_text(encoding="utf-8"))
        problems.extend(found)
        link_count += checked

    return problems, [p.name for p in skill_dirs], len(markdown_files), link_count


def main(root=ROOT):
    problems, skill_names, markdown_count, link_count = check_repo(root)
    if problems:
        for problem in problems:
            print(f"FAIL {problem}")
        return 1
    print(f"OK {len(skill_names)} skills valid: "
          + ", ".join(skill_names)
          + f" ({markdown_count} markdown files, "
            f"{link_count} relative links checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
