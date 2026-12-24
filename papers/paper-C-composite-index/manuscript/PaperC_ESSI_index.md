# Fitted weights outperform a priori weights in a composite epigenetic index, but the margin is smaller than the construction history suggests

Neetu Singh

Molecular Biology, Centre for Advance Research, King George's Medical University, Lucknow 226003, Uttar Pradesh, India

Correspondence: neetusingh@kgmcindia.edu

ORCID: 0000-0002-5919-655X

---

## Abstract

Composite epigenetic indices — weighted combinations of methylation-derived components such as epigenetic age, instability and oncogene/tumour-suppressor balance — are commonly assembled with a priori weights chosen by the investigator. We asked whether such weights can be justified, using an Epigenetic Senescence Susceptibility Index (ESSI) built from three components: Horvath-clock epigenetic age, a rank-composite epigenetic instability measure, and a promoter-panel CancerScore. In a medulloblastoma cohort (n = 763; Cavalli et al., 2017) and in TCGA pan-cancer data (n = 9,367 across 33 cancer types), we compared a priori weights, data-fitted weights, and each component alone, under repeated cross-validation with all evaluation on held-out folds. Fitted weights outperform both (Table 3, Figure 3): in medulloblastoma, held-out Kruskal–Wallis H = 91.01 ± 6.03 against 83.24 ± 7.44 for the best single component and 63.10 ± 7.77 for the a priori index, winning 100% of 100 folds (Wilcoxon p = 3.9×10⁻¹⁸); in TCGA, 704.10 ± 22.32 against 688.67 ± 23.13 and 561.57 ± 28.65, winning 86% and 100% of 50 folds respectively. Label-permutation nulls confirm the harness carries no leakage: fitted-index separation collapses to the theoretical chance level in both cohorts (3.00 ± 0.68 against E[H] = 3; 32.16 ± 2.46 against E[H] = 32), and the observed fitted-minus-best-component margins exceed all 200 permuted values in each (Table S2, Figure 4). The honest reading, however, is that the margin over the *best single component* is modest — +7.77 and +15.43 — while the margin over the a priori index is large. The practical conclusion is not that fitted indices are powerful but that investigator-chosen weights are poor, and that a single well-chosen component is nearly as good as any weighting. We also document the index's reconstruction history in full, including a superseded four-component version containing an algebraically redundant component, because that history materially changes the reported values.

**Keywords:** DNA methylation, composite index, epigenetic age, cross-validation, permutation null, medulloblastoma, TCGA, reproducibility

---

## Introduction

Composite indices are widespread in epigenetic epidemiology. An investigator computes several methylation-derived quantities — epigenetic age acceleration, a measure of variability, a cancer-associated probe panel — and combines them into a single score with weights chosen on biological grounds. The resulting index is then evaluated for association with a grouping of interest.

This design has a structural weakness that is rarely tested. The weights are a free parameter chosen before the data are seen, but they are almost never compared against two obvious alternatives: weights fitted to the data, and simply using the best component alone. Without those comparisons, a significant association tells us that *something* in the component set separates the groups, not that the index is a useful construction.

We ran both comparisons. The index under test, ESSI, combines three components: C1, Horvath-clock epigenetic age (Horvath, 2013); C2, a rank-composite epigenetic instability score built from per-probe variance and entropy; and C3, a CancerScore computed as the difference between tumour-suppressor and oncogene promoter panel scores. We evaluated it in medulloblastoma against molecular subgroup (Cavalli et al., 2017) and in TCGA against cancer type.

We report three things: that fitted weights beat a priori weights decisively; that they beat the best single component only modestly; and that the whole analysis required reconstructing the index from its components, which revealed construction defects in the published version that changed every reported value. The third is not incidental. We give it a section because it is the kind of finding that composite-index papers systematically do not report, and because it determines how much weight the first two findings can bear.

---

## Materials and Methods

### Cohorts

The medulloblastoma cohort was GSE85212 (n = 763; Cavalli et al., 2017), with molecular subgroup labels taken from the series metadata and joined per sample: Group4 326, SHH 223, Group3 144, WNT 70 (Table 1). Label provenance was verified explicitly — subgroup labels change 507 times across 763 consecutive rows, consistent with a genuine per-sample join rather than block assignment by row position. We state this because an earlier analysis script in this project assigned subgroups positionally, producing correct group sizes with labels unrelated to samples; that script was discarded, and the check is reported so a reader can see the error was excluded rather than assumed absent.

TCGA pan-cancer 450K data comprised 9,854 samples, of which 9,367 had recoverable cancer-type labels across 33 types.

### Components

