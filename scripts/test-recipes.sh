#!/usr/bin/env bash
# CI and the Recipes verify hook run the same Adaptive5 checks.
set -euo pipefail
results=${1:?Usage: scripts/test-recipes.sh RESULTS_DIR}
mkdir -p "$results"
suite=recipe-tests/adaptive5

python3 -B -m unittest discover -s "$suite" -p 'test_*.py' 2>&1 | tee "$results/unit.log"
if ! c2j test validate --directory "$suite" --json >"$results/validate.json"; then
  cat "$results/validate.json" >&2
  exit 1
fi

# Upgrade fixtures need a local Git mirror with distinct immutable revisions.
python3 -B recipe-tests/checks/workflow_upgrade.py --out-dir "$results/workflow-upgrade" \
  >"$results/workflow-upgrade.log" 2>&1 &
upgrade_pid=$!
status=0
c2j test run --directory "$suite" --parallelism "${RECIPE_TEST_CASE_JOBS:-3}" \
  --case-timeout 5m --out-dir "$results/adaptive5" 2>&1 | tee "$results/run.log" || status=1
wait "$upgrade_pid" || status=1
cat "$results/workflow-upgrade.log"
exit "$status"
