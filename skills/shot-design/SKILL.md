---
name: shot-design
description: Design each shot before generating — shot size, angle, movement, lens feel, and composition chosen for what AI video survives, not what a real camera could do. Use when writing a shot list or a generation prompt.
---

# Shot design

Use this skill after the beat list is locked and before generating,
whenever you decide *how* a beat is photographed: how big the
subject is in frame, from where, with what movement, and what else
shares the frame. On a real set those choices are cheap to change;
in generated video each is baked into a paid generation, and some
corrupt almost every time. Shot design is therefore two jobs at
once: classic visual storytelling (size, angle, composition) and a
survival discipline that picks the version of each shot the
generator can hold for ten seconds (see
[credit-saver](../credit-saver/)). A shot that cannot be stated in
one line — size, angle, movement, one action — is not designed
yet; it is a hope with a prompt attached.

## One shot, one size, one angle, one move

The governing rule: **each clip gets exactly one shot size, one
camera angle, and at most one camera movement.** Clips survive
when frame geometry is stable enough for the model to keep the
subject the same subject from first second to last. Every change
of size, angle, or direction inside one generation asks the model
to re-invent the subject mid-clip — where faces drift, proportions
stretch, subjects duplicate, and geography resets. When the story
needs a different size or angle, that is not a longer prompt; it
is the next clip, chained from this one's end frame (see
[continuity-supervisor](../continuity-supervisor/)). Cutting is
free and exact; morphing inside a generation is neither.

## The shot size ladder

Size is how much of the subject fills the frame, and the fastest
signal of what the viewer should feel: distance, intimacy, or
detail. Design the sequence as movement up and down this ladder,
not as unrelated framings.

| Size | Frame contains | What it is for in generated video |
|------|----------------|-----------------------------------|
| Extreme wide (EWS) | Subject small in a large place | Scale, geography, journey, loneliness. Very forgiving: detail never resolves, so corruption has nothing to grab. Opens acts and locations. |
| Wide / full (WS) | Whole subject, head to toe / full vehicle | Subject-in-place and full-body action; the workhorse establishing size, still forgiving of face and hand detail. |
| Medium wide (MWS) | Knees up / most of vehicle | Action with context: walking, working, driving past. Balances readability and safety. |
| Medium (MS) | Waist up | Conversation, performance, decision. Face readable, so identity lock matters; hands usually small enough to survive. |
| Medium close-up (MCU) | Chest up | Reaction and dialogue; the largest size most faces survive reliably, and the default for a speaking character. |
| Close-up (CU) | Head and shoulders / one detail fills frame | Emotion, realisation, the telling detail. High risk: skin, eyes, teeth resolve and can drift. Earn it, keep it short. |
| Extreme close-up (ECU) | Eyes, a hand, a key turning | One fact, maximum weight. Highest risk, most likely to grow hallucinated text or merged detail; brief insert, often safer as a still or code-rendered shot. |

Rules for the ladder:

- **One size per clip.** A clip starting wide and ending close is
  a zoom or dolly whether you called it one or not — design it as
  a move (below) or split it into two clips.
- **Cut sizes, do not zoom between them.** Cutting wide to medium
  close-up is how film grammar creates emphasis, and each side of
  the cut is a stable, survivable generation. A slow zoom spends
  the whole clip in transition, exposes every intermediate frame
  to drift, and reads as surveillance footage.
- **Step, don't teleport.** One or two rungs between adjacent
  shots reads as intentional tightening or release. Extreme wide
  to extreme close-up and back every shot reads as randomness,
  unless the contrast is the point (scale shock, the detail that
  explains the wide).
- **Wider is safer, and that is a design tool.** When a subject
  keeps corrupting — rear badging, hands, crowd faces — one rung
  wider usually fixes it without changing the story, because
  corruption needs resolved detail. Reach for distance before new
  adjectives (see [credit-saver](../credit-saver/)).
- **Size carries the beat.** Check the size sequence against the
  beat list: tightening for rising stakes or intimacy, widening
  for release, geography, or a breather. A run of identical
  mediums is the visual form of equivalent beats (see
  [pacing](../pacing/)).

## Camera angle: where the viewer stands

Angle is the viewer's relationship to the subject. Choose it for
what it says, then lock it for the sequence so the relationship
does not wobble shot to shot.

