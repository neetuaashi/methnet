# Decisions only the author can make

The v20 manuscript marks each of these inline as `[AUTHOR DECISION n]`. They are
numbered consistently here. Everything else from the review has been corrected in the
text; these could not be, because they require either a re-run or a judgement about
which of two archived runs is authoritative.

---

**Status: all five items have been decided and applied to v20.** What follows records
each decision, its basis, and the one that still carries risk.

---

## 1. TCGA a priori index — RESOLVED: 561.57, margin +142.53

Settled by the executed `NB14_fitted_weights_COLAB_v2.ipynb`, whose printed output
gives `apriori [a priori index] H = 561.57 ± 28.65` and
`FITTED vs A PRIORI index: mean difference = +142.53   wins 100% of folds`.

v1 scored the a priori index on the StandardScaler output and gave 531.21 / +172.89.
v2 scores it on the min–max normalised components as §1.11 defines them. v2's
component-scale audit prints `all components span exactly [0,1]` for both cohorts, so
the min–max reading is the one the data satisfy, and v2 is correct.

`fitted`, `C2`, `C3` and `C4` are bit-identical between runs — only the weighted sum
moves, exactly as expected since Kruskal–Wallis H is rank-based and LDA is
affine-equivariant.

v19 mixed the two: its text quoted 531.21 while Table 9's Δ was +142.53. v20 uses the
v2 pair throughout. **Nothing left to run.**

## 2. lncRNA screen — DECIDED: not reportable

One sentence in the Introduction states that the screen was carried out, that the hg38
annotation against hg19 DMB coordinates made it incapable of detecting an association,
and that no lncRNA claim is made. The Discussion and Limitations now agree with it.
Running NB12 v3 remains optional; it would allow a genuine negative result in place of
the present statement.

## 3. Proxy width — DECIDED: K = 5, giving a 20-dimensional feature

Applied in §1.1 (encoder 20→128→96→64) and §1.13. The parameter count at this width is
119,553, and the ablation and benchmark at eight real-Hi-C columns give 118,017.

**One loose end.** The figure of 122,113 was verified against a trained model, and
NB15 ties it to a 40-column input (`122113 − (40 − HIC_DIM) × 128`). If the model that
produced Table 1 really had 40 proxy columns, then K was 10, not 5. A ten-second check
settles which: load the chr1 V6 checkpoint and print the first Hi-C layer's input
width.

```python
import torch
sd = torch.load('chr1_V6_model_best.pt', map_location='cpu')
print([ (k, tuple(v.shape)) for k, v in sd.items() if k.startswith('hic') ][0])
```

A shape of `(128, 20)` confirms K = 5 as now stated; `(128, 40)` means K = 10 and §1.1
should say 40→128 with 122,113 parameters.

`scripts/check_proxy_width.py` does this, finds the checkpoint on Drive by itself and
prints which wording to use. **No notebook re-run is involved.**

Do not check `V6_features_chr1.npz` instead: that file is produced by NB00, whose
`PROXY_WIDTH_MODE` assumes an answer (default `'K10'`), so reading its width returns
the assumption rather than evidence. The checkpoint predates the rebuild, which is what
makes it informative.

If no checkpoint from the original run survives, the width cannot be recovered. In that
case drop the claim of a verified parameter count altogether and state only the
construction, K partner bins × 4 sample tracks, with the count for whichever K the
Methods declares.

## 4. chr19 CpG count — DECIDED: use Table 1 throughout

The Results now quote 2,034,728 for chr19 and 4,347,676 for chr1, both from Table 1,
giving a two-fold density difference. v19's 5.6-fold figure came from comparing chr19's
CpG count against chr1's window count.

## 5. Reference — DECIDED and corrected beyond the author list

The citation was wrong in substance, not only incomplete. The first author is Johnston,
not Gallo, who is senior author; the title is *TULIPs decorate the three-dimensional
genome of PFA ependymoma*; and the volume and pages are Cell 187, 4926–4945.e22. All
three in-text citations now read "Johnston et al., 2024", and the full author list is
in the reference list.

---

## 6. Medulloblastoma row — REVERTED to the v19 values, which are correct

The NB14 v2 medulloblastoma run was computed on **NB11R's rebuilt ESSI file, whose own
verification gate failed on three of nine quantities**. It is not a valid input.

Kruskal–Wallis H scales roughly linearly with n, and a 5-fold test split is n = 763/5,
which identifies the provenance of each run unambiguously:

| quantity | NB11R full-sample ÷ 5 | NB14 v2 held-out |
|---|---|---|
| CancerScore | 49.65 | 50.36 |
| DNAmAge | 31.58 | 33.43 |
| a priori (ESSI_v2) | 40.14 | 41.76 |

and in the other direction, the manuscript's own values recover the gate's expected
full-sample figures: CancerScore 83.24 × 5 = 416.2 against 414.56, and the a priori
index 63.10 × 5 = 315.5 against 311.86.

So **v19's medulloblastoma numbers came from the correct original ESSI file** and have
been restored: fitted 91.01 ± 6.03, CancerScore 83.24 ± 7.44, margin +7.77 winning 100%
of folds, Wilcoxon 3.9×10⁻¹⁸, a priori margin +27.91.

**One loose end, marked `[AUTHOR DECISION 7]` in the text.** The TCGA a priori value was
corrected from 531.21 to 561.57 because v1 scored it on fold-standardised columns. The
medulloblastoma a priori margin of +27.91 comes from a run whose fold file was never
supplied, so it is not known whether it carries the same defect. Re-running NB14 v2 on
the **original** ESSI file (not the rebuild) would settle it and regenerate the whole
row from one archive.

## 7. NB11R's rebuild needs two fixes before it is usable

Both are diagnosed in `results/NB11R_rebuild/README.md`.

**CancerScore panel too broad.** Cell 2 found 233 oncogene and 419 TSG promoter probes
against the 4/38 and 3/43 in Methods §1.3; 165 and 289 contributed. Narrow
`PROMOTER_CTX` — TSS200 only is the obvious first try — until `H_CancerScore` lands
near 414.56.

**DNAmAge three times too high** (27.86 against 9.28). Two candidates, not mutually
exclusive: the intercept (item 8), and the absence of Horvath's BMIQ normalisation plus
gold-standard imputation of the 83 absent clock probes. The rebuild applies
coefficients to raw betas and fills missing probes with the cohort mean; its own header
admits this.

## 8. NEW — the Horvath intercept in §1.3 contradicts the coefficient file

Methods §1.3 states the intercept as **−0.6719161498**. NB11R Cell 2 reads
AdditionalFile3.csv and prints `intercept read from file: 0.695507258`. The two differ
in sign as well as magnitude, and 0.695507258 is the value in Horvath's published
coefficient table.

Either §1.3 is wrong, or the original run deliberately used a different constant. Since
the original gives a cohort mean DNAmAge of 9.28 years — biologically plausible for a
paediatric embryonal tumour — while the published intercept applied to raw betas gives
27.86, the most likely explanation is that the original pipeline included the
normalisation step the rebuild omits, and that §1.3's constant is a transcription
error. Check the original DNAmAge code before submission; this is a Methods-level
number a reviewer can look up.

## Still outstanding## Still outstanding (not among the five)

- Correspondence email, funding statement, acknowledgements
- Code repository URL and archived DOI — this repository, once published
- Table 7 cohort citations: verify each against its GEO record
- Table 8 is missing but cited by the Figure 7 caption and the §2 heading

