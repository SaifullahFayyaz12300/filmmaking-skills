---
name: comedy-timing
description: Land jokes in AI-generated film — setup, pause, punchline, reaction beats timed to the frame, with caption and cut placement. Use when a scene must be funny, not just present.
version: 0.1.0
---

# Comedy timing

Use this skill whenever a film, short, sketch, or scene has to be
funny on purpose. A joke is not a line of dialogue; it is a small
machine with moving parts — a setup that builds an expectation, a
pause that lets the audience finish predicting, a punchline that
breaks the prediction in one readable instant, and a reaction that
tells the audience how big the break was. Generated video fails at
comedy for predictable reasons: the model acts the punchline early,
the pause is filled with drifting motion, the reaction arrives
before the joke, captions reveal the last word before it is spoken,
or three jokes are crammed into one clip so none of them lands.
Timing is fixable on paper before a single credit is spent, and
most of it is fixable in the edit afterwards. This skill times the
machine beat by beat, for any genre, medium, format, or model —
live-action look, animation, stickman, miniature, screen/UI, or
code-rendered.

One rule governs everything below: **the audience must be able to
predict wrongly, on time.** If they cannot form an expectation,
there is nothing to break. If they see the break coming too early,
there is no surprise. If the break is not readable in a single
instant — one word, one object, one face — there is no laugh, only
confusion that feels like a joke happened somewhere nearby.

## 1. Anatomy of one joke

Write every joke as four beats before generating anything:

| Beat | Job | Typical length |
|------|-----|----------------|
| Setup | Plant the expectation: who, where, what rule of this world | 2–6 s |
| Turn / pause | The hinge: a held beat where prediction completes | 0.3–1.2 s |
| Punchline | Break the expectation in one instant | under 1 s to land |
| Reaction / tag | Confirm the size of the break; optional second, smaller joke | 0.5–3 s |

Rules that keep the machine honest:

- **One joke, one break.** If the punchline needs two reveals, it
  is two jokes; give each its own setup or cut one.
- **The punchline is the last thing in its sentence, shot, or
  caption.** Anything after the funny word is explanation, and
  explanation is where laughs go to die. Reorder the line so the
  surprising word lands final: not "I brought the ladder, obviously,
  for the roof" but "For the roof, I brought… the ladder."
- **Setup is information, not throat-clearing.** Every setup detail
  must either build the expectation or be a plant the punchline
  pays off. A detail that does neither is cut, however charming.
- **The reaction is part of the joke, not decoration.** A held
  blank stare, a slow blink, a door closing — the reaction sizes
  the laugh. No reaction reads as "that was not meant to be funny";
  an oversized reaction reads as begging.

## 2. The pause is a shot, not an absence

The pause before the punchline is where generated comedy most
often dies, because models fill silence with motion: heads bob,
cameras drift, expressions melt toward the next emotion. Direct
the pause explicitly:

- **Freeze the frame's intention, not the frame.** One subject,
  locked or near-locked camera, a single held expression, ambient
  sound continuing underneath. Micro-motion (a blink, breathing,
  a clock tick) keeps it alive; new action kills it.
- **Length by format.** Shorts and vertical comedy: 0.3–0.6 s —
  long enough to notice, short enough not to swipe. Sketch and
  scene comedy: 0.6–1.2 s. Deadpan and cringe comedy: 1.5–3 s,
  but only when the held face is interesting to watch; a dull face
  held long is just a dull shot.
- **Never pause on a moving camera.** A push-in during the pause
  tells the audience "something is coming" and spends the
  surprise. If the camera must move, it moves during the setup and
  stops before the hinge.
- **Sound carries the pause.** Drop the music or thin it to one
  element; keep room tone. Total silence reads as a technical
  fault on phones; a single ticking, dripping, or humming sound
  reads as intention.

In the edit, a pause can be manufactured: freeze the last clean
frame before the punchline, hold it for the missing frames, and
let the ambience bed run unbroken underneath (see
[salvage-editor](../salvage-editor/SKILL.md) for freeze-and-push
and its limits). A manufactured pause is invisible when the frame
was already near-still; it is obvious when the subject was
mid-gesture, so generate hinge moments near-still on purpose.

## 3. Joke structures that survive generation

Some structures depend on performance nuance a model cannot hold;
these depend on structure, which it can:

