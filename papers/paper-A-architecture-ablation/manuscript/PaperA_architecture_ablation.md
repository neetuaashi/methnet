# Three-dimensional chromatin architecture does not improve cross-cell-type DNA methylation prediction

Neetu Singh

Molecular Biology, Centre for Advance Research, King George's Medical University, Lucknow 226003, Uttar Pradesh, India

Correspondence: neetusingh@kgmcindia.edu

ORCID: 0000-0002-5919-655X

---

## Abstract

Deep learning models of DNA methylation increasingly incorporate three-dimensional genome organisation, on the premise that contact structure carries information about methylation state beyond what the linear sequence context provides. We tested that premise directly. MethNet is a four-branch neural network combining a local methylation window, graph convolution over a contact graph, sinusoidal positional encoding, and a gated encoder over real Hi-C features derived from matched hESC and IMR90 contact maps (Dixon et al., 2012). Trained to predict per-CpG methylation in IMR90 from H1 embryonic stem cells, it reaches a held-out Pearson r of 0.885 on chromosome 1 and 0.912 on chromosome 19 (Table 1, Figure 1). Across twelve ablation arms on three chromosomes, however, no architecture feature group exceeds the branch-removed baseline, and removing the architecture branch entirely *improves* held-out r on all three chromosomes (Table 2, Figure 2). Used alone, the architecture features achieve a mean r of 0.015, and are negative on chromosome 21. The result is not an artefact of optimistic data splitting: a 5 Mb block-structured split, chosen against a measured methylation autocorrelation half-decay of approximately 1 kb, costs 0.030 in r, while leave-one-chromosome-out evaluation is *positive* on all three chromosomes (Table S2, Figure 3, Figure S2). Nor does the network's accuracy require a network: on identical features and splits, tuned gradient boosting reaches r = 0.8895 in 92 seconds of CPU time against MethNet's 0.8834 ± 0.0054 after GPU training (Table 3, Figure 4). We conclude that for cross-cell-type methylation prediction between these two cell types, three-dimensional architecture contributes nothing measurable, and the task does not require a neural network. We report this as a bounded negative result and identify the specific conditions under which it should not be generalised.

**Keywords:** DNA methylation, chromatin architecture, Hi-C, ablation study, benchmarking, negative results, deep learning, cross-cell-type prediction

---

## Introduction

DNA methylation is organised at several scales simultaneously. At the finest scale it is locally autocorrelated: neighbouring CpGs within a few hundred base pairs are strongly concordant, which is why imputation from flanking sites works at all (Jones, 2012). At intermediate scales it is structured by CpG islands, shores and gene bodies. At the largest scales, partially methylated domains and hypomethylated blocks align with nuclear lamina-associated domains and with the B compartment of Hi-C contact maps (Berman et al., 2012; Hansen et al., 2011; Lieberman-Aiden et al., 2009).

That final correspondence invites a modelling hypothesis: if methylation state covaries with compartment identity and domain structure, then supplying a model with explicit three-dimensional features should improve prediction, particularly when predicting across cell types, where the local methylation context of the source cell type is a weaker guide. Several methylation prediction models now incorporate structural or long-range features, and deep architectures for methylation prediction are well established (Angermueller et al., 2017; Zeng and Gifford, 2017).

The hypothesis is plausible, but it conflates two claims. The first — that methylation and architecture are statistically associated — is well supported. The second — that architecture carries *predictive information not already present in the local methylation context* — does not follow from the first, and is rarely tested directly. If compartment identity is itself inferable from methylation, then adding compartment features to a model that already sees methylation adds a derived quantity, not an independent one.

We tested the second claim. Rather than reporting that a structure-aware model achieves high accuracy, which it does, we asked whether the structural component is responsible for any of that accuracy. The design is a systematic ablation: twelve arms that remove, isolate or recombine the model's branches, evaluated on three chromosomes of differing size and gene density, against three independent splitting schemes and a panel of non-neural baselines on identical features.

The answer is uniformly negative. We report it because the negative is informative: it bounds a hypothesis that is otherwise accumulating affirmative-only evidence, and because the methodological controls that establish it — spatial splitting calibrated to measured autocorrelation, and like-for-like comparison against cheap baselines — are applicable well beyond this model.

---

## Materials and Methods

### Data