---

## Item 9 — Medulloblastoma permutation null: not run (NEW, 2026-12-23)

NB18 was executed and its TCGA arm is complete and archived
(`results/NB18_permutation_null/`). The medulloblastoma arm was **not** run:

```
Locating inputs...
  OK  TCGA_EDI_per_sample.csv                            0.73 MB
NOTE: medulloblastoma file absent — that cohort will be skipped.
```

`ESSI_v2_per_sample_WITH_SUBTYPE.csv` was not on the Drive the run saw. The only
copy in this repository is NB11R's rebuild, which failed three of nine
verification checks (item 7) and is deliberately named `..._GATE_FAILED.csv` so
that it cannot be picked up by a file-discovery step. Running NB18 against it
would produce a null for a cohort whose observed statistics are themselves wrong.

The v19 manuscript carried medulloblastoma permutation figures (fitted H
collapsing to 3.03 ± 0.69, permuted margin mean −0.58 ± 0.69, largest +1.20,
p = 0.005). **No fold file or notebook output in this repository produces those
numbers**, and the executed NB18 did not compute them. They have been removed
from the manuscript; the medulloblastoma margin is now reported on its fold-win
proportion alone.

**To close:** fix NB11R (item 7), re-run NB14 v2 on the corrected file, then run
NB18 with that file present. One session settles items 6, 7, 8 and 9 together.

---

## Item 1 — TCGA a priori value: CLOSED (strengthened, 2026-12-23)

NB18 provides an independent second line of evidence for 561.57. Its reproduction
gate re-implements the NB14 engine from scratch and recovers fitted H = 704.10
(d = 0.00) and best-component H = 688.67 (d = 0.00) on `TCGA_EDI_per_sample.csv`.

The a priori value is the informative part. NB18 v1 computed the a priori composite
on the raw columns and got **561.57**. NB18 v2 set `MINMAX_APRIORI = True` and
computed it on explicitly min–max normalised columns — and got **561.57 again**,
to six decimals. A min–max step that changes nothing proves the columns are already
on [0,1], which is exactly what NB14 v2's component-scale audit printed. 531.21
is not recoverable from this file under either setting; it is the fold-standardised
artefact, as item 1 concluded.

Note that NB18 v2's gate still prints `a priori 531.21 (d=30.36) -> MISMATCH`
and advises toggling `MINMAX_APRIORI`. That advice is stale: the reference constant
in `NB14_PUBLISHED` was never updated from 531.21 to 561.57, and the toggle has no
effect on this input. The gate's own pass/fail logic ignores the a priori check
(`gate_ok &= ok`, where `ok` covers fitted and best only), so the run proceeded
correctly. **Before any re-run, set `NB14_PUBLISHED['TCGA']['apriori'] = 561.57`**,
or the next reader will chase the same ghost.

---

## Item 10 — Medulloblastoma within-subgroup control: 1 of 4 done (NEW, 2026-12-23)

NB19's headline result is complete and replicates (matched fold 1.272 beta / 1.298 M,
both intervals excluding 1; `results/NB19_medulloblastoma_dmb/`). The within-subgroup
control is not.

Only **Group4** (n = 326) was computed: unmatched fold 1.2329 beta / 1.2346 M. SHH
(n = 223), Group3 (n = 144) and WNT (n = 70) were never reached — v3's per-subgroup
streaming loop stopped after the first subgroup.

The v19 manuscript claimed the effect "persists within each molecular subgroup", and
the Figure 4 caption described panels E and F as showing all four. Neither is supported.
Both have been corrected to state Group4 only.

**To close:** re-run NB19 from Cell 0 (Runtime > Run all) so Cell 6's prerequisite guard
passes; ~5 min per subgroup. Then restore the four-subgroup sentence and Figure 4
panels E/F. The label matcher is already fixed in v3 and recovers 763/763.

---

## Item 11 — NB02 `, v` bug: downgraded to cosmetic (CORRECTION, 2026-12-23)

An earlier review of this repository stated that

```python
return label_hi if obs > null_mean else label_lo, v
```

corrupts the `direction` column on which the 17-of-46 compartment result depends, and
listed NB02 as needing a re-run before that result could be reported.

**That was wrong.** Python's conditional expression binds tighter than the comma, so the
expression is `((label_hi if obs > null_mean else label_lo), v)`. The label is computed
correctly; `v` is merely bundled alongside it, which is why every value in the executed
output reads `('enriched in B', 3)` instead of `enriched in B`. The direction
assignments are right and the result stands without a re-run.

The fix is cosmetic (move `, v` out of the return). NB02 has been removed from the
re-run list and its executed output archived under `results/NB02_architecture/`.

**What the executed output did add** is the asymmetry: all 17 significant compartment
tests are IMR90 and none is H1, and in H1 the direction is near-random (13 B / 10 A)
while in IMR90 it is 23/23 B. That is now stated in Results and Discussion, and it
strengthens the PMD reading considerably.

---

## Item 8 — Horvath intercept: RESOLVED (2026-12-23, second run)

`TRUST_FILE_INTERCEPT = False` settles it. Using the §1.3 value of −0.6719161498 rather
than the +0.695507258 carried in `AdditionalFile3.csv`, NB11R returns a clipped DNAmAge
mean of **9.275 against the recorded 9.28** — a difference of 0.005 on a quantity that
was previously out by a factor of three (27.86).

The original run therefore used the §1.3 constant. The coefficient file's value is
Horvath's own published intercept, so the two differ for a reason that is now worth one
line in Methods rather than an open question: this implementation applies the clock to
raw betas without BMIQ normalisation, and the §1.3 intercept is the one that reproduces
the published ages under that choice.

Clock probe coverage also matches exactly: 270 of 353, the recorded 76.5%.

---

## Item 7 — NB11R: narrowed to CancerScore alone (2026-12-23)

Six of nine gates now pass. All three failures trace to one component.

| quantity | expected | rebuild | |
|---|---|---|---|
| n_samples | 763 | 763 | MATCH |
| n_probes | 321,174 | 321,174 | MATCH |
| clock probes | 270 | 270 | MATCH |
| DNAmAge mean | 9.28 | 9.275 | **MATCH** (was 27.86) |
| H_Instability | 6.08 | 6.105 | MATCH |
| ESSI_v2 sd | 10.37 | 9.249 | MATCH |
| ESSI_v2 mean | 48.97 | 40.158 | fails — carries C3 |
| H_ESSI_v2 | 311.86 | 199.306 | fails — carries C3 |
| **H_CancerScore** | **414.56** | **290.294** | **fails** |

Narrowing `PROMOTER_CTX` to `['TSS200']` cut the panel from 233/419 probes to 51/96 and
moved H_CancerScore from 248.26 to 290.29. Real progress, still short, and the context
list is no longer where the gap is: §1.3 specifies **4 oncogene and 3 TSG probes**, and
TSS200 yields 51 and 96.

**The spread of CancerScore says the same thing independently.** Averaging n probes
gives a spread scaling as 1/√n. The rebuild spans 0.203 (−0.139 to 0.064) against the
published 0.897 (−0.598 to 0.299), a factor of 4.42. With 40 oncogene and 64 TSG probes
contributing, 1/40 + 1/64 = 0.0406; widening the spread 4.42-fold requires that sum to
reach about 0.79. Four and three probes give 0.583 (factor 3.8); three and two give
0.833 (factor 4.5). The published values are what a panel of three to four probes per
side produces, and nothing else. Two independent routes — the H statistic and the
distribution width — point at the same panel size.

