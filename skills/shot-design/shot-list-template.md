# Shot list — <episode / video title>

Fill this in after the beat list locks and before generating (see
[shot-design](SKILL.md)). One beat, one clip, one size, one angle,
at most one camera move, one action. If a row needs "and then",
split it into two shots and chain them.

## Sequence locks (copy verbatim into every prompt)

- **Identity / subject lock:** <who/what, wardrobe, colours — exact
  wording reused unchanged>
- **Environment lock:** <place, set, geography>
- **Light lock per act/location:** <direction and quality>
- **Allowed angles:** <e.g. eye-level front three-quarter, side
  profile; new angle = approve a still first>
- **Lens feel for the sequence:** wide / normal / telephoto;
  depth: shallow / deep focus
- **Never appears:** no text, no badging/logos, no extra people,
  no second subject, <add production-specific exclusions>
- **Caption band / vertical safe zone:** <lower third reserved;
  faces and payoff in upper two-thirds; 9:16 centre-crop safe:
  yes / no>
- **Axis / screen direction:** <journey travels left to right;
  speaker A looks frame-right, B frame-left — never crossed>

## Shot list

Movement risk: locked-off = lowest; pan/tilt = low–medium;
dolly/pull-back/tracking = medium; crane = medium–high;
orbit/handheld = high; interior POV push-in = highest. Replace
high-risk moves with the safe alternative or budget a spare.
Rear views stay wide so panels never resolve into hallucinated
badging.

| Shot | Beat (one change) | Size | Angle | Movement (risk) | Lens feel | Action (one, underway at frame 1) | Start motion state | End motion state | Fallback if it fails |
|------|-------------------|------|-------|-----------------|-----------|-----------------------------------|--------------------|------------------|----------------------|
| 01 | | EWS / WS / MWS / MS / MCU / CU / ECU | eye / low / high / overhead / dutch | locked / pan / tilt / dolly / pull-back / tracking / crane / orbit / handheld | wide / normal / tele; shallow / deep | | | | wider / locked / insert / spare angle |
| 02 | | | | | | | | | |
| 03 | | | | | | | | | |
| 04 | | | | | | | | | |
| 05 | | | | | | | | | |
| 06 | | | | | | | | | |
| 07 | | | | | | | | | |
| 08 | | | | | | | | | |

Checks on the table before generating:

- Size column read alone: tightens for stakes/intimacy, widens for
  release/geography; no run of identical sizes; no unmotivated
  jumps of more than two rungs.
- Every end motion state equals the next shot's start motion
  state; no clip opens from rest after one that ended in motion.
- Screen direction and eyelines agree at every join; the axis is
  never crossed.
- Coverage is lean: master plus inserts, or one hero shot;
  shot/reverse-shot only with both backgrounds and light locked.
- Every row has a fallback written before its first generation.

## Prompt block per shot (fixed order)

Copy the locks verbatim; only the shot spec changes. Order:
subject → action → shot size and placement → angle and screen
direction → movement (or "camera locked off", said out loud) →
lens feel and depth → light → environment
(foreground/midground/background, caption-band clearance) →
exclusions.

### Shot 01

```text
<subject + identity lock>, <one action, already underway>,
<shot size, subject placement in frame, lead room>,
<angle, side of axis, direction of travel/gaze>,
<camera movement, mechanically described — rig, direction, speed;
or camera locked off>,
<lens feel, depth of field>,
<light direction and quality>,
<environment: foreground / midground / background>,
no text, no badging, no extra people, no second subject.
Start: <motion state frame 1>. End: <motion state final frame>.
```

### Shot 02

```text
<same fixed order>
```

<Copy the block per shot. Hero, close-up, and new-angle shots:
approve a still first, then animate it.>

## Known-risk shots and spares

| Shot | Risk (orbit / interior POV / close rear / close-up / handheld) | Safe alternative considered | Spare planned | Attempts budget |
|------|----------------------------------------------------------------|-----------------------------|---------------|-----------------|
| | | | | |

Rule: a shot past 3 attempts is redesigned (wider, locked,
different angle), not re-rolled — see
[credit-saver](../credit-saver/).

## Shot design QC

- [ ] One size, one angle, at most one move, one action per clip
- [ ] Size column designed; angles inside the identity lock
- [ ] High-risk moves replaced or budgeted with spares; rear views
      wide, detail from front/side
- [ ] Lens feel consistent within the sequence
- [ ] Each frame reads at phone size: one subject first, lead
      room, headroom, depth layers where place matters
- [ ] Faces/payoffs clear the caption band and 9:16 safe zones
      (see [vertical-framing](../vertical-framing/))
- [ ] Screen direction, eyelines, and motion states agree across
      joins (see [continuity-supervisor](../continuity-supervisor/))
- [ ] Beat count = shot count (see [pacing](../pacing/))
- [ ] Fallback written for every shot before generating
- [ ] Landed clips checked: movement as spec'd, size holds, no
      drift, no second subject, no invented text
