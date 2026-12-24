# Canonical figure archive

Every figure produced by this project, under the naming used by the combined v20 analysis.

`papers/*/figures/` holds the **renumbered** copies as each manuscript cites them (Paper A
Figure 1-4 + S1-S2, Paper B Figure 1-6 + S1-S2, Paper C Figure 1-4). The files here are the
same images under their original names; the papers are the authority on numbering.

| archive name | appears as |
|---|---|
| `Figure_01_Genome_prediction_accuracy` | Paper A Figure 1 |
| `Fig_NB15_architecture_ablation` | Paper A Figure 2 |
| `Fig_NB16_split_schemes` | Paper A Figure 3 |
| `Fig_NB20_benchmark` | Paper A Figure 4 |
| `Fig_S6_MSE_by_chromosome` | Paper A Supplementary Figure S1 |
| `Fig_S7_autocorrelation` | Paper A Supplementary Figure S2 |
| `Figure_04_DMB_variance_replication` | Paper B Figure 1 |
| `Fig_NB17_matched_background` | Paper B Figure 2 |
| `Figure_02_Instability_landscape` | Paper B Figure 3 |
| `Figure_03_Independence_of_epigenetic_axes` | Paper B Figure 4 |
| `Fig_NB02_dmb_compartment_rebuilt` | Paper B Figure 5 |
| `Figure_05b_Structural_overlap_11_comparisons` | Paper B Figure 6 |
| `Figure_05a_GSE186599_sample_composition` | Paper B Supplementary Figure S1 |
| `Figure_05c_HiC_feature_density_by_window` | Paper B Supplementary Figure S2 |
| `Figure_06_ESSI_overview` | Paper C Figure 1 |
| `Figure_07_ESSI_correlations` | Paper C Figure 2 |
| `Figure_08_Fitted_weights_heldout_validation` | Paper C Figure 3 |
| `Fig_NB18_permutation_null` | Paper C Figure 4 |

## Not cited by any paper

`Fig_S1_DNAmAge_distribution_and_acceleration`, `Fig_S2_Cancer_epigenetic_signature`,
`Fig_S3_DNA_damage_landscape`, `Fig_S4_OGTSG_methylation_heatmap`, `Fig_S5_OGTSG_volcano_plot`.

These were produced for the combined analysis and are retained for completeness. S4 and S5 depend
on oncogene/tumour-suppressor coordinate annotation whose genome build has not been verified
(see `docs/OPEN_ITEMS.md`); no claim in any paper rests on them.

## Superseded

`superseded/` holds `Fig_NB20_benchmark_chr1only_SUPERSEDED.png` — an earlier chr1-only benchmark
giving MethNet 0.8849 against gradient boosting 0.8929. The current three-chromosome run gives
0.8834 +/- 0.0054 against 0.8895. Retained so the change is auditable; not for citation.

`Fig_NB02_dmb_architecture` is the original four-panel NB02 figure. Its first panel has overlapping
x-axis tick labels, which is why `Fig_NB02_dmb_compartment_rebuilt` was produced from the same
results file for Paper B.
