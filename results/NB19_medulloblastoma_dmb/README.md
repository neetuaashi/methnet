# NB19 — DMB variance enrichment in medulloblastoma (GSE85212, n = 763)

A new test, not a reproduction: every one of the seven published replication cohorts is
an adult carcinoma or adult glioma. This is a paediatric embryonal brain tumour,
profiled and normalised entirely separately.

## Coverage

72,127 of 105,451 DMB probes (68.4%) are present on this cohort's 321,174-probe subset.
Split by the published `delta_group`: 17,478 high-|Δβ|, 54,649 low.

## Result — replicates

| scale | unmatched (means) | unmatched (medians) | **matched fold** | 95% CI |
|---|---|---|---|---|
| beta | 1.3282 | 1.7646 | **1.2723** | 1.2583–1.2869 |
| M-value | 1.3173 | 1.5453 | **1.2984** | 1.2811–1.3158 |

1,000 resamples, matching coverage 100%.

**The confound opposes the result in this cohort.** Beta variance peaks at β = 0.5.
High-|Δβ| probes sit 0.0853 from 0.5, low-|Δβ| probes 0.0573 — the *low* group is nearer
the variance maximum, so the arithmetic predicts the high group should have *less*
variance. It has more.

## Within-subgroup control — INCOMPLETE

| subgroup | n | beta fold | M fold | status |
|---|---|---|---|---|
| Group4 | 326 | 1.2329 | 1.2346 | done |
| SHH | 223 | — | — | **not computed** |
| Group3 | 144 | — | — | **not computed** |
| WNT | 70 | — | — | **not computed** |

v3 Cell 6 fixed the subgroup label matching (the beta-matrix columns are
`MB_SubtypeStudy_55001`, matching neither the GSM accessions nor the series titles;
the numeric-ID strategy recovers 763/763) and completed Group4, then the per-subgroup
streaming pass did not continue to the other three. v1 failed silently here, printing
`samples per subgroup: {}`; v2 raised `NameError: P_SER` because the cell was run in a
fresh kernel.

**No claim that the effect holds within every subgroup is supportable yet.** The
manuscript states the Group4 result and marks the other three as pending
(OPEN_ITEMS item 10). To finish: Runtime > Run all, or re-run from Cell 0 so the
prerequisite guards in v3 are satisfied; ~5 min per subgroup.

## Note on comparability

The within-subgroup folds are *unmatched* (high vs low means), not matched-background
folds, so they compare against the whole-cohort unmatched 1.328 / 1.317 — not against
the matched 1.272 / 1.298.
