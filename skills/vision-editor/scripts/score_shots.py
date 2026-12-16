#!/usr/bin/env python3
"""Score reviewed clips and decide salvage vs regenerate (vision-editor).

Input: a JSON list of clip reviews, one object per clip:
    {"clip": "shot01.mp4", "duration": 10.0,
     "defects": [{"start": 6.0, "end": 8.5, "class": "hallucinated-text"}],
     "needed": 4.0}            # seconds the edit needs from this clip

Output: per clip, the clean ranges (duration minus defects), the
longest clean range, and a verdict:
    use        longest clean range covers `needed` (trim inside it)
    salvage    clean material exists but is short — cutaway/shorten
    regenerate no clean range of at least --min-clean seconds

Usage:
    python3 score_shots.py reviews.json [--min-clean 1.0] [--json]
"""

from __future__ import annotations

import argparse
import json
import sys


def clean_ranges(duration: float, defects: list[dict]) -> list[list[float]]:
    """[start, end] ranges of the clip not covered by any defect."""
    blocked = sorted(
        (max(0.0, float(d["start"])), min(duration, float(d["end"])))
        for d in defects)
    ranges, cursor = [], 0.0
    for start, end in blocked:
        if start > cursor:
            ranges.append([round(cursor, 3), round(start, 3)])
        cursor = max(cursor, end)
    if cursor < duration:
        ranges.append([round(cursor, 3), round(duration, 3)])
    return [r for r in ranges if r[1] > r[0]]


def score_clip(review: dict, min_clean: float = 1.0) -> dict:
    duration = float(review["duration"])
    ranges = clean_ranges(duration, review.get("defects", []))
    longest = max((e - s for s, e in ranges), default=0.0)
    needed = float(review.get("needed", 0.0))
    if longest >= max(needed, min_clean) and longest > 0:
        verdict = "use"
    elif longest >= min_clean:
        verdict = "salvage"
    else:
        verdict = "regenerate"
    best = max(ranges, key=lambda r: r[1] - r[0], default=None)
    return {"clip": review["clip"], "duration": duration,
            "clean_ranges": ranges, "longest_clean": round(longest, 3),
            "best_range": best, "needed": needed, "verdict": verdict,
            "defect_classes": sorted({d.get("class", "unspecified")
                                      for d in review.get("defects", [])})}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("reviews", help="JSON list of clip reviews")
    parser.add_argument("--min-clean", type=float, default=1.0,
                        help="minimum usable clean seconds (default 1.0)")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    with open(args.reviews, encoding="utf-8") as fh:
        reviews = json.load(fh)
    scored = [score_clip(r, args.min_clean) for r in reviews]
    if args.json:
        print(json.dumps(scored, indent=2))
    else:
        for row in scored:
            best = (f"{row['best_range'][0]:.2f}-{row['best_range'][1]:.2f}s"
                    if row["best_range"] else "none")
            print(f"{row['verdict']:<10} {row['clip']}  "
                  f"longest clean {row['longest_clean']:.2f}s "
                  f"(best {best}, needed {row['needed']:.2f}s)"
                  + (f"  defects: {', '.join(row['defect_classes'])}"
                     if row["defect_classes"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
