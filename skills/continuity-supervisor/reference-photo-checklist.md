# Reference-photo checklist — <project>

The continuity lock says what must stay true; reference stills are how
you prove it and how you make the generator produce it. Capture (or
generate, then verify) this set **before** production, check every
still at full resolution, and treat the approved set as law alongside
the lock sheet. A reference that is itself wrong — hallucinated text,
a changed face, the wrong trim — will faithfully reproduce its error
in every clip that uses it, so the checking below is not optional.

Rule of thumb: one clean reference per thing that must not change,
shot from the angles the film will actually use. A reference from an
angle you never shoot does not protect the angle you do.

## Per character

- ☐ Face, front, neutral expression, even light — identity anchor.
- ☐ Face, three-quarter left and right — the angles dialogue is
  actually shot from; generators drift identity fastest off-axis.
- ☐ Profile (the side the camera favours, both if it orbits).
- ☐ Full body in the locked wardrobe, front and back — silhouette,
  proportions, shoe/hem details the close-ups never show.
- ☐ Hands at rest and holding the character's recurring prop, if
  hands appear — finger count and jewellery are classic drift points.
- ☐ Hair from behind and above if aerial/high shots are planned.
- ☐ The signature expression/moment (the look the audience will
  remember), so performance references match the casting decision.

## Per wardrobe

- ☐ Each outfit as worn, full length, front/back/side.
- ☐ Fabric and pattern close-up — stripes, checks, logos, and text on
  clothing are where generators invent lettering; if the lock says
  "no text", the reference must show none.
- ☐ State variants the story needs: dry/wet, clean/damaged, jacket
  on/off — one reference per state, never ask a prompt to improvise
  the transition state.
- ☐ Accessories in place (hat, glasses, watch, bag) and the same
  frame without them, if they come off on screen.

## Per set / location

- ☐ Wide establishing still from the master camera position.
- ☐ Reverse angle — what the camera sees looking back; backgrounds
  contradict the lock most often in reverses nobody referenced.
- ☐ Each recurring background wall/zone behind dialogue positions.
- ☐ Dressing details that must not move: signs (text-free if the lock
  says so), furniture, window/door positions, practical lights.
- ☐ The set empty of characters — lets you check a generated
  background against geography without the subject distracting you.
- ☐ Geography anchors for journeys: the road/room shape, landmarks in
  order, which side the water/cliff/wall sits on. One geography, all
  clips.

## Per prop

- ☐ Hero prop alone, clean background, every side the camera sees.
- ☐ Prop in hand / in place at story scale — relative size is the
  first thing to drift (a phone becomes a tablet).
- ☐ State variants: full/empty, open/closed, intact/broken, lit/unlit.
- ☐ Any surface that carries text, numbers, or a screen — decide
  blank vs legible in the lock, and reference exactly that. Detailed
  readable surfaces are where hallucinated lettering breeds.

## Per vehicle / subject machine

- ☐ Front three-quarter, side profile, rear three-quarter — from the
  distances the film shoots. Detailed rear views grow hallucinated
  badging text; reference the rear at the widest framing you will
  actually use, keep it blank in the reference, and shoot rear chases
  wide enough that the panel stays blank.
- ☐ Roof/top view if any aerial or high shot is planned — coloured
  roofs turn black in close aerials without a top reference.
- ☐ Wheels, trim, colour panels, and every distinguishing detail the
  lock names; also the "never appears" list verified absent (badging,
  plates, logos, extra mirrors/lights).
- ☐ Interior only if interior shots are truly planned — it is the
  most failure-prone angle; a reference does not make it safe, it
  only makes failures easier to spot.
- ☐ Subject in motion state references: parked, rolling, and the one
  intentional stop if the script has one — motion state must carry
  across cuts, and the stills set the speed/direction to match.

## Per light / time of day

- ☐ One reference per act's light: dawn, morning, noon, golden hour,
  dusk, night — same subject, same framing, only the light changes,
  so light progression is checked against pictures, not adjectives.