**To close:** NB11R Cell 2b (new) sweeps four gene-matching rules against three context
sets and prints the probe counts, using the manifest alone in about ten seconds. Pick
the row that lands on 4 and 3, set it, and re-run from Cell 3.

If no rule lands near 4 and 3, the original panel was a hard-coded list of seven probe
IDs rather than anything derivable from the manifest. That is a reportable finding in
its own right: the manuscript should then list CancerScore's probes by ID. What must not
happen is widening the panel until H reaches 414.56 — a different panel that hits the
same number is not the published panel.

---

## Item 12 — NB19 prerequisite guards were broken (NEW, 2026-12-23)

Cells 6, 7 and 8 each carried

```python
_missing = [n for n in _need if n not in dir()]
```

Inside a list comprehension, `dir()` returns the **comprehension's own locals** — the
literal value is `['n']` — not the enclosing namespace. Every name was therefore
reported missing and the guard fired on every run, fresh kernel or not. Verified on
CPython 3.13; PEP 709 comprehension inlining does not change it, because the
comprehension keeps its own symbol table for its own locals.

The guards were added to v3 after the run whose outputs the file carried, which is why
the stored output showed Cell 6 completing while the next execution failed on it.

Fixed to merge `globals()` and `locals()` outside the comprehension. The subgroup
checkpointing added earlier is unaffected; Cell 5 reproduced the matched folds exactly
(1.2723 beta, 1.2984 M), so NB19's headline result now stands on two independent runs.

---

## Item 13 — NB12: two fixes confirmed working; blocked only on the annotation file (2026-12-23)

The Kaggle run failed, but not on anything scientific. Two things it proved first:

**The multi-directory loader fix works.** Cell 1 loaded **213,347 DMBs across all 23
chromosomes**, of which 77,066 significant. The earlier run took the first matching
directory and stopped, giving 22,014 DMBs on 4 chromosomes — roughly 10% of the genome,
with chr6 (and therefore TARID) absent entirely.

**The build fix is confirmed against the data.** Cell 2's build check resolved the DMB
coordinates independently, from chromosome extents:

```
chr1   max 249,237,747  -> hg19   EXCEEDS hg38 length
chr6   max 171,022,916  -> hg19   EXCEEDS hg38 length
chr20  max  62,949,058  -> hg19
chrX   max 155,259,123  -> hg19
=> DMB coordinates are hg19 (4/4 chromosomes)
```

`GENOME_BUILD = 'hg19'` is therefore right, and the notebook correctly reported no
liftover needed.

**The failure:** the GENCODE download was refused —
`urlopen error [Errno 111] Connection refused`. Kaggle notebooks have internet off by
default. Nothing to do with the analysis.

**Fixed here:** Cell 2 now scans every search root for any file whose name contains
`lncRNA`, `long_noncoding` or `noncoding` and ends `.gtf`/`.gtf.gz`, prefers the one
matching the declared build, lists every candidate it found with sizes, and otherwise
fails with the three concrete routes (turn on Kaggle internet; attach the GTF as a
dataset; upload and set `MANUAL_PATHS`). The two remaining non-halting branches of the
Cell 2b audit — mixed builds, and no locus assignable — now raise instead of printing.

**The build trap to avoid.** For hg19 the file is
`gencode.v44lift37.long_noncoding_RNAs.gtf.gz`, from `GRCh37_mapping/`. The plain
`gencode.v44.long_noncoding_RNAs.gtf.gz` is hg38 and is the more commonly downloaded of
the two. Attaching it would reproduce the original invalid screen. The Cell 2b audit
already raises on that mismatch, and now covers the weaker branches too.

**Simplest route:** run NB12 on Colab, where internet is on by default and the download
in Cell 2 works unchanged. NB11R, NB14, NB18 and NB19 have all run there.

---

## Item 10 — Medulloblastoma within-subgroup control: CLOSED (2026-12-23)

All four subgroups computed. The enrichment holds in every one, on both scales.

| subgroup | n | fold (beta) | fold (M) |
|---|---|---|---|
| Group4 | 326 | 1.2329 | 1.2346 |
| SHH | 223 | 1.2427 | 1.2196 |
| Group3 | 144 | 1.3703 | 1.3512 |
| WNT | 70 | 1.4668 | 1.4036 |
| whole cohort | 763 | 1.3282 | 1.3173 |

**Read the ordering as noise, not biology.** The beta-scale fold rises monotonically as
subgroup size falls: Spearman ρ = −1.00 against n across the four, exactly what
estimation noise in a per-probe variance produces. The informative number is the
smallest — Group4, with the most samples and the most reliable variance estimates, still
gives 1.233. The whole-cohort figure sits inside the range the four span.

The matched folds reproduced a third time at 1.2723 (beta) and 1.2984 (M), identical to
both prior runs. Abstract, Results, Figure 4 caption and Methods updated; the
four-subgroup claim is restored because it is now supported.

---

## Item 7 — NB11R CancerScore: RESOLVED as not reconstructible (2026-12-23)

The Cell 2b sweep settles it. Twelve combinations — four gene-matching rules against
three promoter-context sets — and none comes near the four oncogene and three TSG probes
§1.3 specifies.

| rule | TSS1500+TSS200+5'UTR+1stExon | TSS200+1stExon | TSS200 |
|---|---|---|---|
| positional gene/context pairs | 233 / 419 | 78 / 146 | 51 / 96 |
| first listed gene only | 220 / 363 | 50 / 90 | 38 / 69 |
| probe names one gene only | 201 / 189 | 65 / 67 | 43 / 44 |
| field is exactly the gene | 102 / 99 | 29 / 31 | **26 / 30** |

The strictest rule still returns six to ten times too many probes. No manifest query
reproduces the panel, so the panel was never a manifest query: it was a curated list of
specific CpG probes. That reading is consistent with §1.3's own description — curated for
WGBS/EPIC density — and with its denominators of 38 and 43, which exceed the 13 and 15
genes the section names.

**This closes the item without fixing it, and that distinction matters.** We now know the
answer rather than guessing at it: the medulloblastoma CancerScore cannot be rebuilt from
the Methods as written, and therefore neither can H_CancerScore = 414.56 or
H_ESSI_v2 = 311.86. Recovering the original probe list from the notebook that produced it
is the only route. Until then the medulloblastoma index statistics are not independently
reproducible, which is now stated in §1.3 and in Limitations.

Do not widen the panel until H reaches 414.56. A different panel that happens to hit the
same number is not the published panel, and fitting a probe set to a target statistic
would be a worse defect than the one it papers over.

**Consequence for items 6, 9 and AUTHOR DECISION 7.** All three depend on a corrected
medulloblastoma component table. None can close until the original probe list is found.

---

## Item 3 — lncRNA screen: RUN, and negative (2026-12-23)

No longer a technical failure. 0 of 19,863 loci at FDR < 0.05, smallest q = 0.735, with
every precondition verified: 213,347 DMBs across 23 chromosomes, both sides hg19 (each
checked independently rather than declared), 200 length- and chromosome-preserving
permutations, 3,972,600 null scores.

