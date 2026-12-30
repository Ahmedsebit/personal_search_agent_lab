# Experiment: e001-bm25-baseline

Retriever: `bm25`
Queries: 200

## Aggregate metrics

- precision@10: 0.4955
- recall@10: 0.3357
- recall@50: 0.6876
- mrr: 0.6837
- dcg@10: 12.1986
- ndcg@10: 0.5956

## Latency

- p50_ms: 1.801
- p95_ms: 10.910

## Scenario metrics

### attachment
- precision@10: 0.4000
- recall@10: 0.5213
- recall@50: 1.0000
- mrr: 0.6800
- dcg@10: 13.7367
- ndcg@10: 0.5102
### mixed
- precision@10: 0.0960
- recall@10: 0.9600
- recall@50: 1.0000
- mrr: 0.8693
- dcg@10: 6.2333
- ndcg@10: 0.8905
### person
- precision@10: 0.8800
- recall@10: 0.1292
- recall@50: 0.6462
- mrr: 0.8800
- dcg@10: 11.9950
- ndcg@10: 0.8800
### person_topic
- precision@10: 0.3560
- recall@10: 0.4158
- recall@50: 0.7505
- mrr: 0.5260
- dcg@10: 12.1017
- ndcg@10: 0.4332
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
- `query-0010` [person_topic] 'architecture from O.H.': 0.0000
- `query-0011` [recency] 'latest Atlas move-over': 0.0000
- `query-0017` [topic] 'messages about quality measurement': 0.0000
- `query-0033` [topic] 'messages about architecture': 0.0000
- `query-0035` [recency] 'latest Quartz service disruption': 0.0000
- `query-0041` [topic] 'messages about rollout': 0.0000
- `query-0045` [thread] 'discussion about Quartz data protection': 0.0000
- `query-0057` [topic] 'messages about result ordering': 0.0000
- `query-0058` [person_topic] 'move-over from OH': 0.0000
- `query-0065` [topic] 'messages about quality measurement': 0.0000
- `query-0080` [person] 'emails from OH': 0.0000
- `query-0081` [topic] 'messages about spend plan': 0.0000
- `query-0082` [person_topic] 'response time from Amina Yusuf': 0.0000
- `query-0089` [topic] 'messages about result ordering': 0.0000
- `query-0090` [person_topic] 'sign-in security from Chen Wei': 0.0000
- `query-0093` [thread] 'discussion about Nimbus sign-in security': 0.0000
- `query-0105` [topic] 'messages about service disruption': 0.0000
- `query-0109` [thread] 'discussion about Quartz spend plan': 0.0000
- `query-0113` [topic] 'messages about data protection': 0.0000
