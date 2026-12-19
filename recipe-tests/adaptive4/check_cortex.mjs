// Run against a trusted local Cortex checkout and actual c2j reports.
// See guides/adaptive4/ASKME.md for the complete command.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const [repo, revision, ...reports] = process.argv.slice(2);
assert(repo && revision && reports.length, 'Expected a Cortex checkout, revision and c2j summary.json files');
const git = (...args) => execFileSync('git', ['-C', repo, ...args], { encoding: 'utf8' }).trim();
const commit = git('rev-parse', '--verify', '--end-of-options', revision + '^{commit}');
const source = path => git('show', commit + ':' + path);
const scratch = mkdtempSync(join(tmpdir(), 'adaptive4-cortex-'));

try {
  // Import the consumer's parser and matcher together, without installing its web app.
  const shared = join(scratch, 'review.mts');
  const board = join(scratch, 'board.mts');
  writeFileSync(shared, source('web/shared/src/reviewV2.ts'));
  writeFileSync(board, source('web/app/src/utils/planningInterview.ts')
    .replace("'@colony2/shared'", "'./review.mts'"));
  const { parseReviewV2 } = await import(pathToFileURL(shared));
  const { planningInterview } = await import(pathToFileURL(board));

  const coverage = new Set();
  for (const report of reports) {
    const { results } = JSON.parse(readFileSync(report, 'utf8'));
    for (const { case_id, status, run } of results) {
      assert.equal(status, 'passed', case_id);
      for (const { form } of run.runtime.reviews ?? []) {
        const request = parseReviewV2(form.request);
        if (request.directions[0].id !== 'send') continue;
        const questions = planningInterview(request);
        if (!request.settings?.length) {
          assert.equal(questions, undefined, case_id);
          assert.equal(request.directions[0].allow_attachments, true);
          coverage.add('comments');
          continue;
        }
        const generated = run.runtime.calls.some(c => c.outputs?.packet?.questions);
        assert(questions, case_id + ' fell back to the standard form');
        assert.deepEqual(questions.map(q => q.prompt),
          request.settings.filter(s => s.control === 'choice').map(s => s.label));
        if (request.overview_document_id) coverage.add(generated ? 'generated' : 'authored');

        // Offering file uploads in the reply must still trigger the safe fallback.
        const uploads = structuredClone(request);
        uploads.directions[0].allow_attachments = true;
        assert.equal(planningInterview(uploads), undefined, case_id);
      }
    }
  }
  for (const path of ['generated', 'authored', 'comments']) assert(coverage.has(path), 'Missing case for ' + path);
  console.log('Verified generated and authored cards, supporting files and open feedback against Cortex ' + commit);
} finally {
  rmSync(scratch, { recursive: true, force: true });
}