The null's maximum (86.76) exceeds the observed maximum (36.75), so the top-ranked locus
genome-wide sits inside what shuffling alone produces. Decisive rather than underpowered.

TARID — the locus the original hypothesis was built around — has **zero** proximal DMBs
across a 387 kb gene, while 44% of all loci have at least one. The best registry member
is H19 at rank 1,455 of 19,863 (q = 0.892). Full result in
`results/NB12_lncRNA_screen/README.md`.

Manuscript updated: Introduction and Limitations now report a negative result instead of
a suspended analysis.

**One notebook correction, made after the run.** Cell 2b halted on
`MIXED BUILDS {'hg19': 6, 'hg38': 1}`. That was a false stop, and continuing past it was
right. Six loci agreed on hg19 at d = 0.000 Mb exactly; the dissenter, TARID, was being
compared against 134.2103 Mb, which is TARID's **end**. TARID spans 387 kb on the minus
strand — GRCh37 chr6:133,823,390–134,210,144, per GeneCards and NCBI — so comparing a
start against an end manufactures a 387 kb disagreement unrelated to genome build. The
reference is corrected to the sourced starts and the audit now takes a consensus of the
high-confidence loci rather than demanding unanimity; a genuine cross-build annotation
would place every locus on the same wrong build, so a real error still halts.

NB07's registry had TARID at 85.213 Mb, ~48 Mb from any of these. Three different TARID
coordinates have circulated in this project; the one now in the notebook is sourced.

**Still open:** the CpG-island filter was not applied (no `cpgIslandExt.txt.gz`
supplied), so the antisense/TSG subset rests on naming and symbol matching alone. Worth
supplying that track before the screen is written up in full.

---

## Item 12 — NB20 benchmark re-run, and what still waits on NB15 (2026-12-23)

**Closed.** The benchmark's two acknowledged weaknesses — one chromosome, and an archived
MethNet value rather than a same-session fit — are both resolved. Manuscript updated in ten
places; see CHANGELOG. Result in `results/NB20_baselines/README.md`.

Headline: MethNet 0.8834 ± 0.0054, tuned GBM 0.8895, advantage −0.0061. Pre-registered rule
returns "a simpler method suffices". Written up as equivalence, because the margin is inside
MethNet's seed SD and its best seed beats the GBM.

**Still open, blocking the ablation table:** NB15 has not finished. chr1 resumed from the
partial CSV as complete; chr19 returned full 0.8877 ± 0.0013, no_hic 0.8882 ± 0.0011, hic_only
0.0024 ± 0.0005, local_only 0.8883 ± 0.0010; chr21 has not appeared. Table 11 and §1.13 still
carry the chr1-only numbers and must not be updated until all three chromosomes are in.

Worth noting now, for when it lands: chr19 reproduces the chr1 pattern exactly — local_only is
nominally the best arm, no_hic beats full, and architecture alone is ~0. The reproduction gate
passed on both chromosomes (chr1 0.8658 against 0.8848 published, chr19 0.8885 against 0.9123),
though both fall short of published in the same direction, consistent with the 20-epoch
QUICK_MODE schedule rather than with a discrepancy.

**A question the ablation raises that no re-run answers.** `hic_only r = 0.002` with
`local_only r = 0.888` means the masked-CpG task is saturated by local autocorrelation: there is
almost no variance left for any non-local feature to explain, so the design cannot exhibit an
architecture contribution whether or not one exists. If the architecture question is to be
tested rather than merely reported as null, the target has to change — predicting the H1-to-IMR90
difference, or the residual of a local-only model, rather than the absolute level. Recorded here
as a design limitation, not a defect.

---

## Item 13 — NB15 complete; and a notebook warning that does NOT apply (2026-12-23)

**Closed.** Twelve arms on chr1, chr19 and chr21. Manuscript updated in ten places; Table 10 now
carries per-chromosome columns. Result in `results/NB15_ablation/README.md`.

The architecture null is now a three-chromosome result and is stronger than it was: removing the
branch *improves* r on every chromosome tested, and architecture alone is negative on chr21.

**A warning in NB15's output that must not be acted on.** The second verdict block prints:
"DMBs are defined from this model's divergence, so what the DMB set represents also changes."

This is false for this manuscript. DMBs are 500-CpG windows where mean H1 methylation differs
from IMR90 by more than the 99th percentile of a within-arm permutation null (`ram_sig_99`) — a
direct methylation-difference statistic with no model prediction in its definition at any stage.
The ablation result has no downstream consequence for the DMB set, Table 5, Table 7, the matched
background, or the medulloblastoma replication. The notebook text is boilerplate written for a
pipeline in which DMBs came from prediction residuals.

Recorded here because the warning is prominent in the output and would, if believed, invalidate
the half of the paper that actually survives.

**Remaining scope limit, now the honest one.** The ablation and the benchmark both rest on three
chromosomes at 300,000 windows each, with chr21 the only small chromosome. That is no longer a
single-chromosome result but it is not genome-wide either, and the manuscript says so.

**The design limitation from item 12 stands and is unaffected by completion.** With
`local_only` at 0.8606 and `architecture alone` at 0.0153, the masked-CpG task is saturated by
local autocorrelation: almost no variance remains for a non-local feature to explain, so the
design cannot exhibit an architecture contribution whether or not one exists. Testing the
architecture question properly needs a different target — the H1-to-IMR90 difference, or the
residual of a local-only model. This is a limitation of what the experiment can show, not a
defect in how it was run.

---

## Item 14 — the four ESSI component files are not on Drive (2026-12-23)

NB11 ran on Colab with Drive mounted and the full index built. None of
`MB_full_epigenetic_with_DNA_damage.csv`, `Final_DNAmAge_Robust.csv`,
`Final_Methylation_Scores.csv` or `MB_epigenetic_metrics.csv` was found.

**This closes the loop on item 7 from the other direction.** Figures 6 and 7 and the ESSI table
have two possible routes and both are now blocked:

| route | status |
|---|---|
| NB11 — assemble from fixed-02's computed components | the four inputs are not on Drive |
| NB11R — re-derive from the Methods §1.3 prose | reproduces 6 of 9 gates; CancerScore unrecoverable |

**A false lead, checked and closed.** An `ESSI_v2_per_sample_WITH_SUBTYPE.csv` uploaded earlier in
the session looked at first like NB11's output and therefore like a way to regenerate the figures
without the four inputs. It is not. Its MD5 is identical to
`results/NB11R_rebuild/ESSI_v2_per_sample_WITH_SUBTYPE_REBUILD_GATE_FAILED.csv`, already archived
and already flagged. Recomputed from it directly: DNAmAge_clipped 27.8553 against 9.28 published
(the pre-intercept-fix value), H_ESSI_v2 200.72 against 311.86, H_CancerScore 248.26 against
414.56. Only H_C2_Instability (6.105 against 6.08) reproduces. Its schema also gives it away —
`OncoScore`, `TSGScore`, `entropy` and a negative `CancerScore_raw` are NB11R's constructions,
not NB11's.

**Two defects in NB11 v2's own search, fixed in v3.** Both made its "not found" unreliable:

1. `.shortcut-targets-by-id` was in the walker's skip list. That is where Drive shortcuts resolve
   through — the exact directory the failure message instructs the user to create a shortcut
   into. A correctly-added shortcut was invisible to the search that told you to add one.
