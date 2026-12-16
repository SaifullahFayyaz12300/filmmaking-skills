# Grade sheet — <project / episode>

Fill in one look block per act or location before generating. The grade is
a continuity tool: clips generated separately must read as one place, one
time of day, and one camera (see `color-grade`).

## Delivery

| Item | Decision |
|------|----------|
| Color space | Rec.709, 8-bit, SDR (default; change only with a reason) |
| HDR | No — generated sources are SDR (or: yes, checked on <display>) |
| Checked on | Phone at partial brightness + <other screen> |
| Grain over grade | None / light (to hide banding and unify clips) |

## Look per act / location

Copy this block for each act. A look may change between acts, never
inside one; keep skin tone or the accent color constant across looks.

### Act <n> — <location, time of day>

| Element | Decision |
|---------|----------|
| Palette (2–3 dominant + 1 accent) | |
| Contrast (soft/hard) | |
| Saturation level | |
| Skin tones | Natural, <warmth>; the anchor for every match |
| Black point (crushed / lifted) | |
| White point (clean / creamy roll-off) | |
| Light quality (direction, hardness) | |
| Reference frame (file, version) | |
| LUT (name, version, strength) | |

Verbatim prompt look block for this act (paste unchanged into every
prompt; include the avoid-list):

> "Color: <palette grade>, <shadow color>, natural skin tones,
> <saturation rule>, <contrast>, <black point>, <white roll-off>,
> <light>. No neon saturation, no orange skin, no crushed blacks,
> no HDR look."

## Per-clip match log

Match in order — white balance, exposure, contrast/black-white points,
saturation — then apply the act look identically. Note only what was
corrected; a clip whose light is wrong in kind is salvaged or
regenerated, not graded harder.

| Clip | Act | WB fix | Exposure fix | Contrast / points | Saturation | Look applied (LUT + strength) | Join check (pass/fail) |
|------|-----|--------|--------------|-------------------|------------|-------------------------------|------------------------|
| 1    |     |        |              |                   |            |                               |                        |
| 2    |     |        |              |                   |            |                               |                        |
| 3    |     |        |              |                   |            |                               |                        |
| 4    |     |        |              |                   |            |                               |                        |

## Failure watch

- Orange/waxy skin → re-neutralize on skin first, pull saturation down.
- Crushed blacks → lift black point, cut LUT strength; absent detail
  means regenerate flatter.
- Neon saturation → match loud clips down, never quiet clips up.
- Drift shot to shot → verbatim look block; match to the reference frame.
- Washed out on upload → check Rec.709 SDR export tag, verify the file.

## Grade QC (pass/fail, before delivery)

- [ ] One written look + approved reference frame per act; every clip
      matches it
- [ ] No color or brightness jump across any cut inside an act
- [ ] Skin natural and same warmth everywhere; no orange/waxy/grey faces
- [ ] Palette and single accent hold; nothing off-palette dominates
- [ ] One consistent black; needed shadow detail readable on a phone
- [ ] Whites roll off as written; no glowing clip beside dull neighbors
- [ ] Saturation at act level everywhere; no neon, no washed-out clip
- [ ] Look changes only at motivated act/location cuts
- [ ] Delivered file Rec.709 SDR, checked after export on a phone
