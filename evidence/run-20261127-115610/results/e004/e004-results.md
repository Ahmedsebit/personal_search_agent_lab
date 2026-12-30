# E004 results
**Verdict:** ADOPT_CANDIDATE



## Benchmark v1

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S-A | H1 paraphrase ranking improves | paraphrase (96) | ndcg@10 | > 0 | +0.6710 | +0.6273 | [+0.6015, +0.7330] | **PASS** |
| S-B | H2 paraphrase recall improves | paraphrase (96) | recall@50 | > 0 | +0.3441 | +0.4046 | [+0.2772, +0.4125] | **PASS** |
| S-C | H2 recall-limited paraphrase recall improves | recall_limited_paraphrase (60) | recall@50 | > 0 | +0.5505 | +0.5871 | [+0.4854, +0.6165] | **PASS** |
| S-D | H3 canonical queries not harmed | canonical (54) | ndcg@10 | >= -0.01 | +0.0000 | +0.0000 | [+0.0000, +0.0000] | **PASS** |
| S-E | H3 canonical recall not harmed | canonical (54) | recall@50 | >= -0.01 | +0.0000 | +0.0000 | [+0.0000, +0.0000] | **PASS** |
| S-F | H4 unexpanded queries identical | not_expanded (50) | ndcg@10 | identical top-50 | - | - | - | **PASS** |
| S-G | E002b wins retained | e002b_diagnostic (2) | ndcg@10 | each >= ctrl - 0.01 | - | - | - | **PASS** |
| S-H | Temporal behaviour not harmed | temporal_all (50) | ndcg@10 | >= -0.01 | +0.1838 | +0.1737 | [+0.1196, +0.2515] | **PASS** |
| S-I | Field behaviour not harmed | field_only (75) | ndcg@10 | >= -0.01 | +0.3390 | +0.3153 | [+0.2497, +0.4314] | **PASS** |
| C-1 | U2 latency within budget | all (200) | latency (ms) | p95: max_added_ms 20 | +0.6371 | - | - | **PASS; 10.5 -> 11.1 ms** |

## Benchmark pt

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-1 | U1 (oracle, by construction) wording gap narrows | all (117 families) | ndcg@10 | abs_gap better | +0.6639 | - | [+0.6027, +0.7217] | **PASS (informational)** |
| P-2 | U1 (oracle) worst wording improves | all (117 families) | ndcg@10 | worst better | +0.6639 | - | [+0.6027, +0.7217] | **PASS (informational)** |

