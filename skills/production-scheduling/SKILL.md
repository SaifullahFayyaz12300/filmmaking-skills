---
name: production-scheduling
description: Schedule generated film production without wasting credits or missing the deadline — gates, critical path, batches, attempts budgets, buffers, and daily boards. Use when planning any short, episode, or long film.
version: 0.1.0
---

# Production scheduling

Use this skill to turn a film idea into a dated, gated plan that
finishes on time without burning generation credits on work done in
the wrong order — any film, genre, medium, platform, language, or
model: generated footage, code-rendered frames, animation, or a
live-action look; a single short, one episode of a series, or a long
film made in acts. The [studio](../studio/SKILL.md) skill assigns
the roles (producer, director, camera, editor, continuity/QC) and
their handoffs; [credit-saver](../credit-saver/SKILL.md) prices each
generation; [continuity-supervisor](../continuity-supervisor/SKILL.md)
locks what must not change between clips;
[vision-editor](../vision-editor/SKILL.md) reviews and cuts what was
generated; [streaming-editor](../streaming-editor/SKILL.md) sets the
finished-edit standard; and
[release-packaging](../release-packaging/SKILL.md) takes the locked
cut public. This skill is the calendar and the order of operations
that keeps all of them from colliding: what must happen before what,
what can happen at the same time, where the deadline actually bites,
and where the spare time and spare attempts live.

One rule governs everything below: **nothing expensive starts until
the cheap thing it depends on is approved, and the deadline is met
by working backwards from it, not forwards from today.** Generated
production fails expensively in a predictable way: clips are made
before the script, locks, or stills are settled, so a late change
invalidates finished work; or everything is left serial, so one slow
review stalls the whole film; or no buffer exists, so the first
failed hero shot eats the release date. A schedule is not optimism
written in a table. It is dependencies, budgets, and review points
made explicit while changing them is still free.

## 1. The gate order: brief to release

Work passes through seven gates, in this order. A gate is a check,
not a date: work crosses it only when the check passes, and failed
work returns to the stage that owns it — never silently fixed
downstream at higher cost.

| Gate | Stage | Crosses when | Owned by |
|---|---|---|---|
| 1. Brief | Premise, format, runtime, audience, deadline, credit and time budget written in one page | The film can be said in one sentence and the budget covers the shot count at the planned attempts rate | Producer ([studio](../studio/SKILL.md)) |
| 2. Script / beat sheet | Beats, dialogue or narration, hook and payoff, one beat per clip | Every beat turns, the ending is written, no beat needs two changes in one clip | Director |
| 3. Stills | Cheap still frames for every hero shot, new character, new location, and corruption-prone angle | Each still reads at phone size, muted, and matches the intended framing and light | Director + camera |
| 4. Locks | Character, wardrobe, set, prop, voice, palette, light, and caption-band locks written as verbatim blocks | Locks are versioned, pasted unchanged into prompts, and checked against the approved stills | Continuity ([continuity-supervisor](../continuity-supervisor/SKILL.md)) |
| 5. Generate | Clips made in planned batches (section 4), each logged with prompt version, cost, and verdict | Every shot has an accepted take or a salvageable one, inside its attempts budget | Producer + camera |
| 6. Edit and QC | Assembly, sound, captions, grade, frame-by-frame defect check, loudness | The cut passes edit and QC checklists with no visible damage in sequence | Editor ([vision-editor](../vision-editor/SKILL.md), [streaming-editor](../streaming-editor/SKILL.md)) |
| 7. Release | Packaging written from the locked cut, private upload checked as rendered, archive | Title, thumbnail, description claims all match timestamps in the locked file | Producer ([release-packaging](../release-packaging/SKILL.md)) |

Two scheduling consequences follow. First, gates 1–4 are cheap and
serial by nature: an hour spent there saves days of regeneration,
so they are never compressed to "start generating sooner." Second,
a change after its gate reopens that gate for everything downstream
of it. A new character design after generation is not a small edit;
it is gates 3–6 again for every shot that character appears in, and
the schedule must say so honestly instead of absorbing it silently.

Fill in the schedule board
([schedule-board-template.md](schedule-board-template.md)) before
gate 5 opens. If the board cannot be filled in, the plan is not
ready to spend credits.

## 2. Work backwards from the deadline

Never schedule forwards ("start Monday, see how it goes"). Anchor
on the release moment and subtract, in this order:

1. **Release block.** Private upload, platform processing, checking
   the rendered version, fixing packaging defects. Half a day for a
   short, a full day for anything with multiple exports or languages.
   This block is never the buffer; it is work.
2. **QC and fix block.** One full watch muted, one with sound, one
   frame check of hero shots, plus time to fix what they find —
   including regenerating a small number of shots. QC with no fix
   time scheduled is just a way of learning you are late.
3. **Edit block.** Assembly, sound, captions, grade, exports. Sized
   from the shot count, not the runtime: sixty clips is sixty joins
   however short the film is.
4. **Generation block.** Shot count × expected attempts per shot
   (section 5), divided by how many generations can genuinely run
   and be reviewed per day — review is usually the bottleneck, not
   the generator.
5. **Stills and locks block.** Still approvals and lock writing,
   including at least one round of "the still is wrong, redo it"
   for hero shots.
6. **Script block.** Beats and lines, plus a read-aloud or timed
   pass. For a series, the episode inherits locks and structure, so
   this block shrinks; for a new format it is the longest cheap block
   and the worst one to rush.

What remains between today and the start of the script block is the
real slack. If the subtraction lands before today, the plan does not
fit, and exactly three honest moves exist: cut shots, cut runtime
or scope, or move the deadline. "Generate faster" is not a fourth
move — attempts, reviews, and QC take the time they take, and
pretending otherwise converts a schedule problem into a quality
failure at the end, where it is most expensive.

Write the backwards dates on the board as gate dates: brief locked
by, stills approved by, locks frozen by, generation complete by,
edit locked by, release. A missed gate date is visible the day it
happens, while there is still slack to spend.

## 3. The critical path

The critical path is the longest chain of dependencies from brief to
release: the sequence where any delay delays the film. Everything
off that chain has float — it can slip a little without moving the
deadline — and knowing which is which tells you where to spend
attention and buffer.

Find it by asking, for each task, "what cannot start until this
finishes?" In generated production the path usually runs: script →
hero stills → character/location locks → generation of chained or
hero shots → edit → QC fixes → release. Tasks with float typically
include thumbnail concepts, description drafts, music selection
(where the cut is not beat-locked), caption styling, and spare or
insert shots.

Rules for working the path:

- **Protect path tasks first.** When a day goes wrong, float tasks
  move; path tasks get the time, the best attempts budget, and the
  first review slot.
- **Shorten the path, not the checks.** Split a long serial chain
  into parallel branches (section 6), approve stills in batches
  instead of one at a time, or design a shot so it no longer depends
  on another shot's end frame. Never shorten by skipping a gate.
- **Watch path tasks that are secretly two tasks.** "Generate act
  two" hides stills, locks, generation, review, and retries. Break
  it until each piece has one owner and one exit check.
- **Recompute after every slip.** A task that slips eats its float
  and may join the critical path. The board is updated the same day,
  not at the next weekly review.

## 4. Batch by lock, location, and character

Generation order is not story order. Group shots into batches that
share a lock — the same character in the same wardrobe, the same
location and light, the same vehicle, set, or palette — and generate
each batch in one session. Batching saves credits and time three
ways:

- **The lock is loaded once.** Verbatim lock blocks, reference
  stills, and prompt scaffolding are assembled once per batch, so
  copy errors and version drift have fewer chances to enter.
- **Drift is caught inside the batch.** Reviewing ten shots of the
  same character side by side exposes a wandering face, wardrobe
  change, or light shift immediately; reviewing them weeks apart,
  each against memory, does not
  ([continuity-supervisor](../continuity-supervisor/SKILL.md)).
- **A bad lock costs one batch, not the film.** Generate one test
  shot per batch first, review it hard, then run the rest. If the
  lock is wrong, one generation found out.

Batching has limits. Chained shots — where a clip must start from
the previous clip's end frame or motion state — stay in chain order
inside their batch, and a chain is only as parallel as its links.
Hero shots (hook, climax, payoff, final frame) are generated last
within their batch, when the lock is proven and the team is warmed
up, and they carry the largest attempts budget. And a batch is
capped at what can be reviewed the same day: unreviewed generations
are not progress, they are inventory that may all share one defect.

Order batches by risk, not by act: the batch containing the hardest
lock or the most corruption-prone angles goes early, while buffer
and budget remain to redesign it. The easiest batch goes last,
where it can absorb schedule pressure by shrinking.

