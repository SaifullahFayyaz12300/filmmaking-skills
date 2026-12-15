# Changelog

All notable changes to filmmaking-skills are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.7.0] - 2026-12-15

### Added

- `code-video` — new skill: cinematic video made from code with a coding
  model (Claude, Gemini, or any model that writes and runs code; Remotion
  or an equivalent frame renderer as the engine). Deliberately not a
  promo-template skill: the director's shot list is executed literally —
  one scene per shot, camera moves as interpolation between briefed
  framings, light/palette/type as locked theme constants, on-screen text
  verbatim from the brief, beat sync as frame arithmetic. Includes when
  code beats generation (exact text, true numbers, landed timing,
  repeatable versions, zero-credit inserts), the hybrid workflow
  (generated clips + code exact layer), render settings, and the strict
  improvement harness: render, extract frames, score every shot pass/fail
  on composition/timing/text/continuity/camera, fix only failed shots,
  re-render, repeat — capped at five rounds so it converges. Ships with
  `director-brief-template.md` and `shot-score-template.md`.
- `streaming-editor` now ships `caption-style-card-template.md`: captions
  decided once per channel — type, size, emphasis word, position band
  clear of platform UI, timing, contrast, and a per-video QC list.

## [0.6.0] - 2026-12-14

### Added

- `vertical-framing` — new skill: compose AI video for 9:16 platforms.
  The three frame zones (top/bottom platform dead zones, the stage),
  reserving a fixed caption band before generating, subject placement and
  movement that survive a narrow frame, generating vertical natively
  versus reframing a horizontal master per shot, and a phone-preview QC
  checklist. Ships with `vertical-frame-template.md` (zone map with pixel
  bands, per-shot framing rows, reframe notes).
- `continuity-supervisor` now ships `continuity-lock-template.md` (lock
  sheet with the verbatim prompt block: subject, environment, light per
  act, camera language, banned angles, motion state, chaining) and
  `shot-log-template.md` (prompt, accepted take, trims, continuity check,
  defects kept on purpose, decisions).

## [0.5.0] - 2026-12-14

### Added

- `voice-direction` — new skill: direct AI voices that stay the same
  person across clips. Verbatim voice lock + reference take, writing
  lines a voice can actually say (short lines, one emotion, marked
  stress, punctuation as direction, spell-for-the-ear), emotion by
  intention instead of shouting, consistency rules (story order, chain
  by ear, constant recording space, contrast lock), and when captions
  and framing should carry what the voice cannot. Ships with
  `voice-lock-template.md`.
- `credit-saver` — substantially expanded with the corruption-angle
  table: ten angles generators ruin (detailed rear badging, close
  aerial colour shift, interior POV, prop-gripping hands, crowd faces,
  in-scene text, mirrors, eating close-ups, multi-move camera, long
  takes), what goes wrong in each, the safe alternative that tells the
  same story, and rules for testing an angle once, cheaply.

## [0.4.0] - 2026-12-14

### Added

- `sound-design` — new skill: the four audio layers in priority order
  (voice, sync effects, ambience, music), the unbroken ambience bed that
  hides clip joins, keeping good generated audio with crossfades, one hero
  sound per beat, planned silence, fake-crowd avoidance, phone-speaker
  checks, audio join treatments, and a listen-only QC checklist. Ships
  with `sound-cue-template.md` (ambience beds, music plan, per-clip cue
  sheet, silence beats).

## [0.3.0] - 2026-12-14

### Added

- `script-doctor` — new skill: fix a short-form script before generating
  anything. Two-second hook rules (start mid-action, one question, write
  the hook last), one beat and one action per generated clip, short-line
  dialogue discipline, writing only what generates cleanly (no prop
  handling, crowd faces, or in-scene text), a timed retention checklist,
  common script diseases, and a 40-second four-clip worked skeleton.
  Ships with `script-brief-template.md` (hook options, beat sheet, locks,
  generation-risk scan).
- `hollywood-character` now ships `identity-lock-template.md`: the
  verbatim lock block, approved-still record, performance notes, and a
  per-clip reject-on-sight checklist.

## [0.2.0] - 2026-12-13

### Added

- `thumbnail-design` — new skill: one promise, three elements maximum,
  title/thumbnail pairing, phone-size pass/fail check, platform dead
  zones, AI-generation rules (never generate the text, approve the still
  first, reuse the identity lock, debadge), and a three-concept A/B system
  (question / number / dramatic moment) with a results log. Ships with
  `thumbnail-brief-template.md`.

## [0.1.0] - 2026-12-13

### Added

- `credit-saver` — make AI video with far fewer generation credits: plan
  first, approve cheap stills, one action per clip, end-frame chaining,
  salvage clean seconds, generation log, 1.2 attempts-per-shot budget.
- `hollywood-character` — identity lock and believable character performance.
- `continuity-supervisor` — subject, light, environment, and motion
  continuity across generated clips.
- `streaming-editor` — streaming-platform editorial standards with
  edit-decision and QC templates.
- `tools/check_skills.py` validator + CI workflow.
