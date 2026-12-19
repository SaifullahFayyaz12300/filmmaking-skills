---
name: music-video-beat
description: Cut visuals to music so hits land — beat grid and bars, downbeat hero moments, build/drop mapping, lyric captions, loop points, frame-accurate beat math. Use when music drives the edit or making a music video or short.
version: 0.1.0
---

# Music-video beat

Use this skill whenever music is the skeleton of the cut — a music
video, a montage, a trailer passage, a dance or product short, any
edit where the viewer can tap a foot. It works for any genre, medium,
platform, or model, generated footage or code-rendered frames. The
beat structure of the *story* is [pacing](../pacing/SKILL.md), the
mix and sync effects are [sound-design](../sound-design/SKILL.md),
the opening promise is [hook-writing](../hook-writing/SKILL.md),
caption styling and loudness are
[streaming-editor](../streaming-editor/SKILL.md), and frame-exact
rendering is [code-video](../code-video/SKILL.md); this skill is the
grid that ties picture to track.

One rule governs everything below: **the track is locked first, and
the picture is cut to it — never the other way round.** A cut that
almost lands on the beat reads as a mistake at every bar, however
good each shot is. Decided on paper, sync is arithmetic; discovered
after generation, it costs clips (see
[credit-saver](../credit-saver/SKILL.md)).

## 1. Build the beat grid before generating anything

Pick the track (or its tempo and structure) before the shot list.
Then write the grid down — [beat-map-template.md](beat-map-template.md)
— because nobody holds a grid in their head accurately:

- **BPM** (beats per minute). Seconds per beat = 60 ÷ BPM.
  120 BPM → 0.5 s per beat; 90 BPM → 0.667 s; 140 BPM → 0.429 s.
- **Time signature and bar length.** Most popular music is 4/4:
  four beats per bar, so one bar = 4 × seconds per beat
  (2.0 s at 120 BPM). Note the exceptions (3/4 waltz, 6/8 sway)
  explicitly; do not assume.
- **The downbeat** — beat 1 of each bar, where phrases start and
  harmony changes. Find the first true downbeat (often not 0:00;
  intros, pickups, and count-ins offset it) and record its
  timestamp. Every later bar line is downbeat + n × bar length.
  If the track was performed live or generated, verify the grid at
  the end of the track too: tempo drift of even 1% puts the last
  chorus visibly off a grid drawn from the first bar.
- **Phrase structure.** Music thinks in 4- and 8-bar phrases.
  Mark where each phrase starts; those are the only places a
  section change will feel natural.

If there is no track yet, choose a tempo family in the brief
(slow 60–80, mid 90–115, driving 120–140, frantic 150+) and
generate to a click or a reference track at that tempo. Retiming
picture to a different tempo later means re-cutting every join.

## 2. Map track sections to shot energy

Divide the track into its musical sections and assign each an
energy level and a cutting rate *before* choosing shots. Shot
energy is scale, motion, and brightness combined; cutting rate is
beats per shot.

| Section | Musical job | Picture energy | Cutting rate |
|---------|-------------|----------------|--------------|
| Intro / pickup | Promise, tease | One strong image, held | 1 shot per 2–4 bars |
| Verse | Story, detail | Medium, readable action | 1 shot per 1–2 bars |
| Pre-chorus / build | Rising tension | Closer, faster motion, rising scale | 1 shot per bar, then per 2 beats |
| Drop / chorus | Payoff, release | Biggest scale or closest impact | 1 shot per 2 beats to 1 per beat |
| Breakdown | Contrast, breath | Stripped back, single subject | 1 shot per 2–4 bars |
| Final chorus | Payoff, bigger | Chorus energy plus one new element | As chorus, one surprise |
| Outro | Resolve or loop | Return to opening image, changed | Slowing, 1 shot per 2 bars |

Rules that make the map work:

- **Energy follows the track, not the footage.** A spectacular shot
  in the verse steals the chorus. Save the biggest image for the
  biggest downbeat; the second-biggest opens or closes.
- **Cutting rate is a ramp, not a switch.** Halve beats-per-shot
  across a build (4 → 2 → 1) so the drop arrives as the end of an
  acceleration, not a jump.
- **No shot over five seconds**, whatever the section. At slow
  tempos a 4-bar hold breaks this (4 bars at 70 BPM ≈ 13.7 s):
  subdivide with a push, a detail insert, or a scale change inside
  the beat, so the visual changes at least every five seconds
  while the musical phrase still breathes (see
  [pacing](../pacing/SKILL.md)).
- **One new thing per section.** A new location, scale, colour, or
  subject per section; everything new at once reads as noise and
  leaves the next section nowhere to go.

