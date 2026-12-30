# Benchmark v3 card (DRAFT — not for gates)

- Seed 20261124; reference time for new silver queries 2026-09-07T22:00:00+00:00
- v1 gold: 155 unique queries kept; 45 duplicate IDs removed; conflicts kept: 0
- Removed duplicate IDs: query-0016, query-0121, query-0075, query-0150, query-0065, query-0137, query-0036, query-0044, query-0060, query-0068, query-0084, query-0092, query-0116, query-0132, query-0140, query-0156, query-0164, query-0180, query-0188, query-0032, query-0049, query-0097, query-0076, query-0100, query-0124, query-0148, query-0172, query-0196, query-0086, query-0185, query-0067, query-0102, query-0110, query-0089, query-0129, query-0088, query-0160, query-0153, query-0161, query-0198, query-0122, query-0120, query-0166, query-0179, query-0192
- Total queries: 265; judgments: 7124

| Scenario | Qrels | Queries |
| --- | --- | --- |
| attachment | gold | 6 |
| attachment_file | silver | 20 |
| date_range | silver | 25 |
| mixed | gold | 25 |
| person | gold | 19 |
| person_topic | gold | 24 |
| recency | gold | 22 |
| status | gold | 19 |
| subject | silver | 25 |
| temporal_newest | silver | 20 |
| temporal_oldest | silver | 20 |
| thread | gold | 25 |
| topic | gold | 15 |

- Cue coverage: {'field_sender_cue': 113, 'field_recipient_cue': 0, 'field_subject_cue': 25, 'field_attachment_cue': 26, 'temporal_explicit': 87}
- Temporal operators: {'latest': 47, 'most recent': 10, 'newest': 10, 'oldest': 8, 'earliest': 5, 'first': 7}

Next: label silver scenarios (make_label_sheet.py --only-silver), run label_agreement.py, then re-run with --finalize.
