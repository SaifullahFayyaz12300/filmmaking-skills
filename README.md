# filmmaking-skills

Reusable skills for AI filmmaking — the working methods behind real
productions, packaged so any AI model can follow them.

**Model-agnostic:** every skill works with any AI model that can read
instructions — GPT/Astra, Claude, Gemini, or open models. Multimodal models
that watch video and hear audio get the most from the QC checks.

## The skills

| Skill | What it does |
|-------|--------------|
| [`credit-saver`](skills/credit-saver/) | Make AI video with far fewer generation credits: plan first, approve cheap stills, generate once, salvage clean seconds instead of regenerating. Ships with generation-log and credit-budget worksheet templates. |
| [`hollywood-character`](skills/hollywood-character/) | Give a generated character Hollywood-level life and believable performance: casting from stills (with casting-sheet template), identity + voice lock, restrained acting, no fake crowd reactions. |
| [`continuity-supervisor`](skills/continuity-supervisor/) | Remember the past across clips: subject, wardrobe, light, environment, and motion state stay continuous from shot to shot. Ships with continuity-lock and shot-log templates. |
| [`streaming-editor`](skills/streaming-editor/) | Edit to streaming-platform standards: measured loudness, caption rules, invisible joins, pass/fail QC. Ships with edit-decision, caption style-card, and QC templates. |
| [`script-doctor`](skills/script-doctor/) | Fix the script before generating: two-second hook, one idea, one beat per clip, retention checks, loopable ending. Ships with a script brief template. |
| [`sound-design`](skills/sound-design/) | Sound that sells realism: voice on top, sync effects, one unbroken ambience bed across joins, music with a job. Ships with a sound cue sheet template. |
| [`voice-direction`](skills/voice-direction/) | Direct AI voices that stay the same person: voice lock (with template), short-line delivery, emotion without shouting, captions that carry the rest. |
| [`vertical-framing`](skills/vertical-framing/) | Compose for 9:16: platform dead zones, a caption band reserved before generating, subject placement, and reframing horizontal masters per shot. Ships with a frame sheet template. |
| [`thumbnail-design`](skills/thumbnail-design/) | Thumbnails that earn the click: one promise, three elements maximum, readable at phone size, a three-concept A/B system. Ships with a thumbnail brief template. |
| [`code-video`](skills/code-video/) | Cinematic video from code: a coding model executes the director's shot list literally — camera moves, light, exact text and timing — then frame-checks every shot pass/fail and fixes only what failed. Ships with director-brief and shot-score templates. |
| [`studio`](skills/studio/) | The whole film studio as role parts: one AI plays producer, director, camera director/DP, editor, and continuity/QC in turn — each role working from its own skill in this library — with gated handoffs (greenlight → shot list lock → per-shot spec → generation → assembly → QC gate → delivery) so no role works unchecked. Ships with production-board and handoff templates. |
| [`vision-editor`](skills/vision-editor/) | Edit with eyes: a vision model watches every clip frame by frame, finds the broken seconds (duplicated subjects, hallucinated text, identity drift), the editor role decides the cut on paper — best takes, trims, salvage vs regenerate — and code executes it exactly (joins with audio crossfades, big-bold captions, one loudness target, 16:9 + 9:16). QC frame-checks the output and only failed shots get fixed. Ships with clip-review and edit-decision templates plus prototype scripts (frame extraction + shot scoring). |
| [`color-grade`](skills/color-grade/) | One color look across separately generated clips: palette, contrast, saturation, skin tones, and black/white points defined before generation, a verbatim prompt look-block per act/location, mismatched clips matched in post (white balance and exposure first, creative look second), LUT discipline, Rec.709 SDR delivery, and pass/fail grade QC. Ships with a grade sheet template. |
| [`hook-writing`](skills/hook-writing/) | Write the first seconds that stop the scroll: the hook as a promise plus one open loop that must be paid off, a first frame that reads muted at phone size, first-line rules (mid-thought, no greeting/intro/logo, concrete, under three seconds for shorts), seven hook types with when to use each, re-hooks stacked for long-form and a loopable ending for shorts, AI-generation rules for the hook shot (approve the still, generate it last, single locked angle, text added in edit), ten scored variants instead of taste, and pass/fail hook QC. Ships with a hook sheet template. |
| [`pacing`](skills/pacing/) | Pace a video so viewers stay: the beat (one change) as the unit, one beat per generated clip, cut on change not on the clock — enter late, leave early, trim padded heads and tails before regenerating — beat density by format, escalation instead of equivalent-beat montages, breathers placed after peaks with a quiet change of their own, dialogue/caption and music-tempo pacing, and a 1.5× dead-seconds pass fixed by trim or cut before credits. Ships with a pacing map template. |
| [`shot-design`](skills/shot-design/) | Design each shot before generating: one size, one angle, at most one move per clip — the shot size ladder (extreme wide to extreme close-up) with cut-don't-zoom and wider-is-safer rules, camera angle and angle locks, a movement vocabulary ranked by generation-corruption risk (locked-off safest, orbit and interior POV most failure-prone, rear views wide against hallucinated badging) with safe alternatives, lens feel and depth of field in prompts, composition with lead room, depth layers, and caption-band clearance, lean coverage (master plus inserts, shot/reverse-shot limits, screen direction and the 180-degree rule, eyeline), and the fixed prompt order with start/end motion states for chaining. Ships with a shot list template. |