Whole-genome bisulphite sequencing for H1 human embryonic stem cells and IMR90 fetal lung fibroblasts was taken from GSE19418 (Lister et al., 2009), using GSM429321 and GSM429322 for H1 and GSM432687 and GSM432688 for IMR90. The two H1 tracks are byte-identical to one another, as are the two IMR90 tracks, so the source data comprise two distinct methylomes rather than four independent biological replicates. No analysis in this paper uses replicate discordance, so this limitation does not propagate; it is stated because the accession numbers imply otherwise.

Hi-C contact maps were taken from GSE35156 (Dixon et al., 2012), which provides matched hESC and IMR90 maps from the study that defined topologically associating domains: GSM862723 (hESC) and GSM862724 (IMR90), with GSM892306 and GSM892307 as replicates.

All analyses are in GRCh37/hg19. The Hi-C read pairs are distributed in hg18. Bin midpoints were lifted to hg19 with UCSC chain files and verified four ways — conversion rate, monotonicity of the lifted coordinates, the shift distribution, and agreement of the lifted chromosome extent with the target build — with feature construction blocked unless all four checks passed (NB01). This verification is reported in full because coordinate-frame errors between an annotation and the data it is compared against are a common and silent source of spurious negative results, and a negative result in particular must exclude them.

### Architecture features

Contact matrices were binned at 25 kb and iteratively corrected (Imakaev et al., 2012). Four features were derived separately for each cell type. The A/B compartment eigenvector was computed as the first principal component of the observed-over-expected correlation matrix at 100 kb (Lieberman-Aiden et al., 2009) and mapped back to 25 kb bins. An insulation score was computed as the log2 ratio of mean intra-window contact to the chromosome mean. Distance to the nearest TAD boundary used prominence-filtered local minima of the insulation profile, calibrated against the approximately 880 kb median domain size reported by Dixon et al. (2012). A contact-weighted methylation feature propagated source-cell-type methylation along the contact graph.

An earlier version of this work used a distance-decay proxy in place of real Hi-C. That proxy cannot in principle carry architectural information across a cross-cell-type split, because it is a deterministic function of genomic distance and is therefore identical in both cell types. It was replaced with the genuine contact maps described above, and all results reported here use real Hi-C. We note this explicitly because the proxy and the real features give similar ablation outcomes, which is itself diagnostic.

### Model

MethNet has four branches: a three-layer one-dimensional convolutional network over a 21 bp local methylation window with the target CpG masked and 40% of remaining positions randomly masked; a two-layer graph convolution over the contact graph; an eight-dimensional sinusoidal positional encoding; and a gated fully connected encoder over the eight-column Hi-C feature block. Branch outputs are concatenated and passed to a regression head. Training used 60 epochs with early stopping on an H1 validation split.

The masking is essential to the design. Without it the model can read the target CpG's own value from its window, and the task collapses to copying.

### Ablation design

Twelve arms were evaluated (Table 2). Four remove a single branch (architecture, CNN, graph convolution, positional encoding). Two isolate a branch (architecture alone, local methylation alone). Four restrict the architecture block to subsets of its features (compartment only; insulation and boundary distance only; contact-weighted methylation only; compartment and insulation only). The remaining two are the full model and the no-local-methylation control. Each arm was run on chr1, chr19 and chr21 — chosen to span size and gene density — with identical splits, identical masking and identical training budgets. Per-seed variation was approximately 0.0015 in r.

### Splitting schemes

Three schemes were compared (Table S2). A random split assigns windows independently. A block split partitions the chromosome into contiguous 5 Mb blocks and assigns whole blocks. Leave-one-chromosome-out (LOCO) trains on two chromosomes and tests on the third.

The block size was chosen against measured autocorrelation rather than by convention. Methylation autocorrelation decays from r = 0.521 at 100 bp to 0.250 at 1 kb and 0.067 at 5 kb (Table S1, Figure S2), giving a half-decay of approximately 1 kb. A 5 Mb block therefore exceeds the correlation length by roughly three orders of magnitude, well beyond the customary ten-fold margin.

### Baselines

Seven non-neural baselines were evaluated on the identical feature arrays, the identical cross-cell-type split and the identical masking (Table 3): a global mean, the visible-window mean, the nearest visible CpG, inverse-distance weighting, ridge regression on the window alone, ridge regression on window plus architecture, and gradient boosting with both default and tuned hyperparameters. The ridge pair is the key architectural comparison, since the two differ only by the architecture block. Benchmarks pooled 900,000 windows across the three chromosomes.

### Code and data availability

