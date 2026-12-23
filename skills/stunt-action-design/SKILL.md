---
name: stunt-action-design
description: Design action and stunt sequences for any film: story beat, geography, readable choreography, camera, safety by design, physics, sound, editing, and QC. Use when planning a fight, chase, fall, or action scene.
version: 0.1.0
---

# Stunt and action design

Use this skill to design an action or stunt sequence before anyone
shoots, generates, animates, or codes it: what the action changes in
the story, where it happens in space, how each beat reads, where the
camera stands, how safety is designed in rather than hoped for, and
how the finished sequence is judged. It works for any film, genre,
medium, length, platform, or model — a generated chase, a code-video
duel, a live-action-look fight, a comedy pratfall, a sports moment,
or a feature set piece. Action is not noise pasted over a story. It
is a story beat performed by bodies and objects in space, and it
succeeds or fails on decisions made before the first impact.

One rule governs everything below: **the audience must always know
who wants what, where everyone is, and what just changed — or the
action is cut down until they do.** Speed, scale, and impact impress
for seconds; confusion loses the viewer for the rest of the film. A
small action the audience can follow beats a huge one they cannot,
every time, in every medium.

Neighbouring skills own their parts:
[story-structure](../story-structure/SKILL.md) decides why the
sequence exists; [shot-design](../shot-design/SKILL.md) chooses
size, angle, and move;
[location-scouting](../location-scouting/SKILL.md) verifies the real
or generated place; [vfx-design](../vfx-design/SKILL.md) makes the
impossible element; [continuity-supervisor](../continuity-supervisor/SKILL.md)
carries damage, wardrobe, and position across cuts;
[sound-design](../sound-design/SKILL.md) builds the impact track;
[pacing](../pacing/SKILL.md) sets beat density;
[prompt-translator](../prompt-translator/SKILL.md) turns beats into
model-ready prompts; [credit-saver](../credit-saver/SKILL.md)
budgets generation; [salvage-editor](../salvage-editor/SKILL.md)
rescues flawed takes; [vision-editor](../vision-editor/SKILL.md)
frame-checks the result;
[accessibility-design](../accessibility-design/SKILL.md) owns
flashing, warnings, and caption floors. This skill designs the
action itself.

## 1. Action is a story beat, not a break from story

Never start with a move. Start with the beat, written on the
[action-beat sheet](action-beat-sheet-template.md):

- **Want.** Who is trying to achieve what, in one visible verb:
  escape, reach, protect, stop, retrieve, prove. If the want cannot
  be seen, the action has no direction.
- **Obstacle.** What physically opposes the want — a person, a
  closing gap, height, weather, a failing vehicle, the hero's own
  injury or fear. The obstacle must be able to win, or there is no
  tension, only demonstration.
- **Turn.** What changes because the action happened: a position
  lost or gained, a relationship altered, a cost paid, new
  information revealed. A sequence that ends where it began, with
  everyone unmarked, was decoration.
- **Escalation.** Each beat raises one variable — speed, height,
  numbers, stakes, closeness — rather than repeating the same beat
  louder. The biggest moment is saved for the turn, not spent in
  the first ten seconds.
- **Character in the action.** How this person fights, flees, or
  falls should be theirs alone: the careful one checks exits, the
  reckless one commits early, the kind one shields someone else.
  Swap the performers and the sequence should stop making sense.

## 2. Geography first: the audience holds the map

Action fails in space before it fails anywhere else. Establish the
map before breaking it:

- **Establishing shot.** Show the whole arena — entrances, exits,
  heights, hazards, the goal — long enough to be memorised, before
  the first close action. Return to a wide shot whenever the map
  changes: a new room, a new floor, a new vehicle.
- **Screen direction.** A character moving left-to-right keeps
  moving left-to-right until the audience sees them turn. Chases
  live or die on this; a reversed direction reads as a different
  journey.
- **The 180-degree rule.** Keep the camera on one side of the
  action axis so opponents stay on their own sides of frame.
  Cross the line only on camera, in a wide shot, or through a
  neutral head-on angle the audience can re-orient from.
