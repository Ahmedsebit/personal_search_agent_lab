# E004 re-timing plan (written and frozen before any re-timing run)

## Why

E004 (fixed ten-pair synonym lexicon, query append) passed all nine of its quality gates and its
latency gate C-1, so the verdict engine returned `ADOPT_CANDIDATE`. Its preregistration also
required control and treatment to be timed back to back **on an idle machine**. The 27 November
2026 run (`evidence/run-20261127-115610`) was timed on a shared machine whose idleness was not
recorded, so the recorded decision was `HOLD_COST_UNVERIFIED`. The prescribed action for that
verdict is to re-time both arms on one machine. This plan does that and nothing else.

## What does not change

- Inputs: the frozen emails, judgements and query annotations from the evidence run, checked
  against the SHA-256 values in its `manifest.json` before anything runs.
- The control (`E002b`), the E004 treatment configuration, warm-up (5 untimed queries),
  repeats (3, median kept) and every gate in `e004-gates.yaml`, including C-1
  (p95 added latency at most +20 ms).
- Quality results. The re-run must reproduce the original rankings for every query in both arms;
  if any ranking differs, the re-timing is invalid and nothing is concluded from it.

## The idle condition (new, made checkable)

Immediately before and immediately after each arm, the script samples system-wide CPU
utilisation over 10 seconds. The machine counts as idle for that run only if **all four
samples are at most 10%**. The samples, the top processes by CPU at each sample, the machine
fingerprint and the start and end times are written to `idle_log.json`.

If the condition fails, the script stops before evaluating gates and records
`IDLE_NOT_ESTABLISHED`. The E004 decision then stays `HOLD_COST_UNVERIFIED`.

## Outcomes

| Idle condition | Rankings reproduce | C-1 | Recorded outcome |
| --- | --- | --- | --- |
| fails | — | — | `IDLE_NOT_ESTABLISHED`; hold remains |
| holds | no | — | `INVALID_RETIME`; hold remains; investigate |
| holds | yes | fails | `HOLD_COST` |
| holds | yes | passes | Cost verified; engine verdict `ADOPT_CANDIDATE` stands |

## Adoption is a separate decision

E004's lexicon is the same list that generated the benchmark's paraphrases, so its quality gain
is an oracle effect (see the working paper *Gates Before Results*, Section 7.3). Appending it to
the control would make every later paraphrase measurement on this benchmark meaningless. A
verified cost result therefore does **not** by itself change the frozen control. Whether an
oracle stage may ever be adopted must be decided and recorded separately, and that decision
should have been part of E004's preregistration; recording it now is an amendment made after
results, and will be labelled as such.

## Output

A new, versioned folder `evidence/run-<UTC timestamp>-e004-retime/`. The original evidence run is
never modified.
