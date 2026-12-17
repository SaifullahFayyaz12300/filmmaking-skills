---
name: code-video
description: Make cinematic video from code with a coding model — the director's shot list executed literally, frame-checked shot by shot until every shot passes. Use when exact text, timing, or repeatable renders matter.
version: 0.1.0
---

# Code video

Use this skill when the video is built from code instead of generated —
a coding model (Claude, Gemini, or any model that writes and runs code)
renders the film frame by frame, typically with Remotion (React-based
video) or an equivalent frame renderer. The director directs; the code
executes exactly what was said.

This is not a promo-template skill. No stock layouts, no improvised
motion graphics, no "make it look nice." The output is a film: shots,
camera moves, light, continuity, and timing decided by the director and
obeyed by the code, shot by shot.

## When code beats generation

Reach for code when the shot must be *exact*:

- **Text that must read correctly** — titles, captions, dialogue cards,
  names, dates, prices. Generators corrupt text; code never does.
- **Numbers that must be true** — charts, counters, scores, timers,
  maps, diagrams, UI walkthroughs.
- **Timing that must land** — a cut on the beat, a caption on the exact
  word, a reveal held for exactly twelve frames.
- **Repeatable versions** — same film, new language, new name, new
  numbers, rendered again identically.
- **Zero-credit shots** — inserts, end cards, lower thirds, and
  transitions that would waste generation credits (see `credit-saver`).

Generate instead when the shot needs a real face, a real place, weather,
or physics the audience must believe. The strongest films are usually
hybrid: generated clips for the world, code for everything exact laid
over or between them.

## Connect the skill first, then make it

Load this skill (and the chosen style preset, see `style-presets`)
into the working context *before* writing any code, and write the
director's brief and shot-score sheet before the first render.
Making the video first and checking it against a brief invented
afterwards is not the harness — it is a first draft with paperwork.

## The director's brief comes first

Never start coding from a vibe. The input is a shot list — write it
before any code, one row per shot (template: `director-brief-template.md`):

- shot number, duration in seconds *and* frames at the project fps
- what is in frame, and where (left/center/right, foreground/background)
- camera: static, dolly in/out, pan, push-in, tracking — with start and
  end framing, not just a direction
- light and mood: palette, key light direction, contrast, grain
- exact text, spelled exactly, with the frame it appears and leaves
- audio cue the shot answers to (beat, word, silence)
- continuity in/out: what the previous shot ended on, what this shot
  must hand to the next

If a row cannot be checked against a rendered frame, it is not specific
enough yet. "Cinematic title reveal" is not a shot; "title fades in over
18 frames, centered, letter-spaced, hold 2s, hard cut on the drum hit"
is.

## Executing the brief literally

- **One scene component per shot.** Each shot is its own unit with its
  own duration; the timeline is the shot list, in order, nothing added.
  If the brief has nine shots, the render has nine shots.
- **Timing in frames, derived from fps.** Convert every duration and
  delay to frames once, in one place. No magic milliseconds scattered
  through components — a timing change is one edit, not a hunt.
- **Camera moves are interpolation, not effects.** A dolly is scale and
  position eased between two defined framings; a pan is a defined start
  and end offset. Define both ends from the brief, ease with intent
  (slow start, settle — never linear unless the brief says mechanical),
  and hold the final framing for the frames the brief asks for.
- **Light and mood are constants, not per-shot guesses.** Palette,
  typeface, grain, vignette, and letterbox live in one shared theme the
  director approved. A shot that invents its own colours breaks
  continuity exactly like a generated clip changing the car.
- **Text is data.** Every word on screen comes from the brief verbatim —
  dialogue, captions, numbers. The model never paraphrases, "improves,"
  or re-spells on-screen text. Caption timing follows the voice track
  word by word; the punchline word gets the size the brief gives it.
- **Beat sync is arithmetic.** Get the track's tempo or cue times first,
  convert to frames, and place cuts and reveals on those frames. If it
  cannot be counted, it cannot be synced.
- **No template look.** If a shot could be recognised as a stock
  template with the words swapped, it fails the brief even if it looks
  polished. Composition comes from the shot list, not from a library.

