---
name: animation-direction
description: Direct animated performance in 2D, 3D, stop-motion, puppet, or generated animation: pose, timing, spacing, arcs, weight, squash and stretch, holds, and lip-sync, locked per character. Use when a film is animated rather than photographed.
version: 0.1.0
---

# Animation direction

Use this skill whenever movement is made frame by frame, posed,
rigged, puppeteered, or generated in an animated medium instead of
photographed live: 2D drawn or cut-out, 3D computer animation,
stop-motion and clay, puppet and miniature work, motion graphics
with characters, and generated clips prompted or referenced as
animation. It works for any film, genre, platform, length, or
model — a ten-second loop, an explainer, a series episode, a
feature scene. Neighbouring skills own their parts:
[style-presets](../style-presets/SKILL.md) picks the locked look
and medium, [shot-design](../shot-design/SKILL.md) owns framing
and camera, [hollywood-character](../hollywood-character/SKILL.md)
and [continuity-supervisor](../continuity-supervisor/SKILL.md)
lock who the character is, [voice-direction](../voice-direction/SKILL.md)
locks the voice, [comedy-timing](../comedy-timing/SKILL.md) and
[pacing](../pacing/SKILL.md) own joke and beat timing in general,
[code-video](../code-video/SKILL.md) renders movement from code,
and [vfx-design](../vfx-design/SKILL.md) owns effects inside a
photographed world. This skill is the movement itself — how a
body, face, prop, or camera changes between one frame and the
next, and why the audience believes it.

One rule governs everything below: **animation is not movement, it
is the change between poses.** A photographed actor moves and the
camera records it; an animated character exists only where someone
decided a pose and how long to stay there. Every choice — which
poses, how far apart, how fast between them, where the hold sits —
is a directing decision, and the audience reads intention,
emotion, weight, and life from those decisions alone. Direct the
poses and the timing first; smooth movement between wrong poses
is still wrong, only smoother.

## 1. Lock the movement language before animating

Fill in the [animation sheet](animation-sheet-template.md) before
the first shot:

- **Medium and its honest limits.** Name how frames are made —
  drawn, rigged 2D, 3D, stop-motion, puppet, generated — and what
  that medium does well and badly. Stop-motion cannot do a smooth
  slow push without visible steps; generated animation cannot hold
  an exact pose across a long clip; rigged cut-out cannot turn a
  head in depth. Direct inside the limits instead of fighting
  them: the limits, used consistently, become the style.
- **Frame rate and step.** Decide the delivery frame rate and
  whether movement steps on ones, twos, or threes (a new pose
  every frame, every second frame, every third). Mixed stepping
  inside one shot reads as a mistake unless it is a deliberate,
  repeated choice — fast action on ones, calm acting on twos is a
  legitimate locked rule; random variation is not.
- **Degree of exaggeration.** One scale for the whole film: how
  far poses push beyond life, how much squash and stretch is
  allowed, how large facial changes get. A restrained drama and a
  broad comedy sit at opposite ends; either passes, drifting
  between them inside one scene fails. Write the scale in words a
  new animator — or a prompt — can follow: "poses readable as
  silhouettes, stretch never more than a head's height, faces
  change by brow and mouth only."
- **What never moves.** Locked elements are as much a decision as
  moving ones: backgrounds that hold still while characters act,
  a mouth that only opens, eyes that blink but never wander.
  Stillness directs attention and saves enormous effort; decide
  it on purpose.

## 2. Pose first: key poses and silhouettes

- **Key poses carry the acting.** For every action, choose the few
  poses that tell it — the anticipation, the extreme, the settle —
  and approve them as stills before any in-between movement is
  made or generated. If the key poses do not read, no amount of
  smooth interpolation rescues the shot; if they do, even stepped
  or limited movement between them plays.
- **Silhouette test.** Each key pose must read as a black shape at
  phone size: who it is, what they are doing, what they feel. Arms
  merged into the torso, legs hidden behind each other, and props
  tangent to the body outline all fail the test and get reposed,
  not detailed.
- **Line of action.** One clear curve through the body per pose —
  leaning into effort, recoiling from surprise, slumping in
  defeat. Straight, symmetrical, upright poses are for standing
  at attention and almost nothing else; a pose with no line reads
  as a model sheet, not a moment.
- **Asymmetry and staging.** One side leads: weight on one leg,
  one shoulder higher, head tilted off level. Stage the pose so
  the important part — face, hands, the prop that matters — has
  clear space around it and is not competing with background
  detail at the same value.
- **Hands and props get poses too.** A hand is a character:
  fingers grouped, wrist angled, grip shown. Props have weight in
  the pose — a heavy bag pulls the shoulder down before it moves.

## 3. Timing and spacing: where life actually lives

- **Timing is how long; spacing is how far.** The same two poses
  play as heavy or weightless, eager or reluctant, purely from
  how many frames the move takes and how the distance is divided
  between them. Direct both numbers; "move from A to B" is not a
  direction.
- **Ease in and out by default.** Living things accelerate from
  rest and decelerate into rest: poses bunch near the extremes
  and spread in the middle. Constant-speed movement reads as
  mechanical — correct for machines, elevators, and robots, wrong
  for bodies, and a deliberate contrast when both share a shot.
