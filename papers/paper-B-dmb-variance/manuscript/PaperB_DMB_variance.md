# Differentially methylated blocks defined between embryonic stem cells and fibroblasts are sites of elevated methylation variance across tumour cohorts

Neetu Singh

Molecular Biology, Centre for Advance Research, King George's Medical University, Lucknow 226003, Uttar Pradesh, India

Correspondence: neetusingh@kgmcindia.edu

ORCID: 0000-0002-5919-655X

---

## Abstract

Hypomethylated blocks that coincide with lamina-associated domains show elevated methylation variability across cancers (Hansen et al., 2011; Berman et al., 2012). Those blocks were defined within cancer, which leaves open whether the variance is a property of the domains themselves or of the tumours in which they were identified. We defined differentially methylated blocks (DMBs) in a purely developmental contrast — H1 embryonic stem cells against IMR90 fetal lung fibroblasts (Lister et al., 2009) — using a within-arm permutation null, with no tumour data and no model-derived quantity entering the definition. These blocks nevertheless mark sites of elevated methylation variance in tumours. In TCGA pan-cancer 450K data (n = 9,854), probes in high-|Δβ| DMBs show 1.30-fold higher variance than low-|Δβ| probes (Table 2). The obvious objection is the mean–variance relationship of the beta distribution, which peaks near β = 0.5. We addressed it directly: against a background matched on mean beta, the enrichment is 1.143-fold (95% CI 1.137–1.149) on the beta scale and 1.178-fold (1.170–1.186) on the variance-stabilised M-value scale, both intervals excluding 1 (Table 3, Figure 2). The confound in fact runs against the finding — high-|Δβ| probes lie *further* from β = 0.5 than low-|Δβ| probes (0.069 against 0.019), so arithmetic predicts lower variance, and higher is observed. The enrichment holds within every CpG-island context separately (Island 1.075, Shore 1.144, Shelf 1.258, OpenSea 1.151; Table S4), strengthens when 24,275 problematic probes are masked (1.172 beta, 1.203 M), and replicates in eight independent tumour cohorts spanning six cancer types at 1.31- to 1.69-fold (Table 4). DMBs are also enriched in the B compartment in IMR90, on 23 of 23 chromosomes against a matched null, but not in H1 (Figure 5). We report two associated hypotheses that failed, including one whose predicted direction reversed. A developmentally defined block partition therefore predicts where tumour methylomes will be most variable.

**Keywords:** DNA methylation, methylation variance, differentially methylated blocks, chromatin architecture, TCGA, pan-cancer, medulloblastoma, negative results

---

## Introduction

Methylation variability in cancer is not uniformly distributed. Hansen et al. (2011) showed that large hypomethylated domains carry increased methylation variation across several cancer types, and Berman et al. (2012) showed that these domains correspond to nuclear lamina-associated regions and to the B compartment of Hi-C contact maps. Together these established that the cancer methylome's instability is spatially organised at the scale of megabase domains rather than individual CpGs.

A question left open by that work is one of direction. The domains in both studies were defined using cancer methylomes. If the same regions that are hypomethylated in tumours are also the most variable in tumours, the finding is important but partly self-referential: it describes a structure discovered in the data in which its consequence was then measured. The stronger claim — that a domain partition carries information about tumour variance independent of any tumour — requires that the partition be defined without tumour data.

We tested that stronger claim. Our blocks were defined entirely from a developmental contrast: H1 human embryonic stem cells against IMR90 fetal lung fibroblasts, two normal cell types from a single whole-genome bisulphite study (Lister et al., 2009). A 500-CpG window was called a differentially methylated block (DMB) when the difference in mean methylation between the two cell types exceeded the 99th percentile of a within-arm permutation null. No tumour sample, and no quantity derived from any predictive model, entered the definition.

We then asked whether these blocks mark regions of elevated methylation variance in tumours — in TCGA pan-cancer array data, in a medulloblastoma cohort, and in eight independent cohorts spanning six cancer types.

The principal threat to such a finding is statistical rather than biological. Variance of a beta-distributed variable is a deterministic function of its mean, maximal at β = 0.5 and vanishing at the boundaries (Du et al., 2010). Any probe set selected for differential methylation could be enriched for intermediate methylation and therefore show elevated variance for purely arithmetic reasons. We treat this confound as the central analytical problem of the paper rather than as a caveat, and report the finding primarily against a mean-matched background and on a variance-stabilised scale.

---

## Materials and Methods

### Block definition