## 3. Cutting on the beat, and the one off-beat cut

- **Default: cut on the beat**, and prefer bar lines for section
  changes, beat 3 for mid-bar turns. The viewer feels these as
  intentional even without knowing why.
- **Cut on the motion, land on the beat.** The strongest sync is
  not the edit point itself but an event inside the shot — a door
  slamming, a head turning, a landing, a light switching — landing
  exactly on a downbeat. Plan one such *hit* per phrase and let
  ordinary cuts fill between hits.
- **Anticipation cuts** land 2–4 frames *before* the beat so the
  new shot's first readable frame coincides with the hit. A cut
  exactly on the transient can feel a frame late; test both.
- **Off-beat cuts are punctuation.** One deliberate off-beat cut
  per section — on the "and" between beats, or a beat early —
  marks the moment that matters most. A second one in the same
  section stops being emphasis and starts reading as sloppiness.
- **Never drift.** If cuts sit a consistent few frames after the
  beat, the whole video feels drunk. Nudge the picture track, not
  individual cuts, until hits sit on transients.

## 4. Downbeat hero moments

List the track's five biggest downbeats (first chorus, drop,
final chorus, the silence before it, the last hit) and assign the
five hero images to them before filling anything else. Hero
moments obey three rules:

1. **Arrive, don't already be there.** The hero image enters *on*
   its downbeat — cut in, reveal, or impact — so picture and music
   peak in the same frame. A hero shot that started two beats
   early spends its peak waiting.
2. **Give it room after.** Hold the hero image at least a full bar
   (within the five-second rule, via internal motion or a slow
   push) before the cutting rate resumes. Impact needs decay.
3. **Earn it with contrast.** The bar before a hero downbeat should
   be quieter, darker, closer, or emptier than what follows.
   Same-energy-before means no peak, only continuation.

## 5. Silence and the pause are beats

The strongest hit in most tracks is the one after a gap. A
one-beat or one-bar dropout before a drop, a held breath before a
chorus, a full stop before the final line — treat silence as a
shot, not an absence:

- Plan the visual for the gap: freeze, near-still, black frame,
  single held detail. Movement continuing through a musical stop
  wastes it.
- Keep ambience or room tone running under the gap at low level
  so it reads as intention, not a broken file (see
  [sound-design](../sound-design/SKILL.md)).
- Use it once per video at full strength. A second full stop must
  be shorter or it deflates the first.
- Comedy and reveal timing use the same mechanic at smaller scale:
  the pause before the punchline is a held beat (see
  [comedy-timing](../comedy-timing/SKILL.md)).

## 6. Lyric-synced captions

When there are lyrics (or a spoken hook over music), captions are
part of the rhythm section:

- **Caption changes land on beats.** A new line appears on the
  downbeat or the beat the word is sung — never mid-word, never a
  fixed interval. Word-by-word karaoke highlighting follows the
  sung rhythm, including held notes (the highlight holds too).
- **The key word gets the hit.** Size, weight, or colour emphasis
  lands on the word that falls on the downbeat; emphasis on an
  off-beat filler word fights the track.
- **One line per phrase.** If a line needs two caption cards, split
  at a bar line or a breath, not at a character count.
- **Captions are typeset in the edit, never generated** in the
  footage, and the caption band is reserved in composition before
  generating (see [vertical-framing](../vertical-framing/SKILL.md),
  [streaming-editor](../streaming-editor/SKILL.md)).
- Instrumental passages get no captions. Text over a drop competes
  with the hit; let the picture carry it.

## 7. Loop points for shorts

A looping short is a musical form: the last bar must hand back to
the first without a seam.

- **Cut the track on bar lines.** Loop length = a whole number of
  bars (commonly 4, 8, or 16). A loop that is 7.5 bars limps every
  repetition.
- **Match the seam visually:** last frame and first frame share
  composition, subject position, and motion direction, or the seam
  is a deliberate hard cut on the downbeat that reads as a new
  phrase. A half-matched seam reads as a glitch.
- **Put the hook at the seam.** The most replayable hit sits at
  bar 1, so the loop restarts on the peak, not on a wind-down
  (see [hook-writing](../hook-writing/SKILL.md)).
- Test three full loops back to back. If the join is findable by
  ear or eye on the third pass, it is not finished.

## 8. AI-generation specifics

Generated clips do not know where the beat is. Work around that:

- **Generate to a fixed duration on the grid.** Decide each shot's
  length in beats first (e.g. 4 beats at 120 BPM = 2.0 s), then
  generate a clip at least that long plus trim handles. A clip
  generated at an arbitrary length forces off-grid cuts.
