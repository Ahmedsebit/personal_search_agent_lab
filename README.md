# Personal Search & Agent Lab

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25783496.svg)](https://doi.org/10.5281/zenodo.25783496)

Small, careful experiments on one question: **how do you know a search system got better?**
Hypotheses and pass marks are written before each run, baselines are frozen, and results that
fail are kept.

## Paper

**[Gates Before Results: Machine-Checkable Adoption Verdicts for Preregistered Retrieval Experiments](papers/gates-before-results.pdf)**
Ahmed Yusuf Sebit. Working paper, December 2026. Code and evidence: [doi:10.5281/zenodo.25783496](https://doi.org/10.5281/zenodo.25783496).

The paper describes the method used here (hypotheses, cohorts and pass marks frozen as data before
each run, and a small engine that returns one of seven verdicts) and reports E001 to E008 in full.
The frozen evidence behind every number in it is in [`evidence/`](evidence/README.md).

## The research programme

| Part | What it is | Where | Status |
| --- | --- | --- | --- |
| 1. The lab | Nine experiments on searching synthetic email, from keyword search to checked answers | This repository | Run. Human labels still missing |
| 2. Mini projects | Each technique rebuilt small enough to copy into another application | [search_agent_mini_projects](https://github.com/Ahmedsebit/search_agent_mini_projects) | Working |
| 3. Proactive search | What should a system find for someone who has not asked anything? | [E012 draft](docs/experiments/e012/e012-preregistration.md) | Draft. Not frozen, not run |

Parts 1 and 2 ask how well a system answers a question. Part 3 removes the question: the system
gets a place, a date and a person's context, and people who live there judge what it finds.

## Results so far

Ranking quality on 200 synthetic queries over 2,000 emails:

| Experiment | NDCG@10 | Recall@50 | MRR |
| --- | --- | --- | --- |
| E001 Keyword baseline (BM25) | 0.5956 | 0.6876 | 0.6837 |
| E002 Query normalization | 0.6066 | 0.7003 | 0.7072 |
| **E002b Context-aware normalization (retained)** | **0.6116** | **0.7031** | **0.7095** |

Later stages were compared with E002b. None has been adopted:

| Experiment | Recorded verdict |
| --- | --- |
| E003 Fields and recency | Not adopted: guardrails failed |
| E004 Synonyms | Quality passed; held because timing was not verified on an idle machine |
| E005 Structured search | Not evaluable: no human labels yet |
| E006 Semantic search | Not adopted: guardrail failure |
| E007 Hybrid search | Not adopted: guardrail failure |
| E008 Reranking | Not adopted: guardrail failure |
| E009 Answers checked by judges | Judges not validated: 30 of 155 clean answers were held back |

**Limits.** All emails are synthetic. The 324 relevance labels and 40 answer ratings that need a
person are still blank. The verdicts come from the 27 November 2026 evidence run, stored in the
mini-projects repository under `updated/artifacts`.

## Setup

Python 3.11 or later.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python scripts/generate_dataset.py --emails 2000 --queries 200 --seed 42
python scripts/run_experiment.py --config experiments/configs/001_bm25.yaml
```

The last command writes the E001 report to `experiments/results/`. To run everything in order,
follow the [E001-E009 step-by-step guide](docs/experiments/step-by-step-e001-e008.md). Its commands
use Windows paths; on Mac or Linux, change `\` to `/` and the line-ending backtick to `\`.

Configs `002_dense`, `003_hybrid` and `004_hybrid_reranker` are early demos. Their numbers are not
experiment IDs.

## Checks

```bash
python -m pytest
ruff check .
```

`mypy packages` still reports 113 errors, mostly missing type annotations in the E003 modules.

## Search API

```bash
uvicorn apps.api.main:app --reload
```

Then call `GET /health` or `POST /search`.

## Find your way around

| I want to | Start here |
| --- | --- |
| Understand the rules | [Experiment methodology](docs/experiment-methodology.md) |
| Learn BM25 by building it | [Learning path](docs/learning/README.md) |
| Read the code | [Code walkthrough](docs/implementation/code-walkthrough.md) |
| See all documents | [Documentation index](docs/index.md) |

Licensed under [Apache 2.0](LICENSE).
