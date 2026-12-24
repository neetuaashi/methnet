# Changes from v19 to v20

Every change and its reason. Nothing was changed on style grounds alone.

## Contradictions resolved

**DMB definition unified.** v19 defined DMBs two ways. §1.2 and the Abstract used a
permutation-tested H1-versus-IMR90 methylation difference with no model quantity; the
Introduction and Discussion used "large predicted-versus-observed divergence". The
§1.2 definition is kept throughout, because it is the one that keeps the tumour-variance
result independent of the model. NB15's own closing note anticipated this: "the
Introduction and Discussion currently assume the second, and would need rewording."

**Discussion opening rewritten.** It asserted "Both propositions are supported" and
immediately contradicted itself two paragraphs later, and again in the Conclusion. It
now separates the two propositions and states that the first is not supported.

**lncRNA screen.** v19 reported it three ways: an unambiguous negative result
(Introduction), a negative result (Limitations), and technically invalid and removed
(Discussion). v20 takes the Discussion's position throughout, because the only supplied
runnable version never executed. See OPEN_ITEMS item 2 to reverse this.

**Table 6 significance count.** "8 of 11 comparisons reached significance" in both
Results and Discussion. The table shows 7 Yes and 4 No. Corrected in all three places.

**Completed analysis no longer flagged as outstanding.** The paragraph after Table 11
said the within-subgroup medulloblastoma control "is outstanding and should be
completed before submission", directly after reporting its result. Deleted.

## Factual corrections

**CpG density arithmetic.** v19: "chr19 carries 1,936,110 CpGs across 59.1 Mb, one
every 30.5 bp, against chr1's 1,449,219 across 249.3 Mb, one every 172 bp — a 5.6-fold
difference in density." 1,449,219 is chr1's **window** count at stride 3, not its CpG
count; Table 1 gives 4,347,676 CpGs. Computed consistently from Table 1 the difference
is **two-fold**, not 5.6-fold. Both figures corrected and the surrounding sentence about
chr1's spacing reworded to say windows, not CpGs.

**Autosomal accuracy range.** "from 0.853 on chr4 to 0.912 on chr19" — chr13 is lower
at 0.8481. Now 0.848 to 0.912, which also matches what Figure 1A already annotated.

**Table 10 reproduction gate.** The text cited "full-model gate 0.8696"; 0.8696 is the
compartment-only arm. The full arm is 0.8689. Corrected.

**The eight-CI claim.** "all eight confidence intervals excluding 1" — Table 11 gives
intervals for the four beta-scale CpG-island contexts only; the four M-value rows have
no intervals. Now states four, and the Figure 4D caption says the M-value folds are
plotted without intervals.

**Δ vs a priori in TCGA.** Table 9 reported +142.53 while every other number in that
table reproduces an archive whose a priori value implies +172.89. The Discussion now
states +172.89 and the Table 9 cell is marked pending. See OPEN_ITEMS item 1.

## Material the code documented and the text omitted

**The proxy's cross-cell-type leak.** §1.13 said only that the methylation-derived
proxy is "invariant across the two cell types". NB00 and NB15 both state that it also
carries IMR90 methylation of neighbouring bins into every training and test input —
a leak that, in NB15's words, "travels through the features" and that no split scheme
removes. Now disclosed, with the observation that the proxy arm therefore had every
advantage and still added nothing.

**Two parameter counts.** §1.1 gave 122,113. The ablation and benchmark ran the
eight-column real-Hi-C features at 118,017 parameters (Table 10's own note; NB15
computes it as 122,113 − (40 − 8) × 128). Both are now stated, with the reason only the
Hi-C encoder's input width differs.

**Pre-registered benchmark thresholds now stated.** v19 asserted "a neural network is
not required for this task" without saying how its own pre-registered rule applied.
NB20 Cell 0 fixes that rule on **MethNet's advantage over the best baseline**: ≥ 0.02
means the model earns its complexity, 0.005–0.02 is marginal, < 0.005 means a simpler
method suffices. MethNet's advantage is −0.0079, so the rule returns the third outcome
and NB20's own output prints "A SIMPLER METHOD SUFFICES". v19's claim was therefore
exactly right; what was missing was the rule that licenses it. Now stated.

