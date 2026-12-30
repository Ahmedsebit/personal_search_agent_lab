# E008 results
**Verdict:** NOT_ADOPTED_GUARDRAIL_FAILURE



## Benchmark v1

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| K-A | H1 re-ranking improves ranking | all (200) | ndcg@10 | > 0 | +0.1193 | +0.1081 | [+0.0753, +0.1627] | **PASS** |
| K-B | Recall@50 unchanged by construction | all (200) | recall@50 | = 0 | +0.0000 | +0.0000 | [+0.0000, +0.0000] | **PASS** |
| K-C | People not harmed | person_all (50) | ndcg@10 | >= -0.01 | +0.1623 | +0.1874 | [+0.0836, +0.2480] | **PASS** |
| K-D | Recency ordering not undone | temporal_all (50) | ndcg@10 | >= -0.01 | +0.0611 | +0.0576 | [+0.0120, +0.1119] | **PASS** |
| K-E | Mixed field+time not harmed | field_and_temporal (25) | ndcg@10 | >= -0.01 | +0.0400 | +0.0400 | [-0.0191, +0.1043] | **PASS** |
| K-F | E002b wins retained | e002b_diagnostic (2) | ndcg@10 | each >= ctrl - 0.01 | - | - | - | **FAIL** |
| C-1 | U2 latency within budget | all (200) | latency (ms) | p95: max_ms 600 | +680.0631 | - | - | **FAIL; 11.3 -> 691.3 ms** |
| C-2 | U2 quality gain worth the added time | all (200) | ndcg@10 | >= 0.01 ndcg@10 per +100 ms p50 | +0.0199 | - | - | **PASS** |

## Benchmark v2

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| K-V2 | v2 structure not harmed | all (50) | ndcg@10 | >= -0.01 | +0.0193 | +0.0193 | [-0.0145, +0.0694] | **PASS** |

## Benchmark pt

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-A | U1 re-ranking does not lower the worst wording | all (117 families) | ndcg@10 | worst not worse by > 0.01 | +0.2640 | - | [+0.2092, +0.3186] | **PASS** |
| P-B | U1 re-ranking narrows the wording gap (exploratory) | all (117 families) | ndcg@10 | abs_gap better | +0.2793 | - | [+0.2240, +0.3345] | **PASS (informational)** |