| Angle | Says | Generation notes |
|-------|------|------------------|
| Eye-level | Neutral, equal, honest. The default. | Safest for faces and identity; the reference still usually lives here. |
| Low angle | Power, scale, menace, heroism; sky replaces cluttered background. | Flattering to vehicles and architecture; faces distort sooner — keep low-angle faces wider or briefer. |
| High angle | Subject small, vulnerable, observed, or placed in a geography to read. | Good for maps of movement (switchbacks, crowds from above); roofs and panel colours shift in close aerials, so stay high and wide. |
| Overhead / top-down | Pattern, ritual, fate; subject as a piece on a board. | Graphic, but proportions stretch and markings appear. Short, wide, rarely for identity-critical subjects. |
| Dutch (tilted) | Unease, instability, a world off-balance. | Once, on purpose, for the moment that tips. Generators may keep increasing tilt; lock the horizon description, keep it short. |
| Over-the-shoulder | "You are here, with them." | Exterior over-the-shoulder survives; true interior POV is the most failure-prone framing known (below). |

**Angle locks.** Identity survives from the angles it was locked
at. If approved stills are front three-quarter and profile at eye
level, a sequence demanding low rear three-quarter close-ups is
asking for a different, unapproved subject. Write allowed angles
into the continuity lock, shoot inside them, and treat a new angle
as a new lock decision — approve a still there first (see
[continuity-supervisor](../continuity-supervisor/)). Angle and
light direction together define how a face or car reads, so
change one at a time between shots, never both, or the cut feels
like a different day.

## Camera movement — and its corruption risk

Movement is where generated video most often dies, because a
moving camera continuously reveals geometry the model must invent
consistently. Rank every planned move by risk before it reaches a
prompt.

| Move | Effect | Risk | Guidance |
|------|--------|------|----------|
| Locked-off | Subject moves, world holds still; honesty, tension, comic timing | Lowest | The default. If the action is interesting, a locked frame shows it best and survives longest. |
| Pan | Follows action, reveals space beside subject | Low–medium | Slow, one direction, modest arc. Fast pans smear detail and invite new objects at the edge. |
| Tilt | Reveals height, scale, a face lifting | Low–medium | Short only; a long tilt is a geography change. |
| Dolly / push-in | Growing intimacy or dread | Medium | One slow push, subject centred, nothing combined. It ends at a size you could have cut to — ask whether the cut is better. |
| Pull-back | Reveal, release, "see where we are" | Medium | What enters frame is invented; keep the revealed space simple. |
| Tracking | Journey, companionship, speed with stability | Medium | Side tracking at matched speed is a generated-video strength, especially for vehicles. Simple background, constant distance. |
| Crane / rising | Lift into scale or freedom; act-ending move | Medium–high | Height, angle, and size change at once. Slow, wide, short — or cut to a higher locked shot. |
| Orbit / arc | Sculptural, heroic, "admire this" | High | The classic failure: the far side is invented mid-move, identity and badging morph, background resets. Short partial arcs, or cut to a second locked angle. |
| Handheld | Urgency, documentary truth, panic | High | Generators exaggerate shake into wobble. "Subtle handheld, mostly steady", or add shake in the edit where it is free and exact. |
| Interior POV push-in | Immersion inside a cabin/cockpit/room | Highest | Dashboards, hands, controls melt. Exterior tracking tells the same story; interior only as locked-off wide. |

Hard rules:

- **One move per clip, maximum.** Orbit plus push-in plus pan in
  one prompt is the most reliable failure mode in AI video.
  Multi-transition prompts compound; chain single-move clips.
- **Rear views stay wide.** A detailed rear view of a vehicle or
  product grows hallucinated badging and lettering on blank
  panels, whatever the prompt says, whenever the rear resolves in
  detail. Shoot rear chases further back, favour front and side
  angles for detail, trim the seconds where text appears.
- **A move must earn its risk.** If it only changes size or angle,
  cut. Moves earn it when the *travelling* is the feeling:
  tracking with a journey, pushing in as a decision forms, pulling
  back as scale lands.
- **Describe the move mechanically.** "Camera locked on a tripod,
  subject crosses frame left to right" survives; "cinematic
  dynamic camera work" invites invention. Name rig, direction,
  and speed, and state what does *not* move.

### Safe alternatives

| You wanted | Shoot instead |
|------------|---------------|
| Orbit hero shot | Two locked angles cut on the beat, or a short slow partial arc, wide |
| Interior POV driving | Exterior side tracking at matched speed; interior as locked-off wide insert only |
| Close rear chase | Wider rear chase from further back; detail from front/side |
| Zoom into a face | Cut medium to medium close-up; hold the closer shot still |
| Handheld chaos | Locked or slow-tracking generation; shake added in the edit |
| Crane reveal | Cut from subject-level wide to high locked wide; let the cut lift |
| Whip pan between speakers | Straight cut on the line turn; sound carries the energy |
| Long unbroken travelling take | Chained single-move clips joined on motion, end frame to start frame |

## Lens language in prompts

Generators have no lenses, but strong associations with the
words. Use lens language for a *feel*, not pretend exact optics —
and keep the feel consistent within a sequence, because a subject
rendered wide-angle in one shot and telephoto in the next looks
like two subjects.

