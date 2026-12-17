---
name: series-bible
description: Lock a series identity in one bible document — characters, sets, props, wardrobe, voice, visual rules, and episode structure. Use when making episode two or later, or starting any recurring series.
version: 0.1.0
---

# Series bible

Use this skill when a video is not a one-off but an episode: a recurring
character, a returning set, a format viewers recognise in the first
second. A series bible is the single document that says what the series
*is*, so episode twelve looks, sounds, and behaves like episode one —
even when a different model, tool, or person makes it. Without it,
every episode quietly reinvents the character's face, the room, the
voice, and the ending, and the audience feels the drift before they can
name it.

Universal: any series, genre (comedy, documentary, explainer, drama,
kids, horror, travel, product), medium (generated clips, code-rendered
video, 2D/3D animation, live footage, mixed), format (shorts or
long-form), and any model or user. Fill in the template:
[series-bible-template.md](series-bible-template.md).

## The one rule

**The bible outranks memory, taste, and the current prompt.** If an
episode idea conflicts with a locked item, either the idea changes or
the bible is deliberately amended and versioned (see update discipline)
— never silently drifted. Every generation prompt, render theme, and
edit decision for the series is derived from the bible, not re-typed
from recollection.

## What to lock

Write each lock as something checkable in a frame or a waveform, not an
adjective. "Warm and cosy" cannot pass or fail; "one amber practical
lamp frame-left, deep blue window behind, no overhead light" can.

### Characters

One entry per recurring character:

- **Identity:** approved reference still(s), face/body proportions,
  hair, distinguishing marks, age read. The exact identity wording
  pasted verbatim into every prompt.
- **Performance:** how they move and react — energy level, gesture
  size, what they never do (never shout, never break the fourth wall,
  never handle small props, or whatever fits the series). See
  [`hollywood-character`](../hollywood-character/) for casting and
  performance locks.
- **Relationships:** who they are to each other, in one line each, so
  new episodes never contradict it.

### Sets and locations

- The recurring set as a floor plan in words: what is where, what is
  always in frame, what never appears.
- One approved master still per set; camera positions that are
  allowed (and angles that are banned because they break or expose
  the set).
- Time of day and lighting state the set lives in (see
  [`lighting-design`](../lighting-design/)); a returning location
  returns to its light.

### Props

- Hero props: exact description, size relative to the character,
  colour, condition (new, worn, chipped), and the verbatim prompt
  wording. One hero prop per episode is usually plenty.
- Prop discipline: where props may appear from, whether characters
  handle them or only point at / react to them, and what happens to
  them at the end (reset for next episode, or carried over).

### Wardrobe

- The default outfit per character, verbatim wording, colours, and
  what may vary (seasonal layer, episode-specific hat) versus what
  never changes (the signature colour, the silhouette).
- No readable logos or text on wardrobe unless the series owns them;
  generated text corrupts — add real text in the edit.

### Voice and sound

- Voice lock per character: pitch, pace, accent, energy, and the
  exact settings or reference clip (see
  [`voice-direction`](../voice-direction/)).
- Series sound identity: theme sting, ambience bed, signature sound
  effects, loudness target, and the music rule (see
  [`sound-design`](../sound-design/)).

### Visual rules

- Style and medium (see [`style-presets`](../style-presets/)): the
  locked look, palette, caption style and placement, aspect ratio,
  caption band, thumbnail system (see
  [`thumbnail-design`](../thumbnail-design/)).
- Camera grammar: allowed shot sizes and moves, maximum shot length
  (five seconds is a good default cap), angles that are banned for
  this series and why (see [`shot-design`](../shot-design/)).
- Colour grade: palette, contrast, black/white points (see
  [`color-grade`](../color-grade/)).
- Negative list: what must never appear — extra characters, crowds,
  readable generated text, modern objects in a period set, and so on.

### Episode structure

- The repeatable skeleton with timings, e.g. hook (0–2s) → setup →
  escalation → payoff → sign-off. State what each slot must contain
  and how long it may run (see [`hook-writing`](../hook-writing/),
  [`pacing`](../pacing/), [`script-doctor`](../script-doctor/)).
- The one-new-thing rule: each episode changes one variable (new
  prop, new guest, new location) against the locked background, so
  novelty reads clearly and generation risk stays contained.
- Runtime range, and what gets cut first when an episode runs long.

### Recurring gags and sign-off

- Running gags: the exact setup, the exact payoff line or visual, and
  how often they may appear (every episode, every third, finale only).
- Opening ritual and sign-off: verbatim wording, framing, and timing.
  These are the cheapest recognition a series owns — never improvise
  them per episode.

## What may change vs what never changes

Sort every element into three tiers. This table is the heart of the
bible; most series drift comes from an element nobody sorted.

