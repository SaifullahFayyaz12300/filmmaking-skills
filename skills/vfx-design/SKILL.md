---
name: vfx-design
description: Plan visual effects for any film: practical vs digital vs generated, plates, tracking, compositing order, edge/light/grain matching, simulation vs cheat, and QC. Use when designing or fixing a VFX shot.
version: 0.1.0
---

# VFX design

Use this skill to plan a visual effect before anyone shoots,
generates, or composites it: what the audience must believe, which
method can make them believe it, what plates and reference the shot
needs, in what order the layers combine, and how the finished shot
is judged. It works for any film, genre, medium, length, platform,
or model — a generated short, a documentary cleanup, a product film,
a music video, an episode, or a feature. An effect is not a
decoration added to a finished shot. It is a shot designed around a
thing that was not in front of the camera, and it succeeds or fails
on planning done before the first element exists.

One rule governs everything below: **the effect is invisible or it
is the point — decide which before building it, and never let it be
accidentally in between.** An invisible effect (a removed sign, an
extended set, a replaced sky) fails the moment it is noticed. A
spectacle effect (a creature, a collapse, a transformation) is
allowed to be stared at, so it must survive staring: contact,
weight, light, and consequence. Most failed effects were planned as
neither — too showy to hide, too thin to examine.

Neighbouring skills own their parts:
[shot-design](../shot-design/SKILL.md) chooses size, angle, and move;
[lighting-design](../lighting-design/SKILL.md) locks source,
direction, and ratio; [set-costume-design](../set-costume-design/SKILL.md)
designs what physically exists;
[location-scouting](../location-scouting/SKILL.md) verifies the real
place; [continuity-supervisor](../continuity-supervisor/SKILL.md)
carries state across cuts; [color-grade](../color-grade/SKILL.md)
matches the finished film's look;
[credit-saver](../credit-saver/SKILL.md) budgets generation;
[salvage-editor](../salvage-editor/SKILL.md) rescues flawed takes;
[vision-editor](../vision-editor/SKILL.md) frame-checks the result.
This skill decides how the impossible part of the shot is made.

## 1. Break the shot down before choosing a method

Never start with a technique. Start with the shot's job, written on
the [vfx-shot template](vfx-shot-template.md):

- **The belief, in one sentence.** What must the audience accept
  without thinking (this street is empty), or marvel at on purpose
  (the street folds upward)? If the sentence needs two beliefs,
  it is probably two shots.
- **The story beat it serves.** What changes because this effect
  happens — a reveal, a threat, a joke, a scale shift? An effect
  with no beat is a demo reel, and demos are where budgets die.
- **Duration and scrutiny.** How long is the shot on screen, how
  large is the effect in frame, and will viewers pause, replay, or
  screenshot it? A two-second wide shot and a ten-second close-up
  of the same effect are different productions.
- **Interaction.** What touches what: feet on ground, hands on the
  object, light spilling onto faces, reflections in windows,
  shadows crossing the set, debris hitting water. Every contact
  point is a place the effect can be caught lying, and each one
  must be listed before the method is chosen.
- **Camera behaviour.** Locked, panning, tracking, handheld, or
  generated move — and how much parallax the background must show.
  Camera movement multiplies every other difficulty; a locked
  camera is the cheapest effect there is.
- **What already exists.** Real location, real props, generated
  footage, archive, stills. The best effect is usually the one
  that changes the least of what is already believable.

## 2. Practical, digital, or generated: choose on purpose

Three families, often combined in one shot. Choose per element,
not per film, and write the reason down:

- **Practical** — built, rigged, or performed in front of the
  camera: breakaway props, miniatures, forced perspective, real
  smoke, water, fire substitutes, prosthetics, in-camera mirrors
  and glass. Strengths: real light, real contact, real weight,
  actors react to something true, no edge to composite. Costs:
  build time, resets between takes, safety limits, and anything
  that must be bigger, faster, or more dangerous than reality
  allows. Prefer practical for anything a hand touches, anything
  in close-up, and anything whose messiness is the point.
- **Digital (composited)** — elements created or altered in post
  and layered over a plate: removals, set extensions, matte
  paintings, 3D objects, simulations, screen replacements.
  Strengths: control, repeatability, scale, and fixing what the
  shoot could not. Costs: tracking, edge, light, and grain must
  all be faked convincingly, and every layer is labour. Prefer
  digital when the camera move is planned, the plate is clean,
  and the element must match a real place exactly.
