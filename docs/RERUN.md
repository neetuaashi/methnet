# What still needs running — as of 2026-12-24

Supersedes `RERUN_superseded_2026-12-23_morning.md`, which predated today's four completions.

## Status of every notebook

| notebook | state | output archived |
|---|---|---|
| NB00 | feature builder; not re-run | — |
| NB01 / NB01G | feature builders; not re-run | — |
| NB02 v5 | **DONE** | `results/NB02_architecture/` |
| NB11 v4 | **BLOCKED** — its four inputs do not exist on Drive | — |
| NB11R | **FAILS** — 3 of 9 gates; CancerScore panel unrecoverable | `results/NB11R_rebuild/` (flagged) |
| NB12 v3 | **DONE today** — clean negative, 0/19,863 | `results/NB12_lncRNA_screen/` |
| NB14 v2 | **DONE for TCGA**; MB arm blocked on NB11R | `results/NB14_fitted_weights/` |
| NB15 v4 | **DONE today** — 12 arms × 3 chromosomes | `results/NB15_ablation/` |
| NB16 v4 | **DONE 2026-12-24** — block + LOCO, 3 chromosomes | `results/NB16_block_holdout/` |
| NB17 v8 | **DONE without the probe mask**; re-run needed | `results/NB17_matched_background/` |
| NB18 v2 | **DONE for TCGA**; MB arm blocked on NB11R | `results/NB18_permutation_null/` |
| NB19 v3 | **DONE today** — all four subgroups | `results/NB19_medulloblastoma_dmb/` |
| NB20 v2 | **DONE today** — 3 chromosomes, MethNet refitted | `results/NB20_baselines/` |
| NB21 / NB22 | not used by the manuscript | — |
| NB11_FIND_INPUTS / _INVENTORY_FOLDERS / _RESOLVE_DRIVE_IDS | diagnostics, not analysis | — |

Four notebooks closed on 23 December: NB12, NB15, NB19 and NB20. NB16 closed on 24 December.

**Only NB17 remains, and only to add the probe mask.** Every other open item is data recovery.

---

## 1. NB16 — CLOSED 2026-12-24

Ran on three chromosomes with `RUN_LOCO = True`. Leave-one-chromosome-out executed for the first
time: 0.9036 ± 0.0223 against 0.8968 ± 0.0223 for random splitting, so withholding an entire
chromosome does not degrade prediction. Block holdout 0.8671 ± 0.0079, a 3.4% inflation of the
random-split figure — superseding the chr1-only 4.7%.

Reported as absence of chromosome-level leakage rather than as an improvement: the LOCO arm trains
on 2.5 times the windows of the random split, and its margin is consistent to within 0.0016 across
all three chromosomes, which fits a training-size effect. See `results/NB16_block_holdout/`.

The archival gap is also closed — the block-holdout figures now have a backing directory and two
table CSVs.

## 2. NB17 — re-run with the probe-QC mask · ~1 h · Colab, needs internet

NB17's archived result is sound but **incomplete**: it ran with no probe mask, which is
exactly why Limitations records that "cross-reactive and SNP-overlapping probe masks
(Chen et al., 2013; Zhou et al., 2017) were not applied to the 450K analyses".

The notebook already handles this. `APPLY_PROBE_QC = True`, and when no mask file is found
Cell 4 fetches the Zhou, Laird & Shen (2017, NAR 45:e22) HM450 mask automatically, which
subsumes the Chen et al. (2013) cross-reactive list. Cell 8 then drops the flagged probes
before any matching.

**So this needs no code change — only a run with internet available.** Kaggle has internet
off by default, so run it on Colab, or attach the mask as a dataset.

**What it closes.** Defence 3 of the three matched-background defences. The archived run
completed defences 1 and 2 only. Since the M-value result retains 99.4% of the naive
effect, the mask is unlikely to overturn it, but "unlikely" is not "tested", and this is a
named limitation in the paper that costs an hour to remove.

---

## 3. Blocked, not outstanding — NB11, NB11R, and the MB arms of NB14 and NB18

These are not waiting on compute. They are waiting on data that may not exist.

- **NB11** needs `MB_full_epigenetic_with_DNA_damage.csv`, `Final_DNAmAge_Robust.csv`,
  `Final_Methylation_Scores.csv` and `MB_epigenetic_metrics.csv`. A Drive walk of 7,978
  directories and 37,526 files found none of them (item 16).
- **NB11R** reproduces 6 of 9 gates. The three failures all trace to CancerScore, whose
  4-and-3-probe curated panel cannot be derived from Methods §1.3 — a 12-combination
  sweep gets no closer than 26 and 30 (item 7), and the spread arithmetic independently
  confirms the panel really is that small (item 16).
- **NB14 MB arm** and **NB18 MB arm** both consume NB11's output and are gated off until
  one of the two routes above works.

Open leads, in order of expected value:

1. `permutation_null_medulloblastoma.csv` exists on Drive but not in this repository. It
   may be the source for the MB permutation figures deleted from v19 (item 9). Needs
   provenance checking against `foldwise_H_medulloblastoma.csv` before any use.
2. `NB11_RESOLVE_DRIVE_IDS.ipynb` can reach "Shared with me", shared drives and Trash,
   which no MyDrive walk can see.
3. Panel recovery by search: the mean constraint is separable, so the candidate space is
   392,780 evaluations rather than 3.6 × 10¹⁰ (item 16).

---

## What is left

**One run: NB17 with the probe mask, ~1 h on Colab.** No code change, only internet access.

After that, every open item is data recovery — NB11's four missing inputs, NB11R's curated panel,
and the medulloblastoma arms of NB14 and NB18 that depend on them. No amount of compute closes
those.