- **Landmarks.** Give the space two or three unmistakable features
  — a doorway, a stair, a distinctive vehicle, a pool of light —
  and pass them in a consistent order. Landmarks are how viewers
  measure progress without dialogue.
- **Distance is information.** How far the pursuer is, how far the
  exit is, how far the fall is: show these gaps honestly and update
  them visibly. Teleporting closer between cuts cheats the tension
  the sequence is selling.
- **One arena per sequence where possible.** Every new location
  costs a new establishing shot and a new map. Move arenas at a
  turn, not mid-beat.

## 3. Choreography in readable beats

Choreograph on paper as a chain of single readable beats, one per
shot or generated clip:

- **One action per shot.** A leap, a strike, a swerve, a catch.
  Two actions in one clip halve the chance either reads — and, in
  generation, double the corruption risk. Chain simple beats; do
  not stack them.
- **Anticipation, action, reaction, recovery.** Every beat has a
  visible wind-up (the crouch, the glance, the grip tightening), the
  action itself, someone or something reacting, and a recovery that
  shows the new state. Cutting the reaction to save a second removes
  the proof the action landed.
- **Cause before effect.** The audience sees the trigger — the
  loosened railing, the approaching headlights, the dropped object —
  before its consequence. Surprise is allowed once, at the turn, and
  even then it is planted earlier.
- **Readable silhouettes.** Bodies separated against plain
  backgrounds, limbs readable at phone size, opponents visually
  distinct (colour, size, silhouette) so a fast cut never asks
  "which one is ours?"
- **Rhythm inside the fight.** Fast beats, then a held beat: a
  standoff, a breath, a look at the exit. Constant maximum speed
  reads as constant; contrast is what makes speed felt.
- **End state per beat.** Write where everyone is, facing which
  way, holding what, damaged how, at the end of each beat. That end
  state is the next beat's start state, handed to
  [continuity-supervisor](../continuity-supervisor/SKILL.md).

## 4. Camera: clarity first, impact second

The camera's first job is that the action can be followed; its
second is that it feels powerful. In that order:

- **Wide and locked is the safe base.** A locked-off or gently
  moving wide shot shows full bodies, real distances, and honest
  geography, and it is the angle generation corrupts least. Earn
  closer, faster shots from that base; never build a sequence only
  from fragments.
- **Impact framing.** For the hero impact, frame so the contact
  point, both parties, and the direction of force are in frame
  together. An impact the audience must infer from a reaction alone
  is a choice — make it deliberately, for taste or budget, not by
  accident.
- **Corruption-prone moves.** Fast orbits, whip pans across
  detailed backgrounds, interior vehicle views, and close rear
  views of detailed objects are where generated action melts,
  duplicates limbs, and hallucinates markings. Use them wide,
  brief, or not at all, and never for the one beat the sequence
  exists for.
- **Speed ramps with a reason.** Slow motion stretches the turn —
  the decision, the near miss, the impact — then returns to real
  speed for consequences. Ramping everything ramps nothing, and
  ramping hides weak choreography for exactly one viewing.
- **Impact frames.** A held frame or two at contact, a slight
  camera shake timed to the hit, or a cut on the impact itself
  sells force. Shake is seasoning: constant shake reads as a
  broken camera and hides the geography built in section 2.
- **Height sells scale.** Low angles for power, high angles for
  vulnerability and map-reading, eye level for fairness. Change
  height at turns, not randomly between beats.

## 5. Safety by design

Safety is a design input, not a disclaimer added afterwards. This
skill covers design principles only; it is not a how-to for
performing dangerous acts.

- **Real action belongs to professionals.** Any real stunt — falls,
  fights, vehicle work, fire, water, heights — is planned and
  performed by trained stunt professionals with rehearsal,
  protective equipment, medical cover, insurance, and written
  permits where the location requires them. If those are not in
  place, the action is redesigned, generated, animated, or cut.
  There is no amateur version of a dangerous stunt.
- **Design the safe version first.** Ask what the audience must see
  (a fall, a near miss, a crash) and find the method that shows it
  with the least real risk: lower height, slower speed, separated
  elements, editing, effects, or generation. The safest method that
  reads on screen is the professional choice, not a compromise.
