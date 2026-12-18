---
name: salvage-editor
description: Rescue usable film from flawed AI generations instead of regenerating — triage grades, clean-second trims, repair and cover techniques, salvage economics. Use when a generated clip is broken but partly usable.
version: 0.1.0
---

# Salvage editor

Use this skill in the minutes after a generation comes back wrong.
Almost no generated clip is uniformly good or uniformly ruined:
eight clean seconds hide inside a ten-second clip whose tail melts,
a perfect performance sits under one hallucinated sign, a flawless
wide shot carries a broken hand at the frame edge. The two reflexes
— ship it and hope, or delete it and regenerate — are both expensive.
Shipping visible damage costs trust; regenerating costs credits,
time, and often the one take whose identity, light, and motion
actually matched its neighbours. Salvage is the third option, done
with discipline: grade the damage, keep the clean seconds, repair
what repair can honestly fix, cover what it cannot, and regenerate
only what is truly dead.

Universal: any film, genre, medium (generated clips, code-rendered
video, 2D/3D animation, live or stock footage, stills), format, and
any model or user. The techniques are edit-room techniques, not
model tricks, so they survive every model change. Log every
decision: [salvage-log-template.md](salvage-log-template.md).

Where this skill sits: [`vision-editor`](../vision-editor/) finds
the broken seconds and decides the cut; [`credit-saver`](../credit-saver/)
owns the overall budget. Salvage-editor is the repair toolbox and
the triage economics between them — given a defect report and a
price, what exactly do you do to this clip, in what order, and when
do you stop and regenerate instead?

## The one rule

**Salvage must be invisible, or it is not salvage.** A repair the
audience can see — a smeared blur patch, a freeze that reads as a
glitch, a crop that beheads the composition, a loop that visibly
breathes — is not a saved clip; it is a defect with extra steps.
Every technique below is judged by one test: at phone size, muted,
at full speed, in sequence with its neighbours, does anything look
wrong? If yes, the clip drops a grade. If no grade survives that
test, the clip is dead and regeneration is the honest price.

## Triage grades

Grade every flawed clip before touching it. The grade decides the
toolbox; arguing about techniques before grading is how an hour of
masking gets spent on a clip that needed a two-second trim.

| Grade | Meaning | Decision rule |
|---|---|---|
| **Clean** | No defect in the seconds the edit needs | Use as planned; do not "improve" it |
| **Trim-salvageable** | Defect lives outside a usable clean range (head, tail, or a middle island) | Keep the clean range if it covers the beat; trim inside defect onset |
| **Repair-salvageable** | Defect inside the needed range, but small, peripheral, or technical (colour, exposure, audio, edge artefact) | Repair in place; the story content is intact |
| **Cover-salvageable** | Defect inside the needed range and not repairable, but the beat can be carried while the picture hides (cutaway, insert, caption/title, audio lead) | Cover the broken seconds; keep the clip's clean edges and sound |
| **Dead** | Identity broken, beat missing, or defect is the subject | Regenerate, restage, or rewrite the beat — do not repair |

Decision rules that assign the grade:

- **Where is the defect?** Edge of frame or edge of time → trim or
  repair. Centre of frame during the beat → cover or dead.
- **What is the defect on?** Background, props at rest, sky, walls
  forgive almost anything. Faces, hands in action, the hero object,
  and readable text forgive nothing.
- **How long is the clean material?** A clean range must cover the
  beat the shot exists for (see [`pacing`](../pacing/)), not merely
  exist. Two clean seconds of a shot whose beat needs five is a
  cover or a regenerate, not a trim.
- **Is the beat present at all?** A gorgeous clip where the action,
  reaction, or reveal never happens is dead no matter how clean —
  salvage fixes damage, it cannot invent story.
- **Would the fix be visible?** Apply the one rule honestly, at
  delivery size, before committing edit time.

Grade in writing, in the salvage log, with the defect named
(clip, time range, class — the report [`vision-editor`](../vision-editor/)
already produces). An ungraded clip gets re-argued every session.

## Find the clean seconds

Most salvage is just this, done precisely:

1. **Map defect onset, not defect peak.** Sample frames densely
   around the suspected boundary (the [`vision-editor`](../vision-editor/)
   sampling discipline) and find the first frame where the defect
   is present, not the first frame where it is obvious. Drift,
   morphing, and duplication all start a few frames before they
   announce themselves. Trim inside the onset with a safety margin
   of a few frames.
2. **Head trim.** Generations often start unsettled — subject
   materialising, camera finding its move, light settling. Cutting
   the head also serves pacing: enter late, motion underway.
3. **Tail trim.** The commonest corruption zone: drift accumulates,
   loops start, extra limbs and text resolve as detail sharpens.
   Leave early, on the change, before the melt.
