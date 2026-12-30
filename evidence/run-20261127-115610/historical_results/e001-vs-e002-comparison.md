# E001 vs E002 comparison

Control: `e001-bm25-baseline`
Treatment: `e002-query-normalized-bm25`

## Aggregate deltas (E002 - E001)

- dcg@10: +0.1284
- mrr: +0.0236
- ndcg@10: +0.0110
- precision@10: +0.0045
- recall@10: +0.0056
- recall@50: +0.0127

## Cohort deltas

### alias (10 queries)
- precision@10: +0.0900
- recall@10: +0.1120
- recall@50: +0.2543
- mrr: +0.4715
- dcg@10: +2.5681
- ndcg@10: +0.2195
- outcomes: {'improved': 7, 'regressed': 2, 'unchanged': 1}
### hyphenation (20 queries)
- precision@10: +0.0050
- recall@10: +0.0042
- recall@50: +0.0250
- mrr: +0.0056
- dcg@10: +0.1054
- ndcg@10: +0.0033
- outcomes: {'unchanged': 19, 'improved': 1}
### initials (1 queries)
- precision@10: +0.1000
- recall@10: +0.1250
- recall@50: +0.1250
- mrr: +0.1250
- dcg@10: +2.2083
- ndcg@10: +0.0798
- outcomes: {'improved': 1}
### multiple (2 queries)
- precision@10: +0.1000
- recall@10: +0.1042
- recall@50: +0.3125
- mrr: +0.1181
- dcg@10: +2.1577
- ndcg@10: +0.0730
- outcomes: {'improved': 2}
### none (171 queries)
- precision@10: +0.0000
- recall@10: +0.0000
- recall@50: +0.0000
- mrr: +0.0000
- dcg@10: +0.0000
- ndcg@10: +0.0000
- outcomes: {'unchanged': 171}
### targeted (29 queries)
- precision@10: +0.0310
- recall@10: +0.0386
- recall@50: +0.0877
- mrr: +0.1626
- dcg@10: +0.8856
- ndcg@10: +0.0757
- outcomes: {'unchanged': 20, 'improved': 7, 'regressed': 2}

## Acceptance gates

- targeted_recall50_strictly_improves: PASS
- targeted_ndcg10_non_regression: PASS
- none_ndcg10_within_0.01: PASS
- none_recall50_within_0.01: PASS
- quality_acceptance_pass: PASS

## Most changed queries by absolute NDCG@10 delta

- `query-0183` 'latest decision about Falcon rollout from Ally' [alias,targeted] improved: NDCG +1.0000; R@50 +0.0000
- `query-0080` 'emails from OH' [alias,targeted] improved: NDCG +0.6497; R@50 +0.4722
- `query-0160` 'emails from OH' [alias,targeted] improved: NDCG +0.6497; R@50 +0.4722
- `query-0056` 'emails from Fatima Ali' [alias,targeted] regressed: NDCG -0.6410; R@50 -0.1875
- `query-0152` 'emails from Ali' [alias,targeted] improved: NDCG +0.4690; R@50 +0.6364
- `query-0186` 'rollout from Fatima Ali' [alias,targeted] regressed: NDCG -0.3622; R@50 -0.3750
- `query-0154` 'spend plan from Ally' [alias,targeted] improved: NDCG +0.2837; R@50 +0.9000
- `query-0010` 'architecture from O.H.' [alias,initials,targeted,multiple] improved: NDCG +0.0798; R@50 +0.1250
- `query-0058` 'move-over from OH' [alias,hyphenation,targeted,multiple] improved: NDCG +0.0663; R@50 +0.5000
- `query-0000` 'emails from Hana Okafor' [none] unchanged: NDCG +0.0000; R@50 +0.0000
- `query-0001` 'messages about incident' [none] unchanged: NDCG +0.0000; R@50 +0.0000
- `query-0002` 'budget from Lina Chen' [none] unchanged: NDCG +0.0000; R@50 +0.0000
- `query-0003` 'latest Atlas ranking' [none] unchanged: NDCG +0.0000; R@50 +0.0000
- `query-0004` 'attachment about OrionX ranking' [none] unchanged: NDCG +0.0000; R@50 +0.0000
- `query-0005` 'discussion about Cedar migration' [none] unchanged: NDCG +0.0000; R@50 +0.0000
- `query-0006` 'decision on OrionX' [none] unchanged: NDCG +0.0000; R@50 +0.0000
- `query-0007` 'latest proposal about Quartz authentication from Leo Martin' [none] unchanged: NDCG +0.0000; R@50 +0.0000
- `query-0008` 'emails from Maya Patel' [none] unchanged: NDCG +0.0000; R@50 +0.0000
- `query-0009` 'messages about move-over' [hyphenation,targeted] unchanged: NDCG +0.0000; R@50 +0.0000
- `query-0011` 'latest Atlas move-over' [hyphenation,targeted] unchanged: NDCG +0.0000; R@50 +0.0000
