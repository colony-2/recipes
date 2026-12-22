#!/usr/bin/env bash
# Run the checks shared by CI and the Recipes verify hook from the repository root.
set -euo pipefail
results=${1:?Usage: scripts/test-recipes.sh RESULTS_DIR}
mkdir -p "$results"
suite_jobs=${RECIPE_TEST_SUITE_JOBS:-3}
case_jobs=${RECIPE_TEST_CASE_JOBS:-2}
focused=()
if [[ -n ${2:-} ]]; then focused=(--focused "$2"); fi
bash build.sh
python3 -B -m unittest discover -s recipe-tests -p 'test_recipe_status.py'
bash scripts/test-go-release-publish.sh "$results/go-release-publish" 2>&1 | tee "$results/go-release-publish.log"
if [[ -z ${2:-} ]]; then
  python3 -B -m unittest discover -s recipe-tests/review-v2 -p 'test_contract.py' \
    2>&1 | tee "$results/review-contract.log"
fi
python3 -B -m unittest discover -s recipe-tests/adaptive3 -p 'test_*.py' \
  2>&1 | tee "$results/validators.log"
python3 -B -m unittest discover -s recipe-tests/adaptive4 -p 'test_*.py' \
  2>&1 | tee "$results/adaptive4.log"
python3 -B recipe-tests/adaptive4/selection_eval.py --verify \
  2>&1 | tee "$results/adaptive4-selection.log"
# c2j owns repository-wide discovery, including live-suite exclusions.
if ! c2j test validate --directory . --json >"$results/validate.json"; then
  cat "$results/validate.json" >&2
  exit 1
fi
python3 recipe-tests/checks/recipe_timeout_policy.py .
# Keep the packaged-agent check in front of the expensive work. Run its whole suite once.
smoke=recipe-tests/adaptive/consultation-continuation.test.yaml
c2j test run --file "$smoke" --parallelism "$case_jobs" --case-timeout 5m \
  --out-dir "$results/suites/$smoke" 2>&1 | tee "$results/authored-smoke.log"

check_controls() {
  python3 recipe-tests/checks/workflow_upgrade.py --out-dir "$results/workflow-upgrade"
  python3 recipe-tests/checks/ask_resumption.py --out-dir "$results/ask-resumption" \
    2>&1 | tee "$results/ask-resumption.log"
  python3 recipe-tests/checks/ask_agent_acceptance.py --validate-only --out-dir "$results/ask-agent-declarations" \
    2>&1 | tee "$results/ask-agent-declarations.log"
  python3 -B -m unittest discover -s recipe-tests -p test_merge_queue.py
  python3 -B -m unittest discover -s recipe-tests -p test_go_release.py \
    2>&1 | tee "$results/go-release-fixtures.log"
  python3 recipe-tests/checks/package_restore_control.py --out-dir "$results/package-restore-unfiltered" \
    2>&1 | tee "$results/package-restore-unfiltered.log"
  python3 recipe-tests/checks/package_negative_preparation.py --out-dir "$results/package-negative-preparation" \
    2>&1 | tee "$results/package-negative-preparation.log"
}

run_suites() {
  python3 scripts/run-recipe-suites.py "$results" --suite-jobs "$suite_jobs" --case-jobs "$case_jobs" "${focused[@]}" 2>&1 | tee "$results/run.log"
  python3 recipe-tests/adaptive3/merge-queue-title-checks.py --results "$results"
  python3 recipe-tests/checks/package_preparation.py --out-dir "$results/package-preparation" \
    --reports "$results/suites/recipe-tests/adaptive3/package-preparation.test.yaml" \
    2>&1 | tee "$results/package-preparation.log"
}

check_controls & controls_pid=$!
run_suites & suites_pid=$!
status=0
wait "$controls_pid" || status=1
wait "$suites_pid" || status=1
exit "$status"
