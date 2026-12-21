---
name: localization-dubbing
description: Adapt a finished film for other languages — subtitle vs dub choice, translation for timing, lip-sync, voice continuity, on-screen text, and QC. Use when localizing any film or episode.
version: 0.1.0
---

# Localization and dubbing

Use this skill to adapt a finished, locked film for another language
or region — any film, genre, medium, platform, or model: a short, an
episode, a long film, documentary, explainer, or animation, whether
the voices are human, generated, or mixed.
[accessibility-design](../accessibility-design/SKILL.md) governs
same-language captions, subtitles as an access layer, and audio
description; [dialogue-writing](../dialogue-writing/SKILL.md) wrote
the original lines; [voice-direction](../voice-direction/SKILL.md)
locks how a character sounds; [comedy-timing](../comedy-timing/SKILL.md)
owns where the laugh lands; [streaming-editor](../streaming-editor/SKILL.md)
sets the finished-edit standard; and
[release-packaging](../release-packaging/SKILL.md) publishes each
language version honestly. This skill is the adaptation itself: which
form each language takes, how lines are re-written to fit time and
mouths, who voices whom in every version, what happens to words
inside the picture, and how each version is checked before release.

One rule governs everything below: **localize the locked cut, for
timing and meaning, never word for word — and never ship a language
nobody fluent has watched end to end.** A literal translation that
arrives late, runs long, or reads like a dictionary fails even when
every word is correct. The audience in the new language must get the
same story, the same jokes landing at the same beats, and the same
characters — in lines that fit the seconds and mouths available.

## 1. Decide per language: subtitles, dub, or both

Decide language by language, from the audience, not from habit.
Record the decision and its reason in the localization plan
([localization-plan-template.md](localization-plan-template.md)).

| Form | Choose when | Watch out for |
|---|---|---|
| Subtitles | Adult audience used to reading; documentary, interviews, real voices carry authority; budget or schedule is tight; many languages needed | Reading speed caps how much meaning survives; fast comedy and overlapping dialogue lose lines; young or new readers are excluded |
| Dub | Children or family audience; animation and generated characters; comedy and performance must land without reading; the platform/region expects dubbing; viewers watch while doing something else | Cost and casting per language; lip-sync limits; a weak voice recasts the character |
| Both | Flagship languages, accessibility commitments, platforms that let viewers choose | Two adaptations to check, not one; subtitle text and dub script will differ — that is correct, they solve different problems |
| Voice-over (narration over lowered original) | Documentary, news, explainer, unscripted material where the real voice is evidence | Never for acted drama; original and translation fighting in the mix |

Hybrid rules: a dubbed version still needs same-language captions
for deaf and hard-of-hearing viewers in that language
([accessibility-design](../accessibility-design/SKILL.md)); a
subtitled version still needs forced narratives for story-critical
on-screen text (section 7). Fewer checked languages beat many
unchecked ones — an unchecked language is a promise the film does
not keep.

## 2. Start from a locked, documented source

Localization starts only when the source cut is locked and named
(version, date, runtime). A picture change after translation
invalidates timings in every language at once.

Prepare the source package once, reused for every language:

- **Locked cut + dialogue list:** every spoken line with timecode
  in/out, speaker, and the exact words as heard — transcribed from
  the final mix, not copied from an early script. Mark overlaps,
  off-screen lines, whispers, shouts, and lines under music.
- **Music-and-effects (M&E) track:** the mix without dialogue, so a
  dub sits in the same world. If no M&E exists, budget to rebuild
  ambience and effects under dubbed lines; never duck the whole
  original mix and call it a dub.
- **Glossary and name lock:** character names, places, invented
  terms, catchphrases, and titles, with the approved rendering (or
  deliberate non-translation) per language. Names are decided once,
  in writing, not re-decided per episode.
- **Intent notes:** per scene, what must survive — the joke, the
  clue, the insult's strength, who is lying. Translators adapt
  intent; without notes they can only adapt words.
- **On-screen text inventory:** every sign, letter, screen, label,
  and title card, marked story-critical or decoration (section 7).
