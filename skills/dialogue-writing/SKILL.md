---
name: dialogue-writing
description: Write dialogue characters would actually say — want vs need, subtext, voice fingerprints, exposition without lectures, lines built for generated voices and captions. Use when a scene needs spoken lines, narration, or a voiceover script.
version: 0.1.0
---

# Dialogue writing

Use this skill whenever a film, short, series episode, explainer, or
trailer needs spoken lines: character dialogue, narration, voiceover,
or a presenter script — whether the voice is a generated model, a
text-to-speech engine, or a human performer, and whatever the genre,
medium, language, or model. Dialogue is not information with quotation
marks around it. A line earns its place by changing something: what a
character wants, what the audience knows, or what happens next. If a
line changes none of the three, the scene is better with silence,
action, or a caption.

Generated production sharpens every rule below. Voices are cast from
locks and can drift; lip-sync is the most failure-prone shot in the
film; every spoken second is also caption space and credit spend. So
lines are written short, locked verbatim before generation, and timed
against the shot — never improvised inside a prompt. Structure comes
from [script-doctor](../script-doctor/SKILL.md), delivery from
[voice-direction](../voice-direction/SKILL.md), joke mechanics from
[comedy-timing](../comedy-timing/SKILL.md), and the prompt wording
from [prompt-translator](../prompt-translator/SKILL.md); this skill
writes the words themselves.

One rule governs everything below: **nobody says exactly what they
mean.** Real speech circles, deflects, jokes, and changes the subject;
the audience does the last step of understanding themselves, and that
step is where they feel the scene. A line that states the feeling
("I'm furious that you lied") is weaker than a line that acts on it
("You can keep the key. I changed the lock.").

## 1. Before lines: want, obstacle, turn

Write three lines of scene design before any dialogue:

1. **Want.** What each speaker is trying to get in this scene, in
   verbs: to be forgiven, to delay, to be believed, to leave first.
   Two speakers with the same want and no obstacle produce agreement,
   which is not a scene.
2. **Obstacle.** Why they cannot just say it: pride, a listener in
   the room, a secret, a deadline, the other person's want.
3. **Turn.** The one thing that is different when the scene ends: a
   decision, a revealed fact, a relationship shifted. Every exchange
   moves toward or away from the turn; exchanges that do neither are
   cut, however well written.

If the scene has one speaker (narration, voiceover, presenter), the
same three lines apply with the audience as the other party: what the
voice wants the viewer to feel or do, what the viewer currently
believes instead, and the turn the script must land.

## 2. Subtext: the line under the line

For each important line, write two versions in the dialogue sheet
(see [dialogue-sheet-template.md](dialogue-sheet-template.md)): what
the character means, and what they actually say. The spoken version
should be playable as an action — accusing, teasing, stalling,
bargaining — never as a report of an emotion.

- **Deflection.** Answer a different question than the one asked.
  "Do you love me?" — "Your tea's going cold."
- **Displacement.** Talk about the object, mean the relationship:
  the broken gate, the unsent letter, the borrowed car.
- **Status play.** Lines that raise or lower the speaker: correcting
  a word, using a full name, refusing a nickname, over-politeness.
- **The unsaid ending.** A sentence that stops where the meaning
  starts: "If you walk out that door—" and the door decides.

Subtext needs a floor: the audience must have enough facts to read
under the line. One plain line per scene is allowed — usually late,
when it costs the speaker something — and it lands harder for every
deflected line before it.

## 3. Voice fingerprints: who is speaking, blindfolded

Each recurring speaker gets a fingerprint in the series bible or
character lock (see [series-bible](../series-bible/SKILL.md) and
[hollywood-character](../hollywood-character/SKILL.md)), and lines
are checked against it:

- **Sentence shape.** Short and clipped, or long and winding?
  Questions or declarations? Finishes sentences or trails off?
- **Vocabulary field.** The words their world gives them: a mechanic
  reaches for tools, a teacher for lessons, a sailor for weather.
  Metaphors come from the speaker's life, not the writer's.
- **Rhythm and filler.** Their pauses, repeats, and verbal habits —
  one or two, used sparingly; a fingerprint is not a catchphrase
  machine.
- **What they never say.** The topic, name, or admission this
  character avoids; avoidance is characterization.
- **Register shifts.** How the voice changes with a boss, a child, a
  stranger, or under pressure — written down before it is needed.

Blindfold test: cover the names in a page of dialogue. If any line
could belong to any speaker, rewrite until it could only be theirs.
For generated voices this doubles as protection: distinct written
rhythms survive an imperfect voice model better than identical lines
in different timbres.

## 4. Exposition without the lecture

The audience needs facts; characters rarely need to recite them.
Deliver information in this order of preference:

1. **Conflict.** Facts revealed because someone is arguing about
   them: "You sold the boat?" carries more than "As you know, the
   boat was sold last spring."
2. **Action with a label.** Show the thing, name it once, move on —
   a caption, a sign in the edit, a single naming line.