- **Generated** — the shot or element produced by a video or image
  model from prompts and references. Strengths: speed, impossible
  subjects, no build, many variants cheaply at still stage.
  Costs: identity and geometry drift, hallucinated detail and
  text, physics that melts under scrutiny, and no true clean
  plate unless one is generated and locked first. Prefer
  generated for whole-shot spectacle at wide sizes, for elements
  with no exact real-world counterpart to match, and never as an
  unexamined substitute for a plate you still need.

Decision questions, in order: Must a performer touch it? Must it
match a real place, face, or product exactly? How long and how
large is it on screen? How many takes or variants are needed? What
does failure cost — a reset, a re-render, or a day of credits?
The cheapest method that survives the shot's scrutiny wins; the
most impressive method that the schedule cannot finish loses.
Hybrid is normal and often best: practical foreground, digital
extension, generated sky — each element assigned to the family
that is strongest where the audience will look hardest.

## 3. Plates and clean plates: shoot the empty room

A plate is the base footage an effect is built on. A clean plate
is the same shot without the thing being removed or replaced.
Plates are decided before the shoot or generation, never wished
for afterwards:

- **Capture the clean plate whenever anything will be removed,
  replaced, or extended.** Same camera position, lens feel, light,
  and duration, with the subject, rig, crew reflection, or modern
  object out of frame. Thirty seconds of empty set saves days of
  painting.
- **Hold handles.** Record or generate beyond the cut points at
  both ends, and wider than the final framing where possible.
  Tracking, stabilising, and reframing all eat edges; handles are
  what they eat instead of the shot.
- **Reference passes.** A grey or colour reference, a scale object
  of known size, a slow pan across the set for geometry, stills
  of every surface the effect will touch, and the light recorded
  as direction and colour (see
  [lighting-design](../lighting-design/SKILL.md)). For generated
  work, the approved still is the reference pass: lock it before
  animating, and keep the exact prompt and seed or settings with
  the shot record.
- **Empty and full versions of generated shots.** When a model
  will add or remove an element, generate and approve the empty
  environment first, then the element into it — or approve the
  full frame as a still and animate from it. Asking a model to
  invent the room and the effect in one pass gives you neither
  locked.
- **Backgrounds are plates too.** Skies, cityscapes, crowds, and
  weather replacements each need their own plate with matching
  horizon, perspective, and light direction. A beautiful sky at
  the wrong sun angle fails the whole shot.
- **Name and file plates like money.** Shot number, element,
  version, and what it is for, stored with the project archive.
  An unlabelled clean plate is indistinguishable from a mistake
  and will be deleted by someone tidying up.

## 4. Tracking and matchmove basics

If the camera moves and an added element must stay glued to the
world, the camera's movement has to be measured (tracking) and
recreated for the element (matchmove). The planning rules matter
more than the software:

- **Give the track something to hold.** Distinct, high-contrast
  features spread across the frame and across depths — corners,
  marks, texture. Blank walls, repeating patterns, motion blur,
  and heavy compression starve a track. Practical tracking markers
  help only if they can be removed with the clean plate; markers
  that survive into the final shot are worse than none.
- **Parallax is the truth test.** Foreground and background must
  move at different rates exactly as the real camera made them.
  A flat element sliding over a moving plate reads as a sticker
  even when its edges are perfect. If the shot has strong
  parallax, the element needs real depth — a 3D placement, layered
  planes at honest distances, or a different shot design.
- **Lock what you can.** A locked-off camera, a slow push, or a
  single-axis pan is trackable by almost anything, including a
  generated shot chained from an approved still. Orbits, whip
  pans, and handheld shake over an effect multiply cost and
  failure; use them when the beat demands it, not by habit (see
  [shot-design](../shot-design/SKILL.md) on move risk).
- **Check the track at the edges and the ends.** Drift shows
  first at frame corners, at the fastest movement, and in the
  last frames. Judge the track with a test element — a simple
  box or grid locked to the world — before building the real
  element on top of it.
- **Generated footage tracks differently.** There may be no real
  camera to solve; geometry can bend mid-shot. Prefer generating
  the effect inside the shot from a locked still over compositing
  onto generated movement, and keep generated camera moves simple
  when a composite must ride on them.

## 5. Compositing order: back to front, light last

Layers combine in the order the world occludes itself. A reliable
default stack, adjusted per shot and written on the template:

1. **Background plate** — sky, distant environment, set extension.
2. **Midground environment** — buildings, terrain, large props,
   anything the subject passes in front of.
3. **Subject and hero element** — performer, creature, vehicle,
   product, with its own shadow and reflection passes.
