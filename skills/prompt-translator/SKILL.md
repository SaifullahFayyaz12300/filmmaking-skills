---
name: prompt-translator
description: Translate a director's plain intent into model-ready prompts — locked blocks, one action per clip, negative lists, and start/end states. Use when turning a script, brief, or shot list into generation or render prompts.
version: 0.1.0
---

# Prompt translator

Use this skill at the exact moment a human idea becomes a machine
instruction. Directors speak in intent — "she realises the letter is a
lie, make it hurt" — and models execute in surfaces: subject, action,
camera, light, duration, exclusions. Most failed generations are not
model failures; they are translation failures. The prompt asked for a
feeling instead of a visible event, packed three actions into one
clip, contradicted itself, or left the one detail that matters —
identity, wardrobe, direction of travel — to chance. This skill is
the disciplined middle step: intent in, one unambiguous prompt per
shot out, with everything that must not drift copied verbatim.

Universal: any film, genre, medium (generated clips, code-rendered
video, 2D/3D animation, stills, voice, music), format, and any model
or user. The method is model-agnostic on purpose: when a model has
its own syntax (weights, seeds, reference slots, negative fields),
the translation fills those slots — it does not change what the shot
is. Fill in the template:
[prompt-sheet-template.md](prompt-sheet-template.md).

## The one rule

**Translate, never invent.** Every element in the finished prompt
traces to the brief, the script, or a locked document (identity
lock, continuity lock, style preset, lighting plot, series bible).
If the brief does not say it and no lock covers it, the translator
does not quietly add it — the gap is flagged in one line and either
the director decides or the safest neutral default is used and
marked as a default. Invented details are how a character gains a
hat in shot four that nobody approved and continuity dies.

## The fixed prompt order

Write every prompt in the same order, so a missing slot is visible
at a glance and two prompts can be diffed line by line:

1. **Format line.** Aspect ratio, duration, medium/style lock
   (the verbatim style or look block, never re-typed from memory).
2. **Subject lock.** Who/what is in frame, copied verbatim from the
   identity lock — appearance, wardrobe, distinguishing marks.
   Paraphrasing a lock is breaking it: synonyms drift faces.
3. **Setting lock.** Place, time of day, weather, set dressing that
   must match neighbouring shots, from the continuity lock.
4. **One action.** A single visible verb with a start state and an
   end state (see below). If the sentence needs "and then", it is
   two shots.
5. **Camera.** One size, one angle, at most one move, in the
   vocabulary of `shot-design` — and the safe alternative when the
   brief asks for a corruption-prone move.
6. **Light.** The verbatim lighting line for the act, from
   `lighting-design` — source, direction, quality, temperature.
7. **Sound intent** (where the model generates audio): ambience,
   one sync sound, dialogue line verbatim or "no dialogue".
8. **Exclusions.** The negative list (below), last, every time.

A prompt that cannot fill a slot says so explicitly ("no dialogue",
"empty street", "locked-off camera") — silence in a prompt is an
invitation for the model to improvise that slot.

## Intent → visible event

Feelings, themes, and backstory do not render. Translate each into
something a camera could record:

| Director says | Prompt says |
|---|---|
| "She realises the letter is a lie" | "Her eyes stop mid-line; the hand holding the letter lowers slowly; she looks up, jaw tight, breathing shallow" |
| "The city feels oppressive" | "Towering concrete walls lean into frame, thin strip of grey sky, crowd flows past without looking up, cold flat light" |
| "He is a man with a past" | "Weathered face, old scar through the left eyebrow, worn coat repaired at the cuff, wedding ring on a chain at his neck" |
| "Make it epic" | "Extreme wide shot, subject small against a vast mountain valley, low sun, long shadows, slow push-in" |
| "Funny, awkward pause" | "He holds the smile two beats too long, eyes flick to camera, nobody else moves, room tone only" |
| "Time passes" | "Same locked framing, light sweeps from dawn gold to blue dusk, shadows stretch and vanish, seasons change on the tree" |

Rules for the translation:

- **Verbs over adjectives.** "Runs, turns, drops, freezes" survive
  generation; "dynamic, emotional, cinematic" are wishes. Keep at
  most two mood adjectives, and only after the visible facts.
- **Concrete nouns, counted.** "Three candles", "one red door",
  "empty platform" — numbers and absences are instructions; plurals
  without counts invite duplication.
- **No abstractions as subjects.** "Freedom", "destiny", and
  "the concept of time" cannot be photographed; find the object or
  action that carries them in this story.
- **Dialogue is verbatim or absent.** A line is copied exactly,
  kept short, and assigned to one speaker; "they argue" becomes
  either the actual lines or a silent visual beat with captions
  added in the edit (`voice-direction`, `streaming-editor`).

## One action, two states

Every clip prompt states where motion begins and where it ends, so
shots chain instead of restarting (`continuity-supervisor`):

- **Start state** = the previous shot's end state when the action is
  continuous: same position, direction, speed, expression, light.
- **End state** = a holdable frame the next shot can start from —
  subject settled or moving at a stated steady speed, never
  mid-blur, mid-turn, or mid-word unless the cut is the joke.
- **One change per clip** (`pacing`): one action, one camera move,
  one lighting state. A second change is a second generation, and
  splitting is cheaper than regenerating a clip that failed at
  second seven of ten (`credit-saver`).