Whole-genome bisulphite data for H1 and IMR90 came from GSE19418 (Lister et al., 2009): GSM429321 and GSM429322 for H1, GSM432687 and GSM432688 for IMR90. The two H1 tracks are byte-identical to one another, as are the two IMR90 tracks, so the source comprises two distinct methylomes rather than four biological replicates. No analysis in this paper uses replicate discordance.

The genome was partitioned into consecutive 500-CpG windows. For each window the difference in mean methylation between H1 and IMR90 was computed. A within-arm permutation null was constructed by permuting window labels within chromosome arms, preserving arm-level composition; windows exceeding the 99th percentile of that null were called DMBs. Blocks were then stratified by |Δβ| into a high-|Δβ| and a low-|Δβ| set for the variance analyses.

All analyses are in GRCh37/hg19. Array analyses are keyed on Illumina probe identifiers rather than coordinates, so they are independent of genome build; the HumanMethylation450 manifest used reports `Genome_Build = 37` throughout.

### Tumour cohorts

TCGA pan-cancer 450K methylation was obtained through the GDC/Xena distribution (n = 9,854 samples, 33 cancer types; 9,367 after cancer-type label recovery). The medulloblastoma cohort was GSE85212 (n = 763; Cavalli et al., 2017), with molecular subgroup labels from the series metadata (Table 1). Eight further cohorts were used for replication (Table 4): GSE54503 hepatocellular carcinoma, GSE39279 and GSE56044 lung (individually and meta-analysed), GSE48684 colorectal progression, GSE75067 breast, GSE36278 glioblastoma and GSE101764 colorectal.

### Variance enrichment and matched background

Per-probe variance was computed across samples within each cohort, on both the beta scale and the M-value scale, M = log2(β/(1−β)), which is variance-stabilised (Du et al., 2010).

The naive comparison is high-|Δβ| DMB probes against low-|Δβ| probes. The matched comparison, which is our primary analysis, draws a background set from non-DMB probes stratified into 20 mean-beta bins, resampling to reproduce the high-|Δβ| set's mean-beta distribution exactly, with 1,000 resamples and matching coverage of 100%. Confidence intervals are the 2.5th and 97.5th percentiles of the resample distribution. The same procedure was repeated within each CpG-island context (Island, Shore, Shelf, OpenSea) using the manifest's `Relation_to_UCSC_CpG_Island` annotation (Table S4).

### Probe masking

To exclude cross-reactive and polymorphic probes (Chen et al., 2013) we applied the `MASK_general` flag of the hg19 Infinium annotation (Zhou et al., 2017): 60,466 of 485,577 probes are flagged, of which 24,275 are present in the 396,065-probe TCGA set. The matched analysis was repeated with these probes removed.

### Chromatin architecture

Hi-C contact maps for matched hESC and IMR90 came from GSE35156 (Dixon et al., 2012), binned at 25 kb, iteratively corrected (Imakaev et al., 2012), with A/B compartments from the first principal component of the observed-over-expected correlation matrix at 100 kb (Lieberman-Aiden et al., 2009). DMB occupancy of the B compartment was tested against two nulls: a circular-shift null preserving block size and spacing, and a background matched on local covariate structure. Reported p-values are Benjamini–Hochberg adjusted across chromosomes (Benjamini and Hochberg, 1995).

An independent paediatric brain-tumour Hi-C atlas (GSE186599; Johnston et al., 2024) was used for the structural tests in Table 5.

### Code and data availability

Analysis notebooks (NB02, NB17, NB19), derived tables and figure scripts are archived at [repository URL and archived DOI to be inserted]. All primary data are from the public accessions named above.

---

## Results

### DMBs mark regions of elevated tumour methylation variance

In TCGA pan-cancer data, probes falling in high-|Δβ| DMBs show higher methylation variance than probes in low-|Δβ| blocks: a ratio of group means of 1.301 and of group medians of 1.359 across 27,349 high and 78,102 low probes, with a one-sided Mann–Whitney p below the limit of floating-point resolution (Table 2, Figure 1). We report both summaries because they differ, and cite the mean ratio throughout.

The effect replicates across cancer types. In eight independent cohorts spanning hepatocellular, lung, colorectal, breast and glioblastoma tumours, fold enrichment ranges from 1.313 to 1.690, with Mann–Whitney p-values between 2.4×10⁻⁶¹ and 5.9×10⁻¹⁴² (Table 4). The weakest cohort is colorectal (GSE101764, 1.313×) and the strongest hepatocellular (GSE54503, 1.690×). No cohort fails to replicate, and no cohort shows the opposite direction.

### The mean–variance confound does not explain the result, and runs against it

Beta-value variance is a deterministic function of the mean, peaking at β = 0.5 (Du et al., 2010; Figure 2A). A probe set selected for large between-cell-type differences could be enriched for intermediate methylation and show elevated variance arithmetically. This is the objection the finding must survive.

