---
name: script-doctor
description: Fix a short-form video script before generating anything — hook in two seconds, one idea, rising beats, payoff that recontextualises the hook, loopable ending. Use when a script needs fixing before generation.
---

# Script doctor

Use this skill when writing or fixing a script for a short video (Shorts,
Reels, TikTok) or any AI-generated scene — before a single clip is
generated. A weak script cannot be saved by good generation; it can only be
made expensively. Every fix here costs words, not credits (see
`credit-saver`).

## The shape that works

A short is one idea told in four beats:

1. **Hook (0–2s).** Something is already wrong, impossible, or unfinished
   in the first frame. No establishing shot, no logo, no "hey guys". The
   viewer decides in about two seconds; the hook is a promise the rest of
   the video must keep.
2. **Build.** Each beat raises the stakes or adds one new fact. If a beat
   could be deleted without changing the ending, delete it now — on paper,
   for free.
3. **Turn.** The moment the viewer's understanding flips: the reveal, the
   reversal, the punchline. It should be set up by the hook and still
   surprise.
4. **Payoff + loop.** End on the strongest frame, ideally one that flows
   back into the opening frame so a replay feels seamless. A quotable
   sign-off line beats a fade-out.

## Hook rules

- **Start mid-action.** Open on the problem, not the journey to it. "The
  bridge is already cracking" beats "we drove to a bridge".
- **One question.** The hook opens exactly one curiosity gap. Two gaps
  means the viewer tracks neither.
- **Show, don't announce.** A giant object, a wrong scale, a character
  reacting — the first frame carries it. If the hook needs a sentence of
  explanation, it is not a hook yet.
- **Write the hook last, test it first.** Draft the payoff, then write
  three hooks that promise it, and keep the one that makes *you* need the
  answer. Pair it with the thumbnail promise (see `thumbnail-design`) —
  hook, title, and thumbnail make one promise together, never three.

## Beat discipline for generated clips

Generated video comes in short clips (often ~10s), so script to the clip:

- **One beat per clip.** Setup, build, turn, payoff map to clips. A clip
  with two beats generates mush; a beat split across two clips loses its
  punch. Write the beat sheet first: clip number, beat, the one action,
  the line (if any).
- **Dialogue is short or it is captions.** AI voice delivery is unreliable
  at length. Keep spoken lines under ~12 words, or carry the line in big
  timed captions and let the voice support it. Never write a monologue
  for a generated character.
- **Write only what can be generated cleanly.** No prop pick-ups, no
  crowd close-ups, no readable text inside the scene, no second character
  entering mid-clip. If the script needs one of these, restage the beat
  (pre-place the prop, hide the crowd, move the text to captions) before
  it costs a generation. The corruption-prone angles are listed in
  `credit-saver`; a script that avoids them is a credit-saving device.
- **Continuity is written, not hoped for.** The script states what stays
  identical every clip — character lock, wardrobe, set, light, motion
  state at each cut (see `continuity-supervisor`, `hollywood-character`).
  If the script does not say it, the generator will invent it, differently
  each clip.

## Retention checks (read the script aloud, timed)

- [ ] Something is wrong/impossible/unfinished within 2 seconds.
- [ ] Every beat either raises stakes or adds a fact; no beat is deletable.
- [ ] The turn is set up by the hook and still surprises.
- [ ] No line over ~12 words; total runtime matches the beat sheet.
- [ ] Each clip has exactly one action and one beat.
- [ ] Nothing in the script needs prop handling, crowd faces, or
      in-scene readable text.
- [ ] The last frame can loop into the first, or ends on a quotable line.
- [ ] Hook, title, and thumbnail promise the same thing.

Any fail is a rewrite, not a generation. Fixing a beat on paper is free;
fixing it after four clips is the whole budget.

## Common script diseases

- **The slow open** — scenery and setup before anything happens. Cut to
  the first moment of tension; the audience will catch up.
- **Two ideas** — a joke *and* a lesson *and* a reveal. Pick one; the
  others are next episodes.
- **The explained joke** — a beat after the punchline that explains it.
  End on the punchline. Silence after a laugh is confidence.
- **The reset ending** — everything returns to normal and nothing is
  quotable. End on the consequence, the reaction, or the loop.
- **Dialogue doing the camera's job** — lines describing what we can see.
  Cut the line; keep the shot.

## Worked skeleton (40-second short, 4 clips)

| Clip | Beat | On screen | Line |
|------|------|-----------|------|
| 1 | Hook | The problem, already happening, scale/tension obvious | One short question |
| 2 | Build | Stakes rise; one new fact | One short line or caption |
| 3 | Turn | The flip the hook set up | Punchline / reveal line |
| 4 | Payoff | Consequence + reaction; frame loops to clip 1 | Quotable sign-off |

Fill this table before generating. If a row cannot be filled in one line,
the script is not ready. `script-brief-template.md` in this folder is the
fill-in version, including the hook options and the retention checklist.