- **Duration fits the action.** State the seconds the action needs;
  a four-second action in a ten-second clip pads itself with
  invented business, and a ten-second action in four seconds rushes
  into corruption.

## The negative list

Exclusions are half the translation. Build the list from three
sources, in this order, and keep it identical across a sequence
unless a shot genuinely differs:

1. **Standing exclusions** for the project/medium: no readable text
   or logos in generated imagery (text is added in the edit), no
   extra people/animals/vehicles, no duplicated subject, no morphing
   hands or faces, no watermark, no border or letterbox unless the
   format wants one.
2. **Lock exclusions**: whatever the identity/continuity locks
   forbid — wrong wardrobe, wrong vehicle variant, changed hair,
   added accessories, different time of day.
3. **Shot exclusions**: the specific failure this shot invites —
   a rear view invites hallucinated badging, a crowd invites cloned
   faces, a mirror invites a second subject, a close-up invites
   skin-texture collapse. Name the trap before the model falls in.

Where a model has a dedicated negative field, the list goes there;
where it does not, exclusions are phrased as positive facts in the
body ("empty street, plain unmarked surfaces") because some models
attend to the noun and ignore the "no". Never write an exclusion
that contradicts the shot ("no people" in a crowd scene) — a
contradictory prompt is resolved by the model, not by you.

## Reference and lock discipline

- **Copy locks verbatim, character for character**, from their
  documents into every prompt they govern. The prompt sheet records
  which lock version each prompt used, so a lock change can find
  every stale prompt.
- **Reference images/stills are named, not described again.** When a
  model accepts a reference, the prompt says what the reference
  controls ("identity and wardrobe from reference 1; pose and
  setting from this text") — describing the face *and* referencing
  it gives the model two masters.
- **One variable per retry.** When a generation fails, change
  exactly one slot (action, camera, or exclusion) and log the change
  in the generation log. Rewriting the whole prompt destroys the
  evidence of what fixed it (`credit-saver`).
- **Translate for the model you have.** Note per-model quirks on the
  prompt sheet (prompt length limits, seed behaviour, how it treats
  negatives, which camera words it understands) — the translation
  table is portable, the quirks column is earned per model.

## Worked micro-example

Brief: "Opening shot — a lighthouse keeper climbs the tower at dawn,
storm coming, he is worried but determined."

Translated prompt, in fixed order:

> 16:9, 6 seconds, photorealistic live-action look, no text.
> A weathered man in his sixties, grey beard, yellow oilskin coat,
> dark wool cap, holding a brass lantern. Interior of a stone
> lighthouse stairwell, narrow spiral steps, small round windows,
> dawn light through the windows, sea visible far below, whitecaps
> rising. He climbs steadily upward toward camera-right, one hand
> on the iron rail, glances once out of a window at the rough sea,
> jaw set, keeps climbing. Medium shot, locked-off camera at a
> landing, he passes through frame. Cold blue dawn light from the
> windows, warm lantern glow on his face and coat. Sound: wind
> rising outside, boots on stone, no dialogue. Exclusions: no other
> people, no readable text or signs, no modern objects, plain
> unmarked walls, no duplicated limbs.
> Start state: entering frame from below, lantern low. End state:
> exiting frame top, still climbing at the same pace.

Every brief word is accounted for: "worried" became the glance and
the rough sea, "determined" became the set jaw and unbroken pace,
"storm coming" became whitecaps and rising wind — nothing invented,
nothing left as a feeling.

## Common translation failures

| Failure | Cause | Fix |
|---|---|---|
| Beautiful clip, wrong scene | Mood adjectives, no visible event | Intent → visible event table; verbs first |
| Face/wardrobe drifts between shots | Lock paraphrased per prompt | Copy lock blocks verbatim; record lock version |
| Subject duplicates or clones | Uncounted plurals, crowd/mirror shots | Counted nouns, shot exclusions, tighter framing |
| Action restarts every clip | No start/end states | State both; chain end state into next start |
| Hallucinated text/badging | Text-bearing surfaces in detail | Standing exclusion + wider framing; text in edit |
| Clip pads or rushes | Duration ≠ action length | Size duration to the one action; split beats |
| Retry roulette, credits burn | Whole prompt rewritten each time | One variable per retry, logged |
| Model ignores "no X" | Negatives phrased as nouns | Positive facts in body; negative field if offered |

## Pass/fail QC

A prompt sheet passes only when every prompt:

- [ ] Follows the fixed order with no silent slots — absences stated.
- [ ] Copies every governing lock verbatim and records its version.
- [ ] Contains exactly one action with stated start and end states
      that chain with neighbouring shots.
- [ ] Translates every feeling/theme word in the brief into a
      visible event; no abstraction is a subject.
- [ ] Counts its nouns and names its absences; dialogue verbatim
      or explicitly none.
- [ ] Carries standing + lock + shot exclusions, with no exclusion
      contradicting the shot.
- [ ] Fits its duration to the action, one camera size/angle/move.
- [ ] Invents nothing: every element traces to brief, script, or a
      lock, and every gap is flagged or marked as a default.

Fail any line and the prompt is re-translated before a credit is
spent — translation is free, generation is not. Pair with
`shot-design` (what the shot is), `credit-saver` (whether to spend),
`continuity-supervisor` (what must match), and `vision-editor`
(checking what actually came back against what was asked).