4. **Foreground occluders** — door frames, foliage, passing
   objects, anything that crosses between camera and subject.
   Foreground crossing is the cheapest depth cue there is; plan
   one deliberate occluder before adding detail elsewhere.
5. **Atmosphere** — fog, haze, smoke, dust, rain, light shafts.
   Atmosphere unifies layers because it sits over all of them,
   but it must respect depth: distant layers get more of it.
6. **Light interaction** — spill, glow, flicker, flashes,
   reflections, and shadow darkening applied to the layers the
   effect would actually illuminate. An explosion that does not
   light the wall beside it is a picture of an explosion.
7. **Finish** — grain, blur, sharpening, vignette, and grade
   applied to the combined image, never per layer (section 6).

Rules that prevent the common wrecks: every element enters with
its shadow and reflection or an explicit reason it has none;
nothing is brighter, sharper, or cleaner than the plate it sits
in unless the story says so; and the composite is reviewed as a
still at full size and in motion at delivery size, because each
view hides failures the other exposes.

## 6. Matching: edges, light, and grain

Audiences rarely name why an effect looks fake; they are reading
three mismatches:

- **Edges.** A cut-out edge is too hard, too soft, fringed with
  the old background's colour, or missing the motion blur and
  semi-transparency of hair, smoke, glass, and water. Match edge
  softness to the plate's focus at that depth, despill colour
  contamination, and let fast elements blur like everything else
  moving at that speed. If an edge cannot be made honest, hide it:
  darkness, atmosphere, a foreground occluder, a cut on movement.
- **Light.** Direction, colour, hardness, and falloff on the
  element must agree with the plate's established sources — the
  sun side, the window side, the practical lamp. Check the
  element's brightest and darkest values against the plate's:
  an element with deeper blacks or hotter highlights than its
  surroundings floats. Contact shadow — the darkening where the
  element meets ground or wall — is the single strongest
  grounding cue; no contact shadow, no weight.
- **Grain, noise, and sharpness.** The plate has a texture from
  its camera, compression, or generation. A clean element over a
  grainy plate, or a grainy element over a clean plate, separates
  instantly. Add or reduce grain on the element to match, match
  sharpness to focal depth (out-of-focus planes get out-of-focus
  elements), and apply the final grain over the whole composite
  so every layer shares one skin.
- **Black and white points.** Set the element's darkest and
  brightest values inside the plate's range before creative
  grading; [color-grade](../color-grade/SKILL.md) then grades the
  unified shot, not a patchwork.

## 7. Simulation versus cheat

Physics can be simulated — water, fire, cloth, destruction,
crowds, hair — or cheated with library elements, sprites, loops,
speed changes, sound, and editing. Simulation is honest and
expensive; cheating is cheap and fragile. Choose by scrutiny:

- **Simulate** (or generate with care) when the element is large,
  long, central, and interacting: the flood through the street,
  the collapsing wall the hero runs from. Budget iterations;
  simulations rarely land first time, and each iteration is time
  or credits.
- **Cheat** when the element is small, brief, distant, dark, or
  covered: library smoke behind a cut, a two-frame flash with a
  sound hit, rain as a foreground layer, a crowd as silhouettes
  and movement rather than faces, destruction implied by dust,
  debris, and reaction shot. Sound sells mass that picture only
  suggests; a well-timed rumble and a shaking camera can carry an
  effect the budget never built.
- **Scale is the cheat-killer.** Water, fire, and debris behave
  differently at different sizes; miniature or library elements
  at the wrong scale read as toys. Slow motion, correct droplet
  and particle size, and atmospheric depth restore scale more
  reliably than detail does.
- **Loops must not be seen looping.** Any repeated element —
  crowd cycle, flame loop, generated texture — varies in phase,
  scale, or timing across instances, and never repeats inside
  one held shot where the eye can catch the period.
- **Safety is not a cheat category.** Practical fire, water,
  heights, vehicles, and breakaways follow real safety practice
  and qualified supervision, or they become digital. No shot in
  this skill justifies an unsafe set.

## 8. Cost, credits, and failure risk

Effects fail expensively when the risk is discovered late. Price
the risk before building:

- **Attempts budget per shot class.** Invisible cleanups are
  usually one pass; hero spectacle gets the most attempts and a
  named fallback. State the budget in money, days, or generation
  credits on the template, with a stop-and-redesign rule: after
  the budgeted attempts, the shot is redesigned — wider, shorter,
  darker, cut earlier — not silently re-attempted (see
  [credit-saver](../credit-saver/SKILL.md) and
  [production-scheduling](../production-scheduling/SKILL.md)).
