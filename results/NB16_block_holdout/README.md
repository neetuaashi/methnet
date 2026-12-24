# NB16 — split-scheme comparison, complete (run 2026-12-24)

**The last outstanding analysis. Leave-one-chromosome-out has now run for the first time.**

chr1, chr19 and chr21; 300,000 windows per chromosome, strided so genomic contiguity is preserved;
identical model, epoch budget and subsample to the NB15 ablation and the NB20 benchmark.
`HIC_DIM` inferred from the data as 8 (real Hi-C), with the 40-column proxy refused outright.

## Result

| chromosome | random | block | leave-one-out |
|---|---|---|---|
| chr1 | 0.9025 ± 0.0021 | 0.8616 ± 0.0621 | 0.9102 |
| chr19 | 0.9157 ± 0.0006 | 0.8762 ± 0.0450 | 0.9218 |
| chr21 | 0.8723 ± 0.0014 | 0.8636 ± 0.0236 | 0.8788 |
| **mean** | **0.8968 ± 0.0223** | **0.8671 ± 0.0079** | **0.9036 ± 0.0223** |

The ± on the per-chromosome random and block rows is across the five splits within that
chromosome; on the mean row it is across the three chromosome means. These are different
quantities and should not be compared with each other.

- random − block = **+0.0297**, a 3.4% inflation. Supersedes the chr1-only figure of 4.7%.
- leave-one-out − random = **+0.0068**, and positive on all three chromosomes.

## The leave-one-out result, stated carefully

Withholding an entire chromosome does not degrade prediction. Leakage is impossible across a
chromosome boundary, so this is the strongest generalisation statement the design supports.

**But it is not a matched-budget comparison.** The leave-one-out arm trains on two chromosomes
(600,000 windows) against the random split's 240,000 — roughly 2.5 times the data. The margin is
also strikingly consistent across chromosomes: +0.0077, +0.0061, +0.0065, a range of 0.0016. That
consistency fits a training-set-size effect far better than it fits any property of the individual
chromosomes.

So the claim is **the absence of chromosome-level leakage**, not a gain from withholding a
chromosome. Reported that way in the manuscript.

## Why the block arm is harsher than the chromosome arm

A held-out 5 Mb block is one contiguous stretch. Its across-split SDs — 0.0621, 0.0450, 0.0236 —
against 0.0006 to 0.0021 for random splits on the same chromosomes show that some blocks are far
harder than others. Random splits are mutually equivalent; contiguous blocks sample genuinely
different genomic territory, so accuracy is **not uniform along the genome** and a single summary
figure hides that. A whole chromosome averages over all its territory and returns to the mean.

The block scheme also removes two kinds of leakage at once, because excluding a coordinate range
removes it from all four sample blocks: spatial proximity, and the same locus appearing in training
as one cell type and in test as the other. The 0.030 reduction is an upper bound on either alone.

## The block size is adequate, by the notebook's own criterion

Methylation autocorrelation on chr1:

| lag | r |
|---|---|
| 100 bp | 0.5214 |
| 500 bp | 0.4065 |
| **1,000 bp** | **0.2498** |
| 5,000 bp | 0.0669 |
| 10,000 bp | 0.0479 |
| 100,000 bp | 0.0143 |

Half-decay length **1,000 bp**. The pre-registered rule required the block to exceed ten times
that, i.e. 10 kb; the 5 Mb block exceeds it by three orders of magnitude. The block split is not
contaminated by autocorrelation, so its gap against random splitting is a real effect rather than
residual leakage.

## Closes an archival gap

The manuscript previously reported chr1 block-holdout figures with **no `results/NB16_*`
directory** backing them. Both the block and leave-one-out outputs are now archived here, and
`tables/Supplementary_Table_S6_autocorrelation.csv` and
`tables/Supplementary_Table_S7_split_schemes.csv` carry the underlying numbers.

## What this does not establish

All three schemes pool both cell types on each side of the split, so none of them is a
cross-cell-type test — that is the ablation's and the benchmark's design, not this one's. And three
chromosomes at 300,000 windows is not genome-wide.
