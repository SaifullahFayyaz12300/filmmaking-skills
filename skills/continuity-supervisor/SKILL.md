---
name: continuity-supervisor
description: Keep characters, wardrobe, light, environment, and motion continuous across a sequence of AI-generated clips. Use when a sequence spans multiple generated clips.
---

# Continuity supervisor

Use this skill when a video is assembled from many short generated clips and
must read as one continuous piece — a journey, a performance, a scene. The
supervisor's job is to remember the past so every new clip matches it.

## The continuity lock

Before production, write a lock sheet and treat it as law:

- **Subject** — exact appearance: model, color, trim, wardrobe, distinguishing
  details. Also list what must *never* appear (badging, text, logos, extra
  people, other vehicles).
- **Environment** — location, geography, set dressing, season, weather.
- **Light** — time of day and its progression across the piece (dawn to night
  is a progression; note which act gets which light).
- **Camera language** — allowed angles and moves. Single-angle, locked-off or
  single smooth moves survive generation; multi-transition prompts (orbit
  plus push-in plus pan in one clip) are the top failure mode.
- **Motion state** — if the subject is moving at the end of a clip, the next
  clip must open already moving at the same speed and direction. Never cut
  from motion to a standing start unless the stop is intentional and shown.

## Rules that keep a sequence honest

1. **Continuous action is the default.** If the story is a journey or a
   performance, it does not stop between clips. Allow exactly the stops the
   script names — no accidental ones — and show decelerating in and pulling
   away out.
2. **End-frame chaining.** Each clip starts from the previous clip's final
   frame (or a verified still of it), so position, light, and set carry over.
3. **One geography.** The road, room, or stage does not change shape between
   clips. If a clip's background contradicts the lock, reject the clip even
   if the subject is perfect.
4. **Angle discipline.** Know which angles your generator corrupts. Detailed
   rear views of vehicles grow hallucinated badging text; close aerials turn
   colored roofs black; interior POV is the most failure-prone angle of all.
   Shoot problem angles wider, higher, or not at all.
5. **Verify stills before animating.** A clean, checked still animated into a
   clip beats a text-only generation for hero shots. Check the still at full
   resolution for text, extra limbs, and wrong details first.

## Checking a new clip

Compare against the lock, in this order:

1. Subject identity — same face/model/wardrobe, no added text or logos.
2. Light and time of day match the act.
3. Environment matches; nothing new appeared, nothing vanished.
4. Motion state matches the previous clip's ending.
5. No duplicates — one subject, unless the script says otherwise.

A clip that fails any check is regenerated or trimmed to its clean seconds.
Never average two wrongs into the edit and hope nobody notices; viewers
notice continuity breaks before they notice anything else.

## Reference photos

The lock says what must stay true; reference stills are how you prove
it and how you make the generator produce it. Before production,
capture and approve one clean reference per thing that must not
change — character (front, three-quarter, profile, full body),
wardrobe and its story states, set and reverse angle, hero props at
story scale, vehicle from the angles and distances actually shot
(including roof for aerials and the blank rear at chase distance),
and one still per act's light. Check every reference at full
resolution before approving it: a reference carrying hallucinated
text, a drifted face, or the wrong trim reproduces its error in
every clip that uses it. Name and version references
(`ref_<subject>_<view>_<state>_<light>_v<n>.png`), attach the single
matching still to each prompt alongside the verbatim lock block,
animate verified stills for hero shots, chain from the previous
clip's final frame, and QC new clips against the reference set
side-by-side — never against memory. Re-shoot references when the
lock changes, a new angle or light enters the shot list, or the same
reference fails QC twice; never mid-sequence just to improve a
subject that is already continuous. The full per-subject checklist,
naming/filing rules, re-shoot triggers, prompt/QC usage, and failure
modes (poisoned reference, angle/light/state gaps, stale references,
reference soup, scale drift) are in `reference-photo-checklist.md`.

## The log

Keep a shot log: shot number, prompt used, take accepted, trims applied,
known defects kept on purpose. When a defect is consciously kept (a mark
visible for two seconds), record the decision so it is not re-litigated
every review.

Ships with `continuity-lock-template.md` (the lock sheet, with the verbatim
prompt block), `shot-log-template.md` (per-shot prompt, take, trims,
continuity check, and defects kept on purpose), and
`reference-photo-checklist.md` (what reference stills to capture per
character/wardrobe/set/prop/vehicle/light, naming, re-shoot triggers,
and how to use them in prompts and QC).
