# Prompt sheet

One sheet per sequence. Translate every shot before generating any of
them: locks copied verbatim, one action per prompt, gaps flagged —
never invented. Method: [SKILL.md](SKILL.md).

## Project

- Title:
- Format / aspect ratio / default clip duration:
- Medium (generated / code / 2D / 3D / stills / voice):
- Model(s) these prompts target:
- Style/look lock (paste verbatim block, or link + version):
- Standing exclusions for this project:

## Locks in force

| Lock | Document | Version | Governs (shots) |
|---|---|---|---|
| Identity — |  |  |  |
| Wardrobe — |  |  |  |
| Setting / continuity — |  |  |  |
| Lighting line per act — |  |  |  |
| Voice — |  |  |  |

## Per-shot translation

Copy this block per shot. Keep the fixed order; state absences
explicitly ("no dialogue", "empty street") instead of leaving slots
silent.

### Shot __ — brief in the director's words

> (paste the brief / script line exactly as given)

- **Intent → visible event:** (what the camera actually records;
  every feeling word accounted for)
- **Format line:** (aspect, duration, medium/style lock verbatim)
- **Subject lock:** (verbatim from identity lock)
- **Setting lock:** (place, time, weather, matching dressing)
- **One action:** (single verb; if it needs "and then", split)
- **Start state:** (= previous shot's end state if continuous)
- **End state:** (holdable frame the next shot can start from)
- **Camera:** (one size, one angle, at most one move)
- **Light:** (verbatim lighting line for the act)
- **Sound intent:** (ambience, one sync sound, dialogue verbatim
  or "no dialogue")
- **Exclusions:** standing + lock + this shot's specific trap
- **References:** (which reference controls what, if any)
- **Gaps / defaults:** (anything the brief did not say — flagged
  for the director, or the neutral default used, marked as default)

**Finished prompt (paste-ready):**

> (assembled in fixed order: format, subject, setting, action,
> camera, light, sound, exclusions; start/end states appended)

## Retry log

One variable per retry — never rewrite the whole prompt.

| Shot | Attempt | Slot changed | Change made | Result |
|---|---|---|---|---|
|  |  |  |  |  |

## Model quirks earned

| Model | Quirk (length, negatives, seeds, camera words) | Workaround |
|---|---|---|
|  |  |  |

## QC before spending

- [ ] Fixed order, no silent slots, absences stated
- [ ] Locks verbatim, versions recorded above
- [ ] One action, start/end states chain with neighbours
- [ ] Feelings translated to visible events; nouns counted
- [ ] Exclusions complete and non-contradictory
- [ ] Duration fits the action; nothing invented, gaps flagged
