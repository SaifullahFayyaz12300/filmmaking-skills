# Localization plan — <film / episode title>

One plan per film or episode, covering every language version.
Localize the locked cut, for timing and meaning, never word for
word — and never ship a language nobody fluent has watched end to
end. Governing skill: [localization-dubbing](SKILL.md). Captions
and access: [accessibility-design](../accessibility-design/SKILL.md).
Voice locks: [voice-direction](../voice-direction/SKILL.md).
Release claims: [release-packaging](../release-packaging/SKILL.md).

## The film

- Film / episode:
- Source language:
- Locked source cut (file name, version, date, runtime):
- Format and audience (short / episode / long-form; age band):
- Series locks inherited, if any (glossary, voices, catchphrase):

## Language decisions

Decide per language from the audience: subtitles, dub, both, or
voice-over. Fewer checked languages beat many unchecked ones.

| Language / region | Form | Audience reason | Adapter | Fluent checker | Status |
|---|---|---|---|---|---|
| | subtitles / dub / both / voice-over | | | | |
| | | | | | |
| | | | | | |

- Same-language captions planned for each dubbed version: [ ]
- Songs decision per language (re-sung / subtitled / forced
  narrative):

## Source package (built once, reused per language)

- [ ] Dialogue list transcribed from the final mix (timecode in/out,
      speaker, exact words, overlaps, off-screen, whispers/shouts)
- [ ] Music-and-effects (M&E) track, or rebuild plan for ambience
      and effects under dubbed lines
- [ ] Intent notes per scene (joke, clue, insult strength, who lies)
- [ ] On-screen text inventory (section below)
- [ ] Pronunciation guide for names and terms

## Glossary and name lock

Decided once, in writing. Every subtitle file and dub script is
checked against this table; drift is a fail.

| Source term | Kind (name / place / invented term / catchphrase / title) | Approved rendering per language | Pronunciation | Notes (or deliberate non-translation) |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

- Formal/informal address plan (who uses which form, and where it
  changes):
- Numbers, units, dates, currency (convert or keep, consistently):
- Swearing / rating strength target per region:

## Adaptation notes

Translation is per timed line: meaning first, wording second,
punchline landing at the source beat.

| Timecode | Speaker | Source line / intent | Adaptation decision (idiom or joke recreated, register, condensation) | Language |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

- Jokes replaced with local equivalents (same size, same beat):
- Lines restructured so the revealing word lands late:

## Subtitle settings (per language)

Ceilings, not targets. Enforce mechanically, then watch muted.

| Language | Max chars/line | Max lines | Max chars/second | Min display | Script direction / font tested |
|---|---|---|---|---|---|
| | ~35–42 (Latin) | 2 | ~17 adult, lower for children | ~1 s | |
| | | | | | |

- [ ] Line breaks at phrase boundaries; names and number+unit unbroken
- [ ] No subtitle shown before its words are spoken
- [ ] Speaker dashes/labels where ambiguous or off-screen
- [ ] Proofread as text; muted watch at phone size passed

## Dub script and lip-sync

Lines written to the timecode window, read aloud against picture.
Close-up lip events matched; wide/off-screen favours meaning.

| Timecode window | Speaker | Shot size | Adapted line | Lip events to hit (closed lips, open vowel, still) | Pauses / breaths / overlaps |
|---|---|---|---|---|---|
| | | close-up / wide / off-screen | | | |
| | | | | | |
| | | | | | |

- [ ] No line time-stretched to fit; wording trimmed or padded instead
- [ ] Overlapping dialogue re-choreographed, not stacked
- [ ] Effort sounds, laughter, and interruptions marked in script

## Voice casting and locks

One voice per character per language, locked and inherited by the
next episode. Recasting mid-series is a recorded decision.

| Character | Language | Performer / generated voice + settings | Reference lines | Pronunciation choices | Register notes |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

- [ ] Age band, energy, and status read the same in the first seconds
- [ ] Names, numbers, and catchphrase tested before full recording
- [ ] Phone/radio/filtered lines and narration use the locked voice
- [ ] Intelligible crowd/background voices localized; texture left

## On-screen text

Every sign, letter, screen, label, and title card, treated by
decision. Generated gibberish in footage is damage, never text.

| Timecode | On-screen text | Story-critical or decoration | Treatment (forced narrative / re-typeset card / localized insert / leave) | Checked in rendered file |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

- [ ] Forced narratives timed like subtitles, never overlapping them
- [ ] Title cards and credits re-typeset per language, legal lines checked

## Cultural, legal, and regional checks

| Language / region | Humour & offence | Rating fit | Sensitive items (politics, religion, maps, real people) | Everyday life (units, dates, address) | Rights (music, lyrics, voices) | Signed off by |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |

## Mix and delivery (per language)

- Loudness/intelligibility target (same as source):
- Sync checked on phone speaker and headphones: [ ]
- File names carry film, version, language, and form: [ ]
- Metadata claims only languages that exist and were checked: [ ]
- Archive saved (dialogue list, adapted script, glossary, voice
  lock, subtitle file, QC verdict): [ ]

## QC gates (per language)

A fail returns to the stage that owns it. Gate 6 is the whole film,
as rendered, by someone fluent — sampling is not QC.

| Language | 1. Adaptation | 2. Timing/sync | 3. Voice | 4. Picture text | 5. Cultural/legal | 6. Fluent full watch | Verdict |
|---|---|---|---|---|---|---|---|
| | | | | | | | pass / fail |
| | | | | | | | |
| | | | | | | | |

## Pass/fail QC

- [ ] Form decided per language with the audience reason recorded
- [ ] Source cut locked; dialogue list from the final mix
- [ ] Glossary, name lock, pronunciation, intent notes followed
- [ ] Adapted for timing and meaning; punchlines at the source beat
- [ ] Subtitles within ceilings, none early, glyphs tested rendered
- [ ] Dub lines fit windows; close-up lip events matched
- [ ] One locked voice per character per language, consistent
- [ ] On-screen text inventoried and treated by decision
- [ ] Cultural, rating, sensitive-content, and rights sign-off
- [ ] Fluent full watch of the delivered file passed per language

A failed box is fixed in adaptation, where a line costs an edit —
not after release, where it costs the audience.
