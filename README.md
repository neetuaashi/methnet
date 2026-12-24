# MethNet

Analysis code, derived tables and figures for three papers on DNA methylation prediction,
differentially methylated blocks (DMBs), and composite epigenetic indices.

All three draw on one analysis codebase and one set of primary accessions. They are kept in a
single repository so that shared annotation subsets, the probe mask, and the record of superseded
runs live in one place rather than being duplicated.

>  **Before publishing:** the Zenodo DOI is not yet minted. Once it is, run
> `scripts/finalise_repo.sh neetuaashi <doi>` to insert it into all three data-availability
> statements, then commit. Everything else is filled in.

---

## The three papers

| | Title | Target | Status |
|---|---|---|---|
| **A** | Three-dimensional chromatin architecture does not improve cross-cell-type DNA methylation prediction | NAR Genomics and Bioinformatics | draft complete |
| **B** | Differentially methylated blocks defined between embryonic stem cells and fibroblasts are sites of elevated methylation variance across tumour cohorts | Cancer Research Communications | draft complete |
| **C** | Fitted weights outperform a priori weights in a composite epigenetic index, but the margin is smaller than the construction history suggests | methods venue, see `docs/SUBMISSION_PLAN.md` | draft complete |

Each lives under `papers/` with its own manuscript, figures, tables and the notebooks that produced them.

```
papers/
  paper-A-architecture-ablation/   manuscript, figures 1-4 + S1-S2, tables 1-3 + S1-S2, 6 notebooks
  paper-B-dmb-variance/            manuscript, figures 1-6 + S1-S2, tables 1-5 + S1-S4, 3 notebooks
  paper-C-composite-index/         manuscript, figures 1-4, tables 1-3 + S1-S3 + data S1, 3 notebooks
```

## Shared material

```
figures/            canonical archive of all 39 figure files, with a map to paper numbering
tables/             canonical archive of all 15 derived tables, with the same map
data/annotations/   HM450 annotation subset (482,421 probes, Genome_Build = 37)
results/            per-notebook outputs, with superseded runs under results/*/superseded/
notebooks/          notebooks not specific to one paper
archive/            superseded notebook versions, retained for provenance only
scripts/            figure- and table-generating scripts
docs/               reproduction instructions, open items, correction history
```

## Primary data

All primary data are public. Nothing in this repository redistributes raw data.

| Accession | Content | Used by |
|---|---|---|
| GSE19418 | H1 and IMR90 whole-genome bisulphite sequencing (Lister et al., 2009) | A, B |
| GSE35156 | Matched hESC / IMR90 Hi-C (Dixon et al., 2012) | A, B |
| GSE85212 | Medulloblastoma 450K, n = 763 (Cavalli et al., 2017) | B, C |
| GSE186599 | Paediatric brain-tumour Hi-C (Johnston et al., 2024) | B |
| TCGA PanCancer 450K | GDC / Xena distribution, n = 9,854 | B, C |
| GSE54503, GSE39279, GSE56044, GSE48684, GSE75067, GSE36278, GSE101764 | replication cohorts | B |

## Genome build

Everything is GRCh37 / hg19.

Hi-C read pairs are distributed in hg18 and are lifted to hg19 with UCSC chain files, verified four
ways — conversion rate, monotonicity of lifted coordinates, shift distribution, and agreement of the
lifted chromosome extent with the target build — with feature construction blocked unless all four
pass (`notebooks/NB01_real_hic_features_COLAB_v7.ipynb`).

Array analyses are keyed on Illumina probe identifiers rather than coordinates and are therefore
build-independent; the manifest reports `Genome_Build = 37` for all probes.

**One known limitation.** Coordinate-based comparisons against external *gene* annotation
(oncogene/tumour-suppressor, HLA) have not completed build verification. These appear only as
supplementary descriptive material in Paper B and carry no claim. See `docs/OPEN_ITEMS.md`.

## Superseded results

Several analyses were re-run during preparation, and the superseded outputs are retained rather than
deleted, under `superseded/` subdirectories and in `archive/`. Each carries a note saying what
changed and why. The cases that matter:

- **NB20 benchmark.** An earlier chr1-only run gave MethNet 0.8849 against gradient boosting 0.8929.
  The current three-chromosome run gives 0.8834 ± 0.0054 against 0.8895. Paper A reports the latter.
- **NB11R composite index.** Three rebuild attempts failed the nine-statistic verification gate
  (H_CancerScore 248.26, 290.29, 290.29 against an expected 414.56) before one passed. Only the
  gate-passing version is used, and it is the only version shipped under `papers/paper-C-*`.
- **Four-component index.** The superseded medulloblastoma index contained an algebraically
  redundant component (C4 = 1 − C2, r = −1.00) and took CancerScore in absolute value. Correcting
  both changes every reported value and inverts the subgroup ordering. Paper C documents this in full.

## Reproduction

See `docs/RERUN.md`. Notebooks are Colab-first and expect their inputs on Google Drive; each opens
with a cell that locates its inputs and reports what is missing rather than failing late.

## Citing

See `CITATION.cff`. Once the Zenodo DOI is minted, cite the archived release rather than the
repository URL.

## Licence

Code is MIT (`LICENSE`). Manuscript text, figures and derived tables are CC BY 4.0
(`LICENSE-CONTENT`). Primary data remain under the terms of their original repositories.