2. The similar-names hint matched `mb_` as a plain substring, so every `chr*_V6_dmb_*.csv`
   matched and filled the 20-line list, hiding any genuinely close name. Now matched on
   word-stems against a separator-normalised filename; verified to reject all four DMB-style
   names and to accept renamed variants such as `MB-epigenetic-metrics.CSV`.

`NB11_FIND_INPUTS.ipynb` added: a standalone one-cell diagnostic that walks every mount including
shared drives and the shortcut resolver, matches on word-stems, writes nothing, and prints a
verdict. Run it before concluding the files are gone.

**If they are gone.** The four came from the fixed-02 session; if that ran in a Colab runtime
without writing to Drive, the outputs went with the runtime. Places this runtime cannot see:
another Google account, Drive Trash, a local machine, an unattached Kaggle dataset, or the
fixed-02 notebook itself — if it still holds its stored cell outputs, the per-sample values can
be read straight out of them.

Until one of those turns up, `[AUTHOR DECISION 7]` stands and no medulloblastoma ESSI statistic
in the manuscript is independently reproducible.

---

## Item 15 — the Aug 7 question answered, and a real defect found in C3 (2026-12-23)

Four files were submitted with the question "is this correct, done on Aug 7". **None of them is
from Aug 7.** All are NB11R rebuild artifacts from the current session.

### What each file is

| file | identity |
|---|---|
| `ESSI_v2_per_sample_WITH_SUBTYPE.csv` (md5 155501ca) | NB11R's **post**-intercept-fix run |
| `ESSI_v2_per_sample_WITH_SUBTYPE.csv` (md5 1febdef5, uploaded earlier) | NB11R's **pre**-fix run; identical to the archived GATE_FAILED copy |
| `MB_stream_accumulators_68b268f7d9.npz` | accumulators, panel **onco 40 / TSG 64** |
| `MB_stream_accumulators.npz` | accumulators, panel **onco 165 / TSG 289** |
| `NB11R_verification_gate.csv` | the gate for the post-fix run: 6 of 9 pass |

The new CSV reproduces the uploaded gate exactly — ESSI_v2_mean 40.158, H_ESSI_v2 199.306,
H_CancerScore 290.294, DNAmAge_clipped 9.275, H_Instability 6.105. It is the rebuild, not the
source of the published figures.

**The npz files carry no date.** Every zip member timestamps 1980-01-01, which is numpy's
default for `savez`, so provenance cannot be read from them.

### The two accumulators differ in exactly one thing

`clock_mat`, `clock_idx`, `samples`, `cnt`, `n_probe`, `s1`, `s2` and `ent` are identical
(residuals of 1e-11 are float summation order). Only `onco_n`/`onco_s` and `tsg_n`/`tsg_s`
differ: **40/64 against 165/289 probes.** They are two NB11R runs under different promoter-context
rules, not two different cohorts.

### A genuine defect: `C3 = |CancerScore|` folds the score

NB11R computes `'C3_CancerScore': mm(np.abs(cancer_raw))`, citing §1.13. Absolute value is **not
monotone**, and Kruskal–Wallis is rank-based, so this changes H whenever the score changes sign.

| panel | raw range | sign | H(raw) | H(\|raw\|) |
|---|---|---|---|---|
| 165 / 289 | −0.1595 to −0.0061 | all negative | 248.26 | 248.26 |
| 40 / 64 | −0.1387 to +0.0644 | **31.8% positive** | **330.85** | 290.29 |

With the wide panel every sample is oncogene-hypomethylated relative to TSG, so the fold is a
pure sign flip and costs nothing. With the narrower panel the score straddles zero and the fold
collapses two biologically opposite states — oncogene-hypermethylated and TSG-hypermethylated —
onto the same value, costing **40 H units**.

### Why this matters for the reconstruction

Taking H on the unfolded raw score, the trend against panel size is clean and monotone:

    165/289 probes -> 248.26
     40/64  probes -> 330.85
      4/3   probes -> 414.56  (published)

H rises as the panel shrinks, exactly as the spread argument in item 7 predicted, and the
published value sits on the continuation of that trend. Two things follow. The curated-small-panel
conclusion gains quantitative support beyond the spread arithmetic. And `|CancerScore|` should be
re-examined before the next rebuild: at a 4-and-3-probe panel the score will certainly straddle
zero, so the fold will bite hardest exactly where the published panel sits. If §1.13's
`C3 = |CancerScore|` is a misreading of the original code, that alone could account for a
substantial part of the residual gap.

**Not a fix, and not a claim that the gate now passes.** It is a testable lead: re-run NB11R with
`C3 = mm(cancer_raw)` alongside `mm(|cancer_raw|)` and compare both against 414.56. Item 7 and
`[AUTHOR DECISION 7]` stand until something reproduces the published panel.

---

## Item 16 — the four files are gone, and the panel may be recoverable by search (2026-12-23)

**Settled.** The finder walked 7,978 directories and 37,526 files across MyDrive,
`.shortcut-targets-by-id`, `/content` and `/kaggle/input`. All four are absent:
`MB_full_epigenetic_with_DNA_damage.csv`, `Final_DNAmAge_Robust.csv`,
`Final_Methylation_Scores.csv`, `MB_epigenetic_metrics.csv`. The NB11 route to Figures 6 and 7
is closed unless they turn up outside this runtime.

**A bug of mine in that same finder.** The stem `essi` matches as a plain substring inside
*expr**essi**on*, *progr**essi**on* and *depr**essi**on*, so `CCLE_expression.csv`,
`CRC_Progression.csv` and the Stress_Depression notebooks all appeared as "related names" — the
same substring-collision class as the `mb_`/`dmb_` bug it was written to fix. Fixed by requiring
that a stem not be flanked by letters on both sides; verified to reject all five false positives
while still matching `ESSI_v2_per_sample_WITH_SUBTYPE.csv` and all four targets. The *exact*
filename search is an equality test and was never affected, so "the four files are absent" stands;
"no renamed copy exists" was not well supported and should be re-checked with the fixed matcher.

**Also not covered:** the finder reports only stem-matching files, so it produced no inventory of
`MyDrive/Medulloblastoma_Methylation_data/` (which holds `horvath_clock_full.csv`) or
`MyDrive/Methylation_Paper_CpG_v9_9folder/`. A curated probe list named something like
`panel.csv` or `onco_tsg_probes.txt` would match no stem and would not have been reported.

### The published CancerScore distribution is now known, and it changes the picture

NB11R Cell 6 prints the recorded targets:

    rebuild (40 onco / 64 TSG):  mean -0.0158,  range -0.139 to +0.064,  span 0.203
    published:                   mean -0.1485,  range -0.598 to +0.299,  span 0.897

Two consequences.

**The abs() lead from item 15 is weakened.** The published score also straddles zero, so if the
original used `C3 = |CancerScore|` the fold applied there too, and unfolding cannot by itself
explain the gap. Worth testing both ways, but it is no longer the leading hypothesis.

**The panel size is confirmed independently, twice.** Spread scales as 1/sqrt(n), so a 4.42x wider
published span implies about 19.5x fewer probes: 40/19.5 = 2.0 and 64/19.5 = 3.3, against the 4
and 3 that Methods §1.3 states. The sweep's closest rule returns 26 and 30, still roughly eight
times too many. The panel was a hand-curated list, not a manifest query.

### A tractable attack: recover the panel by search