4. **Middle island.** Sometimes only the middle is clean (bad head,
   good action, bad tail). An island is usable if its head and tail
   motion states can join neighbours — check motion state, light,
   and screen direction at both ends, not just the frames.
5. **Split the clip.** One generation can yield two shots: the clean
   head as an establishing beat, the clean tail as a reaction or
   exit, with other material between. Two honest short shots beat
   one long compromised one.
6. **Check the joins, not just the clip.** A clean range whose first
   frame restarts motion the previous shot ended with, or whose
   light jumps, fails in sequence even though it passes alone
   ([`continuity-supervisor`](../continuity-supervisor/)).

Record kept seconds per clip in the log. "Salvaged" without a
number is a feeling; the economics below need the number.

## The repair toolbox

Ordered roughly cheapest first. Each entry: what it fixes, how,
and where it turns visible.

### Crop and reframe

The defect is at an edge — a warped hand, a second subject creeping
in, hallucinated text on a panel, a crowd face at the border. Crop
it out, or reframe (shift the window) so it leaves the frame.
Costs resolution, so it works when the delivery size is smaller
than the source, and it changes composition: re-check headroom,
lead room, caption band, and platform dead zones after cropping
([`vertical-framing`](../vertical-framing/),
[`shot-design`](../shot-design/)). A crop that saves the defect
but breaks the composition has moved the problem, not solved it.
Reframing a horizontal master for vertical is the same move with
the same checks. Never crop into a face to save a background.

### Speed ramp and slow-motion stretch

The clean range is slightly too short for the beat, or the defect
is a brief stutter. Slow the clean seconds (or ramp into and out
of them) to fill the duration; speed up a sluggish clean head to
reach the action sooner. Works best on smooth, low-detail motion —
vehicles, landscapes, gestures without lip-sync. Turns visible as
judder, smeared interpolation, or dreamy slow motion in a scene
whose neighbours play at natural speed; match the neighbours'
energy or motivate the ramp (a held breath before a reveal).
Dialogue and lip movement cannot be stretched; cover those instead.

### Freeze and push

One clean frame is perfect but the motion around it is broken.
Freeze that frame and add a slow push-in (scale up a few percent
across the hold) so it reads as an intentional held shot, not a
stalled player. The classic rescue for a hero still inside a bad
clip, a product beat, a reaction. Keep the hold short, keep the
push slow and one-directional, and let audio (ambience, a line, a
music accent) carry life across it. Turns visible when the hold
outlasts its beat or the frozen frame has motion blur that motion
should be resolving.

### Reverse

The action reads backwards cleanly: a door closing becomes opening,
a vehicle departing becomes arriving, a head turn reverses, water,
smoke, crowds, and landscapes often reverse invisibly. Check
everything with a built-in arrow of time — falling objects,
splashes, hair and cloth in wind, readable text, lip movement,
cause-and-effect pairs. Reversed audio is almost never usable;
replace it (below). Screen direction flips with reversal: a subject
exiting frame-right reversed enters from frame-right moving left —
re-check the 180-degree line against neighbours.

### Loop and ping-pong

Ambient motion (water, fire, rain, a breathing crowd at distance, a
slow drift) can loop, or ping-pong (forward then reverse) to hide
the loop point. Ping-pong fails on anything with direction or
progress — a walk cycle ping-pongs into moonwalking. Keep loops
behind dialogue, under titles, or in backgrounds where the eye is
not invited to study them, and vary loop lengths between shots so
the rhythm never synchronises visibly.

### Mask, blur, and patch

A small, localised defect on a plain surface: hallucinated text on
a wall or panel, a logo, a warped background object, a face in a
crowd that must not read. Options in rising order of visibility:
patch with a clean area of the same surface (clone/heal), track a
soft mask of the same colour/texture over it, or blur it where
blur is motivated (background bokeh, a privacy-style blur the
format already uses). Text is the special case: generated text is
banned from the picture anyway, so a plain unmarked surface is
always the correct look — patch toward plain, never toward
"better text". Turns visible as a smudge that moves against the
camera, a patch whose texture or light does not match, or blur
where nothing else is blurred. If the camera moves, the patch must
track; an untracked patch is a floating smear.

### Colour and exposure match

The clip is fine but its white balance, exposure, or saturation
disagrees with its neighbours — the commonest "defect" of all, and
fully repairable. Follow the matching order in
[`color-grade`](../color-grade/): white balance, exposure, contrast
and points, saturation (match loud clips down), then the shared
look. A clip that only needed matching was never a regeneration
candidate; grade it repair-salvageable and move on.

### Audio replacement and ambience bed

Picture clean, sound broken: garbled dialogue, wrong ambience,
music that changes key mid-clip, a voice that is not the locked
voice. Replace the layer, keep the picture: re-voice the line
([`voice-direction`](../voice-direction/)), lay a continuous
ambience bed across the join so the ear never hears the cut
([`sound-design`](../sound-design/)), swap generated music for a
track with a job. The reverse also holds — great audio under
broken picture is a cover-salvageable clip, because sound can lead
or carry across a cutaway. Judge audio salvage muted-picture and
picture salvage muted-sound; each layer grades separately.

