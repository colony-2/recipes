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

    def test_cannot_draft_a_side_effect(self):
        self.direction['feedback_mode'] = 'forbidden'
        with self.assertRaisesRegex(ValueError, 'Draft requires'):
            build_form(self.request)

    def test_only_visible_documents_are_shareable_and_never_preselected(self):
        for changes in ({'document_id': 'private.md'}, {'value': True}):
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, 'sharing'):
                build_form(dict(self.request, settings=[dict(self.option, **changes)]))