We now know the target distribution (mean -0.1485, min -0.598, max +0.299, H = 414.56), the
candidate pool (51 oncogene and 96 TSG promoter probes under TSS200), and the panel size (4 and 3).
Joint enumeration is C(51,4) x C(96,3) = 3.6e10 and hopeless, **but the mean constraint is
separable**: the sample-mean of (mean_onco - mean_tsg) is mean(onco panel) - mean(tsg panel), so
each side can be enumerated independently and the differences matched. That is 249,900 + 142,880 =
392,780 evaluations rather than their product, on a 147 x 763 beta submatrix — seconds, not hours.

Surviving pairs can then be filtered on range and finally on H = 414.56. This needs the beta
matrix, which is on Drive and which NB11R already streams, so it is a cell in NB11R rather than
new infrastructure.

**Caveat to state up front if this is attempted:** a panel found by fitting to the published
statistics is a panel that *reproduces* them, not necessarily the panel that produced them. If the
search returns many candidate panels it proves little; if it returns one or two, and those probes
are the obvious canonical promoters for the named genes, that is strong evidence. NB11R's own
warning applies — do not widen or tune a panel to force 414.56 and then report it as the original.

---

## Item 17 — inventory notebook v1 was broken; its "folders do not exist" was false (2026-12-23)

v1 of `NB11_INVENTORY_FOLDERS.ipynb` reported all six target folders as non-existent, including
`Meth3DNet_TCGA`, which the finder had already listed files from. **The cell never mounted Drive.**
In a fresh Colab runtime `/content/drive/MyDrive` does not exist until `drive.mount()` runs, so
every `os.path.isdir` returned False. The output was an artefact of the missing mount and says
nothing about the user's Drive. The user confirmed by hand that five of the six folders do exist.

This is the third defect in this short run of helper notebooks, all of the same character — a
check that fails open and reports a confident negative:

1. NB11 v2 skipped `.shortcut-targets-by-id` while its error message told the user to create a
   shortcut there.
2. NB11 v3's similar-name hint matched `essi` inside *expression*, *progression* and
   *depression*, reintroducing on a new stem the substring collision v3 existed to fix.
3. This one: no mount, so every folder reads as absent.

v2 fixes it two ways. Drive is mounted and the mount **verified** — if `MyDrive` is absent the cell
now raises with an explanation rather than reporting six false negatives. And folders are resolved
by **name** across the top three levels of MyDrive instead of by hard-coded relative path, since v1
also wrongly assumed `NB11R_ESSI_v2_rebuild` sat under `Meth3DNet_TCGA` and `NB10_ESSI_Results`
under `Meth3DNet_V6`.

Tested both branches against a simulated Drive tree: the unmounted case raises with the
explanation, and the mounted case resolves nested and top-level folders, lists subdirectories with
entry counts, and flags a planted 7-line `cancer_panel_probes.txt` as a candidate.

**Standing lesson for the remaining diagnostics in this project:** a search that reports absence
must first prove it looked somewhere real. Each of the three failures above would have been caught
by asserting the search root is non-empty before trusting a negative result.

---

## Item 18 — could the four NB11 inputs be on Kaggle? (2026-12-24)

Possible, and worth ten minutes, but the evidence points elsewhere. `NB11_SEARCH_KAGGLE.ipynb`
settles it either way.

**What the filename evidence says.** Kaggle exports arrive lowercase-and-hyphenated; Colab and
Drive files keep underscores and capitals. Across every file supplied in this project, exactly two
carry the Kaggle form — both copies of `nb12-lncrna-genomewide-screen-v3.ipynb` — and NB12 is
precisely the notebook whose inputs live in a Kaggle dataset. Everything ESSI-related arrived as
`NB11_ESSI_v2_COLAB*.ipynb`, `MB_stream_accumulators.npz`, `NB11R_verification_gate.csv`: Colab
form. NB11 also reads its inputs from Drive paths, which suggests they were on Drive at some point.

So Kaggle is not the likeliest location. It is, however, cheap to rule out.

**What the search covers that nothing else has.** Two places no Drive walk can reach: every dataset
on the account with its file list, and **the output files of every saved notebook version**. The
second is the real prospect — Kaggle retains the output of a saved version indefinitely, so a file
written to `/kaggle/working` survives the session that wrote it, provided the version was saved. A
notebook that was run but never saved keeps nothing.

Read-only; lists and matches, downloads nothing. Credentials come from Kaggle Secrets or an
uploaded `kaggle.json`, never from chat.

**Priority among the remaining leads:**

1. `NB11_RESOLVE_DRIVE_IDS.ipynb` — reaches Drive Trash and "Shared with me", which the MyDrive
   walk could not see. Still the strongest.
2. `NB11_SEARCH_KAGGLE.ipynb` — this one. Cheap, definitive for Kaggle.
3. `permutation_null_medulloblastoma.csv`, which exists on Drive but not in this repository and may
   restore the medulloblastoma permutation result deleted from v19 (item 9).
4. Panel recovery by search, if the files are truly gone (item 16).

---

## Item 19 — ITEM 7 IS SOLVED. The CancerScore panel is recovered (2026-12-24)

`02-methylation-pipeline-hdac-path-fixed` is "fixed-02". It is a **Kaggle** notebook
(`WORK_DIR = "/kaggle/working"`), it ran to completion (25 of 25 cells, execution counts 5–29), and
it **writes all four of the missing files**:

| cell | writes |
|---|---|
| 7 | `Final_DNAmAge_Robust.csv` |
| 12 | `MB_epigenetic_metrics.csv` |
| 14 | `MB_full_epigenetic_with_DNA_damage.csv`, `Final_Methylation_Scores.csv` |

**Two corrections to this project's record follow immediately.** NB11's header said the four files
"were produced in Colab and live on Google Drive" — wrong; they were written to `/kaggle/working`.
And the filename-convention inference in item 18, which concluded that Kaggle was unlikely because
only NB12 had ever arrived in Kaggle form, was wrong for the same reason: it reasoned from what had
been uploaded rather than from what existed.

### The panel, recovered verbatim

Cell 11 holds explicit curated lists: **38 oncogene CpGs and 43 TSG CpGs**. Saved to
`results/NB11R_rebuild/RECOVERED_cancerscore_panel.csv`, with cell 11 verbatim in
`RECOVERED_cell11_definition.py`.

Its stored output settles everything:

```
Oncogene CpGs : 38 in registry -> 4 matched in 450K data
TSG CpGs      : 43 in registry -> 3 matched in 450K data
   Low probe coverage. Registry was designed for WGBS/EPIC arrays.
CancerScore range: [-0.5982, 0.2989]
CancerScore mean : -0.1485
```

Range and mean match the published targets (−0.598 to 0.299, mean −0.1485) **exactly**.

**Why twelve sweep combinations could never find it.** The sweep searched for a curated panel of
four and three probes. There is no such panel. There is a 38-and-43-probe registry built for
WGBS/EPIC, of which only **4 and 3 happen to exist on the 450K array**. The "4 and 3" in Methods
§1.3 is an *intersection*, not a selection — so no promoter-context or gene-matching rule over the
450K manifest could ever have reproduced it, and the spread arithmetic that pointed at a 2-to-3-probe
panel was pointing at this intersection all along.

### A second, independent defect: the sign is inverted

Cell 11 defines

    CancerScore = TSGScore - OncoScore          (high = TSG silenced + oncogene active)