**C1, epigenetic age.** Horvath clock (Horvath, 2013), 270 of 353 clock probes matched in this probe set. Values were clipped at the 1st and 99th percentiles (16 of 763 samples clipped in medulloblastoma), giving a clipped mean of 9.28 years. C1 is constant in TCGA — a documented limitation of the clock in that data distribution — and is dropped as degenerate there, leaving C2 and C3 plus a fourth TCGA-specific component, C4.

**C2, epigenetic instability.** The mean of the percentile ranks of per-probe variance and per-probe Shannon entropy, giving a unitless rank-composite.

**C3, CancerScore.** `tsg_score − onco_score` over a promoter panel of 38 oncogene and 43 tumour-suppressor CpGs, of which 4 and 3 respectively matched the array probe set. Probe coverage is therefore low, and C3 should be regarded as exploratory on that basis. The score is not taken in absolute value; see the reconstruction section.

Components were min–max normalised to [0,1].

### Index weighting and evaluation

Three weightings were compared: a priori weights chosen on biological grounds; weights fitted by linear discriminant analysis to maximise group separation; and each component alone.

All evaluation is on held-out folds. Medulloblastoma used 5-fold cross-validation × 20 repeats (100 held-out folds); TCGA used 5-fold × 10 repeats (50 folds). Group separation was measured by the Kruskal–Wallis H statistic computed on held-out samples only. Fold-wise differences were tested by Wilcoxon signed-rank.

Two properties of this setup matter for interpretation. Kruskal–Wallis H is rank-based and therefore invariant to monotone per-column rescaling, and LDA is affine-equivariant; consequently per-column rescaling can change only a weighted sum, never any single component's H. Second, H grows approximately linearly with n, so a 5-fold held-out H is approximately one fifth of the corresponding full-sample value. Both facts were used as internal consistency checks.

### Permutation null

Group labels were permuted 200 times per cohort, with the entire fit-and-evaluate pipeline repeated within each permutation. Two statistics were recorded: the held-out H of the fitted index, and the difference between the fitted index and the best single component. Under the null, H should approach the theoretical chance level E[H] = k − 1 for k groups. Empirical p-values are (r + 1)/(n + 1) and are bounded below by 1/201 = 0.004975 (Phipson and Smyth, 2010).

The comparator is a maximum over components, so the permuted difference is centred below zero rather than at zero; the test is therefore conservative with respect to its own null.

### Verification gate

Because the index required reconstruction (below), the rebuilt pipeline was gated against nine statistics of the original run before any downstream analysis was permitted: sample count, probe count, matched clock probes, index mean and standard deviation, and the Kruskal–Wallis H of the index and of each component (Table S1). All nine matched, including the component most sensitive to panel composition (H_CancerScore 414.556 against an expected 414.56).

### Code and data availability

Notebooks (NB11R, NB14, NB18), the per-sample component table (Supplementary Data S1), the recovered CancerScore panel (Table S3) and figure scripts are archived at [repository URL and archived DOI to be inserted].

---

## Results

### Index behaviour in medulloblastoma

The three-component index separates the four molecular subgroups strongly: Kruskal–Wallis H = 311.86, p = 2.7×10⁻⁶⁷, with subgroup means of WNT 62.1, SHH 55.3, Group3 43.3 and Group4 44.4 (Table 2, Figure 1A). Median index value is 47.8 and the top-tertile threshold 51.3. The high-index tertile is occupied unevenly: WNT 90%, SHH 61%, Group3 16%, Group4 10%, against 33.3% expected under random assignment (Figure 2D).

Component structure is clean. The largest off-diagonal component correlation is 0.34 (C1 against C3), so no component is redundant with another (Figure 2E). As expected for an index evaluated against its own inputs, the index correlates with each component — C1 r = +0.733, C2 r = +0.545, C3 r = +0.613 (Figure 2A–C). These correlations are circular by construction and are reported descriptively only; they are not validation.

### Fitted weights beat a priori weights decisively

In medulloblastoma, the fitted index achieves a held-out H of 91.01 ± 6.03 against 63.10 ± 7.77 for the a priori index — a margin of +27.91, winning 100% of 100 folds (Table 3, Figure 3). In TCGA the margin is +142.53 (704.10 ± 22.32 against 561.57 ± 28.65), again winning 100% of folds.

The fitted weights explain why. In medulloblastoma they are C1 +0.263, C2 +0.085 and C3 +0.652: the CancerScore component, which carries low probe coverage and which we flagged as exploratory, receives by far the largest fitted weight. In TCGA the axis carrying the largest a priori weight receives the smallest fitted magnitude, and vice versa. The a priori weighting was, in both cohorts, close to inverted relative to what the data support.

