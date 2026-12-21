---
name: cinematic-product-film
description: Direct a cinematic product or launch film as one continuous camera journey with handoffs between scenes, one film clock, music-first beat landings, and frame-checked renders. Use when making a product, app, or brand film in code or generated clips.
version: 0.1.0
---

# Cinematic product film

Use this skill for a product, app, service, or brand film that must
feel directed rather than assembled: a launch film, a feature reveal,
a short story where a product solves one visible problem. It works
for any product, genre, medium, platform, or model — code-rendered
frames, generated clips, or a mix. The shot list itself is
[shot-design](../shot-design/SKILL.md), the beat grid is
[music-video-beat](../music-video-beat/SKILL.md), literal code
execution and frame scoring are [code-video](../code-video/SKILL.md),
continuity locks are
[continuity-supervisor](../continuity-supervisor/SKILL.md), and the
opening promise is [hook-writing](../hook-writing/SKILL.md); this
skill is the directing layer that joins them into one journey.

One rule governs everything below: **the viewer follows one thing,
on one clock, landing on the music — and the render is checked,
never assumed.** If the eye ever has to search for the subject, if
two scenes disagree about what time it is, or if a landing misses
its beat, the film reads as generated no matter how pretty each
frame is.

## 1. One action, one traveller, one destination

Before any scene work, write three lines in the
[journey sheet](journey-sheet-template.md):

- **The one action that matters** — the single thing the audience
  should remember or do ("the file reaches the other person",
  "the room cools in one tap"). Every scene serves it or is cut.
- **The traveller** — the one object, character, light, or camera
  path the eye follows from first frame to last. Name it, lock its
  look, and give it a verb in every scene: carries, chases, opens,
  lands. A scene where the traveller has no verb is decoration.
- **The destination** — where the journey ends and what changes
  there. The final hold is designed first, like an ending in
  [story-structure](../story-structure/SKILL.md).

Audience, promise, and length come from the brief; if the brief
cannot name the one action, stop and fix the brief — a film with
three actions has none.

## 2. Handoffs, not cuts

Scenes connect by transfer, not by jump. At every join, something
visible crosses the boundary carrying the eye with it:

- **Object handoff:** the traveller (or a part of it — a badge, a
  glowing dot, a folded corner) leaves scene A and arrives in
  scene B at a matched screen position, size, and speed.
- **Gesture handoff:** a tap, swipe, or throw in one scene becomes
  the motion that opens the next.
- **Light handoff:** a colour or glow that fills the frame in A
  resolves into the lighting of B.
- **Travel handoff:** the camera keeps moving through the join —
  through a doorway, a screen edge, a ring — so the cut happens
  inside motion the viewer already accepted.

Rules for every handoff, written in the journey sheet before
building:

1. **Match the landing.** Arrival position, scale, direction, and
   speed in the new scene equal the exit values in the old one,
   within a tolerance you write down (for code: exact numbers; for
   generated clips: end-frame chaining per
   [continuity-supervisor](../continuity-supervisor/SKILL.md)).
2. **Fast travel, readable landing.** The crossing is the quickest
   part; the settle is where the audience reads what changed.
   Budget frames for the settle — never arrive and cut in the same
   instant.
3. **One handoff type per join, varied across the film.** Repeating
   the same transfer at every join turns direction into a template.
4. **A plain cut must earn its place.** Use one only for a deliberate
   time jump or shock, and mark it as such in the sheet.

## 3. One film clock

Camera, traveller, interface elements, captions, and effects are
all functions of the same absolute film time `t` (seconds from the
first frame). Nothing runs on its own private timer.

- **Sample, don't accumulate.** Every animated value is computed
  from `t` directly — position at time `t`, not position plus a
  per-frame step. A slow render frame, a resumed render, or a
  re-rendered middle section then produces identical poses.
- **Keyframes carry velocity.** When a path is defined by keys,
  give joins an explicit speed so motion carries through a scene
  boundary instead of stopping dead at every key. A path that
  eases to rest at every key makes the whole film feel like it is
  braking.
- **No overshoot on one-way moves.** A camera travelling one
  direction must never swing past its mark and come back unless
  the sheet calls for a rebound. Choose easing that respects the
  keys exactly.
- **Bad timing input fails loudly.** Non-increasing key times,
  negative durations, or a beat outside the film are errors to
  fix on paper, never values to silently clamp in the render.

For generated clips the same discipline applies on paper: each
clip's start state, end state, and duration come from the sheet's
clock, so joins match even though frames were generated separately.

## 4. Music first, landings on beats

The track (or its tempo and structure) is locked before scenes are
built, per [music-video-beat](../music-video-beat/SKILL.md). This
skill adds the directing layer on top of that grid:

- **Design backwards from landings.** Mark the hero beats first —
  reveal, arrival, final hold — then schedule each handoff so its
  *settle* (not its launch) lands on the beat. Work out launch
  time = landing beat − travel duration, in frames.
