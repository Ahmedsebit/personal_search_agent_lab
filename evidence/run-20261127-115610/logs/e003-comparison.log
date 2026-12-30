# E003 results

Query-weighted delta is primary; de-duplicated delta is the sensitivity check. A pass that holds only query-weighted is **PASS (fragile)**.

## E003-F vs E002b — NOT_ADOPTED_GUARDRAIL_FAILURE

| Gate | Requirement | Δ (query) | Δ (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- |
| F-A | field_only ndcg@10 > 0 | +0.0618 | +0.0262 | [+0.0316, +0.0933] | **PASS** |
| F-B | field_only recall@50 >= -0.01 | +0.0130 | +0.0154 | [-0.0125, +0.0388] | **PASS** |
| F-C | attachment ndcg@10 >= -0.01 | +0.1401 | +0.0830 | [+0.0954, +0.1846] | **PASS** |
| F-C | attachment recall@50 >= -0.01 | +0.0000 | +0.0000 | [+0.0000, +0.0000] | **PASS** |
| F-D | person_all ndcg@10 >= -0.01 | +0.0227 | +0.0183 | [-0.0128, +0.0615] | **PASS** |
| F-D | person_all recall@50 >= -0.01 | +0.0195 | +0.0175 | [-0.0194, +0.0588] | **PASS** |
| F-E | neither ndcg@10 >= -0.01 | -0.0045 | -0.0057 | [-0.0210, +0.0113] | **PASS** |
| F-E | neither recall@50 >= -0.01 | +0.0006 | +0.0008 | [-0.0030, +0.0042] | **PASS** |
| F-F | temporal_only ndcg@10 >= -0.01 | -0.0232 | -0.0262 | [-0.0461, -0.0040] | **FAIL** |
| F-G | see JSON | — | — | — | **FAIL** |

## E003-T vs E002b — NOT_ADOPTED_GUARDRAIL_FAILURE

| Gate | Requirement | Δ (query) | Δ (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- |
| T-0 | see JSON | — | — | — | **PASS** |
| T-A | see JSON | — | — | — | **PASS** |
| T-B | temporal_only ndcg@10 > 0 | +0.1370 | +0.1359 | [+0.0607, +0.2208] | **PASS** |
| T-C | temporal_only mrr >= -0.01 | -0.0273 | -0.0348 | [-0.1606, +0.1035] | **FAIL** |
| T-D | temporal_all recall@50 >= -0.01 | +0.0000 | +0.0000 | [+0.0000, +0.0000] | **PASS** |
| T-E | field_and_temporal ndcg@10 >= -0.01 | -0.0375 | -0.0375 | [-0.1231, +0.0452] | **FAIL** |

## E003-FT vs E002b — NOT_ADOPTED_GUARDRAIL_FAILURE

| Gate | Requirement | Δ (query) | Δ (dedup) | 95% CI | Result |
| --- | --- | --- | --- | --- | --- |
| FT-A | all ndcg@10 > 0 | +0.0327 | +0.0171 | [+0.0113, +0.0538] | **PASS** |
| FT-B | see JSON | — | — | — | **PASS** |
| FT-C | field_and_temporal ndcg@10 >= -0.01 | -0.0495 | -0.0495 | [-0.1391, +0.0348] | **FAIL** |
| FT-C | field_and_temporal recall@50 >= -0.01 | +0.0000 | +0.0000 | [+0.0000, +0.0000] | **PASS** |
| FT-D | neither ndcg@10 >= -0.01 | -0.0045 | -0.0057 | [-0.0210, +0.0113] | **PASS** |
| FT-D | neither recall@50 >= -0.01 | +0.0006 | +0.0008 | [-0.0030, +0.0042] | **PASS** |
| FT-E | see JSON | — | — | — | **FAIL** |

### Interaction (NDCG@10)

| Cohort | I | Label |
| --- | --- | --- |
| all | -0.0015 | additive |
| field_only | +0.0000 | additive |
| temporal_only | +0.0252 | synergy |
| field_and_temporal | -0.0372 | interference |
| neither | +0.0000 | additive |
| attachment | +0.0000 | additive |
| person_all | +0.0000 | additive |
| person | +0.0000 | additive |
| temporal_all | -0.0060 | additive |
| non_temporal | +0.0000 | additive |
| sub_f_ordering | +0.0000 | additive |
| sub_t_ordering | -0.0596 | interference |
| sub_paraphrase_recall_limited | +0.0068 | additive |
| e002b_diagnostic | +0.0000 | additive |

## Decision

No arm adopted: E002b remains the frozen control

## Mechanism predictions (not gated)

| Arm | Cohort | ΔNDCG@10 | ΔRecall@50 | improved/regressed/unchanged |
| --- | --- | --- | --- | --- |
| e003_f | sub_f_ordering | +0.1902 | -0.0350 | 19/1/0 |
| e003_f | sub_t_ordering | +0.0465 | +0.0000 | 3/4/6 |
| e003_f | sub_paraphrase_recall_limited | -0.0153 | +0.0224 | 17/21/22 |
| e003_f | person | +0.0493 | +0.0226 | 3/0/22 |
| e003_t | sub_f_ordering | +0.0000 | +0.0000 | 0/0/20 |
| e003_t | sub_t_ordering | +0.2895 | +0.0000 | 11/0/2 |
| e003_t | sub_paraphrase_recall_limited | +0.0089 | +0.0000 | 8/6/46 |
| e003_t | person | +0.0000 | +0.0000 | 0/0/25 |
| e003_ft | sub_f_ordering | +0.1902 | -0.0350 | 19/1/0 |
| e003_ft | sub_t_ordering | +0.2763 | +0.0000 | 11/0/2 |
| e003_ft | sub_paraphrase_recall_limited | +0.0003 | +0.0224 | 18/22/20 |
| e003_ft | person | +0.0493 | +0.0226 | 3/0/22 |