- **Rule of three.** Two examples establish the pattern, the third
  breaks it. The first two must be genuinely parallel — same
  framing, same rhythm — so the break is visible. Generate the
  three beats as matched shots; identical composition is a feature
  here, not repetition.
- **Callback.** A detail planted early returns where it does not
  belong. The plant must be shown clearly once (a held insert, a
  named object) and never underlined; the return does the work.
  Track callbacks in the series bible or script brief so they are
  planted on purpose, not remembered by luck.
- **Escalation.** The same problem returns bigger each time. Each
  return must change one variable only — size, number, cost,
  witnesses — so the audience tracks the growth. Three steps is
  the reliable count; a fourth needs a new twist, not just more.
- **Misdirection / reveal.** The frame withholds one fact; the
  punchline is a camera move, a door opening, a caption, or a
  sound that supplies it. Generate the withheld state and the
  revealed state as separate locked shots and cut between them —
  a model asked to "reveal" inside one clip usually telegraphs it.
- **Deadpan understatement.** The event is huge; the reaction is
  tiny. Direct the reaction down, not up: one blink, one flat
  line, then move on. The contrast is the joke, and it is the
  safest performance to generate because stillness is stable.
- **Visual gag without dialogue.** Setup and punchline are both
  objects or actions (the tiny umbrella in the storm, the
  "shortcut" that is a cliff). These survive muted autoplay,
  translation, and weak voice generation; prefer them whenever the
  joke can be seen instead of said.
- **Tag.** A second, smaller punchline immediately after the first,
  while the audience is still laughing. The tag must be shorter
  than the joke it follows and must not need new setup. If it
  needs explaining, it is a new joke wearing a tag's clothes.

Structures to avoid with generated performance: rapid-fire
wordplay that depends on exact lip-sync, overlapping dialogue,
improvised-feeling interruptions, and jokes whose punchline is a
subtle facial micro-expression in close-up. Move those jokes into
captions, objects, editing, or sound, where timing is exact.

## 4. Timing dialogue and captions

- **One line, one breath, one beat.** Lines that carry a punchline
  stay short; if the voice must rush to fit the clip, the clip is
  too short or the line is too long. Split setup and punchline
  into separate lines with the pause between them.
- **Captions must not spoil.** A caption that shows the whole line
  at once lets the eye read the punchline before the voice lands
  it. Reveal captions word by word or phrase by phrase, with the
  punchline word appearing on or just after its spoken instant —
  never before. Big bold word captions are a timing instrument,
  not just readability.
- **The caption is sometimes the punchline.** A deadpan caption
  under a chaotic image, a label that contradicts the picture, a
  counter that keeps rising — caption jokes land exactly when you
  place them, which makes them the most reliable jokes in
  generated film. Place them on the beat, hold them one beat past
  the laugh, and never stack two caption jokes in one shot.
- **Leave air after the punchline.** The next line, cut, or joke
  waits until the laugh would peak — roughly the length of the
  punchline again, minimum 0.5 s in shorts. Talking over the laugh
  trains the audience to stop laughing.
- **Voice direction for comedy** is restraint: flat, confident,
  slightly too calm. A voice that signals "this is the funny part"
  spends the surprise (see
  [voice-direction](../voice-direction/SKILL.md) for voice locks
  and short-line delivery).

## 5. Cutting comedy

- **Cut on the laugh, not after it.** The reaction shot holds
  while the joke is still growing and cuts at its peak; holding
  past the peak deflates the next setup. When in doubt, trim the
  reaction's tail first.
- **The cut itself can be the punchline.** Setup in one shot, hard
  cut to the consequence in the next, no transition. Match the
  framing so only the funny variable changes. Never soften a
  punchline cut with a fade or dissolve; softness is for mood,
  hardness is for jokes.
- **Reaction shots are coverage, plan them.** For every joke,
  decide whose face (or object, or empty chair) reacts, and
  generate that reaction as its own locked shot. A reaction
  improvised inside the punchline clip arrives early or melts.
- **J/L audio leads set up jokes.** Hearing the punchline's sound
  (the splash, the alarm, the tiny voice) a few frames before the
  picture turns anticipation into the setup. Hearing the next
  setup's first words over the reaction's tail keeps pace without
  stepping on the laugh.
