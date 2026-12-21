---
name: accessibility-design
description: Design a film everyone can follow — captions and subtitles, audio description, readable on-screen text, flashing and motion safety, colour contrast, and plain language. Use when planning, editing, or releasing any film.
version: 0.1.0
---

# Accessibility design

Use this skill to make a film followable by viewers who cannot hear the
soundtrack, cannot see the picture clearly or at all, read a different
language, are sensitive to flashing or motion, or simply watch muted on a
small phone in bright light — any film, genre, medium, platform, or model:
generated footage, code-rendered frames, animation, or live-action look,
short-form or long-form, a single film or one episode of a series.
Dialogue is written with [dialogue-writing](../dialogue-writing/SKILL.md),
voices directed with [voice-direction](../voice-direction/SKILL.md), the mix
built with [sound-design](../sound-design/SKILL.md), loudness and caption
standards in the edit with [streaming-editor](../streaming-editor/SKILL.md),
the caption band reserved in the frame with
[vertical-framing](../vertical-framing/SKILL.md) and
[shot-design](../shot-design/SKILL.md), colour with
[color-grade](../color-grade/SKILL.md), pace with
[pacing](../pacing/SKILL.md), thumbnail text with
[thumbnail-design](../thumbnail-design/SKILL.md), series-wide locks with
[series-bible](../series-bible/SKILL.md), and the release itself with
[release-packaging](../release-packaging/SKILL.md); this skill is the layer
that makes sure none of those choices quietly lock part of the audience out.

One rule governs everything below: **access is designed in from the brief,
not bolted on after the cut.** Captions squeezed over a finished frame cover
faces. Audio description squeezed into a finished soundtrack has nowhere to
speak. A strobe effect discovered at upload has already cost the render.
Decided early, almost every access feature is cheap or free: a caption band
reserved before generating, pauses left where description will sit, text
typeset in the edit instead of generated into the picture, a palette that
separates by brightness as well as hue. Decided late, each one is a re-edit.

## 1. Write the access plan before generating

Before the first shot is prompted, fill in the access plan
([accessibility-plan-template.md](accessibility-plan-template.md)):

- **Who must be able to follow this?** Name the audiences in plain terms:
  viewers who watch muted, viewers who are deaf or hard of hearing, viewers
  who are blind or have low vision, viewers reading another language,
  viewers sensitive to flashing or camera motion, young or new readers,
  anyone on a small screen. A film "for everyone" that names nobody serves
  nobody in particular.
- **Which deliverables, per platform?** Sidecar caption file, burned-in
  captions, subtitle languages, audio-description track or version,
  transcript, content warnings. Decide per platform, because platforms
  differ in what they accept and display (section 11).
