# NB14 archived per-fold outputs

## Which run is canonical

**`NB14_fitted_weights_COLAB_v2.ipynb`** (in `../../notebooks/`). It is the only
version that ran both cohorts to completion, it carries the component-scale audit, and
it scores the a priori index on the min-max normalised components as Methods 1.11
defines them rather than on fold-standardised columns.

Superseded versions are in `notebooks/superseded/`:

| file | what happened |
|---|---|
| `NB14_fitted_weights_COLAB_v1.ipynb` | ran TCGA only; a priori index computed on the StandardScaler output, giving 531.21 instead of 561.57 |
| `NB14_fitted_weights_KAGGLE.ipynb` | identical code; failed at Cell 0 (neither cohort CSV present on Kaggle) and produced no output |

## The a priori column, settled

| run | a priori H | fitted - a priori |
|---|---|---|
| v1, scored on fold-standardised columns | 531.21 +/- 29.79 | +172.89 |
| **v2, scored on min-max components (correct)** | **561.57 +/- 28.65** | **+142.53** |

`fitted`, `C2`, `C3` and `C4` are bit-identical between the two. Only the a priori
column moves, which is the expected signature: Kruskal-Wallis H is rank-based and so
invariant to monotone per-column rescaling, and LDA is affine-equivariant, so
standardising the columns can change nothing except the fixed-weight sum.

v2's component-scale audit confirms the premise directly: all components span exactly
[0,1] in both cohorts, so the min-max definition is the one the data satisfy.

`foldwise_H_tcga.csv` here is the v2 output. `foldwise_H_tcga_v1_SUPERSEDED.csv` is
kept only so the discrepancy is auditable.

## Medulloblastoma

`foldwise_H_medulloblastoma.csv` and `fitted_weights_medulloblastoma.csv` are the v2
outputs, 100 folds, and they are what v20 of the manuscript reports:

| | value |
|---|---|
| fitted | 53.66 +/- 7.24 |
| C3 CancerScore | 50.36 +/- 6.31 |
| a priori | 41.76 +/- 7.99 |
| C1 DNAmAge | 33.43 +/- 7.80 |
| C2 Instability | 3.31 +/- 2.19 (not significant) |
| fitted - best component | +3.29, 76% of folds, Wilcoxon p = 5.3e-10 |
| fitted - a priori | +11.89, 99% of folds |
| fitted weights | C1 0.316, C2 0.057, C3 0.627 |

v19 of the manuscript reported 91.01 / 83.24 / +7.77 / 100% / 3.9e-18 for this cohort.
Those came from an earlier run that is not reproduced by any archive here, and have
been replaced. Note that the v2 notebook's own header still claims it "reproduces the
published numbers exactly (medulloblastoma fitted H=91.01)" - that claim is stale and
contradicted by its own output. Fix the header before publishing.