- **Frame-exact beat math.** Frames per beat = fps × 60 ÷ BPM.
  Convert a beat to a frame by rounding once from the absolute
  beat number, never by adding rounded per-beat frame counts —
  accumulated rounding drifts off the grid by the final chorus.
- **Accents on the grid, travel between.** The camera may span
  several bars; contacts, taps, and reveals may not float between
  beats. One deliberate off-beat accent per section is a choice;
  three is sloppiness.
- **Silence is a scene.** One planned near-silence before the
  reveal makes the landing louder. Write it in the sheet with its
  exact beat range.
- **Sound carries what picture cannot.** A whoosh timed to travel,
  a soft contact sound on the settle, ambience unbroken across
  joins — per [sound-design](../sound-design/SKILL.md). Original or
  properly licensed audio only; never imitate a known track.

## 5. Characters and interface carry the story

If the film has characters, they are actors with a job, not
mascots pasted on: each has a want in the scene, a readable
silhouette at phone size, and an identity lock per
[hollywood-character](../hollywood-character/SKILL.md). If the film
shows a real interface, use real screenshots or faithful rebuilds
with permission — invented UI that misrepresents the product is a
release-blocking defect, checked again in
[release-packaging](../release-packaging/SKILL.md).

Text on screen is typeset in the edit or render, never generated
inside a clip. One idea per card, held long enough to read twice,
clear of the caption band per
[vertical-framing](../vertical-framing/SKILL.md) and
[accessibility-design](../accessibility-design/SKILL.md).

## 6. Teach the model before trusting it

A model new to this film proves the method on a small exercise
before touching the real scenes:

1. **The four-second exercise.** One traveller, one handoff, one
   beat landing, rendered and frame-checked. It exercises the
   clock, the transfer, and the settle in miniature.
2. **Score it pass/fail** with the
   [render-check sheet](render-check-template.md): handoff match,
   landing frame vs beat frame, settle readability, no overshoot.
3. **Fix the method, not just the exercise.** A failed landing
   usually means the sheet's numbers were wrong, not the render.
   Correct the sheet, re-run the exercise, then start scenes.

This costs minutes and saves the most expensive failure in product
films: discovering at full length that joins do not match.

## 7. Checked renders, in reels

Render in short reels (one scene or one handoff each), approve
reels, then assemble. Before delivery, verify — do not eyeball:

- **Frame counts and timestamps:** each reel's frame count equals
  its sheet duration × fps; the assembled master is constant frame
  rate with no duplicated or dropped frames at joins.
- **Join inspection:** step through the frames either side of
  every handoff at full size; check traveller position, size,
  speed, and light against the sheet's tolerance.
- **Beat audit:** list every planned landing beat, its frame, and
  the frame where contact actually reads; differences are fixed,
  not explained away.
- **Picture identical across mixes:** if several audio mixes ship
  (song only, narrated, muted-safe), the picture track is the same
  approved frames in each — verified, not re-rendered per mix.
- **Resume, don't restart:** an interrupted render resumes only
  the missing ranges with identical settings; approved reels are
  never silently re-rendered with different parameters.
- **Phone check:** final master watched muted and with sound, at
  phone size, start to finish, by someone who did not build it.

Record every check in the render-check sheet. A check nobody wrote
down did not happen.

## 8. Failure table

| Failure | Cause | Fix |
|---------|-------|-----|
| Eye searches at a join | No traveller, or handoff unmatched | Name the traveller; match exit/arrival position, size, speed |
| Film feels like braking | Every key eases to rest | Give keys explicit carry-through velocity |
| Landings drift late | Per-beat rounding accumulated | Round once from absolute beat number |
| Arrival unreadable | Settle given no frames | Budget settle frames; cut travel, not landing |
| Scenes feel like templates | Same handoff type repeated | Vary transfer type per join |
| Pretty frames, no story | Three actions competing | Cut to the one action; traveller gets a verb per scene |
| Join pops on re-render | Values accumulated per frame | Sample everything from absolute film time |
| UI looks fake | Invented interface | Real screenshots or faithful rebuild, with permission |

## 9. Pass/fail QC

The film passes only if all are true:

- [ ] One action, one traveller with a verb in every scene, final
      hold designed first
- [ ] Every join is a planned handoff (or a marked deliberate cut)
      with matched exit/arrival values in the sheet
- [ ] All motion sampled from one absolute film clock; no private
      timers, no accumulated steps
- [ ] Hero landings settle on planned beats, frame-audited
- [ ] Four-second exercise passed before scene work began
- [ ] Reels approved individually; joins stepped through at full
      size; master constant frame rate, frame counts verified
- [ ] Picture identical across audio mixes; resume ranges only
- [ ] Real interface represented honestly; text typeset, readable
      at phone size, clear of caption band
- [ ] Watched muted and with sound on a phone by a fresh viewer

Any unchecked box is a fail with a named fix, not a judgement call.

Templates: [journey-sheet-template.md](journey-sheet-template.md),
[render-check-template.md](render-check-template.md).
