# Publishing this repository to GitHub

The repository is prepared but not yet pushed. No GitHub account was linked to the session that
built it, so the owner is left as the placeholder `OWNER`.

## Steps

```bash
# 1. fill the owner placeholder
scripts/finalise_repo.sh <your-github-username>

# 2. initialise and commit
git init
git add .
git commit -m "MethNet: analysis code and derived results for three papers"
git branch -M main

# 3. create the repository on GitHub, then
git remote add origin https://github.com/<your-github-username>/methnet.git
git push -u origin main
```

If you have the GitHub CLI authenticated, steps 3 can be replaced by:

```bash
gh repo create methnet --public --source=. --remote=origin --push
```

## Public or private

Make it **public** if you intend to cite it in the manuscripts, which all three currently do — a
data-availability statement pointing at a private repository will be queried during review.

Make it **private** for now if you would rather not expose draft manuscripts before submission. In
that case either remove `papers/*/manuscript/` from the first public release, or keep the repository
private until the first paper is accepted and mint the Zenodo DOI at that point.

## What is already set

- `.gitignore` excludes checkpoints, caches and large intermediates
- `LICENSE` (MIT) for code, `LICENSE-CONTENT` (CC BY 4.0) for manuscripts, figures and tables
- `CITATION.cff` with ORCID 0000-0002-5919-655X
- `.zenodo.json` ready for the Zenodo GitHub integration

## Repository size

Roughly 40 MB, dominated by the annotation subset (11 MB) and the TCGA probe statistics (16 MB).
Both are under GitHub's 100 MB per-file limit and well under the 1 GB soft repository limit, so
Git LFS is not needed.
