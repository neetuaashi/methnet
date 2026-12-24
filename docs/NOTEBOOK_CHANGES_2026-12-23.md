# What changed in each notebook, 2026-12-23

Every notebook in `notebooks/` is the version to run. Changes are marked in-file with
the date, each with the reason beside it, so nothing has to be taken on trust.

## 1. NB11R — `NB11R_rebuild_ESSI_v2_COLAB.ipynb` · ~15 min CPU · **the blocker**

Three changes, all in service of the three failing gates.

**`PROMOTER_CTX = ['TSS200']`** (was `['TSS1500','TSS200',"5'UTR",'1stExon']`). The wide
definition found 233 oncogene and 419 TSG promoter probes against §1.3's 4 of 38 and 3
of 43, and H_CancerScore came out at 248.26 against 414.56. If TSS200 alone overshoots,
widen one step at a time and stop at whichever reaches ~414.56 — then record it, because
that is the promoter definition the original run used.

**`TRUST_FILE_INTERCEPT = False`** (new). Cell 2 used to overwrite the pre-registered
Horvath intercept with whatever the coefficient file carried: `+0.695507258` against
§1.3's `−0.6719161498`. Both values are now printed; the §1.3 one is used. The arithmetic
is worth seeing — most paediatric samples sit on the `exp(lin)` branch, so a `+1.3674`
shift multiplies `DNAmAge + 1` by `e^1.3674 = 3.93`, against the observed 27.86 vs 9.28.

**Cache key now encodes the panel.** This is the one that would have wasted your
afternoon: `MB_stream_accumulators.npz` holds the oncogene/TSG sums, which depend on
`PROMOTER_CTX`, but the filename was fixed. Narrowing the panel and re-running would
have reloaded the old accumulators and reproduced the identical wrong CancerScore — the
fix looking like it did nothing. The filename now carries a hash of the panel, so
changing it forces a fresh pass.

## 2. NB14 v2 — `NB14_fitted_weights_COLAB_v2.ipynb` · ~5 min CPU

`APRIORI_ON_SCALED` stays `False`, with the reasoning recorded inline. Added a hard
refusal to run against any file whose name contains `GATE_FAILED` — that is how the
previous medulloblastoma run consumed NB11R's rebuild and returned fitted H = 53.66
against the published 91.01.

## 3. NB18 — `NB18_permutation_null_NB14_COLAB_v2.ipynb` · ~2 min CPU

`NB14_PUBLISHED['TCGA']['apriori']` corrected from `531.21` to `561.57`. The a priori
check now counts toward `gate_ok`; it was computed, printed as a MISMATCH, and then
ignored, which is how the stale constant survived. Same `GATE_FAILED` refusal as NB14.
The TCGA arm is done — this run is for medulloblastoma only.

## 4. NB19 — `NB19_medulloblastoma_dmb_COLAB_v3.ipynb` · ~15 min CPU

Cell 6 now writes each subgroup's row the moment it finishes and skips completed
subgroups on a re-run, so an interrupted session costs one subgroup rather than four.
At the end it names any subgroup above n = 40 that has no row and says plainly that the
within-subgroup claim is not supportable until they all do. Group4 is already done.

## 5. NB12 — `NB12_lncRNA_genomewide_screen_v3.ipynb` · ~30 min CPU

`GENOME_BUILD` changed from `'hg38'` to `'hg19'`, with an assertion. The DMB coordinates
are hg19 by construction, and Cell 2b cannot catch the mismatch because it audits the
lncRNA annotation alone — under `'hg38'` it prints a clean pass. v3 also already fixes
the loader bug that took only the first directory of V6 files (~22,000 DMBs on 4
chromosomes instead of ~213,000 on 23, with chr6 and therefore TARID absent). Attach the
cpG_v6 dataset first; the last attempt stopped at Cell 0 with `V6 DMB dir: NOT FOUND`.

## 6. NB15 + NB20 — one GPU session, 4–5 h

