"""Schedule suites discovered by pinned c2j. Each suite keeps its native case reports."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("--suite-jobs", type=int, required=True)
    parser.add_argument("--case-jobs", type=int, required=True)
    parser.add_argument("--focused", type=Path)
    args = parser.parse_args()
    if min(args.suite_jobs, args.case_jobs) < 1:
        parser.error("worker counts must be positive")
    discovered = json.loads((args.results / "validate.json").read_text())
    suites = [row for row in discovered["suites"] if row["status"] == "passed"]
    if discovered["failed"] or not suites:
        parser.error("no successful validation manifest")

    # Only the hook supplies reports from its successful, same-candidate preflight.
    completed = set()
    if args.focused:
        completed.update((args.focused / "completed-suites").read_text().splitlines())
    smoke = "recipe-tests/adaptive/consultation-continuation.test.yaml"

    def run(row):
        name = row["file"]
        dest = args.results / "suites" / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        if name == smoke:
            row["output"] = (args.results / "authored-smoke.log").read_text()
            return
        if name in completed:
            source = args.focused / Path(name).name.removesuffix(".test.yaml")
            shutil.copytree(source, dest, dirs_exist_ok=True)
            row["output"] = source.with_suffix(".log").read_text()
            print(f"Passed in focused checks: {name}", flush=True)
            return
        dest.mkdir(exist_ok=True)
        with (dest / "suite.log").open("w") as log:
            proc = subprocess.run(["c2j", "test", "run", "--file", name,
                                   "--parallelism", str(args.case_jobs), "--case-timeout", "10m",
                                   "--out-dir", str(dest)], stdout=log, stderr=subprocess.STDOUT)
        row["output"] = (dest / "suite.log").read_text()
        row["status"] = "failed" if proc.returncode else "passed"
        print(f"suite {name}: {row['status']}\n{row['output']}", flush=True)

    with ThreadPoolExecutor(max_workers=args.suite_jobs) as pool:
        list(pool.map(run, suites))
    failed = sum(row["status"] == "failed" for row in suites)
    discovered.update(selected=len(suites), failed=failed)
    (args.results / "summary.json").write_text(json.dumps(discovered, indent=2) + "\n")
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
