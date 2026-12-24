# NB20 — benchmark against simpler methods (run 2026-12-23)

**Supersedes the earlier chr1-only run on both counts: three chromosomes instead of one,
and MethNet retrained in-session instead of compared against an archived value.**

## Design

| | |
|---|---|
| chromosomes | chr1, chr19, chr21 |
| windows | 300,000 subsampled per chromosome, pooled to 900,000 |
| split | 405,000 H1 train, 45,000 H1 val, 450,000 IMR90 test |
| masking | target CpG zeroed + 40% of window positions; verified 0.00% centre non-zero |
| visible positions | 11.7 of 21 |
| MethNet | 60 epochs max, patience 8, 3 seeds, retrained in this session |

Each chromosome was subsampled and split on its own four sample blocks **before** pooling.
This matters: the H1/IMR90 block boundaries are per-chromosome, so pooling first would mix
cell types across the train/test divide and silently destroy the cross-cell-type design.

## Result

| rank | method | r | Spearman | R² | MAE |
|---|---|---|---|---|---|
| 1 | gradient boosting, tuned | 0.8895 | 0.8837 | 0.7902 | 0.0875 |
| 2 | gradient boosting, default | 0.8848 | 0.8794 | 0.7815 | 0.0909 |
| — | **MethNet (this session)** | **0.8834 ± 0.0054** | — | — | — |
| 3 | inverse-distance weighted | 0.8480 | 0.8209 | 0.7153 | 0.1186 |
| 4 | nearest visible CpG | 0.8265 | 0.8101 | 0.6662 | 0.0966 |
| 5 | ridge, window + architecture | 0.8086 | 0.7875 | 0.6471 | 0.1420 |
| 6 | ridge, window only | 0.8079 | 0.7865 | 0.6476 | 0.1416 |
| 7 | window mean (visible) | 0.7989 | 0.7610 | 0.6360 | 0.1384 |
| 8 | global mean | 0.0000 | 0.0000 | −0.1535 | 0.2530 |

MethNet seeds: **0.8910, 0.8800, 0.8792**. Early stopping at epochs 29 and 26 for the first two.

## Verdict against the pre-registered rule

Thresholds fixed in Cell 0 before any number was seen, stated on MethNet's advantage over the
best baseline: ≥ 0.02 decisive, 0.005–0.02 marginal, < 0.005 a simpler method suffices.

Advantage = **−0.0061** → **A SIMPLER METHOD SUFFICES.**

## How to report it: equivalence, not defeat

The −0.0061 margin is smaller than MethNet's own seed-to-seed SD of 0.0054, and MethNet's best
seed (0.8910) **exceeds** the tuned gradient-boosted value (0.8895). The two methods are
statistically indistinguishable on this task.

That is the defensible claim, and it is both more accurate and more robust than "gradient
boosting wins" — it does not depend on which side of zero the margin happens to fall. The
pre-registered outcome is unchanged either way: an advantage that is negative *or*
indistinguishable from zero is below 0.005, so the architecture is not earning its cost.

## Two secondary findings

**The architecture null reproduces in a linear model.** Ridge with the eight Hi-C columns
reaches 0.8086 against 0.8079 without them: **+0.0007**. The result sits in the features, not
in any particular model class. (The earlier chr1-only run gave −0.000017; both are zero to
within noise.)

**Pooling chromosomes costs the linear model, not the interpolators.** Ridge falls from 0.8489
on chr1 alone to 0.8079 across three, while inverse-distance weighting is essentially unchanged
(0.8480 against 0.8487). One set of global linear coefficients cannot serve three chromosomes
with different methylation regimes; a local interpolator needs no global parameters. This
widens MethNet's margin over the linear baseline from 0.036 to 0.0755 — the one respect in
which extending the benchmark favours the model.

## What this does not establish

Every method here trains on H1 and tests on IMR90. None is evaluated on a third cell type, so
neither MethNet nor any baseline has been shown to generalise beyond this pair. NB16's spatial
holdout remains the other outstanding validation.