## 5. Attempts budget per shot

Every shot is scheduled with an attempts budget before generation,
priced with [credit-saver](../credit-saver/SKILL.md): how many
generations this shot is allowed to cost, and what happens when the
budget runs out. A plan without per-shot budgets discovers its real
cost at the end.

- **Standard shots** (locked character, safe angle, one action):
  plan around 1.2 attempts per shot across the batch — most pass
  first time, a few need a second try, and the average is what the
  budget holds.
- **Known-risk shots** (detailed rear views, hands in close action,
  crowds, mirrors, in-scene text, interior push-ins, multi-move
  camera): budget 2–3 attempts, or redesign to the safe alternative
  on paper first. A risk shot with a standard budget is a schedule
  lie.
- **Hero shots** (hook, climax, reveal, final frame): budget the
  most attempts and an approved still; these are the frames the
  audience judges the film by.
- **Spares.** Plan a small number of spare shots — inserts,
  reactions, cutaways — that can cover a failed beat. A spare
  generated calmly in its batch is cheaper than an emergency
  regeneration during QC.

The budget has teeth: when a shot exhausts its attempts, generation
stops and the decision is made on paper — salvage clean seconds,
redesign the shot to a safer angle, cover the beat with a spare, or
formally move budget from a shot that came in under. What never
happens is silent overspend: attempt four, five, six on the same
prompt hoping for luck. Each retry changes one variable and is
logged; identical retries are not a strategy, they are a slot
machine. Track planned versus spent per batch on the board, and
reforecast the whole film whenever a batch lands more than about a
quarter over budget.

## 6. Parallel versus serial

Parallel work is how a schedule gets shorter without getting worse,
but only where dependencies truly allow it.

**Can run in parallel:**

- Stills for different characters or locations, once the script
  fixes what they must show.
- Batches with different locks (section 4), including generation of
  one batch while another is in review.
- Sound, music, and caption-style preparation while generation runs,
  provided timings are not yet needed.
- Thumbnail concepts and packaging drafts while the edit runs —
  drafts only; final packaging waits for the locked cut
  ([release-packaging](../release-packaging/SKILL.md)).
- Edit of finished acts while later acts still generate, where act
  boundaries are clean cuts rather than chains.

**Must stay serial:**

- Script before stills, stills before locks, locks before
  generation: each is the next one's input (section 1).
- Chained shots in chain order; a link cannot start until the
  previous end frame is accepted.
- Review before the batch continues past its test shot.
- Edit lock before final captions, final grade, and packaging
  claims; QC before release, always.
- Any shot whose design depends on an undecided decision — a
  character not yet cast, a location not yet approved. Generating
  around an open decision manufactures rework.

The practical limit on parallelism is review capacity. Ten batches
generating at once with one reviewer produces a queue of unreviewed
work and defects discovered after their batches closed. Schedule
generation and review as a pair: nothing starts that cannot be
reviewed within the same working day, or the next at the latest.

## 7. Review points

Reviews are scheduled events with an owner, an input, and a verdict
— not "look at it when there's time." Minimum set:

| Review | When | Verdict recorded |
|---|---|---|
| Brief check | Before script work | Format, runtime, budget, deadline agreed or sent back |
| Script / beat read | Before stills | Beats turn, ending written, one beat per clip |
| Still approval | Before locks freeze | Each hero still accepted, redone, or the shot redesigned |
| Batch test shot | First generation of each batch | Lock proven, or batch paused and lock fixed |
| Daily generation review | End of each generation day | Per shot: accept, salvage, retry with one change, redesign |
| Rough-cut watch | First full assembly | Structure and pacing judged muted and with sound; fix list priced |
| QC pass | Before packaging | Frame, sound, caption, and loudness checks pass/fail per item |
| Private-upload check | Before going public | Rendered version watched on a phone; packaging claims verified |

A review that cannot say "no" is a viewing, not a review. Each one
ends with accept, accept-with-fix-list, or send back to the owning
stage, and the verdict is written on the board the same day.

## 8. Buffer and contingency

Buffer is scheduled time and budget that belong to the plan, not to
any task. It is spent deliberately when something goes wrong, and
its size is a decision made at the brief, not a hope.

- **Time buffer:** roughly 15–25% of the generation-plus-edit span
  for a familiar format, more for a new character, location, or
  model. Place it where it protects the deadline: before edit lock
  and before release, not spread invisibly inside every task, where
  it gets spent without anyone deciding to spend it.
