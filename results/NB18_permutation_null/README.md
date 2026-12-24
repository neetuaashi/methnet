# NB18 — label-permutation null for the NB14 fitted-weight validation

Executed 2026-12 on Colab, CPU, from `notebooks/NB18_permutation_null_NB14_COLAB_v2.ipynb`.

## What was run

TCGA only. `TCGA_EDI_per_sample.csv` (n = 9,367, 33 cancer types) was found;
`ESSI_v2_per_sample_WITH_SUBTYPE.csv` was not, so the medulloblastoma cohort was
skipped. See `docs/OPEN_ITEMS.md` item 9.

200 permutations x 5 folds x 4 repeats, ~157 s.

## Reproduction gate (before any permutation)

| quantity | NB14 archived | NB18 re-implementation | |
|---|---|---|---|
| fitted H | 704.10 | 704.0998 | MATCH |
| best component | 688.67 (C4) | 688.67 (C4) | MATCH |
| a priori H | — | 561.57 | see below |

The a priori value is **561.57 with `MINMAX_APRIORI = False` (v1) and 561.57 with
`MINMAX_APRIORI = True` (v2)**, identical to six decimals. The normalisation step
is a no-op because the released components already span [0,1]. This independently
confirms the manuscript's 561.57 and rules out 531.21, which is recoverable only
under the fold-standardisation defect.

The notebook's gate prints `a priori 531.21 -> MISMATCH` because its hard-coded
reference was never updated. The a priori check does not enter `gate_ok`, so the
run was not affected. Fix the constant before re-running.

## Result

| statistic | observed | permuted mean ± SD | permuted max | n ≥ observed | empirical p |
|---|---|---|---|---|---|
| fitted H | 704.10 | 32.16 ± 2.45 | 41.22 | 0/200 | 0.00498 |
| Δ fitted − best | +15.43 | −1.79 ± 2.01 | +7.29 | 0/200 | 0.00498 |

p = 1/201 is the resolution floor at 200 permutations, not a measurement.

**Harness is clean.** Permuted fitted H collapses to 32.16 against the theoretical
chance level E[H] = k − 1 = 32 for 33 groups. Had it not collapsed, NB14 itself
would have been invalid.

**Two internal consistency checks, verified here independently of the notebook:**

- The permuted Δ is centred at −1.79, not 0, because the comparator is a *maximum*
  over three components. Mean permuted row-maximum = 33.955, mean permuted fitted
  H = 32.163, difference = −1.792 — the observed null mean exactly. The test is
  therefore conservative against its own null.
- The winning component rotates at random under permutation: C3 69, C2 66, C4 65
  of 200. Any concentration would have indicated residual structure.

`permutation_null_tcga.csv` is byte-identical to the `.partial.csv` checkpoint,
so the v2 run resumed from v1's completed null rather than recomputing it. This is
legitimate — `MINMAX_APRIORI` affects only the a priori composite, which enters
neither permuted statistic — but it means v1 and v2 report one null, not two.

## Files

| file | |
|---|---|
| `permutation_null_tcga.csv` | all 200 permutations, per-statistic |
| `permutation_null_summary.csv` | the verdict row |
| `../../figures/Fig_NB18_permutation_null.png/.pdf` | manuscript Figure S7 |

---

## Both cohorts complete (NB18 v4, 2026-12-24)

The reproduction gate passed on every statistic, including the corrected a priori references:

| cohort | fitted | best | a priori | Δ | gate |
|---|---|---|---|---|---|
| medulloblastoma | 91.01 | 83.24 (C3_CancerScore) | 63.10 | +7.77 | d = 0.00 on all three |
| TCGA | 704.10 | 688.67 (C4) | 561.57 | +15.43 | d = 0.00 on all three |

### The medulloblastoma null, which was the missing piece

| | observed | permuted mean | permuted max | chance E[H] | p |
|---|---|---|---|---|---|
| H_fitted | 91.01 | **3.00 ± 0.68** | 5.56 | **3** (k−1, k=4) | 0.004975 |
| Δ fitted − best | **+7.77** | −0.62 ± 0.62 | **+0.99** | — | 0.004975 |

0 of 200 permutations reached either observed value.

Two things make this decisive rather than merely significant. The permuted fitted index lands on
**exactly** the theoretical chance level — 3.00 against E[H] = 3 for four groups — which is the
evidence that the fold structure is not leaking; had the harness been contaminated, permuted H
would have sat above chance. And the observed Δ of +7.77 is about **eight times** the largest
permuted Δ of +0.99, so the margin is nowhere near the noise band despite being small in absolute
terms. That was the specific worry recorded when this cohort's +7.77 was first reported.

TCGA behaves identically: 704.10 against 32.16 ± 2.46 with chance at 32, and +15.43 against
−1.79 ± 2.01 with a permuted maximum of +7.29.

### One provenance caveat on the archived CSV

Both arms **resumed from checkpoints** written during the 2026-12-24 morning run
(`RESUMING ... 200 rows already done`). For medulloblastoma, those 200 permutations were computed
from the **stale** component matrix, while the observed statistic in this run comes from the
corrected one. The conclusion is unaffected — under shuffled labels the fitted index sits at chance
for either matrix, which is exactly what both runs show — but
`permutation_null_medulloblastoma.csv` is internally mixed and should not be archived as-is.

To produce a clean archive: delete
`NB18_permutation_null/permutation_null_medulloblastoma.partial.csv` and re-run Cell 4. The
medulloblastoma arm takes about 30 seconds at N_PERM = 200. Raising N_PERM to 1000 at the same time
would lower the resolution floor from p = 0.004975 to p = 0.000999, which is worth having given
that 0 of 200 is currently censored by the floor rather than by the data.
