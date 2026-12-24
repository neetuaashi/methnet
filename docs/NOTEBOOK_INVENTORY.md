# Which notebooks to keep — definitive list, 2026-12-24

Two separate lineages feed this manuscript, and conflating them has caused repeated confusion.

- **Kaggle lineage, numbered `02-`, `03-`, `06-`, `08-`, `nb07-`** (lowercase-hyphen names). These
  are the ORIGINALS that produced the published figures and the component CSVs.
- **Colab lineage, named `NB00`–`NB22`** (CamelCase with underscores). These are the rebuilds,
  validations and re-runs made for the manuscript.

Both matter. The Kaggle lineage is provenance; the Colab lineage is what reproduces.

## KEEP — Kaggle originals (provenance; irreplaceable)

| notebook | why |
|---|---|
| `02-methylation-pipeline-hdac-path-fixed` | **The most important file in the project.** Writes all four ESSI component CSVs; cell 11 holds the recovered 38+43 CancerScore panel and the authoritative score definitions. Closes item 7. |
| `08-essi-senescence-index` | The ESSI assembly step by its name. **Arrived as 0 bytes — re-send.** |
| `nb07-hic-tad-loop-validation-fixed-v2` | NB07 registry; provenance for the TARID coordinate correction (85.213 Mb, wrong by ~48 Mb) already recorded in the manuscript. |
| `fixed-06-cross-tumor-3d-genome-valid` | Cross-tumour validation underpinning the replication section. |

## ARCHIVE, do not delete — superseded Kaggle versions

`03-lncrna-geo-extraction-*` — five versions (`26-07`, `fixed-2`, `fixed-v3`, `fixed-v4`,
`meth3dnet-...-fixed`). Superseded by NB12's genome-wide screen, which is a proper negative on
19,863 loci. Keep one copy: they reference `Final_DNAmAge_Robust.csv` and
`Final_Methylation_Scores.csv`, so they are secondary provenance for two of the four files.

## KEEP — Colab lineage, in the repository

| notebook | state |
|---|---|
| NB00, NB01, NB01G | feature builders; not re-run, but the features everything else consumes |
| NB02 v5 | DONE |
| NB11 v4 | blocked on the four files; superseded in practice by NB11R v2 |
| **NB11R v2** | **the working route now** — recovered panel, corrected sign |
| NB12 v3 | DONE — clean negative |
| NB14 v2 | DONE for TCGA; MB arm unblocked by the panel recovery |
| NB15 v4 | DONE — 12 arms × 3 chromosomes |
| NB16 v4 | DONE — block + LOCO |
| NB17 v8 | DONE except the probe mask |
| NB18 v2 | DONE for TCGA; MB arm unblocked |
| NB19 v3 | DONE — all four subgroups |
| NB20 v2 | DONE — 3 chromosomes |

## KEEP — diagnostics (small, and they document what was searched)

`NB11_FIND_INPUTS`, `NB11_INVENTORY_FOLDERS`, `NB11_RESOLVE_DRIVE_IDS`, `NB11_SEARCH_KAGGLE`.
Not analysis. They record where the four files were looked for and found absent, which is worth
keeping as a record even now that the panel has made them less critical.

## DELETE — nothing

`notebooks/superseded/` already holds the older NB14, NB18, NB19 and the chr1-only NB20. Keeping
them costs almost nothing and each has already settled one provenance dispute in this project.

## NB21, NB22

Not used by the manuscript. Keep if the sequence-feature and extra-chromosome work may be
revisited; otherwise they are the only genuine deletion candidates, and even then archiving is
cheaper than regretting it.