- **Attempts contingency:** a credit reserve beyond the per-shot
  budgets (section 5), earmarked for hero and known-risk shots. If
  it survives to QC, it funds fix regenerations; if it survives QC,
  it was cheap insurance.
- **Scope contingency:** a pre-agreed cut list — shots or a subplot
  that can be dropped without breaking the spine — written while
  calm, so a bad week triggers a known move instead of panic cuts
  to the climax.
- **Fallback beats:** for every turn that depends on a
  corruption-prone shot, the same turn told another way (reaction,
  object, caption, cutaway), designed on paper before generation.

Buffer is reported like money: how much remains, what spent it.
When buffer reaches zero before edit lock, the schedule is
renegotiated that day — scope, deadline, or budget — not after the
next failure makes the decision for you.

## 9. The daily board

During generation and edit, one board, updated daily, is the single
source of truth. Columns: shot or task, batch/lock, owner, gate or
stage, attempts planned/spent, status (not started / generating /
in review / accepted / salvage / redesign / blocked), blocker, and
next action with its date. The board answers three questions at a
glance: what is on the critical path today, what is blocked and by
whom, and how much buffer and budget remain.

Daily rhythm that keeps the board honest:

1. **Start:** pick today's batches and reviews from the critical
   path first; confirm locks and stills for anything generating
   today are frozen.
2. **Generate in batches,** test shot first, review as you go.
3. **End:** every generation logged and verdicted, board updated,
   tomorrow's blockers named, buffer and budget balances restated.
   Work that is not on the board does not exist for scheduling
   purposes — and work on the board with no owner does not move.

For a solo maker the board is smaller but not optional: the same
person plays every [studio](../studio/SKILL.md) role in turn, and
the board is what stops the director role from generating shots the
producer role never budgeted.

## 10. Failure and retry slots

Failure is a scheduled category, not a surprise. Reserve retry
slots — fixed points in the week, such as the last generation block
of each day or one half-day before edit lock — where failed shots
are retried with their one-variable changes, redesigns are tested,
and salvage decisions are made. Batching retries into slots beats
interrupting a healthy batch the moment a shot fails, and it stops
failures from silently queueing until QC.

Retry discipline inside the slot:

- Diagnose before regenerating: wrong lock, wrong angle, too many
  actions, corrupted detail, or plain bad luck. Each cause has a
  different fix, and only bad luck justifies the same prompt again.
- One variable per retry, logged against the shot, so the result
  teaches something either way.
- Salvage is considered before regeneration: clean seconds, a trim,
  a cover shot, or a caption may already solve it at zero credits.
- A shot that fails its slot twice is redesigned, not retried a
  third time on hope. The redesign is a new shot with a new budget,
  approved on paper.

## 11. Handoffs between roles

Every handoff is a document crossing a gate (section 1), with the
receiving role entitled — obliged — to send it back. The schedule
names who hands what to whom, and by when:

| Handoff | Document | Receiver checks before accepting |
|---|---|---|
| Producer → Director | Brief: format, runtime, budget, deadline | Shot count fits budget at planned attempts rate |
| Director → Camera / generation | Beat sheet, shot list, approved stills | One beat per clip, safe angles, fallbacks for risk shots |
| Continuity → Generation | Versioned lock blocks and reference stills | Locks match approved stills; no stale versions in prompts |
| Generation → Editor | Accepted takes with log: verdicts, clean ranges, salvage notes | Every beat covered; defects named, not hidden |
| Editor → QC | Locked cut with captions, sound, grade | Edit standard met; version-named file |
| QC → Release | Pass/fail report, fix list closed | No open fail items; packaging claims match the locked cut |

Handoff dates are gate dates (section 2). A late handoff consumes
the receiver's time, not the sender's float, unless the board says
otherwise — which is why slippage is announced when it is known,
not when the handoff was due. Role definitions and acceptance
discipline live in [studio](../studio/SKILL.md); this skill only
puts their handoffs on the calendar and prices what a late one
costs.

## 12. Scheduling by format

- **Short (under ~90 seconds).** Gates compress but do not vanish:
  brief and beats in one sitting, stills for the hook and payoff,
  one or two batches, generation and review the same day, edit and
  QC the next. The hook shot is generated last and budgeted like a
  hero. Buffer is hours, held before the upload slot, and the scope
  contingency is dropping one beat, never the payoff.
