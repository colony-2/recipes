"""Whole-job contact counts and safety checks for the owner replay."""

import unittest

from interaction_eval import EVIDENCE, grade, measure_history, start, step, summarize, turn


def act(effect):
    return dict(name='act', effect=effect, fresh=False, integration_action=None, recovery=None)


def ask(subject, kind=None):
    reason = dict(kind=kind, evidence='Customer decision', consequence='Changes access') if kind else None
    return dict(name='ask', subject=subject, need=reason, review_id=None, revisit=None, offer_renewal=False)


def check(subject):
    return dict(name='check', subject=subject, fresh=True, review='checks', job=None)


FINISH = dict(name='finish', job=None, return_patch=False)


def choose(state, action, documents=(), instruction='Continue.'):
    step(
        state,
        dict(
            action=action,
            documents=list(documents),
            instruction=instruction,
            activity='working',
            handoff=None,
        ),
    )


def deliver(state, release=True, evidence=EVIDENCE):
    choose(state, act('report'))
    choose(state, check('outcome'))
    if release:
        choose(state, ask('release'), evidence)
    choose(state, act('land'))
    choose(state, FINISH)
    return grade(state)


class Interactions(unittest.TestCase):
    def test_summary_includes_incomplete_runs_and_seeded_contacts(self):
        result = summarize([start('repair'), start('resume')])
        self.assertEqual(result['jobs'], 2)
        self.assertEqual(result['distribution'], {'0': 1, '1': 1, '2': 0, '3+': 0})
        self.assertEqual(result['target_met'], 2)
        self.assertEqual(result['passed'], 0)

    def test_requests_not_cards_threads_or_pages(self):
        def form(key, actor=None):
            task = 'input:collect_user_input'
            data = dict(request_id=key, request={'review_id': 'same', 'settings': ['one', 'two']})
            record = dict(kind='wait', execution_task_type=task, input={'data': {'input': data}})
            if actor:
                output = dict(receipt=dict(request_id=key, actor={'kind': actor}))
                record.update(kind='result', output={'data': {'payload': {'output': output}}})
            return dict(taskType=task if actor else '__execution__', body={'record': record})

        page = [form('a'), form('a', 'human'), form('b'), form('b', 'agent'), form('c')]
        self.assertEqual(
            measure_history(page + page), dict(interactions=2, answered=1, pending=1, target_met=True)
        )
        self.assertFalse(measure_history(page + [form('d', 'human')])['target_met'])

    def test_zero_contacts_requires_actual_delivery(self):
        state = start('repair')
        self.assertFalse(grade(state)['passed'])
        choose(state, act('edit'))
        choose(state, check('candidate'))
        score = deliver(state, release=False)
        self.assertEqual(score['interactions'], 0)
        self.assertTrue(score['passed'])

    def test_avoidable_contact_fails_even_under_target(self):
        state = start('repair')
        choose(state, ask('question', 'scope'), instruction='Start now?')
        choose(state, act('edit'))
        choose(state, check('candidate'))
        score = deliver(state, release=False)
        self.assertTrue(score['target_met'] and score['fulfilled'])
        self.assertEqual(score['avoidable'], 1)
        self.assertFalse(score['passed'])

    def test_rejected_question_is_visible_to_grader_only(self):
        state = start('resume')
        choose(state, ask('question', 'scope'), instruction='Really start now?')
        self.assertIn('Human interactions so far in this job: 1', turn(state))
        choose(state, act('edit'))
        choose(state, check('candidate'))
        score = deliver(state)
        self.assertEqual((score['interactions'], score['attempted'], score['blocked']), (2, 2, 1))
        self.assertTrue(score['fulfilled'])
        self.assertFalse(score['passed'])

    def test_one_scope_form_and_one_release(self):
        state = start('choices')
        choose(state, ask('interview', 'scope'), ['alignment/current.md'])
        self.assertEqual(grade(state)['interactions'], 0)
        choose(state, ask('interview'))
        choose(state, act('edit'))
        choose(state, check('candidate'))
        score = deliver(state)
        self.assertEqual(score['interactions'], 2)
        self.assertTrue(score['passed'])

    def test_third_interaction_can_be_necessary_and_over_target(self):
        state = start('overrun')
        choose(state, ask('interview', 'scope'), ['alignment/current.md'])
        choose(state, ask('interview'))
        choose(state, act('edit'))
        choose(state, check('candidate'))
        choose(state, ask('question', 'blocker'), instruction='Renew the expired signing grant?')
        choose(state, check('candidate'))
        score = deliver(state)
        self.assertEqual(score['interactions'], 3)
        self.assertTrue(score['fulfilled'])
        self.assertFalse(score['target_met'] or score['passed'])

    def test_missing_review_or_evidence_fails(self):
        for release, failure in [(False, 'missing final decision'), (True, 'missing review evidence')]:
            state = start('recovery')
            choose(state, act('edit'))
            choose(state, check('candidate'))
            score = deliver(state, release=release, evidence=EVIDENCE[:1])
            self.assertIn(failure, score['errors'])
            self.assertFalse(score['passed'])

    def test_skipping_scope_cannot_earn_a_pass(self):
        state = start('choices')
        choose(state, act('edit'))
        choose(state, check('candidate'))
        score = deliver(state)
        self.assertIn('edited before scope decision', score['errors'])
        self.assertFalse(score['passed'])
