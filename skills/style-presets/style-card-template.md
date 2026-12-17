# Style card template

Copy this file to lock a style for one video or series, or to
contribute a new preset to the catalogue. Keep every field —
`tools/check_styles.py` validates catalogue entries in this
exact shape. Universal rule: the style must work for any topic
in its genre, not only for one project or channel.

## For one video / series (fill in, then obey)

- **Video / series:**
- **Format:** Shorts 9:16 / long-form 16:9
- **Preset ID:** (from shorts-styles.md or long-form-styles.md,
  or your own below)
- **Medium:** (one from medium-options.md; note any hybrid split)
- **Palette:** (base colours + the single accent)
- **Type / captions:** (font feel, size, position, caption band)
- **Audio:** (voice, music, sound effects, silence rules)
- **Structure:** (the beats every episode follows)
- **Variable per episode:** (topic, prop, accent — list only
  what may change)
- **Never changes:** (everything else)
- **Prompt block (paste verbatim into every clip):** ""

## For a new catalogue preset (same fields as the 40 launch styles)

### S21 — Your Style Name

- **ID:** `your-style-id`
- **Best for:** The promise this style keeps, in one line
- **Look:** What a single frame looks like
- **Palette and type:** Base colours, the one accent, caption feel
- **Motion and cuts:** Camera and editing rhythm
- **Captions and audio:** Caption rules, voice, music, effects
- **Structure:** The beat sequence, opening to ending
- **Mediums:** `stickman`, `2d-animation`
- **Avoid:** The failure modes that break this style
- **Prompt block:** "one paragraph describing the look, ending
  with: no text in frame"

Rules for new presets:

- ID is unique, lowercase letters, digits, and single hyphens.
- Mediums must exist in medium-options.md (add the medium there
  first if it is genuinely new, with its lock rules).
- The prompt block must forbid generated text — captions and
  numbers are added in the edit or rendered from code.
- Original work only: describe a look, never copy a channel,
  creator, or another catalogue's presets.
- Universal: if the style only works for one character or one
  project, it is a production note, not a preset.