### But the margin over a single component is modest

The comparison that matters more is against the best single component, and here the picture is different. In medulloblastoma the fitted index achieves 91.01 ± 6.03 against 83.24 ± 7.44 for CancerScore alone — a margin of +7.77. In TCGA, 704.10 ± 22.32 against 688.67 ± 23.13 for C4 alone — +15.43, winning 86% of folds rather than 100% (Table 3).

In relative terms the fitted index improves on the best component by 9.3% in medulloblastoma and 2.2% in TCGA. These margins are real — they are statistically secure, as the permutation analysis below establishes — but they are small relative to what the whole index construction implies. A reader deciding whether to build a composite index should weigh a 2–9% gain over simply using one well-chosen component against the additional complexity, the additional assumptions, and the risk of construction error documented below.

Epigenetic instability alone is not significant in medulloblastoma (H = 3.31 ± 2.19), despite carrying substantial a priori weight.

### The permutation nulls confirm the harness

Under label permutation, held-out separation of the fitted index collapses to chance in both cohorts (Table S2, Figure 4). In medulloblastoma the permuted fitted H is 3.00 ± 0.68 with a maximum of 5.56, against the theoretical E[H] = k − 1 = 3 for four subgroups and an observed 91.01. In TCGA it is 32.16 ± 2.46 against E[H] = 32 for 33 types and an observed 704.10. The agreement with theory to two significant figures in both cohorts is strong evidence that the cross-validation harness carries no leakage.

The claim itself survives. In medulloblastoma, the observed fitted-minus-best-component difference of +7.77 exceeds all 200 permuted values, whose mean is −0.62 ± 0.62 with a maximum of +0.99 — roughly eight times smaller than the observed difference. In TCGA the observed +15.43 exceeds all 200 permuted values (mean −1.79 ± 2.01, maximum +7.29). Empirical p = 0.005 in both, which is the resolution floor for 200 permutations and should be read as "p ≤ 0.005" rather than as a point estimate.

Two features confirm the null behaves as theory requires. The permuted difference is centred below zero, as expected when the comparator is a maximum over components, so the test is conservative. And the identity of the winning component rotates at random under permutation — in TCGA, C3 69 times, C2 66 and C4 65 of 200 — as it must when no component carries signal.

### Reconstruction history, and why it changes the numbers

The analyses above required rebuilding the index from its components, because the per-sample component table from the original run was not recoverable. We report the reconstruction in full.

Three successive rebuild attempts failed the verification gate, returning H_CancerScore values of 248.26, 290.29 and 290.29 against an expected 414.56. The fourth passed on all nine statistics (Table S1). The difference was the composition of the promoter panel: the recovered 38-oncogene / 43-tumour-suppressor panel (Table S3) matches 4 and 3 probes respectively in this array set, and reproducing those exact counts was the discriminating check.

The rebuild also exposed two defects in the published medulloblastoma index.

First, the published version had four components, of which one was algebraically redundant: C4 = 1 − C2, correlating at r = −1.00. A component that is an exact affine function of another contributes no information and distorts any weighting applied to the set. The corrected index has three components with a largest off-diagonal correlation of 0.34.

Second, the CancerScore was taken in absolute value in the published version. The corrected version does not, since the sign is interpretable — high values indicate tumour-suppressor silencing with oncogene activation.

The consequences are not marginal. Every reported value changes, and the subgroup rank order inverts. The superseded four-component index gave H = 16.56 with subgroup means WNT 33.0, SHH 40.1, Group3 40.9 and Group4 42.6 — WNT lowest. The corrected index gives H = 311.86 with WNT highest at 62.1 and Group4 lowest at 44.4. The high-tertile occupancy likewise inverts, from WNT 16% / Group4 36% to WNT 90% / Group4 10%.

We draw no biological inference from either ordering, and none elsewhere in this work depends on it. The reason for reporting the inversion prominently is methodological: a composite index containing a redundant component produced not merely attenuated but *reversed* subgroup ordering, while remaining statistically significant throughout. Significance did not signal the defect. Only reconstruction did.

---

## Discussion

Three conclusions follow, in decreasing order of confidence.

Investigator-chosen weights were substantially worse than fitted weights in both cohorts, by +27.91 and +142.53 in held-out H, winning 100% of folds in each. In both cases the fitted solution was close to the inverse of the a priori one. This is the most secure finding, and it is a caution against reporting a priori-weighted composite indices without a fitted comparison.

Fitted weights beat the best single component by a modest margin — +7.77 and +15.43, or 9.3% and 2.2% relative. The margins are statistically secure against permutation, but they are small. A composite index is not obviously worth its complexity when one component captures most of the separation.

