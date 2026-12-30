# E004 decision after re-timing (recorded 30 December 2026)

**Re-timing outcome: `COST_VERIFIED`.** Following `experiments/e004-retime/PLAN.md`, control and
treatment were re-timed back to back on one machine (macOS, Apple silicon, 10 cores, Python 3.15)
with all four CPU samples between 3.7% and 4.4%, below the frozen 10% idle threshold. All 200
rankings in both arms were identical to the 27 November run, all nine quality gates passed again,
and C-1 passed: p95 2.17 ms (control) and 2.52 ms (treatment), +0.35 ms against a budget of
+20 ms. The engine verdict `ADOPT_CANDIDATE` therefore stands with verified cost.

**Recorded decision: `NOT_ADOPTED_ORACLE`. The frozen control remains E002b.**

E004's lexicon is the same ten-pair list that generated the benchmark's paraphrased queries. Its
gain (+0.671 NDCG@10 on paraphrase queries, +0.322 overall) is an oracle effect: it closes a gap
the benchmark built in, by construction. Appending it to the control would make every later
measurement of vocabulary mismatch on this benchmark meaningless, including the paraphrase-twin
gates of E006 to E008.

**This decision is an amendment made after results, and is labelled as one.** E004's
preregistration marked its twin gates informational because of the oracle, but did not say that an
oracle stage could not be adopted. It should have. The rule recorded here, for E004 and any later
experiment: a stage whose mechanism uses information derived from the benchmark's own construction
(here, its paraphrase lexicon) may be evaluated and reported, but is never appended to the control.
The verdict engine is not changed retroactively; the rule belongs in the preregistration of any
future experiment it could affect.
