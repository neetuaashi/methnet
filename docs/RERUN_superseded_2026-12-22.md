# Which notebooks need re-running, and why

Ordered by what the manuscript depends on. Runtimes are from the notebooks' own
estimates. "GPU" means a Colab T4 is required; everything else is CPU.

The four tiers matter: tier 1 blocks submission, tier 2 removes the reviewer's
strongest objection, tier 3 fixes figures, tier 4 is optional.

---

## Tier 1 — blocks submission

These resolve numbers that are currently inconsistent in the manuscript.

### 1. NB18 — `NB18_permutation_null_NB14_COLAB_v2.ipynb` · ~3 min CPU

> **STATUS 2026-12-23: TCGA arm DONE** — executed, archived under
> `results/NB18_permutation_null/`, gate passed, claim survives (p = 0.005).
> The **medulloblastoma arm did not run**: its input file was absent. It stays
> blocked behind NB11R (step 2). Before re-running, set
> `NB14_PUBLISHED['TCGA']['apriori'] = 561.57` — the stale 531.21 constant makes
> the gate print a spurious MISMATCH.


**NB14 itself needs no re-run.** Its v2 output settles both cohorts and is what v20
reports (OPEN_ITEMS items 1 and 6). Use `NB14_fitted_weights_COLAB_v2.ipynb`; the other
two versions are in `notebooks/superseded/`.

**NB18 does.** Its permutation null was computed against the superseded medulloblastoma
margin of +7.77; the current margin is +3.29. The observed value still exceeds all 200
permuted values (max +1.20), so the verdict will not change, but the p-value quoted in
the manuscript should come from a run against the current components.

Set `MINMAX_APRIORI = True` so the a priori index matches NB14 v2.

---

### 2. NB11R — `NB11R_rebuild_ESSI_v2_COLAB.ipynb` · ~15 min CPU · **two fixes first**

The rebuild ran but **failed its own gate on three of nine quantities**, and its output
was then fed to NB14 v2 — which is why that run's medulloblastoma row disagreed with
the manuscript. Do not use
`results/NB11R_rebuild/ESSI_v2_per_sample_WITH_SUBTYPE_REBUILD_GATE_FAILED.csv`
as an NB14 input.

**Fix 1 — narrow the CancerScore panel.** Cell 2 found 233 oncogene and 419 TSG
promoter probes; Methods §1.3 reports 4/38 and 3/43, and 165/289 contributed. Try
`PROMOTER_CTX = ['TSS200']` and iterate until `H_CancerScore` approaches 414.56.

**Fix 2 — DNAmAge.** 27.86 against an expected 9.28. Check the intercept (Cell 2 reads
0.695507258 from the file; §1.3 states −0.6719161498 — see OPEN_ITEMS item 8), and add
Horvath's normalisation with gold-standard imputation of the 83 absent clock probes.
The cohort-mean fallback the rebuild uses is not equivalent.

**Then re-run NB14 v2 on the corrected file** with `APRIORI_ON_SCALED = False`, and
take the whole medulloblastoma row of Table 9 from that single archive. That also
settles `[AUTHOR DECISION 7]`.

---

### 3. NB18, medulloblastoma arm only — `NB18_permutation_null_NB14_COLAB_v2.ipynb` · ~2 min CPU

**Why.** Depends on both of the above. The supplied archive covers TCGA only; the
medulloblastoma permutation null has no fold file in this repository. Re-running also
makes the permutation null consistent with whichever a priori value step 1 settles on.

**Setting.** `MINMAX_APRIORI` must be set to match the decision from step 1.

---

### 4. NB12 — `NB12_lncRNA_genomewide_screen_v3.ipynb` · ~30 min CPU

**Why.** The supplied run never executed: its outputs show `V6 DMB directories found: 0`
and `DMB files found: 0` on a Kaggle environment with no inputs attached. So the
Introduction's "0/19,812 at FDR < 0.05" is not backed by any run here, while the
Discussion says the screen was invalid and removed.

v3 is the version that fixes the build mismatch — it lifts DMBs hg19 → hg38 with a
0.95 minimum conversion rate and audits coordinates in Cell 2b before ranking.

**How.** Run it on Colab against Drive, where the DMB files actually are.

**Decision either way.** If it completes, the Introduction's negative result stands
and the Discussion paragraph is deleted. If you choose not to run it, the manuscript
as corrected (v20) already takes the Discussion's position and makes no lncRNA claim.

---

## Tier 2 — removes the strongest reviewer objection

### 5. NB15 — `NB15_ablation_harness_COLAB_v4.ipynb` · 3–4 h GPU

**Why.** This is the highest-value run available. The twelve-arm ablation is currently
chr1 only, and "confirmation on a second chromosome and at full sample size is
outstanding" appears in the notes to Tables 10 and 12 and in the manuscript text.

**It is now runnable.** NB22 has built and verified `V6R_features_chr19.npz` and
`V6R_features_chr21.npz`; all three chromosomes share one construction (21-column
windows, 8 Hi-C columns, target masked in 0.0% of windows, architecture features
confirmed to differ between H1 and IMR90 blocks).

