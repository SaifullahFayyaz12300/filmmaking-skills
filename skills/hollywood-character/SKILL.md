---
name: hollywood-character
description: Give an AI-generated character Hollywood-level life and believable performance across short generated clips. Use when a character must stay believable across clips.
---

# Hollywood character

Use this skill when generating or directing a recurring character in AI video —
a presenter, a mascot, a fictional host — especially across many short clips
that must feel like one continuous performance.

## Lock the identity first

Before generating anything, write an identity lock and reuse it verbatim in
every prompt:

- Face, hair, age, build — specific, not generic ("ginger quiff, round face,
  early thirties", not "a man").
- Wardrobe — exact garments and colors; the same outfit every clip unless the
  story changes it on purpose.
- Voice — tone, pace, accent; keep the same voice model/settings throughout.
- Set — the character's home environment, described identically each time.

Never paraphrase the lock between clips. Small wording changes drift the face.
`identity-lock-template.md` in this folder is the fill-in version, with
the verbatim lock block, reference-still record, and per-clip reject
checklist.

## Casting: choose the character before you lock them

Casting is where a generated character is won or lost, and it is cheap:
stills cost a fraction of clips, so cast from stills, never from video.

1. **Write the role in one line first** — who they are to the audience
   ("the scientist who explains the blunder", "the host who lands the
   joke"), their age band, and the one trait that must read at thumbnail
   size. If the trait cannot survive a phone screen, it is not casting,
   it is decoration.
2. **Generate a casting sheet, not a hero shot** — 6–12 stills of the
   same brief with one variable changed at a time (hair, build, wardrobe
   color, age). Changing everything at once teaches you nothing about
   which choice carried the result. `casting-sheet-template.md` in this
   folder scores the candidates.
3. **Score for survivability, not beauty.** The winner is the face that
   stays itself across angles and expressions, whose wardrobe contrasts
   with the set, and whose silhouette is recognisable with the face
   blurred. A striking face that drifts every clip is a failed casting.
4. **Test the extremes before locking** — the chosen still must hold at
   the widest and tightest framing the series will use, in the set's real
   light, next to any co-host. Two characters cast separately often clash
   (same hair, same palette, same height) when they finally share a frame.
5. **Lock, then never re-cast silently.** The winning still becomes the
   identity lock's reference. If a later episode truly needs a change,
   change one locked element, note it in the lock with the date, and
   treat the first clip after the change as a new approval gate.

## Voice-lock: the second identity

A face can stay perfect while the character still changes person every
episode — through the voice. Lock it with the same discipline
(`voice-direction` has the full method and its voice-lock template):

- **One voice, one setting.** Same voice model/preset, same pace and
  pitch settings, recorded in the identity lock. "Sounds similar" is
  drift the audience hears before they see it.
- **Cast the voice against the face.** A young face with an old voice (or
  the reverse) reads as a dub. Generate the same test line — the
  character's sign-off — in 3–4 candidate voices and pick against the
  locked still, not in isolation.
- **Signature line as the control sample.** Keep one approved recording
  of the sign-off; every new episode's first line is compared to it
  before the rest is generated. If it does not match, fix the settings,
  not the script.
- **Emotion range is part of the lock.** Note how this character sounds
  excited, dry, and serious — as direction words reused verbatim — so
  episode 10's excitement is the same person as episode 1's.

## Performance rules

- **Restraint reads as real.** Big expressions, wide gestures, and constant
  smiling read as fake acting. Ask for small, specific beats: a pause before
  the punchline, a glance aside, a half-smile.
- **One action per clip.** A generated clip survives one clear action. Two or
  three actions in ten seconds produces mush. Chain clips instead.
- **Medium-wide framing.** Keep the character wide enough that hands and face
  are not in close-up; close-ups are where generated acting falls apart.
- **No prop handling.** Characters should not pick up, grip, or hand over
  objects — fingers and contact physics fail. Pre-place the prop in the scene
  and have the character point at it, tap it, or react to it.
- **Constant light.** Lighting must not change inside a clip. State it in the
  prompt; a light shift mid-clip breaks the illusion instantly.
- **Crowds stay hidden.** If there is an audience, show backs and silhouettes
  and carry the reaction in audio (laughter, applause). Generated crowd faces
  reacting in sync look fake, and a crowd that appears mid-video after an
  empty start is worse.

## Directing a scene

1. Write the beat sheet: setup, build, punchline/payoff — one clip each.
2. Generate from a locked reference still of the character where the tool
   allows it; animate the still rather than regenerating from text.
3. Chain clips by end-frame: the last frame of clip N is the starting
   reference for clip N+1, so pose, light, and set carry over.
4. Review each clip against the identity lock before accepting it. Reject
   drift early; do not try to fix a drifted face in the edit.

## Common failures to reject on sight

- Face or hairstyle changes between clips.
- Voice no longer matches the signature-line control sample.
- Wardrobe color shifts under different light.
- Hands merging with props, extra fingers in close-up.
- Exaggerated "acting" — mugging, over-gesturing, frozen grin.
- Readable text appearing on clothing, signs, or props that should be blank.