Analysis notebooks (NB01, NB01G, NB15, NB16, NB20, NB22), derived tables and figure-generating scripts are archived at [repository URL and archived DOI to be inserted]. All primary data are from the public accessions named above.

---

## Results

### The model is accurate

Trained on H1 and evaluated on IMR90, MethNet reaches a held-out Pearson r of 0.8848 on chr1 and 0.9123 on chr19, with R² of 0.781 and 0.832 respectively (Table 1, Figure 1). Accuracy is stable genome-wide: 22 of 24 chromosomes fall between r = 0.848 and r = 0.912, with chrX (0.787) and chrY (0.790) the only substantial departures, as expected given their distinct methylation regimes. Mean squared error tracks this ordering inversely (Figure S1). Hi-C coverage is complete on every chromosome.

Reported alone, these numbers would support the claim that a structure-aware network predicts cross-cell-type methylation well. The remainder of this paper examines whether the structure is doing any of the work.

### No architecture feature group contributes

Across the twelve arms, removing the architecture branch does not reduce accuracy. It increases it (Table 2, Figure 2). The full model achieves a mean r of 0.8598 across the three chromosomes; with the architecture branch removed, 0.8607. The improvement is small — 0.0008 — but it is positive on every chromosome individually: +0.0009 on chr1, +0.0005 on chr19, +0.0010 on chr21. Per-seed noise is approximately 0.0015, so the correct reading is not that removing architecture helps, but that the architecture branch is indistinguishable from absent.

The restricted arms agree. Compartment only (0.8598), insulation and boundary only (0.8603), contact-weighted methylation only (0.8596) and compartment plus insulation (0.8598) all sit within 0.001 of the full model, in both directions. No subset of the architecture features behaves differently from the whole block, which rules out the possibility that one informative feature is being diluted by three uninformative ones.

Used alone, the architecture features achieve a mean r of 0.0153 with a between-chromosome standard deviation of 0.096 — and the chromosome-level values are 0.118 (chr1), 0.002 (chr19) and **−0.074** (chr21). A negative correlation on a held-out chromosome is not weak signal; it is anti-signal, and it establishes that the architecture block carries no transferable information about methylation state in this setting.

The contrast with the other branches is sharp. Removing the CNN branch costs 0.047 (0.8598 to 0.8131). Removing graph convolution costs 0.041 (to 0.8191). Removing the local methylation branch entirely collapses the model to r = 0.018, indistinguishable from the architecture-alone arm. Local methylation context and graph smoothing carry the prediction; the positional encoding is also neutral (0.8601).

One caveat constrains interpretation. The ordering of the two substantive branches is not stable across chromosomes: on chr1 removing graph convolution costs more than removing the CNN (0.043 against 0.033), while on chr19 the gap widens in the same direction (0.053 against 0.032) and on chr21 the two are closer (0.054 against 0.047). We therefore report that both branches matter and that architecture does not, without ranking the two that do.

### The negative is not an artefact of the split

A natural objection is that random splitting inflates all arms and masks real differences, because adjacent windows share information. We tested this directly (Table S2, Figure 3).

Block splitting costs accuracy, as expected: mean r falls from 0.8968 under random splitting to 0.8671 under 5 Mb blocks, a drop of 0.0297, with the effect concentrated on chr1 (0.0409) and chr19 (0.0395) and much smaller on chr21 (0.0087). The block design is conservative by construction, since the 5 Mb block exceeds the measured 1 kb autocorrelation half-decay by three orders of magnitude (Table S1, Figure S2).

Leave-one-chromosome-out evaluation, the strictest scheme available, does not reduce accuracy at all. Mean r is 0.9036, *higher* than the random split by 0.0068, and the direction is positive on every chromosome: +0.0077 on chr1, +0.0061 on chr19, +0.0065 on chr21. A model relying on within-chromosome leakage would degrade sharply under LOCO. This one improves, which is consistent with training on more data when two chromosomes are pooled, and inconsistent with leakage as an explanation for the model's accuracy.

The ablation result therefore cannot be attributed to a split that hides architecture's contribution. The architecture branch is absent under the permissive split and under both stringent ones.

### A neural network is not required

On identical features, identical splits and identical masking, tuned gradient boosting reaches r = 0.8895 in 92 seconds of CPU time, against MethNet's 0.8834 ± 0.0054 after GPU training (Table 3, Figure 4). Gradient boosting with scikit-learn defaults reaches 0.8848 in 31 seconds. MethNet's three seeds were 0.8910, 0.8800 and 0.8792; its best seed exceeds the tuned gradient-boosted value, and the gap between the methods (−0.0061) is comparable to MethNet's own seed-to-seed spread.

