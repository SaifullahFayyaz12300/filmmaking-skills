---
name: credit-saver
description: Make AI video with far fewer generation credits — plan first, approve cheap stills, generate once, and salvage clean seconds instead of regenerating. Use when planning or generating any AI video on a credit budget.
---

# Credit saver

Use this skill on any AI video production where generation costs credits,
money, or quota. The goal is simple: the same finished video for a fraction
of the generations. Most credits are not spent on good shots — they are
burned on preventable failures. This skill prevents them.

## The core rule

**Never generate to find out. Generate to confirm.**
Every generation should execute a decision already made on paper. If you are
generating to see what happens, you are paying for experiments the plan
should have answered.

## Before spending anything

1. **Write the shot list first.** Every shot has a job: what it shows, its
   angle, its action, its place in the sequence. No shot list, no credits.
2. **Lock identity and continuity on paper.** Character, wardrobe, set,
   light, and the never-appears list (badging, text, logos, extra people)
   are written once and reused verbatim. Paraphrasing the lock between
   clips is the top cause of drift — and drift means regenerating.
3. **Approve a still before animating.** A still costs a fraction of a
   video clip. Get the exact frame right as a verified still, then animate
   it. A clean still animated beats three text-only video attempts.
4. **Know your generator's corruption angles before production.** Every
   generator has angles it ruins: detailed rear views grow hallucinated
   badging text, close aerials shift colors, interior POV falls apart,
   hands gripping props merge. Do not pay credits to rediscover this on
   your hero shots — shoot problem angles wider, higher, or not at all.

## Generating cheap

5. **One action, one angle per clip.** Multi-transition prompts (orbit plus
   push-in plus pan in ten seconds) are the highest failure mode in AI
   video. Single-angle, single-move clips survive. Chain clips instead of
   cramming.
6. **Chain by end-frame.** Start each clip from the previous clip's final
   frame so pose, light, and set carry over. Continuity regens are the
   silent credit killer; chaining removes most of them.
7. **Explore at the cheapest setting.** When testing a prompt shape, use
   the lowest resolution / shortest duration / cheapest model tier that
   shows whether the idea works. Spend full price only on the locked,
   approved version.
8. **Batch by setup.** Generate all shots sharing one lock (same character,
   same set, same light) in one session while the reference is loaded and
   your prompt wording is identical.

## Salvaging instead of regenerating

9. **Trim to the clean seconds.** Generated clips usually have a strong
   core with corrupted heads or tails. A 4-second clean core inside a
   10-second clip is a finished shot — not a failed generation. Cutting is
   free; regenerating is not.
10. **Shoot planned spares.** A few extra safe angles (wide establishing,
    detail pass-by, reaction silhouette) cost little and fill slots when a
    hero shot fails, instead of forcing an emergency regen at full price.
11. **Fix in the edit, not in generation.** Captions, text, sound effects,
    music, loudness, and color belong to the edit where they are free and
    exact. Never regenerate a good clip because its audio or text is wrong.
12. **Reject early, reject once.** Check every clip against the lock the
    moment it lands. A drifted face accepted "for now" poisons every clip
    chained from it and multiplies the regen bill.

## The generation log

Keep a log: shot, prompt used, cost, verdict, defect if rejected
(template: `generation-log-template.md` — one row per generation with
prompt version, cost, verdict, clean seconds salvaged, and failure
cause, plus a per-shot roll-up). Two rules make it pay:

- Never repeat a prompt shape that already failed twice — change the
  angle, the framing, or the approach, not just the adjectives.
- When a defect is consciously kept (visible for two seconds, nobody will
  catch it), record the decision so it is not re-bought later.

## Budget check

Before production, estimate: shots × expected attempts. With this skill,
target **1.2 attempts per finished shot** instead of the usual 3–5. If a
single shot passes 3 attempts, stop and redesign the shot — the problem is
the shot design, not luck. Track plan against actual on
`credit-budget-worksheet.md`: planned vs actual credits per shot/act,
a contingency line for known-risk shots and spares, and the
cost-per-finished-second at close-out — the number that tells you
whether the next production's budget is honest.

## Corruption angles: what generators ruin, and the safe alternative

Every generator has angles it corrupts almost every time, no matter how
the prompt is worded. Paying to rediscover them on hero shots is the
purest credit waste there is. Design around the table instead — the
safe alternative usually tells the same story:

| Corruption angle | What goes wrong | Safe alternative |
|------------------|-----------------|------------------|
| Detailed rear view (vehicle/product) | Hallucinated badging, fake lettering and logos grow on blank panels | Shoot the rear chase wider/further back so detail never resolves; favour front and side angles for detail; trim the seconds where text appears |
| Close aerial / top-down | Roof/panel colours shift, proportions stretch, markings appear | Higher, wider aerials; keep the subject small in frame; cut aerials short |
| Interior POV | Dashboards, hands, and controls melt; push-ins inside a cabin are the most failure-prone move | Exterior tracking instead; if interior is essential, locked-off wide with no camera move |
| Hands gripping props | Fingers merge with the object; pick-ups and hand-offs read fake | Pre-place the prop; character points, taps, or stands beside it — never grips, lifts, or hands over |
| Faces in crowd / crowd reaction | Extra faces drift, reactions arrive late or swell on cue, crowd appears mid-clip | Keep crowds out of frame or out of earshot; one hero reaction, wide; steady murmur bed instead of cheers |
| In-scene text (signs, screens, labels) | Gibberish lettering that draws the eye and dates the clip | Blank/debadged surfaces in generation; add real text in the edit, where it is free and exact |
| Mirror / reflection shots | Reflected subject differs from the real one; doubles appear | Avoid mirrors and glossy reflections of the hero subject; matte surfaces |
| Eating / drinking close-up | Food and mouths merge; chewing loops wrong | Wide shot, cut away before contact, or imply it with sound |
| Fast multi-move camera (orbit + push + pan) | Subject morphs mid-move; geography resets | One move per clip, chain clips by end-frame |
| Long unbroken take | Drift accumulates — face, wardrobe, light all wander | Short clips, chained; salvage clean cores |

Rules for using the table:

- **Test a corruption angle once, cheaply** (lowest setting, shortest
  clip) per generator, record the result in the generation log, and
  never pay full price to test it again.
- **Wider and further is the universal solvent.** Most corruption needs
  resolved detail; distance denies it detail while keeping the story.
- **Trim before regen.** Corruption usually arrives in specific seconds
  (text fades in, a face drifts late). The clean core is the shot.
- When a corruption angle is unavoidable (the story needs that rear
  chase), budget it as a known-risk shot with a planned spare — not as
  a surprise.

Ships with `generation-log-template.md` (per-generation log with
verdicts, salvaged seconds, and failure causes) and
`credit-budget-worksheet.md` (plan vs actual credits, contingency,
and cost-per-finished-second).
