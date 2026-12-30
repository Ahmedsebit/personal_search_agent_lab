# Benchmark v2 card (E005)

- Generated deterministically, seed 20261124; reference time 2026-09-07T22:00:00+00:00
- Queries: 50 {'subject': 25, 'date_range': 25}
- Rejected (relevant set outside 1–60): {'recipient': 30, 'date_range': 2}
- qrels: SILVER (derived from metadata), 420 judgments
- queries_v2.csv SHA-256: `ee390b5e7cc6ecc1d95eff4d4279a10d51b2f6f9edf5058add0e1d9a834780f8`

Freeze: paste the hash into experiments/configs/shared_data.yaml under benchmarks.v2.annotations_sha256.
Minimum for E005 gates: 15 queries per scenario. Fewer = that scenario is NOT EVALUABLE.
