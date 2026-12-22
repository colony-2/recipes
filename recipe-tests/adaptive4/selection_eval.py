"""Score isolated owner decisions and independent reviews without dispatching actions."""
import argparse
from functools import lru_cache
import json
from pathlib import Path
import subprocess
import tempfile

import jsonschema
import yaml


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RECIPES = ROOT / "recipes/adaptive4"


def recipe(name):
    return yaml.safe_load((RECIPES / (name + ".yaml")).read_text())


def run_filter(program, data):
    return json.loads(subprocess.run(
        ["jq", "-ce", program], input=json.dumps(data), text=True,
        capture_output=True, check=True,
    ).stdout)


SCHEMA = recipe("owner/activities")["outputs"]["schema"]
DECIDE = recipe("owner/decide")["vars"]
INSTRUCTIONS = recipe("owner/instructions")
CASES = yaml.safe_load((HERE / "selection_cases.yaml").read_text())


def menu(case, work=None):
    if case.get("mode") == "reviewer":
        return run_filter(recipe("processes/validate")["vars"]["assessment_schema"],
                          [recipe("processes/schemas")["outputs"]["validate"], "implementation", ""])
    if case.get("mode") == "implementation":
        shapes = recipe("processes/schemas")["outputs"]
        work = shapes["result"]
        work["properties"]["commit"] = shapes["commit"]
        work["required"].append("commit")
    unavailable = run_filter(DECIDE["exclusions"], [
        case.get("record", {}), case.get("resume_from", ""), "current", case.get("last", {}),
    ])
    return run_filter(INSTRUCTIONS["vars"]["menu"], [SCHEMA, unavailable, work])


def grade(case, schema, reply):
    """Separate unrepresentable replies from legal choices with the wrong effect."""
    error = next(jsonschema.Draft202012Validator(schema).iter_errors(reply), None)
    if error:
        return "invalid response at " + error.json_path
    expected = [case["expect"], *case.get("also_accept", [])]
    if case.get("mode") == "reviewer":
        if reply["status"] not in expected:
            return "review returned " + reply["status"]
        return None if reply["summary"].strip() else "empty review"
    if case.get("mode") == "implementation":
        reply = reply["then"]
    action = run_filter(DECIDE["choice"], [reply, True])
    effect = action["name"]
    if effect == "ask":
        effect += "." + action["decision"]
    if effect == "integrate":
        # With no queue history, the configured path submits by default.
        operation = action["integration_action"]
        if operation is None and case.get("first_queue_submission") and not action["recovery"]:
            operation = "submit"
        effect += "." + str(operation)
    if effect not in expected:
        return "selected " + effect
    if not action["instruction"].strip():
        return "empty instruction"
    if effect in {"consult", "delegate", "negotiate"} and "cell" in case:
        assignment = action["coordination"]
        if assignment["cell"] != case["cell"] or assignment["thread"] is not None:
            return "wrong child target or thread"
    if action.get("replacement") != case.get("replacement"):
        return "wrong replacement scope or release owner"
    if action.get("job") != case.get("job") or action.get("return_patch"):
        return "wrong delivery target"
    if action["documents"] != case.get("documents", []):
        return "wrong documents"
    if effect == "align" and not action["introduction"].strip():
        return "missing reader introduction"
    if effect == "ask.deliver" and action["presentation"] != "result":
        return "wrong decision form"
    return None


def replay(case, schema):
    def reply(step):
        if case.get("mode") == "reviewer":
            return step
        choice = dict(next_step=step, instruction=case["situation"], documents=case.get("documents", []),
                      handoff=None)
        if case.get("mode") == "implementation":
            return dict(status="ready", summary="Focused checks passed.", title=None, primary=None, commit=None,
                        work_kind=None, packages=None, document_details=[], then=choice)
        return choice
    issue = grade(case, schema, reply(case["example"]))
    if issue:
        return issue
    for other in [case["reject"], *case.get("also_reject", [])]:
        if not grade(case, schema, reply(other)):
            return "accepted the counterexample " + other.get("activity", other.get("status"))
    return None


@lru_cache(maxsize=1)
def review_tasks():
    """Render the production prompt once. Only the task text goes to the model."""
    with tempfile.TemporaryDirectory() as scratch:
        subprocess.run(["c2j", "test", "run", "--file", str(HERE / "candidate-review.test.yaml"),
                        "--out-dir", scratch], cwd=ROOT, stdout=subprocess.DEVNULL, check=True)
        results = json.loads((Path(scratch) / "summary.json").read_text())["results"]
        return {row["case_id"]: row["run"]["outputs"]["task"] for row in results}


def prompt(case):
    if case.get("mode") == "reviewer":
        return ("You are in an isolated simulation. The supplied facts and receipts are complete. "
                "Do not use tools. Return your independent assessment.\n" + review_tasks()[case["id"]])
    return ("You are in an isolated simulation. Use only the facts here. Do not use any tools. "
            "Select the next activity without executing it.\n" + case["situation"])


def sample(case, schema):
    # Mirror the native op's --output-schema and developer_instructions boundary.
    # Use an empty workspace so the model cannot read the expected answer from the checkout.
    context = INSTRUCTIONS["outputs"]
    instructions = context["instructions"]
    if case.get("mode") != "reviewer":
        instructions += "\n\n" + context["orientation"]
    with tempfile.TemporaryDirectory() as scratch:
        path = Path(scratch)
        (path / "schema.json").write_text(json.dumps(schema, sort_keys=True))
        subprocess.run([
            "codex", "exec", "--ephemeral", "--skip-git-repo-check", "-s", "read-only",
            "-c", "developer_instructions=" + json.dumps(instructions),
            "--output-schema", "schema.json", "--output-last-message", "answer.json", "-",
        ], cwd=path, input=prompt(case), text=True, stdout=subprocess.DEVNULL, check=True)
        return json.loads((path / "answer.json").read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--verify", action="store_true", help="check good and bad fixtures offline")
    mode.add_argument("--live", type=Path, metavar="OUT.jsonl", help="sample the configured Codex CLI")
    mode.add_argument("--grade", type=Path, metavar="IN.jsonl", help="score saved {id, reply} rows")
    parser.add_argument("--case", action="append", help="limit to these case IDs")
    args = parser.parse_args()
    cases = {c["id"]: c for c in CASES if not args.case or c["id"] in args.case}
    if not cases or (args.case and set(args.case) != cases.keys()):
        parser.error("unknown case")
    if args.grade:
        rows = [json.loads(line) for line in args.grade.read_text().splitlines()]
        saved = {r["id"]: r["reply"] for r in rows}
        if len(rows) != len(saved) or cases.keys() != saved.keys():
            parser.error("provide exactly one response per selected case")
    if args.live:
        args.live.touch(exist_ok=False)
    failed = 0
    for key, case in cases.items():
        schema = menu(case)
        if args.verify:
            issue = replay(case, schema)
        else:
            if args.live:
                try:
                    reply = sample(case, schema)
                except (OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
                    print(key, "sampling failed", type(exc).__name__)
                    reply = None
                with args.live.open("a") as stream:
                    print(json.dumps(dict(id=key, reply=reply)), file=stream)
            else:
                reply = saved[key]
            issue = grade(case, schema, reply)
        failed += issue is not None
        expected = " or ".join([case["expect"], *case.get("also_accept", [])])
        print(f"{key} (expected {expected})", issue or "passed", flush=True)
    print("Offline selection fixtures" if args.verify else "Model selections",
          f"{len(cases)-failed}/{len(cases)} passed")
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
