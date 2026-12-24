# MethNet manuscript — full handover

Everything needed to pick this up in a fresh session. Written 23 December 2026.

---

## 1. What the paper is

**Title:** Systematic ablation shows that local methylation context dominates chromatin
architecture in cross-cell-type DNA methylation prediction
**Author:** Neetu Singh, Centre for Advance Research, King George's Medical University,
Lucknow
**Status:** AACR Annual Meeting 2027 abstract accepted (control number 4096), Orlando,
2–7 April 2027. Manuscript at **v20**, not yet submittable.

**Four claims:**
1. Chromatin architecture adds nothing to per-CpG methylation prediction. Twelve
   ablation arms, two feature constructions (methylation proxy and real Hi-C from
   GSE35156), neural network and linear model alike. Ridge Δr = −0.000017.
2. A neural network is not required. Gradient boosting reaches r = 0.8929 in 33 s CPU
   against MethNet's 0.8849 after GPU training.
3. Random within-chromosome splitting inflates accuracy ~4.7% (0.9025 → 0.8616 under a
   5 Mb block holdout with a 500 kb buffer).
4. Independently of the model, regions of strong H1-vs-IMR90 differential methylation
   show elevated variance in tumour methylomes — 1.143× matched-background in 9,854
   TCGA samples, replicating in seven cohorts and 763 medulloblastomas within every
   subgroup.

Claims 1–3 are robust. Claim 4 is the empirical core.

---

## 2. Journal route

AACR offered simultaneous publication (manuscript due 11 January 2027) or regular
submission with a 20% discount, code **AOAM2027**, by 31 December 2027.

**Take the regular route.** The remaining work is a week, not three weeks. Likely
venues: *Cancer Research Communications* (open access, receptive to rigorous negative
results — exempt from the discount since its fees are already reduced), or *Molecular
Cancer Research* if the cancer findings are expanded.

Other AACR dates: abstract edits closed 4 February; embargo lifts 2 March 4:30 pm ET;
published in the journal supplement 19 March; presentations 4–7 April.

---

## 3. What was wrong with v19, and what v20 fixed

Three rounds of review covered the manuscript, the 16 figures, the 12 tables and all
16 notebooks. `CHANGELOG_v19_to_v20.md` has the full list. The substantive ones:

**Self-contradictions.** DMBs were defined two ways (permutation-tested methylation
difference in §1.2 and the Abstract; "predicted-versus-observed divergence" in the
Introduction and Discussion). The Discussion opened by asserting "Both propositions are
supported" and refuted itself two paragraphs later. The lncRNA screen was reported
three different ways across Introduction, Discussion and Limitations.

**Factual errors.** The CpG-density argument compared chr19's CpG count against chr1's
*window* count, giving a claimed 5.6-fold difference where Table 1 gives two-fold. The
autosomal accuracy range named chr4 (0.853) when chr13 is lower (0.848). Table 6 said
"8 of 11 comparisons significant" where the table shows 7. "All eight confidence
intervals" where only four were computed.

**Undisclosed material the code documented.** The methylation proxy carries IMR90
methylation into every training input — a cross-cell-type leak that, in NB15's words,
"travels through the features" and no split scheme removes. Two parameter counts exist
(the ablation ran a narrower Hi-C encoder than §1.1 documents). Probe QC masks
(Chen 2013, Zhou 2017) were never applied.

**Structure.** §1.6 was skipped (1.5 → 1.7 → … → 1.15); renumbered to a continuous
1.1–1.14 with all 32 cross-references updated. Draft scaffolding removed throughout
("V5's proxy", subjectless sentences left by a stripped version string, a reference to
"§0", shouted emphasis, instructions to self in table NOTE rows).

**Reference corrected.** GSE186599 is not Gallo et al. — **Johnston MJ et al. (2024),
TULIPs decorate the three-dimensional genome of PFA ependymoma, Cell 187, 4926–4945.e22**.
Gallo is senior author. Full author list now in the reference list.

---

## 4. The NB14 saga — read this before touching Table 9

This consumed several rounds and was resolved only when the executed v2 notebook
arrived. Both of my earlier readings were wrong; the resolution below is from the
notebook's own printed output.

**Three NB14 versions exist.** Use **`NB14_fitted_weights_COLAB_v2.ipynb`**. It is the
only one that ran both cohorts, it has the component-scale audit, and it scores the a
priori index correctly. The Kaggle version failed at Cell 0 (no input CSVs) and
produced nothing; the Colab v1 ran TCGA only and computed the a priori index on
fold-standardised columns.

**The a priori value.** v1 scored it on the StandardScaler output → 531.21, margin
+172.89. v2 scores it on the min–max components as §1.11 defines them → **561.57,
margin +142.53**. v2's audit confirms all components span exactly [0,1], so the min–max
reading is the one the data satisfy. `fitted`, `C2`, `C3`, `C4` are bit-identical
between runs — only the weighted sum moves, exactly as it must.

**v19 mixed the two:** its text quoted 531.21 (v1) while Table 9's Δ was +142.53 (v2).
v20 uses the v2 pair throughout.