- **Never imitate, and never invite imitation.** The finished film
  must not present real recklessness as a dare, a tutorial, or a
  challenge. Dangerous behaviour shown for story carries visible
  consequence, and packaging never frames it as something to copy.
- **Generated action has no performer — and still has duties.** No
  one is hurt making a generated fall, but the result can still
  glorify real recklessness, depict harm gratuitously, or teach by
  example. Apply the same story tests: consequence shown, cruelty
  not celebrated, suffering not lingered on for spectacle.
- **People and property around the action.** Bystanders, crowds,
  animals, and real property are never endangered or damaged for a
  shot. Crowds and collisions are not spectacle filler: a crowd
  that appears only to panic, or a crash with no story cost, fails
  section 1 and is cut.
- **Warnings and ratings.** Intense action, injury, or flashing
  impact effects are declared honestly in packaging and content
  warnings, following
  [accessibility-design](../accessibility-design/SKILL.md).
  A warning never substitutes for a safe design.

## 6. Physics believability: weight and consequence

Audiences forgive impossible premises; they do not forgive weightless
ones:

- **Weight.** Heavy things accelerate slowly, stop slowly, and
  shake what they land on. Light things flutter and settle fast.
  A body, vehicle, or object that changes speed instantly reads as
  fake in any medium.
- **Momentum.** Motion continues in its direction until something
  stops it. Turns lean, slides overshoot, falls gather speed.
  Choreograph the overshoot; it is where realism lives.
- **Contact.** Feet plant, hands grip, tyres deform, dust and
  debris answer the impact. Floating contact — sliding feet,
  hands passing through objects — is the most common tell in
  generated action; check it frame by frame at every landing.
- **Consequences persist.** Damage, injury, exhaustion, torn
  clothing, and broken props carry into the next beat and the next
  scene, logged on the beat sheet. A hero who shrugs off what the
  audience just saw stops being believable.
- **Scale honesty.** Distances, heights, and speeds stay consistent
  with the establishing shot. If the gap was three metres in the
  wide, it is three metres in the close-up.

## 7. Sound sells impact

Picture shows the hit; sound makes the body believe it (full method
in [sound-design](../sound-design/SKILL.md)):

- **Layer the impact.** The contact sound, the material answering
  (wood, metal, fabric, earth), the performer's effort or breath,
  and the space reacting (echo, debris settling). One flat thud
  reads as a cartoon unless cartoon is the intent.
- **Sync is sacred.** Impact sound lands on the impact frame.
  A few frames early or late and the hit feels dubbed, however good
  the picture.
- **Silence before the hit.** A beat of near-silence — music out,
  ambience thinned — makes the following impact enormous. Spend it
  once, at the turn.
- **Effort and aftermath.** Breathing, scrabbling, settling rubble,
  a ringing quiet after the biggest moment. The aftermath track is
  half the realism and the first thing skipped.
- **Music drives or witnesses.** Music either sets the rhythm the
  cuts obey or stays out of the way of the effects. It never
  competes with impact sync.

## 8. Editing rhythm: cut on impact, hold the aftermath

- **Cut on the impact or on the decision.** The two honest cut
  points in action: the moment of contact, or the moment a
  character chooses. Cutting mid-wind-up to a different angle
  steals the anticipation built in section 3.
- **Shot length follows beat weight.** Small beats, short shots;
  the turn gets the longest hold. Uniform shot lengths flatten
  escalation into a slideshow (see [pacing](../pacing/SKILL.md)).
- **Held aftermath.** After the biggest impact, hold: the dust, the
  faces, the new map. The hold is where the audience feels the
  cost and re-orients before the next beat. Cutting away instantly
  spends the impact for nothing.
- **Reaction shots are coverage, planned not rescued.** Who sees
  it, who decides next — scheduled as beats with their own end
  states, not harvested from leftovers.
- **The muted test.** Watch the sequence muted at phone size. If
  who, where, and what-changed are not clear without sound, no mix
  will save it; re-choreograph or re-cut.

## 9. Generation tactics