- **Anticipation, action, settle.** Before a big move, a small
  move the other way: the crouch before the jump, the pull-back
  before the throw, the inhale before the shout. After it, an
  overshoot and settle: the body arrives, parts of it keep going
  a frame or two, then everything finds rest. Skipping
  anticipation makes action feel uncaused; skipping the settle
  makes it feel weightless.
- **Holds are acting.** A held pose with one small living element
  — a blink, a breath, a settling scarf — is often the strongest
  moment in a shot. Decide hold lengths in frames, protect them
  from being filled with nervous extra movement, and never let a
  character freeze completely unless frozen is the joke or the
  shock, with everything else in frame still alive to prove it.
- **Follow-through and overlap.** Hair, clothing, tails, ears,
  and soft parts arrive late and leave late, each on its own
  delay. Everything stopping on the same frame is the single
  most common tell of cheap movement, drawn, rigged, or
  generated; stagger the stops.
- **Arcs, never straight lines.** Limbs, heads, and thrown objects
  travel on curves. A hand moving in a ruler-straight line from
  lap to table reads as a puppet on a slider even in a puppet
  film. Check the path, not just the endpoints: plot or eyeball
  the arc of the nose, the wrist, and the prop tip.

## 4. Weight, squash, and stretch

- **Weight is shown by resistance.** Heavy things start slowly,
  change direction reluctantly, and land with consequence — the
  body under them compresses, the surface gives, dust or sound
  confirms. Light things start instantly and stop without
  ceremony. If a character lifts a boulder like a balloon, the
  audience believes balloon.
- **Squash and stretch preserve volume.** A bouncing ball, a
  landing character, a stretching reach: the shape deforms along
  the direction of force and compensates across it, so mass stays
  constant. Deformation without volume change reads as rubber;
  volume change without deformation reads as melting — the
  classic generated-animation failure, and a fail here.
- **Scale the deformation to the locked exaggeration.** Section
  1's scale governs: restrained work squashes in posture and
  timing rather than outline; broad work deforms the outline
  itself. Either way, the head and face deform least in dialogue
  and most in impact.
- **Secondary motion sells the primary.** The ripple after the
  landing, the wobble of the carried bowl, the coat still
  swinging after the turn — plan one secondary element per major
  action and give it its own timing, or the world feels made of
  one rigid piece.

## 5. Faces, eyes, and lip-sync

- **Eyes lead, head follows.** A character looks at the new
  target first; the head turns after; the body last. Reversing
  the order reads as a doll being rotated. Blinks land on thought
  changes and head turns, not on a metronome — and a held stare
  with no blink is a directed choice for menace, shock, or
  comedy, never an oversight.
- **Expressions are poses too.** Approve the extreme expression
  stills — joy, fear, disgust, determination — per character, and
  animate between approved shapes. Generated faces drift through
  expressions nobody chose; the fix is shorter clips, locked
  reference stills, and cutting on the change, per
  [continuity-supervisor](../continuity-supervisor/SKILL.md).
- **Mouth shapes, not letters.** Lip-sync needs a small set of
  mouth shapes — closed, slightly open, wide open, round, teeth
  together, lips pressed — chosen by sound, with the shape change
  landing a frame or two before the sound is heard. Exact
  per-letter sync is wasted effort at any normal viewing size;
  a mouth moving during silence, or still during speech, is the
  failure audiences actually catch.
- **Spend close-ups on short lines.** Long dialogue in animated
  close-up exposes every sync and drift error; carry length on
  wider shots, listeners, hands, and the thing being talked
  about, with captions carrying the words per
  [accessibility-design](../accessibility-design/SKILL.md).
- **Cheating toward camera.** Faces and hands cheat a few degrees
  toward the audience from their true angle so expression and
  gesture read. A perfectly honest profile hides the acting the
  shot exists for.

## 6. Character movement locks

- **Each character moves like themselves.** Write a movement lock
  per character on the sheet: posture, tempo, gesture size, how
  they walk, sit, turn, and react, what they never do. A nervous
  character's quick small steps and a confident one's slow long
  stride are identity, as much as face and voice; swapping them
  between episodes breaks the character even if the drawing is
  perfect, per [series-bible](../series-bible/SKILL.md).
- **Walks and runs are cycles with character.** Contact, passing,
  and lift poses; arms counter-swinging; head bob on the step;
  weight shifting side to side. A cycle that slides — feet moving
  while planted — fails on sight: planted feet stay planted, and
  the ground speed matches the stride, or the shot is shortened,
  reframed, or the walk is staged toward or away from camera
  where slide hides.
- **Crowds move in layers.** Background figures move less, later,
  and simpler than principals, in offset rhythms so no two share
  a cycle phase. A crowd moving in unison or at full principal
  detail steals the shot and multiplies every error; a still
  crowd behind moving principals is a style, a twitching one is
  a defect.
- **Animals and creatures obey their own anatomy.** Quadrupeds,
  birds, fish, and invented creatures get a movement lock from
  how their joints actually bend and where their weight sits;
  a dog animated like a small horse fails before it takes three
  steps. Reference real movement, then exaggerate within the
  locked scale.