- **Pronunciation guide:** names and terms as the source says them,
  so each language makes a deliberate choice, not an accident.

## 3. Translate for timing, not literally

The unit of translation is the timed line, not the sentence. For
each line the adapter knows: start and end timecode, speaker, shot
size (close-up or wide/off-screen), and what the line must achieve.

- **Meaning first, wording second.** Idioms, jokes, and insults are
  recreated to do the same job at the same beat; a translated joke
  that needs explaining is replaced with a local joke of the same
  size, and the swap is noted in the plan.
- **Register is content.** Formal/informal address, slang level,
  swearing strength, and politeness forms carry character and plot.
  Match the relationship, not the dictionary: if the source marks
  two people becoming close by dropping formality, the adaptation
  must mark it too, with whatever device the language has.
- **Numbers, units, dates, currency:** convert when the audience
  would stumble, keep when the value itself is the point (a price
  in a story about that place). Be consistent within a film, and
  say numbers the way the language says them, not digit by digit.
- **Names and terms** follow the glossary lock (section 2) exactly,
  including spelling in subtitles and pronunciation in dubs.
- **Condensation is allowed, distortion is not.** Subtitles and
  dubs may drop filler, repetition, and false starts; they may not
  change who did what, soften a threat into a suggestion, or make a
  character politer, ruder, or smarter than the source.
- **Punchline position is locked.** The funny or revealing word
  lands at the same beat as the source
  ([comedy-timing](../comedy-timing/SKILL.md)); if the language's
  word order puts it early, restructure the line so it lands late.

## 4. Subtitle craft: readable at speed

Subtitles are read while watching; the limits below are ceilings,
not targets. Adapt them once per project in the plan, then enforce
them mechanically.

- **Line length:** at most two lines; roughly 35–42 characters per
  line for Latin scripts (fewer for wide scripts, set per language),
  broken at phrase boundaries — never split a name, a number from
  its unit, or an article from its noun across lines.
- **Reading speed:** aim at or below about 17 characters per second
  for adults, lower for children and family material; minimum
  display around 1 second even for a one-word line, so it registers.
- **Timing:** in on the first frame of speech (or a breath before),
  out before the next line or shot change forces a clash; never
  show a subtitle before its words are spoken — early subtitles
  spoil punchlines and reveals.
- **Shot changes:** avoid carrying one subtitle across a cut unless
  the line itself crosses it; a subtitle that survives a cut reads
  as belonging to the new shot.
- **Speakers:** dash or label when two speakers share a subtitle or
  the speaker is off-screen and ambiguous; one speaker per subtitle
  wherever the timing allows.
- **Script and glyphs:** test the actual words in the actual font —
  right-to-left direction, combining marks, and missing glyphs fail
  silently. Check the rendered file, not the text file.
- **Proofread as text, then watch muted.** Spelling, glossary terms,
  and line breaks first; then the muted watch at phone size
  ([accessibility-design](../accessibility-design/SKILL.md)).

## 5. Dub adaptation: lines that fit mouths

A dub script is written to the picture. Three fits, in order:

1. **Isochrony — same duration.** The adapted line starts and ends
   with the mouth. Lines are written to the timecode window, read
   aloud against the picture, and trimmed or padded with natural
   filler of the language — never sped up in the mix to fit.
2. **Lip-sync where it shows.** In close-up, match visible mouth
   events: closed-lip sounds (m, b, p) where lips meet, open vowels
   where the jaw drops, silence where the mouth is still. In wide
   shots, over shoulders, and off-screen, meaning and rhythm win
   over lip detail — spend adaptation effort where the audience can
   see it.
3. **Performance fit.** Breath points, pauses, laughter, effort
   sounds, and interruptions are part of the line. Mark them in the
   script; a dub that fills every pause sounds like a lecture over
   a film.

Practical rules: adapt from the dialogue list with timecodes, not
from subtitles (subtitles are already condensed); keep line counts
per scene close to the source so reaction shots still react to
something; overlapping dialogue is re-choreographed, not stacked;
songs are decided explicitly — re-sung in language, subtitled, or
left with a forced narrative — never half-translated by accident.

