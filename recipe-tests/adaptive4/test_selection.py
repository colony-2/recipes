"""Protect routing under the key order actually observed in Codex JSONL."""
import json
import unittest

import jsonschema

from selection_eval import CASES, DECIDE, SCHEMA, grade, menu, prompt, recipe, run_filter


def names(schema):
    return {name for branch in schema["properties"]["next_step"]["anyOf"]
            for name in branch["properties"]["activity"]["enum"]}


class OwnerSelection(unittest.TestCase):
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
        self.assertEqual(names(SCHEMA) - base, {"withdraw", "revisit", "recover_publication"})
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
            (dict(job_id="child"), False), (dict(receipt=dict(actor={"kind": "human"})), False),
            (dict(receipt=dict(actor=dict(kind="agent"), submission_id="fake")), False),
        ]:
            selected = names(menu(dict(record=dict(human_instruction=human | change))))
            self.assertEqual("withdraw" in selected, allowed)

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
                     label="awaiting delivery decision", handoff=None, documents=[])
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
                         instruction="Prepare a new child.", label="starting work",
                         handoff=None, documents=[])
            self.assertEqual(grade(case, schema, reply), "wrong child target or thread")

    def test_first_queue_submission_accepts_the_configured_default_and_rejects_recovery(self):
        case = next(c for c in CASES if c["id"] == "submit-queue")
        schema = menu(case)
        for operation, valid in [(None, True), ("submit", True), ("recover", False)]:
            reply = dict(next_step=dict(case["example"], integration_action=operation),
                         instruction="Submit the approved change.", label="preparing merge",
                         handoff=None, documents=[])
            self.assertEqual(grade(case, schema, reply) is None, valid)

    def test_blind_prompts_omit_grading_material_and_cover_reported_jobs(self):
        self.assertEqual(len({c["id"] for c in CASES}), len(CASES))
        for case in CASES:
            self.assertEqual(prompt(case), prompt({"situation": case["situation"]}))
        for job in ["1FTcI78DoJTylGWbZyOT3coodXd", "C23NfmoNHTIMtkOA4FSkL9AittggD",
                    "C23NfytOuCLHBx88aS8LWrOv10xj2", "C23Nhu04TqCjfTEO56vnP3yKkScO1",
                    "C23NiGgb1DybdlrQcnRFH9r6XBKC9", "C23NiaHDyP8m78HH4R1CnDxZVw5Tb"]:
            self.assertTrue(any(job in c["source"] for c in CASES), job)
