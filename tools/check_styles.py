"""Validate the style-presets catalogue.

The style-presets skill ships two catalogues (20 Shorts presets,
20 long-form presets) plus a medium-options file. People are
expected to add their own styles, so the catalogue format is
checked mechanically instead of by taste:

- each catalogue holds exactly EXPECTED_PER_CATALOGUE presets,
  headed ``### S01 — Name`` / ``### L01 — Name`` in sequence;
- every preset carries every required field, non-empty;
- preset IDs are unique across both catalogues and portable
  (lowercase letters, digits, single hyphens);
- every medium a preset names exists in medium-options.md
  (headed ``### `medium-id```);
- every prompt block forbids generated text (captions and
  numbers are added in the edit, never generated in frame).

Exits non-zero and prints every problem found, one FAIL line each.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "style-presets"
EXPECTED_PER_CATALOGUE = 20

REQUIRED_FIELDS = [
    "ID",
    "Best for",
    "Look",
    "Palette and type",
    "Motion and cuts",
    "Captions and audio",
    "Structure",
    "Mediums",
    "Avoid",
    "Prompt block",
]

HEADING_RE = re.compile(r"^### ([SL])(\d{2}) — (.+)$")
FIELD_RE = re.compile(r"^- \*\*(.+?):\*\* (.+)$")
MEDIUM_HEADING_RE = re.compile(r"^### `([a-z0-9-]+)`\s*$")
ID_RE = re.compile(r"^`([a-z][a-z0-9]*(?:-[a-z0-9]+)*)`$")
BACKTICK_RE = re.compile(r"`([^`]+)`")


def parse_mediums(text):
    """Medium IDs declared in medium-options.md, in file order."""
    return [m.group(1) for line in text.splitlines()
            if (m := MEDIUM_HEADING_RE.match(line))]


def parse_catalogue(text):
    """Return [(code, name, {field: value})] for each preset heading."""
    presets = []
    current = None
    for line in text.splitlines():
        heading = HEADING_RE.match(line)
        if heading:
            current = (f"{heading.group(1)}{heading.group(2)}",
                       heading.group(3).strip(), {})
            presets.append(current)
            continue
        if current is not None:
            field = FIELD_RE.match(line)
            if field:
                current[2][field.group(1).strip()] = field.group(2).strip()
    return presets


def catalogue_problems(label, prefix, text, known_mediums, seen_ids):
    problems = []
    presets = parse_catalogue(text)
    if len(presets) != EXPECTED_PER_CATALOGUE:
        problems.append(
            f"{label}: {len(presets)} presets, "
            f"expected {EXPECTED_PER_CATALOGUE}")
    for index, (code, name, fields) in enumerate(presets, 1):
        expected_code = f"{prefix}{index:02d}"
        if code != expected_code:
            problems.append(
                f"{label}: preset {index} is headed {code}, "
                f"expected {expected_code}")
        for required in REQUIRED_FIELDS:
            if not fields.get(required):
                problems.append(
                    f"{label} {code} ({name}): missing or empty "
                    f"field {required!r}")
        raw_id = fields.get("ID", "")
        match = ID_RE.match(raw_id)
        if raw_id and not match:
            problems.append(
                f"{label} {code} ({name}): ID {raw_id!r} is not a "
                "portable lowercase-hyphen id in backticks")
        elif match:
            preset_id = match.group(1)
            if preset_id in seen_ids:
                problems.append(
                    f"{label} {code} ({name}): duplicate ID "
                    f"{preset_id!r} (first in {seen_ids[preset_id]})")
            else:
                seen_ids[preset_id] = f"{label} {code}"
        for medium in BACKTICK_RE.findall(fields.get("Mediums", "")):
            if medium not in known_mediums:
                problems.append(
                    f"{label} {code} ({name}): unknown medium "
                    f"{medium!r} (not in medium-options.md)")
        prompt = fields.get("Prompt block", "")
        if prompt and "no text" not in prompt.lower():
            problems.append(
                f"{label} {code} ({name}): prompt block does not "
                "forbid generated text ('no text ...')")
    return problems, len(presets)


def check_styles(skill_dir=SKILL_DIR):
    """Return (problems, shorts_count, long_count, medium_count)."""
    skill_dir = Path(skill_dir)
    problems = []
    mediums_path = skill_dir / "medium-options.md"
    if not mediums_path.exists():
        return ["medium-options.md: missing"], 0, 0, 0
    mediums = parse_mediums(mediums_path.read_text(encoding="utf-8"))
    if not mediums:
        problems.append("medium-options.md: no mediums declared")
    if len(mediums) != len(set(mediums)):
        problems.append("medium-options.md: duplicate medium IDs")
    seen_ids = {}
    counts = {}
    for label, prefix, filename in (
            ("shorts-styles.md", "S", "shorts-styles.md"),
            ("long-form-styles.md", "L", "long-form-styles.md")):
        path = skill_dir / filename
        if not path.exists():
            problems.append(f"{filename}: missing")
            counts[label] = 0
            continue
        found, count = catalogue_problems(
            label, prefix, path.read_text(encoding="utf-8"),
            set(mediums), seen_ids)
        problems.extend(found)
        counts[label] = count
    return (problems, counts.get("shorts-styles.md", 0),
            counts.get("long-form-styles.md", 0), len(mediums))


def main(skill_dir=SKILL_DIR):
    problems, shorts, long_form, mediums = check_styles(skill_dir)
    if problems:
        for problem in problems:
            print(f"FAIL {problem}")
        return 1
    print(f"OK style presets valid: {shorts} Shorts + {long_form} "
          f"long-form presets, {mediums} medium options")
    return 0


if __name__ == "__main__":
    sys.exit(main())
