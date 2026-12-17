---
name: vertical-framing
description: Compose AI video for 9:16 vertical platforms — caption-safe zones, subject placement, and reframing horizontal shots without cropping the story out. Use when making or reframing video for vertical platforms.
---

# Vertical framing

Use this skill when the video will be watched on a phone in portrait —
Shorts, Reels, TikTok — whether it is generated vertical from the start or
reframed from a horizontal master. Vertical is not a crop of horizontal;
it is a different composition with its own dead zones, and framing for it
late is how heads, captions, and punchlines get cut off.

## The frame, in zones

A 9:16 frame (1080×1920) has three zones that matter:

- **Top dead zone (roughly the top 12%).** Platform UI lives here — title,
  search, live badges. Nothing essential goes here: no faces, no text you
  burned in, no action the viewer must see.
- **The stage (middle ~60%).** The subject lives here. For a talking or
  performing subject, eyes sit on the upper-third line of the *stage*, not
  of the full frame — lower than instinct says, because the top is UI.
- **Bottom dead zone (roughly the bottom 25–30%).** Caption, username,
  description, and action buttons cover this on every platform, and the
  exact height differs per platform. Design for the worst case: keep the
  bottom quarter free of anything that must be read or seen.

Rule of thumb: if losing the top eighth and bottom quarter would break the
shot, the shot is framed wrong for vertical.

## Caption-safe composition

- **Reserve the caption band before generating.** Decide where burned-in
  captions will sit (usually just above the bottom dead zone) and keep the
  subject's face, hands, and any hero prop out of that band. A subject
  framed in the upper two-thirds with the lower third left calm is the
  reliable default for captioned shorts.
- **One caption position for the whole video.** Captions that jump around
  to dodge the subject read as a mistake. Move the subject in the prompt,
  not the captions in the edit.
- **Big type needs empty background.** Word-by-word captions over a busy
  lower third are unreadable. Prompt for a plain floor, table, road, or
  wall behind the caption band.

## Composing the subject in 9:16

- **Single subject, centered or on a vertical third.** Two subjects side by
  side rarely survive 9:16; stack them (foreground/background, over-the-
  shoulder) or cut between them.
- **Headroom is small, footroom is the caption band.** Leave a sliver above
  the head; the space below the subject is not wasted, it is where text
  and platform UI go.
- **Movement is vertical or toward camera.** Lateral movement exits a
  narrow frame in a second. Approaches, reveals from below/above, and
  push-ins read far better than pans.
- **Scale reads bigger.** A medium shot in 16:9 is a close-up in 9:16.
  Prompt one shot size wider than the horizontal instinct, then check the
  subject still fills the stage.
- **Backgrounds simplify.** Vertical shows a slice of the location. One
  readable background element (a window, a sign-free wall, a road
  vanishing point) beats a detailed set that becomes noise.

## Generating vertical natively

- State the aspect ratio in the prompt *and* the composition ("subject in
  upper two-thirds, empty lower third, plain background behind captions")
  — ratio alone does not move the subject out of the dead zones.
- Approve a vertical still first and check it against the zones before
  animating; reframing a generated clip costs a regeneration, reframing a
  still costs a crop.
- Watch for horizontal habits in the model: subjects entering from frame
  left/right, wide establishing shots, text placed at the very bottom.

## Reframing a horizontal master

- **Reframe per shot, never one crop for the whole video.** Track the
  subject; a static center crop loses anyone who moves.
- If the subject cannot stay in the stage for a whole shot, that shot does
  not belong in the vertical cut — replace it, do not shrink the whole
  frame with blurred bars unless the format is a deliberate choice.
- Re-check captions after reframing: a caption band that was safe in 16:9
  sits inside the platform UI in 9:16.
- Keep the horizontal master. Vertical is a version, not a replacement;
  every reframe decision should be reversible.

## QC checklist (phone, real platform preview)

1. Top eighth and bottom quarter covered — does the shot still read?
2. Face and hands clear of the caption band in every clip?
3. Captions one position, readable over the actual background?
4. Subject never exits sideways mid-action?
5. First frame works as a thumbnail at feed size?

Ships with `vertical-frame-template.md`: zone map, per-shot framing notes,
and the caption-band decision, filled in before generation.