## 7. Camera, backgrounds, and multiplane

- **The camera is animated too.** Pans, pushes, and shakes in an
  animated film are drawn or keyframed decisions with their own
  easing; a linear pan across a held background judders against
  stepped character movement. Match camera stepping to character
  stepping, ease camera moves like body moves, and keep the
  camera still unless the move has a job, per
  [shot-design](../shot-design/SKILL.md).
- **Backgrounds are designed for the action.** Clear space where
  silhouettes play, detail pushed to edges and distance, values
  separated from character values. A background that competes at
  the character's value makes every pose harder to read and
  every generated frame more likely to merge figure and ground.
- **Parallax in layers.** Foreground, character plane, and
  background move at different rates on any camera move, each
  layer's rate written down. One flat plane sliding behind a
  walking character is the oldest cheap tell in the medium;
  two or three honest layers cure it.
- **Effects animation follows the same rules.** Fire, water,
  smoke, rain, and magic get timing, arcs, and follow-through
  like characters — and a locked design per effect, so the fire
  in episode one is the fire in episode ten. Effects that ignore
  the scene's wind, gravity, and light read as pasted on.

## 8. Generated and hybrid animation

- **Direct generated animation by poses, not adjectives.**
  "Lively, bouncy, expressive" in a prompt buys random motion.
  Approve the start pose and end pose as stills, name the one
  action between them, its anticipation and settle, and what
  holds still; generate one action per clip and chain clips at
  held poses, per [prompt-translator](../prompt-translator/SKILL.md)
  and [credit-saver](../credit-saver/SKILL.md).
- **Expect the known corruptions.** Melting volume, extra or
  merging limbs, hands that change finger count, props that
  change size in the grip, faces drifting off-model, backgrounds
  breathing. Budget attempts for hero actions, keep corruption-
  prone actions wide or brief, and salvage clean seconds before
  regenerating, per [salvage-editor](../salvage-editor/SKILL.md).
- **Hybrid joins must match movement, not just picture.** Animated
  characters in photographed plates (or the reverse) need matched
  frame stepping, matched motion blur or its deliberate absence,
  contact shadows that move with the feet, and eyelines that meet.
  A character stepping on twos over a plate moving on ones floats
  above the world no matter how good the composite, per
  [vfx-design](../vfx-design/SKILL.md).
- **On-model is a QC gate, not a hope.** Compare first, middle,
  and last frames of every clip against the approved character
  stills: proportions, colours, signature items, face shapes.
  Drift caught at frame level costs a trim; drift shipped costs
  the character.

## 9. Failure table

| Failure | Cause | Fix |
|---------|-------|-----|
| Movement smooth but lifeless | Interpolated between unapproved poses | Approve key pose stills first |
| Pose unreadable at phone size | Silhouette merged, no line of action | Repose: asymmetry, clear space |
| Action feels uncaused | No anticipation | Small opposite move before the action |
| Landing feels weightless | No settle, no compression, no consequence | Overshoot, squash, surface reaction |
| Everything stops at once | No follow-through or overlap | Stagger stops; hair/cloth arrive late |
| Hand travels like a slider | Straight-line path | Arc the wrist, nose, and prop tip |
| Character melts or inflates | Volume not preserved in deformation | Squash with compensation; trim drift |
| Feet slide while planted | Cycle speed mismatched to ground | Match stride to ground or restage |
| Mouth moves in silence | Sync by letters, not shapes and beats | Shape set; change lands before sound |
| Crowd steals the shot | Unison cycles at principal detail | Layers, offset phases, less movement |
| Pan judders against characters | Camera stepping mismatched | Match stepping; ease the camera |
| Generated face drifts off-model | Long clip, no locked stills | Short clips, reference stills, frame QC |

## 10. Pass/fail QC

The animation passes only if all are true:

- [ ] Movement language locked on the sheet before animating:
      medium and limits, frame rate and stepping, exaggeration
      scale, what never moves
- [ ] Key poses approved as stills and readable as silhouettes at
      phone size, each with a line of action
- [ ] Timing and spacing directed per action: eased by default,
      anticipation before, settle after, holds protected
- [ ] Follow-through staggered, paths arced, no straight-line
      limb or prop travel
- [ ] Weight shown by resistance and consequence; squash and
      stretch preserve volume within the locked scale
- [ ] Eyes lead head turns; blinks on thought changes; mouth
      shapes sync to sound and never move in silence; close-ups
      spent on short lines
- [ ] Per-character movement locks written and honoured; planted
      feet never slide; crowds layered and offset
- [ ] Camera moves eased and stepping-matched; backgrounds give
      silhouettes clear space; parallax layers rated
- [ ] Generated or hybrid clips directed by approved start/end
      poses, one action per clip, frame-checked on-model at
      first, middle, and last frames
- [ ] Watched muted at phone size: the story of every shot reads
      from poses and timing alone

Any unchecked box is a fail with a named fix, not a judgement call.

Template: [animation-sheet-template.md](animation-sheet-template.md).