and cell 14 keeps `onco_tsg_balance = onco_score - tsg_score` as a **separate column**. NB11R
computes `cancer_raw = onco - tsg` — that is `Onco_TSG_Balance`, the negation of CancerScore.

So NB11R had the wrong probes *and* the wrong sign. The `C3 = |CancerScore|` fold examined in item
15 was operating on a negated quantity, which is why that line of reasoning never closed.

### What this unblocks

Item 7, `[AUTHOR DECISION 7]`, the medulloblastoma arms of NB14 and NB18, and Figures 6 and 7.
NB11R can now be corrected against a known-correct definition rather than reconstructed from prose.
The four files themselves may also still be retrievable: `02-methylation-pipeline-hdac-path-fixed`
is a Kaggle notebook, and if any version of it was saved, Kaggle still holds its
`/kaggle/working` output. `NB11_SEARCH_KAGGLE.ipynb` looks for exactly that, and now has a known
slug to confirm against.

### Still missing

`08-essi-senescence-index-26-07.xpynb` uploaded as **0 bytes** — the transfer failed, and the
extension is `.xpynb` rather than `.ipynb`. On its name it is the ESSI assembly step and is worth
re-sending.

---

## Item 20 — ITEM 7 CLOSED. NB11R v2 passes all nine gates (2026-12-24)

```
  n_samples                     763.000   expected        763   MATCH
  n_probes                   321174.000   expected     321174   MATCH
  clock_probes_matched          270.000   expected        270   MATCH
  ESSI_v2_mean                   48.972   expected      48.97   MATCH
  ESSI_v2_sd                     10.374   expected      10.37   MATCH
  H_ESSI_v2                     311.856   expected     311.86   MATCH
  H_CancerScore                 414.556   expected     414.56   MATCH
  H_Instability                   6.105   expected       6.08   MATCH
  DNAmAge_clipped_mean            9.275   expected       9.28   MATCH
```

`probes contributing: onco 4, TSG 3`, and `C3 CancerScore: mean -0.1485 (range -0.598 to 0.299)`
against an expected mean of -0.1485 and range -0.598 to 0.299. Exact.

H_CancerScore was the failure that blocked everything: 290.29 against 414.56. It now reproduces to
three decimals. All four subgroups are labelled, 763/763.

**Closed by this:** item 7, `[AUTHOR DECISION 7]` (removed from the manuscript), and the blocks on
the medulloblastoma arms of NB14 and NB18. Figures 6 and 7 can be regenerated.

The Limitations paragraph that said "the medulloblastoma index statistics are not independently
reproducible from this manuscript as written" has been replaced with the nine matching checks and
the explanation of the panel. One sentence of the old text survives and is still true: the
label-permutation null has been run for TCGA only.

**What made it work**, for the record, since three separate things were wrong at once:

1. The panel. 38 and 43 CpGs, recovered verbatim from `02-methylation-pipeline-hdac-path-fixed`
   cell 11. The "4 and 3" in §1.3 is the array intersection, not a selection, so the twelve-rule
   sweep was searching for a panel that never existed.
2. The sign. `cancer_score = tsg_score - onco_score`; the rebuild had computed `onco - tsg`, which
   is fixed-02's separate `Onco_TSG_Balance` column.
3. The absolute value. fixed-02 applies plain `norm01`; the `|.|` came from reading
   "C3 = |CancerScore|" in §1.13 as an instruction rather than as notation.

Any one of the three left alone would have kept the gate failing.

**Next, in order:** NB18 with `N_PERM = 1000` for the medulloblastoma permutation null, which is
the Table 12 row that most needs it; then NB14's medulloblastoma arm; then NB11 for Figures 6 and 7.

---

## Item 21 — NB14 and NB18 read a STALE ESSI file; their medulloblastoma numbers are void (2026-12-24)

NB11R v2 passed all nine gates and wrote its corrected table to
`MyDrive/Meth3DNet_TCGA/NB11R_ESSI_v2_rebuild/ESSI_v2_per_sample_WITH_SUBTYPE.csv`. **That folder
is not in NB14's or NB18's `PREFERRED` search list**, so both silently loaded an older copy of the
same filename.

NB18's reproduction gate caught it, correctly, and refused to let the medulloblastoma null be
interpreted:

```
MEDULLOBLASTOMA  fitted H 76.13   best 58.86 (C3_CancerScore)   a priori 41.42
  vs NB14 archived: fitted 91.01 (d=14.88), best 83.24 (d=24.38)  -> MISMATCH
GATE FAILED.
```

TCGA matched to 0.00 on every statistic, which localises the fault to the medulloblastoma input.

### The arithmetic identifies the file uniquely

Kruskal–Wallis H grows roughly linearly with n, so a 5-fold held-out mean is about the full-sample
H divided by five:

| file | full-sample H_CancerScore | implies held-out | observed |
|---|---|---|---|
| gate-failed rebuild | 290.29 | 58.06 | **58.86** ← this run |
| gate-passed rebuild (NB11R v2) | 414.56 | 82.91 | **83.24** ← published |

So the published 91.01 / 83.24 came from a CancerScore equivalent to the one NB11R v2 has now
reproduced, and this run used the stale one. **The published medulloblastoma figures were right all
along**, and the earlier decision to revert them rather than adopt NB14 v2's 53.66 / 50.36 was
correct for the same reason.

### Fixed two ways in NB14 v3 and NB18 v3

1. `Meth3DNet_TCGA/NB11R_ESSI_v2_rebuild` added to `PREFERRED`, **first**.
2. A **provenance gate on file content**, which is the fix that matters. Before any fold is run,
   the loaded medulloblastoma file must reproduce full-sample `H_CancerScore` = 414.56 ± 35. A
   path-order fix alone would break at the next reorganisation; a content check cannot. It also
   prints the implied held-out value, so the H/5 relationship is visible rather than something to
   rediscover.

Tested on synthetic cohorts with the real subgroup sizes: a file at H ≈ 243 raises, a file at
H ≈ 417 proceeds.

### Consequence

Every medulloblastoma number in the NB14 and NB18 runs of 2026-12-24 is void. Nothing from them has
been written into the manuscript. The TCGA arm of both is unaffected and matches to 0.00.

**Re-run NB14 v3 then NB18 v3.** Expect medulloblastoma fitted ≈ 91, best ≈ 83, and a permutation
null that collapses to E[H] = 3 for four groups. The TCGA permutation null already stands:
observed 704.10 against a permuted mean of 32.16 (chance 32), delta +15.43 against a permuted mean
of −1.79, p = 0.004975 on both, 0 of 200 permutations at or above observed.

---

## Item 22 — NB08 v2: a label-fabrication path removed (2026-12-24)

`08-essi-senescence-index-26-07.ipynb` is the five-component ESSI v1 notebook (C1 DNAmAge, C2
instability + DNA damage, C3 |CancerScore|, C4 lncRNA proximity, C5 chr6 contact scores). Rebuilt
as `NB08_ESSI_senescence_index_v2.ipynb`.

**On §1.13's "C3 = |CancerScore|".** That notation belongs to this five-component ESSI v1, where
the absolute value is deliberate. ESSI **v2**, the three-component index the manuscript reports,
uses plain `norm01(cancer_score)` — which is what NB11R v2 now does, and it passes all nine gates.
So the two are consistent and item 19's removal of `abs()` from NB11R stands; the two indices are
simply different.