Reconstruction revealed defects that significance testing could not. The redundant component and the absolute-value error survived publication of the original analysis, and the index remained highly significant with both present. We regard the implication as general: for composite indices, component-level audit — pairwise correlations among components, and comparison of the index against each component alone — should be routine, and neither is costly.

Several limits apply.

The CancerScore component matches only 4 oncogene and 3 tumour-suppressor probes in this array set. It receives the largest fitted weight in medulloblastoma, so the leading result rests on a component with thin coverage. This is the most important limitation of the paper and the clearest target for replication on a platform with better coverage.

C1 is constant in TCGA and is dropped there, so the two cohorts do not test the same index.

The permutation p-values are at their resolution floor (0.005 for 200 permutations) and should be read as bounds, not estimates. A 1,000-permutation run would lower the floor to 0.001.

Age acceleration by index tier, reported in an earlier version, cannot be recomputed: per-sample chronological age is not present in the released component table. It is omitted rather than carried forward from the superseded run.

All evaluation is of group separation, not of outcome. The index has not been tested against survival, treatment response, or any prospective endpoint, and no therapeutic or prognostic inference should be drawn from it. An earlier version of this work included a therapy-stratification schematic; it has been removed, since no treatment cohort, survival analysis or drug-response dataset supports such an inference.

---

## Figures

**Figure 1.** ESSI overview (n = 763). (A) Index distribution by molecular subgroup (Kruskal–Wallis H = 311.9, p = 2.7×10⁻⁶⁷), with the median and top-tertile threshold marked. (B) Mean component profile by subgroup. (C) Summed component means by subgroup.

**Figure 2.** Component concordance. (A–C) Index against each of its three components (r = +0.733, +0.545, +0.613); circular by construction and descriptive only. (D) High-index tertile occupancy by subgroup against the 33.3% expectation. (E) Component correlation matrix; largest off-diagonal |r| = 0.34. (F) Index distribution.

**Figure 3.** Data-fitted index weights with held-out validation. Held-out Kruskal–Wallis H for the fitted index, the a priori index and each individual component.

**Figure 4.** Label-permutation null. Observed held-out H and observed fitted-minus-best-component difference against 200 permutations, per cohort.

## Tables

**Table 1.** Medulloblastoma cohort characteristics (GSE85212, n = 763).

**Table 2.** Index statistics by molecular subgroup: n, mean, SD, median, high-tertile occupancy and mean component values.

**Table 3.** Fitted index with held-out validation: fitted H, best-component H, difference, folds won, Wilcoxon p and margin over the a priori index, for both cohorts.

**Supplementary Table S1.** Nine-statistic verification gate for the rebuilt index.

**Supplementary Table S2.** Permutation-null summary for both cohorts.

**Supplementary Table S3.** Recovered CancerScore promoter panel (38 oncogene, 43 tumour-suppressor CpGs).

**Supplementary Data S1.** Per-sample component table (n = 763).

---

## References

Cavalli, F.M.G., Remke, M., Rampasek, L., Peacock, J., Shih, D.J.H., Luu, B., Garzia, L., Torchia, J., Nor, C., Morrissy, A.S., et al. (2017). Intertumoral heterogeneity within medulloblastoma subgroups. Cancer Cell 31, 737–754.

Hannum, G., Guinney, J., Zhao, L., Zhang, L., Hughes, G., Sadda, S., Klotzle, B., Bibikova, M., Fan, J.-B., Gao, Y., et al. (2013). Genome-wide methylation profiles reveal quantitative views of human aging rates. Molecular Cell 49, 359–367.

Horvath, S. (2013). DNA methylation age of human tissues and cell types. Genome Biology 14, R115.

Jones, P.A. (2012). Functions of DNA methylation: islands, start sites, gene bodies and beyond. Nature Reviews Genetics 13, 484–492.

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., et al. (2011). Scikit-learn: machine learning in Python. Journal of Machine Learning Research 12, 2825–2830.

Phipson, B., and Smyth, G.K. (2010). Permutation P-values should never be zero: calculating exact P-values when permutations are randomly drawn. Statistical Applications in Genetics and Molecular Biology 9, Article 39.

Virtanen, P., Gommers, R., Oliphant, T.E., Haberland, M., Reddy, T., Cournapeau, D., Burovski, E., Peterson, P., Weckesser, W., Bright, J., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. Nature Methods 17, 261–272.

Zhou, W., Laird, P.W., and Shen, H. (2017). Comprehensive characterization, annotation and innovative use of Infinium DNA methylation BeadChip probes. Nucleic Acids Research 45, e22.
