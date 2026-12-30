# E001 BM25 Analysis

## Aggregate

- NDCG@10: 0.5956
- Recall@10: 0.3357
- Recall@50: 0.6876
- MRR: 0.6837
- Latency p50/p95: 1.620/4.450 ms

## Scenario breakdown

|Scenario|N|NDCG@10|Recall@10|Recall@50|MRR|p50 ms|p95 ms|
|---|---:|---:|---:|---:|---:|---:|---:|
|attachment|25|0.5102|0.5213|1.0000|0.6800|1.557|2.270|
|mixed|25|0.8905|0.9600|1.0000|0.8693|3.016|3.328|
|person|25|0.8800|0.1292|0.6462|0.8800|1.410|1.806|
|person_topic|25|0.4332|0.4158|0.7505|0.5260|1.698|2.182|
|recency|25|0.2435|0.1981|0.5075|0.5548|1.358|2.179|
|status|25|1.0000|0.2403|0.9924|1.0000|1.722|2.201|
|thread|25|0.4478|0.2034|0.5161|0.5992|3.964|49.278|
|topic|25|0.3600|0.0176|0.0881|0.3600|0.999|8.516|

## Worst queries

|Query ID|Scenario|Difficulty|Query|NDCG@10|MRR|Recall@10|Failure|
|---|---|---|---|---:|---:|---:|---|
|query-0009|topic|medium|messages about move-over|0.0000|0.0000|0.0000|Semantic paraphrase gap|
|query-0010|person_topic|medium|architecture from O.H.|0.0000|0.0000|0.0000|Semantic paraphrase gap|
|query-0017|topic|hard|messages about quality measurement|0.0000|0.0000|0.0000|Semantic paraphrase gap|
|query-0033|topic|medium|messages about architecture|0.0000|0.0000|0.0000|Semantic paraphrase gap|
|query-0041|topic|hard|messages about rollout|0.0000|0.0000|0.0000|Semantic paraphrase gap|
|query-0057|topic|medium|messages about result ordering|0.0000|0.0000|0.0000|Semantic paraphrase gap|
|query-0058|person_topic|medium|move-over from OH|0.0000|0.0000|0.0000|Semantic paraphrase gap|
|query-0065|topic|hard|messages about quality measurement|0.0000|0.0000|0.0000|Semantic paraphrase gap|
|query-0080|person|medium|emails from OH|0.0000|0.0000|0.0000|Alias or ambiguous identity|
|query-0081|topic|medium|messages about spend plan|0.0000|0.0000|0.0000|Semantic paraphrase gap|
|query-0089|topic|hard|messages about result ordering|0.0000|0.0000|0.0000|Semantic paraphrase gap|
|query-0105|topic|medium|messages about service disruption|0.0000|0.0000|0.0000|Semantic paraphrase gap|

## Failure taxonomy

|Category|Affected low-NDCG queries|Mean NDCG@10|
|---|---:|---:|
|Semantic paraphrase gap|69|0.1455|
|Temporal ordering not modeled|25|0.2435|
|Alias or ambiguous identity|3|0.0000|

## Interpretation

- BM25 is a credible lexical baseline, but it should not be treated as the target architecture.
- The main deficits are semantic normalization, typo tolerance, temporal ranking, and composed-constraint handling.
- Recall@50 substantially exceeds Recall@10, indicating that reranking can recover value when BM25 retrieves relevant evidence but positions it too low.
- The next controlled experiment should isolate query normalization first, then compare dense and hybrid retrieval using this unchanged benchmark.
