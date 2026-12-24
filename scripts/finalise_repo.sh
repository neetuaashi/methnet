#!/usr/bin/env bash
# Fill the two placeholders this repository ships with.
#   usage: scripts/finalise_repo.sh <github-owner> [zenodo-doi]
set -euo pipefail
OWNER="${1:?usage: finalise_repo.sh <github-owner> [zenodo-doi]}"
DOI="${2:-}"
cd "$(dirname "$0")/.."
grep -rl 'OWNER' --include='*.md' --include='*.cff' --include='*.json' . \
  | xargs sed -i "s|OWNER/methnet|${OWNER}/methnet|g; s|github.com/OWNER/REPO|github.com/${OWNER}/methnet|g; s|github.com/OWNER|github.com/${OWNER}|g; s|/REPO|/methnet|g"
if [ -n "$DOI" ]; then
  grep -rl '\[repository URL and archived DOI to be inserted\]' --include='*.md' . \
    | xargs sed -i "s|\[repository URL and archived DOI to be inserted\]|https://github.com/${OWNER}/methnet (archived at https://doi.org/${DOI})|g"
  echo "DOI inserted: ${DOI}"
fi
echo "Owner set to: ${OWNER}"
echo "Remaining placeholders:"
grep -rn 'OWNER\|to be inserted' --include='*.md' --include='*.cff' --include='*.json' . || echo "  none"
