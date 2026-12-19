# Beat map — <video title>

One map per music-driven video, filled in before generating and
checked again at the edit. The track is locked first; the picture
is cut to this grid. Governing skill:
[music-video-beat](SKILL.md).

## The track

- Track / source:
- BPM:
- Time signature (assume 4/4 only if verified):
- Seconds per beat (60 ÷ BPM):
- Bar length (beats per bar × seconds per beat):
- First true downbeat at (timestamp, not assumed 0:00):
- Grid verified at final chorus? [ ] yes — drift, if any:
- Total length / total bars (whole bars for a loop?):

## Section and energy map

| Bars | Time | Section | Energy (1–5) | Beats per shot | Picture |
|------|------|---------|--------------|----------------|---------|
| | | Intro | | | |
| | | Verse | | | |
| | | Build | | | |
| | | Drop / chorus | | | |
| | | Breakdown | | | |
| | | Final chorus | | | |
| | | Outro / loop | | | |

- Cutting rate ramps into each build (e.g. 8 → 4 → 2 → 1 beats)?
  [ ] yes
- One new element per section (location / scale / colour / subject):
- Longest shot (must be ≤ 5 s at any tempo):

## Hero downbeats

The five biggest downbeats, biggest image on the biggest downbeat,
arriving on the hit with contrast before and room after.

| # | Bar / time | Musical event | Hero image | Contrast before |
|---|-----------|---------------|------------|-----------------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

- One visible hit (event inside the shot) per phrase? [ ] yes
- Deliberate off-beat cut (max one per section) — where and why:
- Silence / pause (once at full strength) — where, visual, ambience:

## Captions and lyrics

- Lyric lines mapped to bars/beats? [ ] yes — split at bar lines
  or breaths, never mid-word
- Key word on each downbeat, emphasis planned:
- Instrumental passages left caption-free: [ ] yes
- Caption band reserved in composition before generating: [ ] yes

## Loop plan (shorts)

- Loop length in whole bars:
- Seam: last frame vs first frame (composition / position /
  motion direction matched, or deliberate downbeat hard cut):
- Hook sits at bar 1? [ ] yes
- Three back-to-back loops tested, seam not findable: [ ] yes

## Generation and render

- Shot lengths ordered in beats (+ trim handles), per section:
- Generated clip audio muted, locked track + designed effects:
  [ ] yes
- Speed-ramps needed to land events on beats (keep within ±10%):
- Code render: fps, frames per beat (fps × 60 ÷ BPM),
  first-downbeat frame offset:
- Beats computed from absolute beat number (no accumulated
  rounding): [ ] yes — waveform checked at start and end: [ ] yes

## QC sign-off

- [ ] Cuts on beats/bar lines, no consistent few-frames-late drift
- [ ] Transitions centred on beats, lengths in beats, varied by
      section
- [ ] No shot over five seconds; no repeated
      location + scale + action back-to-back
- [ ] Watched once muted (picture rhythm) and once eyes-closed
      (track structure) — both tell the same story