Both set to `CHROMS = ['chr1', 'chr19', 'chr21']`: chr1 is the published reference, chr19
the most CpG-dense and best-performing, chr21 small and fast.

NB20 needed a real change. It read `load_chrom(CHROMS[0])` and silently benchmarked chr1
alone however many chromosomes were listed. It now subsamples each chromosome, splits
train/val/test on that chromosome's own four sample blocks, and concatenates. Splitting
before pooling is not cosmetic: the H1/IMR90 block boundaries are per-chromosome, so
pooling first would mix cell types across the train/test divide and destroy the
cross-cell-type design without any error.

NB20 also now states that the archived chr1 reference of 0.8689 is not a like-for-like
comparator once `CHROMS` extends past chr1; the decision rule uses the in-session value.

## 7. NB16 — `NB16_block_holdout_splitter_COLAB_v4.ipynb` · 2–4 h GPU

`CHROMS = ['chr1','chr19','chr21']`, which is what makes LOCO run at all — the previous
execution printed `LOCO skipped: needs at least two chromosomes` in one easy-to-miss
line, and the omission reached the manuscript. An assertion now fails loudly instead.

## 8. NB11 — `NB11_ESSI_v2_COLAB.ipynb` · ~5 min

No code change: the current figure cell already avoids both defects in the published
Figures 6 and 7. A header documents them so the next person does not reintroduce either.
Figure 6C's stacked segments did not sum to the stated ESSI (gaps 1.4 / −3.2 / −3.7 /
−4.9); panel C here is a correlation matrix, and if a stacked decomposition is ever
wanted, assert the segments sum to ESSI before drawing it. Figure 7E plotted the gradient
NB11 itself labels `[CIRCULAR, do not report]`; panel B plots the circular and corrected
versions side by side and labels the first as inflated — do not crop it to the red bars.

## 9. NB17 — `NB17_matched_background_sampler_COLAB_v8.ipynb` · ~1 h

The probe-QC machinery was already complete and had simply never had a mask to read,
which is why Limitations records the masks as not applied. Cell 1 now fetches the Zhou,
Laird & Shen (2017) HM450 manifest, writes the `MASK_general` probes to
`450k_probe_mask.csv`, and hands it to the existing code, which drops them before any
variance is computed. A failed download is not fatal.

This is an addition, not a correction: the current 1.143 / 1.178 figures stand. Expect
them to move a little once masked probes are removed; if the matched intervals still
exclude 1, the Limitations entry can be deleted outright.

---

## Appendix — inventory check against the sixteen uploaded notebooks

All sixteen are in `notebooks/`. Comparing code cells only:

| notebook | repo vs upload |
|---|---|
| NB00, NB01, NB01G, NB02, NB21 | identical |
| NB11, NB11R, NB12, NB14, NB15, NB16, NB17, NB18, NB19, NB20 | repo is the patched version |
| NB22 | repo is **newer** than the upload |

NB22 is the one worth noting: the repo copy already carries a file-discovery fix the
uploaded copy does not. Checking whether that fix had been applied elsewhere turned up
the same latent bug in **NB16 and NB21**, now fixed in both:

```python
if os.path.exists(p) and os.path.getsize(p) > 100: return p   # before
if os.path.isfile(p) and os.path.getsize(p) > 100: return p   # after
```

`os.path.exists()` is true for directories, and `getsize()` on a directory returns about
4096, which passes the `> 100` test. The path is then handed to `np.load` or `read_csv`
and fails with an error that points at the file rather than at the lookup.

This is not a hypothetical in this project. NB19's own output shows the Drive layout
contains folders named exactly like the file inside them:

```
/content/drive/MyDrive/Medulloblastoma_Methylation_data/
    GSE85212_..._beta_values.txt/GSE85212_..._beta_values.txt
```

A walk over that tree hits the directory first. NB16 is about to run on three
chromosomes and NB21 reads the same feature files, so both were worth fixing before the
GPU session rather than during it.

The second edit in each is the same fix applied to the index-based fallback path, which
had no `isfile` guard at all.

