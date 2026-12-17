"""Tests for tools/check_styles.py (stdlib only).

Run: python3 -m pytest tools/test_check_styles.py
or:  python3 tools/test_check_styles.py
"""

import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "check_styles", Path(__file__).resolve().parent / "check_styles.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

MEDIUMS = "### `stickman`\n\n- **Made of:** lines.\n\n### `2d-animation`\n"


def preset(code, preset_id, mediums="`stickman`", prompt='"plain look, no text"',
           drop_field=None):
    fields = [
        ("ID", f"`{preset_id}`"),
        ("Best for", "Testing"),
        ("Look", "Plain"),
        ("Palette and type", "Black on white"),
        ("Motion and cuts", "Cuts on change"),
        ("Captions and audio", "Big captions"),
        ("Structure", "Hook, payoff"),
        ("Mediums", mediums),
        ("Avoid", "Clutter"),
        ("Prompt block", prompt),
    ]
    lines = [f"### {code} — Style {code}", ""]
    lines += [f"- **{k}:** {v}" for k, v in fields if k != drop_field]
    return "\n".join(lines) + "\n"


def catalogue(prefix, count=20, overrides=None):
    overrides = overrides or {}
    parts = []
    for i in range(1, count + 1):
        kwargs = overrides.get(i, {})
        parts.append(preset(f"{prefix}{i:02d}",
                            kwargs.pop("preset_id", f"style-{prefix.lower()}{i}"),
                            **kwargs))
    return "\n".join(parts)


def make_skill_dir(root, shorts=None, long_form=None, mediums=MEDIUMS):
    root.mkdir(parents=True, exist_ok=True)
    (root / "medium-options.md").write_text(mediums, encoding="utf-8")
    (root / "shorts-styles.md").write_text(
        shorts if shorts is not None else catalogue("S"), encoding="utf-8")
    (root / "long-form-styles.md").write_text(
        long_form if long_form is not None else catalogue("L"),
        encoding="utf-8")
    return root


class CheckStylesTests(unittest.TestCase):
    def problems(self, **kwargs):
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = make_skill_dir(Path(tmp) / "style-presets", **kwargs)
            problems, shorts, long_form, mediums = check.check_styles(skill_dir)
            return problems, shorts, long_form, mediums

    def test_valid_catalogues_pass(self):
        problems, shorts, long_form, mediums = self.problems()
        self.assertEqual(problems, [])
        self.assertEqual((shorts, long_form, mediums), (20, 20, 2))

    def test_real_catalogue_passes(self):
        problems, shorts, long_form, mediums = check.check_styles()
        self.assertEqual(problems, [])
        self.assertEqual((shorts, long_form), (20, 20))
        self.assertGreaterEqual(mediums, 10)

    def test_wrong_count_fails(self):
        problems, *_ = self.problems(shorts=catalogue("S", count=19))
        self.assertTrue(any("19 presets" in p for p in problems))

    def test_missing_field_fails(self):
        problems, *_ = self.problems(
            shorts=catalogue("S", overrides={3: {"drop_field": "Avoid"}}))
        self.assertTrue(any("S03" in p and "Avoid" in p for p in problems))

    def test_duplicate_id_across_catalogues_fails(self):
        problems, *_ = self.problems(
            long_form=catalogue("L", overrides={1: {"preset_id": "style-s1"}}))
        self.assertTrue(any("duplicate ID" in p for p in problems))

    def test_unknown_medium_fails(self):
        problems, *_ = self.problems(
            shorts=catalogue("S", overrides={2: {"mediums": "`hologram`"}}))
        self.assertTrue(any("unknown medium" in p for p in problems))

    def test_prompt_block_must_forbid_text(self):
        problems, *_ = self.problems(
            shorts=catalogue("S", overrides={1: {"prompt": '"pretty look"'}}))
        self.assertTrue(any("forbid generated text" in p for p in problems))

    def test_bad_id_format_fails(self):
        problems, *_ = self.problems(
            shorts=catalogue("S", overrides={1: {"preset_id": "Bad_ID"}}))
        self.assertTrue(any("not a portable" in p for p in problems))

    def test_out_of_sequence_heading_fails(self):
        text = catalogue("S").replace("### S02", "### S07", 1)
        problems, *_ = self.problems(shorts=text)
        self.assertTrue(any("expected S02" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