**Benchmark described as same-session.** NB20 ran with `RUN_METHNET = True`, refitting
MethNet on exactly the rows the baselines saw (three seeds: 0.8855, 0.8847, 0.8846)
rather than comparing against an archived value from a different training run. v19 did
not say this, and it is the fact that makes the comparison like-for-like.

**Three additions to Limitations.** Cross-reactive and SNP-overlapping probe masks
(Chen 2013; Zhou 2017) were never applied — NB17's Defence 3 was skipped for want of a
mask file. The ablation and benchmark are chr1 only. And no leave-one-chromosome-out
evaluation was performed, so the block holdout is the only generalisation estimate.

## Draft scaffolding removed

- Results opened "Four figures and four tables that are directly supported by the
  supplied notebooks are proposed below" — an internal memo line, and wrong (there are
  eight figures and twelve tables).
- §4 opened by describing itself as a list "across the notebooks reviewed in this
  document", with a "Status: Confirmed" bookkeeping column. Both removed.
- §1.1 referred to "V5's proxy" and contained the subjectless sentence "fixes this by
  (a)…". Rewritten without version references.
- Sentences broken by a stripped version string: "Layer B — CT-instability
  replication.'s chromatin-territory…", "was compared to's developmental Δβ", and
  three orphaned full stops ("ablated identically .", "Permutation null .", "with
  architecture .").
- A reference to "§0", which does not exist.
- Table 7's instruction to "Cross-check each against the actual GEO records before
  citing — these are as printed by the notebook".
- Shouted emphasis: MASKING, DESCRIPTIVE ONLY, CLEANEST, LOWER.

## Structure

**Section numbering.** v19 skipped §1.6, running 1.5 → 1.7 → … → 1.15. Renumbered to a
continuous 1.1–1.14, with all 32 cross-references updated. No dangling reference remains.

**Section 3** was headed "Supplementary material" but contains Tables 11 and 12, both
cited from the main text. Renamed "Confound controls and benchmarking", and Table 11
moved before Table 12 so they appear in citation order.

**Table 2's cross-reference** pointed at "§3"; the probe-coverage caveat it means is in
§1.3.

**GSE35156 added to Data Availability.** It was named in §1.13 and the ethics
statement but absent from the §4 tables — and it is the dataset the headline
architecture result rests on.

**Figure callouts.** The embedded images did not survive extraction; each is replaced
by a bracketed callout naming the file in `figures/`.

## Unchanged

Every number in Tables 1, 3a, 3b, 4, 5, 11 and 12 was verified against the manuscript
and reconciles exactly, as do the fold-wise archive and the NB16 holdout outputs. The
Abstract, Key Highlights and Conclusion were already consistent with the §1.2 DMB
definition and required no change beyond the two numeric corrections above.

## 2026-12-23 — NB18 executed (TCGA); medulloblastoma permutation claim withdrawn

**Added.** `results/NB18_permutation_null/` (200-permutation null, summary, README),
`figures/Fig_NB18_permutation_null.png/.pdf` as Figure S7, executed
`notebooks/NB18_permutation_null_NB14_COLAB_v2.ipynb` (v1 under `superseded/`).

**Results, Table 9 paragraph.** TCGA permutation figures verified against the raw
200-row output and left unchanged (32.16 ± 2.46 vs E[H] = 32; Δ = +15.43 vs permuted
mean −1.79 ± 2.01, max +7.29; 0/200; p = 0.005). Added the two null-behaviour checks
(max-selection offset of −1.79 reproduced exactly; winning component rotates 69/66/65).

**Removed.** The medulloblastoma permutation sentences — fitted H collapsing to
3.03 ± 0.69, permuted margin −0.58 ± 0.69, largest +1.20, p = 0.005. **No artefact in
this repository produces those numbers**, and the executed NB18 skipped that cohort
because its input file was absent. The margin of +7.77 is now reported on its fold-win
proportion alone. Methods, Introduction and Limitations amended to match; Limitations
no longer states that the medulloblastoma component table has been recovered.

**Strengthened.** Item 1 (TCGA a priori = 561.57) now has independent corroboration:
NB18 returns 561.57 both with and without an explicit min–max step, proving the step
is a no-op and the components are already on [0,1].

**Unchanged.** NB20: the uploaded executed v2 is the same run already incorporated
(MethNet 0.884929, tuned GBM 0.892856, ridge 0.848882; Δ −0.007927 and +0.036047).
Table 12 re-verified to six decimals; no edit required.

## 2026-12-23 (second batch) — NB02, NB17, NB19 executed output incorporated

**Added.** `results/NB02_architecture/`, `results/NB17_matched_background/` (including
the 1,000 raw matched draws and the 396,065-row TCGA per-probe cache, gzipped),
`results/NB19_medulloblastoma_dmb/`, each with a README; figures
`Fig_NB02_dmb_architecture` and `Fig_NB17_matched_background`; executed NB02 v5,
NB17 v8 and NB19 v3 (NB19 v1/v2 under `superseded/`).

**Verified unchanged.** Every NB17 and NB19 number already in the manuscript reproduces:
TCGA matched 1.1429 [1.1365, 1.1489] beta and 1.1777 [1.1696, 1.1856] M, recomputed from
the raw draws to six decimals, with all 1,000 draws above 1 on both scales; the four
island-context folds; the 99.4%/47.5% effect-retention split; the 1.359-is-a-median /
1.301-is-a-mean sweep; medulloblastoma 1.272 [1.258, 1.287] and 1.298 [1.281, 1.316];
68.4% probe overlap; the opposing confound. The FDR counts also check out: 17/46
compartment, 1/46 TAD proximity, 3/23 switching, 0/46 boundary crossing.

**Corrected — within-subgroup control.** The Abstract claimed the medulloblastoma effect
"persists within each molecular subgroup" and the Figure 4 caption described panels E
and F as showing all four. **Only Group4 was computed** (n = 326, unmatched 1.233 beta /
1.235 M); SHH, Group3 and WNT were never reached. Abstract, Results, Methods and the
figure caption now state Group4 alone, with the remainder marked pending
(OPEN_ITEMS item 10).

**Added — the compartment asymmetry.** All 17 significant compartment tests are IMR90;
none is H1. In IMR90 all 23 chromosomes point to compartment B; in H1 the direction is
near-random (13 B / 10 A) and nothing survives either null. Stated in Results and
Discussion, and folded into the PMD paragraph, where it is a prediction the PMD
explanation makes and a general architectural account does not.

**Correction to an earlier review finding.** The NB02 `, v` return was reported as
corrupting the `direction` column. It does not — the conditional binds tighter than the
comma, so the label is correct and only a stray value rides with it. NB02 is off the
re-run list (OPEN_ITEMS item 11).

## 2026-12-23 (third batch) — NB11R intercept fix confirmed; NB19 guards repaired

**NB11R: the DNAmAge fix worked.** With `TRUST_FILE_INTERCEPT = False` the rebuild returns
a clipped DNAmAge mean of 9.275 against the recorded 9.28, and 270/353 clock probes. The
§1.3 intercept of −0.6719161498 is confirmed as the one the original run used; OPEN_ITEMS
item 8 is closed. Six of nine gates now pass, up from six with a different failing set.

**NB11R: CancerScore remains the single blocker.** `PROMOTER_CTX = ['TSS200']` cut the
panel from 233/419 to 51/96 probes and moved H_CancerScore from 248.26 to 290.29, against
414.56. §1.3 specifies four and three. A new Cell 2b sweeps four gene-matching rules
against three context sets from the manifest alone, in about ten seconds, so the right
panel can be found before another ten-minute streaming pass.

**Nothing from the medulloblastoma arm entered the manuscript.** NB14 on the new rebuild
gives fitted H = 76.13, C3 alone 58.86, margin +17.28, against the published 91.01 / 83.24
/ +7.77; NB18's medulloblastoma gate accordingly reports MISMATCH on all three quantities.
Those numbers come from a file whose dominant component is still wrong, and adopting them
would repeat the error corrected on 2026-12-22. The published values stand unchanged.

**NB14 and NB18, TCGA arms: re-confirmed identical.** 704.10 / 688.67 / 561.57, margin
+15.43, on a newer Colab image (numpy 2.4.6 against 2.0.2). No manuscript change.

**Methods §1.3 now records two reproducibility findings.** The DNAmAge intercept, with the
arithmetic showing why the alternative inflates the estimate fourfold; and the fact that
the CancerScore panel cannot be reconstructed from its gene-and-context description, with
the distribution-width argument that independently pins the panel at three to four probes
per side. Limitations updated to match.

**NB19: three broken guards repaired.** Cells 6, 7 and 8 tested `n not in dir()` inside a
list comprehension, where `dir()` returns the comprehension's own locals — literally
`['n']` — so the guard fired on every run. Verified on CPython 3.13. Fixed to merge
`globals()` and `locals()` outside the comprehension. Cell 5 reproduced the matched folds
exactly (1.2723 beta, 1.2984 M), so NB19's headline now rests on two independent runs.

## 2026-12-23 (fourth batch) — NB12 annotation discovery

NB12's Kaggle run confirmed both earlier fixes: 213,347 DMBs across 23 chromosomes (the
multi-directory loader), and an independent build check resolving the DMB coordinates to
hg19 on 4 of 4 chromosomes (the `GENOME_BUILD` correction). It then stopped because the
GENCODE download was refused — Kaggle has internet off by default.

