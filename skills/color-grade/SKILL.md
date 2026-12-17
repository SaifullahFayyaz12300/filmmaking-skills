---
name: color-grade
description: Define and hold one color look across AI-generated clips — palette and contrast locked before generation, mismatched clips matched in post, and a pass/fail grade QC. Use when clips generated separately must match as one film.
---

# Color grade

Use this skill when planning the look of a generated film, or when clips
that should feel like one scene arrive looking like different days. Every
generated clip invents its own white balance, exposure, and saturation,
so an ungraded AI film drifts shot to shot even when subject and set are
locked. The grade is not decoration added at the end; it is a continuity
tool — the cheapest way to make separately generated clips read as one
place, one time of day, and one camera.

## The look is defined before generation

Decide the look on paper, in words a prompt and an editor can both use,
before the first clip is generated. A look invented in post cannot fix
clips that were generated in five different lights; a look defined first
can be prompted for, judged against, and matched to. Write down:

- **Palette.** Two or three dominant colors and one accent, named plainly
  ("cold blue-grey stone, deep green pine, warm amber skin and headlights
  as the only warm accent"). If a color is not in the palette, it should
  not dominate any frame.
- **Contrast.** Soft and low (hazy, lifted shadows, gentle highlights) or
  hard and high (deep blacks, bright whites, punchy separation)? Pick one
  per act; contrast drift is the drift viewers feel first.
- **Saturation.** Muted and filmic, natural, or vivid? State it as a level,
  not a mood: "saturation held below natural; only the accent color is
  allowed to be rich."
- **Skin tones.** The anchor everything else is judged against. Skin stays
  natural and consistent across clips even when the world around it is
  stylized — viewers forgive a teal sky, never an orange face.
- **Black and white points.** Where true black sits (crushed to pure black
  or lifted to dark grey) and where white clips (clean white or soft,
  creamy roll-off). These two points set the whole contrast feel.
- **Light quality.** Time of day, direction, and hardness of light belong
  to the look too (see `continuity-supervisor`): dawn, noon, and dusk are
  different grades, not just different brightness.

Approve the look on a cheap still first (see `credit-saver`): generate or
pick one hero frame per act, grade it to the written look, and keep it as
the reference every clip is judged against. Judging color from memory is
how drift starts; judging against a reference frame is how it stops.

## One look per act or location

- **A look may change between acts or locations, never inside one.**
  Dawn valley, midday pass, neon night street: each gets its own written
  look and its own reference frame. Within an act, the look is law.
- **Changes are motivated and stepped, not gradual.** The grade shifts at
  a cut the story explains — new place, new time — not a little warmer
  every shot until the scene has changed color unnoticed.
- **Returning to a location means returning to its look.** Same palette,
  same black point, same skin. If the story has changed the place (storm,
  nightfall), write the new look down as a new act look, deliberately.
- **Keep one element constant across looks** — skin tone, or the accent
  color — so the film still feels like one film when acts differ.

## Prompt wording for color consistency

Generators respond to concrete color language repeated verbatim. Build a
short look block and paste it into every prompt in the act, unchanged:

> "Color: muted teal-and-amber grade, cold blue-grey shadows, warm natural
> skin tones, low saturation except amber highlights, soft contrast,
> lifted blacks, creamy highlight roll-off, dawn light."

- **Repeat the block verbatim.** Synonyms are new instructions. "Warm
  golden" in one prompt and "orange sunset glow" in the next is two looks.
- **Name what to avoid as plainly as what to want:** "no neon saturation,
  no orange skin, no crushed black shadows, no HDR look" — generators
  default to vivid and sharp unless told otherwise.
- **Describe light, not just color.** "Overcast soft light, no hard
  shadows" holds exposure steadier than any color word.
- **Use the reference still.** Where the tool accepts image reference,
  feed the approved graded frame; where it does not, the verbatim block
  plus end-frame chaining (see `continuity-supervisor`) carries the look.
- **Do not ask the generator for the final grade.** Ask for a clean,
  consistent, slightly flat image and finish the look in post, where it is
  identical on every clip. Baked-in heavy grading cannot be matched or
  undone; a neutral clip can always be pushed.

## Fixing mismatched clips in post: match first, look second

When clips disagree, fix them in this order — never start with the
creative look on unmatched footage:

1. **White balance.** Make neutrals neutral: whites, greys, and concrete
   should carry no color cast, and skin should sit at the same warmth in
   every clip of the act. A warm clip next to a cold clip is the most
   visible mismatch there is.
2. **Exposure.** Match overall brightness and, more importantly, where
   skin and the hero subject sit. Two clips at the same average brightness
   still clash if the face is bright in one and murky in the next.
3. **Contrast and black/white points.** Align the darkest and brightest
   points so blacks are the same black across the cut.
4. **Saturation.** Bring the loudest clip down to the act's level rather
   than pushing quiet clips up; pushing up invents neon.
5. **Only then, the look.** Apply the act's creative grade — palette
   shaping, accent emphasis, vignette if any — identically to every
   matched clip.

Work shot by shot against the act's reference frame, toggling between
reference and clip, and check the joins by playing across each cut: a
match that holds on stills can still jump in motion when exposure drifts
inside a generated clip. If a clip's light is wrong in kind — noon sun in
a dawn act, hard shadows in an overcast scene — no grade fixes it;
salvage the clean seconds or regenerate (see `credit-saver`,
`vision-editor`). Grade fixes differences of degree, not of fact.

## LUTs: use, do not lean

- A LUT (look-up table) is a saved grade: useful to apply the approved act
  look identically to every clip, and to preview the look while editing.
- **A LUT goes on after matching, never instead of it.** The same LUT on
  unmatched clips makes five different looks with the same flavor.
- Keep LUT strength partial (roughly half to three-quarters) unless it was
  built from your own approved reference frame; full-strength stock LUTs
  are tuned for camera footage, not generated clips, and crush skin first.
- One LUT per act look, named and versioned with the project. A folder of
  unnamed LUTs tried at random is drift with extra steps.
- Whatever the LUT does, skin is checked after it, every time.

## Delivery color space, HDR, phone vs cinema

- **Deliver Rec.709, 8-bit, SDR** unless a platform explicitly asks for
  more. Rec.709 is what phones, browsers, and TVs assume; a file tagged
  with the wrong color space looks washed out or oversaturated everywhere
  it plays, and the fault will look like your grade.
- **HDR caution:** generated clips are SDR. Converting them to HDR adds no
  real highlight detail, and a bad conversion makes skin glow and blacks
  lift on HDR screens while looking fine on yours. Do not deliver HDR
  from generated sources unless you can check it on a real HDR display.
- **Phone first, cinema second.** Most viewers watch on a phone, often
  outdoors, at partial brightness. A grade that only works in a dark room
  — near-black shadows carrying story detail, subtle low-contrast
  separation — fails where it is actually watched. Keep shadow detail
  readable and subject/background separation clear at phone brightness,
  then let the big screen enjoy the same grade.
- Check the export, not just the timeline: re-import or play the delivered
  file and confirm color survived compression — heavy compression eats
  dark gradients first and turns smooth skies into banding steps. A
  whisper of grain over the final grade hides banding and unifies clips.

## Common failures and their fixes

| Failure | Cause | Fix |
|---------|-------|-----|
| Orange or waxy skin | Saturation/white balance pushed for the world, skin dragged along | Pull saturation down, re-neutralize white balance on skin first, protect skin while shaping the rest of the palette |
| Crushed blacks, detail lost in shadow | Contrast or LUT too strong; generator baked in hard blacks | Lift black point, soften contrast, reduce LUT strength; if detail is absent in the source clip, it cannot be recovered — regenerate flatter |
| Neon saturation | Generator default vividness, or quiet clips pushed up to match a loud one | Match down to the act level; cap the accent color only, desaturate everything else |
| Look drifting shot to shot | Look block reworded per prompt; clips graded individually from memory | Verbatim look block in every prompt; match each clip to the act reference frame, then one identical grade |
| Warm clip / cold clip at a cut | White balance invented per generation | Match white balance and skin warmth before any creative grade (step 1 above) |
| Washed out on upload, fine in editor | Wrong color-space tag, or HDR conversion of SDR clips | Export Rec.709 SDR, verify the delivered file, skip HDR from generated sources |
| Banding in skies and gradients | 8-bit compression on smooth dark gradients | Slight grain over the grade; avoid ultra-smooth dark gradients in prompts |
| One clip glows, neighbors look dull | Exposure/highlights unmatched | Match exposure on skin and hero subject, align white point, then re-check across the cut in motion |

## QC checklist (pass/fail)

Play the film through, then check joins frame by frame. Every line must
pass; a fail is a grade fix first and a regeneration only when the source
light is wrong in kind.

- [ ] Each act/location has one written look and one approved reference
      frame, and every clip in it matches that frame.
- [ ] No visible color or brightness jump across any cut inside an act.
- [ ] Skin tone is natural and the same warmth in every clip; no orange,
      waxy, or grey faces.
- [ ] Palette holds: dominant colors and the one accent are as written;
      nothing off-palette dominates a frame.
- [ ] Blacks are one consistent black; shadow detail the story needs is
      readable at phone brightness.
- [ ] Whites roll off as written; no blown, glowing highlights next to
      dull neighbors.
- [ ] Saturation sits at the act level everywhere; no neon clip, no
      washed-out clip.
- [ ] Look changes happen only at motivated act/location cuts.
- [ ] Delivered file is Rec.709 SDR and was checked after export, on a
      phone, not only in the editor.

Ships with `grade-sheet-template.md`: the written look per act, the
verbatim prompt block, reference-frame record, per-clip match notes, and
the QC checklist, filled in before generation and checked before delivery.
