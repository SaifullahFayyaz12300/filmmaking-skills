---
name: vision-editor
description: Edit with eyes — a vision model watches every clip, finds the broken seconds, decides the cut, and code executes it; QC frame-checks the result and only failures get fixed. Use when editing generated clips by watching for defects.
version: 0.1.0
---

# Vision Editor

Use this skill when the footage already exists — generated clips,
phone video, screen recordings — and the job is to turn it into a
finished film. This is not a manual timeline editor and it does not
teach clicking around CapCut or Premiere. The editor here is an AI
with eyes: a vision model watches the clips, an editor role decides
the cut, and code (FFmpeg, or `code-video` for built shots) executes
exactly that decision. A human director approves the plan and the
result, not every trim.

The reason this works: most AI-film defects are visible in single
frames — a duplicated car, hallucinated text on a spoiler, a face
that changed, a crowd that appeared mid-shot. A model that samples
frames can find those seconds before the audience does, and code can
cut around them precisely. The reason it fails when done badly:
editing from filenames and hope, without ever looking at the footage.

## The four phases

Work in order. Each phase produces a document the next phase reads;
do not skip to execution because the clips "looked fine" in a player.

### 1. Perception — watch everything, write it down

- **Sample frames, don't trust thumbnails.** Extract frames at a
  fixed rate (1 fps is a good default; 2 fps around joins and fast
  motion) plus the first and last frame of every clip. The first and
  last frames decide whether two clips can join at all.
- **Identify each shot.** For every clip record: subject, framing
  (wide/medium/close), camera movement, light and time of day,
  location, and motion state at head and tail (moving, stopped,
  accelerating). Motion state is a continuity fact: a clip that ends
  moving must not be followed by one that starts from rest unless
  the stop is intentional.
- **Transcribe the audio.** Speech, music cues, and notable sound
  events with timestamps. Dialogue timing drives caption timing;
  guessing it produces captions that drift.
- **Find the broken seconds.** Scan sampled frames for the known
  failure classes: duplicated or merged subjects, hallucinated
  text/badging, identity drift (face, wardrobe, vehicle colour or
  body), objects appearing or vanishing, warped hands/faces,
  interior push-ins that were never directed, and any subject the
  brief excluded. Record each defect as clip + time range + class.
  A defect you cannot point to in a frame is a suspicion, not a
  finding — sample denser before logging it.
- Output: one clip-review sheet per clip (see
  `clip-review-template.md`), with clean ranges marked. Clean ranges
  are the raw material of the edit; everything else is salvage
  decisions.

### 2. Decision — the editor role cuts on paper first

The editor (in `studio` terms, the editor role with the
`streaming-editor` playbook) decides the whole cut before any code
runs:

- **Best takes and order.** Pick the take whose clean range covers
  the beat, not the take with the best single frame. Order by the
  shot list; deviations need a stated reason (a missing shot, a
  geography that reads better reversed).
- **Trims.** In and out points come from the clean ranges, with a
  safety margin inside the defect boundaries — defects usually
  start a few frames before they are obvious at 1 fps.
- **Salvage vs regenerate.** For every defective clip choose one:
  trim around it (clean seconds survive), reframe/crop it out,
  cover it (cutaway, caption-safe crop, speed change), or send it
  back for regeneration with the defect class named. Salvage is
  cheaper than regeneration; regeneration is cheaper than shipping
  a visible defect. The producer (`credit-saver`) prices the
  regenerate list before anyone spends.
- **Joins.** For each join decide hard cut or fade, and why: hard
  cut where motion and place are continuous, fade where place,
  scale, or time jumps. Audio joins get crossfades by default so
  the film never sounds cut even when the picture cuts hard.
- Output: an edit-decision list (see `edit-decision-template.md`)
  precise enough that executing it needs no further judgement:
  clip, in, out, join type, caption lines with times, loudness
  target, export shapes.

### 3. Execution — code does exactly what the list says

