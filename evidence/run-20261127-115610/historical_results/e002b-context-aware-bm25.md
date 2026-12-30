# Experiment: e002b-context-aware-bm25

Retriever: `context-aware-query-normalized-bm25`
Queries: 200

## Aggregate metrics

- precision@10: 0.5055
- recall@10: 0.3438
- recall@50: 0.7031
- mrr: 0.7095
- dcg@10: 12.4208
- ndcg@10: 0.6116

## Latency

- p50_ms: 1.835
- p95_ms: 10.047

## Scenario metrics

### attachment
- precision@10: 0.4000
- recall@10: 0.5213
- recall@50: 1.0000
- mrr: 0.6800
- dcg@10: 13.7367
- ndcg@10: 0.5102
### mixed
- precision@10: 0.1000
- recall@10: 1.0000
- recall@50: 1.0000
- mrr: 0.9067
- dcg@10: 6.5133
- ndcg@10: 0.9305
### person
- precision@10: 0.9400
- recall@10: 0.1377
- recall@50: 0.7094
- mrr: 1.0000
- dcg@10: 12.9592
- ndcg@10: 0.9507
### person_topic
- precision@10: 0.3720
- recall@10: 0.4321
- recall@50: 0.8115
- mrr: 0.5754
- dcg@10: 12.6353
- ndcg@10: 0.4504
### recency
- precision@10: 0.4320
- recall@10: 0.1981
- recall@50: 0.5075
- mrr: 0.5548
- dcg@10: 2.5672
- ndcg@10: 0.2435
### status
- precision@10: 1.0000
- recall@10: 0.2403
- recall@50: 0.9924
- mrr: 1.0000
- dcg@10: 31.8049
- ndcg@10: 1.0000
### thread
- precision@10: 0.4400
- recall@10: 0.2034
- recall@50: 0.5161
- mrr: 0.5992
- dcg@10: 14.2427
- ndcg@10: 0.4478
### topic
- precision@10: 0.3600
- recall@10: 0.0176
- recall@50: 0.0881
- mrr: 0.3600
- dcg@10: 4.9070
- ndcg@10: 0.3600

## Worst 20 queries by NDCG@10

- `query-0009` [topic] 'messages about move-over': 0.0000
- `query-0011` [recency] 'latest Atlas move-over': 0.0000
- `query-0017` [topic] 'messages about quality measurement': 0.0000
- `query-0033` [topic] 'messages about architecture': 0.0000
- `query-0035` [recency] 'latest Quartz service disruption': 0.0000
- `query-0041` [topic] 'messages about rollout': 0.0000
- `query-0045` [thread] 'discussion about Quartz data protection': 0.0000
- `query-0057` [topic] 'messages about result ordering': 0.0000
- `query-0065` [topic] 'messages about quality measurement': 0.0000
- `query-0081` [topic] 'messages about spend plan': 0.0000
- `query-0082` [person_topic] 'response time from Amina Yusuf': 0.0000
- `query-0089` [topic] 'messages about result ordering': 0.0000
- `query-0090` [person_topic] 'sign-in security from Chen Wei': 0.0000
- `query-0093` [thread] 'discussion about Nimbus sign-in security': 0.0000
- `query-0105` [topic] 'messages about service disruption': 0.0000
- `query-0109` [thread] 'discussion about Quartz spend plan': 0.0000
- `query-0113` [topic] 'messages about data protection': 0.0000
- `query-0129` [topic] 'messages about result ordering': 0.0000
- `query-0133` [thread] 'discussion about Falcone response time': 0.0000
- `query-0137` [topic] 'messages about quality measurement': 0.0000
