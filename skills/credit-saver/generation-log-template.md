# Generation log — <project>

One row per generation, written when the clip lands — not from memory
at the end. This log is what stops you paying twice for the same
failure: never repeat a prompt shape that already failed twice, and
record kept defects so they are not re-bought later.

Verdict key: `accept` (use as-is) · `salvage` (trim to clean seconds)
· `spare` (kept as a planned spare) · `reject` (do not use).
Failure causes: `drift` (face/wardrobe/light wandered) · `corruption`
(badging/text/hands — see the corruption-angle table) · `continuity`
(does not chain from the previous shot) · `motion` (wrong move, fake
physics) · `prompt` (the shot design itself was wrong).

| # | Shot | Prompt version | Setting (res / duration / tier) | Cost (credits) | Verdict | Clean seconds salvaged | Failure cause / defect |
|---|------|----------------|---------------------------------|----------------|---------|------------------------|------------------------|
| 1 | 01 | v1 | | | | ___ / ___ s | |
| 2 | 01 | v2 | | | | ___ / ___ s | |
| 3 | 02 | v1 | | | | ___ / ___ s | |
| 4 | 03 | v1 | | | | ___ / ___ s | |

## Per-shot roll-up

Fill in as shots close. A shot past 3 attempts stops: redesign the
shot, do not keep spending.

| Shot | Attempts | Credits spent | Accepted take | Clean seconds in final cut | Defect kept on purpose? |
|------|----------|---------------|---------------|----------------------------|-------------------------|
| 01 | | | | | |
| 02 | | | | | |
| 03 | | | | | |

## Lessons (pay once, learn once)

- Prompt shapes that failed twice — never repeat unchanged:
- Corruption angles confirmed on this generator (angle → safe
  alternative that worked):
- Settings that were good enough (cheapest tier that still passed):