## NB11_ESSI_v2_COLAB_v2.ipynb — Colab-first rewrite of Cell 0

Supersedes `NB11_ESSI_v2_COLAB.ipynb` (kept for provenance). Only Cell 0 and two markdown
cells changed; every analysis cell is untouched.

**Why.** A Kaggle run stopped with `FileNotFoundError: None of the medulloblastoma result CSVs
were found`. That was a correct diagnosis of the wrong environment rather than a bug: the four
inputs were produced in Colab and live on Drive, and are in no attached Kaggle dataset. But the
old cell tested `/kaggle/input` **before** `/content`, so it preferred Kaggle whenever both
looked available.

**Three changes.**

1. Colab is detected first; Kaggle now prints an up-front note that this notebook expects Drive
   files, instead of discovering it at the bottom of the cell.
2. Discovery is faster. Known project folders are checked first, the same `PREFERRED` pattern
   NB15 and NB20 use on Drive. The old version ran a full recursive glob of MyDrive **once per
   filename** — seven complete walks of the account, slow enough on a large Drive to look like a
   hang. The deep walk is now a single cached index, built only on the first miss, skipping
   hidden dirs, `.shortcut-targets-by-id` and `.Trash`.
3. The failure message is diagnostic. It lists files with similar names that *were* found, and on
   Colab it names the usual cause: inputs sitting in a Shared drive or in "Shared with me",
   neither of which mounts under MyDrive without a shortcut.

**Tested** on three simulated layouts: nothing present (clean failure with Colab guidance), only a
similarly-named file buried deep (the hint fires and names it), and the real file in a preferred
folder (shallow hit, found without the index). All 22 cells parse; JSON valid.

Output still goes to `MyDrive/Meth3DNet_TCGA/NB11_ESSI_v2/`, and
`ESSI_v2_per_sample_WITH_SUBTYPE.csv` is still written alongside, since that is the filename NB14
and NB18 look for first.

## NB20 — the repository held the chr1-only executed copy (corrected 2026-12-23, 17:35)

The notebook in `notebooks/` had its source patched to three chromosomes earlier today but still
carried the **outputs of the chr1-only run**: the banner printed `chromosomes ['chr1']`, MethNet
0.8849 ± 0.0004, tuned GBM 0.8929, gap −0.0079. So the file looked current while its stored output
was pre-patch.

The manuscript and `results/NB20_baselines/` were never wrong — both carry the three-chromosome
run (900,000 pooled windows, MethNet 0.8834 ± 0.0054, tuned GBM 0.8895, gap −0.0061). The gap was
in provenance only: the notebook shipped alongside those numbers did not produce them.

Fixed by installing the executed three-chromosome notebook as
`NB20_benchmark_baselines_COLAB_v2.ipynb`, with the chr1-only copy kept at
`notebooks/superseded/NB20_benchmark_baselines_COLAB_v2_chr1only_SUPERSEDED.ipynb`.

**How to tell these two apart at a glance:** the superseded copy prints `chromosomes ['chr1']` and
`visible positions per window: 12.3 of 21`; the current one prints the three-chromosome list,
`pooled over 3 chromosomes: 900,000 windows` and `11.7 of 21`.

## NB19 — which copy is the working one

Two NB19 v3 files are in circulation and only one runs:

| | guards | outputs |
|---|---|---|
| repository copy | fixed (`_ns = dict(globals()); _ns.update(locals())`) | 6 cells, all four subgroups |
| the older copy | broken (`n not in dir()`) | none |

The broken form fails on **every** run: inside a list comprehension `dir()` sees only the
comprehension's own scope, so the guard reports every prerequisite missing and raises `NameError`
before the cell body executes. Verified on CPython 3.13.

All three guards in the repository copy are live and use the fixed form; the `dir()` text that
still appears in that file is inside the explanatory comments only.

## NB11R v2 — the panel recovery applied (2026-12-24)

`NB11R_rebuild_ESSI_v2_COLAB_v2.ipynb`. Four changes, all traced to
`02-methylation-pipeline-hdac-path-fixed` cell 11, which is the code that produced the published
figures. v1 kept for provenance.