**Settings.**
```python
CHROMS = ['chr1', 'chr19', 'chr21']
FEATURE_SOURCE = 'real'
```

**Why chr19 specifically.** It is the most CpG-dense and best-predicted chromosome in
the genome — the place architecture would show if anywhere. A null there is
substantially stronger than a null on chr1 alone.

**Two things to carry.** chr19's target-to-visible-window correlation is 0.8797
against chr1's 0.7741, beyond NB22's 0.08 tolerance; this is legitimate (the
chromosomes genuinely differ in CpG density) but means absolute r is not poolable
without comment. And the contact-weighted neighbour column on chr19/chr21 was rebuilt
from NB01G's per-bin means rather than NB01's per-CpG construction, so it is close to
but not bit-identical with chr1's — either say so in Methods or re-run NB01 for those
two chromosomes for exact parity.

**Report as.** Per-chromosome table in Supplementary, mean in Table 10.

---

### 6. NB16 — `NB16_block_holdout_splitter_COLAB_v4.ipynb` · 2–4 h GPU

**Why.** The leave-one-chromosome-out arm did not run. The supplied output reads
`LOCO skipped: needs at least two chromosomes`. NB16 calls LOCO "the only arm that
cannot leak by construction, and it is the figure to quote if you want to claim
generalisation rather than interpolation" — which is exactly the claim the
Introduction currently concedes it cannot make.

**It is now runnable** for the same reason as NB15: chr19 and chr21 exist.

```python
CHROMS = ['chr1', 'chr19', 'chr21']
```

The random and block arms already reproduce exactly (0.9025 ± 0.0021 and
0.8616 ± 0.0621, 4.74% inflation), so only the LOCO arm is new.

**Note also.** NB16's own verdict is "Report BOTH numbers and **use the block value
as the headline**." The manuscript still leads with 0.8739 and reports 0.8616 as the
control. Decide whether to follow the notebook's pre-registered guidance.

---

## Tier 3 — fixes figures that show superseded results

### 7. NB11 — `NB11_ESSI_v2_COLAB.ipynb` · ~5 min CPU

**Why.** Figures 6 and 7 are both wrong in ways this notebook already corrects.

- Figure 6 shows a five-component index (C1–C5 including C4 lncRNA and C5 HLA). NB11
  drops C4 (it equals 1 − C2 exactly) and omits C5 (constant, no between-sample
  variance). ESSI v2 is a **three-component** index, which is what §1.11 and the
  Discussion describe.
- Figure 6A's H = 16.56 is the v1 value; the corrected index gives H = 311.86.
- Figure 7E shows 0.0% / 0.8% / 15.7%, which NB11 Cell 5 prints under the heading
  `[CIRCULAR, do not report]`. The reportable gradient is the `ESSI_noC1` one.

**Also.** NB11 defines "accelerated" as `AgeAcceleration > 5.0 yr`; Table 2 defines it
as > mean + 2SD (> 29.0 yr). Pick one definition and use it in both places.

---

### ~~NB02~~ — NOT NEEDED (2026-12-23)

> The `, v` return was read as corrupting the `direction` column. It does not:
> the conditional binds tighter than the comma, so the label is correct and only a
> stray `v` rides along. Executed output is archived under
> `results/NB02_architecture/`. See OPEN_ITEMS item 11. Original entry below.

### 8. NB02 — `NB02_dmb_architecture_COLAB_v5.ipynb` · ~10 min CPU, **fix the bug first**

**Why.** Cell 3 contains a bug that corrupts every verdict label this notebook writes:

```python
def direction(obs, null_mean, label_hi, label_lo):
    return label_hi if obs > null_mean else label_lo, v   # <-- returns a tuple
```

The trailing `, v` makes this return a tuple, and `v` is not a local — it leaks from
`emp_p`'s scope. So `dirn` is a tuple throughout, and the `direction` column in
`NB02_dmb_architecture_results.csv` is malformed.

**Fix.** Delete `, v` from the return statement.

