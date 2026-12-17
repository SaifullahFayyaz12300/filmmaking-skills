---
name: lighting-design
description: Design light before generating or rendering — mood from light alone, motivated sources, and light continuity across clips. Use when a scene's feeling, time of day, or realism depends on how it is lit.
version: 0.1.0
---

# Lighting design

Use this skill when planning any scene whose mood must read before a word
is spoken. Light is the cheapest production value there is: the same
room, character, or landscape becomes romance, horror, luxury, or
documentary truth by light alone. It is also the first thing separately
generated clips disagree about — one clip dawn, the next noon — so light
is decided on paper, locked per act, and checked frame by frame, exactly
like identity and wardrobe.

Universal: any film, genre, medium (generated clips, code-rendered
video, 2D/3D animation, documentary), and any model. The vocabulary
below is written so a prompt, a renderer theme, and a human crew all
understand the same words.

## Decide these five things before generating

Write them in the lighting plot (template:
`lighting-plot-template.md`), one row per act or location:

1. **Source.** Where does the light come from in the story world — sun,
   window, lamp, neon sign, fire, screen, moon? Light with a visible or
   believable source (a *practical*) reads as real; light from nowhere
   reads as a render. Name the source in every prompt.
2. **Direction.** Front, side, back/rim, top, or under-light. Direction
   is emotion: side light sculpts and dramatizes, backlight separates
   and romanticizes, top light interrogates, under-light unsettles,
   flat front light informs (news, explainer) and flatters nobody.
3. **Quality.** Hard (sharp shadows, direct sun, bare bulb) or soft
   (diffused, overcast, large window, bounce). Hard = tension, noon,
   desert, interrogation. Soft = safety, memory, beauty, morning.
4. **Colour temperature.** Warm (candle, tungsten, golden hour),
   neutral (daylight), or cool (moonlight, fluorescent, neon blue).
   State warm/cool *contrast* too: warm subject against a cool
   background is the oldest depth trick there is.
5. **Ratio.** How dark the shadows go: high-key (bright, low contrast,
   comedy, kids, product) or low-key (mostly shadow, one lit area,
   horror, noir, luxury). Ratio is a number you can check in a frame:
   "three quarters of the frame below mid-grey" passes or fails.

## Mood recipes (starting points, then lock your own)

- **Golden hour romance/journey:** low warm sun from the side or
  behind, long soft shadows, haze in the air, warm highlights, cool
  blue shadows, rim light on hair/edges.
- **Neon night city:** cool ambient darkness, one or two saturated
  practical colours (signs, screens) as the only sources, wet or glossy
  reflections, faces lit by the sign colour, deep black between pools
  of colour.
- **Horror shadow:** low-key, single hard source, light that does not
  reach the corners, under-light or side light only, practicals that
  flicker or die, darkness as a place something can be.
- **Documentary truth:** motivated natural light, soft window key,
  honest shadows, no glamour rim, colour temperature of the real
  place; texture visible in raking light (see the texture gate in
  `code-video`).
- **Luxury/product:** one large soft source, controlled gradient
  background, a single hard edge/rim highlight to draw the silhouette,
  everything else falls to black or clean white.
- **Kids/bright comedy:** high-key, soft, warm, shadows lifted and
  friendly, saturated practicals, no true black anywhere.
- **Tomb/cave/interior mystery:** one carried source (torch, lantern,
  phone) with falloff into darkness, flicker, dust in the beam, faces
  lit from the source's real position.
- **Dawn hope / dusk ending:** light changing *is* the story beat —
  plan the change across shots deliberately (see continuity below),
  never let it drift by accident.

## Light continuity across clips

- **One lighting plot per act or location, locked.** Same source,
  direction, quality, temperature, and ratio in every clip of that
  act. A returning location returns to its light.
- **Time of day is a continuity field.** Dawn, noon, dusk, and night
  are different scenes even in the same place. Record it in the
  continuity lock (see `continuity-supervisor`) and the shot list
  (see `shot-design`); a clip that changes the hour uninvited fails QC.
- **Shadow direction must agree.** If the sun rakes from frame-left in
  the master, close-ups keep shadows falling frame-right. Mirrored
  shadows are the light equivalent of a flipped wardrobe logo.
- **Changes are motivated and stepped.** Light changes at a cut the
  story explains — a door opens, a lamp switches on, the sun sets over
  a montage — not a little warmer every shot.
- **Prompt it verbatim.** The lighting line ("low warm sun from
  frame-left, soft long shadows, cool blue shade, haze") goes into
  every prompt of the act unchanged, like the identity lock. For
  code-rendered video it lives in the shared theme constants
  (see `code-video`), never per-shot guesses.
- **Approve light on a still first.** One hero frame per act at the
  locked light (see `credit-saver`); clips are judged against it,
  not against memory.

## Practicals and motivated sources

- Put the source in frame when the scene allows it: the lamp, window,
  sign, fire, or screen that justifies the light. Viewers believe
  light they can see the reason for.
- A practical's colour *is* the scene's colour: candle scenes are
  amber, neon scenes take the sign's hue, screen-lit faces go cool.
  Do not light a candle scene with neutral daylight and add a candle.
- Flicker, sway, and falloff sell realism cheaply: fire and lantern
  light breathes, distance dims it, and the dark beyond stays dark.
- In animation and code renders, fake it honestly: gradient falloff
  from the source position, rim light on the source side, soft contact
  shadow under subjects, haze between depth layers. Flat even
  illumination is what makes 3D-look work read as flat shapes.

## Common failures

| Failure | Fix |
|---|---|
| Every clip a different time of day | Lighting plot per act; time-of-day in the continuity lock; verbatim lighting line in prompts |
| Flat, even, "render" light | One motivated source, direction + ratio chosen, shadows allowed to exist |
| Horror scene lit like a kitchen | Low-key ratio: most of the frame dark, one hard source, corners unlit |
| Romantic scene with noon overhead sun | Golden-hour recipe: low, warm, side/back, haze |
| Faces orange, world blue (or reverse) | Temperature contrast planned, skin kept natural (see `color-grade`) |
| Shadows flip direction between shots | Shadow direction recorded per act; check in frame QC |
| Practical in frame, light from elsewhere | Light must come from the visible source's position and colour |
| Night scene uniformly grey-blue | True blacks, pools of practical colour, falloff into darkness |

## Lighting QC (pass/fail)

Check extracted frames against the lighting plot, per act:

- [ ] Source is named, motivated, and (where planned) visible
- [ ] Direction and shadow fall match the plot in every shot
- [ ] Quality (hard/soft) and ratio (high/low-key) match the mood recipe
- [ ] Colour temperature and warm/cool contrast match; skin natural
- [ ] Time of day identical across the act; changes only where motivated
- [ ] Practicals light the scene from their real position and colour
- [ ] Texture reads in raking light; no smooth flat surfaces
- [ ] No clip invents its own light — hero frame comparison passes

Any unchecked box fails the shot. Fix the prompt's lighting line or the
render theme, regenerate/render only the failed shot, and re-check —
the same harness as `code-video` and `vision-editor`.