The correct conclusion is equivalence, not defeat. The network does not underperform a gradient-boosted tree in any decisive sense; it matches it, at several orders of magnitude greater computational cost, having been given the same information.

The baseline panel also isolates the architectural comparison cleanly. Ridge regression on the window alone reaches 0.8079; ridge on window plus architecture reaches 0.8086. The difference is +0.0007 — the same null result, in a model with no capacity to hide it. Meanwhile the naive baselines are not trivial: inverse-distance weighting alone reaches 0.8480 and the nearest visible CpG 0.8265, so most of the achievable accuracy on this task is available from local interpolation with no learning whatsoever. MethNet's advantage over the best non-learning baseline is 0.035.

---

## Discussion

Three independent lines of evidence converge. Twelve ablation arms show no architecture feature group exceeding the branch-removed baseline, with the architecture block achieving r = 0.015 unaided and negative transfer on one chromosome. A linear model differing only by the architecture block gains 0.0007 from it. And the whole model is matched by gradient boosting at a fraction of the cost. For cross-cell-type methylation prediction between H1 and IMR90, three-dimensional architecture contributes nothing measurable.

This does not contradict the established association between methylation and compartment structure (Berman et al., 2012; Hansen et al., 2011). The most economical reconciliation is that compartment identity is largely recoverable from methylation itself. A model that already sees a 21 bp methylation window and a smoothed neighbourhood has, in effect, already been told which compartment it is in. The architecture features are then redundant rather than uninformative — a distinction invisible to association tests but immediately visible to ablation.

Several boundaries limit the scope of this result, and we state them precisely so that it is not over-read.

The comparison is between two cell types from one study. H1 and IMR90 differ substantially in methylation but are not an arbitrary pair, and the possibility remains that architecture carries predictive information across more distant or more structurally divergent cell types.

The source data are two methylomes, not four replicates. We have not estimated biological variability in the source tracks.

The Hi-C maps are HindIII-digested from 2012 and binned at 25 kb. Higher-resolution maps (Rao et al., 2014) resolve loop structure that this resolution cannot. A null result at 25 kb does not exclude a contribution from loop-scale features, and this is the most likely direction in which our conclusion could fail.

The ablation covers three chromosomes, not the genome. Model accuracy is stable across all 24 (Table 1), but the ablation itself is not.

Finally, the branch-cost ordering is chromosome-dependent, as noted above, so claims about the relative importance of the CNN and graph branches should not be drawn from this work.

The methodological point generalises beyond the specific hypothesis. Each of our controls was necessary. Without ablation, the model's genuine accuracy of r = 0.885 would have been reported as evidence for structural information. Without the block and LOCO splits, the ablation could have been dismissed as an artefact of optimistic splitting. Without the baseline panel, equivalence with a 92-second gradient-boosted tree would have gone unnoticed. Without the four-way liftover verification, a coordinate-frame error could have manufactured the null. Affirmative-only evaluation of structure-aware methylation models would have passed every one of these checks without running them.

---

## Figures

**Figure 1.** Genome-wide prediction accuracy. Held-out Pearson r by chromosome for the full model, with R² and error metrics as reported in Table 1.

**Figure 2.** Architecture ablation across chr1, chr19 and chr21. (A) All twelve arms, showing per-chromosome and mean held-out r against the full model. (B) Each architecture arm expressed as a difference from the full model; every one lies within 0.001 r, in both directions.

**Figure 3.** Spatial leakage controls. (A) Held-out r under random, 5 Mb block and leave-one-chromosome-out splits, by chromosome. (B) Difference from the random split; LOCO is positive on all three chromosomes while block splitting is negative on all three.

**Figure 4.** Benchmark against simpler methods on identical features. (A) Held-out r for MethNet and seven non-neural baselines. (B) MethNet's advantage over each baseline, with the marginal and decisive thresholds marked.

**Supplementary Figure S1.** Mean squared error by chromosome.

**Supplementary Figure S2.** Methylation autocorrelation decay against lag, with the measured half-decay and the chosen 5 Mb block size marked.

## Tables

**Table 1.** MethNet performance by chromosome: CpG count, Pearson r, Spearman rho, R², MSE, MAE and Hi-C coverage for all 24 chromosomes.

