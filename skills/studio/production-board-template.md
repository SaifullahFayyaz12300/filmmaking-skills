# Production board — <project>

One board for the whole production. If a stage is not on the board, it
is not approved. A stage is done when the receiving role accepts its
handoff — not when its own role finishes. Update the board at every
role switch; the board, not memory, says where the film stands.

## Project lock

- Title:
- Format: aspect ratio ___ · resolution ___ · platform ___
- Target length: ___ s · shots planned: ___
- Budget: ___ credits total · attempts-per-shot target: ___
- Schedule: greenlight ___ · delivery ___

## Stage / role / gate status

Status key: `not started` · `in progress` · `awaiting acceptance` ·
`sent back` · `accepted`. Gate result is filled in by the receiving
role, never by the role that did the work.

| # | Stage | Owning role | Playbook | Document (name + version) | Status | Gate checked by | Gate result | Date |
|---|-------|-------------|----------|---------------------------|--------|-----------------|-------------|------|
| 1 | Greenlight | Producer | `credit-saver` | Budget + schedule v___ | | Director | ☐ pass ☐ sent back | |
| 2 | Shot list lock | Director | `script-doctor` | Shot list v___ | | DP (+ producer re-price) | ☐ pass ☐ sent back | |
| 3 | Per-shot spec | Camera Director / DP | `vertical-framing`, `code-video` | Shot specs v___ | | Producer (budget) | ☐ pass ☐ sent back | |
| 4 | Generation | DP, producer watches spend | `credit-saver` | Generation log + accepted takes | | Editor | ☐ pass ☐ sent back | |
| 5 | Assembly | Editor | `streaming-editor`, `sound-design` | Cut v___ | | Continuity + QC | ☐ pass ☐ sent back | |
| 6 | QC gate | Continuity + QC | `continuity-supervisor` | QC report / defect list | | Producer (sign-off) | ☐ pass ☐ sent back | |
| 7 | Delivery | Producer | `credit-saver` | Final file + package | | — | ☐ delivered | |

## Credits: plan vs spent

| Stage | Budgeted | Spent so far | Remaining | Notes |
|-------|----------|--------------|-----------|-------|
| Stills / tests | | | | |
| Generation | | | | |
| Regens / spares | | | | |
| **Total** | | | | |

## Sent-back log

Every failed gate, in one place, so the same defect is never sent
back twice without a redesign.

| Date | Stage | Sent back by → to | Specific defects (shot / number / timestamp) | Resolution |
|------|-------|-------------------|----------------------------------------------|------------|
| | | | | |

## Decisions and kept defects

- <date> — <decision, owning role, and who signed it off; e.g.
  "Shot 08 defect kept: geography deviates, subject correct — QC
  flagged, producer signed off, no regen">
