# NB17 — is the DMB variance enrichment a mean–variance artefact?

TCGA, 9,854 samples. 1,000 matched resamples, matching coverage 100%.

| scale | naive (hi vs lo) | matched fold | 95% CI | excludes 1 | effect retained |
|---|---|---|---|---|---|
| beta | 1.3011 | 1.1429 | 1.1365–1.1489 | yes | 47.5% |
| M-value | 1.1788 | 1.1777 | 1.1696–1.1856 | yes | **99.4%** |

Recomputed here from `matched_fold_distribution.csv` (the 1,000 raw draws): mean, SD and
percentile interval reproduce the summary row to six decimals, and **every one of the
1,000 draws exceeds 1** on both scales (beta minimum 1.1342, M minimum 1.1641).

The M-value row carries the argument. M-values are the variance-stabilised scale, and
on it matching on mean β changes the estimate by 0.1%. The confound is real on the beta
scale — it eats half the naive effect — and essentially absent on the scale designed to
remove it.

## By CpG-island context (beta scale; all four intervals exclude 1)

| context | n high | matched fold | 95% CI | M-value fold |
|---|---|---|---|---|
| Island | 4,970 | 1.075 | 1.060–1.093 | 1.107 |
| Shore | 4,343 | 1.144 | 1.128–1.161 | 1.180 |
| Shelf | 1,660 | 1.258 | 1.230–1.287 | 1.307 |
| OpenSea | 16,376 | 1.151 | 1.144–1.158 | 1.190 |

Weakest in islands, strongest in shelves — the expected ordering if the effect tracks
open, late-replicating chromatin rather than promoter CpG islands.

## Which summary statistic 1.359 is

`fold_statistic_sweep.csv` settles it: of eight candidates only the **ratio of medians**
returns 1.3586 ≈ the published 1.359. The ratio of means on the same two groups is
1.3011. Trimmed means give 1.333–1.345, geometric means 1.762, the ratio of SDs 1.141.
Both conventions are legitimate; Methods §1.14 states which is cited where.

## Files

`matched_background_results.csv`, `matched_background_by_context.csv`,
`fold_statistic_sweep.csv`, `matched_fold_distribution.csv` (1,000 draws),
`probe_stats_tcga.csv.gz` (396,065 per-probe mean/variance rows on both scales — the
input cache; regenerable by NB17 Cell 2 in ~20 min).

---

## Probe-QC mask: supplied 2026-12-24, and what it is likely to do

`450k_probe_mask.csv` is now in this directory, built from `HM450.hg19.manifest.tsv.gz`
(Zhou, Laird & Shen 2017, NAR 45:e22; hg19 manifest, 57 columns, `MASK_general` boolean).

| | |
|---|---|
| probes on the array | 485,577 |
| flagged `MASK_general` | **60,466 (12.45%)** |
| of those, present in the TCGA probe set | 24,275 |
| TCGA probe set size | 396,065 |
| **would be dropped from this analysis** | **24,275 (6.13%)** |

Component flags, for context: mapping 40,490; SNP (GMAF > 1%) 19,618; non-unique 30 bp 3' subsequence
16,546; Type I next-base switch 305; extension base 54.

**Upstream QC has already removed most flagged probes.** The array retains 81.6% of all probes in
the TCGA set but only 40.1% of the flagged ones — a 2.03-fold depletion. That is why the mask
removes 6.13% here rather than 12.45%.

**The mask is unlikely to overturn the result, and the direction is the reason.** In this dataset
the flagged probes are *less* variable than the rest, not more:

| | masked | retained | ratio |
|---|---|---|---|
| beta variance, mean | 0.018689 | 0.022628 | **0.826** |
| beta variance, median | 0.014678 | 0.018724 | 0.784 |
| M variance, mean | 1.389442 | 1.671860 | **0.831** |
| M variance, median | 1.033292 | 1.365232 | 0.757 |

The concern that defence 3 exists to answer is that cross-reactive and SNP-overlapping probes
inject spurious variance which could be generating the enrichment. Here they carry about 17% *less*
variance than the probes retained, so removing them raises rather than lowers the variance baseline.

**This is not the test, and it does not replace running it.** Whether the mask changes the matched
fold depends on whether flagged probes are differentially concentrated in the high-|Δβ| DMB group
relative to its matched background, which cannot be determined from per-probe statistics alone —
it needs `layerA_enrichment.csv` for DMB status and the Illumina manifest for island context,
neither of which is in this repository. What the table above establishes is a direction and a
magnitude: a 6% removal of below-average-variance probes is a small perturbation, and it would have
to act very selectively to move a matched fold of 1.178 with a CI of 1.170–1.186.
