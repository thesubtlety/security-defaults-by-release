#!/usr/bin/env bash
# Called only from the trusted default-branch checkout after validation.
set -euo pipefail

branch="reviews/security-defaults-${GITHUB_RUN_ID}-${GITHUB_RUN_ATTEMPT}"
title="Update security defaults · $(date -u +%Y-%m-%d)"
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add -u -- data/platforms/ data/sources.json reference/
if git ls-files --error-unmatch dist/security-defaults.html >/dev/null 2>&1; then
    git add -- dist/security-defaults.html
fi
git diff --cached --quiet && exit 0
git commit -m "$title"
head=$(git rev-parse HEAD)
gh auth setup-git
check_base() {
    if [[ "$(git ls-remote --refs origin "refs/heads/$BASE" | cut -f1)" != "$GITHUB_SHA" ]]; then
        echo "Default branch changed. Run a fresh review." >&2
        exit 1
    fi
}
check_base
git push origin "HEAD:refs/heads/$branch"
pr=$(gh pr create --base "$BASE" --head "$branch" --title "$title" --body-file "$RUNNER_TEMP/description.md")
echo "$pr"
# Native auto-merge can wait for checks. Without it, request a normal merge
# now and leave the PR open if a repository rule blocks it.
auto_merge=$(gh api "repos/$GITHUB_REPOSITORY" --jq '.allow_auto_merge')
merge_args=(--squash --match-head-commit "$head")
if [[ "$auto_merge" == true ]]; then
    merge_args+=(--auto)
fi
check_base
gh pr merge "$pr" "${merge_args[@]}"
