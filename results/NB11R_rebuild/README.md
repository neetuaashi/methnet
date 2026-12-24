# NB11R rebuild — DO NOT USE AS NB14 INPUT

The rebuild ran to completion but **failed its own verification gate on three of nine
quantities**, and the medulloblastoma file it produced was subsequently fed to NB14 v2,
which is why that run disagreed with the manuscript.

## Gate result

| quantity | rebuilt | expected | verdict |
|---|---|---|---|
| n_samples | 763 | 763 | MATCH |
| n_probes | 321,174 | 321,174 | MATCH |
| clock probes matched | 270 | 270 | MATCH |
| ESSI_v2 mean | 49.90 | 48.97 | MATCH |
| ESSI_v2 sd | 11.41 | 10.37 | MATCH |
| H_Instability | 6.11 | 6.08 | MATCH |
| **H_ESSI_v2** | **200.72** | **311.86** | **MISMATCH** |
| **H_CancerScore** | **248.26** | **414.56** | **MISMATCH** |
| **DNAmAge_clipped_mean** | **27.86** | **9.28** | **MISMATCH** |

## Two independent causes

**CancerScore used a far broader promoter panel.** Cell 2 found 233 oncogene and 419
TSG promoter probes; Methods 1.3 reports 4/38 and 3/43 on this array, and 165/289
actually contributed. The resulting CancerScore distribution is unrecognisable:
mean -0.068, range -0.159 to -0.006, against the published -0.1485 spanning -0.598 to
0.299. Narrow `PROMOTER_CTX` (TSS200 only is the obvious first try) until
`H_CancerScore` lands near 414.56.

**DNAmAge is roughly three times too high.** Two candidates, and they are not
exclusive:

1. Cell 2 overrides the pre-registered intercept with whatever it reads from the file,
   and printed `intercept read from file: 0.695507258`. Methods 1.3 states
   **-0.6719161498**. The two differ in sign as well as magnitude. 0.695507258 is the
   value in Horvath's published coefficient table, so Methods and the file disagree and
   one of them is wrong - see `docs/OPEN_ITEMS.md` item 8.
2. The Horvath clock expects BMIQ normalisation against a gold-standard reference, and
   the 83 clock probes absent from this array should be imputed from Horvath's
   gold-standard means. The rebuild applies coefficients to raw betas and fills missing
   probes with the cohort probe mean. Its own header acknowledges this.

## How we know NB14 v2 used this file

Kruskal-Wallis H scales roughly linearly with n, and a 5-fold test split is n = 763/5:

| quantity | NB11R full-sample / 5 | NB14 v2 held-out |
|---|---|---|
| CancerScore | 49.65 | 50.36 |
| DNAmAge | 31.58 | 33.43 |
| a priori (ESSI_v2) | 40.14 | 41.76 |

All three line up. The manuscript's own values scale the other way: CancerScore
83.24 x 5 = 416.2 against the gate's expected 414.56, and the a priori index
63.10 x 5 = 315.5 against 311.86.

**Conclusion:** the manuscript's medulloblastoma numbers come from the original ESSI
file with the narrow panel and are the ones to report. NB14 v2's medulloblastoma row
was computed on this gate-failed rebuild and has been reverted out of v20.

## Provenance correction (2026-12-24)

The gate-passing run is `notebooks/NB11R_rebuild_ESSI_v2_COLAB_v2.ipynb`
(9 of 9 MATCH; H_CancerScore 414.556 against an expected 414.56 +/- 35).
`NB11R_verification_gate.csv` now carries that run's values.

Two earlier runs that FAILED the gate have been moved to `superseded/`:
they reported H_CancerScore 248.258 and 290.294 respectively, and differ
from each other and from the gate-passing run. They are retained only as a
record of the panel-reconstruction attempts and must not be used.

MISSING ARTEFACT: the gate-passing run wrote its per-sample table to
  MyDrive/Meth3DNet_TCGA/NB11R_ESSI_v2_rebuild/ESSI_v2_per_sample_WITH_SUBTYPE.csv
That file has not been copied into this repository. Table 8 and Figures 6-7
cannot be rebuilt until it is. No re-analysis is required -- only the download.