For generated or code-rendered action, the design above is also the
credit strategy (see [credit-saver](../credit-saver/SKILL.md)):

- **Approve stills first.** The arena, the opponents' silhouettes,
  and the hero impact composition are approved as stills before any
  clip is generated. Action generated from an unapproved still
  fails twice.
- **Single angle, single action per clip.** One locked or
  single-axis camera, one beat, clear start and end states that
  chain into the next clip. Multi-transition prompts are where
  limbs, identities, and geography dissolve.
- **Hero impact shots get the budget.** The one or two beats the
  sequence exists for receive the most attempts and the widest,
  safest framing; connective beats are designed to succeed first
  time.
- **Salvage clean seconds.** A clip whose first seconds are clean
  before corruption starts is trimmed to those seconds and the beat
  re-staged, rather than regenerated whole (see
  [salvage-editor](../salvage-editor/SKILL.md)).
- **Fallback beats written in advance.** For every corruption-prone
  beat, a simpler version that tells the same story — wider, slower,
  reaction instead of contact — is written on the beat sheet before
  generation starts, so a failure is a switch, not a crisis.
- **No filler spectacle.** Crowds appearing mid-sequence, collisions
  with no cost, and destruction with no consequence are not
  generated to fill seconds. Every generated second is a beat from
  section 3 or it is not generated.

## 10. Failure table

| Failure | Cause | Fix |
|---------|-------|-----|
| Viewer cannot say who is winning | No want/obstacle written | Beat sheet first; cut to the turn |
| Chase feels like it reverses | Screen direction flipped | Re-stage or re-cut to one direction |
| Opponents swap sides of frame | 180-degree line crossed unseen | Wide re-orienting shot or stay on axis |
| Action reads as noise | Two actions per shot, no reactions | One beat per shot; restore reactions |
| Impact feels weightless | No anticipation, momentum, or sound layer | Wind-up, overshoot, layered sync sound |
| Limbs melt mid-move | Corruption-prone angle, stacked actions | Locked wide, single action, salvage clean seconds |
| Hero unmarked after huge fall | Consequences not logged | Damage continuity on beat sheet |
| Crowd panics, nothing changes | Spectacle filler | Cut the crowd; keep the beat |
| Geography resets every cut | No establishing shot or landmarks | Wide master; landmarks in fixed order |
| Constant speed, no climax | No escalation or held beats | Raise one variable per beat; hold aftermath |
| Real risk taken for a shot | Safety treated as paperwork | Professionals, permits, or redesign/generate |
| Recklessness looks like a dare | No consequence shown | Show cost; fix packaging and warnings |

## 11. Pass/fail QC

The sequence passes only if all are true:

- [ ] Want, obstacle, and turn written before choreography; the
      sequence ends in a changed state
- [ ] Arena established wide; screen direction and 180-degree axis
      held or crossed only visibly; landmarks consistent
- [ ] One action per shot or clip, each with anticipation, action,
      reaction, recovery, and a written end state
- [ ] Camera clarity before impact: hero impact framed with
      contact, both parties, and force direction visible;
      corruption-prone moves wide, brief, or absent
- [ ] Safety by design: real action only with professionals,
      rehearsal, protection, and permits, or redesigned/generated;
      no imitation invited; consequence shown
- [ ] Weight, momentum, and contact believable frame by frame;
      damage and exhaustion carried forward
- [ ] Impact sound layered and synced to the impact frame;
      aftermath audible; silence spent deliberately
- [ ] Cuts on impact or decision; shot lengths follow beat weight;
      aftermath of the biggest moment held
- [ ] Generation from approved stills, single angle and action per
      clip, hero beats budgeted, fallback beats written, clean
      seconds salvaged before regenerating
- [ ] No crowd, collision, or destruction filler without story cost
- [ ] Warnings and ratings honest; flashing within accessibility
      floors
- [ ] Watched muted at phone size: who, where, and what changed are
      clear; watched with sound at full size: impact lands

Any unchecked box is a fail with a named fix, not a judgement call.

Template: [action-beat-sheet-template.md](action-beat-sheet-template.md).