- Assemble with FFmpeg (or `code-video` where a shot is built, not
  generated): trims at the decided frames, joins as decided, audio
  crossfades at every join, loudness normalised across the whole
  film to one target (not per clip — per-clip normalisation makes
  quiet clips shout).
- Captions are burned from the transcript timings, big and bold,
  timed to the voice, with the subject kept in the caption-safe
  area (`vertical-framing` for 9:16). No readable text may come
  from inside the generated footage itself; captions are an
  execution-layer addition only.
- Export every shape the delivery needs from the same decision
  list — typically 16:9 master and 9:16 cutdown — so the versions
  cannot drift apart editorially.
- Execution never improvises. If a trim point turns out to sit on a
  defect the sampling missed, that is a perception failure: log
  it, fix the decision list, re-execute. Do not nudge trims in
  code without updating the list, or the list stops being the film.

### 4. QC harness — frame-check, fix only failures

The same loop `code-video` uses, applied to the assembled film:

1. Render, then sample frames from the **output**, not the sources —
   joins, captions, and crops only exist in the output.
2. Score each shot against the decision list and the brief:
   composition, timing, caption accuracy and placement, continuity
   (subject, light, motion state across each join), audio joins
   inaudible, loudness on target. Pass/fail per shot, with the
   failing frame cited.
3. Fix only the failed shots — re-trim, re-cover, or regenerate
   that shot — and re-render. Passing shots are frozen; touching
   them reopens their QC.
4. Cap the rounds (five is a good default). If a shot still fails
   at the cap, escalate with the evidence: the frames, the defect
   class, and the priced options. Looping forever is how a
   ten-minute film eats a week.

## Outputs beyond the film

A vision edit produces documents a manual edit usually skips, and
they are most of the value on the next episode:

- **QC report** — per-shot pass/fail with cited frames.
- **Salvage report** — every defect found, what was trimmed,
  covered, or sent back, and what regeneration would cost.
- **Captions file** — timed, from the transcript, reusable for
  platform captions as well as burn-in.
- **Thumbnail picks** — the strongest clean frames, handed to
  `thumbnail-design` as candidates, not decisions.
- **Shorts cutdowns** — the beats that stand alone, with their
  clean ranges, for 9:16 versions.
- **Titles, description, tags** — drafted from what the film
  actually shows, not what the brief hoped it would show.
- **Continuity report** — identity, light, and motion-state facts
  per shot, fed back to `continuity-supervisor` so the next shoot
  starts from evidence.

## Failure modes to refuse

- **Editing blind.** Cutting from filenames, durations, or a
  contact sheet of first frames. If nobody sampled the middle of
  the clip, nobody knows what is in it.
- **One-frame verdicts.** Passing a clip because a sampled frame
  looks clean, when the defect lives between samples. Dense
  sampling around joins and known corruption angles is not
  optional.
- **Silent regeneration.** Replacing a bad shot without logging
  the defect class. The log is how the next shoot avoids paying
  for the same failure twice.
- **Fixing upstream defects in the timeline.** A crop that hides a
  duplicated subject is a salvage decision and gets logged as one;
  it is not a repair, and QC still reports the source defect.
- **Caption drift.** Captions timed from the script instead of
  the transcript. The voice said what it said; caption that.

## Prototype scripts

Two stdlib-only scripts ship with this skill so phases 1–2 run the
same way every time (`scripts/`, tests in
`tools/test_vision_editor_scripts.py`):

- `extract_frames.py clip.mp4 --out frames/clip01 [--fps 1]` —
  perception sampling: head frame, fixed-rate samples, tail frame,
  plus a `manifest.json` (time + role per frame) the vision model
  reads with the images. `--dry-run --duration N` prints the plan
  without ffmpeg.
- `score_shots.py reviews.json [--min-clean 1.0] [--json]` —
  decision arithmetic: from each clip's logged defect ranges it
  computes the clean ranges, the longest clean stretch, and the
  verdict — `use` (trim inside the best clean range), `salvage`
  (clean material exists but is short), or `regenerate` (no usable
  clean range). The editor role still decides; the script stops
  "probably fine" from entering the edit-decision list.
