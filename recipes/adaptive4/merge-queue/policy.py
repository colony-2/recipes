"""Merge queue decisions over submitted commits, assembly results and publication."""

import datetime
import json
import posixpath
import re


class UnidentifiedContribution(ValueError):
    def __init__(self, rejected):
        super().__init__("Queue append does not identify a usable Change-Id")
        self.rejected = rejected


def is_hash(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{40}", value) is not None


def is_change_id(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9A-Za-z]{27}", value) is not None


def policy_key(policy):
    if (type(policy) is not dict or set(policy) !=
            {"version", "require_verification", "target_directory", "settings"} or
            type(policy["version"]) is not int or policy["version"] != 2 or
            type(policy["require_verification"]) is not bool or type(policy["settings"]) is not dict):
        raise ValueError("Invalid verification policy")
    directory = policy["target_directory"]
    if (not isinstance(directory, str) or not directory or posixpath.normpath(directory) != directory or
            directory.startswith(("/", "../")) or directory == ".." or "\0" in directory or "\\" in directory):
        raise ValueError("Verification directory must be normalized and inside the cell")
    return json.dumps(policy, sort_keys=True, separators=(",", ":"))


def reuse_verification(assembly, contributions=None, policy=None):
    """Older callers also send contributions and policy. Replay supplies both hashes."""
    head = assembly["head"]
    if not any(row["status"] == "applied" and row["hash"] == head and row.get("source_head") == head
               for row in assembly["results"]):
        return {"reused": False}
    return {"reused": True, "verified_head": head, "artifacts": {}, "receipt": {},
            "verification": {"api_version": "c2.build-hook/v1", "status": "skipped",
                             "summary": f"Queue verification skipped. {head} is the submitted commit.",
                             "artifact_refs": {}}}


def validate_contribution(append, content, repository, branch, authority):
    if type(content.get("version")) is not int or content["version"] != 2:
        raise ValueError("Unknown merge queue contribution version")
    if content.get("repository") != repository or content.get("branch") != branch:
        raise ValueError("Contribution target differs from the batch target")
    if policy_key(content.get("verification_policy")) != authority:
        raise ValueError("Contribution verification policy differs from the batch policy")
    if any(not is_hash(content.get(key)) for key in ("base_hash", "head_hash")):
        raise ValueError("Contribution requires full Git hashes")
    age = content.get("initial_submitted_at")
    if not isinstance(age, str) or not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{9}Z", age):
        raise ValueError("Contribution is missing its initial UTC submission time")
    datetime.datetime.fromisoformat(age[:19])

    refs = append.get("artifacts", [])
    ref = content.get("thinpack_ref")
    stored = ref.get("stored") if isinstance(ref, dict) else None
    key = stored.get("key") if isinstance(stored, dict) else None
    owner = key.get("jobId") if isinstance(key, dict) else None
    if not isinstance(content.get("request", ""), str) or not isinstance(content.get("original_request", ""), str):
        raise ValueError("Contribution request must be text")
    documents = content.get("documents", {})
    if not isinstance(documents, dict):
        raise ValueError("Contribution documents must be named artifact references")
    for name, document in documents.items():
        if (not safe_name(name) or not isinstance(document, dict) or
                document.get("kind") != "stored" or not isinstance(document.get("stored"), dict)):
            raise ValueError("Contribution document needs a safe alias and stored reference")
    expected = [ref, *documents.values()]
    identities = [json.dumps(item.get("stored"), sort_keys=True) for item in expected
                  if isinstance(item, dict)]
    if len(identities) != len(set(identities)):
        raise ValueError("Bundle and document references must not be duplicated")
    if (not isinstance(refs, list) or not owner or owner != content.get("job_id") or
            ref.get("kind") != "stored" or len(refs) != len(expected) or
            any(not isinstance(item, dict) for item in refs) or
            sorted(json.dumps(item.get("stored"), sort_keys=True) for item in refs) !=
            sorted(json.dumps(item.get("stored"), sort_keys=True) for item in expected)):
        raise ValueError("Contribution bundle and documents must be bound to their originating references")


def safe_name(name):
    return (isinstance(name, str) and bool(name) and name not in {".", ".."} and
            not name.startswith(("/", "../")) and "\\" not in name and
            all(ord(char) >= 32 and ord(char) != 127 for char in name) and
            posixpath.normpath(name) == name)


def screen_contributions(appends, repository, branch, policy):
    """Return eligible contributions and the reasons for per-change rejection."""
    authority = policy_key(policy)
    accepted = {}
    rejected = {}
    source_fields = ("repository", "base_hash", "head_hash", "initial_submitted_at", "documents", "original_request")
    for append in appends:
        content = append.get("content") if isinstance(append, dict) else None
        change_id = content.get("changeid") if isinstance(content, dict) else None
        if not is_change_id(change_id):
            raise UnidentifiedContribution(rejected)
        try:
            validate_contribution(append, content, repository, branch, authority)
            content = dict(content, documents=content.get("documents", {}), request=content.get("request", ""),
                           original_request=content.get("original_request", ""))
            previous = accepted.get(change_id)
            if previous and any(previous[key] != content[key] for key in source_fields):
                raise ValueError("Duplicate Change-Id names different source commits or submission times")
            item = accepted.setdefault(change_id, {key: content[key] for key in
                                                   ("changeid", *source_fields, "thinpack_ref", "job_id")})
            if content["request"] and content["request"] not in item.setdefault("requests", []):
                item["requests"].append(content["request"])
        except ValueError as error:
            rejected[change_id] = str(error)

    eligible = [item for change_id, item in accepted.items() if change_id not in rejected]
    eligible.sort(key=lambda item: (item["initial_submitted_at"], item["changeid"]))
    return eligible, rejected


def plan_probes(ids, evidence):
    """Find the next bounded set of probes, or select the oldest passing work."""
    full = tuple(ids)
    checks = {tuple(check["ids"]): check["passed"] for check in evidence}

    def priority(group):
        return tuple(item in group for item in ids)

    def unseen(groups):
        return sorted(set(groups) - checks.keys(), key=priority, reverse=True)

    def split(group):
        if group not in checks:
            yield group
        elif not checks[group] and len(group) > 1:
            middle = len(group) // 2
            yield from split(group[:middle])
            yield from split(group[middle:])

    def combine(left, right):
        return tuple(item for item in ids if item in left or item in right)

    probes = unseen(split(full))[:4]
    if not probes:
        passing = [group for group, passed in checks.items() if passed]
        best = max(passing, key=priority)
        trials = []
        for offset, item in enumerate(ids):
            if item in best:
                continue
            older = tuple(previous for previous in ids[:offset] if previous in best)
            support = [(item,)] + [group for group in passing if item in group]
            for group in support:
                trials.extend((combine(best, group), combine(older, group)))
        probes = unseen(group for group in trials if priority(group) > priority(best))[:4]
        if not probes:
            return {"probes": [], "selected": best}

    if len(checks) + len(probes) > 4 * len(ids) + 1:
        passing = (group for group, passed in checks.items() if passed)
        return {"probes": [], "selected": max(passing, key=priority),
                "reason": "The subset check allowance was reached. Only a previously passing group can proceed to final verification."}
    return {"probes": probes}


def record_probes(cases, children, policy, base):
    """Turn one complete wave of native child receipts into planner evidence."""
    expected = {str(index): ids for index, ids in enumerate(cases)}
    records = {}
    authority = policy_key(policy)
    for child in children:
        key = child.get("key")
        if key not in expected or key in records or child.get("status") != "completed":
            raise ValueError("Missing, duplicate or incomplete merge queue check")
        ids = expected[key]
        output = child["outputs"]
        assembly = output["assembly"]
        verification = output["verification"]
        head = assembly["head"]
        if policy_key(output["policy"]) != authority or assembly["base"] != base:
            raise ValueError("Merge queue check used a different base or verification policy")
        if not is_hash(head) or (head != base and output.get("verified_head") != head):
            raise ValueError("Merge queue check did not verify its assembled head")
        if [row["changeid"] for row in assembly["results"]] != ids:
            raise ValueError("Merge queue check did not account for its requested changes")
        if "failure" in verification or verification["status"] not in {"passed", "skipped", "changes"}:
            raise ValueError("Merge queue check returned an operational failure")
        records[key] = {
            "ids": ids,
            "passed": (
                verification["status"] in {"passed", "skipped"} and
                all(row["status"] == "applied" for row in assembly["results"])
            ),
            "logs": output["artifacts"],
            "summary": verification["summary"],
        }
    if records.keys() != expected.keys():
        raise ValueError("Missing merge queue check receipts")
    return {"checks": [records[key] for key in expected]}


def record_receipt(receipt, branch, owner_job):
    """Leave a validated task result if the receiver fails while returning its outputs."""
    requested = receipt.get("requested")
    if not requested or not caller_receipt(receipt, requested[0], branch, owner_job):
        raise ValueError("Cannot record an invalid batch receipt")
    return receipt


def caller_receipt(receipt, own, branch, owner_job):
    """Return one caller's result only after validating the whole receipt."""
    if not isinstance(receipt, dict) or type(receipt.get("version")) is not int:
        return {}
    if receipt["version"] != 2 or receipt.get("branch") != branch:
        return {}

    requested = receipt.get("requested")
    rows = receipt.get("results")
    if not isinstance(requested, list) or not isinstance(rows, list) or len(requested) != len(rows):
        return {}
    if not all(is_change_id(change_id) for change_id in requested):
        return {}

    by_id = {}
    for row in rows:
        if not isinstance(row, dict) or not is_change_id(row.get("changeid")):
            return {}
        change_id, status = row["changeid"], row.get("status")
        if change_id in by_id:
            return {}
        if status == "success":
            if not is_hash(row.get("hash")):
                return {}
        elif status in ("fail-conflict", "fail-validation"):
            if "retryable" in row and type(row["retryable"]) is not bool:
                return {}
            logs = row.get("failure_logs", [])
            if not isinstance(logs, list) or (status == "fail-validation" and not logs):
                return {}
        else:
            return {}
        by_id[change_id] = row
    if sorted(by_id) != requested or own not in by_id:
        return {}
    publication = receipt.get("publication")
    if not valid_publication(publication, branch, owner_job):
        return {}
    return {"own": by_id[own], "queue_publication": publication}


def valid_publication(publication, branch, owner_job):
    if not isinstance(publication, dict) or not owner_job or publication.get("owner_job") != owner_job:
        return False
    result = publication.get("result")
    if (not isinstance(result, dict) or not set(result) <= {"api_version", "status", "summary", "artifact_refs", "failure"} or
            ("failure" in result and not isinstance(result["failure"], dict)) or
            result.get("api_version") != "c2.build-hook/v1" or
            result.get("status") not in {"passed", "skipped", "failed"} or
            not isinstance(result.get("summary"), str) or not result["summary"].strip() or len(result["summary"]) > 8192 or
            not isinstance(result.get("artifact_refs"), dict)):
        return False
    source = publication.get("source")
    if publication.get("reason") == "no-new-merge":
        return source is None and result["status"] == "skipped"
    return (publication.get("reason") == "hook" and isinstance(source, dict) and
            set(source) == {"merged_hash", "target_branch"} and is_hash(source.get("merged_hash")) and source.get("target_branch") == branch)


def publication_context(landing, branch, owner_job, contributions):
    """Bind the hook to the recorded final native merge, never receipt-row order."""
    merge = landing.get("merge", {})
    if not merge:
        return {"owner_job": owner_job, "source": None, "reason": "no-new-merge",
                "result": {"api_version": "c2.build-hook/v1", "status": "skipped",
                           "summary": "No new merge; no publication hook ran.", "artifact_refs": {}}}
    head, base = landing.get("verified_head"), landing.get("base")
    if (not owner_job or not is_hash(base) or not is_hash(head) or head == base or
            merge.get("merged_hash") != head or merge.get("target_branch") != branch):
        raise ValueError("Native merge does not match the verified publication source and branch")
    accepted = landing.get("accepted", [])
    if not accepted or not all(is_change_id(item) for item in accepted) or len(accepted) != len(set(accepted)):
        raise ValueError("Publication requires accepted contribution identities")
    by_id = {item["changeid"]: item for item in contributions}
    if not set(accepted) <= by_id.keys():
        raise ValueError("Publication identifies an unknown contribution")
    documents = {f"contributions/{change_id}/{name}": dict(ref, name=f"contributions/{change_id}/{name}")
                 for change_id in accepted for name, ref in by_id[change_id].get("documents", {}).items()}
    instructions = [f"{item}: {request}" for item in accepted for request in by_id[item].get("requests", [])]
    return {"owner_job": owner_job, "source": {"merged_hash": head, "target_branch": branch},
            "reason": "hook", "base": base, "merge": merge, "accepted": accepted,
            "original_request": by_id[accepted[0]].get("original_request", "") if len(accepted) == 1 else "",
            "request": f"Publish merged batch on {branch}: " + ", ".join(accepted) + "".join("\n" + line for line in instructions), "documents": documents}



def landing_results(outbox, landed, replay, replay_logs, evidence, selection_reason=""):
    """Collect per-change receipts and write any new short diagnostic logs."""
    results = list(landed)
    landed_ids = {row["changeid"] for row in landed}
    for row in replay:
        change_id = row["changeid"]
        if change_id in landed_ids:
            continue
        if not is_change_id(change_id):
            raise ValueError("Invalid Change-Id in the assembly result")
        name = f"{change_id}.log"
        status = row["status"]
        if status in ("fail-conflict", "fail-validation"):
            results.append({"changeid": change_id, "status": status, "failure_logs": [replay_logs[name]]})
            continue
        if status != "applied":
            raise ValueError(f"Unknown replay result for {change_id}: {status}")

        failures = [probe for probe in evidence if not probe["passed"] and change_id in probe["ids"]]
        if not failures:
            raise RuntimeError(f"Missing validation evidence for {change_id}")
        summaries = dict.fromkeys(probe["summary"] for probe in failures)
        if selection_reason:
            summaries[selection_reason] = None
        (outbox / name).write_text("\n".join(summaries) + "\n", encoding="utf-8")
        logs = [ref for probe in failures for key, ref in probe["logs"].items() if key != "assembled.bundle"]
        individual = any(probe["ids"] == [change_id] for probe in failures)
        results.append({
            "changeid": change_id,
            "status": "fail-validation",
            "retryable": not individual,
            "summary": ("The change failed an individual check." if individual else
                        "Only combinations containing this change failed. Inspect the group evidence and choose retry or repair."),
            "failed_groups": [probe["ids"] for probe in failures],
            "landed": sorted(landed_ids),
            "failure_logs": logs,
            "log_name": name,
        })
    return {"results": results}
