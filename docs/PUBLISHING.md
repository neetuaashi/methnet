# Publishing this repository — GitHub, then Zenodo

The order matters: **GitHub first, Zenodo second**. Zenodo mints the DOI by watching
the GitHub repository for a release, so the repository has to exist before the DOI can.

Total time: about twenty minutes, most of it waiting for the Zenodo webhook.

---

## Before you start — four things to decide

**1. Timing.** Public now, or at acceptance? Most journals require the code to be
public by publication, not at submission. Reviewers at a double-blind venue must not be
able to identify you from the repository, and this one carries your name and
institution throughout. If the target journal is double-blind, keep the repository
private and give reviewers a Zenodo *restricted* link instead.

**2. Licence.** Written as MIT for code (`LICENSE`) and CC BY 4.0 for the manuscript,
figures and tables (`LICENSE-CONTENT`). That is the conventional pairing for an
analysis repository accompanying a paper. Swap either file if your institution requires
something else — KGMU may have a policy worth checking.

**3. Two fields are placeholders** and must be filled before release:

| file | field |
|---|---|
| `CITATION.cff` | `repository-code`, `license-url`, and the commented ORCID line |
| `.zenodo.json` | `OWNER/REPO` in `related_identifiers` |

**4. What is in here, and whether you are content to publish it.** The repository
contains no primary data. It does contain derived per-sample and per-probe tables:

- `results/NB17_matched_background/probe_stats_tcga.csv.gz` — 396,065 rows of per-probe
  mean and variance across 9,854 TCGA samples. Aggregate across samples, so no
  individual-level data, but it is TCGA-derived and worth a moment's thought against
  the GDC data use terms.
- `results/NB11R_rebuild/` — per-sample index values keyed to GSE85212 sample IDs,
  derived from public GEO data.

Both are fine on the usual reading. The judgement is yours, not mine.

---

## Part 1 — GitHub

The repository is already initialised with an initial commit, so this is four commands.

```bash
# 1. create the repository on GitHub (web UI, or the CLI below)
gh repo create methnet --public --source=. --remote=origin --description \
  "Systematic ablation of chromatin architecture in cross-cell-type DNA methylation prediction"

# 2. push
git branch -M main
git push -u origin main
```

Without the `gh` CLI: create an empty repository at github.com/new — **no README, no
.gitignore, no licence**, since this repository already has all three — then

```bash
git remote add origin https://github.com/YOUR-USERNAME/methnet.git
git branch -M main
git push -u origin main
```

**Size.** 31 MB total, largest single file 15.7 MB. Comfortably inside GitHub's limits
(100 MB hard per file, 1 GB soft per repository). No Git LFS needed.

**After pushing**, fill in the two placeholders above and commit again. GitHub reads
`CITATION.cff` automatically and renders a "Cite this repository" button from it.

---

## Part 2 — Zenodo

**1.** Sign in at [zenodo.org](https://zenodo.org) with your GitHub account.

**2.** Go to the GitHub tab in your Zenodo account settings and flip the switch next to
the `methnet` repository. This installs a webhook. Nothing is archived yet — Zenodo
archives only what is released *after* the switch is on, so turning it on retroactively
does nothing for existing releases.

**3.** Back on GitHub, create a release: Releases → "Create a new release" → tag
`v1.0.0`, title "MethNet v1.0.0", and a short description. Publish it.

**4.** Within a few minutes Zenodo creates the deposit and mints two DOIs:

- a **version DOI** pointing at v1.0.0 specifically
- a **concept DOI** that always resolves to the latest version

**Cite the concept DOI in the manuscript.** A version DOI goes stale the moment you
release v1.0.1 after reviewer comments; the concept DOI does not.

**5.** Open the Zenodo deposit and check the metadata it pulled from `.zenodo.json`.
Add your ORCID if it is missing, and add the journal reference under Related
identifiers once the paper has one.

---

## Part 3 — the manuscript

One sentence in Data Availability currently reads:

> ...is available at [repository URL and archived DOI to be inserted].

Replace with the real values once you have them, for example:

> ...is available at https://github.com/YOUR-USERNAME/methnet and archived at
> https://doi.org/10.5281/zenodo.XXXXXXX.

Add the same pair to the AACR abstract if the submission portal has a code-availability
field, and to any cover letter.

---

## Releasing again later

Nine notebooks are still to be re-run (`docs/RERUN.md`), and several of them will change
numbers in the manuscript. Two reasonable approaches:

- **Release once, at submission.** Simplest, and the DOI in the manuscript is stable.
- **Release at each milestone** — v1.0.0 now, v1.1.0 when NB11R is fixed and the
  medulloblastoma row is regenerated, v2.0.0 at submission. The concept DOI tracks them
  all, and the version history is itself a record of what changed and when, which is
  worth something for a paper whose contribution is partly methodological honesty.

The second suits this project better. `docs/CHANGELOG_v19_to_v20.md` already reads like
release notes.

---

## A note on what you are publishing

`docs/OPEN_ITEMS.md` and `docs/RERUN.md` record, in detail, what is still wrong or
unverified — a gate that fails three of nine checks, a subgroup control finished for one
of four groups, a permutation null run for one cohort of two, a lncRNA screen that was
invalid and has not yet been re-run.

The instinct to clean those out before making the repository public is worth resisting.
A paper whose argument is that a widely assumed mechanism does not survive testing is
strengthened, not weakened, by a repository that shows exactly which of its own claims
are settled and which are not. Reviewers who see `GATE_FAILED` in a filename and an
honest account of why it is there will trust the numbers that *did* pass.

What does need doing before release is making sure the manuscript never claims something
the repository contradicts. That has been the single most common defect found in this
work, and it has been fixed in each case by weakening the manuscript to match the
evidence rather than the reverse.