### Caption and title cover

A defect sits where a caption, title, lower-third, or graphic will
legitimately be — the caption band, a title card moment, a labelled
diagram. Place the (already planned) text element over it. Rules:
the text must belong there editorially, sized and timed as the
format's caption system dictates
([`streaming-editor`](../streaming-editor/)); do not grow captions
into billboards to hide damage, and do not park a title over a face.
This works because text in the edit is correct and text in the
generation is not — the cover replaces wrong text with right text.

### Cutaway and insert cover

The beat's sound and story continue while the picture looks
elsewhere for the broken seconds: a listener's reaction, hands on
a wheel or keyboard, the object being discussed, a wide of the
place, a detail insert. This is ordinary film grammar, not a trick
— but the cutaway must be motivated (it shows something the scene
is about) and its light, direction, and motion state must match.
Planned spares and inserts from the shot list
([`shot-design`](../shot-design/)) are the first place to look;
a clean range from another take of the same scene is the second.
Return to the main shot on its next clean range, on a change, so
the cover reads as editing rather than hiding.

### J and L audio leads

Let sound cross the picture cut: a J-cut starts the next shot's
audio before its picture (the line begins over the previous shot,
hiding a broken head); an L-cut lets this shot's audio continue
over the next picture (hiding a broken tail while the voice
finishes). Combined with a cutaway, audio leads can carry several
seconds of unusable picture without the audience feeling a gap.
Keep ambience continuous under both, and check lip-sync only where
lips are actually visible — off-screen speech has no sync to break.

## Salvage order of operations

Cheapest, least visible fix first; stop at the first that passes
the one rule. Do not stack three clever fixes on one clip — each
added fix multiplies visibility risk, and a clip needing three is
usually dead wearing a costume.

1. **Trim** to clean seconds (head, tail, island, split).
2. **Match** colour/exposure/audio layers to neighbours.
3. **Crop/reframe** the defect out of frame.
4. **Retime** — speed ramp, slow stretch, freeze-and-push, reverse,
   loop — to make clean seconds cover the beat.
5. **Patch** — mask, blur, clone over a small local defect.
6. **Cover** — caption/title, cutaway/insert, J/L audio lead.
7. **Regenerate or restage** — with the defect class named in the
   new prompt's exclusions ([`prompt-translator`](../prompt-translator/)),
   or the beat rewritten so the corruption-prone element leaves
   the shot ([`script-doctor`](../script-doctor/)).

Time-box each step. If a repair is not working in roughly the time
a regeneration would take, it is no longer the cheap option — see
the economics next.

## When salvage beats regenerate — and when it never does

Price both sides honestly, per clip, in the log:

**Salvage usually wins when:**

- The clean range already covers the beat and the fix is a trim,
  match, or small crop — minutes of edit against a full generation
  plus review cycle.
- The take is identity-locked gold: the face, wardrobe, vehicle,
  light, and motion match neighbours in a way a fresh generation
  may not repeat. Regeneration does not return the same clip minus
  the defect; it returns a new roll of the dice, and the defect
  class may come back with different damage attached.
- The defect is in a layer that is replaced anyway — generated
  audio under a voiceover format, generated text under planned
  captions, colour under a shared grade.
- A deadline is real: salvage time is predictable, regeneration
  time is a distribution with a long tail.
- Credits are the scarce resource and edit time is not
  ([`credit-saver`](../credit-saver/) prices the whole film; this
  skill prices the single clip against that budget).

**Regenerate (or restage/rewrite) always when:**

- **Identity is broken in a hero close-up.** A face that drifts,
  melts, or becomes someone else in the shot the audience studies
  cannot be cropped, patched, or covered without losing the shot's
  reason to exist.
- **The story beat is missing.** The action, reaction, reveal, or
  line never happens. No toolbox entry manufactures a beat.
- **The defect is the subject.** The warped hand is holding the
  product; the hallucinated text is on the sign the scene is about;
  the duplicated subject is the crowd the joke needs. Covering the
  subject covers the film.
- **The fix would be visible** at delivery size, muted, full speed,
  in sequence — the one rule, applied without sentimentality about
  sunk credits. Credits already spent are gone either way; the
  audience only sees what ships.
- **Repair time exceeds regeneration time** including review, and
  the take holds nothing unique. Sentimental salvage is the most
  expensive kind.
- **The same defect keeps recurring** across takes of the shot.
  That is a prompt, angle, or staging problem, not a salvage
  problem: change the shot (safer angle, wider framing, split beat)
  instead of repairing take after take.