Cell 2 now finds an attached GTF under any filename, prefers the build-matching one,
lists what it found, and fails with the three routes spelled out. The mixed-build and
unassignable branches of the coordinate audit now raise rather than print. See
OPEN_ITEMS item 13; the screen itself is still unrun.

## 2026-12-23 (fifth batch) — the lncRNA screen is no longer suspended

NB12 ran to completion. 0 of 19,863 loci at FDR < 0.05 (smallest q = 0.735), on the full
213,347-DMB set across 23 chromosomes with both sides verified as hg19. The null maximum
exceeds the observed maximum, so this is a decisive negative rather than a failure to
reach a threshold. TARID has zero proximal DMBs across its 387 kb.

Introduction and Limitations now report a negative result in place of a technical
failure — a straight improvement in the manuscript's position.

Notebook corrected afterwards: Cell 2b's build audit demanded unanimity across seven
reference loci and halted when six agreed exactly and one dissented on a bad reference
value (TARID's end rather than its start, on a 387 kb minus-strand gene). Reference
corrected against GeneCards and NCBI; the audit now takes a consensus of high-confidence
loci. See OPEN_ITEMS item 3.

## 2026-12-23 (sixth batch) — NB20 re-run supersedes the chr1 benchmark

Three chromosomes (chr1, chr19, chr21; 900,000 pooled windows) with MethNet retrained
in-session rather than compared against an archived value. Both defects in the earlier
benchmark are now closed.

MethNet 0.8834 ± 0.0054 against tuned gradient boosting 0.8895. Advantage −0.0061, so the
pre-registered rule again returns "a simpler method suffices" — but the margin is now smaller
than MethNet's seed-to-seed SD, and MethNet's best seed (0.8910) exceeds the gradient-boosted
value. Reported throughout as **equivalence rather than defeat**, which is more defensible and
carries the identical consequence.

Ten passages updated: abstract (ablation and benchmark paragraphs), two key-points bullets,
Table 12 lead text, the table itself, its footnote, the protocol note, Limitations, and both
Discussion claims. `tables/Table_12_benchmark_baselines.csv` regenerated. Full result in
`results/NB20_baselines/README.md`.

Ridge's collapse from 0.8489 (chr1) to 0.8079 (three chromosomes) widens MethNet's margin over
the linear baseline from 0.036 to 0.0755, while inverse-distance weighting barely moves. Noted
in the text: one global set of linear coefficients cannot serve three methylation regimes.

**The ablation table is deliberately untouched.** NB15 is mid-run — chr1 resumed as complete,
chr19 returned four arms, chr21 outstanding. Limitations now says the benchmark covers three
chromosomes while the ablation covers one, with confirmation "in progress and not reported here".

## 2026-12-23 (seventh batch) — NB15 ablation complete on three chromosomes

108 fits (12 arms × 3 chromosomes × 3 seeds), 85.2 min GPU. The chr1 rows resumed from the
earlier partial run and reconcile with the published values to within 0.0001, confirming the
resume consumed the same data.

Ten passages updated: the Table 10 body and note, the main §1.13 ablation paragraph, the
two-local-branches sentence, two abstract paragraphs, the key-points bullet, the Experiment A/B
paragraph, Limitations, and the Conclusion. `tables/Table_10_architecture_ablation.csv`
regenerated with per-chromosome columns. Full result in `results/NB15_ablation/README.md`.

Three substantive changes to what the manuscript claims:

1. **Removing the Hi-C branch improves r on all three chromosomes** (+0.0010 / +0.0005 / +0.0010).
   No single delta clears the per-seed noise floor of ~0.0015, but the sign is consistent, which
   is what eight uninformative inputs adding noise to a fusion layer would produce. Stated as
   "worth nothing, and marginally worse than nothing" rather than merely "unchanged".
2. **Architecture alone is negative on chr21** (−0.0741 ± 0.0048), and `no_local` likewise
   (−0.0654). Trained on H1 it predicts IMR90 slightly worse than chance, so the branch transfers
   with the wrong sign rather than simply failing to transfer. The 0.0153 three-chromosome mean
   hides this; the per-chromosome values are now given everywhere the mean appears.
3. **The two local branches swap rank between chromosomes.** chr1 makes the graph branch costlier
   to remove (0.043 vs 0.033); chr19 and chr21 make the convolutional branch costlier (0.053 vs
   0.032, 0.054 vs 0.047). The previous chr1-only claim of a fixed ordering is withdrawn.

Also corrected: the comparator. NB15 judges the delta against the between-chromosome SD (0.0333)
and calls it "within fold noise". Arms are paired within chromosome, so the right noise floor is
the per-seed SD (~0.0015). Same conclusion, sharper statement — and it makes the consistent sign
informative rather than invisible. The proxy-feature agreement is now labelled chr1-only, since
those arms were not rerun.

**Not acted on, deliberately:** NB15's verdict text warns that "DMBs are defined from this
model's divergence, so what the DMB set represents also changes." That is boilerplate for a
different pipeline. DMBs here are `ram_sig_99`, a permutation test on the H1-vs-IMR90 methylation
difference, with no model prediction anywhere in their definition. The ablation has no downstream
consequence for the DMB set or the replication analyses. See OPEN_ITEMS item 13.

## 2026-12-24 — NB16 complete: leave-one-chromosome-out has run

The last outstanding analysis. LOCO had never executed; the single-chromosome setting made it
impossible and the notebook printed a one-line skip that reached the manuscript as a conceded
limitation.

| scheme | mean r | vs random |
|---|---|---|
| random | 0.8968 ± 0.0223 | — |
| block | 0.8671 ± 0.0079 | −0.0297 (3.4% inflation) |
| leave-one-out | 0.9036 ± 0.0223 | +0.0068 |

Seven passages updated: abstract, key-points bullet, the Discussion opener, Limitations, the whole
spatial-leakage paragraph, and the Supplementary S6 and S7 captions. Two table CSVs added. Result
archived in `results/NB16_block_holdout/`.

**Three substantive changes.**

1. **The inflation figure is 3.4%, not 4.7%.** The old number was chr1 alone; chr21 shows almost no
   gap (0.0087) while chr1 and chr19 show ~0.040, so the chr1-only figure overstated it.
2. **Chromosome-level leakage is absent.** LOCO does not degrade, on any of the three chromosomes.
   Limitations no longer concedes a missing LOCO arm.
3. **Stated as absence of leakage, not as improvement.** LOCO trains on 600,000 windows against the
   random split's 240,000 — 2.5× the data — and the margin is consistent to within 0.0016 across
   all three chromosomes (+0.0077, +0.0061, +0.0065), which fits a training-size effect rather than
   anything about chromosomes. Claiming a gain would not survive review.

**Also explained, because it is counterintuitive:** the block arm is harsher than the chromosome
arm. Across-split SDs of 0.0621 / 0.0450 / 0.0236 against 0.0006–0.0021 for random splits show some
5 Mb blocks are far harder than others, so accuracy is not uniform along the genome; a whole
chromosome averages over all its territory and returns to the mean.

**Archival gap closed.** The chr1 block-holdout figures were previously in the manuscript with no
`results/NB16_*` directory behind them. Both arms are now archived, with
`Supplementary_Table_S6_autocorrelation.csv` and `Supplementary_Table_S7_split_schemes.csv`.

Block size verified adequate by the notebook's own pre-registered rule: autocorrelation half-decay
is 1,000 bp and the rule required ten times that; the 5 Mb block exceeds it by three orders of
magnitude.
