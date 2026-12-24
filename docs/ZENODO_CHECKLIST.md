# Zenodo deposit checklist

`.zenodo.json` in the repository root carries the metadata. Zenodo reads it automatically when a
GitHub release triggers the integration; it is also the reference if you deposit by hand.

## Route 1 — GitHub integration (recommended)

1. Push the repository to GitHub (see `docs/GITHUB_SETUP.md`).
2. At https://zenodo.org/account/settings/github/ , switch the repository **on**.
3. Run `scripts/finalise_repo.sh <owner>` and commit, so no `OWNER` placeholder is archived.
4. Create a GitHub release tagged `v1.0.0`. Zenodo archives it and mints a DOI automatically.
5. Zenodo issues two DOIs: a **concept DOI** that always points at the newest version, and a
   **version DOI** for this release. Cite the version DOI in the manuscripts.
6. Run `scripts/finalise_repo.sh <owner> <version-doi>` to replace the
   `[repository URL and archived DOI to be inserted]` placeholder in all three manuscripts,
   then commit and tag `v1.0.1`.

The ordering matters: the DOI does not exist until the release is archived, so the manuscripts
cannot carry it in the release that mints it. Minting first and patching second is normal.

## Route 2 — manual deposit

Upload a zip of the repository at https://zenodo.org/deposit/new and copy the fields from
`.zenodo.json` by hand. Choose **Software** as the upload type and MIT as the licence.

## Before pressing publish

- [ ] `scripts/finalise_repo.sh` run; `grep -rn OWNER .` returns nothing
- [ ] No raw primary data in the deposit — only derived tables, figures and code
- [ ] `results/*/superseded/` retained, each with its note
- [ ] ORCID 0000-0002-5919-655X present in `.zenodo.json` and `CITATION.cff`
- [ ] Funding and acknowledgements added to all three manuscripts
- [ ] Decide whether to embargo until the first paper is accepted

## A note on timing

Publishing on Zenodo is irreversible: a DOI, once minted, cannot be withdrawn, only superseded by a
new version. If any manuscript may still change substantively, either embargo the deposit or wait
until the first acceptance. Minting now is still reasonable — a preprint-stage DOI is normal, and
new versions are cheap — but it is a decision worth making deliberately rather than by default.

## Files deliberately excluded

- `probe_stats_tcga.csv.gz` (16 MB of per-probe TCGA statistics) is kept in the repository but is
  derived, not primary; it can be regenerated from the public TCGA distribution by NB17.
- The full 197 MB Illumina HumanMethylation450 manifest is **not** included. A 482,421-probe,
  10-column subset is, at `data/annotations/HM450_annotation_subset.csv.gz`, which is sufficient for
  every analysis here. The full manifest is available from Illumina.
