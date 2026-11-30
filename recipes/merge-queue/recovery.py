"""Confirm a queue restart from its retained intake, assembly and merge evidence."""

import json
import subprocess
import tempfile
from pathlib import Path

from policy import is_hash


def inspect(command, job, *options):
    with tempfile.TemporaryDirectory() as scratch:
        output = Path(scratch) / "inspection.json"
        subprocess.run(["c2j", "job", command, job, *options, "--output", str(output)], check=True)
        return json.loads(output.read_bytes())


def pages(command, job, field, *options):
    args = []
    cursors = set()
    while True:
        page = inspect(command, job, "--json", "--limit", "50", *options, *args)
        if page["job"]["id"] != job:
            raise ValueError("Task inspection returned another receiver")
        yield from page.get(field, [])
        cursor = page.get("next_cursor")
        if not cursor:
            return
        if cursor in cursors:
            raise ValueError("Task inspection returned a repeated cursor")
        cursors.add(cursor)
        args = ["--cursor", cursor]


def assembly_receipts(rows, job, owner):
    receipts = set()
    for row in rows:
        if (row["status"] != "succeeded" or row["type"] != "extension_execution:extension_execution"
                or "adaptive3-merge-queue-replay/" not in row.get("path", "")):
            continue
        artifacts = row.get("artifacts", [])
        if row.get("inventory_truncated"):
            artifacts = pages("artifacts", job, "artifacts", "--task", row["id"], "--attempt", str(row["attempt"]))
        for artifact in artifacts:
            key = artifact.get("reference", {}).get("stored", {}).get("key", {})
            if artifact["name"] == "assembled.bundle" and key.get("jobId") == owner:
                receipts.add((row["id"], key["taskOrdinal"], key["name"]))
    return receipts


def admission(rows, job, changeid):
    """Read the immutable producer reference from the receiver's validated intake."""
    for row in rows:
        if (row["status"] == "succeeded" and row["type"] == "extension_execution:extension_execution"
                and row.get("path", "").endswith("/adaptive3-merge-queue-intake/inspect")):
            result = inspect("log", job, "--task", row["id"], "--attempt", str(row["attempt"]), "--field", "/result")
            matches = [item for item in result.get("pending", []) if item.get("changeid") == changeid]
            if len(matches) == 1:
                item = matches[0]
                key = item["thinpack_ref"]["stored"]["key"]
                if (key.get("jobId") and key["jobId"] == item.get("job_id")
                        and isinstance(key.get("taskOrdinal"), int) and key.get("name")):
                    return (item["repository"], item["base_hash"], item["head_hash"], key)
    return None


def confirm_restart(owner, repair, source, changeid=None, publication_owner=None):
    try:
        original = list(pages("log", owner, "tasks"))
        repaired = list(pages("log", repair, "tasks"))
        merge_owner = publication_owner or owner
        if merge_owner == repair and changeid:
            admitted = admission(original, owner, changeid)
            if not admitted or admitted != admission(repaired, repair, changeid):
                raise ValueError("The replacement did not receive the original contribution")
            merge_rows = repaired
        elif merge_owner == owner:
            shared = assembly_receipts(original, owner, owner) & assembly_receipts(repaired, repair, owner)
            if not shared:
                raise ValueError("The repair has no retained assembly from the original receiver")
            merge_rows = original
        else:
            raise ValueError("The reported publication owner does not match either receiver")
        merges = [row for row in merge_rows if row["type"] == "merge:merge" and row["status"] == "succeeded"
                  and "adaptive3-merge-queue-land/install/" in row.get("path", "")]
        if len(merges) != 1:
            raise ValueError("The queue merge is missing or ambiguous")
        row = merges[0]
        merge = inspect("log", merge_owner, "--task", row["id"], "--attempt", str(row["attempt"]), "--field", "")
        if (not isinstance(source, dict) or not is_hash(source.get("merged_hash")) or not source.get("target_branch")
                or any(merge.get(key) != source[key] for key in ("merged_hash", "target_branch"))):
            raise ValueError("The repair refers to another publication source")
        return {"confirmed": True, "owner_job": merge_owner}
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        return {"confirmed": False, "summary": str(error)}
