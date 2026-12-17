"""Tests for tools/check_skills.py (stdlib only).

Run: python3 -m pytest tools/test_check_skills.py
or:  python3 -m unittest tools.test_check_skills
or:  python3 tools/test_check_skills.py
"""

import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "check_skills", Path(__file__).resolve().parent / "check_skills.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

GOOD_DESCRIPTION = (
    "Do the useful thing well across generated clips. "
    "Use when a video needs the useful thing done."
)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def make_repo(root, description=GOOD_DESCRIPTION, skill_body="",
              readme_body=""):
    """A minimal valid repo: one skill, one template, a README."""
    write(root / "skills" / "demo" / "SKILL.md",
          f"---\nname: demo\ndescription: {description}\n---\n\n"
          f"# Demo\n\n{skill_body}")
    write(root / "skills" / "demo" / "demo-template.md", "# Template\n")
    write(root / "README.md", f"# Repo\n\n{readme_body}")


class RepoCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def problems(self):
        return check.check_repo(self.root)[0]


class ValidRepo(RepoCase):
    def test_valid_skill_passes(self):
        make_repo(self.root)
        problems, names, md_count, link_count = check.check_repo(self.root)
        self.assertEqual(problems, [])
        self.assertEqual(names, ["demo"])
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check.main(self.root), 0)

    def test_good_relative_links_pass(self):
        make_repo(
            self.root,
            skill_body="Fill in [the template](demo-template.md) first.\n",
            readme_body="See [demo](skills/demo/) and "
                        "[its template](skills/demo/demo-template.md).\n")
        self.assertEqual(self.problems(), [])

    def test_fragment_links_resolve(self):
        make_repo(
            self.root,
            skill_body="[top](../../README.md#repo) and "
                       "[section](demo-template.md#template).\n")
        self.assertEqual(self.problems(), [])

    def test_external_and_anchor_links_ignored(self):
        make_repo(
            self.root,
            skill_body=(
                "[site](https://example.com/nope) "
                "[old](http://example.com/nope) "
                "[mail](mailto:someone@example.com) "
                "[anchor](#no-such-heading) "
                "[cdn](//example.com/nope)\n"))
        self.assertEqual(self.problems(), [])

    def test_links_in_code_are_examples_not_checked(self):
        make_repo(
            self.root,
            skill_body="```markdown\n[example](missing.md)\n```\n\n"
                       "Inline `[example](also-missing.md)` too.\n")
        self.assertEqual(self.problems(), [])


class BrokenLinks(RepoCase):
    def test_broken_link_caught_with_file_line_and_target(self):
        make_repo(self.root,
                  skill_body="See [the guide](no-such-guide.md).\n")
        problems = self.problems()
        self.assertEqual(len(problems), 1)
        # SKILL.md: frontmatter 4 lines, blank, heading, blank, link = 8
        self.assertIn("skills/demo/SKILL.md:8", problems[0])
        self.assertIn("no-such-guide.md", problems[0])
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check.main(self.root), 1)

    def test_broken_link_in_template_and_readme_caught(self):
        make_repo(self.root, readme_body="[gone](docs/gone.md)\n")
        write(self.root / "skills" / "demo" / "demo-template.md",
              "# Template\n\n[also gone](../nope.md)\n")
        problems = self.problems()
        self.assertEqual(len(problems), 2)
        joined = "\n".join(problems)
        self.assertIn("README.md", joined)
        self.assertIn("demo-template.md", joined)

    def test_broken_fragment_target_still_caught(self):
        make_repo(self.root,
                  skill_body="[x](missing.md#section)\n")
        problems = self.problems()
        self.assertEqual(len(problems), 1)
        self.assertIn("missing.md#section", problems[0])

    def test_broken_reference_link_caught(self):
        make_repo(self.root,
                  skill_body="See [the guide][guide].\n\n"
                             "[guide]: missing-guide.md\n")
        problems = self.problems()
        self.assertEqual(len(problems), 1)
        self.assertIn("missing-guide.md", problems[0])


class DescriptionQuality(RepoCase):
    def assert_description_fails(self, description, needle):
        make_repo(self.root, description=description)
        problems = self.problems()
        self.assertTrue(
            any(needle in p for p in problems),
            f"expected {needle!r} in {problems}")

    def test_todo_placeholder_caught(self):
        self.assert_description_fails(
            "TODO: write this description. Use when testing placeholders.",
            "placeholder")

    def test_angle_bracket_placeholder_caught(self):
        self.assert_description_fails(
            "<describe the skill here> Use when filling in a template.",
            "placeholder")

    def test_overlong_description_caught(self):
        long = ("Do the useful thing in great detail. " * 8
                + "Use when a video needs it.")
        self.assertGreater(len(long), check.MAX_DESCRIPTION)
        self.assert_description_fails(long, "max 280")

    def test_all_caps_description_caught(self):
        self.assert_description_fails(
            "DO THE USEFUL THING VERY LOUDLY. USE WHEN A VIDEO NEEDS IT.",
            "ALL CAPS")

    def test_no_trigger_description_caught(self):
        self.assert_description_fails(
            "Do the useful thing well across generated clips, "
            "with care and craft.",
            "does not say when")

    def test_short_description_still_caught(self):
        self.assert_description_fails("Too short.", "too short")

    def test_good_description_has_no_problems(self):
        self.assertEqual(
            check.description_problems("demo", GOOD_DESCRIPTION), [])


if __name__ == "__main__":
    unittest.main()