**Table 2.** Architecture ablation: twelve arms with per-chromosome r for chr1, chr19 and chr21, the mean, the between-chromosome standard deviation, and what each arm tests.

**Table 3.** Benchmark against simpler methods: held-out r, Spearman rho, R², MAE and compute cost for MethNet and seven baselines.

**Supplementary Table S1.** Methylation autocorrelation by lag, from 100 bp to 200 kb.

**Supplementary Table S2.** Split schemes: random, 5 Mb block and LOCO held-out r by chromosome, with differences.

---

## References

Angermueller, C., Lee, H.J., Reik, W., and Stegle, O. (2017). DeepCpG: accurate prediction of single-cell DNA methylation states using deep learning. Genome Biology 18, 67. doi:10.1186/s13059-017-1189-z

Berman, B.P., Weisenberger, D.J., Aman, J.F., Hinoue, T., Ramjan, Z., Liu, Y., Noushmehr, H., Lange, C.P.E., van Dijk, C.M., Tollenaar, R.A.E.M., Van Den Berg, D., and Laird, P.W. (2012). Regions of focal DNA hypermethylation and long-range hypomethylation in colorectal cancer coincide with nuclear lamina-associated domains. Nature Genetics 44, 40–46.

Dixon, J.R., Selvaraj, S., Yue, F., Kim, A., Li, Y., Shen, Y., Hu, M., Liu, J.S., and Ren, B. (2012). Topological domains in mammalian genomes identified by analysis of chromatin interactions. Nature 485, 376–380.

Hansen, K.D., Timp, W., Bravo, H.C., Sabunciyan, S., Langmead, B., McDonald, O.G., Wen, B., Wu, H., Liu, Y., Diep, D., et al. (2011). Increased methylation variation in epigenetic domains across cancer types. Nature Genetics 43, 768–775.

Harris, C.R., Millman, K.J., van der Walt, S.J., Gommers, R., Virtanen, P., Cournapeau, D., Wieser, E., Taylor, J., Berg, S., Smith, N.J., et al. (2020). Array programming with NumPy. Nature 585, 357–362.

Imakaev, M., Fudenberg, G., McCord, R.P., Naumova, N., Goloborodko, A., Lajoie, B.R., Dekker, J., and Mirny, L.A. (2012). Iterative correction of Hi-C data reveals hallmarks of chromosome organization. Nature Methods 9, 999–1003.

Jones, P.A. (2012). Functions of DNA methylation: islands, start sites, gene bodies and beyond. Nature Reviews Genetics 13, 484–492.

Lieberman-Aiden, E., van Berkum, N.L., Williams, L., Imakaev, M., Ragoczy, T., Telling, A., Amit, I., Lajoie, B.R., Sabo, P.J., Dorschner, M.O., et al. (2009). Comprehensive mapping of long-range interactions reveals folding principles of the human genome. Science 326, 289–293.

Lister, R., Pelizzola, M., Dowen, R.H., Hawkins, R.D., Hon, G., Tonti-Filippini, J., Nery, J.R., Lee, L., Ye, Z., Ngo, Q.-M., et al. (2009). Human DNA methylomes at base resolution show widespread epigenomic differences. Nature 462, 315–322.

Paszke, A., Gross, S., Massa, F., Lerer, A., Bradbury, J., Chanan, G., Killeen, T., Lin, Z., Gimelshein, N., Antiga, L., et al. (2019). PyTorch: an imperative style, high-performance deep learning library. Advances in Neural Information Processing Systems 32, 8024–8035.

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., et al. (2011). Scikit-learn: machine learning in Python. Journal of Machine Learning Research 12, 2825–2830.

Rao, S.S.P., Huntley, M.H., Durand, N.C., Stamenova, E.K., Bochkov, I.D., Robinson, J.T., Sanborn, A.L., Machol, I., Omer, A.D., Lander, E.S., and Aiden, E.L. (2014). A 3D map of the human genome at kilobase resolution reveals principles of chromatin looping. Cell 159, 1665–1680.

Virtanen, P., Gommers, R., Oliphant, T.E., Haberland, M., Reddy, T., Cournapeau, D., Burovski, E., Peterson, P., Weckesser, W., Bright, J., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. Nature Methods 17, 261–272.

Zeng, H., and Gifford, D.K. (2017). Predicting the impact of non-coding variants on DNA methylation. Nucleic Acids Research 45, e99. doi:10.1093/nar/gkx177
