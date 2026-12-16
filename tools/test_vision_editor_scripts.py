"""Tests for the vision-editor prototype scripts (stdlib only).

Run: python3 -m unittest tools.test_vision_editor_scripts
or:  python3 tools/test_vision_editor_scripts.py
"""

import importlib.util
import unittest
from pathlib import Path

SCRIPTS = (Path(__file__).resolve().parent.parent
           / "skills" / "vision-editor" / "scripts")


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


extract = load("extract_frames")
score = load("score_shots")


class FrameTimes(unittest.TestCase):
    def test_head_samples_and_tail(self):
        self.assertEqual(extract.frame_times(4.0, 1.0),
                         [0.0, 1.0, 2.0, 3.0, 3.96])

    def test_two_fps_and_short_clip(self):
        self.assertEqual(extract.frame_times(1.0, 2.0), [0.0, 0.5, 0.96])

    def test_rejects_bad_inputs(self):
        with self.assertRaises(ValueError):
            extract.frame_times(0, 1.0)
        with self.assertRaises(ValueError):
            extract.frame_times(4.0, 0)

    def test_plan_roles(self):
        manifest = extract.plan("shot01.mp4", "frames", 1.0, 4.0)
        roles = [f["role"] for f in manifest["frames"]]
        self.assertEqual(roles[0], "head")
        self.assertEqual(roles[-1], "tail")
        self.assertTrue(manifest["frames"][0]["file"].startswith("shot01_000"))


class ScoreShots(unittest.TestCase):
    def test_clean_clip_is_usable(self):
        row = score.score_clip({"clip": "a.mp4", "duration": 10,
                                "defects": [], "needed": 4})
        self.assertEqual(row["verdict"], "use")
        self.assertEqual(row["clean_ranges"], [[0.0, 10.0]])

    def test_trim_inside_clean_range(self):
        row = score.score_clip({"clip": "a.mp4", "duration": 10, "needed": 4,
                                "defects": [{"start": 6, "end": 10,
                                             "class": "hallucinated-text"}]})
        self.assertEqual(row["verdict"], "use")
        self.assertEqual(row["best_range"], [0.0, 6.0])

    def test_short_clean_material_is_salvage(self):
        row = score.score_clip({"clip": "a.mp4", "duration": 10, "needed": 4,
                                "defects": [{"start": 2, "end": 10,
                                             "class": "identity-drift"}]})
        self.assertEqual(row["verdict"], "salvage")

    def test_no_clean_material_regenerates(self):
        row = score.score_clip({"clip": "a.mp4", "duration": 10, "needed": 4,
                                "defects": [{"start": 0, "end": 9.5,
                                             "class": "duplicated-subject"}]})
        self.assertEqual(row["verdict"], "regenerate")

    def test_overlapping_defects_merge(self):
        ranges = score.clean_ranges(10, [{"start": 2, "end": 5},
                                         {"start": 4, "end": 7}])
        self.assertEqual(ranges, [[0.0, 2.0], [7.0, 10.0]])


if __name__ == "__main__":
    unittest.main()
