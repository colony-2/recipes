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

    def test_only_changing_authored_phase_reopens_the_distinct_allowance(self):
        record = {'source': 'direction', 'consulted': 10, 'documents': {}}
        turn = {'response': {}, 'artifacts': {}, 'documents': {}, 'jobs': []}
        for stage, expected in [('direction', 10), ('preparation', 0), ('direction', 0)]:
            record.update(apply_update('record_work', record, stage, 'planning', {}, turn, {}))
            self.assertEqual(record['consulted'], expected)