1. **The recovered panel replaces the gene derivation.** 38 oncogene and 43 TSG CpGs, read verbatim
   out of fixed-02 rather than retyped. `USE_RECOVERED_PANEL = False` reverts.
2. **Panel wired into Cell 3** in place of `panel_probes(ONCO_GENES)`. The registry is
   array-agnostic; intersecting it with the 450K manifest is what yields the 4 and 3 that Methods
   §1.3 reports. The streaming pass in Cell 5 performs that intersection regardless
   (`ch.index.isin(ONCO_P)`), so passing the full registry is safe.
3. **Sign corrected.** `cancer_raw = onco - tsg` became `tsg - onco`. fixed-02 defines
   `cancer_score = tsg_score - onco_score` and keeps `onco - tsg` as a *separate*
   `Onco_TSG_Balance` column. v1 was computing the exact negation of the published quantity.
4. **`abs()` removed from C3.** fixed-02 applies `norm01(cancer_score)` with no absolute value. The
   `|.|` came from reading "C3 = |CancerScore|" in §1.13 as an instruction rather than as notation,
   and since `abs()` is not monotone it altered the Kruskal–Wallis statistic whenever the score
   crossed zero — which, with the correct panel, it does (published range −0.598 to +0.299).

**One further difference, not yet applied.** fixed-02 cell 12 computes instability as a rank
composite, `(cpg_variance.rank(pct=True) + entropy_scores.rank(pct=True)) / 2`, where NB11R uses
`mm(instab_raw)`. NB11R's instability gate already passes (6.105 against 6.08), so this is left
alone pending the next run; if H_ESSI_v2 still misses after the three corrections above, this is the
next thing to change.

All cells parse; JSON valid.

## NB17 v9 — the mask URL was dead, plus three consequences (2026-12-24)

`NB17_matched_background_sampler_COLAB_v9.ipynb`. v8 kept for provenance.

The 2026-12-24 run failed with `mask fetch failed (HTTP Error 403: Forbidden)`, so defence 3 still
had not run even after the earlier "fix". The host `zwdzwd.s3.amazonaws.com` is dead; the resource
moved to Wanding Zhou's server at CHOP. Four changes:

1. **Current URLs, tried in order.** `https://zhouserver.research.chop.edu/InfiniumAnnotation/current/HM450/HM450.hg19.manifest.tsv.gz`,
   then the hg38 equivalent. A list rather than one hard-coded host, so a single dead server cannot
   silently skip the defence again. hg19 first for consistency with the DMB coordinates, though for
   masking it makes no difference — the mask is applied by probe ID, not position.
2. **`M_general` accepted.** Releases after 2021 renamed the recommended-masking column from
   `MASK_general` to `M_general`. v8 accepted only the old spellings, so even a successful download
   would have been discarded as "mask columns unexpected".
3. **Discovery filenames widened.** v8 searched for `HM450.hg19.mask.tsv`, a name the Zhou resource
   has never used, while its own instructions told the user to download
   `HM450.hg19.manifest.tsv.gz`. A correctly supplied file would not have been found.
4. **A manifest is routed through the mask builder, not used as a probe list.** Change 3 introduced
   a trap worth recording: Cell 3 treats `P_QCMASK` as a ready-made list of probes to drop, so
   pointing it at a raw manifest would have masked all 485,577 probes and emptied the analysis.
   The notebook now detects a manifest by name and reads its mask column instead. Verified on all
   four input states — nothing found, prebuilt list, manifest, legacy mask tsv — that the right
   branch is taken in each.

**Still blocked from this session:** both `zwdzwd.s3.amazonaws.com` and
`zhouserver.research.chop.edu` are refused by the sandbox network policy, and the canonical GitHub
mirror `zhou-lab/InfiniumAnnotationV1` is a 13 GB repository. The file has to be downloaded in a
browser and supplied to the session; the notebook now prints those steps at the point of failure.
