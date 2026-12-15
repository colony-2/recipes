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

    def test_only_changing_authored_phase_reopens_the_distinct_allowance(self):
        record = {'source': 'direction', 'consulted': 10, 'documents': {}}
        turn = {'response': {}, 'artifacts': {}, 'documents': {}, 'jobs': []}
        for stage, expected in [('direction', 10), ('preparation', 0), ('direction', 0)]:
            record.update(apply_update('record_work', record, stage, 'planning', {}, turn, {}))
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