- ☐ Direction of light per location (which side shadows fall) for
  each time block; a reversed shadow reads as a different place.
- ☐ Practicals/night sources: headlights, lamps, neon, moonlight —
  colour and falloff locked before night shots are generated.
- ☐ Weather states the story uses (clear, overcast, rain, snow) on
  the same framing.

## Naming and filing

Name files so a prompt, a shot log row, and a QC note can all point
at the same still without ambiguity:

```
ref_<subject>_<view>_<state>_<light>_v<version>.png
ref_hero_front_neutral_day_v1.png
ref_car_rear-wide_blank_dusk_v2.png
ref_set-kitchen_reverse_empty_night_v1.png
```

- One folder per subject (`refs/hero/`, `refs/car/`, `refs/set/`),
  approved stills only — rejects go to `refs/rejected/` with the
  reason in the filename or log, never mixed into the approved set
  where a tired 2 a.m. generation picks the wrong one.
- Version, never overwrite: a replaced reference gets `v2`, and the
  shot log records which version each accepted clip used. Clips made
  from `v1` do not silently become wrong when `v2` lands; they become
  a known, logged decision.
- Keep the original resolution. A downscaled reference hides exactly
  the text/finger/trim defects you are checking for.

## When to re-shoot (regenerate) a reference

- The lock changes: new wardrobe, recast character, repainted vehicle,
  moved set dressing. Every reference showing the old state is stale
  the moment the lock changes — re-shoot before generating, not after
  a clip exposes it.
- A clip fails QC for identity/detail drift twice from the same
  reference: the reference is probably ambiguous (soft focus, odd
  angle, cluttered background). Replace it with a cleaner, more
  frontal, more evenly lit still instead of fighting it with prompts.
- A new angle enters the shot list (first aerial, first reverse,
  first night shot): capture that view's reference before the shot,
  not from the shot's failed takes.
- Light moves to a new act: the first clip of the act sets the light
  reference for the rest of the act — approve that still explicitly.
- Never re-shoot mid-sequence to "improve" a subject that is already
  continuous. A better-looking reference that changes the face is a
  continuity break with good production values.

## Using references in prompts and QC

1. **Prompt side:** attach the one reference that matches the shot's
   subject, view, state, and light — not the whole folder. Multiple
   conflicting references average into drift. Paste the lock block
   verbatim alongside it; the picture shows, the words forbid
   ("never appears" list).
2. **Hero shots:** animate the verified still itself rather than
   generating from text — a checked still animated beats a text-only
   generation for the shots the audience studies.
3. **Chaining:** each clip starts from the previous clip's final
   frame; file that frame as a temporary reference
   (`chain_shotNN_end.png`) so the next prompt and the QC check share
   the exact same starting picture.
4. **QC side:** compare the new clip against the reference set, not
   against memory — subject identity, wardrobe/trim, set geography,
   light direction, motion state, and the never-appears list, in
   that order. Side-by-side at full resolution for hero shots; a
   thumbnail comparison passes defects the audience will catch.
5. **Log it:** shot log records reference filename + version per
   accepted take, so a regeneration months later starts from the
   same still, not a similar one.

## Failure modes this checklist exists to catch

- **Poisoned reference:** hallucinated text/badging, extra fingers, or
  a wrong detail baked into the approved still, then reproduced
  faithfully all film. Caught only by full-resolution checking before
  approval.
- **Angle gap:** front reference approved, film shoots three-quarter
  and rear — identity and badging drift where no reference governs.
- **Light gap:** day references only; dusk/night clips invent their
  own colour and shadow direction per clip.
- **State gap:** dry/clean reference, story needs wet/damaged — each
  clip improvises a different damage pattern.
- **Stale reference:** lock changed, folder didn't; old and new states
  alternate across the cut.
- **Reference soup:** five stills attached to one prompt, generator
  averages them into a sixth subject that matches none.
- **Scale drift:** prop referenced alone, never in hand — size
  changes shot to shot.