### The reported failure was not the real problem

The run stopped at Cell 3 with `NameError: name 'USE_FALLBACK' is not defined`. `USE_FALLBACK` IS
defined, in Cell 1. The execution counts jump 2 → 4, so Cell 1 had not run in that kernel: a stale
kernel, not a code defect. A prerequisite guard now names that cause directly.

### The real problem, and the reason this notebook could not run at all

All four component files are absent — `MB_full_epigenetic_with_DNA_damage.csv`,
`Final_Methylation_Scores.csv`, `MB_epigenetic_metrics.csv`, `Final_DNAmAge_Robust.csv`. Strategy B
needs `Final_Methylation_Scores`, so declaring "fallback mode" was misleading: there was nothing to
fall back to. `STRATEGY` is now explicit (A / B / C / none) and a clean failure explains which
inputs would satisfy it.

**Strategy C added.** NB11R v2's per-sample table supplies C1, C2, C3 and verified subtypes, and is
the only route that currently works. Tested against the notebook's full column contract on a
synthetic 763-row table: every required column is produced, and the median-split `IsAccelerated`
lands at 49.9%.

One honesty note carried in the code: GSE85212 has no chronological age, so `AgeAcceleration` under
Strategy C is DNAmAge minus the cohort median — a *relative* measure, labelled as such.

### The line that mattered most

```python
subtype_order = (['WNT']*70 + ['SHH']*223 + ['Group3']*144 + ['Group4']*326)[:len(df)]
df['Subtype'] = subtype_order
```

This fired whenever series-matrix mapping matched fewer than 10 samples, and assigned molecular
subgroups **by row position**. GSE85212 rows are not ordered that way. Every subgroup statistic
downstream would have been computed against labels unrelated to the samples — and it would have
looked right, because the group sizes would have been exactly correct.

Replaced with a hard error pointing at Strategy C. NB11R v2 demonstrates the mapping is fully
recoverable: four matching strategies against the series matrix, 763/763 matched, printed.

### C4 has no empirical support

NB12's genome-wide screen found 0 of 19,863 lncRNA loci enriched for proximal DMBs (smallest
q = 0.735), and `lncRNA_proximal_DMBs.csv` is absent in any case. C4 should be dropped from ESSI v1
rather than imputed; its absence is now non-fatal and documented at the point of use.

---

## Item 23 — NB14 v3 reproduces exactly; one more stale constant found (2026-12-24)

The provenance gate added in item 21 worked. It printed
`full-sample H_CancerScore = 414.556 -> OK` and predicted a held-out C3 of 82.91; the run returned
83.24. Medulloblastoma fitted H = 91.01 ± 6.03 and C3 = 83.24 ± 7.44, both matching the published
values exactly, with the +7.77 margin at 100% of folds and fitted weight 0.652 on CancerScore.
TCGA unchanged at 704.10 / 688.67 / 561.57.

**The medulloblastoma figures voided this morning are restored**, and the H ÷ 5 diagnosis of item 21
is confirmed end to end.

**A third instance of the same defect.** NB18 carried `apriori: 54.03` for medulloblastoma; NB14 v3
returns 63.10. The margin decides it: 91.01 − 63.10 = 27.91, which is what the manuscript reports,
while 91.01 − 54.03 = 36.98 matches nothing. 54.03 is the fold-standardised value, exactly as
531.21 was for TCGA. With `GATE_TOL = 1.0` it would have failed NB18's gate by 9.07 on a correct
run — a false negative from the gate meant to prevent them.

NB18 **v4** carries 63.10. The manuscript needs no change: it states the +27.91 margin and never the
absolute a priori value.

That is now three numbers traced to one cause — TCGA a priori 531.21, medulloblastoma a priori
54.03, and the original fold-standardisation in NB14 v1. Any remaining archived constant that is a
*weighted sum* should be treated as suspect until recomputed; single components and fitted indices
are immune, because H is rank-based and LDA is affine-equivariant.

## Closed 2026-12-24

- **ESSI per-sample table recovered.** The gate-passing NB11R v2 output is installed at
  `results/NB11R_rebuild/ESSI_v2_per_sample_WITH_SUBTYPE.csv`; all seven gate quantities
  recomputable from a per-sample table reproduce (H_CancerScore 414.556 vs 414.56 expected).
  Subgroup labels verified as a genuine per-sample join (507 adjacent-label runs across 763
  rows; all rows sourced from GSE85212_metadata), not positional assignment.
- **Table 8 and Figures 6-7 rebuilt** from that table by `scripts/make_table08_fig06_07.py`.
  All values change relative to earlier drafts and the subgroup rank order inverts; see the
  revision note in the Table 8 section. Table 8 is now `tables/Table_08_ESSI_by_subgroup.csv`.
- **Medulloblastoma permutation null complete.** 200 permutations installed under
  `results/NB18_permutation_null/`. Observed delta +7.77 exceeds all 200 permuted values
  (max +0.99). The final and `.partial` checkpoints are byte-identical, so the checkpoint was
  written from the completed run, not a stale partial.
- **450K manifest archived.** `data/annotations/HM450_annotation_subset.csv.gz` (482,421 probes,
  10 columns incl. Relation_to_UCSC_CpG_Island) subset from the 197 MB Illumina manifest.
  `Genome_Build = 37` (hg19) for all probes - a fixed anchor for the build audit below.
- **ORCID added** to CITATION.cff and .zenodo.json (0000-0002-5919-655X).

## Still open

1. **Genome build audit** - structural, OG/TSG, HLA and CpG-island analyses (NB01, NB01G,
   NB08, NB22, NB17). The 450K manifest is hg19; WGBS/Hi-C sources must be confirmed against it.
2. `OWNER/REPO` placeholders in `.zenodo.json`, `CITATION.cff` and the manuscript (line ~51).
3. Correspondence email, funding statement, acknowledgements.
4. Optional: NB18 at N_PERM = 1000 (p-floor 0.004975 -> 0.000999); delete BOTH
   `permutation_null_medulloblastoma.partial.csv` and `permutation_null_tcga.partial.csv` first.
5. Optional: NB17 island-context matched re-run, now unblocked by the archived manifest.

## Additional correction 2026-12-24 (second pass)

- **NB20 stale artefacts quarantined.** `results/NB20_baselines/baseline_results.csv` and
  `NB20_benchmark_summary.csv` carried the chr1-only run (MethNet 0.884929, GBM tuned 0.892856,
  ridge 0.848882) while the manuscript text and `tables/Table_12_benchmark_baselines.csv`
  carry the 3-chromosome run. Both moved to `results/NB20_baselines/superseded/`.
  `figures/Fig_NB20_benchmark.png` was likewise the chr1-only figure; moved to
  `figures/superseded/` and regenerated from Table 12 by `scripts/make_fig_nb20.py`.
  Current figure shows MethNet 0.8834, best baseline 0.8895, gap -0.0061.
- **Orphan figures.** Fig_NB02, Fig_NB17 and Fig_NB20 exist in `figures/` but have no
  placeholder in the manuscript. Fig_NB18 is the only NB-prefixed figure referenced.
  Numbering must be settled before submission (see HANDOVER).
- **Cosmetic defect, Fig_NB02 panel 1:** x-axis tick labels overlap into an unreadable
  "H1IMR90IMR90..." run. Needs regeneration with rotated or thinned labels.
