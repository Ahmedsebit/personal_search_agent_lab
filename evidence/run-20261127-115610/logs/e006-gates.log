# E006 results
**Verdict:** NOT_ADOPTED_GUARDRAIL_FAILURE



## Benchmark v1

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-A | H1 dense bridges paraphrase (ranking) | paraphrase (96) | ndcg@10 | > 0 | +0.2896 | +0.3373 | [+0.1988, +0.3777] | **PASS** |
| D-B | H2 dense recovers missed documents | recall_limited_paraphrase (60) | recall@50 | > 0 | +0.3387 | +0.3601 | [+0.2578, +0.4174] | **PASS** |
| D-C | H3 dense alone not worse overall | all (200) | ndcg@10 | >= -0.01 | +0.0476 | +0.0961 | [-0.0123, +0.1086] | **PASS** |
| D-D | H4 dense alone not worse on people | person_all (50) | ndcg@10 | >= -0.01 | -0.0585 | -0.0286 | [-0.1492, +0.0333] | **FAIL** |
| D-E | E002b wins retained | e002b_diagnostic (2) | ndcg@10 | each >= ctrl - 0.01 | - | - | - | **FAIL** |
| C-1 | U2 latency within budget | all (200) | latency (ms) | p95: max_ms 150 | +10.4399 | - | - | **PASS; 10.3 -> 20.8 ms** |
| C-2 | U2 quality gain worth the added time | all (200) | ndcg@10 | >= 0.01 ndcg@10 per +100 ms p50 | +0.3387 | - | - | **PASS** |

## Benchmark pt

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-A | U1 dense narrows the wording gap | all (117 families) | ndcg@10 | abs_gap better | +0.5073 | - | [+0.4432, +0.5710] | **PASS** |
| P-B | U1 dense raises the worst wording | all (117 families) | ndcg@10 | worst better | +0.3885 | - | [+0.3149, +0.4610] | **PASS** |
| P-C | U1 top-10 agreement across wordings (descriptive) | all (117 families) | ndcg@10 | overlap better | +0.3805 | - | [+0.3284, +0.4354] | **PASS (informational)** |

