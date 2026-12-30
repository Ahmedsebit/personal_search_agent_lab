# E005 results
**Verdict:** NOT_EVALUABLE

- Component `field_v2`: NOT_EVALUABLE
- Component `range_filter`: NOT_EVALUABLE


## Benchmark v1

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-0 | All 200 original queries unchanged (no v2 cue fires) | all (200) | ndcg@10 | identical top-50 | - | - | - | **PASS** |
| C-1 | U2 latency within budget | all (200) | latency (ms) | p95: max_added_ms 20 | +0.4038 | - | - | **PASS; 9.9 -> 10.3 ms** |

## Benchmark v2

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-A | Recipient routing improves recipient queries | recipient (0) | ndcg@10 | > 0 | - | - | - | **NOT EVALUABLE (silver labels not validated for: recipient)** |
| R-B | Recipient recall not harmed | recipient (0) | recall@50 | >= -0.01 | - | - | - | **NOT EVALUABLE (silver labels not validated for: recipient)** |
| R-C | Subject routing improves subject queries | subject (25) | ndcg@10 | > 0 | +0.0000 | +0.0000 | [+0.0000, +0.0000] | **NOT EVALUABLE (silver labels not validated for: subject)** |
| R-D | Range filter improves date-range ranking | date_range (25) | ndcg@10 | > 0 | +0.9522 | +0.9522 | [+0.9041, +0.9897] | **NOT EVALUABLE (silver labels not validated for: date_range)** |
| R-E | Range filter improves date-range precision | date_range (25) | precision@10 | > 0 | +0.6040 | +0.6040 | [+0.4800, +0.7200] | **NOT EVALUABLE (silver labels not validated for: date_range)** |
| R-F | Range filter keeps in-range recall | date_range (25) | recall@50 | >= -0.01 | +0.7834 | +0.7834 | [+0.6909, +0.8600] | **NOT EVALUABLE (silver labels not validated for: date_range)** |