## 6. Voice casting and continuity across languages

Each character gets one voice per language, locked like any other
identity ([voice-direction](../voice-direction/SKILL.md)):

- **Cast for the character, not the original actor's fame:** age
  band, energy, roughness, comic timing, and status must read the
  same in the first three seconds. A hero who sounds like a
  sidekick in one language is a different film.
- **Voice lock per language:** performer or generated-voice settings,
  reference lines, pronunciation choices, and register notes,
  recorded in the plan and reused every episode. Recasting mid-series
  is a series-bible event, not a quiet swap.
- **Consistency inside the film:** the same voice for the same
  character in every scene, including phone/radio/filtered lines and
  narration; crowd and background voices localized where words are
  intelligible, left as texture where they are not.
- **Generated voices:** lock the exact voice, settings, and
  pronunciation list per language; test names, numbers, and the
  catchphrase before recording the whole film; a voice that cannot
  say the hero's name cannot carry the film.
- **Direction:** short lines, emotion without shouting, pauses
  directed — the same discipline as the source, plus sync checks
  against picture while recording, not after.

## 7. On-screen text and signage

Words inside the picture are decided item by item from the inventory
(section 2):

| Kind | Treatment |
|---|---|
| Story-critical (letter, message, sign the plot turns on) | Forced narrative subtitle at the moment it is read, or a clean localized insert if the shot allows; never leave the audience guessing |
| Title cards and credits | Re-typeset in the edit per language, same timing and hierarchy; names and legal lines checked, not machine-translated blind |
| Decoration (shop signs, posters, labels) | Usually left as world texture; replace only if it reads as a joke, an error, or an offence in the target region |
| Generated text in footage | Treat as damage, not content: it is never translated, because it never said anything ([streaming-editor](../streaming-editor/SKILL.md) QC) |

Forced narratives obey subtitle timing rules, sit clear of dialogue
subtitles (stack or sequence them, never overlap), and are checked
in the rendered file. If a sign must be replaced in picture, the
replacement is typeset in the edit — never generated into the shot.

## 8. Cultural, legal, and regional checks

A fluent checker who knows the region reviews, before release:

- **Humour and offence:** jokes, gestures, symbols, colours, and
  numbers that read differently; swearing and blasphemy strength
  matched to the intended rating, not just translated.
- **Rating and platform rules:** the version must still fit the age
  rating and content rules claimed for it in that region
  ([release-packaging](../release-packaging/SKILL.md)); a stronger
  dub can change the rating.
- **Sensitive content:** politics, religion, history, maps and
  borders, flags, and real-person references checked for the
  specific region; decisions recorded, not improvised per line.
- **Everyday life:** school, money, food, units, date formats,
  emergency numbers, and forms of address that would pull a local
  viewer out of the story if left foreign by accident — or kept
  foreign on purpose, consistently.
- **Rights:** music, lyrics, and voice performances cleared for the
  language/region being released; a dub is a new performance with
  its own permissions.

## 9. Mix and technical delivery per language

- Dubbed dialogue sits in the M&E at the same loudness target and
  intelligibility standard as the source
  ([streaming-editor](../streaming-editor/SKILL.md)); room tone and
  reverb match the shot, so voices belong to the space.
- Check sync on a phone speaker and headphones: drift that hides on
  studio monitors shows on small speakers.
- File naming carries film, version, language, and form
  (subtitles/dub/captions), so no platform or viewer is offered the
  wrong track; metadata claims only languages that exist and were
  checked.
- Archive per language: dialogue list, adapted script, glossary,
  voice lock, subtitle file, and QC verdict — the next episode
  inherits them instead of starting over.

## 10. QC gates per language

Every language passes the same gates, in order; a fail returns to
the stage that owns it.