The cost comparison in the log is three numbers: seconds kept,
edit minutes spent, and regeneration cost (credits + expected
attempts). Over a production, those numbers teach which defect
classes are worth repairing and which shots to stage differently —
feed them back into the generation log and the next shot list.

## Continuity after salvage

A salvaged clip re-enters the sequence; it must still belong there
([`continuity-supervisor`](../continuity-supervisor/)):

- **Motion state.** Trim, reverse, and retime all change head/tail
  motion. A clip that now starts from rest after a neighbour ended
  moving, or ends frozen before a moving shot, reads as a mistake
  unless the stop is the beat. Re-check both joins.
- **Light.** Crops and patches must not remove the practical source
  that motivates the light, and colour matching must land on the
  act's locked plot, not merely "close"
  ([`lighting-design`](../lighting-design/)).
- **Screen direction and eyeline.** Reverse and reframe flip or
  shift direction; confirm travel direction, eyelines, and the
  180-degree line against both neighbours after any flip.
- **Identity and wardrobe.** Patching and cropping near the subject
  can erase a distinguishing mark or wardrobe detail the lock
  requires. Check the lock list against the salvaged frame.
- **Caption safety.** Crop, reframe, and cover moves change where
  the subject sits; confirm the caption band is still clear and
  captions still land on the planned area.
- **Sound.** Audio replacement and J/L leads must keep one
  unbroken ambience bed and one loudness target across the join.

## Honest limits

- **Do not ship visible AI damage hoping nobody notices.** Somebody
  always notices, screenshots it, and the screenshot becomes the
  film's reputation. The phone-size, muted, full-speed, in-sequence
  test is the minimum bar — and the hook shot, thumbnail frame, and
  any hero close-up get judged harder, at full size, because the
  audience will pause there.
- **Salvage is not a staging strategy.** If the plan assumes broken
  clips will be rescued, the plan is wrong: stage shots generators
  survive ([`shot-design`](../shot-design/),
  [`credit-saver`](../credit-saver/)), and let salvage be the safety
  net, not the tightrope.
- **Log what you hid.** A covered or patched defect still happened;
  the log is how the next production avoids paying for it again.
  Silent salvage teaches nothing.
- **Know the stop point.** Two failed repair approaches on one clip
  means re-grade it. The third clever idea is usually sunk cost
  talking.

## Common salvage failures

| Failure | Cause | Fix |
|---|---|---|
| Melt ships in the tail | Trimmed to defect peak, not onset | Map onset frame by frame; margin inside it |
| Crop saves defect, kills composition | No re-check of headroom/caption band | Reframe against shot-design and vertical rules |
| Freeze reads as a glitch | Hold too long, no push, dead audio | Short hold, slow push, sound carries life |
| Reverse betrays itself | Arrow-of-time details ignored | Check falling, splashes, cloth, text, lips |
| Loop visibly breathes | Directional motion ping-ponged | Loops for ambient motion only, under cover |
| Patch floats or smears | Untracked mask, texture/light mismatch | Track it; patch toward plain; match light |
| Caption billboard | Text grown to hide damage | Caption system size/place only, or cover properly |
| Cutaway feels like hiding | Unmotivated insert, mismatched light | Motivate it; match light, direction, motion |
| Hour of masking, clip still dead | Graded after repairing | Grade first; time-box; re-grade on failure |
| Regenerated take is worse | Unique identity/light thrown away | Price identity-lock risk before regenerating |
| Same defect, take after take | Staging/prompt problem, not salvage | Change angle, framing, or beat; name the trap |

## Pass/fail QC

A salvaged clip passes only when:

- [ ] It carries a written grade and defect record in the salvage
      log, with seconds kept and the fix chosen.
- [ ] Trims sit inside defect onset with a safety margin; no
      defect frame survives at either end.
- [ ] At phone size, muted, full speed, in sequence, no repair is
      visible — crop, patch, freeze, loop, and cover all read as
      ordinary editing.
- [ ] The beat the shot exists for is present and covered by the
      kept seconds.
- [ ] Motion state, light, screen direction, eyeline, identity,
      and caption safety match both neighbours after the fix.
- [ ] Audio is one unbroken bed at one loudness target; replaced
      layers match the voice and sound locks.
- [ ] The cost comparison is logged: seconds kept, edit minutes,
      regeneration cost — and salvage was genuinely the cheaper
      honest option.
- [ ] Hero close-ups, the hook shot, and thumbnail frames pass at
      full size, not only phone size.

Fail any line and the clip drops a grade or regenerates — never
ship on hope. Pair with [`vision-editor`](../vision-editor/)
(finding the broken seconds), [`credit-saver`](../credit-saver/)
(pricing regeneration), [`continuity-supervisor`](../continuity-supervisor/)
(what must still match), and [`streaming-editor`](../streaming-editor/)
(captions, joins, and delivery QC).
