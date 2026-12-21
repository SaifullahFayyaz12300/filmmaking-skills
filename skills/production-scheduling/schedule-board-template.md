# Schedule board — <film / episode title>

One board per film or episode, filled in before generation opens and
updated daily during generation and edit. Nothing expensive starts
until the cheap thing it depends on is approved, and the deadline is
met by working backwards from it. Governing skill:
[production-scheduling](SKILL.md). Roles and handoff discipline:
[studio](../studio/SKILL.md). Credit pricing:
[credit-saver](../credit-saver/SKILL.md).

## The film

- Film / episode:
- Format and target runtime (short / episode / long-form):
- Genre, medium, platform(s):
- Release date and time (the anchor everything subtracts from):
- Credit budget (total, including contingency):
- Time budget (working days available, review capacity per day):
- Series locks inherited, if any (character / set / voice / style):

## Gate dates (worked backwards from release)

Subtract in order: release block, QC-and-fix block, edit block,
generation block, stills and locks block, script block. If the
subtraction lands before today, cut shots, cut scope, or move the
deadline — before work starts.

| Gate | Stage | Owner | Date due | Crosses when | Status |
|---|---|---|---|---|---|
| 1. Brief | Premise, format, budget, deadline on one page | Producer | | Film sayable in one sentence; shot count fits budget | |
| 2. Script / beat sheet | Beats, lines, hook, payoff | Director | | Every beat turns; ending written; one beat per clip | |
| 3. Stills | Hero, new character/location, risk-angle stills | Director + camera | | Each still reads at phone size, muted | |
| 4. Locks | Character, wardrobe, set, prop, voice, palette, light | Continuity | | Locks versioned and checked against approved stills | |
| 5. Generate | Batches below, logged per shot | Producer + camera | | Every shot accepted or salvageable, inside budget | |
| 6. Edit and QC | Assembly, sound, captions, grade, defect check | Editor | | Edit and QC checklists pass in sequence | |
| 7. Release | Packaging from locked cut, private upload, archive | Producer | | Claims match locked-file timestamps | |

- Slack between today and the script-block start:
- If the plan does not fit, the chosen move (cut shots / cut scope /
  move deadline) and who agreed it:

## Critical path

The longest dependency chain from brief to release. Delay here
delays the film; everything else has float.

| # | Critical-path task | Depends on | Owner | Due | Float if it slips |
|---|---|---|---|---|---|
| 1 | | — | | | 0 |
| 2 | | | | | 0 |
| 3 | | | | | 0 |
| 4 | | | | | 0 |
| 5 | | | | | 0 |

- Tasks with float (thumbnail concepts, description drafts, music,
  caption styling, spares) and how much:
- Path-shortening moves planned (parallel branches, batched still
  approvals, de-chained shots) — never skipped gates:

## Batches (by lock, location, character — not story order)

Order batches by risk: hardest lock or most corruption-prone angles
first, easiest last. Test shot first in each batch; hero shots last
in their batch; chained shots in chain order; batch size capped at
same-day review capacity.

| Batch | Lock / location / character shared | Shots | Risk notes | Test shot | Hero shots in batch | Generate date | Review date |
|---|---|---|---|---|---|---|---|
| A | | | | | | | |
| B | | | | | | | |
| C | | | | | | | |
| D | | | | | | | |

- Chained sequences (shot → shot, end frame / motion state carried)
  and where they sit in their batches:
- Lock versions each batch uses (must match
  [continuity-supervisor](../continuity-supervisor/SKILL.md) sheets):

## Attempts budget

Priced before generation. When a shot exhausts its budget:
salvage, redesign, cover with a spare, or formally move budget —
never silent overspend or identical retries.

| Shot class | Shots | Attempts planned each | Credits planned | Credits spent | Notes |
|---|---|---|---|---|---|
| Standard (locked, safe angle, one action) | | ~1.2 average | | | |
| Known-risk (rear detail, hands, crowds, mirrors, text, interior POV, multi-move) | | 2–3 or redesigned | | | |
| Hero (hook, climax, reveal, final frame) | | | | | Approved still: [ ] |
| Spares (inserts, reactions, cutaways) | | | | | Beats they can cover: |
| Contingency reserve | — | — | | | Earmarked for hero / risk / QC fixes |
| **Total** | | | | | |

- Reforecast trigger: any batch landing ~25% over budget reforecasts
  the whole film the same day: [ ]

## Parallel versus serial plan