- **Trim to the beat in the edit.** Heads and tails of generated
  clips are padded and drift-prone anyway; the beat grid tells you
  exactly where the trim belongs. Enter late, leave on the beat.
- **Don't trust generated audio sync.** Audio that comes with a
  generated clip (music, footsteps, impacts) is not locked to your
  track and often drifts within the clip. Mute it, replace it with
  the locked track and designed effects, and sync picture events
  to the track by eye and waveform, not by the clip's own audio.
- **Prompt the hit, not the rhythm.** "Lands exactly as the light
  flashes" is generatable; "dances in time to the music" is not.
  Ask for one visible event per clip and place that event on its
  beat in the edit (one beat per clip, see
  [pacing](../pacing/SKILL.md)).
- **Speed-ramp as a sync tool.** A clip whose action lands slightly
  early or late can be retimed ±10% invisibly to put the event on
  the beat — cheaper than regenerating (see
  [salvage-editor](../salvage-editor/SKILL.md)). Beyond ±15%,
  motion starts to look wrong; regenerate or re-cut instead.
- **Still-first for hero hits.** The downbeat hero frame is
  approved as a still, then animated, so the peak frame is exactly
  the composed one (see [credit-saver](../credit-saver/SKILL.md)).

## 9. Frame-accurate beat math (code video)

When frames are rendered by code (Remotion or similar), sync is
exact arithmetic — use it:

- **Frames per beat = fps × 60 ÷ BPM.**
  120 BPM at 30 fps = 15 frames/beat; at 24 fps = 12; at 60 fps = 30.
  90 BPM at 30 fps = 20. 128 BPM at 30 fps = 14.0625 — not an
  integer, so alternate 14/14/14/15-frame beats (or round each
  beat's start frame independently: `round(beat × fps × 60 / BPM)`)
  rather than accumulating a rounded step, which drifts.
- **Always compute from absolute beat number**, never by adding a
  rounded frames-per-beat repeatedly. Rounding per-beat from the
  origin keeps every hit within half a frame of true; accumulating
  compounds the error across the track.
- **Bar and phrase starts** are beat numbers divisible by 4 and 16
  (in 4/4): `startFrame(beat) = round(beat × fps × 60 / BPM) +
  firstDownbeatFrame`, where the offset accounts for any pickup or
  intro before the first downbeat.
- **Animate on the grid:** scale pops, caption reveals, and
  transitions keyed to `startFrame(beat)`; easing curves timed in
  beats (e.g. settle over half a beat) so a tempo change re-times
  the whole piece by changing one constant.
- **Verify against the waveform**, not just the math: render,
  overlay beat markers, and check the last chorus as well as the
  first bar. If the track drifts, the math is right and the track
  is not — re-grid per section (see
  [code-video](../code-video/SKILL.md)).

| BPM | s/beat | bar (4/4) | frames/beat @24 | @30 | @60 |
|-----|--------|-----------|-----------------|-----|-----|
| 90 | 0.667 | 2.667 s | 16 | 20 | 40 |
| 100 | 0.600 | 2.400 s | 14.4 | 18 | 36 |
| 120 | 0.500 | 2.000 s | 12 | 15 | 30 |
| 128 | 0.469 | 1.875 s | 11.25 | 14.0625 | 28.125 |
| 140 | 0.429 | 1.714 s | 10.29 | 12.86 | 25.71 |

## 10. Transition-on-beat rules

- **Hard cuts on beats; transitions across beats.** A dissolve,
  whip, or zoom transition is centred on its beat — starting a
  beat early, resolving on the downbeat — so the new shot is fully
  present at the hit. A transition that *starts* on the downbeat
  arrives late by its whole duration.
- **Transition length in beats, not seconds:** a half-beat whip at
  120 BPM is 0.25 s; the same whip at 90 BPM is 0.33 s. Specify
  transitions as fractions of a beat so they stay musical if the
  tempo changes.
- **Vary by section, repeat within section.** One transition type
  per section becomes that section's signature; the drop gets the
  one transition used nowhere else. Never the same transition
  back-to-back by accident, never plain cuts throughout a piece
  whose music is asking for hits.
- **Match cuts land on bar lines.** Same composition, new subject
  or location, exactly on the phrase start — the oldest trick in
  music video because it works.

## 11. Worked mini-example: 30 s short at 120 BPM

120 BPM, 4/4: beat = 0.5 s, bar = 2.0 s, 30 s = 60 beats = 15 bars.
At 30 fps: 15 frames/beat, 60 frames/bar. Structure: 2-bar intro,
4-bar build, 1-bar silence gap folded into the build's last bar,
8-bar drop/chorus that loops back to bar 1.

| Bars | Time | Section | Picture | Cutting |
|------|------|---------|---------|---------|
| 1–2 | 0:00–0:04 | Intro | Hero image A, slow push; title word on bar 2 downbeat | 1 shot / 2 bars (4 s) |
| 3–4 | 0:04–0:08 | Verse | Subject in motion, two angles | 1 shot / bar (2 s) |
| 5–6 | 0:08–0:12 | Build | Closer scale, motion rising | 1 shot / 2 beats (1 s) |
| 7 | 0:12–0:14 | Build peak | Fast inserts, one per beat | 1 shot / beat (0.5 s) |
| 8 | 0:14–0:16 | Silence gap | Near-still held detail, ambience only; last beat black | 1 held shot (2 s) |
| 9 | 0:16–0:18 | Drop | Hero image B enters *on* the downbeat, held with internal motion | 1 shot / bar |
| 10–12 | 0:18–0:24 | Chorus | Alternating wide/close hits on beats 1 and 3 | 1 shot / 2 beats |
| 13–14 | 0:24–0:28 | Chorus lift | New element, lyric captions on downbeats | 1 shot / bar |
| 15 | 0:28–0:30 | Loop bar | Composition matches bar 1, motion direction matched; cut to 0:00 on the downbeat | 1 shot / bar |

Checks against the rules: longest shot 4 s (under five); cutting
rate ramps 4 s → 2 s → 1 s → 0.5 s into the gap; the drop hero
arrives on its downbeat after contrast; one silence, used once;
loop is a whole 15 bars with the hook at the seam. Generated clips
are ordered at 4 s / 2 s / 1 s grid lengths plus handles and
trimmed to these bar lines in the edit.

## 12. Failure table

| Failure | Symptom | Fix |
|---------|---------|-----|
| Picture first, music after | Cuts near beats, never on them | Lock track/grid first; re-cut to bar lines |
| Grid from 0:00 | Sync worsens as video plays | Find first true downbeat; verify grid at the end |
| Hero spent early | Chorus feels flat despite big shots | Reserve biggest image for biggest downbeat; arrive on it |
| Same energy throughout | Drop indistinguishable from verse | Section map with cutting-rate ramp; contrast before hits |
| Off-beat everywhere | Sloppy, drunk feeling | Cuts on beats; one deliberate off-beat per section |
| Trusting generated audio | Footsteps/impacts drift off track | Mute clip audio; sync events to locked track |
| Accumulated rounding | Code render drifts by final chorus | Compute each beat from absolute beat number |
| Transition starts on downbeat | Every hit arrives late | Centre transition on beat, resolve on downbeat |
| Loop seam limps | Repetition stumbles | Whole-bar loop, matched seam, hook at bar 1 |
| Captions on a timer | Text fights lyrics | Caption changes on sung beats; key word on downbeat |
| Slow-tempo hold | 10 s+ static shot at 70 BPM | Subdivide inside the phrase; five-second rule stands |

## 13. Pass/fail QC

Before delivery, the cut passes all of:

- [ ] Track locked first; BPM, time signature, first-downbeat
      timestamp, and bar length written on the beat map
- [ ] Grid verified at the final chorus, not just bar 1 (no drift)
- [ ] Every section mapped to an energy level and cutting rate;
      rate ramps into builds, drops get the biggest image
- [ ] Five biggest downbeats listed, hero images assigned, each
      arriving on its downbeat with contrast before and room after
- [ ] Cuts on beats/bar lines; at most one deliberate off-beat cut
      per section; no consistent few-frames-late drift
- [ ] One visible hit (event in shot) lands on a downbeat per phrase
- [ ] Silence/pause used at most once at full strength, with a
      planned visual and ambience under it
- [ ] Lyric captions change on sung beats, key word emphasised on
      the downbeat, no captions over instrumental drops
- [ ] Shorts loop on whole bars with a matched seam and the hook
      at bar 1, tested over three loops
- [ ] Generated clips ordered to grid lengths plus handles, trimmed
      to the beat; generated audio muted and replaced
- [ ] Code-rendered beats computed from absolute beat number and
      checked against the waveform at start and end
- [ ] Transitions centred on beats, lengths specified in beats,
      varied by section, never identical back-to-back by accident
- [ ] No shot longer than five seconds at any tempo, longest shot
      reported; consecutive shots never repeat
      location + scale + action

A cut that fails QC is not "close enough" — off-beat by a little is
off-beat at every bar, and the viewer feels all of them.

Ships with [beat-map-template.md](beat-map-template.md) — the grid,
section/energy map, hero downbeats, caption and loop plan, filled
in before generation and checked again at the edit.