## The improvement harness (render → check → fix → repeat)

Code video's advantage is that checking is cheap and fixing is exact.
Use it — never deliver a first render.

1. **Render** the full film at delivery settings (or a fast proxy with
   identical timing for checking).
2. **Extract frames**: first, middle, and last frame of every shot, plus
   the frame before and after every cut.
3. **Score each shot against its brief row** (template:
   `shot-score-template.md`) on five gates, pass/fail, no partial credit:
   - *Composition* — subject, text, and empty space where the brief put them
   - *Timing* — shot length, text in/out, cut on the cue frame
   - *Text* — every word exact, spelled right, readable at phone size
   - *Continuity* — palette, type, light, and framing hand over cleanly
     from the previous shot
   - *Camera* — move starts and ends on the briefed framings, eases as
     directed, no drift after it should settle
   - *Texture* — documentary/realistic work holds visible surface
     texture (stone grain and joints, sand ripples, water, carved
     relief, hammered metal, haze and dust); smooth flat colour
     fails even when the structure is good
   - *Motion* — no still-image feel: characters and world move in
     every shot (walk cycles, flutter, blink, flowing water,
     parallax). Verify with two frames about one second apart in
     the same shot; they must visibly differ
   - *Anti-repetition* — no repeated composition, background, or
     walk framing; vary location, scale, angle, action, and palette
     per shot. No two consecutive shots share
     location + scale + action; machine-check the shot list where
     possible
   - *Transitions* — dull plain cuts/fades fail outside opening and
     closing. Use motivated, varied transitions (whip pan, match
     cut on a glow or shape, sparkle/splash/petal wipe, flash,
     foreground wipe, zoom-through), never the same transition
     back-to-back
   - *Shot length* — no shot longer than five seconds, opening
     included; the visual cuts or visibly changes at least every
     five seconds (wide/push/detail sub-shots), verified against
     the explicit shot list, longest shot reported
4. **Fix only the failed shots.** A passing shot is locked; touching it
   re-opens its gates. Change the smallest thing that fixes the gate —
   a frame count, an offset, a size — not a redesign.
5. **Re-render and re-score the fixed shots** (and their neighbours,
   since cuts are shared). Repeat until every shot passes every gate.
6. **Cap the loop.** Five rounds maximum. A shot still failing after
   five honest fixes is a brief problem, not a code problem: simplify
   the shot with the director instead of looping forever. Log every
   round in the score sheet — what failed, what changed, what passed —
   so the same failure is never fixed twice.

The harness is the skill. A model that renders once and declares it done
has made a promo; a model that scores frames against a brief and fixes
only what failed has directed a film.

## Hybrid workflow (generated clips + code)

- Generate the world; code the exact layer: titles, captions, charts,
  end cards, and transitions over or between generated clips.
- Match the code layer to the clip, not the reverse: sample the clip's
  palette and light for the theme, place text in the calm part of the
  frame (see `vertical-framing` for caption bands), and time code cuts
  to the clip's real motion.
- Keep the layers separable: render code overlays with transparency or
  as their own segments, so a regenerated clip never forces the text to
  be rebuilt.
- Continuity rules still apply across the seam — the last frame of a
  generated shot and the first frame of a code shot are one cut, checked
  like any other (see `continuity-supervisor`).

## Render settings

- Lock fps, resolution, and aspect ratio before shot one; every frame
  count in the brief depends on them. Changing fps mid-project silently
  retimes the film.
- Render a timing proxy first (low resolution, same fps and durations)
  for the harness rounds; render full quality once, after every shot
  passes.
- Audio is laid against the same frame grid: voice, music cues, and
  silence are placed in frames, then loudness-finished to platform
  standard (see `streaming-editor`).
- Keep the project reproducible: brief, theme, shot components, and
  score sheet versioned together, so the film can be re-rendered —
  corrected, translated, re-timed — without starting over.

Ships with `director-brief-template.md` (the shot list the code obeys)
and `shot-score-template.md` (the pass/fail gates for every harness
round).
