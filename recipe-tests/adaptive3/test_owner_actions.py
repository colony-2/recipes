"""Check the owner-facing schema, real routing program and durable state changes."""
import json
from pathlib import Path
import subprocess
import unittest

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[2] / 'recipes/adaptive3'


def recipe(name):
    return yaml.safe_load((ROOT / (name + '.yaml')).read_text())


OWNER = recipe('delegate')
SCHEMA = OWNER['sequence'][0]['inputs']['schema']
DISPATCH = recipe('dispatch')['vars']


def run(program, value):
    result = subprocess.run(['jq', '-ce', program], input=json.dumps(value), text=True,
                            capture_output=True, check=True)
    return json.loads(result.stdout)


def response(action):
    return dict(action=action, documents=[], activity='testing decisions', instruction='Choose.', handoff=None)


class OwnerActions(unittest.TestCase):
    def test_read_only_turn_offers_one_valid_writable_action(self):
        actions = SCHEMA['properties']['action']['anyOf']
        names = [variant['properties']['name']['enum'][0] for variant in actions]
        self.assertEqual(len(set(names)), len(names))
        example = json.JSONDecoder().raw_decode(OWNER['vars']['next_action'].split('choose ', 1)[1])[0]
        jsonschema.validate(response(example), SCHEMA)
        program = OWNER['vars']['resolve']
        self.assertEqual(run(program, [response(example), True, False])['primitive'], 'implement')
        invalid = example | dict(integration_action='submit')
        self.assertEqual(run(program, [response(invalid), True, False])['primitive'], 'invalid')

    def test_counts_include_private_and_upgrade_forms_exactly_once(self):
        def receipt(key, actor='human'):
            return dict(request_id=key, submission_id='s-' + key, actor={'kind': actor})

        count = OWNER['inputs']['interactions'].split("'")[1]
        upgrade = recipe('upgrade')['vars']['receipts']
        prior = run(upgrade, [[], dict(submission=dict(receipt=receipt('upgrade')))])
        prior = run(upgrade, [prior, dict(submission=dict(receipt=receipt('bot', 'agent')))])
        self.assertEqual(prior, [receipt('upgrade')])
        reviews = [dict(receipt=receipt('a'), private_interview=True), dict(receipt=receipt('a')),
                   dict(receipt=receipt('b', 'agent')), dict(receipt=receipt('c'))]
        saved = dict(reviews=reviews, upgrade_receipts=prior)
        self.assertEqual(run(count, saved), 3)
        # A failed AskMe receipt match consumed attention but supplies no decision.
        bad = dict(status='needs_correction', submission=dict(receipt=receipt('bad')))
        record = run(DISPATCH['update_record'], [saved, {}, dict(primitive='present'), bad, 0])
        self.assertEqual(run(count, record), 4)
        self.assertEqual(record['reviews'], reviews)
        self.assertNotIn('accepted', record)

    def test_all_actions_resolve_to_their_own_effect(self):
        def check(group, operation, prepared=False, **action):
            with self.subTest(action=action, prepared=prepared):
                data = response(action)
                jsonschema.validate(data, SCHEMA)
                resolved = run(OWNER['vars']['resolve'], [data, True, prepared])
                self.assertEqual((resolved['group'], resolved['name'], resolved['primitive']),
                                 (group, action['name'], operation))

        for subject, route in [('understanding', 'alignment'), ('design', 'preparation')]:
            check('Work', route, name='align', subject=subject, change=None)
        for effect, route in [('edit', 'implement'), ('report', 'outcome'), ('configure', 'configure'),
                              ('packages', 'packages'), ('upgrade', 'upgrade_recipe')]:
            check('Work', route, name='act', effect=effect, fresh=False, integration_action=None, recovery=None)
        check('Work', 'integrate', name='act', fresh=False, effect='land', integration_action='submit', recovery=None)
        check('Work', 'recover_publication', name='act', fresh=False, effect='recover_publication', integration_action=None,
              recovery=dict(merge_job='j', merge_task='t', approval_task='s', landed_hash='hash'))
        for subject, route in [('candidate', 'verify'), ('proposal', 'assess'), ('outcome', 'assess'),
                               ('delivery', 'check_delivery')]:
            check('Work', route, name='check', subject=subject, fresh=False, review='checks', job=None)
        ask = dict(name='ask', need=None, review_id=None, offer_renewal=False, revisit=None)
        for subject in ['answer', 'question', 'document', 'design', 'release', 'tools']:
            check('Engage', 'present', subject=subject, **ask)
        for subject, route in [('interview', 'askme'), ('batch', 'prepare_interview')]:
            check('Engage', route, subject=subject, **ask)
            check('Engage', 'present', prepared=True, subject=subject, **ask)
        check('Engage', 'askme_revisit', subject='interview', **(ask | {'revisit': 'saved-card'}))
        for name, route in [('consult', 'consult'), ('negotiate', 'negotiate'), ('delegate', 'deliver')]:
            check('Engage', route, name=name, coordination=None)
        check('Lifecycle', 'wait', name='wait', job='child')
        check('Lifecycle', 'finish', name='finish', job=None, return_patch=False)
        check('Lifecycle', 'withdraw', name='withdraw')

    def test_untyped_or_cross_action_inputs_cannot_run(self):
        for data in [response({'name': 'wait'}), response({'name': 'align', 'subject': 'candidate'}),
                     response({'name': 'act', 'effect': 'edit', 'fresh': False, 'integration_action': 'submit'}),
                     response({'name': 'withdraw', 'job': 'wrong'}), response({'name': 'act', 'effect': 'land'}),
                     response({'name': 'finish', 'job': None, 'return_patch': False}) | {'delivery_authority': {}},
                     {'primitive': 'integrate', 'presentation': 'result', 'documents': [], 'instruction': 'Land.'}]:
            with self.subTest(data=data):
                with self.assertRaises(jsonschema.ValidationError):
                    jsonschema.validate(data, SCHEMA)
                self.assertEqual(run(OWNER['vars']['resolve'], [data, False, False])['primitive'], 'invalid')

    def test_alignment_retains_receipts_and_last_ready_revision_across_repair(self):
        old = {'documents': {'alignment/current.md': 'r1', 'alignment/old.md': 'old'},
               'reviews': [{'receipt': {'submission_id': 'reply'}}], 'alignment_revision': 1,
               'interview': ['old-card'], 'askme': {'packet': {'packet_id': 'round-1'},
               'active': {'mode': {'option_id': 'manual'}}, 'pending': ['old-card']}}
        draft = {'jobs': [], 'artifacts': {}, 'documents': {'alignment/current.md': 'r2'}}
        for status in ('changes', 'ready'):
            turn = draft | {'response': {'status': status}}
            record = old | run(DISPATCH['record_work'], [old, 'alignment', turn, {}])
            self.assertEqual(record['askme']['active'], old['askme']['active'])
            self.assertEqual(record['askme']['packet'], old['askme']['packet'])
            if status == 'changes':
                self.assertEqual(record['alignment_revision'], 1)
                self.assertEqual(record['documents'], old['documents'])
                self.assertEqual(record['askme']['pending'], ['old-card'])
            else:
                self.assertEqual(record['alignment_revision'], 2)
                self.assertEqual(record['alignment_evidence'], dict(current='r2', previous='r1', submissions=['reply']))
                self.assertEqual(record['documents'], draft['documents'])
                self.assertEqual(record['askme']['pending'], [])
                self.assertEqual(record['interview'], [])

    def test_upgrade_cannot_relabel_owner_notes_as_authority_or_erase_a_hold(self):
        seed = {'request': 'Ship', 'record': {'final_review': True, 'handoff': {'effect': 'merge_and_publish'}}}
        for source, target in [('handoff', 'delivery_authority'), ('final_review', 'retired')]:
            mapping = {'from': ['record', source], 'to': ['record', target], 'move': True}
            with self.assertRaises(subprocess.CalledProcessError) as caught:
                run(recipe('upgrade')['vars']['adapt_state'], [seed, [mapping]])
            self.assertIn('Mapping changed assignment', caught.exception.stderr)
