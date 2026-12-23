"""Check the public entrypoint, concrete activity vocabulary and dependency boundary."""
import json
import re
import subprocess
import unittest

import jsonschema
import yaml

from selection_eval import HERE, ROOT, RECIPES, SCHEMA, DECIDE, recipe, run_filter


def nodes(data):
    if isinstance(data, list):
        for item in data:
            yield from nodes(item)
    elif isinstance(data, dict):
        yield data
        for item in data.values():
            yield from nodes(item)


CHOICE = DECIDE["choice"]


class ActivityContract(unittest.TestCase):
    def test_team_preference_uses_the_question_and_human_source(self):
        check = recipe("owner/check")["vars"]["guidance_source"]
        prompt = recipe("activities/remember")["vars"]["source"]
        reply = dict(question="How should we review designs?", settings=[{"label": "Format"}],
                     receipt=dict(actor=dict(kind="human"), submission_id="reply-5"),
                     human=dict(response=dict(settings=dict(q0="other", other0="Include the full design."))))
        record = dict(reviews=[reply], parent_request=True)
        choice = dict(name="remember", source="reply-5")
        self.assertTrue(run_filter(check, [choice, record]))
        source = run_filter(prompt, dict(action=choice, record=record))
        self.assertEqual(source, dict(question=reply["question"], settings=reply["settings"],
                                      answer=reply["human"]["response"]))
        for source in ["assignment", "wrong-id", ""]:
            with self.subTest(source=source):
                self.assertFalse(run_filter("[(" + check + ")]", [dict(choice, source=source), record])[0])
        self.assertTrue(run_filter(check, [dict(choice, source="assignment"), {}]))

    def test_guidance_edit_preserves_implementation_and_invalidates_verification(self):
        program = recipe("activities/remember")["vars"]["record"]
        original = dict(implementation=dict(summary="Fixed the install.", commit=dict(title="Fix install")),
                        implementation_documents={"review/install.md": "report"},
                        verified=True, candidate=dict(changed=True), final_review=True,
                        holds={"release": "Check the published artifact."}, pending_correction=True)
        args = [dict(source="reply-5"), dict(summary="Include full designs."), {}, {"review/install.md": "report"}]
        self.assertEqual(run_filter(program, args), {})
        args[2] = {"review/team-guidance.diff": "delta"}
        updated = original | run_filter(program, args)
        self.assertFalse(updated["verified"])
        self.assertEqual(updated["candidate"], {})
        for field in ["implementation", "implementation_documents", "final_review", "holds", "pending_correction"]:
            self.assertEqual(updated[field], original[field])
        self.assertEqual(updated["team_guidance"]["source"], "reply-5")
        self.assertEqual(updated["documents"], args[2] | args[3])
        restored = run_filter(recipe("owner/decide")["vars"]["current_work"], updated)
        self.assertEqual(restored["team_guidance"], dict(source="reply-5", summary=args[1]["summary"]))

    def test_final_result_uses_only_current_public_evidence(self):
        finish = recipe("activities/finish")["vars"]
        present = recipe("result-v1")["vars"]["present"]
        main = "review/answer.md"
        log = "review/log.txt"
        old = "review/old.md"
        notes = "alignment/current.md"
        refs = {key: {"name": key, "value": "current"} for key in [main, log, old, notes]}
        packet = dict(refs, **{old: {"name": old, "value": "previous"}})
        record = dict(documents=refs, packet=packet, work=dict(primary=main, document_details=[
            dict(document_id=log, order=1, title=" ", description="Build log"),
            dict(document_id=old, order=2, title="Obsolete"),
            dict(document_id=notes, order=3, title="Private"),
            dict(document_id=main, order=4, title="Why it failed"),
        ]))
        exported = run_filter(finish["exports"], [refs, {}, {}])
        details = run_filter(finish["current_details"], record)

        def result(action):
            ids = run_filter(finish["selection"], [action, record, {}, details])
            return run_filter(present, dict(summary="Answer", artifact_refs=exported,
                                            document_details=details, document_ids=ids))["documents"]

        self.assertEqual(result(dict(name="finish")), [
            dict(document_id=main, title="Why it failed"), dict(document_id=log, description="Build log")])
        self.assertEqual(result(dict(name="finish", documents=[notes, old, old, "missing"])),
                         [dict(document_id=old)])
        self.assertEqual(result(dict(name="withdraw")), [])
        with self.assertRaises(subprocess.CalledProcessError):
            run_filter(present, dict(summary=" \n\t", document_ids=[], document_details=[], artifact_refs={}))

    def test_cortex_examples_match_recipe_results(self):
        guides = ROOT / "guides"
        schema = json.loads((guides / "result-v1.schema.json").read_text())
        jsonschema.Draft202012Validator.check_schema(schema)
        request = (guides / "FEATURE_REQUEST_CORTEX_JOB_RESULTS.md").read_text()
        examples = re.findall(r"^```json\n(.*?)\n```$", request, re.MULTILINE | re.DOTALL)
        self.assertGreaterEqual(len(examples), 2)
        for example in examples:
            outcome = json.loads(example)
            result = outcome["result"]
            jsonschema.validate(result, schema)
            args = dict(summary=result["summary"], artifact_refs=outcome["artifact_refs"],
                        document_ids=[d["document_id"] for d in result["documents"]],
                        document_details=result["documents"])
            self.assertEqual(run_filter(recipe("result-v1")["vars"]["present"], args), result)

    def test_one_recipe_per_choice(self):
        options = SCHEMA["properties"]["next_step"]["anyOf"]
        names = [name for option in options for name in option["properties"]["activity"]["enum"]]
        self.assertEqual(len(names), len(set(names)))
        dispatch = recipe("dispatch")["state"]
        routes = {item["to"] for item in dispatch["initial"]}
        self.assertEqual(routes, set(dispatch["states"]))
        terminal = recipe("loop")["state"]["states"]
        for name in names:
            with self.subTest(name=name):
                route = "complete" if name == "finish" else name
                state = terminal[route] if route in terminal else dispatch["states"][route]
                self.assertEqual(state["include"], f"./activities/{name.replace('_', '-')}.yaml")
        self.assertEqual(routes - set(names), {"progress_review", "export_patch", "rejected"})

    def test_strict_choice_shapes(self):
        jsonschema.Draft202012Validator.check_schema(SCHEMA)
        self.assertNotIn("label", SCHEMA["properties"])
        for field in nodes(SCHEMA):
            if "properties" in field:
                self.assertFalse(field["additionalProperties"])
                self.assertEqual(set(field["required"]), set(field["properties"]))
        choice = dict(next_step={"activity": "implement"}, instruction="Fix the missing record.",
                      documents=[], handoff=None)
        for action in [
            {"activity": "act", "effect": "edit"},
            {"activity": "interview"},
            {"activity": "ask", "presentation": "question", "need": None,
             "review_id": None, "offer_renewal": False},
            {"activity": "implement", "integration_action": "submit"},
            {"activity": "remember"},
            {"activity": "remember", "source": ""},
            {"activity": "ask", "presentation": "answer", "need": None,
             "review_id": None, "offer_renewal": False},
            {"activity": "align", "introduction": "Daily alerts.", "subject": "Daily alerts", "questions": ["channel", {"question": "Where?", "choices": ["A", "B"]}]},
            {"activity": "align", "introduction": "Daily alerts.", "subject": "Daily alerts", "questions": [{"question": "Where?", "choices": ["A"]}]},
            {"activity": "align", "introduction": "Daily alerts.", "subject": "Daily alerts", "questions": [str(index) for index in range(9)]},
            {"activity": "align", "introduction": "Daily alerts.", "subject": "Daily alerts", "questions": [], "presentation": "result"},
            {"activity": "align", "introduction": "Daily alerts.", "subject": " ", "questions": []},
            {"activity": "align", "introduction": "Daily alerts.", "subject": "Line one\nLine two", "questions": []},
            {"activity": "review"},
            {"activity": "wait", "job": ""},
        ]:
            with self.subTest(action=action), self.assertRaises(jsonschema.ValidationError):
                jsonschema.validate(dict(choice, next_step=action), SCHEMA)

    def test_scripted_choices_use_actual_schema_and_resolver(self):
        # Mocked operation responses can claim validity without checking the JSON.
        seen = set()
        validator = jsonschema.Draft202012Validator(SCHEMA)
        for suite in [*HERE.glob("*.test.yaml"), *HERE.glob("*.live.yaml")]:
            for item in nodes(yaml.safe_load(suite.read_text())):
                if "next_step" not in item or "instruction" not in item:
                    continue
                with self.subTest(suite=suite.name, action=item["next_step"]):
                    validator.validate(item)
                    name = item["next_step"]["activity"]
                    if name not in seen:
                        self.assertEqual(run_filter(CHOICE, [item, True])["name"], name)
                        seen.add(name)
        self.assertTrue({"investigate", "implement", "review", "integrate", "ask",
                         "research", "align", "finish", "check_delivery"} <= seen)

    def test_decision_effect_selects_form_independently_of_the_message(self):
        for decision, docs, kind in [
            ("deliver", [], "result"), ("deliver", ["review/outcome.md"], "result"),
            ("clarify", [], "question"), ("clarify", ["review/report.md"], "document"),
            ("start_work", [], "plan"), ("use_tools", [], "packages"),
        ]:
            need = None
            if decision == "clarify":
                need = dict(kind="blocker", evidence="Cannot reach the target.", consequence="Delivery is blocked.")
            message = dict(next_step=dict(activity="ask", message="Choose a delivery date.", subject="Release schedule", decision=decision, need=need, review_id=None,
                                       offer_renewal=False), documents=docs,
                           instruction="What should happen before we merge?", handoff=None)
            with self.subTest(decision=decision, docs=docs):
                jsonschema.validate(message, SCHEMA)
                self.assertEqual(run_filter(CHOICE, [message, True])["presentation"], kind)

    def test_display_labels_only_follow_selected_versions(self):
        describe = recipe("processes/exchange-form")["vars"]["describe"]
        detail = dict(title="Export timings", description="Measured speed", role="primary", order=2)
        work = dict(primary="report", document_details=[
            dict(detail, document_id=key) for key in ["report", "private", "changed"]])
        record = dict(work=work, packet=dict(report="v1", private="notes", changed="v1"))
        selected = dict(log="old", changed="v2", report="v1")
        prior = dict(packet_documents=dict(log="old", changed="v1"),
                     packet_metadata=dict(log=dict(title="Run log"), changed=dict(title="Old file")))
        view = run_filter(describe, [record, selected, prior, "log"])
        self.assertEqual(view, dict(primary="report", metadata=dict(log=dict(title="Run log"), report=detail)))
        del selected["report"]
        self.assertEqual(run_filter(describe, [record, selected, prior, "log"]),
                         dict(primary="log", metadata=dict(log=dict(title="Run log"))))
        self.assertEqual(run_filter(describe, [{}, {}, {}, ""]), dict(primary="", metadata={}))

    def test_guidance_tracks_the_actual_release_and_consumer_state(self):
        program = recipe("owner/decide")["vars"]["decision_context"]
        approval = dict(status="accepted", authorization="preparation", receipt={"actor": {"kind": "human"}})
        outcome = dict(source="outcome", verified=True, assessed_stage="outcome",
                       assessment={"status": "passed"}, candidate={"changed": True},
                       reserve_release=True, accepted={"result": approval},
                       recent_dispatches=[{"action": "integrate", "status": "needs_correction"}])
        guidance = run_filter(program, outcome)
        self.assertIn("integrate (needs_correction)", guidance)
        self.assertIn("decision deliver", guidance)
        outcome["accepted"]["result"].pop("authorization")
        self.assertIn("Choose integrate", run_filter(program, outcome))
        outcome.update(integration={"publication": {"merged_hash": "abc"}}, consumer={"status": "stuck"})
        guidance = run_filter(program, outcome)
        self.assertIn("choose investigate", guidance)
        self.assertNotIn("Choose integrate", guidance)

    def test_alignment_checks_suggestions_and_authored_questions_before_sending(self):
        select = recipe("activities/align")["vars"]["select_cards"]
        card = {"id": "channel", "question": "Where?", "choices": ["Push", "Email"]}
        record = {"askme": {"pending": [card]}}

        def choose(questions, documents=None):
            action = dict(questions=questions, documents=list(documents or {}), instruction="Try a digest.")
            return run_filter(select, dict(action=action, record=record, selected=documents or {}))

        self.assertEqual(choose(["channel"]), dict(generated=True, cards=[card]))
        own = {"question": "When?", "choices": ["Now", "Tomorrow"]}
        self.assertEqual(choose([own]), dict(generated=False, cards=[own]))
        self.assertEqual(choose([], {"review/report.md": {}}), dict(generated=False, cards=[]))
        for questions in [[], ["unknown"], ["channel", "channel"], [own, own],
                          [dict(own, choices=["Now", " now "])], [dict(own, choices=["Now", "Other"])]]:
            with self.subTest(questions=questions):
                self.assertIn("issue", choose(questions))
        record["reviews"] = [dict(presentation="align", receipt={"actor": {"kind": "human"}},
                                  question="Try a digest.", reviewed_documents={},
                                  settings=[dict(control="choice", label="When?")])]
        self.assertIn("issue", choose([own]))

    def test_alignment_preserves_holds_and_does_not_authorize_delivery(self):
        record = dict(documents={}, pending_correction=True, reserve_release=True,
                      holds={"release": "Wait for a separate decision."})
        form = dict(question="Try batching.", review_id="draft", revision=1, documents={},
                    settings=[], directions=[dict(id="send", label="Share feedback")])
        receipt = dict(actor={"kind": "human"}, request_id="feedback", submission_id="selection")
        submission = dict(receipt=receipt, response=dict(direction="send", feedback="Build it."))
        shown = dict(request=form, reply=dict(submission=submission, documents={}), job_id="job")
        for generated in [False, True]:
            patch = run_filter(recipe("processes/exchange-form")["vars"]["record_reply"],
                               [record, "align", {}, shown, "", [], generated])
            self.assertEqual(patch["reviews"][0]["status"], "reply")
            self.assertEqual(patch["human_instruction"]["message"], "Build it.")
            self.assertFalse({"accepted", "approved_package", "plan", "delivery_authority",
                              "reserve_release", "final_review", "pending_correction", "holds"} & patch.keys())

    def test_sparse_answers_preserve_choices_and_skip_untouched_questions(self):
        suite = yaml.safe_load((HERE / "interview.test.yaml").read_text())
        packet = next(item["packet"] for item in nodes(suite) if "packet" in item)
        packet["questions"][1]["requires"] = []
        packet["questions"].append(dict(packet["questions"][1], id="email_sender", requires=[
            dict(question_id="channel", option_id="email")]))
        navigate = recipe("processes/askme-navigate")["vars"]["navigate"]
        state = dict(packet=packet, active={}, receipts=[])
        state = run_filter(navigate, dict(mode="start", state=state))["patch"]["askme"]
        batch = [state["pending"][2], state["pending"][0]]
        fields = run_filter(recipe("processes/present")["vars"]["fields"], batch)
        receipt = dict(actor={"kind": "human"}, request_id="feedback", submission_id="selection")
        submission = dict(receipt=receipt, response=dict(direction="send", settings={"q0": "1"}))
        shown = dict(request=dict(settings=fields), reply=dict(submission=submission))
        inputs = dict(mode="advance", state=state, batch=batch, shown=shown)
        after = run_filter(navigate, inputs)["patch"]["askme"]
        self.assertEqual(after["active"]["frequency"]["choice"], "Daily")
        self.assertEqual(after["active"]["channel"]["kind"], "skip")
        self.assertEqual([card["id"] for card in after["pending"]], ["sender"])
        replay = run_filter(navigate, dict(inputs, state=dict(state, receipts=[receipt])))
        self.assertEqual(replay["result"]["status"], "needs_correction")
        self.assertEqual(replay["patch"], {})
        reviews = [dict(receipt=receipt, settings=fields, human=submission)]
        decisions = run_filter(recipe("loop")["vars"]["decisions"], dict(reviews=reviews))
        self.assertEqual([p["choice"] for p in decisions["replies"][0]["preferences"]], ["Daily", "Skip"])

    def test_research_retires_suggestions_without_erasing_answers_or_decisions(self):
        old = dict(documents={}, accepted={"result": {"status": "accepted"}},
                   askme={"pending": [{"id": "old"}], "active": {"frequency": {"choice": "Daily"}}})
        turn = dict(response={"status": "ready"}, documents={"review/research.md": {}}, artifacts={}, jobs=[])
        patch = run_filter(recipe("owner/work")["vars"]["record_work"], [old, "research", turn])
        self.assertEqual(patch["askme"]["pending"], [])
        self.assertEqual(patch["askme"]["active"], old["askme"]["active"])
        self.assertNotIn("accepted", patch)

    def test_default_closure_includes_remote_workers_and_ops(self):
        build = yaml.safe_load((ROOT / "build.yaml").read_text())
        self.assertEqual(build["sequence"][0]["include"], "./recipes/adaptive5/adaptive5.yaml")
        successor = ROOT / "recipes/adaptive5"
        seeds = [ROOT / "adaptive4.yaml", RECIPES / "continue.yaml",
                 RECIPES / "merge-batch.yaml", RECIPES / "merge-check.yaml",
                 RECIPES / "processes/package-probe.yaml", successor / "continue.yaml",
                 successor / "adaptive5.yaml"]
        visited = set()
        pending = list(seeds)
        while pending:
            path = pending.pop()
            if path in visited:
                continue
            visited.add(path)
            self.assertTrue(path == seeds[0] or path.is_relative_to(RECIPES) or
                            path.is_relative_to(successor) or path in [
                                ROOT / "recipes/review-v2.yaml",
                                ROOT / "recipes/review-v2/op.yaml"], path)
            source = path.read_text()
            for node in nodes(yaml.safe_load(source)):
                include = node.get("include")
                if isinstance(include, str) and include.startswith("."):
                    pending.append((path.parent / include).resolve())
                op = node.get("op")
                if isinstance(op, str) and op.startswith("./"):
                    pending.append((ROOT / op / "op.yaml").resolve())
        self.assertEqual(set(RECIPES.rglob("*.yaml")) - visited, set())
        self.assertEqual(set(successor.glob("*.yaml")) - visited, set())
        sources = "\n".join(path.read_text() for path in visited)
        for path in seeds:
            self.assertIn(f"//{path.relative_to(ROOT)}@", sources)
        for path in [*visited, *RECIPES.rglob("*.py")]:
            self.assertNotRegex(path.read_text(), re.compile(r"adaptive3\b", re.I), str(path))


if __name__ == "__main__":
    unittest.main()
