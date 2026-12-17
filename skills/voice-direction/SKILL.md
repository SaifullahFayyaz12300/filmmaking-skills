---
name: voice-direction
description: Direct AI voices that stay the same person across every clip — voice lock, short-line delivery, emotion without shouting, and captions that carry what the voice cannot. Use when directing AI dialogue or narration.
---

# Voice direction

Use this skill whenever a generated video has dialogue, narration, or a
recurring character voice. Voice is the fastest identity signal there is:
viewers notice a changed voice before a changed face, and a flat or
over-acted line makes good picture feel fake. AI voices fail in
predictable ways — drift between clips, fake emotion, mangled emphasis,
lip-sync that slides — and every one of them is cheaper to prevent in the
script and the lock than to fix by regenerating (see `credit-saver`).

## The voice lock

Write the voice down once, verbatim, and reuse it in every prompt and
every session — paraphrasing the lock is how a character becomes three
different people across four clips (the same rule as `hollywood-character`
identity lock, applied to sound):

- **Who:** age band, accent/region, pitch range, texture (warm, gravelly,
  bright), speaking pace in words per minute if your tool accepts it.
- **How:** default emotion and energy (dry, cheerful, deadpan), sentence
  melody (falls at ends, rises), signature habits — a catchphrase, a
  pause before the punchline, a laugh style.
- **Never:** traits the voice must not grow — no sudden accent, no
  announcer boom, no whisper, no shouting unless the beat demands it.
- **Reference take:** keep the first approved line as the reference.
  Every new clip is judged against that recording, not against memory.

`voice-lock-template.md` in this folder is the fill-in lock sheet,
including a per-clip reject checklist.

## Write lines the voice can actually say

Most bad AI delivery is bad writing for the medium:

1. **Short lines.** One idea per line, ideally under twelve words.
   Long sentences are where pace, emphasis, and lip-sync fall apart.
2. **One emotion per line.** "Excited but sad" generates neither. Pick
   the dominant feeling; let the picture carry the second one.
3. **Mark the stress.** Capitalise or bold the ONE word that carries the
   line ("I said the *red* one"). Unmarked lines get random emphasis,
   and random emphasis reads as fake acting.
4. **Punctuation is direction.** Commas are breaths, ellipses are
   hesitation, a full stop is a landing. Write the pauses you want to
   hear instead of hoping the model invents them.
5. **Spell for the ear.** Names, numbers, and abbreviations get spelled
   the way they should sound ("Doctor" not "Dr.", "twenty twenty-six"
   not "2026") unless your tool handles them reliably — test once,
   cheaply, then lock the convention.
6. **Cut tongue-twisters.** Clusters of similar sounds and fast lists
   smear. If a human would stumble reading it cold, the model will too.

## Emotion without shouting

Generated voices reach for volume when asked for feeling. Direct around
it:

- Ask for **intention, not intensity**: "telling a secret", "holding
  back a laugh", "tired of explaining this" beats "very emotional".
- **Underplay the setup, land the payoff.** A level setup makes one
  lifted word in the punchline feel huge; shouting throughout flattens
  everything to the same level.
- **Silence is delivery.** A beat before the key word (see
  `sound-design`) does more than any adjective in the prompt.
- **Reaction sounds are lines too.** A sigh, a hum, a short laugh —
  script them, lock them, and reuse the same shape; improvised reactions
  are where fake-crowd energy creeps into a single character.

## Consistency across clips

- Generate dialogue clips **in story order in one session** where
  possible, with the identical lock text — drift grows between sessions.
- **Chain by ear:** play the previous clip's last line before approving
  the next. If it does not sound like the same person in the same room,
  reject now; a drifted voice accepted "for now" poisons every later
  clip exactly like a drifted face.
- Keep the **recording space** constant: same room size, same distance
  from mic, same background bed (see `sound-design`). A voice that jumps
  from booth-dry to hall-echo between cuts breaks the scene.
- Two characters: lock the **contrast** (pitch, pace, energy) as well as
  each voice, so they never converge toward the same average voice.

## When the voice cannot carry it

- **Captions are part of the performance.** Big, bold, word-timed
  captions synced to the voice let viewers follow imperfect delivery —
  and the punchline word can be the biggest thing on screen (see
  `streaming-editor` for caption size and reading-speed rules). Plan the
  caption-safe frame area before generating, not after.
- **Keep faces out of close-up for hard lines.** Wide or over-shoulder
  framing hides imperfect lip-sync; save close-ups for short, simple
  lines the model can land.
- **Never regenerate a good picture for a bad line.** Re-voice, caption,
  or cut the line in the edit — all free — before spending credits
  (see `credit-saver`).

## QC checklist (listen with eyes closed, then open)

- [ ] Same person, same accent, same pace as the reference take.
- [ ] Every line intelligible at low volume on a phone speaker.
- [ ] The stressed word is the intended word, every line.
- [ ] No shouting where intention was asked for; no flat where it matters.
- [ ] Pauses land where written; punchline gets its beat.
- [ ] Room sound and mic distance match the previous clip.
- [ ] Names and numbers pronounced as locked.
- [ ] Captions match the spoken words exactly, timed to the voice.

Any fail: fix the line, the lock, or the caption first — regenerate only
when the voice itself has drifted.