- **Episode (series).** Locks, structure, caption style, and sound
  identity are inherited, so gates 3–4 shrink to what is new this
  episode: new character, new location, new prop. Schedule episodes
  as a pipeline where possible — one in generation, one in script —
  but never let two episodes share a lock change mid-flight; lock
  updates land between episodes. Cadence is a promise: buffer
  protects the publish day first, episode length second.
- **Long-form (multi-act film, documentary, explainer series).**
  Schedule by act or movement, each with its own batches, reviews,
  and rough-cut watch, so structure problems surface at act one
  prices. Acts edit while later acts generate. The critical path
  runs through the hardest act, not the first; place the largest
  buffer before the final act's generation and before edit lock.
  Milestone reviews (rough cut per act, full assembly, QC) are
  dated at the brief, with fix blocks after each.

Across all formats: the cheaper the stage, the earlier it happens,
and the more expensive the stage, the more review and buffer stand
in front of it.

## 13. Failure table

| Failure | Symptom | Fix |
|---|---|---|
| Generating before locks freeze | Finished clips invalidated by a design change | Gates 1–4 serial and dated; changes reopen downstream gates honestly |
| Forward scheduling | "Start Monday" with no release-anchored dates | Subtract release, QC, edit, generation, stills, script from the deadline |
| Plan does not fit, nobody says so | Subtraction lands before today; work starts anyway | Cut shots, cut scope, or move the deadline at the brief |
| Everything serial | One slow review stalls the whole film | Parallel branches where dependencies allow; review capacity scheduled |
| Everything parallel | Queue of unreviewed generations sharing one defect | Cap batches at same-day review capacity; test shot per batch |
| Story-order generation | Lock reassembled per shot; drift found weeks later | Batch by lock, location, character; review the batch side by side |
| Silent attempts overspend | Sixth identical retry on one shot | Per-shot budgets; stop, diagnose, salvage or redesign on paper |
| Hero shot generated first | Best budget spent before the lock is proven | Hero shots last in their batch, largest budget, approved still |
| Buffer hidden inside tasks | Slack spent invisibly; deadline still missed | Buffer explicit, placed before edit lock and release, reported daily |
| QC with no fix time | Defects found the day before release | QC and fix block subtracted from the deadline as one unit |
| Retries interrupt healthy batches | Failures queue until they explode at QC | Fixed retry slots; two failures means redesign, not a third hope |
| Packaging before edit lock | Title and thumbnail promise a cut that changed | Drafts early, finals only from the locked, version-named cut |
| Board updated weekly | Blockers and slips surface after float is gone | Daily board: critical path, blockers, buffer and budget balances |
| Cadence eats the buffer | Series publishes on time by shipping damage | Buffer protects publish day; scope contingency cut before quality |

## 14. Pass/fail QC

Before generation opens, and again at every gate date, the schedule
passes all of:

- [ ] Brief written: format, runtime, deadline, credit and time
      budget; shot count fits at the planned attempts rate
- [ ] Gates dated by working backwards from release, including
      release, QC-and-fix, and edit blocks as real work
- [ ] Critical path named; float tasks identified; path tasks get
      first claim on time, budget, and review slots
- [ ] Shots batched by lock, location, and character; batches
      ordered by risk; test shot first in each batch; hero shots
      last in their batch
- [ ] Attempts budget per shot class (standard / known-risk / hero)
      plus spares and a credit contingency; stop-and-redesign rule
      agreed before the first generation
- [ ] Parallel work only where dependencies allow; generation
      capped at same-day review capacity; chained shots in order
- [ ] Review points scheduled with owners and recorded verdicts,
      from brief check to private-upload check
- [ ] Time buffer explicit and placed before edit lock and release;
      scope contingency and fallback beats written while calm
- [ ] Daily board live during generation and edit: status, owner,
      attempts planned/spent, blockers, buffer and budget balances
- [ ] Retry slots reserved; one-variable retries logged; salvage
      considered before regeneration
- [ ] Handoffs named with documents, receivers, and gate dates;
      late handoffs announced when known, not when due
- [ ] Format fit: short compressed without skipping gates, episode
      inheriting locks, long-form scheduled by act with milestone
      reviews

A schedule that fails QC is repaired on the board, where a moved
date costs an eraser — not during generation, where it costs credits,
or at release, where it costs the deadline.
