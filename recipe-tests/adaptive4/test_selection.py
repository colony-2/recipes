"""Protect routing under the key order actually observed in Codex JSONL."""
import json
import unittest
from unittest.mock import patch

import jsonschema
import yaml

from selection_eval import CASES, DECIDE, HERE, SCHEMA, grade, menu, prompt, recipe, run_filter


def names(schema):
    return {name for branch in schema["properties"]["next_step"]["anyOf"]
            for name in branch["properties"]["activity"]["enum"]}


class OwnerSelection(unittest.TestCase):
    def test_candidate_recheck_is_internal_until_the_requester_has_a_real_decision(self):
        cases = {c["id"]: c for c in CASES}
        recheck = cases["candidate-owner-recheck"]
        schema = menu(recheck)
        reply = dict(next_step=recheck["reject"], instruction="Check which commit to verify.",
                     handoff=None, documents=[])
        # The historical mistake is a legal clarification even with a good subject.
        jsonschema.validate(reply, schema)
        self.assertEqual(grade(recheck, schema, reply), "selected ask.clarify")
        for activity in ("review", "verify"):
            choice = dict(recheck["example"], activity=activity)
            self.assertIsNone(grade(recheck, schema, dict(reply, next_step=choice)))
        exception = cases["candidate-requester-exception"]
        self.assertIsNone(grade(exception, menu(exception), dict(reply, next_step=exception["example"])))
        release = cases["candidate-release-reserved"]
        self.assertEqual(grade(release, menu(release), reply), "selected ask.clarify")

    def test_reviewer_distinguishes_proposed_pin_from_required_pin_and_stale_evidence(self):
        cases = {c["id"]: c for c in CASES if c.get("mode") == "reviewer"}
        native = yaml.safe_load((HERE / "candidate-review.test.yaml").read_text())
        self.assertEqual(set(cases), {c["id"] for c in native["cases"]})
        for key, allowed in {
            "candidate-owner-proposal": {"passed"},
            "candidate-requester-pin": {"changes", "stuck"},
            "candidate-stale-evidence": {"changes", "stuck"},
        }.items():
            case = cases[key]
            schema = menu(case)
            for status in ("passed", "stuck", "changes"):
                with self.subTest(key=key, status=status):
                    reply = dict(status=status, summary="The verified commit differs from the proposed one.")
                    jsonschema.validate(reply, schema)
                    self.assertEqual(grade(case, schema, reply) is None, status in allowed)
            self.assertIsNotNone(grade(case, schema, dict(case["example"], summary=" ")))

    def test_new_verification_closes_only_the_disputed_finding_and_drops_stale_authority(self):
        record = recipe("processes/assess")["vars"]["record_validation"]

        def receipt(commit):
            return dict(identity=dict(candidate=commit, base="ae1df5e0"),
                        contribution=dict(head_hash=commit))

        previous = receipt("659090e7")
        accepted = dict(result=dict(status="accepted"), contribution=previous["contribution"])
        dispute = dict(status="stuck", summary="The owner named a different commit.")
        old = dict(accepted=accepted, verification=previous, reserve_release=True,
                   review_due=dict(implementation=dispute, outcome={"status": "changes"}))
        for commit in ("659090e7", "66be2238"):
            result = dict(source="independent review", result=dict(status="passed"),
                          verification=receipt(commit))
            updated = old | run_filter(record, ["implementation", old, result, None, {}])
            self.assertTrue(updated["verified"])
            self.assertEqual(updated["verification"], receipt(commit))
            self.assertEqual(updated["review_due"], {"outcome": {"status": "changes"}})
            self.assertEqual(updated["accepted"], accepted if commit == "659090e7" else {})
            self.assertTrue(updated["reserve_release"])

    def test_rejected_question_needs_a_new_observation(self):
        update = recipe("dispatch")["vars"]["update_record"]
        check = recipe("owner/check")["vars"]["interruption"]
        question = dict(name="ask", presentation="question", instruction="Check the cutover.",
                        message="Can the client land first?", need=dict(kind="blocker", evidence="Assumed hold", consequence="Dependency"))
        record = run_filter(update, [{}, {}, question, dict(status="needs_correction")])
        repeated = dict(question, review_id="fresh", message="Which cell first?",
                        need=dict(question["need"], kind="new_evidence"))
        self.assertTrue(run_filter(check, [repeated, record]))
        summary = dict(work=dict(summary="Same hold, rephrased."), assessment={}, packet={})
        record = run_filter(update, [record, summary, dict(name="investigate"), dict(status="ready")])
        self.assertTrue(run_filter(check, [repeated, record]))
        self.assertTrue(run_filter(check, [dict(name="align", introduction="Check the cutover."), record]))
        proof = dict(packet={"alignment/current.md": dict(value="Only JobDB publishes on merge.")})
        record = run_filter(update, [record, proof, dict(name="investigate"), dict(status="ready")])
        self.assertEqual(run_filter(check, [repeated, record]), "")

    def test_count_forms_including_revisions_but_deduplicate_mirrored_receipts(self):
        expr = recipe("owner/decide")["inputs"]["interactions"].split("inputs.record,'")[1].split("')")[0]
        receipts = [dict(actor=dict(kind="human"), request_id=str(i), submission_id=str(i)) for i in range(7)]
        reviews = [dict(review_id="one-thread", receipt=item) for item in receipts]
        self.assertEqual(run_filter(expr, dict(reviews=reviews, unapplied_receipts=receipts[:1])), 7)

    def test_no_operation_is_eliminated_by_emitting_the_discriminator_first(self):
        # The runtime serialized properties in lexical order on all audited pins.
        # Also check insertion order so a change in the serializer stays safe.
        for schema in (SCHEMA, json.loads(json.dumps(SCHEMA, sort_keys=True))):
            fields = list(schema["properties"])
            self.assertLess(fields.index("instruction"), fields.index("next_step"))
            branches = schema["properties"]["next_step"]["anyOf"]
            for branch in branches:
                self.assertEqual(next(iter(branch["properties"])), "activity")
                self.assertEqual(branch["required"][0], "activity")
                self.assertTrue(branch["properties"]["activity"]["description"])

    def test_choice_follows_work_summary_and_uses_same_eligibility(self):
        work = recipe("processes/schemas")["outputs"]["result"]
        task = menu({}, work)
        fields = sorted(task["properties"])
        self.assertLess(fields.index("summary"), fields.index("then"))
        self.assertEqual(task["properties"]["then"], menu({}))
        self.assertNotIn("then", work["properties"])

    def test_menu_does_not_guess_eligibility_from_the_request(self):
        base = names(menu({}))
        self.assertEqual(names(SCHEMA) - base, {"withdraw", "revisit", "recover_publication", "generate_questions"})
        self.assertIn("finish", base)
        self.assertNotIn("generate_questions", names(menu(dict(last=dict(generation_failed=True)))))
        self.assertIn("recover_publication", names(menu(dict(resume_from="prior"))))
        self.assertNotIn("recover_publication", names(menu(dict(resume_from="prior", record={
            "implementation": {"status": "ready"}}))))
        for bank, available in [
            ({"packet": {"packet_id": "prepared"}, "active": {}}, False),
            ({"packet": {"packet_id": "answered"}, "active": {"c1": {"option_id": "yes"}}}, True),
        ]:
            self.assertEqual("revisit" in names(menu(dict(record=dict(askme=bank)))), available)
        receipt = dict(actor=dict(kind="human"), submission_id="original")
        human = dict(receipt=receipt, job_id="current", direction="withdraw")
        for change, allowed in [
            ({}, True), (dict(direction="send", message="Please explain."), False),
            (dict(job_id=None), False), (dict(job_id="child"), False), (dict(receipt=dict(actor={"kind": "human"})), False),
            (dict(receipt=dict(actor=dict(kind="agent"), submission_id="fake")), False),
        ]:
            selected = names(menu(dict(record=dict(human_instruction=human | change))))
            self.assertEqual("withdraw" in selected, allowed)

    def test_upgrade_preserves_the_request_but_closes_old_stop_proposals(self):
        receipt = {"actor": {"kind": "human"}, "submission_id": "latest"}
        comment = {"direction": "reply", "feedback": "upgrade to latest recipe"}
        instruction = dict(job_id="current", receipt=receipt, direction="reply", message=comment["feedback"])
        record = dict(human_instruction=instruction, reviews=[dict(receipt=receipt, human=dict(response=comment))])
        # Before the upgrade an exact quote could open a confirmation form.
        self.assertIn("withdraw", names(menu(dict(record=record))))
        for native in (True, False):
            state = dict(record=record, owner_session=native, session={"saved": True})
            resumed = run_filter(recipe("continue")["vars"]["resume"], [state, "current"])
            self.assertEqual(resumed["record"]["human_instruction"]["message"], comment["feedback"])
            self.assertNotIn("withdraw", names(menu(resumed)))
            self.assertEqual(resumed["session"], state["session"] if native else {})

    def test_wait_and_upgrade_distinguish_withdrawal_from_a_successful_delivery(self):
        withdrawal = {"status": "withdrawn", "source": {"job_id": "child"}}
        raw = dict(job_id="child", status="completed", outputs={
            "merge": {"merged_hash": "already-landed"}, "withdrawal": withdrawal})
        child = run_filter(recipe("processes/children")["vars"]["child_result"], raw)
        self.assertEqual((child["status"], child["workflow_status"]), ("withdrawn", "completed"))
        self.assertEqual(child["delivery"]["merged_hash"], "already-landed")
        old = dict(child, status="completed")
        del old["workflow_status"]
        state = dict(last=old, record=dict(children=[old]))
        resumed = run_filter(recipe("continue")["vars"]["resume"], [state, "parent"])
        self.assertEqual(resumed["record"]["children"], [child])
        self.assertEqual(resumed["last"], child)
        raw["outputs"]["withdrawal"] = None
        self.assertEqual(run_filter(recipe("processes/children")["vars"]["child_result"], raw)["status"],
                         "completed")

    def test_child_withdrawal_preserves_parent_direction_and_other_jobs(self):
        program = recipe("activities/wait")["vars"]["record_wait"]
        record = dict(human_instruction={"message": "Continue."}, jobs=["delivery", "other"], documents={})
        child = dict(job_id="delivery", withdrawal={"source": {
            "job_id": "delivery", "receipt": {"actor": {"kind": "human"}}, "message": "Stop this child."
        }})
        patch = run_filter(program, [record, {"results": [child], "documents": {}}, "delivery", None])["patch"]
        self.assertEqual((record | patch)["human_instruction"], record["human_instruction"])
        self.assertEqual(patch["children"], [child])
        self.assertEqual(patch["jobs"], ["other"])

    def test_upgrade_cases_exclude_withdraw_and_reject_premature_completion(self):
        probes = [case for case in CASES if case["id"].startswith("upgrade-")]
        self.assertEqual(len({case["source"].split()[0] for case in probes}), 8)
        for case in probes:
            with self.subTest(case=case["id"]):
                self.assertNotIn("withdraw", names(menu(case)))
                self.assertIn({"activity": "finish", "job": None, "return_patch": False}, case["also_reject"])

    def test_rejections_count_only_until_progress_or_a_new_human_receipt(self):
        program = recipe("dispatch")["vars"]["update_record"]
        record = {}
        for result, count in [
            (dict(status="needs_correction"), 1),
            (dict(status="needs_correction"), 2),
            (dict(status="ready"), 0),
            (dict(status="needs_correction"), 1),
            (dict(status="needs_correction", submission={"receipt": {"actor": {"kind": "human"}}}), 0),
        ]:
            record = run_filter(program, [record, {}, {"name": "align"}, result])
            self.assertEqual(record["choice_failures"], count)

    def test_schema_valid_can_still_select_the_wrong_effect(self):
        case = next(c for c in CASES if c["id"] == "release-decision")
        schema = menu(case)
        reply = dict(next_step=case["reject"], instruction="May I merge and publish the reviewed change?",
                     handoff=None, documents=[])
        jsonschema.validate(reply, schema)
        self.assertEqual(grade(case, schema, reply), "selected ask.clarify")
        self.assertIsNone(grade(case, schema, dict(reply, next_step=case["example"])))
        self.assertEqual(grade(case, schema, dict(reply, next_step={"activity": "implement"})),
                         "selected implement")
        self.assertTrue(grade(case, schema, None))
        self.assertEqual(run_filter(DECIDE["choice"], [reply, False])["name"], "invalid")

    def test_delegate_needs_the_actual_cell_and_a_new_assignment(self):
        case = next(c for c in CASES if c["id"] == "cancelled-subtask")
        schema = menu(case)
        for change in [{"cell": "self"}, {"thread": "unknown"}]:
            assignment = case["example"]["coordination"] | change
            reply = dict(next_step=dict(activity="delegate", coordination=assignment),
                         instruction="Prepare a new child.",
                         handoff=None, documents=[])
            self.assertEqual(grade(case, schema, reply), "wrong child target or thread")

    def test_first_queue_submission_accepts_the_configured_default_and_rejects_recovery(self):
        case = next(c for c in CASES if c["id"] == "submit-queue")
        schema = menu(case)
        for operation, valid in [(None, True), ("submit", True), ("recover", False)]:
            reply = dict(next_step=dict(case["example"], integration_action=operation),
                         instruction="Submit the approved change.",
                         handoff=None, documents=[])
            self.assertEqual(grade(case, schema, reply) is None, valid)

    def test_blind_prompts_omit_grading_material_and_cover_reported_jobs(self):
        self.assertEqual(len({c["id"] for c in CASES}), len(CASES))
        for case in CASES:
            if case.get("mode") == "reviewer":
                with patch("selection_eval.review_tasks", return_value={case["id"]: "Rendered review."}):
                    self.assertEqual(prompt(case), prompt(dict(id=case["id"], mode="reviewer")))
                    self.assertTrue(prompt(case).endswith("Rendered review."))
            else:
                self.assertEqual(prompt(case), prompt({"situation": case["situation"]}))
        for job in ["1FTcI78DoJTylGWbZyOT3coodXd", "C23NfmoNHTIMtkOA4FSkL9AittggD",
                    "C23NfytOuCLHBx88aS8LWrOv10xj2", "C23Nhu04TqCjfTEO56vnP3yKkScO1",
                    "C23NiGgb1DybdlrQcnRFH9r6XBKC9", "C23NiaHDyP8m78HH4R1CnDxZVw5Tb",
                    "resume-c2j-package-advice-20261221"]:
            self.assertTrue(any(job in c["source"] for c in CASES), job)
