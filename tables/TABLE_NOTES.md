# Table footnotes

Notes carried in the original CSVs as `NOTE` rows. They are kept here
rather than in the data files so the CSVs contain data only. Editorial
instructions to the author have been removed; see `../docs/OPEN_ITEMS.md`
for those.

## Table_05_TCGA_three_layer_validation.csv

- All layers computed on 9,854 TCGA samples spanning 33 cancer types.
- Layer A matched-background rows are newly computed and verified: all 105,451 probe variances reproduce the archived Layer A values to 4.5e-07.
- Layer C contradicts its own a priori hypothesis and must be reported as such, not folded into language implying confirmation.
- Per-chromosome breakdown in Supplementary Table S2: enrichment 0.79x (chr19) to 1.20x (chrX); concordance 29-52%, consistently at or below 50%, so the Layer C pattern is not driven by outlier chromosomes.

## Table_10_architecture_ablation.csv

- chr1, 300,000 of 5,796,876 windows, 3 seeds, cross-cell-type split (train H1, test IMR90).
- *Reproduction gate: full-model r = 0.8696 against Table 1 chr1 published 0.8848 (subsampling shortfall).*
- All twelve arms share one architecture, split and training schedule; an ablated branch contributes a zero vector of its normal width so the fusion layer keeps identical shape and parameter count.
- Model at hic_dim=8 has 118,017 parameters vs 122,113 documented at hic_dim=40; only the Hi-C encoder input width differs, so arms remain comparable across feature sources.
- *CONCLUSION: no architecture feature group exceeds the branch-removed baseline (0.8698). The cleanest architecture-only arm, compartment + insulation, gives 0.8690.*
- *OUTSTANDING: confirmation on further chromosomes and at full sample size.*

## Table_11_matched_background_variance.csv

- Matched background = non-DMB probes matched probe-for-probe on mean-beta stratum (20 bins) and CpG-island context; 1,000 resamples; CI = 95% percentile interval.
- Unmatched high vs low |dB| split at the published |dB| = 0.30 threshold (TCGA 27,349 / 78,102; medulloblastoma 17,478 / 54,649 of the 72,127 DMB probes present on that array subset).
- *CONFOUND DIRECTION: high-|dB| probes lie FURTHER from beta = 0.5 than low-|dB| probes in both cohorts (TCGA 0.069 vs 0.019; medulloblastoma 0.085 vs 0.057). Beta variance peaks at 0.5, so the arithmetic predicts LOWER variance in the high group. Observed is higher. The confound opposes the effect rather than creating it.*
- *SUBGROUP CAVEAT: all four medulloblastoma subgroups exceed 1 on both scales, so the enrichment is not an artefact of between-subgroup methylome heterogeneity. However the fold is perfectly inverse-ordered with subgroup sample size (Spearman = -1.00 across four groups). Per-probe variance is noisiest where n is smallest, so the RANKING must not be read as biology. To separate the two, subsample every subgroup to n = 70 and repeat. Report that all four exceed 1; do not rank them.*
- *REPRODUCTION GATE: all 105,451 TCGA DMB probe variances match the archived values to 4.5e-07.*
- *OUTSTANDING: cross-reactive and SNP-overlapping probe masks (Chen 2013; Zhou 2017) not applied.*

## Table_12_benchmark_baselines.csv

- chr1, 300,000 of 5,796,876 windows; identical features, split and masking to the ablation.
- Target CpG masked to zero in its own window plus 40% of window positions masked at random.
- MethNet was UNDER-TRAINED at 20 epochs (r = 0.8689); 60 epochs with early stopping give 0.8849. The Table 1 headline figure therefore understates the model. Ablation arms all used 20 epochs and remain internally comparable.
- Global mean gives a constant prediction, for which Pearson r is undefined; R2 and MAE reported.
- *ARCHITECTURE NULL REPRODUCED IN A LINEAR MODEL: ridge 0.848882 without vs 0.848865 with the eight architecture features (delta -0.000017).*
- Decision thresholds fixed before results were computed: >=0.02 decisive, <0.005 simpler method suffices.
- *OUTSTANDING: confirmation on a second chromosome and at full window count.*