**The medulloblastoma row in v19 is correct — NB14 v2's is not.** v2's medulloblastoma
run used NB11R's rebuilt ESSI file, whose verification gate failed on three of nine
quantities (DNAmAge 27.86 vs 9.28; H_CancerScore 248 vs 415; H_ESSI_v2 201 vs 312).
Kruskal–Wallis H scales with n, and a 5-fold test split is n = 763/5, which identifies
provenance exactly: NB11R's full-sample values ÷ 5 reproduce NB14 v2's held-out values
(49.65/50.36, 31.58/33.43, 40.14/41.76), while v19's held-out values × 5 reproduce the
gate's expected figures (83.24 × 5 = 416 against 414.56). v20 therefore keeps v19's
medulloblastoma numbers: 91.01 / 83.24 / +7.77 / 100% / 3.9×10⁻¹⁸.

**Open:** the medulloblastoma a priori margin (+27.91) comes from a run whose fold file
was never supplied, so it is unknown whether it carries the fold-standardisation defect
that was corrected in TCGA. Marked `[AUTHOR DECISION 7]`.

**Also new:** Methods §1.3 gives the Horvath intercept as −0.6719161498; the published
coefficient file reads +0.695507258. One of them is wrong — OPEN_ITEMS item 8.

## 5. Notebooks to re-run

Full detail in `RERUN.md`. Priority order:

| # | Notebook | Why | Cost |
|---|---|---|---|
| 1 | ~~NB18~~ | **DONE for TCGA** (2026-12-23); medulloblastoma arm blocked on NB11R | — |
| 2 | **NB11R** | closes the §1.3 provenance gap; check the CancerScore probe counts | 15 min |
| 3 | **NB12** | the supplied run never executed (`DMB files found: 0`); decides whether the lncRNA screen is reportable | 30 min |
| 4 | **NB15 + NB20** | chr1 + chr19 + chr21 in one GPU session; closes "confirmation on a second chromosome is outstanding" | 4–5 h GPU |
| 5 | **NB16** | LOCO never ran (`needs at least two chromosomes`); the only non-leaking generalisation estimate | 2–4 h GPU |
| 6 | **NB11** | Figures 6 and 7 show the superseded five-component index and the circular acceleration gradient | 5 min |
| 7 | **NB02** | **fix the bug first** — `direction()` returns a tuple because of a trailing `, v`; the 17-of-46 compartment result comes from this file | 10 min |
| 8 | **NB17** | apply the Zhou 2017 probe mask (Defence 3 was skipped) | 1 h |

No re-run needed: NB00, NB01, NB01G, NB22 (build existing inputs), NB19 (reproduces
Table 11), NB14 (v2 output is what v20 reports). NB21 optional.

**Checks needing no notebook:** `scripts/check_proxy_width.py` settles K = 5 vs K = 10
from a saved checkpoint; `scripts/make_figures.py` rebuilds Figures 1, 2, 5b and S6
from the tables.

---

## 6. Figures

Ten of sixteen have a generator in the repository. See the table in `RERUN.md`.

Regenerated and corrected: **Figures 1, 2, 5b, S6**.
From notebooks: **4** (NB17 + NB19), **6** (NB11), **8** (NB14).
**No source notebook: 3, 5a, 5c, 7, S1–S5** — find them on Drive or supply the
per-sample data.

Known problems: `V6` version tags in S4, S5, 5a, 5b, 6; the model called
"Meth3D-Net V6" in 5b, 5c, 6; Figure 5c's caption describes Hi-C feature density while
the figure is an HLA-locus analysis (recommend deleting — the Discussion withdraws
per-locus analyses); Figure 6C's segments don't sum to the stated ESSI; Figure 7E shows
the gradient NB11 labels `[CIRCULAR, do not report]`; Figure 5a's ependymoma subgroups
sum to 66 against a stated 68. `Fig_NB20_benchmark.png` is submission-ready as it is.

---

## 7. Still outstanding

- Correspondence email, funding statement, acknowledgements
- Repository URL and archived DOI (this repository, once published)
- Table 7 cohort citations — verify each against its GEO record
- **Table 8 is missing** but cited by the Figure 7 caption and the §2 heading
- K = 5 vs K = 10 (run `scripts/check_proxy_width.py`)
- NB14 v2's header still claims it reproduces "medulloblastoma fitted H=91.01" — stale,
  contradicted by its own output
- NB02's `direction()` bug
- Choose a licence (`LICENCE_NOTE.md`)

---

## 8. Facts worth carrying forward

- The two H1 WGBS tracks are byte-identical, as are the two IMR90 tracks. Two
  methylomes, not four replicates. Disclosed in §1.2; NB01G Cell 1 checks it.
- Table 1 reconciles exactly: p-arm 26,054 + q-arm 51,022 = 77,066 DMBs; CT 29,738;
  53,642,186 CpGs; mean autosomal r 0.8739.
- Tables 3a, 3b, 4, 5, 11 and 12 all reconcile against the manuscript.
- NB20's pre-registered rule is stated on *MethNet's advantage over the best baseline*:
  ≥0.02 decisive, 0.005–0.02 marginal, <0.005 a simpler method suffices. The advantage
  is −0.0079, so the rule returns the third outcome. v19's claim was right; only the
  rule was missing.
- CancerScore carries 0.627 of the fitted weight in medulloblastoma and rests on seven
  probes (4/38 oncogene, 3/43 TSG on the 450K array). NB11R calls this "the sharpest
  available line of attack on the index work." Widening `PROMOTER_CTX` is the fix.
- DMB counts appear in three units — 77,066 windows, 105,451 probes, 140,988 regions.
  Different objects; label each on first use.