- **Three honest tiers.** A minimum you will always ship (proofread captions
  in the film's language, readable text, flashing check, measured loudness),
  a standard tier (subtitle languages checked by a reader of each, a
  transcript), and an extended tier where feasible (audio description,
  sign-language version, plain-language version). Write the tier on the plan
  so a skipped item is a decision, not an oversight — and so the release
  packaging never claims access the film does not have.
- **Locks for a series.** Caption style, speaker-name spellings, description
  voice, warning wording, and subtitle conventions are locked in the
  [series-bible](../series-bible/SKILL.md) and reused every episode, so a
  returning viewer never has to relearn how to watch.
- **Budget the access work like any other work.** Caption proofreading,
  translation checks, and description writing take time; scheduling them
  after the upload date is how they get skipped.

## 2. Captions, subtitles, and transcripts are three different things

Confusing them is the most common access failure:

- **Captions** (same language as the soundtrack) carry everything a viewer
  who cannot hear needs: dialogue, who is speaking, and meaningful sounds —
  a door slamming off-screen, music turning ominous, a phone buzzing.
- **Subtitles** (a different language) carry the dialogue translated, plus
  any on-screen text the story depends on. They assume the viewer can hear
  tone and sound effects.
- **A transcript** is the whole film as readable text: dialogue with
  speakers, meaningful sounds, and the visual information a reader needs,
  in order, ideally with timestamps. It serves deafblind readers, search,
  quotation, and anyone who would rather read.

A film may ship all three. What it must not do is ship one and call it
another: auto-translated subtitles are not captions, and a dialogue list is
not a transcript.

## 3. Captions that can actually be read

Write captions from the locked dialogue, then time and style them as a
reading experience, not a data dump.

- **Verbatim in meaning, edited only for reading speed.** Keep the words the
  character said — including the joke's exact wording and the name as
  spelled in the locks. Condense only when speech is too fast to read, and
  condense by removing filler, never by changing meaning, tone, or who is
  right in an argument. Never clean up a character's grammar or soften
  language the film itself keeps; captions that censor are a different film.
- **Name the speaker when it is not obvious:** off-screen voices, phone
  calls, several similar voices, a speaker with their back turned. Use the
  locked name spelling every time. Colour-coding speakers is a supplement,
  never the only signal (section 7).
- **Caption the sounds that carry story:** [door slams], [alarm stops],
  [crowd gasps], [music: slow piano]. Skip sounds the picture already shows
  plainly and sounds that change nothing. If a hearing viewer would react to
  it, a caption reader deserves it.
- **Reading speed is a hard limit.** As a working ceiling, keep captions at
  roughly 15–20 characters per second for adult audiences and slower for
  children or new readers; give every caption a minimum on-screen time of
  about one second even for a single word, and let a caption linger a beat
  after the line ends rather than vanishing with it. If a line cannot be
  read in its shot, the fix is in the edit — hold the shot, split the line
  across the cut, or trim the line — not smaller text.
- **Break lines at phrase boundaries.** One or two lines, broken where a
  speaker would breathe, never splitting a name, a number from its unit, or
  "not" from the verb it negates. The second line should not be a single
  orphaned word.
- **Timing serves comprehension and comedy.** A caption appears when the
  words are spoken, not before: early captions spoil punchlines, reveals,
  and jump scares for exactly the viewers captions exist for. Where a joke
  lands on its last word, reveal that word with the voice, not ahead of it.
- **Style: big, plain, high-contrast.** A clean sans-serif face, generous
  size relative to the frame, white or pale text on a dark plate or with a
  strong outline, consistent position in the reserved caption band (section
  6). Emphasis by weight or size, never by colour alone. Check the style at
  phone size, in bright light, over the brightest and busiest frames of the
  film — not over a black test frame.
- **Never cover the subject.** Captions sit in the band reserved before
  generating ([vertical-framing](../vertical-framing/SKILL.md)); if a shot
  puts a face, hands, or story-critical object in that band, move the
  caption for that shot or reframe the shot — do not shrink the caption.
- **Proofread the whole file as text.** Automatic captions mishear names,
  numbers, and technical words, and invent punctuation that changes meaning.
  Read every line against the locked dialogue, check numbers digit by digit,
  and watch once with sound off: the muted watch is the caption audience's
  film, and it must make complete sense.

## 4. Subtitles and other languages

- **Translate from the checked caption file,** never from automatic captions
  and never from memory of the script. The caption file is the locked text;
  every language version derives from the same source.
- **Translate meaning, not word order.** Idioms, jokes, and register are
  recreated in the target language or replaced with an equivalent effect; a
  literal translation that reads as nonsense is a failed subtitle, however
  accurate each word is. Condense for reading speed in the target language,
  whose reading pace and line length differ from the source.
- **Respect the script.** Right-to-left languages need correct direction,
  punctuation placement, and number handling; every language needs a font
  with full glyph coverage for its accents and characters, tested with the
  actual words — a missing glyph renders as a box at upload, in public.
  Line breaks follow the target language's phrase boundaries, not the
  source's.
- **Forced narratives:** translate on-screen text the story depends on — a
  sign, a letter, a phone message — as a subtitle at the moment it matters,
  so a viewer who cannot read the picture's language is not locked out of a
  plot point. Decorative background text is left alone.
- **A reader of the language checks the file.** Machine translation may
  draft, but a person (or a model genuinely fluent in that language, checked
  by one) reads the timed file before release. An unchecked language version
  is a promise in a language you cannot keep; shipping fewer, checked
  languages beats shipping many unchecked ones.
- **Label honestly:** language name in that language, correct metadata, and
  no "captions" label on a file that is only translated dialogue.

## 5. Audio description

Audio description (AD) narrates the visual story in the gaps of the
soundtrack for viewers who cannot see the picture. It is writing, not
commentary.

- **Describe what the story needs:** who entered, where we are, what changed,
  facial expressions that carry meaning, visual jokes, written text on
  screen, and actions dialogue does not mention. Skip what the dialogue
  already says and what any listener would assume.
- **Write in the present tense, plainly and specifically.** "Mara folds the
  letter twice and slides it under the door" — not "something emotional
  happens". Name characters consistently with the caption locks, introduce
  each by name at first appearance, and describe people by what the story
  makes relevant, in neutral terms.
- **Fit the gaps; plan the gaps.** Description lines are timed into pauses
  between dialogue. If the film is wall-to-wall talk, there is nowhere for
  AD to live — which is why the access plan (section 1) decides AD before
  the edit locks, so beats can breathe where description will sit. Where a
  platform supports it, an extended-AD version pauses the film for longer
  descriptions; that is a separate version, labelled as such.
- **Do not talk over the film's own peaks.** Never cover a punchline, a
  lyric, a sound effect the scene turns on, or a deliberate silence. If a
  description cannot fit without covering one, shorten the description.
- **Voice and mix:** a voice clearly distinct from every character, steady
  pace, recorded or generated cleanly and mixed so dialogue stays on top
  ([sound-design](../sound-design/SKILL.md)); the description ducks music,
  never the other way round. The same description voice across a series.
- **No spoilers, no interpretation.** Describe what is visible when it is
  visible; do not explain motives the picture leaves open or foreshadow
  what sighted viewers have not been shown yet.
- **Test by listening blind:** play the AD version with the screen covered.
  A listener must be able to retell the story, in order, including the
  ending. If they cannot, the description — not the listener — failed.

## 6. Readable on-screen text

Titles, labels, charts, signs, and lower-thirds are read under time
pressure, at phone size, often muted. Design them as reading, not decoration.

- **Typeset text in the edit; never generate it into the picture.**
  Generated text corrupts — wrong letters, drifting spelling — and cannot be
  corrected, translated, or read by assistive tools. The frame is generated
  text-free ([shot-design](../shot-design/SKILL.md) negative lists), and
  every word the viewer must read is added in the edit where it is exact.
- **Size for the smallest real screen.** Text that is elegant on a monitor
  is invisible on a phone. As a floor, essential text should read clearly
  when the frame is shown at phone width in bright light; if it does not,
  fewer words, bigger.
- **Hold text long enough to read twice.** Reading time is roughly the word
  count at a slow reading pace plus a beat to notice it appeared. A title
  card, chart, or list that vanishes before a slow reader finishes is
  decoration pretending to be information. When in doubt, hold it longer;
  nobody complains a label stayed a second too long.
- **Contrast and calm background.** Pale text on a dark plate or dark text
  on a pale plate, never bare text over busy, moving, or bright footage.
  One alignment, one typeface family, sentence case for sentences (all-caps
  only for very short labels), generous line spacing, no thin weights.
- **Respect platform furniture.** Keep essential text clear of the zones
  platforms cover with buttons, titles, and progress bars, and clear of the
  caption band, so captions and labels never fight for the same pixels.
- **Charts and diagrams label directly.** Name each series beside its line
  or bar rather than in a distant legend, use pattern or shape as well as
  colour to tell series apart (section 7), and say the takeaway in words —
  a viewer who cannot see the chart gets the takeaway from captions, AD, or
  narration.
- **Thumbnail text obeys the same rules** ([thumbnail-design](../thumbnail-design/SKILL.md)):
  few words, huge, high contrast, readable at the smallest size the platform
  shows. A thumbnail nobody can read is a blank thumbnail.

## 7. Colour, contrast, and visual clarity

- **Contrast is measured, not vibes.** For text and essential graphics, aim
  for a contrast ratio of at least 4.5:1 against their background (3:1 for
  very large text) — the widely used accessibility benchmark — and check
  the actual frames, including the brightest moment behind the text, not a
  style-guide swatch.
- **Never encode meaning in colour alone.** Red-versus-green, team colours,
  status lights, chart series, caption speaker colours: each also needs a
  word, shape, pattern, position, or brightness difference, so a viewer who
  cannot distinguish the hues loses nothing.
- **Separate by brightness first.** Subject against background, character
  against set, text against plate: if the separation survives converting a
  frame to greyscale, it survives most forms of colour-vision difference and
  a washed-out phone screen. Run the greyscale check on hero frames before
  the grade locks ([color-grade](../color-grade/SKILL.md)).
- **Grade for clarity, not only mood.** Crushed blacks and blown highlights
  hide action from low-vision viewers first. Keep faces and story-critical
  objects in a readable brightness range even in a dark scene, and check the
  darkest sequence on a phone at half brightness.
- **Palettes chosen with colour-vision differences in mind** — blue/orange
  separations read for far more viewers than red/green ones — cost nothing
  when chosen at the design stage and are expensive after the grade.

## 8. Flashing, motion, and sensory safety

Some viewers can be made ill by flashing images or strong motion. This
section is a safety practice, not a medical guarantee: when in doubt,
remove the effect.

- **Avoid rapid flashing.** As a working rule, no more than three flashes in
  any one-second span, and treat large-area, high-contrast, saturated-red
  flashing as the most dangerous kind — the combination most associated
  with photosensitive seizures. Strobe effects, rapid light flicker,
  lightning barrages, and fast alternating patterns are designed out or
  slowed down, not warned about and kept.
- **A warning is not a substitute for a safe cut.** If flashing survives
  because the story truly needs it, warn specifically before the film starts
  ("contains flashing images around 1:20") in the description and on screen,
  and use the platform's own warning field where one exists. Vague warnings
  protect nobody.
- **Check, do not assume.** Watch the finished cut specifically for flashing
  sequences — generated footage can invent flicker nobody prompted — and use
  a photosensitivity analysis tool where one is available. Any sequence that
  fails is re-edited, whatever it cost to generate.
- **Motion that sickens:** sustained camera shake, fast continuous zooms,
  spinning, strong parallax, and large moving patterns make some viewers
  nauseous. Prefer locked or slowly moving shots (which generation also
  survives better), cut rather than whip-pan between distant framings, and
  never let decorative background motion run behind text or captions.
- **Sound ambushes:** sudden loud peaks, screams, and alarms at full volume
  are a sensory hazard as well as a mixing fault. Measured loudness with
  controlled peaks ([streaming-editor](../streaming-editor/SKILL.md)),
  dialogue consistently intelligible above music and effects, and a warning
  where a deliberate shock is essential.
- **Content warnings, specific and early,** where the film contains material
  viewers may need to choose about — violence, death, self-harm, abuse —
  stated plainly before the film, not buried after the credits. Specific
  warnings respect the viewer; spoilers are avoided by naming the category,
  not the plot point.

## 9. Sound access beyond captions

- **Dialogue intelligibility is an access feature.** Voices on top of the
  mix, music and effects ducked under speech, no important line buried under
  a swell. A hard-of-hearing viewer with captions off should still follow
  most of the film; a viewer with captions on should not need them to rescue
  a bad mix.
- **Consistent level:** measured loudness across the film and across a
  series, so viewers are not riding the volume control between scenes or
  episodes.
- **Mono compatibility:** check the mix collapsed to mono — one earbud, a
  phone speaker, a hearing aid stream. Nothing essential may live only in
  one stereo channel.
- **Transcript published where viewers can find it** (section 2): linked
  from the description or pinned comment, with speakers, meaningful sounds,
  visual essentials, and timestamps for long-form.

## 10. Plain language and cognitive access

Access is also about understanding, not only sensing.

- **One idea at a time,** in narration, captions, and on-screen text. Short
  sentences, common words, terms defined the first time they are used, and
  no unexplained jargon or acronyms. Plain language is not dumbing down; it
  is removing every obstacle that is not the idea itself.
- **Signpost the structure:** chapters, section titles, and recaps at
  natural breaks ("So far: the bridge is out, and the boat leaves at dawn")
  let a viewer who lost the thread rejoin instead of leaving. A predictable
  series structure does the same work across episodes.
- **Consistent names for consistent things.** One name per character, place,
  and concept across dialogue, captions, description, and packaging;
  renaming mid-film taxes every viewer and loses some entirely.
- **Pace for processing:** a beat after a reveal, a number, or a new term
  before the next idea lands ([pacing](../pacing/SKILL.md)). Speed is a
  style; confusion is not.
- **Numbers spoken and shown together** where they matter, digits on screen
  while the voice says them, so a viewer can catch with either sense what
  they missed with the other.

## 11. Platform checks before release

Access features only count if the platform actually delivers them.

- **Sidecar files where supported** (a timed text file such as SRT or
  WebVTT): toggleable by the viewer, readable by search and translation,
  correctable after upload. **Burned-in captions where the format demands
  them** (muted short-form), styled to section 3. Some releases ship both;
  decide per platform on the access plan, and never rely on a platform's
  automatic captions as the only version.
- **Upload private first and check as rendered** ([release-packaging](../release-packaging/SKILL.md)):
  captions on and off, each subtitle language selected, AD track present
  and labelled, transcript link working, warnings visible where promised.
  Platform compression and cropping are only visible after processing.
- **Watch the way the audience watches:** on a phone at arm's length, muted
  with captions; at TV distance for long-form; screen covered with AD
  playing; greyscale pass on hero frames; brightest room you have.
- **Metadata tells the truth:** language fields, caption and AD labels, and
  accessibility claims in the description match the files actually uploaded.
  Claiming captions that are automatic and unproofread, or AD that does not
  exist, breaks trust with exactly the viewers the claim was for.
- **Fix access defects after release like any other defect.** A wrong name
  in captions, a missing subtitle file, a broken transcript link: correct
  the sidecar, re-upload, and note the correction. Access files are living
  assets, not upload-day confetti.

## 12. Where access is decided, stage by stage

| Stage | Access decisions made there |
|---|---|
| Brief | Audiences named, tier chosen, languages and deliverables listed on the access plan |
| Script | Plain language, one idea per line, pauses left for description, names locked |
| Shot design | Caption band reserved, text-free frames, no strobe or sickening motion prompted, subject separated by brightness |
| Generation | Negative lists exclude generated text and flicker; hero frames greyscale-checked |
| Edit | Caption timing and style, AD fitted to gaps, text held long enough, loudness measured, flashing check |
| Release | Sidecar vs burned-in per platform, files proofread, private upload checked as rendered, metadata honest |
| After release | Corrections to access files, viewer reports answered, lessons into the series bible |

A stage that skips its row pushes the cost — or the exclusion — downstream.

## 13. Failure table

| Failure | Cause | Fix |
|---|---|---|
| Captions cover faces and hands | Caption band never reserved | Reserve the band before generating; move or reframe the shot |
| Captions unreadable at phone size | Styled on a monitor, checked on black | Style big and plain; check at phone size over the busiest frame |
| Punchline spoiled by its own caption | Caption timed ahead of the voice | Reveal words with the speech, last word last |
| Wrong names and numbers in captions | Automatic captions never proofread | Read the whole file against the locked dialogue |
| Subtitles read as nonsense | Word-for-word machine translation, unchecked | Translate meaning from checked captions; reader of the language checks |
| Missing-glyph boxes in subtitles | Font lacks the script's characters | Test the actual words in the actual font before upload |
| AD talks over the joke | Description fitted after the edit locked | Plan AD at the brief; leave pauses; shorten, never cover peaks |
| Chart means nothing without colour | Series told apart by hue only | Direct labels plus shape/pattern; takeaway said in words |
| Text vanishes before it can be read | Hold time set by edit rhythm, not reading | Hold for a slow read plus a beat; fewer words, bigger |
| Strobe sequence ships with only a warning | Warning treated as a fix | Design flashing out; check the cut; warn specifically only if essential |
| Viewer made ill by camera motion | Shake, spin, and parallax used as energy | Locked or slow shots; cut instead of whip-pan |
| Dialogue buried under music | Mix built for headphones at full volume | Voices on top, duck under speech, mono check |
| "Captions available" but they are automatic | Metadata claims what was not made | Proofread sidecar uploaded; claims match files |
| Every episode captions differently | Style reinvented per episode | Lock access conventions in the series bible |

## 14. Pass/fail QC

Check before the release goes public, and again whenever an access file
changes:

- [ ] Access plan filled in: audiences named, tier chosen, deliverables per
  platform listed; packaging claims match it.
- [ ] Captions proofread in full against the locked dialogue — names,
  numbers, speaker labels, meaningful sounds — and the muted watch makes
  complete sense.
- [ ] Caption style readable at phone size in bright light over the busiest
  frames; captions clear of faces, story objects, and platform furniture;
  reading speed and minimum durations respected; no caption ahead of its
  words.
- [ ] Each subtitle language translated from the checked captions, checked
  by a reader of that language, glyphs and direction tested, forced
  narratives included, labelled honestly.
- [ ] Audio description (where in tier) fits the gaps without covering
  dialogue peaks, names characters consistently, reads on-screen text, and
  passes the screen-covered retell test.
- [ ] On-screen text typeset in the edit, sized for a phone, held long
  enough to read twice, high contrast on a calm background, clear of
  caption band and platform zones.
- [ ] Contrast of text and essential graphics meets the 4.5:1 aim (3:1 very
  large); meaning never carried by colour alone; hero frames pass the
  greyscale check; darkest sequence readable at half brightness.
- [ ] Flashing check done on the finished cut; no rapid flashing, or a
  specific early warning plus platform warning field where truly essential;
  motion and sound-ambush check done; content warnings specific and early.
- [ ] Dialogue intelligible above music and effects, loudness measured,
  mono check passed, transcript published and linked.
- [ ] Plain language pass: one idea at a time, terms defined, structure
  signposted, names consistent everywhere, numbers spoken and shown.
- [ ] Private upload checked as rendered: captions on/off, each language,
  AD track, transcript link, warnings; metadata honest.

Any unchecked box is fixed while the release is still private. A film is
finished when everyone it claims to be for can actually follow it.