It survives it in three ways.

First, the direction of the confound is wrong. High-|Δβ| probes lie *further* from β = 0.5 than low-|Δβ| probes — mean |β − 0.5| of 0.069 against 0.019 (Table 2). The arithmetic therefore predicts *lower* variance in the high-|Δβ| set. The observed variance is higher. The confound, where it operates, is suppressing the effect rather than creating it.

Second, against a background matched on mean beta in 20 strata with 1,000 resamples and complete matching coverage, the enrichment is 1.143-fold with a 95% confidence interval of 1.137–1.149 (Table 3, Figure 2B). The interval excludes 1 by a wide margin. Matching removes roughly half the naive effect — 47.5% of the naive 1.301 is retained — which is the honest accounting: a substantial part of the raw enrichment *was* the confound, and a substantial part was not.

Third, on the M-value scale, which is variance-stabilised by construction, the matched enrichment is 1.178-fold (1.170–1.186) against a naive 1.179 (Figure 2C). Matching alters the M-value estimate by approximately 0.1%. That the result is nearly identical before and after matching on the scale where the confound does not operate, while matching matters on the scale where it does, is the signature expected if the underlying effect is real and the beta-scale discrepancy is arithmetic.

The medulloblastoma cohort gives matched folds of 1.272 (beta) and 1.298 (M-value), both with intervals excluding 1 (Table 3).

### The enrichment is not a CpG-island artefact

CpG-island context is the second structural confound: islands are predominantly unmethylated with low variance, open sea predominantly methylated, and a block partition could simply be re-describing island architecture.

Repeating the matched analysis within each context separately leaves the enrichment intact in all four (Table S4). On the beta scale: Island 1.075 (1.060–1.093), Shore 1.144 (1.128–1.161), Shelf 1.258 (1.230–1.287), OpenSea 1.151 (1.144–1.158). On the M-value scale: 1.107, 1.180, 1.307 and 1.190 respectively. Every interval excludes 1. The effect is weakest within islands and strongest within shelves, but it is present everywhere, so it is not a relabelling of island context.

### Masking problematic probes strengthens the result

Cross-reactive and polymorphic probes are a known source of spurious variance on the 450K array (Chen et al., 2013; Zhou et al., 2017). Removing the 24,275 flagged probes present in this set *increases* the matched enrichment, from 1.160 to 1.172 on beta and from 1.191 to 1.203 on M-value, with both intervals still excluding 1.

The mechanism is worth stating, because it is not obvious. Flagged probes are 2.07-fold more common among high-|Δβ| DMB probes than in the background pool (10.39% against 5.03%) — a genuine bias in block calling toward probes with mapping or SNP problems. But within that group they carry 27% *less* variance than unflagged probes (0.0283 against 0.0388 on beta). Their net contribution was therefore dilution, not inflation, and removing them sharpens the contrast. A referee expecting masking to weaken the finding should expect the opposite here, for a reason that is measurable rather than assumed.

### DMBs occupy the B compartment in fibroblasts but not in stem cells

Against a matched background, DMB bins are strongly enriched in the B compartment in IMR90 — mean observed B fraction 0.859 against a matched null of 0.610 — and the enrichment is significant on 23 of 23 chromosomes at q < 0.05 (Figure 5). In H1 there is no enrichment at all: observed 0.573 against a matched null of 0.576.

This asymmetry is consistent with the established biology. B-compartment and lamina-associated organisation is largely established through differentiation, so blocks that differ between a stem cell and a fibroblast would be expected to align with the fibroblast's compartment structure and not the stem cell's. It also links our developmentally defined blocks to the lamina-associated domains of Berman et al. (2012) without that correspondence having been built into the definition.

We note one qualification. The circular-shift null does not reach significance for compartment switching (p = 0.296) where the matched background does (p = 0.002), so the compartment association is null-dependent and should be read as supported by the matched analysis specifically.

### Two hypotheses that failed

We report two associated negative results, one of which reversed.

The chromatin-territory instability score shows a statistically significant but negligible association with TCGA methylation variance: Spearman r = 0.013 at p = 4.1×10⁻⁵ across 105,451 probes (Table 2, layer B). With n of that size, significance is uninformative; the effect size is what matters, and it is approximately zero. We report the correlation alongside the p-value for that reason.