- **Density by format.** Vertical shorts: a laugh or a turn every
  3–7 seconds, first joke landed inside 5 seconds. Sketch scenes:
  a joke every 10–20 seconds with character beats between.
  Long-form comedy: jokes ride on story beats; a scene with no
  turn in 60 seconds is a drama scene wearing comedy's clothes.
  (Beat density mechanics live in
  [pacing](../pacing/SKILL.md); this skill decides which beats are
  jokes.)

## 6. Generating comedy without burning credits

- **Approve the joke on paper first.** Read the four beats aloud
  with a timer. If it is not funny read flat by a tired voice, a
  model will not save it; rewrite before generating
  ([script-doctor](../script-doctor/SKILL.md) for the rewrite
  pass, [credit-saver](../credit-saver/SKILL.md) for the budget).
- **One beat per clip.** Setup, hinge, punchline, and reaction are
  separate generations or separate locked segments, so a failed
  punchline does not force regenerating a good setup, and the
  pause length is set in the edit, frame-exact.
- **Lock the face before the joke.** Comedy lives on readable
  expressions; identity drift mid-joke reads as a different person
  delivering the punchline. Approve expression stills (neutral,
  held, reaction) before generating motion
  ([hollywood-character](../hollywood-character/SKILL.md)).
- **Direct expressions as held states, not journeys.** "Blank
  stare, one slow blink" survives generation; "gradually realizes,
  then bursts out laughing" melts. Big reactions are safer as a
  cut to a new locked expression than as a morph inside one clip.
- **Crowds do not laugh on cue.** Generated crowd laughter and
  reaction crowds read fake and arrive at the wrong instant.
  Prefer one reactor, an object reaction, or sound design (a
  single distant cough beats a laughing crowd). Never add a crowd
  to sell a joke the structure has not earned.
- **Sound effects are timed, not sprinkled.** One effect on the
  punchline frame (a pop, a slide-whistle's modern cousins, a
  record-stop) can carry a visual gag; effects under the setup
  warn the audience a joke is coming and halve it. Place effects
  in the edit, never baked into generation.

## 7. Common failures

| Failure | Cause | Fix |
|---------|-------|-----|
| Punchline visible in first frame | Reveal telegraphed by framing or caption | Withhold the fact; separate locked shots; caption on the beat |
| Pause feels like a freeze-frame error | Total silence, moving subject frozen | Ambience bed continues; generate hinge near-still; add micro-motion |
| Joke lands but nobody notices | No reaction beat | Add a held reaction shot or object reaction |
| Reaction bigger than the joke | Performance directed up | Direct down; deadpan; trim the reaction tail |
| Three jokes, zero laughs | Beats crammed into one clip | One joke per beat chain; cut to the strongest |
| Caption spoils the last word | Whole line shown at once | Word/phrase reveal; punchline word last |
| Setup longer than the laugh | Unplanted detail, throat-clearing | Cut to expectation + plants only |
| Callback falls flat | Plant never clearly shown | Held insert at plant; track in the bible |
| Rule of three reads as repetition | First two not parallel, or third not a break | Match framing/rhythm; break exactly one variable |
| Laugh stepped on | Next line starts on the punchline | Air after punchline; J-cut the next setup over reaction tail |

## 8. QC — pass/fail before shipping

Watch once muted, once with sound, once at 1.5× speed:

- [ ] Every joke can be written as setup / pause / punchline /
      reaction, and each beat is present on screen.
- [ ] The punchline word, object, or reveal is the last element of
      its line, shot, and caption — nothing explains after it.
- [ ] No caption, thumbnail, title, or first frame reveals a
      punchline early.
- [ ] Pauses read as intention: ambience continues, subject
      near-still, length fits the format.
- [ ] Each reaction is sized to its joke and cut at its peak.
- [ ] First joke lands inside the format's window (5 s for shorts);
      joke density holds to the end, no dead minute.
- [ ] No generated crowd laughter, no fake crowd reaction, no
      expression morph carrying a punchline.
- [ ] Muted viewing still reads: visual gags and caption jokes
      carry what dialogue cannot.
- [ ] Removing any single joke would be noticed — no filler jokes
      padding the runtime.

A scene that fails two or more checks is rewritten or re-cut, not
regenerated wholesale: timing failures are almost always paper or
edit failures, and both are cheaper than credits.

Ships with [comedy-beat-sheet-template.md](comedy-beat-sheet-template.md):
one row per joke — setup, pause length, punchline, reaction,
caption placement, and the QC verdict.
