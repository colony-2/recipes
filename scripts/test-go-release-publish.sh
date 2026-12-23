#!/usr/bin/env bash
set -euo pipefail
results=${1:?Usage: scripts/test-go-release-publish.sh RESULTS_DIR}
fixture=$(mktemp -d)
trap 'rm -rf "$fixture"' EXIT
git -C "$fixture" init --quiet
example=examples/build-hooks/go-release-publish.yaml
pin='git+https://github.com/colony-2/recipes.git//recipes/go-release.yaml@PINNED_RECIPES_COMMIT'
sed 's|^  include: .*@PINNED_RECIPES_COMMIT$|  include: ./go-release.yaml|' "$example" > "$fixture/publish.yaml"
if [[ $(sed -n '/^  include: \.\/go-release\.yaml$/p' "$fixture/publish.yaml") != '  include: ./go-release.yaml' ]]; then
  printf '%s\n' 'Expected one example pin to resolve to the local Go release recipe.' >&2
  exit 1
fi
diff -u "$example" <(sed "s|^  include: ./go-release.yaml$|  include: $pin|" "$fixture/publish.yaml")
cp recipe-tests/fixtures/go-release-publish-{caller,cases}.yaml "$fixture/"
cp -R recipes/go-release.yaml recipes/go-release "$fixture/"
c2j test run --file "$fixture/go-release-publish-cases.yaml" --parallelism 1 --case-timeout 60s --out-dir "$results"