| Work | Runs parallel with | Must wait for | Why |
|---|---|---|---|
| Stills (per character / location) | | Script beats fixed | Stills show what the script decides |
| Generation batches (different locks) | Review of another batch | Own test shot accepted | Bad lock must cost one batch, not the film |
| Sound / music / caption style prep | Generation | Edit lock for final timings | Prep is free; finals need the locked cut |
| Thumbnail / packaging drafts | Edit | Locked cut for finals | Claims must match the film that exists |
| Act edit (long-form) | Later-act generation | Own act's accepted takes | Clean act boundaries only, no chains across |

- Review capacity per day (generations that can be verdicted):
- Generation cap per day set by that capacity:

## Review points

| Review | Date | Owner | Input | Verdict (accept / fix list / send back) |
|---|---|---|---|---|
| Brief check | | | One-page brief | |
| Script / beat read | | | Beat sheet | |
| Still approval | | | Hero stills | |
| Batch test shots | | | First generation per batch | |
| Daily generation review | | | Day's generations + log | |
| Rough-cut watch (muted + sound) | | | First assembly | |
| QC pass | | | Locked cut, captions, sound | |
| Private-upload check | | | Rendered upload on a phone | |

## Buffer and contingency

| Reserve | Size | Placed before | Remaining | What spent it |
|---|---|---|---|---|
| Time buffer (~15–25% of generation + edit; more if new) | | Edit lock / release | | |
| Attempts contingency (credits) | | Hero / risk / QC fixes | | |
| Scope contingency (pre-agreed cut list) | | — | | Shots droppable without breaking the spine: |
| Fallback beats | | — | | Corruption-prone turn → alternate telling: |

- Buffer-zero rule: if buffer hits zero before edit lock, scope,
  deadline, or budget is renegotiated that day: [ ]

## Daily board (generation and edit days)

Update at day's end: verdicts logged, blockers named, buffer and
budget balances restated. Work not on the board does not exist for
scheduling; work with no owner does not move.

| Date | Shot / task | Batch / lock | Owner | Stage / gate | Attempts planned / spent | Status | Blocker | Next action + date |
|---|---|---|---|---|---|---|---|---|
| | | | | | | not started / generating / in review / accepted / salvage / redesign / blocked | | |
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |

- On the critical path today:
- Blocked, and by whom:
- Buffer remaining / budget remaining:

## Failure and retry slots

Fixed slots (e.g. last generation block each day, one half-day
before edit lock). Diagnose before regenerating; one variable per
retry; salvage before regeneration; two slot failures means
redesign, not a third hope.

| Slot date | Shot | Diagnosis (lock / angle / actions / detail / luck) | One change made | Salvage considered | Result / verdict |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

## Handoffs

| Handoff | Document | From → to | Gate date | Receiver's acceptance check | Sent / accepted / sent back |
|---|---|---|---|---|---|
| Brief | Format, runtime, budget, deadline | Producer → Director | | Shot count fits budget | |
| Beat sheet + stills | Beats, shot list, approved stills | Director → Camera | | One beat per clip, safe angles, fallbacks | |
| Locks | Versioned lock blocks, reference stills | Continuity → Generation | | Locks match approved stills | |
| Accepted takes | Takes + log, clean ranges, salvage notes | Generation → Editor | | Every beat covered, defects named | |
| Locked cut | Version-named cut, captions, sound, grade | Editor → QC | | [streaming-editor](../streaming-editor/SKILL.md) standard met | |
| QC report | Pass/fail, fix list closed | QC → Release | | [release-packaging](../release-packaging/SKILL.md) claims match locked cut | |

- Late handoffs announced when known, not when due: [ ]
- Clip review and cut decisions recorded with
  [vision-editor](../vision-editor/SKILL.md): [ ]

## Format notes

- Short: gates compressed, hook generated last, buffer in hours
  before the upload slot, scope cut drops a beat, never the payoff.
- Episode: only what is new goes through stills/locks; lock updates
  land between episodes; buffer protects publish day first.
- Long-form: scheduled by act, hardest act on the critical path,
  milestone rough cuts dated at the brief with fix blocks after.

## Pass/fail QC

- [ ] Brief written; shot count fits budget at planned attempts rate
- [ ] Gate dates worked backwards from release, QC-and-fix included
- [ ] Critical path named; float tasks identified
- [ ] Batches by lock/location/character, risk-ordered, test shot
      first, hero shots last, chains in order
- [ ] Attempts budget per shot class plus spares and contingency;
      stop-and-redesign rule agreed
- [ ] Parallel work only where dependencies allow; generation
      capped at review capacity
- [ ] Review points scheduled with owners and verdicts
- [ ] Buffer explicit, placed before edit lock and release; scope
      contingency and fallback beats written
- [ ] Daily board live; retry slots reserved; handoffs dated

A failed box is repaired on this board, where a moved date costs an
eraser — not during generation, where it costs credits.
