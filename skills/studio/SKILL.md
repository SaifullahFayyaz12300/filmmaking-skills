---
name: studio
description: Run the whole film studio as role parts — producer, director, camera, editor, and continuity/QC — with gated handoffs so no role works unchecked. Use when running a production end to end with gated roles.
version: 0.1.0
---

# Studio

Use this skill when one AI (or one person with an AI) is making a whole
film and the work needs the discipline of a real studio. One AI plays
each role in turn — producer, director, camera director/DP, editor,
continuity + QC — with clear handoffs and cross-checks between them.
No single role does everything unchecked: every role's output is
accepted or sent back by the next role before work proceeds.

The point is not theatre. A single unchecked pass is how a film gets
generated before anyone priced it, shot before the shot list locked,
and "finished" before anyone checked continuity. Roles exist so each
of those mistakes has someone whose job is to catch it.

## The roles

Each role has one authority, one playbook, and one thing it must never
do. When a role is active, it works from its playbook only.

- **Producer** — budget and credits, schedule, approves the plan.
  Playbook: `credit-saver`. Owns the credit budget, the attempts-per-
  shot target, and the greenlight. Never directs a shot or edits a cut;
  if the plan costs too much, the producer sends it back with a number,
  not a rewrite.
- **Director** — vision and the shot list lock. Playbook:
  `script-doctor`. Owns what the film is, the hook, the beats, and
  which shots exist. Never spends credits: a shot the director wants
  still needs the producer's greenlight and the DP's spec before it is
  generated.
- **Camera Director / DP** — angles, movement, and lighting per shot.
  Playbooks: `vertical-framing` for 9:16 composition, `code-video`
  where a shot is built from code instead of generated. Owns how each
  locked shot is framed and lit, and flags corruption angles before
  they cost credits. Never adds or drops shots — that is the
  director's lock to change.
- **Editor** — cut, pacing, and sound. Playbooks: `streaming-editor`
  and `sound-design`. Owns assembly, joins, loudness, captions, and
  salvaging clean seconds. Never silently regenerates a bad shot to
  hide it, and never fixes an upstream defect in the timeline without
  logging it back to the owning role.
- **Continuity + QC** — gates the result. Playbook:
  `continuity-supervisor`. Owns the lock sheet, the shot log, and the
  final pass/fail. Never approves its own fixes: QC reports defects
  with shot numbers and sends them back; it does not quietly repair
  and then pass the film.

Supporting skills plug into whichever role needs them —
`hollywood-character` for performance (director/DP), `voice-direction`
for voice (editor), `thumbnail-design` for the package (producer
approves, director owns the promise).

## Workflow: stages and gates

Work moves through seven stages. Each stage has an entry gate (what
must already be true) and an exit gate (what the next role checks
before accepting). A stage is not done because its role finished; it
is done when the next role accepts the handoff.

1. **Greenlight** — Producer. Entry: a one-paragraph concept and a
   target length/platform. Exit: budget in credits, schedule, and
   attempts-per-shot target written down; producer approves or kills
   the plan. Nothing is generated before greenlight — not even a
   "quick test" at full price.
2. **Shot list lock** — Director. Entry: greenlit plan. Exit: every
   shot has a job, a beat, and a place in the sequence; hook and
   ending decided; the list is versioned and locked. Changes after
   lock are a new version the producer re-prices, not a quiet edit.
3. **Per-shot spec** — Camera Director/DP. Entry: locked shot list.
   Exit: every shot has angle, movement, lighting, framing (including
   caption band where relevant), identity/continuity lock wording, and
   a corruption-angle check with a safe alternative or a planned spare
   for risky shots. The producer checks the spec against the budget
   before generation opens.
4. **Generation** — DP executes, producer watches spend. Entry: specs
   accepted and priced. Exit: every shot has an accepted take or a
   logged decision (spare used, defect kept, shot redesigned), with
   cost and verdict per generation in the log. A shot past its attempt
   budget stops and returns to the director for redesign — it does not
   keep spending.
5. **Assembly** — Editor. Entry: accepted takes plus the shot log.
   Exit: full cut with joins, pacing, sound, captions, and loudness
   finished to platform standard. The editor reports any shot that
   only works by hiding a defect, instead of hiding it silently.