| [`style-presets`](skills/style-presets/) | Pick a locked look before generating: 20 viral Shorts presets and 20 long-form presets (stickman explainer/comedy, countdown, myth-vs-fact, neon tech, luxury product, dark horror, documentary, finance charts, true crime, and more), each with best-for, look, palette/type, motion/cuts, captions/audio, structure, avoid list, and a verbatim prompt block — plus 12 medium options (stickman, whiteboard, 2D, 3D, live-action look, real footage, paper collage, clay stop-motion, screen/UI, data-viz code, photo/archive, miniature diorama) that combine with any style. Style is the look, medium is how it is made; everything universal, any topic/genre/model, and users add their own presets with the style-card template, validated by `tools/check_styles.py`. |

| [`lighting-design`](skills/lighting-design/) | Mood from light alone: decide source, direction, quality, colour temperature, and ratio before generating — golden hour, neon night, horror shadow, practicals that motivate the light — with one locked lighting plot per act, shadow-direction and time-of-day continuity across clips, verbatim lighting lines in prompts, and pass/fail lighting QC. Universal: any film, genre, medium, or model. Ships with a lighting-plot template. |
| [`series-bible`](skills/series-bible/) | Lock a series identity in one versioned bible document: characters, sets, props, wardrobe, voice, visual rules, episode structure, recurring gags and sign-off — sorted into never-changes / changes-by-rule / free, with continuity carried across episodes, a changelog entry per episode, and pass/fail series QC. Universal: any series, genre, medium, or model. Ships with a series-bible template. |
| [`prompt-translator`](skills/prompt-translator/) | Translate a director's plain intent into model-ready prompts: a fixed prompt order (format, subject lock, setting lock, one action, camera, light, sound, exclusions) with no silent slots, feelings turned into visible events a camera could record, lock blocks copied verbatim and versioned, one action with start/end states that chain between shots, counted nouns, verbatim-or-absent dialogue, a three-source negative list (standing + lock + this shot's specific trap), one-variable retries, and pass/fail prompt QC before any credit is spent. Universal: any film, genre, medium, or model. Ships with a prompt-sheet template. |
| [`salvage-editor`](skills/salvage-editor/) | Rescue usable film from flawed AI generations instead of regenerating: five triage grades (clean / trim- / repair- / cover-salvageable / dead) with decision rules, finding clean seconds by mapping defect onset (head/tail trims, middle islands, split clips), a repair toolbox (crop/reframe, speed ramp and slow stretch, freeze-and-push, reverse, loop/ping-pong, mask/blur/patch toward plain surfaces, colour/exposure match, audio replacement and ambience bed, caption/title cover, cutaway/insert cover, J/L audio leads), cheapest-fix-first order of operations, salvage-vs-regenerate economics (credits vs edit time, identity-lock risk, deadline — and the cases that always regenerate: identity broken in a hero close-up, missing beat, defect is the subject), continuity re-checks after salvage, and the honest limit: no visible AI damage ships, judged at phone size, muted, in sequence. Universal: any film, genre, medium, or model. Ships with a salvage-log template. |

| [`comedy-timing`](skills/comedy-timing/) | Land jokes on purpose: every joke written as setup / pause / punchline / reaction before generating, the pause directed as a held near-still shot with ambience running, punchline last in its line, shot, and caption, captions revealed so they never spoil the last word, structures that survive generation (rule of three, callback, escalation, reveal, deadpan, visual gag, tag), cutting on the laugh, reaction coverage planned as locked shots, one beat per clip so a failed punchline never forces regenerating a good setup, and pass/fail comedy QC (muted, sound, 1.5×). Universal: any film, genre, medium, or model. Ships with a comedy beat sheet template. |

| [`trailer-cutting`](skills/trailer-cutting/) | Cut trailers and teasers from generated footage: the trailer as promise not summary — one-sentence promise, open question, and a named withheld payoff written before the cut; structure by length (teaser 15–30 s explains nothing, trailer 60–90 s in hook/world/escalation/withheld-climax movements, long ~2 min only with a second escalation wave and false calm); hook inside 3 seconds with no logos or establishing shots; escalation beats that raise one variable each while shot lengths shrink and scale alternates, one quiet beat before the climax; music as skeleton (drop on the withheld climax, one silence hit, signature sound); title-card discipline (all text typeset in the edit, never generated, one idea per card, real quotes only); dialogue lines over voiceover (VO ≤ 3 promise lines, never plot summary); generation tactics (trailer-only hero shots, harvested clean seconds, corruption-prone angles kept out of hero moments, hero frames pause-checked at full size); vertical cutdown as a re-cut, not a crop; failure table and pass/fail QC. Universal: any film, genre, medium, or model. Ships with a trailer beat sheet template. |