**Why it matters.** The compartment result in the manuscript ("17 of 46 tests, DMBs
concentrating in the B compartment") comes from this file. Check the regenerated CSV
before citing it.

---

### 9. NB17 — `NB17_matched_background_sampler_COLAB_v8.ipynb` · ~1 h, cached after first pass

**Why.** Defence 3 — dropping cross-reactive and SNP-overlapping probes (Chen 2013;
Zhou 2017) — was skipped because no mask file was found. These are a recognised
independent source of spurious probe-level variance, and the DMB variance enrichment
is the load-bearing result of the paper.

**How.** Download the Zhou et al. 2017 HM450 mask, place it where `P_QCMASK` looks,
and re-run with `APPLY_PROBE_QC = True`.

v20 of the manuscript lists this in Limitations. Running it lets you delete that
sentence instead.

---

## Tier 4 — optional

### 10. NB20 — `NB20_benchmark_baselines_COLAB_v2.ipynb` · 20–30 min CPU + ~15 min GPU

The executed run reproduces Table 12 to six decimals and the figure is now in
`figures/Fig_NB20_benchmark.png`, so nothing is wrong with it. But NB20's own closing
note sets a pre-submission condition it has not yet met: *"This is chr1 at 300,000
windows, matching the ablation. Before submission, run at least chr19 and one small
chromosome, and ideally the full window set, so the comparison is not resting on a
single subsample."*

Since NB22 has built chr19 and chr21, run it alongside NB15 (step 5) with the same
`CHROMS` list. `RUN_METHNET = True` keeps the comparison same-session.

---

### 11. NB21 — `NB21_sequence_features_COLAB.ipynb` · ~15 min CPU

Test 2 (direction swap) would establish whether H1 → IMR90 is the harder direction.
If it is, that is a point in the paper's favour currently absent — the headline figure
was obtained on the more demanding of the two directions. One sentence in Methods.

Test 1 (CpG-density features, pre-registered threshold 0.01) would also pre-empt the
obvious "why not add sequence context?" review comment.

---

## No re-run needed

| Notebook | Status |
|---|---|
| NB00, NB01, NB01G, NB22 | Build input arrays that already exist on Drive. |
| NB19 | Medulloblastoma DMB replication reproduces Table 11 exactly. |

---

## Which notebook makes which figure

Only ten of the manuscript's figures have a generator in this repository. The rest
came from notebooks that were never supplied (the original genome-wide V6 run, the
OG/TSG surveillance, the GSE186599 validation, and the superseded ESSI v1 run).

| Manuscript figure | Generator | Status |
|---|---|---|
| Figure 1 | `scripts/make_figures.py` | **regenerated**, corrected |
| Figure 2 | `scripts/make_figures.py` | **regenerated**, corrected |
| Figure 3 | none supplied | needs the source notebook |
| Figure 4 | NB17 (panels A-D) + NB19 (E-F) | re-run both, then re-assemble |
| Figure 5a | none supplied | needs the source notebook |
| Figure 5b | `scripts/make_figures.py` | **regenerated**, corrected |
| Figure 5c | none supplied | recommend deleting |
| Figure 6 | NB11 (`Fig_ESSI_v2_medulloblastoma`) | re-run NB11 |
| Figure 7 | none supplied (ESSI v1) | needs the source notebook, or drop |
| Figure 8 | NB14 (`Fig_fitted_weights_validation`) | re-run NB14 |
| Fig S1-S3 | none supplied | needs the source notebook |
| Fig S4, S5 | none supplied | needs the source notebook |
| Fig S6 | `scripts/make_figures.py` | **regenerated** |

Supporting figures produced by the supplied notebooks, not currently in the
manuscript but worth considering as supplementary: `Fig_NB02_dmb_architecture`,
`Fig_NB15_ablation`, `Fig_NB16_block_holdout`, `Fig_NB17_matched_background`,
`Fig_NB18_permutation_null`, `Fig_NB19_medulloblastoma_dmb`, `Fig_NB20_benchmark`
(already in `figures/`, and submission-ready as it stands),
`Fig_NB21_sequence_direction`.

### Checks that need no notebook

`scripts/check_proxy_width.py` settles whether the proxy was K = 5 or K = 10 by reading
the Hi-C encoder's input width out of a saved V6 checkpoint. It is a lookup, not a
re-run.

### Regenerating from the tables

```bash
cd scripts && python3 make_figures.py
```

Rebuilds Figures 1, 2, 5b and S6 from `tables/` with the review problems already
fixed: Figure 1A is a dot plot rather than a bar chart on a truncated axis and its
annotated range matches Table 1; Figure 2 is titled for differential methylation
rather than "predicted" instability; Figure 5b distinguishes the two
lncRNA-vs-TAD-boundary rows and renders `p = 0.0000` as `p < 0.0001`.

## Remaining figure problems

| Figure | Problem |
|---|---|
| Fig_S4, Fig_S5 | `[V6 real data]` version tag in the title. |
| Fig_05a | `V6` in the panel annotations; ependymoma subgroups sum to 66 against a stated total of 68. |
| Fig_05b | Model named `Meth3D-Net V6`; "lncRNA vs TAD Boundaries" appears twice without distinguishing all-calls from insulation-minima; `p=0.0000` should be `p < 0.0001`. |
| Fig_05c | Caption describes Hi-C feature density; the figure is an HLA-locus analysis. Recommend deleting — the Discussion says per-locus analyses were withdrawn. |
| Fig_06 | `V6` tag; superseded five-component index; panel C segments do not sum to the stated ESSI. |
| Fig_07 | Panel E shows the circular acceleration gradient. |
| Fig_01 | Panel A y-axis truncated at 0.70; the annotated range (0.848–0.912) is correct and the manuscript text was wrong — now fixed in v20. |
| Fig_02 | Title and panel A say "Predicted DMBs"; under the §1.2 definition they are differentially methylated blocks, not predictions. |
| Fig_04 | Panel B legend covers the bottom two bars; panel D has no M-value intervals (none were computed). |
| Fig_08 | No panel letters; components labelled C2/C3/C4 without names; a priori bar must match the value settled in step 1. |
