---
name: style-presets
description: Pick a locked visual style before generating — 20 viral Shorts presets, 20 long-form presets, and medium options (stickman, 2D, 3D, live-action look, whiteboard and more) that combine with any style. Use when starting a video or series and the look is not decided yet.
---

# Style presets

Use this skill at the very start of a video or series, before the
script is locked and before a single credit is spent. Most failed
AI videos do not fail shot by shot; they fail because the look was
never decided, so every clip invents its own palette, caption
style, and rhythm, and the result reads as ten unrelated clips.
A style preset is that decision made once, in writing: palette,
type, motion, captions, audio, and structure, locked before
generation and pasted verbatim into every prompt or brief.

Everything here is **universal**: any topic, any genre, any
channel, any model or tool. No preset is tied to one project, one
character, or one creator's channel — they are original starting
points you adapt and then lock as your own.

## Style × medium: two choices, not one

Every video makes two independent choices:

- **Style** — the look, mood, and rhythm. *What it feels like.*
  Documentary, neon tech, dark horror, luxury product, bright
  comedy. The 40 launch presets live in
  [shorts-styles.md](shorts-styles.md) (20 viral short-form) and
  [long-form-styles.md](long-form-styles.md) (20 long-form).
- **Medium** — how it is made. *What it is made of.* Stickman,
  2D animation, 3D animation, live-action look, whiteboard,
  paper collage, clay stop-motion, screen/UI, data-viz from
  code, photo/archive montage, miniature diorama, real footage.
  See [medium-options.md](medium-options.md).

The same style in two mediums is two different videos: a horror
story as a stickman drawing is comedy-adjacent; as a miniature
diorama it is uncanny; as live-action look it is a film. Pick
style first (it decides whether viewers stay), then medium (it
decides what generation must survive and what it costs — see
[credit-saver](../credit-saver/)). Each preset lists the mediums
it works best in; combinations outside that list are allowed,
but you are then designing, not following a preset — write the
combination down as your own style card first.

## Choosing: format first, then promise

1. **Format.** Shorts (9:16, under a minute) and long-form
   (16:9, minutes) reward different things, so they have
   different catalogues. Do not stretch a Shorts preset into a
   long video or shrink a long-form preset into a Short; if a
   topic works in both, make both, each in its own preset.
2. **Promise.** What does the viewer get — an explanation, a
   laugh, a scare, a transformation, calm, proof? The preset's
   *Best for* line must match that promise. If two presets fit,
   pick the one whose *Avoid* list you can actually obey with
   your tools.
3. **Medium.** Choose the cheapest medium that can carry the
   style honestly. Stickman and whiteboard explain anything for
   almost no credits; live-action look sells emotion and place
   but corrupts fastest; code/data-viz is exact for numbers and
   text (see [code-video](../code-video/)).
4. **Lock.** Fill in [style-card-template.md](style-card-template.md):
   preset ID, medium, palette, type, caption rules, audio rules,
   structure, and the verbatim prompt block. From then on the
   card — not memory, not taste on the day — decides every clip.

## The prompt block is the lock

Each preset ends with a **prompt block**: one quoted paragraph
describing the look. Paste it into every generation prompt or
code-video brief *verbatim*, after the shot-specific action and
before exclusions (see [shot-design](../shot-design/) for prompt
order). Never paraphrase it per clip — paraphrase is how palettes
drift. If a clip comes back off-style, the fix order is: check
the block was pasted exactly, widen the shot, then regenerate —
not new adjectives (see [credit-saver](../credit-saver/)).

Two rules every preset shares:

- **No generated text.** Captions, numbers, labels, logos, and
  titles are added in the edit or rendered from code. Generators
  corrupt text; every prompt block says so explicitly.
- **One accent.** Each preset names a single accent colour or
  light. A second accent is a new style decision — update the
  card, do not sneak it into one clip.

## Short-form vs long-form discipline

Shorts presets assume: first frame reads muted at phone size, a
promise plus open loop in the first line (see
[hook-writing](../hook-writing/)), big bold captions in a
reserved band (see [vertical-framing](../vertical-framing/)),
cuts on change with almost no breathing room (see
[pacing](../pacing/)), and an ending that loops or pays off.

Long-form presets assume: chapters, re-hooks at chapter
boundaries, one graphic/caption system throughout, breathers
placed after peaks, and an ending that answers the opening
question. A long video is not a slow Short; it is a sequence of
promises kept.

## Series: one preset, small variations

For a series, lock one preset + medium as the channel identity.
Vary only what the card lists as variable (topic, accent per
season, recurring prop). Viewers recognise the style before they
read the title; that recognition is worth more than novelty.
Change the preset deliberately, announce it in the work itself,
and never drift into it clip by clip.

## Adding your own styles

The catalogue is a starting set, not a ceiling — other people
are expected to add their own. Copy
[style-card-template.md](style-card-template.md), keep every
field (ID, best for, look, palette and type, motion and cuts,
captions and audio, structure, mediums, avoid, prompt block),
give it a unique lowercase-hyphen ID, and add it to the matching
catalogue file in the same format. `tools/check_styles.py`
validates the catalogues: exactly the fields above, unique IDs,
mediums that exist in [medium-options.md](medium-options.md),
and a prompt block that forbids generated text. A style that
cannot fill every field is not a style yet — it is a mood.

## Common failures

| Failure | Cause | Fix |
|---------|-------|-----|
| Every clip looks different | Prompt block paraphrased or skipped | Paste verbatim; check before regenerating |
| Style reads as a copy of a channel | Preset adapted from someone's videos, not from the card | Rebuild from the preset fields; change palette, type, structure |
| Medium fights the style | e.g. luxury product as stickman | Pick from the preset's medium list, or write a new card |
| Captions unreadable / text corrupted | Text generated inside the frame | Captions in edit or code; keep "no text" in the block |
| Short feels slow, long feels rushed | Wrong catalogue for the format | Re-pick from the correct list; do not stretch |
| Series drifts | Unrecorded small changes | Card is the lock; variations listed on the card only |

## Pass/fail style QC

Before generating the second clip, check the first against the
card: palette matches, accent is the only accent, caption band
is clear, no generated text, motion matches the preset's rhythm,
medium is the chosen medium. Any fail: fix the brief, not the
adjectives. After assembly, check the whole video: one style
throughout, structure as promised, ending loops (short) or
answers (long). If a viewer could not name the style in three
words, it was never locked.
