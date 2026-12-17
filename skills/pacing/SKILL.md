---
name: pacing
description: Pace an AI-generated video so viewers stay — one beat per clip, cut on change not on the clock, breathers placed on purpose, dead seconds found and removed before they cost a regeneration. Use when planning beats or fixing a cut that drags.
---

# Pacing

Use this skill after the script is locked and before generating, and
again at the edit, whenever a video feels slow, rushed, or uneven.
Pacing is not speed. A fast video can bore and a slow video can grip;
what the viewer feels is the rate at which something *changes* — new
information, new stakes, a new image, a decision. Pacing is deciding
where those changes fall, how far apart, and what fills the gaps.
Decided on paper it is free; discovered after generation it costs
clips (see `credit-saver`, `script-doctor`, `streaming-editor`).

## The beat is the unit, not the second

Plan in beats: the smallest unit where something changes. A beat is
a reveal, a decision, a reversal, a joke landing, a vehicle entering
the frame, light failing. "The car drives along the lake" is not a
beat; it is the space between beats. Write the beat list first, one
line each, in order. If a line contains "and then" twice, it is two
beats pretending to be one. If a line changes nothing — no new
information, no new feeling, no new question — it is not a beat at
all, and it is the first candidate to cut.

For generated video the beat and the clip should line up: **one beat
per clip.** A clip carrying two beats usually delivers neither —
the model rushes the first, blurs the second, and the join between
them is where identity and continuity break (see
`continuity-supervisor`). A clip carrying no beat is expensive
wallpaper. When the beat list and the shot list have the same length
and the same order, the pacing is already half done.

## Cut on change, not on the clock

Clip length is a generation limit, not an editing rule. A ten-second
clip does not owe the film ten seconds:

- **Enter late.** Start the shot at the last moment the viewer can
  still follow: motion already underway, the door already opening,
  the line already beginning. The seconds where a subject settles,
  starts from rest, or waits to be noticed are dead on arrival.
- **Leave early.** Cut on the change, not after it: the reaction
  half-formed, the car mid-pass, the punchline word still ringing.
  The viewer's mind completes the motion, and the next shot inherits
  the energy. Lingering to "let it finish" is how generated clips
  expose their weakest frames — drift, melting detail, repeated
  motion usually arrive late in a clip, so leaving early is also a
  quality rule (see `vision-editor` salvage).
- **Trim the head and tail first.** When a cut feels slow, remove
  the first and last second of every shot before touching anything
  else. It is the cheapest pacing fix there is and it almost always
  helps, because generation pads both ends.

## Density by format

The right beat density depends on where the video lives. These are
starting points to test against, not laws:

| Format | Beat every | Notes |
|--------|-----------|-------|
| Short (under 60s) | 2–4s | No beat may be pure travel or pure reaction. If a clip cannot state its change in one line, merge or cut it. |
| Short-form episode (1–3 min) | 4–7s | One clear escalation per 30s; the midpoint must raise stakes, not repeat them. |
| Long-form (8–15 min) | 7–15s, varying | Density must *vary*: dense passages earn slow ones. Uniform density reads as a slideshow at any speed. |
| Cinematic / travel film | One change per shot, shots may breathe | The change can be light, geography, or scale instead of plot — but it must be nameable per shot. |

Whatever the format, plot the beats on a timeline before generating.
Clusters and deserts are visible on paper in a way they never are in
a script: three reveals in twenty seconds followed by ninety seconds
of driving is a pacing problem no edit can fully rescue.

## Escalation: beats must not repeat at the same level

A sequence of equal beats feels like standing still even when each
beat is good. Order beats so each one raises something — stakes,
scale, speed, intimacy, cost, or understanding. The classic failure
is the montage of equivalents: five beautiful passes, five jokes at
the same size, five facts at the same weight. The viewer learns the
pattern by the third and stops watching for the fourth. Fixes, in
order of cost: reorder so the strongest lands last, cut the weakest
equivalent, or change one beat's *kind* (a close-up among wides, a
quiet line among loud ones, a consequence among actions).

## Breathers are placed, not found

Slow moments are part of pacing, but they must be *placed*: after a
peak, before a reveal, at the one intentional stop in a journey. A
breather earns its length by contrast with what surrounds it and by
carrying one quiet change of its own — light shifting, a decision
forming, distance closing. Rules:

