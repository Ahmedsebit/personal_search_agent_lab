# E001 BM25 analysis

## Aggregate metrics

- dcg@10: 12.1986
- mrr: 0.6837
- ndcg@10: 0.5956
- precision@10: 0.4955
- recall@10: 0.3357
- recall@50: 0.6876

## Latency

- p50_ms: 1.348
- p95_ms: 9.376

## Scenario breakdown

### attachment
- dcg@10: 13.7367
- mrr: 0.6800
- ndcg@10: 0.5102
- precision@10: 0.4000
- recall@10: 0.5213
- recall@50: 1.0000
### mixed
- dcg@10: 6.2333
- mrr: 0.8693
- ndcg@10: 0.8905
- precision@10: 0.0960
- recall@10: 0.9600
- recall@50: 1.0000
### person
- dcg@10: 11.9950
- mrr: 0.8800
- ndcg@10: 0.8800
- precision@10: 0.8800
- recall@10: 0.1292
- recall@50: 0.6462
### person_topic
- dcg@10: 12.1017
- mrr: 0.5260
- ndcg@10: 0.4332
- precision@10: 0.3560
- recall@10: 0.4158
- recall@50: 0.7505
### recency
- dcg@10: 2.5672
- mrr: 0.5548
- ndcg@10: 0.2435
- precision@10: 0.4320
- recall@10: 0.1981
- recall@50: 0.5075
### status
- dcg@10: 31.8049
- mrr: 1.0000
- ndcg@10: 1.0000
- precision@10: 1.0000
- recall@10: 0.2403
- recall@50: 0.9924
### thread
- dcg@10: 14.2427
- mrr: 0.5992
- ndcg@10: 0.4478
- precision@10: 0.4400
- recall@10: 0.2034
- recall@50: 0.5161
### topic
- dcg@10: 4.9070
- mrr: 0.3600
- ndcg@10: 0.3600
- precision@10: 0.3600
- recall@10: 0.0176
- recall@50: 0.0881

## Difficulty breakdown

### easy
- dcg@10: 19.9003
- mrr: 1.0000
- ndcg@10: 0.9484
- precision@10: 0.8375
- recall@10: 0.5349
- recall@50: 0.8740
### hard
- dcg@10: 8.2161
- mrr: 0.5419
- ndcg@10: 0.4204
- precision@10: 0.3187
- recall@10: 0.2362
- recall@50: 0.6134
### medium
- dcg@10: 7.5166
- mrr: 0.4695
- ndcg@10: 0.3740
- precision@10: 0.2875
- recall@10: 0.2112
- recall@50: 0.5520

## Failure taxonomy

- **structural field flattened into text**: 32 queries; mean NDCG@10 0.1859; mean Recall@50 0.6219
- **hard-negative lexical competition or ordering failure**: 31 queries; mean NDCG@10 0.2079; mean Recall@50 0.9157
- **broad intent or lexical candidate gap**: 20 queries; mean NDCG@10 0.0000; mean Recall@50 0.0187
- **temporal ordering not modeled**: 19 queries; mean NDCG@10 0.0874; mean Recall@50 0.3519
- **unclassified lexical ranking failure**: 3 queries; mean NDCG@10 0.0000; mean Recall@50 0.0000

## Worst queries

- `query-0009` [topic/medium] 'messages about move-over': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
- `query-0010` [person_topic/medium] 'architecture from O.H.': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
- `query-0011` [recency/medium] 'latest Atlas move-over': NDCG@10 0.0000; labels: temporal ordering not modeled
- `query-0017` [topic/hard] 'messages about quality measurement': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
- `query-0033` [topic/medium] 'messages about architecture': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
- `query-0035` [recency/medium] 'latest Quartz service disruption': NDCG@10 0.0000; labels: temporal ordering not modeled
- `query-0041` [topic/hard] 'messages about rollout': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
- `query-0045` [thread/hard] 'discussion about Quartz data protection': NDCG@10 0.0000; labels: structural field flattened into text
- `query-0057` [topic/medium] 'messages about result ordering': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
- `query-0058` [person_topic/medium] 'move-over from OH': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
- `query-0065` [topic/hard] 'messages about quality measurement': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
- `query-0080` [person/medium] 'emails from OH': NDCG@10 0.0000; labels: unclassified lexical ranking failure
- `query-0081` [topic/medium] 'messages about spend plan': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
- `query-0082` [person_topic/medium] 'response time from Amina Yusuf': NDCG@10 0.0000; labels: hard-negative lexical competition or ordering failure
- `query-0089` [topic/hard] 'messages about result ordering': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
- `query-0090` [person_topic/hard] 'sign-in security from Chen Wei': NDCG@10 0.0000; labels: hard-negative lexical competition or ordering failure
- `query-0093` [thread/hard] 'discussion about Nimbus sign-in security': NDCG@10 0.0000; labels: structural field flattened into text
- `query-0105` [topic/medium] 'messages about service disruption': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
- `query-0109` [thread/medium] 'discussion about Quartz spend plan': NDCG@10 0.0000; labels: structural field flattened into text
- `query-0113` [topic/hard] 'messages about data protection': NDCG@10 0.0000; labels: broad intent or lexical candidate gap
