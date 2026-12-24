# What still needs running — as of 2026-12-23

Supersedes the earlier list (kept as `RERUN_superseded_2026-12-22.md`). Four of the
original eight entries are closed.

## Status of every notebook in `notebooks/`

| notebook | state | output archived |
|---|---|---|
| NB00 | feature builder; not re-run | — |
| NB01 / NB01G | feature builders; not re-run | — |
| NB02 v5 | **DONE** — and no longer needs a fix | `results/NB02_architecture/` |
| NB11 | not re-run — Figures 6 and 7 | — |
| NB11R | **FAILS** — 3 of 9 verification gates | `results/NB11R_rebuild/` (flagged) |
| NB12 v3 | **never executed** — build error fixed today, not yet run | — |
| NB14 v2 | **DONE** — a priori settled at 561.57 | `results/NB14_fitted_weights/` |
| NB15 v4 | not re-run — chr1 only so far | — |
| NB16 v4 | not re-run — LOCO never ran | — |
| NB17 v8 | **DONE** | `results/NB17_matched_background/` |
| NB18 v2 | **DONE for TCGA**; MB arm blocked | `results/NB18_permutation_null/` |
| NB19 v3 | **headline DONE**; subgroup control 1 of 4 | `results/NB19_medulloblastoma_dmb/` |
| NB20 v2 | **DONE** — chr1 only | `results/NB20_baselines/` |
| NB21 / NB22 | not used by the manuscript | — |

Everything in `notebooks/` is the current version. `notebooks/superseded/` holds the
older ones, kept only for provenance.

---

## 1. NB11R — the one blocker · ~15 min CPU

Nothing else in the index analysis can move until this passes its gate. It currently
fails on three of nine checks:

| quantity | expected | rebuild | |
|---|---|---|---|
| H_ESSI_v2 | 311.86 | 200.72 | FAIL |
| H_CancerScore | 414.56 | 248.26 | FAIL |
| DNAmAge mean | 9.28 | 27.86 | FAIL |

Two separate causes, both in Cell 2.

**CancerScore panel far too broad.** It found 233 oncogene and 419 TSG promoter probes
against the 4 of 38 and 3 of 43 that §1.3 specifies; 165 and 289 contributed. Narrow
`PROMOTER_CTX` — try `['TSS200']` — and iterate until H_CancerScore approaches 414.56.

**DNAmAge three times too high.** Cell 2 overrides the pre-registered intercept with
whatever it reads from the file and printed `+0.695507258`, where §1.3 states
`−0.6719161498`; those differ in sign as well as magnitude. The intercept alone is
unlikely to explain a 3× inflation: the Horvath clock also expects BMIQ normalisation
against a gold standard and imputation of the 83 absent clock probes from Horvath's
reference means, and NB11R applies coefficients to raw betas instead.

## 2. NB14 v2, medulloblastoma arm · ~5 min CPU

Once NB11R passes, re-run with `APRIORI_ON_SCALED = False` on the corrected file. This
regenerates the whole Table 9 medulloblastoma row from one archive and settles
`[AUTHOR DECISION 7]` (OPEN_ITEMS item 6).

## 3. NB18, medulloblastoma arm · ~2 min CPU

Needs only `ESSI_v2_per_sample_WITH_SUBTYPE.csv` to exist. **Before running, set
`NB14_PUBLISHED['TCGA']['apriori'] = 561.57`** — the stale 531.21 constant makes the
gate print a spurious MISMATCH (OPEN_ITEMS items 1 and 9). The TCGA arm is done and
does not need repeating.

## 4. NB19, the three remaining subgroups · ~15 min CPU

Runtime > Run all, so Cell 6's prerequisite guard passes. SHH (n = 223), Group3
(n = 144) and WNT (n = 70). Group4 is done. Restores the four-subgroup sentence and
Figure 4 panels E and F (OPEN_ITEMS item 10).

## 5. NB12 — decides the lncRNA question · ~30 min CPU

**The build error is fixed but the notebook has never executed.** `GENOME_BUILD` was
`'hg38'` while the DMB coordinates are hg19; it is now `'hg19'` with an assertion that
makes the mismatch impossible to repeat silently. Cell 2b could never have caught it —
it audits the lncRNA annotation alone, so under `'hg38'` it prints a clean pass.

Run v3, not the Kaggle variant: v3 also fixes a loader bug that took only the first
directory of V6 DMB files and so screened ~22,000 DMBs on 4 chromosomes instead of
~213,000 on 23 — chr6, where TARID sits, was not even loaded. Both failures had to be
fixed before the screen could mean anything.

Attach the cpG_v6 dataset first; the run that produced the uploaded output stopped at
Cell 0 with `V6 DMB dir: NOT FOUND`.

Either outcome is reportable. A null result retires the screen honestly; hits at
antisense loci near tumour-suppressor promoters are the actual product.

## 6. NB15 + NB20 together · 4–5 h, one GPU session

`CHROMS = ['chr1','chr19','chr21']`, `FEATURE_SOURCE = 'real'`, `RUN_METHNET = True`.
Both the ablation and the benchmark currently rest on chr1 at 300,000 windows, which
the Limitations section concedes. Run them in the same session so the comparison stays
same-code and same-rows.

## 7. NB16 · 2–4 h GPU

Same three chromosomes. LOCO has never run — NB16 printed
`LOCO skipped: needs at least two chromosomes`. The only generalisation estimate in the
paper is the contiguous-block holdout, which removes local but not chromosome-level
leakage.

## 8. NB11 · ~5 min

Regenerates Figures 6 and 7. Figure 6C's stacked segments do not sum to the stated ESSI
(gaps 1.4 / −3.2 / −3.7 / −4.9) and Figure 7E plots the gradient NB11 itself labels
`[CIRCULAR, do not report]`.

## 9. NB17, probe mask · ~1 h

Not a correction — an addition. Apply the Zhou et al. (2017) cross-reactive and
SNP-overlapping probe mask to the 450K analyses. Listed in Limitations as not done.

---

## Closed since the previous list

- **NB02** — removed. The `, v` return was read as corrupting the `direction` column;
  Python's conditional binds tighter than the comma, so the label is correct and only a
  stray value rides along. No re-run needed (OPEN_ITEMS item 11).
- **NB18, TCGA arm** — done, claim survives at p = 0.005.
- **NB17** — done and verified from the raw 1,000 draws.
- **NB20** — done, with MethNet retrained in-session.

## Needs no notebook

- `scripts/check_proxy_width.py` — settles K = 5 vs K = 10 from a saved checkpoint.
- `python3 scripts/make_figures.py` — rebuilds Figures 1, 2, 5b and S6 from `tables/`.