- **Test the hardest second first.** Generate or composite the
  most scrutinised moment — closest, longest, most contact — as
  a still or short test before building the whole shot. If the
  hardest second cannot pass, the shot design changes while
  changing is still cheap.
- **Fallbacks written in advance.** Every hero effect has a
  planned lesser version that still serves the beat: the creature
  in shadow, the collapse heard and reacted to, the extension as
  a matte painting behind haze. A fallback invented under deadline
  pressure is a panic, not a plan.
- **Version discipline.** Elements, plates, and composites are
  versioned and the approved version named; nobody composites
  against a plate that was replaced yesterday. Generated elements
  keep prompt, reference still, and settings so the element can
  be reproduced or varied deliberately.
- **Rights and disclosure.** Library elements, stock plates, and
  generated material carry licences and, where required,
  synthetic-media disclosure into release packaging. An effect
  built on an uncleared element is uncleared however good it
  looks.

## 9. Scale the method to the format

- **Shorts.** One effect, one beat, designed for a phone screen
  and a replay. Wide and brief beats close and long; the hook
  frame is pause-checked at full size because viewers will.
- **Episodes and series.** Recurring effects get a locked recipe —
  plate setup, element library, grade and grain settings — reused
  every episode so the effect's look is continuity, not luck.
- **Documentary and unscripted.** Cleanup and extension only,
  with an honesty line: removing a distraction is craft,
  inventing an event is fabrication. Reconstruction and generated
  material are labelled as what they are.
- **Product and commercial.** The product is the hero element and
  must match the real object exactly — shape, colour, label
  handled as typeset artwork, never generated text. Effects serve
  the product's one action and never distort it.
- **Trailers and promotion.** Hero effect shots are built to
  trailer scrutiny — paused, enlarged, shared — and never promise
  a spectacle the film itself does not deliver.

## 10. Failure table

| Failure | Cause | Fix |
|---------|-------|-----|
| Element looks pasted on | No contact shadow; blacks deeper than plate | Ground it: contact shadow, match black/white points |
| Sticker sliding over background | Flat element, strong camera parallax | Real depth, layered planes, or lock the camera |
| Fringed, glowing edges | Spill from old background; edge too hard | Despill, match edge softness to focus, add atmosphere |
| Clean element in grainy plate | Grain matched per layer or not at all | Match element grain; final grain over whole composite |
| Removal reveals smeared background | No clean plate captured | Shoot/generate clean plate; paint only as last resort |
| Explosion lights nothing | Light interaction pass skipped | Spill, flicker, and shadow response on nearby layers |
| Toy-scale water or fire | Element scale wrong for the shot | Correct particle size, slow motion, atmospheric depth |
| Crowd or flame visibly loops | Same cycle, same phase, held shot | Vary phase/scale/timing; shorten or cover the loop |
| Generated element melts mid-shot | Whole shot invented in one pass | Lock approved still first; simpler move; wider framing |
| Effect noticed in an invisible shot | Too showy, too long, too central | Shrink, darken, shorten, or cut on movement |
| Budget gone, shot unfinished | Attempts spent without a stop rule | Budget per class; hardest second tested first; fallback |
| Track drifts at frame edge | Features clustered centre-frame | Spread features across frame and depth; test element |

## 11. Pass/fail QC

The effect passes only if all are true:

- [ ] The belief is written in one sentence, and the shot is
      clearly invisible or clearly spectacle, not in between
- [ ] Method chosen per element (practical / digital / generated)
      with the reason recorded; contact points listed
- [ ] Plates and clean plates captured or generated and locked,
      with handles, reference passes, and filed names
- [ ] Track proven with a test element; parallax honest at frame
      edges and at the fastest movement
- [ ] Composite order back to front, with shadow, reflection,
      atmosphere, and light interaction present or excused
- [ ] Edges match focus and motion blur; no spill fringe at full
      size or in motion at delivery size
- [ ] Light direction, colour, and black/white points agree with
      the plate; contact shadow grounds every element
- [ ] Grain, noise, and sharpness matched; final grain and grade
      applied to the unified shot
- [ ] Simulation or cheat chosen by scrutiny; no visible loops;
      scale of water, fire, and debris believable
- [ ] Attempts stayed inside budget or the fallback was used by
      decision, not by exhaustion
- [ ] Shot watched in sequence, muted and with sound, at phone
      size and full size; neighbouring shots still match
- [ ] Element licences, generated provenance, and disclosure
      needs handed to release packaging

Any unchecked box is a fail with a named fix, not a judgement call.

Template: [vfx-shot-template.md](vfx-shot-template.md).