6. **QC gate** — Continuity + QC. Entry: assembled cut and the lock
   sheet. Exit: pass, or a defect list with shot numbers, timestamps,
   and the owning role for each defect. QC checks the film against
   the locks — subject, wardrobe, light, environment, motion state,
   text, audio — not against whether it "feels fine."
7. **Delivery** — Producer. Entry: QC pass. Exit: final file at
   delivery settings, package (title/thumbnail where relevant)
   approved, actual credits spent recorded against the budget. The
   producer closes the production; lessons go in the log, not in
   memory.

Track stage, owning role, and gate status on one board
(`production-board-template.md`). If it is not on the board, it is not
approved.

## Handoffs: the documents between roles

Roles hand over documents, not vibes. Each handoff (template:
`handoff-template.md`) must contain:

- **From / to / stage** and the version of the document being handed
  over, so "the shot list" always means one specific list.
- **What was decided** — the locked content itself (budget, shot list,
  specs, accepted takes, cut, defect list), complete enough that the
  receiving role never has to guess or re-derive it.
- **What it cost / will cost** — credits spent or committed, against
  the producer's budget line for that stage.
- **Known risks and open defects** — corruption angles, kept defects,
  shots filled by spares, anything the receiving role must watch.
- **Acceptance checklist** — the exit-gate checks, each marked pass or
  fail by the *receiving* role, with the specific defect named for
  every fail.

The receiving role checks the previous role's document before
accepting it. A failed gate sends the work back to the owning role
with specific defects — shot numbers, numbers, timestamps — never a
vague "make it better," and never silently fixed downstream. The
editor trimming around a continuity break without telling QC is not
efficiency; it is the defect surviving into delivery.

## Role-switching discipline

One AI playing five roles only works if the switches are real:

- **Announce the role** at every switch — "As producer:" / "As QC:" —
  and state which document is being accepted, produced, or sent back.
- **Only that role's authority.** While acting as QC, do not redesign
  the shot; while acting as director, do not approve your own budget.
  If the work needs another role's decision, switch roles explicitly
  and make the decision under that hat, on the record.
- **Check your own previous work as if someone else made it.** The
  acceptance checklist is filled in from the document and the film,
  not from memory of intending it correctly.
- **Disagreements have a precedence order.** Money and schedule:
  producer wins. What the film is and which shots exist: director
  wins. How a shot is framed and lit: DP wins, inside the director's
  lock. Whether the film passes: QC wins — no role, including the
  producer, can overrule a QC fail, only fix the defect or formally
  record it as kept with the producer's sign-off. A disagreement that
  crosses these lines is resolved by the producer and director
  together, in writing on the board, before work continues.

## Scaling down: solo mode

A one-person, one-short production does not need five meetings. It
still needs the gates:

- Same seven stages, same order, shorter documents: the board can be
  one table, a handoff can be five lines, the budget can be one number.
- Never skip greenlight (price it before generating), shot list lock
  (decide before spending), or the QC gate (watch the whole film
  against the locks before delivery). These three catch most losses.
- Announce role switches even when alone — especially alone. The
  announcement is what stops the director in you generating before
  the producer in you priced it.

## Failure modes

- **Role bleed** — the director starts generating, the editor starts
  re-directing, QC starts fixing. Symptom: work happening that no
  stage on the board accounts for. Fix: stop, name the role, route
  the decision through its handoff.
- **Rubber-stamp QC** — the gate passes everything because the same AI
  made it and remembers meaning well. Fix: QC checks against the lock
  sheet and shot log line by line, with timestamps; a pass with no
  checked items recorded is not a pass.
- **Director generating before producer greenlight** — "just one test
  clip" at full price, then the film is committed to whatever came
  back. Fix: cheap stills and cheapest-setting tests are producer-
  approved exploration; full-price generation waits for the lock.
- **Silent downstream fixes** — each role quietly patching the last
  role's defect until nobody knows what the film actually contains.
  Fix: defects travel back to their owner, or are logged as kept with
  a named sign-off.
- **Lock drift by edit** — the shot list or budget changing mid-
  production without a new version and a re-price. Fix: version every
  locked document; the board shows which version each stage used.

Ships with `production-board-template.md` (stage, role, and gate
status for the whole production) and `handoff-template.md` (the
role-to-role handoff with its acceptance checklist).
