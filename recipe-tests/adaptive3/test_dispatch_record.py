"""Exercise record updates against the same jq programs used by dispatch."""
import json
from pathlib import Path
import subprocess
import unittest

import yaml


RECIPE = Path(__file__).resolve().parents[2] / 'recipes/adaptive3/dispatch.yaml'
UPDATES = yaml.safe_load(RECIPE.read_text())['vars']


def apply_update(name, *arguments):
    result = subprocess.run(
        ['jq', '-c', UPDATES[name]], input=json.dumps(arguments),
        text=True, capture_output=True, check=True,
    )
    return json.loads(result.stdout)


class DispatchRecord(unittest.TestCase):
    def test_package_proposal_preserves_proof_until_configuration_changes(self):
        record = {'verified': True, 'verification': {'identity': 'old'}, 'documents': {}}
        for written in (False, True):
            with self.subTest(written=written):
                updated = record | apply_update('record_packages', record, {'written': written})
                self.assertEqual(updated['verified'], not written)
                self.assertEqual(updated['verification'], {} if written else record['verification'])

    def test_outcome_edit_preserves_acceptance_only_for_the_same_patch(self):
        receipt = {'result': {'status': 'accepted', 'receipt': {'submission_id': 'r'}}}
        record = {'documents': {}, 'accepted': receipt}
        for equivalent in (True, False):
            with self.subTest(equivalent=equivalent):
                assessment = {'result': {'status': 'passed'}, 'candidate': {'equivalent': equivalent}}
                updated = apply_update('record_validation', 'outcome', record, assessment, '{}')
                self.assertEqual(updated['accepted'], receipt if equivalent else {})

    def test_repeat_verification_keeps_only_matching_approval(self):
        contribution = {'head_hash': 'a', 'branch': 'main'}
        accepted = {'result': {'receipt': 'human decision'}, 'contribution': contribution}
        for identity, previous, head, status, keep in [
            ('hook', 'hook', 'a', 'passed', True), ('new', 'hook', 'a', 'passed', False),
            (None, None, 'a', 'passed', False), ('hook', 'hook', 'b', 'passed', False),
            ('hook', 'hook', 'a', 'failed', False),
        ]:
            with self.subTest(identity=identity, previous=previous, head=head, status=status):
                old = {'accepted': accepted, 'verification': {'identity': {'candidate': previous}}, 'documents': {}}
                result = {'result': {'status': status}, 'verification': {
                    'identity': {'candidate': identity}, 'contribution': contribution | {'head_hash': head}}}
                updated = apply_update('record_validation', 'implementation', old, result, '{}')
                self.assertEqual(updated['accepted'], accepted if keep else {})

    def test_same_candidate_without_a_queue_keeps_acceptance(self):
        identity = {'candidate': 'a', 'settings': {'publish': True}}
        accepted = {'result': {'receipt': 'human decision'}, 'contribution': {}}
        old = {'accepted': accepted, 'verification': {'identity': identity}}
        for settings in ({'publish': True}, {'publish': False}):
            with self.subTest(settings=settings):
                result = {'result': {'status': 'passed'}, 'verification': {
                    'identity': identity | {'settings': settings}}}
                updated = apply_update('record_validation', 'implementation', old, result, '{}')
                self.assertEqual(updated['accepted'], accepted if settings['publish'] else {})

    def test_open_finding_survives_repair_and_unrelated_checks(self):
        finding = {'status': 'changes', 'summary': 'Stale writes still succeed.'}
        failed = {'result': finding, 'source': 'independent review'}
        record = apply_update('record_validation', 'outcome', {}, failed, '{}')
        turn = {'response': {}, 'artifacts': {}, 'documents': {}, 'jobs': []}
        record.update(apply_update('record_work', record, 'implementation', turn, {}))
        checked = {'result': {'status': 'checked'}, 'source': 'candidate verification'}
        record.update(apply_update('record_validation', 'implementation', record, checked, '{}'))
        self.assertTrue(record['verified'])
        self.assertEqual(record['review_due'], {'outcome': finding})
        passed = {'source': 'independent review', 'result': {'status': 'passed'}}
        record.update(apply_update('record_validation', 'outcome', record, passed, '{}'))
        self.assertEqual(record['review_due'], {})

    def test_checks_do_not_create_coverage_or_restore_a_different_approval(self):
        old = {'verified': True, 'plan': {'human': {'response': {'direction': 'accept_fully'}}},
               'accepted': {'result': {'status': 'accepted'}}}
        checked = {'result': {'status': 'checked'}, 'candidate': {'equivalent': False}}
        result = apply_update('record_validation', 'outcome', old, checked, '{}')
        self.assertEqual(result['accepted'], {})

    def test_owner_notes_survive_unrelated_actions_without_granting_authority(self):
        action = {'primitive': 'wait', 'handoff': 'Inventory succeeded. Apply still needs approval.'}
        record = apply_update('update_record', {}, {}, action, {}, 0)
        record = apply_update('update_record', record, {}, {'primitive': 'direction'}, {}, 0)
        record = apply_update('update_record', record, {}, {'primitive': 'present', 'handoff': 'Reconfirm.'},
                              {'status': 'needs_correction'}, 0)
        self.assertEqual(record['handoff'], action['handoff'])
        self.assertNotIn('accepted', record)

    def test_only_changing_authored_phase_reopens_the_distinct_allowance(self):
        record = {'source': 'direction', 'consulted': 10, 'documents': {}}
        turn = {'response': {}, 'artifacts': {}, 'documents': {}, 'jobs': []}
        for stage, expected in [('direction', 10), ('preparation', 0), ('direction', 0)]:
            record.update(apply_update('record_work', record, stage, turn, {}))
            self.assertEqual(record['consulted'], expected)

    def test_progress_review_retains_six_recent_outcomes_and_the_human_reply(self):
        record = {'final_review': True, 'jobs': ['child']}
        for step in range(6):
            record = apply_update('update_record', record, {}, {'primitive': 'verify'},
                                  {'status': 'stuck', 'summary': str(step)}, 0)
        reply = {'question': 'May I add GCC?', 'submission': {
            'receipt': {'submission_id': 'human'}, 'response': {'direction': 'reply', 'feedback': 'Why use cgo?'}}}
        record = apply_update('update_record', record, {}, {'primitive': 'present'}, reply, 0)
        recent = record['recent_dispatches']
        self.assertEqual(len(recent), 6)
        self.assertEqual(recent[0]['summary'], '1')
        self.assertIn('Why use cgo?', recent[-1]['summary'])
        self.assertTrue(record['final_review'])
        self.assertEqual(record['jobs'], ['child'])


