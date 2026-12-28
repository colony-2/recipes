"""Keep the optional composer hints consistent with the native form contract."""
from pathlib import Path
import runpy
import unittest

build_form = runpy.run_path(str(Path(__file__).resolve().parents[2] / 'recipes/review-v2.py'))['build_form']


class OperatorForm(unittest.TestCase):
    def setUp(self):
        self.direction = dict(id='ask', label='Ask Storage', draft='Evaluate this.',
                              feedback_mode='required', allow_attachments=False, continues_review=True)
        self.option = dict(id='share', label='Send trace', document_id='trace.md', value=False,
                           control='boolean', schema={'type': 'boolean'}, effect='Attach', applies_to=['ask'])
        self.request = dict(title='Storage', question='Check this?', revision=1, conversation=[],
                            feedback={'label': 'Comment'}, directions=[self.direction], settings=[self.option],
                            documents={'trace.md': {'kind': 'stored', 'stored': {'key': dict(
                                jobId='source', taskOrdinal=1, name='trace.md', sizeBytes=42)}}})

    def test_default_is_not_a_response(self):
        form = build_form(self.request)
        self.assertEqual(form['request']['directions'][0]['draft'], 'Evaluate this.')
        self.assertNotIn('draft', form['response_schema']['oneOf'][0]['properties'])

    def test_message_context_is_fixed_when_the_form_opens(self):
        self.direction.update(recipient_cell='storage', draft='', document_ids=['trace.md'])
        request = dict(self.request, sender_cell='root', settings=[])
        form = build_form(request)
        self.assertEqual(form['request_schema']['properties']['sender_cell']['const'], 'root')
        self.assertEqual(form['request_schema']['properties']['directions']['const'], [self.direction])
        self.assertNotIn('recipient_cell', form['response_schema']['oneOf'][0]['properties'])
        for changes in ({'recipient_cell': ''}, {'document_ids': ['private.md']},
                        {'document_ids': ['trace.md', 'trace.md']}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                build_form(dict(request, directions=[dict(self.direction, **changes)]))

    def test_cell_metadata_cannot_relabel_the_human_sender(self):
        turn = dict(role='human', direction='ask', receipt={}, text='Check.', attachments=[], sender_cell='root')
        with self.assertRaisesRegex(ValueError, 'historical sender'):
            build_form(dict(self.request, conversation=[turn]))

    def test_cannot_draft_a_side_effect(self):
        self.direction['feedback_mode'] = 'forbidden'
        with self.assertRaisesRegex(ValueError, 'Draft requires'):
            build_form(self.request)

    def test_only_visible_documents_are_shareable_and_never_preselected(self):
        for changes in ({'document_id': 'private.md'}, {'value': True}):
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, 'sharing'):
                build_form(dict(self.request, settings=[dict(self.option, **changes)]))