More instructively, the a priori direction-concordance hypothesis failed with its sign reversed (Table 2, layer C). We had predicted that model-predicted and TCGA-observed methylation deltas would be anti-correlated. Observed concordance of opposite-signed deltas is 40.8%, below the 50% chance level, and the correlation between the negated prediction and the TCGA delta is +0.248 — a real, moderate, *same-direction* effect, which is the opposite of what was hypothesised. The hypothesis is not merely unsupported; the data support its converse. We report this rather than omitting it because a reversed prediction is more informative than a null one.

### Structural tests in an independent tumour Hi-C atlas

Against the paediatric brain-tumour Hi-C atlas (Johnston et al., 2024), DMBs overlap TAD boundaries in 29.6% of cases (41,739 of 140,988, p < 0.0001), and 7 of 11 comparisons reach significance (Table 5, Figure 6).

These tests are reported as secondary and should not be read as support for an architectural mechanism, for three reasons. They use somewhat different block, chromatin-territory and lncRNA definitions from the rest of this work. The per-locus analyses that formerly accompanied them have been withdrawn after a coordinate-registry audit found multiple entries misplaced, so only registry-independent genome-wide enrichment is retained. And the strongest individual overlaps involve small query sets (21 lncRNA loci), where a handful of hits moves the percentage substantially.

---

## Discussion

Blocks defined from a purely developmental contrast, using no tumour data, mark regions where tumour methylomes are most variable. The effect survives the mean–variance confound that is the principal threat to such a claim, survives it on two scales with the expected differential signature, holds within every CpG-island context, strengthens under probe masking, and replicates across eight cohorts and six cancer types.

The relationship to Hansen et al. (2011) is one of independent definition rather than replication. Their domains were identified in cancer; ours were identified between two normal cell types, and the variance elevation was then measured elsewhere. The convergence suggests that the domain structure underlying cancer methylation variability is not created by tumourigenesis but is a pre-existing feature of genome organisation that differentiation establishes and tumours destabilise. The B-compartment asymmetry supports this reading directly: the blocks align with compartment structure in the differentiated cell type and not in the stem cell.

The practical implication is that a block partition computable from two normal methylomes carries information about where tumour methylation variance will be elevated, without requiring tumour data to define it.

Several limits should be stated.

The effect sizes are modest. A matched fold of 1.143 on beta is a real but moderate enrichment, and the naive 1.301 overstates it by roughly a factor of two in excess terms. We regard the matched estimate as the one to cite.

The blocks derive from one cell-type pair in one study, with two methylomes rather than replicated ones. Whether a different developmental contrast yields a partition with the same property is untested and is the most direct extension of this work.

The variance measured is cross-sectional across samples within a cohort and conflates several sources — tumour heterogeneity, purity, subtype composition and technical variation. We have not decomposed it, and the enrichment should not be read as specifically reflecting epigenetic instability within tumours.

The compartment association depends on which null is used, as noted above.

The structural tests in Table 5 are secondary, use heterogeneous definitions, and follow a registry audit that withdrew the per-locus analyses.

Finally, the oncogene and tumour-suppressor annotations in Tables S2 and S3 are retained as descriptive context only. They involve coordinate-based comparison against external gene annotation, which an audit identified as requiring build verification not yet completed, and no claim in this paper rests on them.

---

## Figures

**Figure 1.** DMB variance replication. Methylation variance in high-|Δβ| against low-|Δβ| DMB probes across tumour cohorts.

**Figure 2.** Is the DMB variance enrichment a mean–variance artefact? (A) Beta variance against mean beta for all probes and for high-|Δβ| DMB probes, showing the mean-dependence of beta variance and its peak near 0.5. (B) Matched-background fold enrichment on the beta scale over 1,000 resamples, with the naive confounded value marked. (C) The same on the M-value scale, where matching alters the estimate by ~0.1%.

**Figure 3.** Epigenetic instability landscape.

**Figure 4.** Independence of the epigenetic axes (see also Table S1).

**Figure 5.** DMB occupancy of the B compartment. (A) Observed B fraction by chromosome for H1 and IMR90 DMB bins, with the matched null. (B) Observed against matched null; IMR90 is enriched on 23 of 23 chromosomes at q < 0.05, H1 on none.

**Figure 6.** Structural overlap across eleven comparisons in GSE186599 (secondary analysis; see Table 5).

**Supplementary Figure S1.** GSE186599 sample composition.

**Supplementary Figure S2.** Hi-C feature density by window.

## Tables

**Table 1.** Medulloblastoma cohort characteristics (GSE85212, n = 763).

**Table 2.** TCGA three-layer validation: variance enrichment (layer A), chromatin-territory replication (layer B) and direction concordance (layer C), with the mean-beta confound direction.

**Table 3.** Matched-background variance enrichment by cohort, scale and stratum, with 95% confidence intervals.

