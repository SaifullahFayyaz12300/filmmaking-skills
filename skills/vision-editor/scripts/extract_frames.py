#!/usr/bin/env python3
"""Extract review frames from a clip for the vision-editor perception phase.

Samples frames at a fixed rate plus the first and last frame (the two
frames that decide whether clips can join), and writes a manifest JSON
the vision model / editor role reads alongside the images.

Usage:
    python3 extract_frames.py clip.mp4 --out frames/clip01 [--fps 1]
                              [--duration SECONDS] [--dry-run]

Requires ffmpeg/ffprobe on PATH unless --duration is given with
--dry-run (planning only). No third-party packages.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def frame_times(duration: float, fps: float) -> list[float]:
    """Sample times: head frame, every 1/fps seconds, tail frame.

    The tail frame is duration - one frame-ish epsilon (0.04s) so ffmpeg
    can actually seek to it. Times are deduplicated and sorted.
    """
    if duration <= 0:
        raise ValueError("duration must be positive")
    if fps <= 0:
        raise ValueError("fps must be positive")
    times = {0.0}
    step = 1.0 / fps
    t = step
    while t < duration:
        times.add(round(t, 3))
        t += step
    times.add(round(max(0.0, duration - 0.04), 3))
    return sorted(times)


def frame_name(clip_stem: str, index: int, when: float) -> str:
    return f"{clip_stem}_{index:03d}_t{when:07.2f}.jpg"


def ffmpeg_command(clip: str, when: float, out_file: str) -> list[str]:
    return ["ffmpeg", "-v", "error", "-ss", f"{when:.3f}", "-i", clip,
            "-frames:v", "1", "-q:v", "3", "-y", out_file]


def probe_duration(clip: str) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", clip],
        capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def plan(clip: str, out_dir: str, fps: float, duration: float) -> dict:
    stem = Path(clip).stem
    frames = [
        {"time": when, "file": frame_name(stem, i, when),
         "role": "head" if i == 0 else
                 "tail" if when == frame_times(duration, fps)[-1] else "sample"}
        for i, when in enumerate(frame_times(duration, fps))
    ]
    return {"clip": clip, "duration": duration, "fps": fps,
            "out_dir": out_dir, "frames": frames}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("clip")
    parser.add_argument("--out", required=True, help="output directory")
    parser.add_argument("--fps", type=float, default=1.0,
                        help="samples per second (default 1; use 2 near joins)")
    parser.add_argument("--duration", type=float,
                        help="clip duration in seconds (default: ffprobe)")
    parser.add_argument("--dry-run", action="store_true",
                        help="print the plan/manifest, extract nothing")
    args = parser.parse_args(argv)

    duration = args.duration if args.duration is not None \
        else probe_duration(args.clip)
    manifest = plan(args.clip, args.out, args.fps, duration)
    if args.dry_run:
        print(json.dumps(manifest, indent=2))
        return 0
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    for frame in manifest["frames"]:
        subprocess.run(
            ffmpeg_command(args.clip, frame["time"],
                           str(out_dir / frame["file"])),
            check=True)
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"{len(manifest['frames'])} frames -> {out_dir} "
          f"(manifest.json written)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