- **Wide feel (16–28mm language):** exaggerated depth, near
  objects loom, edges stretch, space vast or unstable. Scale,
  interiors, scale-shock hooks. Faces near the edge distort; keep
  them central and not too close.
- **Normal feel (35–50mm language):** proportions as the eye
  expects; the neutral default and safest for identity.
- **Telephoto feel (85–200mm language):** compressed layers,
  background stacked behind the subject, subject isolated against
  scenery. Vehicles against mountains, faces against crowds;
  keep some foreground or midground so it does not flatten into a
  cut-out.
- **Depth of field:** "shallow depth of field, background softly
  blurred" isolates the subject and hides background corruption —
  often a free quality upgrade. "Deep focus, everything sharp"
  is honest for travel and establishing shots, but every sharp
  background detail can invent text, faces, signage. Choose per
  shot, on purpose.
- **Consistency beats correctness.** One lens feel per sequence,
  written into the lock verbatim, varied only at act or location
  changes where a new visual chapter is intended.

## Composition inside the frame

- **Rule of thirds as a starting grid.** Subject on a third, eyes
  or horizon on a horizontal third — unless symmetry is the
  statement (centred is confrontational, ceremonial, or comic;
  all legitimate, none accidental).
- **Headroom and lead room.** Space above a head proportional to
  shot size; more space in front of a moving or looking subject
  than behind it, or it feels trapped or already gone. State
  placement explicitly ("subject left of frame, open road ahead
  to the right") — centred-by-default is the model's habit, not a
  decision.
- **Foreground, midground, background.** One layer is a portrait;
  three are a place. A foreground element the subject passes
  (posts, branches, doorframe) creates parallax and speed even in
  a locked shot; midground holds the action, background holds
  geography and light. Keep foreground simple and soft so it
  reads as depth, not a new subject.
- **One subject reads first.** At phone size, in one glance, the
  viewer must know what to look at. If two elements compete —
  subject and sign, face and crowd, car and second car — one is
  redesigned, dimmed, blurred, or removed. The never-appears list
  is part of composition, not just continuity.
- **Caption band and vertical safe zones.** With big captions or
  a 9:16 reframe, the lower third and platform UI zones are not
  composition space. Keep faces, action, and payoff in the upper
  two-thirds, and design horizontal masters to survive a centre
  crop (see [vertical-framing](../vertical-framing/)). Decide
  before generating; a perfect frame with the subject behind the
  caption band is a failed shot.

## Coverage: how many shots a beat needs

Every angle is a separate paid generation with its own drift
risk, so coverage is planned lean and each shot earns its place.

- **Master plus inserts (the default).** One wide or medium-wide
  master establishing place and full action, plus one or two
  inserts (closer reaction, detail, hands *near* — not gripping —
  a prop) for emphasis and edit points. The master carries
  continuity; inserts are short, so their risk is contained.
- **Single hero shot.** When one image *is* the beat — scale
  shock, reveal, the one intentional stop — design one shot
  perfectly, approve its still, and spend attempts there instead
  of on coverage nobody will cut to.
- **Shot/reverse-shot limits.** Classic dialogue coverage doubles
  the drift surface: two faces, two backgrounds, two light
  directions that must agree. Prefer a two-shot master, singles
  against simple backgrounds, or one speaker on camera with the
  listener as a brief insert. If reverse angles are essential,
  lock both backgrounds and light directions first and stay at
  medium or wider.
- **Screen direction and the 180-degree rule.** Pick the axis of
  movement or conversation and stay on one side across clips: a
  vehicle travelling left-to-right must still travel left-to-right
  in the next shot, or the journey reverses. Write direction into
  every spec ("crosses frame left to right", "looks frame-right")
  and check it at joins; generators do not remember your axis
  between clips, so the shot list must (see
  [continuity-supervisor](../continuity-supervisor/)).
- **Eyeline.** Where a subject looks tells the viewer where the
  next shot lives: a look frame-right cuts to what is on the
  right, at matching height. Mismatched eyelines are the
  cheapest-looking error in generated dialogue and the easiest to
  prevent on paper.
- **Spares are coverage too.** Planned safe angles (wide
  establishing, detail pass-by, silhouette reaction) fill slots
  when a hero shot fails, instead of forcing an emergency
  regeneration (see [credit-saver](../credit-saver/)).

## Writing the shot spec into the prompt

Fixed order, so nothing is forgotten and the model meets the most
important facts first. Lock text (identity, wardrobe, environment,
light, never-appears) stays verbatim; the shot spec is what
changes per clip.

1. **Subject** — who/what, with the identity lock.
2. **Action** — one action, already underway at frame one where
   the beat allows (enter late; see [pacing](../pacing/)).
3. **Shot size** — named from the ladder, with subject placement.
4. **Angle** — eye-level/low/high, side of the axis, screen
   direction of travel or gaze.
5. **Movement** — the one move, mechanically described, or
   "camera locked off" said out loud; silence invites invention.
6. **Lens feel and depth** — wide/normal/telephoto, shallow/deep.
7. **Light** — direction and quality, from the act's light lock.
8. **Environment** — place, foreground/midground/background,
   caption-band clearance.
9. **Exclusions** — no text, no badging, no extra people, no
   second subject.

Two state fields close every spec, because clips chain:
**start motion state** (how the subject moves in frame one —
already at speed, mid-stride, door half-open) and **end motion
state** (final frame, which becomes the next clip's start).
Design the pair together; a clip opening from rest after one that
ended in motion breaks the journey even if both are perfect alone.
One action per clip: if the spec needs "and then", it is two
shots. In a studio workflow this spec is the camera director's
per-shot document, checked against the locked shot list before
generation (see [studio](../studio/)).

## Shot list workflow

1. Start from the beat list: one beat, one clip, one line (see
   [pacing](../pacing/)).
2. Assign each beat a size; read the size column alone — it must
   tighten, widen, and breathe on purpose.
3. Assign angle and screen direction; mark the axis for any
   journey or conversation; no shot crosses it unknowingly.
4. Assign movement from the risk table; replace high-risk moves
   with safe alternatives or budget them with planned spares.
5. Add lens feel, composition notes, caption-band clearance.
6. Write start/end motion states; each end state equals the next
   start state.
7. Write every shot's fallback before generating — wider size,
   locked angle, insert, spare. No fallback means a panic
   regeneration at full price later.
8. Approve stills for hero, close, and new-angle shots; generate
   in setup batches while locks are loaded (see
   [credit-saver](../credit-saver/)).

## Common failures

| Failure | Symptom | Fix |
|---------|---------|-----|
| Multi-move prompt | Orbit + push + pan; subject morphs mid-clip | One move per clip; chain by end frame |
| Zoom instead of cut | Whole clip in transition, drift, surveillance feel | Cut between sizes; dolly only when travelling is the feeling |
| Close rear view | Hallucinated badging on blank panels | Rear wider/further back; detail front/side; trim text seconds |
| Interior POV push-in | Dashboard, hands, controls melt | Exterior tracking; interior locked-off wide or not at all |
| Orbit hero shot | Far side invented, identity changes halfway round | Two locked angles cut on the beat, or short partial arc, wide |
| Same size every shot | Flat, slideshow feeling at any pace | Design the size column: tighten for stakes, widen for release |
| Teleporting sizes | EWS → ECU → EWS with no intent | Step one or two rungs; jumps only as deliberate contrast |
| Crossed axis | Vehicle or gaze reverses between clips | Screen direction in every spec, checked at joins |
| Subject behind captions | Face or payoff hidden by caption band | Compose for band and 9:16 safe zones before generating |
| Two competing subjects | Eye cannot land at phone size | One subject first; blur, dim, or remove the rival |
| Motion-state break | Clip ends at speed, next opens from rest | Start/end states designed as a pair, chained |
| Unlocked new angle | Face/car reads as a different subject | Approve a still at the new angle; add to lock first |
| Handheld wobble | Geometry rolls, subject swims | Generate steady, add shake in the edit |

## Shot design QC (pass/fail)

On paper before generating, then again on the landed clips:

- [ ] Every clip: one size, one angle, at most one move, one
      action, stated in one line.
- [ ] Size column tightens/widens on purpose; no identical-size
      runs, no unmotivated jumps.
- [ ] Angles inside the identity lock; new angles have approved
      stills before generations.
- [ ] Every move risk-ranked; orbit, interior POV, close rear,
      and handheld replaced or budgeted with spares.
- [ ] Rear views wide enough that panels never resolve; detail
      from front and side.
- [ ] Lens feel and depth consistent within each sequence, in
      the lock verbatim.
- [ ] Each frame reads at phone size in one glance: one subject
      first, lead room, proportional headroom, depth layers where
      place matters.
- [ ] Faces and payoffs clear the caption band and 9:16 zones.
- [ ] Coverage lean: master plus inserts, or one hero shot;
      reverse angles only with both sides locked.
- [ ] Screen direction and eyelines agree across every join.
- [ ] Start motion state matches previous end state throughout.
- [ ] Written fallback for every shot before its first generation.
- [ ] Landed clips: movement as spec'd, size holds, no drift, no
      second subject, no invented text — or the fallback fires
      instead of a hopeful regeneration.

Ships with `shot-list-template.md` — the per-shot spec table
(beat, size, angle, movement and risk, lens feel, action,
start/end motion state, prompt block in fixed order, fallback)
plus size-column, axis, and QC checks, filled in before
generation.
