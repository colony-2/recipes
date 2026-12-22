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

mkdir -p "$fixture/recipes" "$fixture/recipe-tests/adaptive4"
cp adaptive4.yaml "$fixture/"
cp -R recipes/adaptive4 "$fixture/recipes/"
cat recipe-tests/adaptive4/delivery.test.yaml recipe-tests/fixtures/go-release-routing.cases.yaml \
  > "$fixture/recipe-tests/adaptive4/delivery.test.yaml"
sed -i 's|run: exec python3 -I|run: git -C "$REPO" config --local remote.origin.url https://github.com/example/cli.git \&\& exec python3 -I|' "$fixture/go-release.yaml"
diff -u recipes/go-release.yaml <(sed 's|run: git -C "$REPO" config --local remote.origin.url https://github.com/example/cli.git \&\& exec python3 -I|run: exec python3 -I|' "$fixture/go-release.yaml")
c2j test run --file "$fixture/recipe-tests/adaptive4/delivery.test.yaml" \
  --case go-routing-exact-title --case go-routing-exact-owner --case go-routing-ordinary-title \
  --case go-routing-near-match --case go-routing-wrong-branch \
  --parallelism 2 --out-dir "$results/adaptive4"