| Gate | Checked by | Passes when |
|---|---|---|
| 1. Adaptation | Fluent adapter + intent notes | Meaning, register, jokes, and glossary match; lines fit their windows read aloud |
| 2. Timing/sync | Editor against picture | Subtitles within speed/length ceilings, none early; dub isochrony holds, close-up lip events matched |
| 3. Voice | Director | Casting and lock hold across scenes; names and catchphrase pronounced as locked |
| 4. Picture text | Fluent checker | Forced narratives present and timed; title cards re-typeset; no generated gibberish treated as text |
| 5. Cultural/legal | Regional checker | Humour, rating, sensitive items, rights signed off for that region |
| 6. Full watch | Fluent viewer, start to finish, as rendered | Story, jokes, and characters land; muted subtitle watch and phone-speaker dub watch both pass |

Sampling is not QC: gate 6 is the whole film, in the delivered
file, by someone fluent. Machine translation or generated voices
may draft; they never pass their own work.

## 11. Failure table

| Failure | Symptom | Fix |
|---|---|---|
| Literal translation | Correct words, wrong film; jokes explained, register flat | Adapt intent per timed line; recreate idioms and jokes at the same beat |
| Localizing an unlocked cut | Every language's timings break on the next edit | Lock and name the source cut; picture changes re-open all languages honestly |
| Subtitles too fast | Viewers read instead of watch; lines missed | Enforce characters-per-second ceiling; condense filler, split lines, fix in the edit not smaller text |
| Subtitle before speech | Punchline read before it is said | In-time on the spoken word; check reveals and jokes frame by frame |
| Dub lines too long | Rushed delivery, mouths stop before voices | Write to the timecode window, read aloud to picture, trim wording — never time-stretch voices |
| Lip-sync ignored in close-up | Closed lips, open sound; audience stops believing | Match visible lip events in close-up; relax only in wide/off-screen |
| Voice recast by accident | Hero sounds younger/rougher in one language or episode | Voice lock per language, reference lines, series inheritance |
| Glossary drift | Names and terms spelled three ways | Name/term lock decided once, checked mechanically in every file |
| Signage left to chance | Plot-critical letter unreadable; joke sign offends | Inventory every on-screen text; forced narrative, replace, or leave — by decision |
| Unchecked language shipped | Errors found by the audience, in public | Fluent full watch of the rendered file per language, or do not ship it |
| Dub over ducked original | Two voices fighting; music pumps | Build or rebuild an M&E track; mix the dub into the world |
| Rating changed by adaptation | Stronger language than the claimed rating allows | Regional check of swearing/content strength before release |

## 12. Pass/fail QC

Before any language version is released, it passes all of:

- [ ] Form decided per language (subtitles / dub / both /
      voice-over) with the audience reason recorded
- [ ] Source cut locked and named; dialogue list transcribed from
      the final mix with timecodes and speakers
- [ ] Glossary, name lock, pronunciation guide, and intent notes
      written once and followed in every language
- [ ] Translation adapted for timing and meaning: idioms and jokes
      recreated, register matched, punchlines landing at the source
      beat, no distortion of who did what
- [ ] Subtitles within line-length and reading-speed ceilings,
      phrase-boundary breaks, none shown before its words, script
      and glyphs tested in the rendered file
- [ ] Dub lines fit their windows read aloud; close-up lip events
      matched; pauses, breaths, and overlaps re-choreographed
- [ ] One locked voice per character per language, consistent
      across scenes and episodes; names and catchphrase as locked
- [ ] On-screen text inventoried and treated by decision: forced
      narratives timed, title cards re-typeset, decoration left or
      replaced deliberately
- [ ] Cultural, rating, sensitive-content, and rights checks signed
      off for the specific region
- [ ] Mix meets the source loudness/intelligibility standard;
      sync checked on phone speaker and headphones
- [ ] Fluent full watch of the delivered file, start to finish,
      passed — including muted subtitle watch where applicable
- [ ] Per-language archive saved (scripts, glossary, voice lock,
      subtitle file, QC verdict) for the next episode to inherit

A language version that fails QC is fixed in adaptation, where a
line costs an edit — not after release, where it costs the audience
the film was localized for.
