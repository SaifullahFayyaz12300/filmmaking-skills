---
name: sound-design
description: Design the sound of an AI-generated video — dialogue, effects, ambience, and music that sell realism, bridge clip joins, and never fight the voice. Use when building or repairing a video soundtrack.
---

# Sound design

Use this skill when planning or fixing the audio of a generated video.
Viewers forgive a soft frame; they do not forgive sound that feels fake,
jumps at every clip join, or buries the voice. Generated clips arrive
with their own audio of uneven quality — sound design is deciding, clip
by clip, what stays, what is replaced, and what is layered over the joins
so the whole film sounds like one place and one take.

## The four layers, in priority order

1. **Voice.** Dialogue and narration sit on top, always intelligible on a
   phone speaker in a noisy room. If a line cannot be understood at low
   volume, nothing else matters — fix the line, the mix, or the caption
   (see `streaming-editor` for measured loudness and caption rules).
2. **Sync effects.** The sounds the picture promises: footsteps on gravel,
   a door latch, an engine note rising with speed, a cup set down. One
   wrong or missing sync sound breaks realism faster than a visual flaw,
   because the ear checks timing the eye forgives.
3. **Ambience.** The bed that says where we are: wind, room tone, distant
   traffic, birds, crowd murmur. Ambience is continuity glue — one
   unbroken bed across a cut hides the join better than any transition.
4. **Music.** Emotion and pacing. Music enters and leaves on story beats,
   ducks under voice, and never carries information the viewer needs.

Mix in that order. If two layers fight, the lower one loses.

## Rules that prevent the common failures

- **Never let ambience jump at a cut.** Generated clips each invent their
  own background. Lay one continuous ambience bed under the whole scene
  and fade each clip's own audio in and out under it, so the place never
  changes when the shot does. A sudden silence or a new room tone at a
  join is the loudest "AI video" tell there is.
- **Keep each clip's own audio when it is good.** Real generated sound
  that matches the picture (engine, weather, movement) beats a library
  replacement. Crossfade at joins — fade out, fade in, a short overlap —
  instead of hard-cutting audio, even when the picture hard-cuts.
- **One hero sound per beat.** A scene can have many sounds but one the
  viewer is meant to notice: the latch, the intake of breath, the coin
  landing. Spotlight it — dip everything else for half a second — or it
  drowns in the bed.
- **Silence is a sound.** A beat of near-silence before a reveal or
  punchline makes the next sound land twice as hard. Plan it; do not let
  music fill every gap out of fear.
- **Music must not announce what the picture already says.** Sad music
  over a sad face is doubling. Let music add what the picture cannot:
  dread under a calm frame, warmth under a cold one.
- **Fake crowd noise is worse than none.** A generated crowd that swells
  on cue or reacts a beat late reads as fake instantly (see
  `hollywood-character`). Prefer a low, steady murmur bed, or keep the
  crowd out of earshot and let one real reaction carry the moment.
- **Check on a phone speaker.** Most viewers hear small speakers and
  mono. If the mix only works on headphones — bass-heavy music, quiet
  dialogue, wide stereo effects — it does not work.

## Planning sound before generating

Sound decisions made in the script cost nothing; sound problems found in
the edit cost regenerations (see `credit-saver`, `script-doctor`):

- Write the hero sound into each beat of the script. If a beat has no
  sound idea, it is probably a beat with no event.
- Decide which clips keep their generated audio and which are muted and
  rebuilt. Dialogue clips: plan captions and short lines. Action clips:
  plan the sync effects list.
- Pick the ambience bed per location before generating, so every clip in
  that location is judged against the same place.
- Choose music by function, not taste: what should the viewer feel in
  this beat that the picture alone does not give them?

`sound-cue-template.md` in this folder is the fill-in cue sheet: per clip,
the voice, hero sound, ambience bed, music state, and join treatment.

## Join treatments (audio)

| Join | Treatment |
|------|-----------|
| Continuous action, same place | Ambience bed unbroken; clip audio crossfaded; no music change |
| Same place, time jump | Ambience dips or shifts (day birds → evening crickets); one sync sound marks the new time |
| New place | Ambience crossfades over ~1s, new bed arriving slightly before the picture (J-cut) or after (L-cut) |
| Reveal / punchline | Brief dip to near-silence, hero sound alone, then bed and music return |
| Ending | Music resolves or cuts on the final frame; ambience tails out, never chopped |

## QC checklist (listen, do not watch)

Play the film with the screen covered and check:

- [ ] Every line is intelligible at low volume on a phone speaker.
- [ ] No ambience jump, silence gap, or room-tone change at any join.
- [ ] Every visible impact, step, and machine has its sync sound, on time.
- [ ] One hero sound per beat, and it is clearly the loudest thing then.
- [ ] Music ducks under voice and never masks a line or a hero sound.
- [ ] No crowd swell, laugh, or reaction that arrives late or on cue.
- [ ] The ending resolves; nothing is chopped mid-sound.

Any fail is a mix fix first and a regeneration last — sound is the
cheapest layer to repair and the most expensive to ignore.