- **One breather per movement.** Two slow passages in a row are not
  twice as calm; they are a stall.
- **A breather still needs a beat.** Name its change. "Nothing
  happens, beautifully" works once in a film, at the moment the
  audience most needs rest, and only if the stillness itself is the
  subject.
- **Never open with the breather** and never place it before the
  hook has paid its first instalment (see `hook-writing`).

## Dialogue and caption pacing

Spoken lines pace differently from images. A line needs its words
plus a beat of reaction; cutting on the last syllable every time
makes dialogue feel breathless, and leaving a full second after
every line makes it feel dubbed. Alternate: cut tight inside an
exchange, breathe at the turn where the subject changes. For
captioned shorts, the caption change is itself a beat — a new line
of big bold text resets attention, so time caption changes to the
words that carry the change, not to fixed intervals (see
`voice-direction`, `vertical-framing`).

## Music and sound pace the cut

Tempo is a pacing decision made before the edit, not decoration
added after. A track's beat grid tells the viewer when to expect
change; cutting on or just before musical accents feels intentional,
cutting at random against them feels like a mistake even when each
shot is fine. Decide the tempo family in the brief, generate and cut
to it, and let one deliberate off-beat cut mark the moment that
matters most. Silence, used once, is the strongest accent available
(see `sound-design`).

## Finding dead seconds in an existing cut

Watch the assembled video once at 1.5× speed and note every moment
attention drops; those are the dead seconds, and they cluster in
predictable places: shot heads and tails, travel between locations,
reactions held past their information, establishing shots repeating
what the previous shot already established, and generated motion
that loops instead of progressing. For each one, in order: trim it,
cut it, or — only if the beat itself is missing — regenerate. Never
regenerate to fix pacing that a trim can fix (see `credit-saver`).

## Common failures

| Failure | Symptom | Fix |
|---------|---------|-----|
| Wallpaper clips | Beautiful shots, viewers leave | One named change per clip; cut clips that cannot state theirs |
| Equal-beat montage | Feels long at any length | Escalate, reorder strongest-last, cut the weakest equivalent |
| Padded heads/tails | Every shot starts and ends slowly | Enter late, leave early; trim first/last second everywhere |
| Two beats, one clip | Rushed, muddy, continuity breaks mid-clip | Split the beat list until beat = clip |
| Breather pile-up | Calm curdles into stall | One breather per movement, each with its own quiet change |
| Uniform density | Slideshow feeling in long-form | Vary density deliberately; dense earns slow |
| Caption metronome | Text changes feel mechanical | Time caption changes to the words that change something |
| Regenerating a trim problem | Credits burned, same pacing | Trim, then cut, then — last — regenerate |

## Pacing QC (pass/fail)

- [ ] Beat list written; every beat is one change, one line, no
      "and then" twice.
- [ ] Beat count and clip count match; no clip carries two beats or
      none.
- [ ] Every clip can state its change in one sentence.
- [ ] Beats plotted on a timeline; no unexplained cluster or desert.
- [ ] Each movement escalates; no three equivalent beats in a row.
- [ ] Breathers placed after peaks, one per movement, each with a
      named quiet change; none opens the video.
- [ ] Every shot enters late and leaves early; heads and tails
      trimmed before any regeneration was considered.
- [ ] Dialogue breathes at subject turns, cuts tight inside
      exchanges; caption changes land on the words that matter.
- [ ] Music tempo chosen in the brief; cuts land on accents, with
      at most one deliberate off-beat accent.
- [ ] Full cut watched at 1.5×; every attention drop noted and
      fixed by trim or cut before regeneration.
- [ ] No shot longer than five seconds, opening included; the
      visual cuts or visibly changes at least every five seconds
      (wide/push/detail sub-shots inside a longer beat), verified
      against the shot list with the longest shot reported.
- [ ] No repetition: consecutive shots never share
      location + scale + action, and transitions are varied and
      motivated — never the same transition back-to-back, never
      dull plain cuts throughout.

Ships with `pacing-map-template.md` — the beat list, timeline plot,
density and breather plan, and the dead-seconds pass, filled in
before generation and checked again at the edit.
