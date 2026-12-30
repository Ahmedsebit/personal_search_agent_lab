# Evidence

| Folder | What it is |
| --- | --- |
| `run-20261127-115610/` | The frozen run behind all three working papers (described below) |
| `run-20261230-082615-e004-retime/` | E004 re-timed on an idle machine under [`experiments/e004-retime/PLAN.md`](../experiments/e004-retime/PLAN.md): cost verified, then recorded as not adopted because the lexicon is an oracle (see its `DECISION.md`). Local paths are replaced with `<LAB>`. |

`run-20261127-115610/` is the frozen execution record behind the three working papers in
[`papers/`](../papers). It was produced on 27 November 2026
from this repository at commit `cbb0bc0`, plus the small patch to `scripts/run_e009.py` and
`tests/eval/test_e009.py` that is now commit `f377db5`. The patch itself is kept in
`run-20261127-115610/source_changes.patch`.

## What is in it

| Path | Contents |
| --- | --- |
| `input_snapshot/` | The synthetic emails, queries, judgements, query annotations, configs and preregistration documents exactly as they were frozen before the runs |
| `configs/` | The configuration and gate file used for every arm |
| `runs/` | Per-query rankings, scores and latencies for every control and treatment run |
| `results/` | Gate reports and recorded decisions for E003 to E009 |
| `lexical/`, `historical_results/` | E001, E002 and E002b, reproduced and checked against their historical results |
| `benchmarks/` | Benchmark cards and query files for v2, v3 and the paraphrase twins (pt), plus the blank label sheets |
| `human_review/` | Blank sheets for the human checks that have not been done yet |
| `logs/`, `commands.jsonl` | The exact commands, start and end times, exit codes and output of every step |
| `environment_*.json`, `model_revisions.json` | Software versions and pinned model revisions |
| `manifest.json`, `input_snapshot_sha256.json` | Input hashes recorded at the start of the run |
| `reproduce_papers.py` | The script that ran every stage |

## What was changed for publication

Nothing that affects a result. Two kinds of edit were made to the copy published here:

1. **Local paths were replaced with placeholders.** In text files, the evidence folder's own
   location became `<EVIDENCE>`, the drafts folder `<PAPERS>`, this repository's checkout `<LAB>`,
   and the Python environment and model cache used for the neural runs (E006 to E008, which lived
   in a sibling checkout) `<MINI_ENV>`. Code always ran from this repository.
2. **Some files were left out:** working copies of the draft papers and the scripts that edited
   them, the hash lists that described those drafts, and the private answer keys
   (`label_key.jsonl`, `sheet_manifest.json`) for the blind label audit. The keys stay private so
   the audit can still be blind.

Because of edit 1, file hashes recorded inside the run (for example in `manifest.json`) no longer
match the scrubbed copies of the text files that were edited. `run-20261127-115610/SHA256SUMS` lists
the hashes of the files as published. Input data files were not edited, so their recorded hashes
still match.

## Limits

All data is synthetic, and relevance judgements were written together with the generator; no
human relevance judgements exist yet. Timing was recorded on a shared machine whose idleness was
not controlled, so latency results describe the scale of each stage, not a confirmatory
measurement. See the paper's limitations section for the rest.
