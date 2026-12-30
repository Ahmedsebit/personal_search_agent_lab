# E007 results
**Verdict:** NOT_ADOPTED_GUARDRAIL_FAILURE



## Benchmark v1

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-A | H1 hybrid beats control overall | all (200) | ndcg@10 | > 0 | +0.1155 | +0.1441 | [+0.0698, +0.1625] | **PASS** |
| H-B | H2 hybrid improves paraphrase | paraphrase (96) | ndcg@10 | > 0 | +0.2934 | +0.3248 | [+0.2154, +0.3715] | **PASS** |
| H-C | H3 hybrid recall above control | all (200) | recall@50 | > 0 | +0.0556 | +0.0856 | [+0.0275, +0.0857] | **PASS** |
| H-D | H4 hybrid beats dense alone | all (200) | ndcg@10 | > 0 | +0.0679 | +0.0480 | [+0.0376, +0.0984] | **PASS** |
| H-E | Canonical not harmed | canonical (54) | ndcg@10 | >= -0.01 | -0.0787 | -0.0296 | [-0.1297, -0.0315] | **FAIL** |
| H-F | People not harmed | person_all (50) | ndcg@10 | >= -0.01 | +0.0761 | +0.0992 | [+0.0025, +0.1544] | **PASS** |
| H-G | Temporal not harmed | temporal_all (50) | ndcg@10 | >= -0.01 | +0.0756 | +0.0725 | [+0.0283, +0.1285] | **PASS** |
| H-H | E002b wins retained | e002b_diagnostic (2) | ndcg@10 | each >= ctrl - 0.01 | - | - | - | **FAIL** |
| C-1 | U2 latency within budget | all (200) | latency (ms) | p95: max_ms 200 | +14.7342 | - | - | **PASS; 9.6 -> 24.3 ms** |
| C-2 | U2 quality gain worth the added time | all (200) | ndcg@10 | >= 0.01 ndcg@10 per +100 ms p50 | +0.7981 | - | - | **PASS** |

## Benchmark v2

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H-V2 | v2 structure not harmed | all (50) | ndcg@10 | >= -0.01 | -0.0039 | -0.0039 | [-0.0312, +0.0216] | **PASS** |

## Benchmark pt

| Gate | Hypothesis | Cohort (n) | Metric | Requirement | Delta (query / family) | Delta (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-A | U1 hybrid narrows the wording gap | all (117 families) | ndcg@10 | abs_gap better | +0.4082 | - | [+0.3432, +0.4733] | **PASS** |
| P-B | U1 hybrid raises the worst wording | all (117 families) | ndcg@10 | worst better | +0.3764 | - | [+0.3127, +0.4395] | **PASS** |
| P-C | U1 top-10 agreement across wordings not worse | all (117 families) | ndcg@10 | overlap not worse by > 0.01 | +0.2326 | - | [+0.1970, +0.2687] | **PASS** |