| Tier | Meaning | Examples |
|---|---|---|
| **Never changes** | Identity of the series; changing it is a rebrand | Character face and signature outfit, set layout, voice, sign-off, caption style |
| **Changes by rule** | May vary only inside written limits | Guest prop, seasonal wardrobe layer, time of day for a special episode |
| **Free** | Episode author's choice | The joke, the topic, the one new thing, background dressing within the set rules |

If an element is not in the table, it is not decided — decide it
before generating, not after a clip disagrees.

## Bible document structure

Keep one file (the template) in this order:

1. Series in one line — premise, audience, format, runtime.
2. Never / by-rule / free table.
3. Characters (identity, performance, voice, wardrobe).
4. Sets and locations (master stills, allowed angles, light).
5. Props (hero props, handling rules).
6. Visual rules (style, palette, camera grammar, captions, negatives).
7. Sound identity.
8. Episode structure with timings.
9. Recurring gags, opening ritual, sign-off.
10. Continuity state carried between episodes (see below).
11. Episode log and bible changelog (see update discipline).

Reference stills live beside the bible and are named in it; a lock
without its reference image is a rumour.

## Continuity across episodes

- **Reset vs carry-over:** decide whether each episode resets the
  world (classic shorts) or carries state forward (serialised story).
  Write it down; mixing the two by accident reads as a mistake.
- **Carried state list:** anything episode N changes that episode
  N+1 must respect — a repaired prop, a new relationship, a season
  change. The episode log records it; the next episode's continuity
  lock starts from it (see
  [`continuity-supervisor`](../continuity-supervisor/)).
- **Within-episode continuity** is still per-shot work — motion
  state, wardrobe, light, and screen direction across cuts — owned by
  `continuity-supervisor`. The bible supplies the locked values; the
  supervisor enforces them shot by shot.

## Update discipline

- **Version the bible** (0.1, 0.2, … 1.0 at launch). Every episode
  notes which bible version it was made under.
- **Changelog per episode:** after each episode, append one entry —
  what was added, what was amended and why, what carried state
  changed. Amendments are deliberate decisions with a reason, never
  "the clip came out that way so we kept it" unless that choice is
  then written in as the new lock.
- **Amend, don't overwrite history:** keep the old wording struck
  through or in the changelog, so an old episode can still be
  reproduced or repaired.
- **Freeze during production:** no bible edits between greenlight and
  delivery of an episode except to fix an error; creative changes
  wait for the next episode. See [`studio`](../studio/) for gated
  handoffs — the bible is an input to greenlight, not a moving target
  during generation.

## Handoffs

- [`hollywood-character`](../hollywood-character/) — casting and
  performance detail behind each character entry.
- [`continuity-supervisor`](../continuity-supervisor/) — per-episode
  continuity lock and shot log, seeded from the bible.
- [`studio`](../studio/) — role gates; the producer checks the episode
  brief against the bible at greenlight, QC checks the finished
  episode against it at delivery.
- [`credit-saver`](../credit-saver/) — approved master stills and
  locked wording are what make first-try generation possible; the
  bible is a credit-saving document.

## Common failures

| Failure | Fix |
|---|---|
| Character's face/outfit drifts by episode five | Identity and wardrobe locks with reference stills; verbatim wording in every prompt |
| Set layout changes (door moves, window vanishes) | Master still + floor plan in words; allowed camera positions only |
| Voice becomes a different person | Voice lock with settings/reference clip; check against episode one, not last episode |
| Sign-off wording improvised each time | Verbatim sign-off in the bible; QC compares word for word |
| Every episode changes five things at once | One-new-thing rule against the locked background |
| A generated accident becomes the new normal | Amend the bible deliberately with a reason, or regenerate — never drift |
| New collaborator/model reinvents the format | Bible is the handoff; episode brief cites bible version |
| Serialised state contradicted | Carried-state list + episode log read before scripting |
| Captions/thumbnails change style weekly | Caption and thumbnail system locked in visual rules |

## Series QC (pass/fail)

Check the finished episode against the bible before delivery:

- [ ] Every character matches identity, wardrobe, and voice locks
- [ ] Sets match master stills; only allowed angles used
- [ ] Hero prop matches its lock; handling rules obeyed
- [ ] Visual rules hold: style, palette, camera grammar, shot cap,
      caption style and band, negative list clean
- [ ] Episode structure slots present, in order, inside their timings
- [ ] Opening ritual, recurring gag (if scheduled), and sign-off
      verbatim
- [ ] Exactly one new thing; everything else recognisably the series
- [ ] Carried state from previous episodes respected; new carried
      state logged
- [ ] Bible version cited; changelog entry appended for this episode

Any unchecked box fails the episode. Fix the episode, or amend the
bible on purpose with a version bump and a changelog reason — those
are the only two exits.