**Table 4.** Multi-cancer generalisation across eight independent cohorts.

**Table 5.** GSE186599 structural validation, eleven comparisons (secondary).

**Supplementary Table S1.** Pairwise correlations between epigenetic axes.

**Supplementary Tables S2–S3.** Oncogene and tumour-suppressor DMB counts and class breakdown (descriptive only; see Discussion).

**Supplementary Table S4.** Matched-background enrichment within each CpG-island context.

---

## References

Benjamini, Y., and Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. Journal of the Royal Statistical Society Series B 57, 289–300.

Berman, B.P., Weisenberger, D.J., Aman, J.F., Hinoue, T., Ramjan, Z., Liu, Y., Noushmehr, H., Lange, C.P.E., van Dijk, C.M., Tollenaar, R.A.E.M., Van Den Berg, D., and Laird, P.W. (2012). Regions of focal DNA hypermethylation and long-range hypomethylation in colorectal cancer coincide with nuclear lamina-associated domains. Nature Genetics 44, 40–46.

Cavalli, F.M.G., Remke, M., Rampasek, L., Peacock, J., Shih, D.J.H., Luu, B., Garzia, L., Torchia, J., Nor, C., Morrissy, A.S., et al. (2017). Intertumoral heterogeneity within medulloblastoma subgroups. Cancer Cell 31, 737–754.

Chen, Y.A., Lemire, M., Choufani, S., Butcher, D.T., Grafodatskaya, D., Zanke, B.W., Gallinger, S., Hudson, T.J., and Weksberg, R. (2013). Discovery of cross-reactive probes and polymorphic CpGs in the Illumina Infinium HumanMethylation450 microarray. Epigenetics 8, 203–209.

Dixon, J.R., Selvaraj, S., Yue, F., Kim, A., Li, Y., Shen, Y., Hu, M., Liu, J.S., and Ren, B. (2012). Topological domains in mammalian genomes identified by analysis of chromatin interactions. Nature 485, 376–380.

Du, P., Zhang, X., Huang, C.-C., Jafari, N., Kibbe, W.A., Hou, L., and Lin, S.M. (2010). Comparison of Beta-value and M-value methods for quantifying methylation levels by microarray analysis. BMC Bioinformatics 11, 587.

Hansen, K.D., Timp, W., Bravo, H.C., Sabunciyan, S., Langmead, B., McDonald, O.G., Wen, B., Wu, H., Liu, Y., Diep, D., et al. (2011). Increased methylation variation in epigenetic domains across cancer types. Nature Genetics 43, 768–775.

Imakaev, M., Fudenberg, G., McCord, R.P., Naumova, N., Goloborodko, A., Lajoie, B.R., Dekker, J., and Mirny, L.A. (2012). Iterative correction of Hi-C data reveals hallmarks of chromosome organization. Nature Methods 9, 999–1003.

Johnston, M.J., Lee, J.J.Y., Hu, B., Nikolic, A., Hasheminasabgorji, E., Baguette, A., Chen, X., Faure-Conter, C., Jabado, N., Jones, D.T.W., et al. (2024). Chromatin topology and the timing of enhancer function in paediatric brain tumours. (GSE186599.)

Jones, P.A. (2012). Functions of DNA methylation: islands, start sites, gene bodies and beyond. Nature Reviews Genetics 13, 484–492.

Lieberman-Aiden, E., van Berkum, N.L., Williams, L., Imakaev, M., Ragoczy, T., Telling, A., Amit, I., Lajoie, B.R., Sabo, P.J., Dorschner, M.O., et al. (2009). Comprehensive mapping of long-range interactions reveals folding principles of the human genome. Science 326, 289–293.

Lister, R., Pelizzola, M., Dowen, R.H., Hawkins, R.D., Hon, G., Tonti-Filippini, J., Nery, J.R., Lee, L., Ye, Z., Ngo, Q.-M., et al. (2009). Human DNA methylomes at base resolution show widespread epigenomic differences. Nature 462, 315–322.

Phipson, B., and Smyth, G.K. (2010). Permutation P-values should never be zero: calculating exact P-values when permutations are randomly drawn. Statistical Applications in Genetics and Molecular Biology 9, Article 39.

Virtanen, P., Gommers, R., Oliphant, T.E., Haberland, M., Reddy, T., Cournapeau, D., Burovski, E., Peterson, P., Weckesser, W., Bright, J., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. Nature Methods 17, 261–272.

Zhou, W., Laird, P.W., and Shen, H. (2017). Comprehensive characterization, annotation and innovative use of Infinium DNA methylation BeadChip probes. Nucleic Acids Research 45, e22.