| [`dialogue-writing`](skills/dialogue-writing/) | Write lines characters would actually say: want / obstacle / turn written before any dialogue, nobody says exactly what they mean — subtext by deflection, displacement, status play, and the unsaid ending, with one plain line per scene allowed late; voice fingerprints (sentence shape, vocabulary field, habits, what they never say, register shifts) checked by blindfold test; exposition without the lecture (conflict, action with a label, the newcomer, narration of the invisible, never narrating the visible, no "as you know"); lines built for generated voices and captions — one idea per breath, pronunciation list, verbatim lock copied into prompts, caption-timed key words, lip-sync economy with a caption-led fallback, written silences; five rewrite passes (cut, subtext, fingerprint, ear, caption), failure table, and pass/fail QC before credits are spent. Universal: any film, genre, medium, language, or model. Ships with a dialogue sheet template. |

| [`retention-reading`](skills/retention-reading/) | Read why viewers leave and fix the right seconds: the curve split into hook / body / ending zones judged separately, the shape named before anything is touched (second-3 cliff, stairs, steady slope, valley, replay spike, end cliff), every dip mapped to a timestamp, beat, and named cause (promise broken, nothing changed, lecture, visible damage, payoff already given, confusion) after rewatching that second muted at phone size, then one decision — re-cut, re-hook, repost, or leave it — with exactly one variable changed per version, the prediction written before publishing, honest-numbers rules (own-format comparisons, small samples, click-through vs retention trade-off), and at most three lessons carried into the next brief. Universal: any film, genre, medium, platform, or model. Ships with a retention sheet template. |
| [`music-video-beat`](skills/music-video-beat/) | Cut visuals to music so hits land: track locked first, beat grid built before generating (BPM, bars, first true downbeat, drift checked at the final chorus), sections mapped to shot energy and cutting rate (intro/verse/build/drop/breakdown/final chorus/outro, rate ramping into builds, no shot over five seconds at any tempo), cuts on beats with one deliberate off-beat per section, five hero downbeats with the biggest image arriving on the biggest hit, silence as a planned beat, lyric captions changing on sung beats with the key word on the downbeat, whole-bar loop points for shorts with the hook at the seam, AI-generation rules (generate to grid lengths plus handles, trim to the beat, never trust generated audio sync, prompt the hit not the rhythm), frame-accurate beat math for code video (frames per beat, absolute-beat rounding, no accumulated drift), transition-on-beat rules, a worked 30 s / 120 BPM beat table, failure table, and pass/fail QC. Universal: any film, genre, medium, platform, or model. Ships with a beat map template. |

**Worked example:** [examples/40-second-short](examples/40-second-short/production-plan.md)
plans a generic 40-second vertical short end to end — brief, hook,
beat map, shot list, locks, lighting, sound, credit budget,
generation order, QC, delivery — with each section naming the skill
that governs it. See [examples/](examples/README.md).

Credit-saving is a headline concern of this library, not an afterthought:
most generation credits are burned on preventable failures — drifted faces,
corrupted angles, continuity breaks — and every skill here is written to
prevent the failures that cost the most.

## Using a skill

Each skill is a folder containing a `SKILL.md` instruction file (plus any
working templates). To use one:

- **With [skillpack](https://github.com/SaifullahFayyaz12300/skillpack):**
  `skillpack install github:SaifullahFayyaz12300/filmmaking-skills/skills/credit-saver`
- **Manually:** copy the skill folder into your assistant's skills directory,
  or paste the `SKILL.md` contents into your model's instructions.

## Skill format

```markdown
---
name: credit-saver
description: One line saying what the skill does and when to use it.
---

# Instructions the model follows...
```

The `name` must match the folder name, and the `description` must say
what the skill does and when to use it (a "Use when ..." trigger,
20–280 characters, no placeholder text, not ALL CAPS) so a model
picking skills can tell whether it applies. `tools/check_skills.py`
validates every skill in this repo and checks that every relative
markdown link (in skill files, templates, this README, and docs)
points at a file that exists; CI runs it on each push. Its tests live
in `tools/test_check_skills.py`. `tools/check_styles.py`
validates the style-presets catalogues (20 Shorts + 20 long-form
presets, required fields, unique IDs, known mediums, prompt
blocks that forbid generated text).

## License

MIT — use them, share them, build on them.
