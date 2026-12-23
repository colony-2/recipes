#!/usr/bin/env python3
"""Test exact-job waiters and late includes against immutable local Git revisions."""
import argparse
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / 'recipe-tests/adaptive3/fixtures/upgrade'


class GitReader(BaseHTTPRequestHandler):
    """Serve the fixture repository to c2j's ordinary read-only Git profile."""

    def do_GET(self):
        request = urlsplit(self.path)
        if request.path not in ('/recipes.git/info/refs', '/recipes.git/git-upload-pack'):
            self.send_error(404)
            return
        size = int(self.headers.get('Content-Length', 0))
        env = dict(os.environ, GIT_PROJECT_ROOT=str(self.server.repository),
                   GIT_HTTP_EXPORT_ALL='1', PATH_INFO=request.path.removeprefix('/recipes.git'),
                   QUERY_STRING=request.query, REQUEST_METHOD=self.command,
                   CONTENT_LENGTH=str(size), CONTENT_TYPE=self.headers.get('Content-Type', ''),
                   REMOTE_ADDR='127.0.0.1')
        reply = subprocess.check_output(['git', 'http-backend'], env=env, input=self.rfile.read(size))
        headers, body = reply.split(b'\r\n\r\n', 1)
        fields = dict(line.decode().split(': ', 1) for line in headers.split(b'\r\n'))
        self.send_response(int(fields.pop('Status', '200 OK').split()[0]))
        for name, value in fields.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    do_POST = do_GET

    def log_message(self, *args):
        pass


def render(source, destination, tokens):
    text = source.read_text()
    for key, value in tokens.items():
        text = text.replace(key, value)
    destination.write_text(text)


def run(scratch, output):
    repo = scratch / 'repo'
    subprocess.run(['git', 'init', '-q', '-b', 'main', repo], check=True)

    def git(*args):
        return subprocess.check_output(['git', '-C', repo, *args], text=True).strip()

    def publish(label):
        git('add', '.')
        git('-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
            'commit', '--allow-empty', '-qm', label)
        git('tag', label)
        return git('rev-parse', 'HEAD')

    shutil.copytree(ROOT / 'recipes', repo / 'recipes')
    shutil.copyfile(FIXTURES / 'delivery.yaml', repo / 'delivery.yaml')
    shutil.copyfile(ROOT / 'adaptive4.yaml', repo / 'adaptive4.yaml')
    tokens = {'PROVIDER_COMMIT': publish('provider')}
    render(FIXTURES / 'sender.yaml', repo / 'sender.yaml', tokens)
    tokens['SENDER_COMMIT'] = publish('sender')
    tokens['OFFERED_COMMIT'] = publish('offered')
    # Give the canned Wait response the child ID allocated at runtime. Only the
    # simulated owner's reply is dynamic. Dispatch, submission and both waits
    # use the normal recipes and the original job identities.
    owner = repo / 'recipes/adaptive4/owner/decide.yaml'
    response = 'sequence.choose.outputs.response'
    choice = owner.read_text()
    assert choice.count(response) == 1
    owner.write_text(choice.replace(response, """jq([sequence.choose.outputs.response,inputs.last],
                 'if .[0].next_step.job=="FIXTURE_CHILD" then .[0].next_step.job=.[1].job else . end | .[0]')"""))
    shutil.copyfile(ROOT / 'adaptive3.yaml', repo / 'adaptive3.yaml')
    tokens['RECEIVER_COMMIT'] = publish('compatible')

    # The stricter revision asks for an alias. The next revision fails its final
    # output contract only after the new owner has collected the delivery.
    receiver = repo / 'recipes/adaptive3/continue.yaml'
    original = receiver.read_text()
    schema, body = original.split('\ninputs:\n', 1)
    strict = schema + '\n      state:\n        type: object\n        properties:\n          assignment: {type: string, required: true}'
    receiver.write_text(strict + '\ninputs:\n' + body)
    tokens['STRICT_COMMIT'] = publish('changed-input')
    receiver.write_text(original.replace("status: ${{ sequence.resume.outputs.status }}",
                                         "status: >-\n    ${{ inputs.handoff.check_only ? sequence.resume.outputs.status : 'invalid' }}"))
    tokens['BROKEN_COMMIT'] = publish('invalid-output')
    git('update-ref', 'refs/heads/main', tokens['RECEIVER_COMMIT'])

    for name in ('recipes/review-v2/op.yaml', 'recipes/review-v2.py'):
        destination = scratch / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, destination)
    with ThreadingHTTPServer(('127.0.0.1', 0), GitReader) as server:
        server.repository = repo / '.git'
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            tokens['MIRROR_URL'] = f'http://127.0.0.1:{server.server_port}/recipes.git'
            # The same private Git mirror serves the Adaptive5 continuation at
            # the exact commit selected in the human's revision review.
            render(ROOT / 'recipe-tests/adaptive5/fixtures/waiter.yaml', scratch / 'waiter.yaml', tokens)
            current = scratch / 'adaptive5.test.yaml'
            render(ROOT / 'recipe-tests/adaptive5/fixtures/upgrade.cases.yaml', current, tokens)
            subprocess.run(['c2j', 'test', 'run', '--file', current, '--parallelism', '2',
                            '--case-timeout', '5m', '--out-dir', output.with_name(output.name + '-adaptive5')], check=True)
            render(FIXTURES / 'upstream.yaml', scratch / 'upstream.yaml', tokens)
            suite = scratch / 'family.test.yaml'
            render(FIXTURES / 'family.cases.yaml', suite, tokens)
            subprocess.run(['c2j', 'test', 'run', '--file', suite, '--parallelism', '2',
                            '--case-timeout', '5m', '--out-dir', output], check=True)
        finally:
            server.shutdown()
            thread.join()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out-dir', type=Path, required=True)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='upgrade-family-') as directory:
        run(Path(directory), args.out_dir.resolve())