3. **The newcomer.** One character legitimately does not know, so
   explaining is an action, not a lecture. Use once per film, not
   once per scene.
4. **Narration as compression.** For explainers and documentaries,
   narration carries facts while the picture carries feeling — but
   never narrate what is already visible ("here we see a pyramid"
   over a pyramid). Narrate the invisible: scale, time, motive,
   consequence.
5. **The honest lecture.** Sometimes a presenter, teacher, or
   documentary voice simply teaches. Then structure it like
   [hook-writing](../hook-writing/SKILL.md): promise, one idea per
   line, a concrete example before every abstraction.

Ban the "as you know" line and its cousins ("remember when we…",
"ever since the accident…") unless the other character genuinely
does not know — the audience can hear a line written for them.

## 5. Lines built for generated voices and captions

Written dialogue and generated delivery are different crafts; write
for the delivery you have:

- **Short lines, one idea each.** A line that needs a breath in the
  middle will get one in the wrong place. Aim for lines a speaker
  can say in one breath; split long thoughts across speakers or
  shots.
- **Sayable words.** Names, numbers, and invented terms are spelled
  for the ear, kept consistent in a pronunciation list, and never
  introduced for the first time inside a fast line.
- **Verbatim lock.** Final lines are locked word-for-word in the
  dialogue sheet before generation and copied into prompts exactly
  (verbatim-or-absent, per
  [prompt-translator](../prompt-translator/SKILL.md)). A model
  paraphrasing a line is a failed take, not a variation.
- **Caption timing.** Lines are written knowing they will be read:
  the important word lands where the caption can hold it, jokes keep
  their last word last (see
  [comedy-timing](../comedy-timing/SKILL.md)), and no line depends
  on text generated inside the picture — captions are typeset in
  the edit (see [streaming-editor](../streaming-editor/SKILL.md)).
- **Lip-sync economy.** Close-up speaking shots are the most
  corruption-prone in the film. Put long lines over wider shots,
  reaction shots, or voiceover; reserve lip-synced close-ups for
  short, high-value lines, and plan a caption-led fallback cut.
- **Silence is a line.** Pauses are written into the sheet with a
  duration and a reason (decision, threat, grief, comic beat), so
  generation and editing hold them instead of filling them.

## 6. The rewrite passes

Dialogue is rewritten in passes, each with one job:

1. **Cut pass.** Remove every line that changes nothing. Then remove
   the first line of each exchange — scenes usually start one line
   late — and the last line, which usually explains the scene.
2. **Subtext pass.** Replace stated feelings with actions,
   deflections, and displaced objects (section 2).
3. **Fingerprint pass.** Blindfold test per speaker (section 3);
   swap-test adjacent lines between speakers.
4. **Ear pass.** Read every line aloud at performance speed.
   Tongue-twisters, breathless sentences, and lines nobody would
   say are found by ear, never by eye. Time the read: spoken
   dialogue runs roughly 130–160 words per minute, narration
   slower; a script that reads long *is* long.
5. **Caption pass.** Read the lines as captions, muted, at phone
   size. The scene must still make sense; the best word of each
   line must survive.

## 7. Failure table

| Failure | Symptom | Fix |
|---|---|---|
| On-the-nose | Characters announce feelings and motives | Subtext pass: act it, deflect it, displace it |
| Same voice | Any line fits any speaker | Fingerprints + blindfold test |
| Lecture | One speaker explains the plot to another who knows it | Conflict, newcomer, or narration compression |
| Ping-pong | Perfectly alternating equal lines, no interruptions or overlaps | Vary lengths; let one speaker dominate, interrupt, or go silent |
| Greeting scene | "Hello, how are you" openers | Start mid-thought, one line late |
| Breathless line | One sentence carries three ideas | One idea per line; split across speakers/shots |
| Caption spoiler | Punchline readable before it is spoken | Caption reveal timed to the last word |
| Drifted line | Generated take paraphrases the script | Verbatim lock; paraphrase = failed take |
| Narrating the visible | Voice describes what the picture shows | Narrate the invisible: scale, time, motive |

## 8. Pass/fail QC

Before generation, every speaking scene passes all of:

- [ ] Want, obstacle, and turn written; every exchange moves the turn
- [ ] No line states a feeling that could be acted instead
- [ ] Blindfold test: each line belongs to only one speaker
- [ ] No "as you know" exposition; facts arrive by conflict, action,
      newcomer, or narration of the invisible
- [ ] Lines locked verbatim in the dialogue sheet, with pronunciation
      notes and written pauses
- [ ] Read aloud at speed and timed; length fits the shot plan
- [ ] Caption pass muted at phone size: scene reads, best words land
- [ ] Lip-synced close-ups reserved for short lines; fallback cut planned

A scene that fails QC is rewritten, not generated hopefully — dialogue
problems are the cheapest to fix on paper and the most expensive to
fix after voices, captions, and credits are spent.