class HistoricalExchange(unittest.TestCase):
    def test_older_yes_and_latest_yes_keep_their_distinct_questions(self):
        def review(form_id, question):
            receipt = {'request_id': form_id, 'submission_id': form_id, 'actor': {'kind': 'human'}}
            human = {'receipt': receipt, 'response': {'direction': 'reply', 'feedback': 'Yes'}}
            return {'receipt': receipt, 'question': question, 'selected_label': 'Reply', 'human': human}

        board = review('board', 'May Cortex use the board?')
        external = review('external', 'May we share the report?')
        record = {'reviews': [board, external], 'reply': {'submission': external['human']}}
        for selector, expected in [('board', board), (None, external)]:
            selected = apply_update('exchange_source', 'parent', record, selector)
            self.assertEqual(selected['question'], expected['question'])
            self.assertEqual(selected['receipt'], expected['receipt'])
            self.assertEqual(selected['response']['feedback'], 'Yes')
            self.assertEqual(selected['selected_label'], 'Reply')

    def test_child_withdraw_button_does_not_withdraw_the_parent(self):
        source = {'job_id': 'child', 'direction': 'withdraw',
                  'receipt': {'actor': {'kind': 'human'}}, 'message': 'Stop this child.'}
        raw = {'job_id': 'child', 'status': 'completed', 'outputs': {'withdrawal': {'source': source}}}
        program = yaml.safe_load(RECIPE.with_name('children.yaml').read_text())['vars']['child_result']
        result = json.loads(subprocess.check_output(['jq', '-c', program], text=True, input=json.dumps(raw)))
        self.assertEqual((result['status'], result['workflow_status']), ('withdrawn', 'completed'))
        self.assertEqual(result['withdrawal']['source'], source)
        updated = apply_update('record_wait', {'documents': {}}, {'results': [result], 'documents': {}}, 'child')
        self.assertNotIn('human_instruction', updated)
        self.assertEqual(updated['children'], [result])


class AlignmentEvidence(unittest.TestCase):
    def test_interview_choices_remain_attributed_after_a_later_reply(self):
        program = yaml.safe_load(RECIPE.with_name("loop.yaml").read_text())['vars']['decisions']
        fields = [{'id': 'q' + str(i), 'control': 'choice', 'label': label,
                   'choices': [{'value': '1', 'label': 'Only in search'},
                               {'value': 'other', 'label': 'Other'}, {'value': 'skip', 'label': 'Skip'}]}
                  for i, label in enumerate(['Visibility?', 'Queue?', 'Sort?'])]
        answers = {'q0': '1', 'other0': 'unused', 'q1': 'other', 'other1': 'Finish safe jobs.',
                   'q2': 'skip', 'other2': 'draft'}
        review = {'receipt': {'actor': {'kind': 'human'}, 'submission_id': 'round-1'},
                  'question': 'Choose archive behavior.', 'settings': fields,
                  'human': {'response': {'direction': 'send', 'settings': answers}}}
        automated = {**review, 'receipt': {'actor': {'kind': 'agent'}, 'submission_id': 'untrusted'}}
        later = {'receipt': {'actor': {'kind': 'human'}, 'submission_id': 'later'},
                 'human': {'response': {'direction': 'reply', 'feedback': 'Keep the current icon.'}}}
        record = {'reviews': [review, automated, later]}
        result = subprocess.run(['jq', '-c', program], input=json.dumps(record),
                                text=True, capture_output=True, check=True)
        replies = json.loads(result.stdout)['replies']
        self.assertEqual([r['submission'] for r in replies], ['round-1', 'later'])
        self.assertEqual(replies[0]['preferences'], [
            {'question': 'Visibility?', 'choice': 'Only in search'},
            {'question': 'Queue?', 'choice': 'Other', 'words': 'Finish safe jobs.'},
            {'question': 'Sort?', 'choice': 'Skip'}])
        self.assertNotIn('preferences', replies[1])
