import concurrent.futures
import io
import json
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile
import threading
import types
import unittest
from unittest.mock import patch

import yaml


ROOT = Path(__file__).resolve().parents[1]
SOURCE = yaml.safe_load((ROOT / 'recipes/go-release/kit.yaml').read_text())['sequence'][0]['inputs']['run']
release = types.ModuleType('release')
exec(compile(SOURCE.split('\n', 1)[1].rsplit('\nPYTHON', 1)[0], 'release.py', 'exec'), release.__dict__)


class ReleaseFixture(unittest.TestCase):
    owner = {'job_id': 'original-job', 'invocation': 'original-reserve'}
    successor = {'job_id': 'successor-job', 'invocation': 'successor-takeover'}

    def proof(self, **changes):
        return {'owner': self.owner, 'job': {'job_id': self.owner['job_id'], 'terminal': True, 'status': 'failed',
                                             'failure_kind': 'task_error', 'finished_at': '2026-11-30T00:00:00Z', **changes}}

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.repo, self.remote = self.root / 'source', self.root / 'remote.git'
        self.repo.mkdir()
        self.remote.mkdir()
        self.git(self.repo, 'init', '-b', 'main')
        self.git(self.remote, 'init', '--bare')
        self.git(self.repo, 'remote', 'add', 'origin', 'https://github.com/example/cli.git')
        for name, data in {'go.mod': 'module example.com/cli\ngo 1.26.1\n', 'README.md': 'read me', 'LICENSE': 'fixture',
                           'cmd/cli/main.go': 'package main\nfunc main() {}\n',
                           'npm/cli/bin/cli.js': '#!/usr/bin/env node\n',
                           'npm/cli/scripts/postinstall.js': '"use strict";\n'}.items():
            self.write(name, data)
        self.manifest = {'name': '@example/cli', 'version': '0.0.0-development', 'repository': 'https://github.com/example/cli',
                         'bin': {'cli': 'bin/cli.js'}, 'scripts': {'postinstall': 'node scripts/postinstall.js'},
                         'os': ['darwin', 'linux'], 'cpu': ['arm64', 'x64'], 'engines': {'node': '>=14'}}
        self.write('npm/cli/package.json', json.dumps(self.manifest))
        sha = self.commit()
        self.config = {'repository': 'github.com/example/cli', 'binary': '', 'package': '@example/cli', 'dist_tag': 'latest',
                       'commit': sha, 'candidate': sha, 'branch': 'main', 'allowed_branch': 'main', 'state_branch': 'c2-release-state',
                       'first_tag': 'v0.0.1', 'module': '.', 'entrypoint': '', 'go_version': '1.26.1', 'wrapper': '',
                       'docs': ['README.md', 'LICENSE', 'docs'],
                       'check_args': ['version'], 'check_stdout': 'cli {version}\n', 'linker': {'version': 'main.version'}}
        self.env = release.clean_env(self.root)

    @staticmethod
    def git(repo, *argv):
        return release.git(repo, *argv).decode().strip()

    def write(self, name, data):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data)

    def commit(self):
        self.git(self.repo, 'add', '.')
        self.git(self.repo, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid', 'commit', '-m', 'fixture')
        self.git(self.repo, 'push', str(self.remote), 'main')
        return self.git(self.repo, 'rev-parse', 'HEAD')

    def state(self, config, implementation=release.State):
        return implementation(Path(tempfile.mkdtemp(dir=self.root)), str(self.remote), config, self.env)

    def test_preflight_binds_origin_sha_branch_and_development_wrapper(self):
        config = release.preflight(self.repo, self.config)
        self.assertEqual(config['wrapper'], 'npm/cli')
        self.assertEqual(config['docs'], ['README.md', 'LICENSE'])
        for overridden in ({'candidate': 'a' * 40}, {'branch': 'development'}, {'repository': 'github.com/example/other'}):
            with self.assertRaises(release.ReleaseError):
                release.preflight(self.repo, {**self.config, **overridden})
        self.write('npm/cli/package.json', json.dumps({**self.manifest, 'version': '1.2.10'}))
        sha = self.commit()
        with self.assertRaisesRegex(release.ReleaseError, 'npm manifest identity mismatch'):
            release.preflight(self.repo, {**self.config, 'commit': sha, 'candidate': sha})
        self.assertEqual(self.git(self.remote, 'for-each-ref', '--format=%(refname)'), 'refs/heads/main')

    def test_native_branch_ref_proves_the_same_source_in_local_git(self):
        for configured in ('main', 'refs/heads/main'):
            with self.subTest(configured=configured):
                config = release.preflight(self.repo, {**self.config, 'branch': 'refs/heads/main',
                                                       'allowed_branch': configured})
                self.assertEqual(config, release.preflight(self.repo, self.config))
                self.state(config).prove_source()
        for received in ('refs/heads/development', 'refs/tags/main', 'refs/heads/refs/heads/main'):
            with self.subTest(received=received), self.assertRaises(release.ReleaseError):
                release.preflight(self.repo, {**self.config, 'branch': received})
        self.assertEqual(self.git(self.remote, 'for-each-ref', '--format=%(refname)'), 'refs/heads/main')

    def test_numeric_patch_serializes_and_reuses_an_old_verified_merge(self):
        previous = release.preflight(self.repo, self.config)
        for tag in ['v1.2.9', 'v1.2.10', 'v3.0.0-rc.1']:
            self.git(self.repo, 'tag', tag)
        self.git(self.repo, 'push', str(self.remote), '--tags')
        self.write('README.md', 'moving branch')
        sha = self.commit()
        current = release.preflight(self.repo, {**self.config, 'commit': sha, 'candidate': sha})
        intent = self.state(previous).reserve(self.owner)['intent']
        self.assertEqual(intent['tag'], 'v1.2.11')
        self.assertEqual(intent['source_commit'], previous['commit'])
        with self.assertRaisesRegex(release.ReleaseError, 'another merge'):
            self.state(current).reserve(self.successor)
        receipt = {'intent': intent, 'npm': {'install_check': 'passed'}}
        self.state(previous).checkpoint(self.owner, 'complete', receipt)
        self.assertEqual(self.state(current).reserve(self.successor)['intent']['tag'], 'v1.2.12')
        completed = release.reservation(self.state(previous).reserve(self.successor, self.proof()), self.successor)
        self.assertEqual(completed['complete'], receipt)
        self.assertFalse(completed['owns_shipping'])

    def race(self, config, owners, proof=None):
        barrier = threading.Barrier(len(owners), timeout=15)

        class LostPush(release.State):
            def call(self, *args, **kwargs):
                if args[0] == 'push':
                    barrier.wait()
                result = super().call(*args, **kwargs)
                if args[0] == 'push':
                    return subprocess.CompletedProcess(args, 1)
                return result

        with concurrent.futures.ThreadPoolExecutor(len(owners)) as executor:
            attempts = [executor.submit(self.state(config, LostPush).reserve, owner, proof) for owner in owners]
            return [release.reservation(attempt.result(), owner) for owner, attempt in zip(owners, attempts)]

    def test_same_merge_race_and_lost_push_only_grant_one_ship_owner(self):
        config = release.preflight(self.repo, self.config)
        results = self.race(config, [self.owner, self.successor])
        self.assertEqual(sum(row['owns_shipping'] for row in results), 1)
        self.assertEqual(results[0]['owner'], results[1]['owner'])
        self.assertEqual(results[0]['intent'], results[1]['intent'])
        self.assertEqual(results[0]['intent']['tag'], 'v0.0.1')
        self.assertEqual(self.git(self.remote, 'tag'), '')

    def test_mismatched_active_and_uncertain_owner_evidence_never_transfers(self):
        config = release.preflight(self.repo, self.config)
        original = self.state(config).reserve(self.owner)
        proofs = [None, self.proof(status='running', terminal=False), self.proof(status='unknown'),
                  self.proof(finished_at=''), self.proof(job_id='wrong-job'), self.proof(failure_kind='timeout'),
                  self.proof(status='cancelled', failure_kind='cancellation'), self.proof(failure_kind='system_error'),
                  {**self.proof(), 'owner': {**self.owner, 'invocation': 'wrong-invocation'}}]
        for proof in proofs:
            with self.subTest(proof=proof):
                observed = self.state(config).reserve(self.successor, proof)
                self.assertEqual(observed, original)
                self.assertFalse(release.reservation(observed, self.successor)['owns_shipping'])
        same_job = {**self.owner, 'invocation': 'other-invocation'}
        self.assertFalse(release.reservation(self.state(config).reserve(same_job, self.proof()), same_job)['owns_shipping'])
        with self.assertRaisesRegex(release.ReleaseError, 'retained completion receipt is invalid'):
            release.reservation({**original, 'complete': None}, self.owner)

    def test_retained_bytes_survive_fresh_workers_and_cannot_be_replaced(self):
        config = release.preflight(self.repo, self.config)
        intent = self.state(config).reserve(self.owner)['intent']
        name = 'checksums.txt'
        data = b'retained fixture'
        desc = self.desc(intent, name, data, 'checksums')
        self.state(config).checkpoint(self.owner, 'assets', {'files': [desc]}, {'assets/' + name: data})
        retry = self.state(config).checkpoint(self.owner, 'assets', {'files': []}, {'assets/' + name: b'would overwrite'})
        self.state(config).hydrate(retry, 'assets', self.root)
        self.assertEqual((self.root / name).read_bytes(), data)
        prepared = self.tarball(intent, self.root)
        npm_name = prepared['files'][0]['name']
        npm_bytes = (self.root / npm_name).read_bytes()
        self.state(config).checkpoint(self.owner, 'prepared', prepared, {'npm/' + npm_name: npm_bytes})
        third = {'job_id': 'third-job', 'invocation': 'third-takeover'}
        results = self.race(config, [self.successor, third], self.proof())
        self.assertEqual(sum(row['owns_shipping'] for row in results), 1)
        winner = next(row['owner'] for row in results if row['owns_shipping'])
        observed = self.state(config).reserve(winner)
        self.assertEqual(observed['intent'], intent)
        self.assertEqual(observed['prepared'], prepared)
        self.assertEqual(self.state(config).reserve(self.owner, self.proof())['owner'], winner)
        with self.assertRaisesRegex(release.ReleaseError, 'shipping ownership is not confirmed'):
            self.state(config).checkpoint(self.owner, 'complete', {})
        hydrated = self.root / 'recovered'
        self.state(config).hydrate(observed, 'prepared', hydrated)
        self.state(config).hydrate(observed, 'assets', hydrated)
        self.assertEqual((hydrated / name).read_bytes(), data)
        self.assertEqual((hydrated / npm_name).read_bytes(), npm_bytes)

    @staticmethod
    def desc(intent, name, data, kind):
        return {**{key: intent[key] for key in release.CORE}, 'name': name, 'kind': kind,
                'size': len(data), 'sha256': release.digest(data)}

    def tarball(self, intent, inbox, **fields):
        path = inbox / 'fixture.tgz'
        manifest = json.dumps({'name': self.config['package'], 'version': intent['version'], **fields}).encode()
        entry = tarfile.TarInfo('package/package.json')
        entry.size = len(manifest)
        with tarfile.open(path, 'w:gz') as tar:
            tar.addfile(entry, io.BytesIO(manifest))
        value = path.read_bytes()
        return {'intent': intent, 'phase': 'prepare', 'package': {'name': self.config['package'], 'version': intent['version']},
                'install_check': {'status': 'passed'}, 'files': [self.desc(intent, path.name, value, 'npm_tarball')],
                'registry': {'url': release.REGISTRY, 'outcome': 'not_attempted', 'integrity': release.integrity(value)}}

    def test_isolated_publisher_handoff_lost_response_and_conflicts(self):
        config = release.preflight(self.repo, self.config)
        intent = release.make_intent(config, 'v1.2.11')
        creds, writes = [], []
        url = release.REGISTRY + '@example/cli/-/cli-1.2.11.tgz'
        record = lambda value: {'name': '@example/cli', 'version': intent['version'],
                                'dist': {'tarball': url, 'integrity': release.integrity(value)}}

        def fetch(address, limit, absent=False):
            self.assertTrue(address.startswith(release.REGISTRY))
            if absent:
                return json.dumps(record(writes[-1])).encode() if writes else None
            if address == url:
                return writes[-1]
            self.assertTrue(address.endswith('/dist-tags'))
            return b'{"latest":"1.2.11"}'

        def upload(value):
            creds.append('synthetic-exchange')
            writes.append(value)
            raise ConnectionResetError('fixture response lost after acceptance')

        def isolated_publisher(prepared, registry=fetch):
            value = release.validated_tarball(prepared, intent, config, self.root)
            if (result := release.observe_npm(prepared, intent, config, registry)) is not None:
                return result
            try:
                upload(value)
            except ConnectionResetError:
                pass
            return release.observe_npm(prepared, intent, config, registry)

        invalid = self.tarball(intent, self.root, publishConfig={'registry': 'https://other.invalid/'})
        with self.assertRaisesRegex(release.ReleaseError, 'disallowed configuration'):
            isolated_publisher(invalid)
        self.assertEqual(creds, [])
        prepared = self.tarball(intent, self.root)
        original = (self.root / 'fixture.tgz').read_bytes()
        self.assertEqual(isolated_publisher(prepared)['sha256'], release.digest(original))
        self.assertEqual(isolated_publisher(prepared)['version'], '1.2.11')
        self.assertEqual(writes, [original])
        self.assertEqual(creds, ['synthetic-exchange'])
        with self.assertRaisesRegex(release.ReleaseError, 'conflicts'):
            isolated_publisher(self.tarball(intent, self.root, description='conflicting bytes'))
        self.assertEqual(writes, [original])
        (self.root / 'fixture.tgz').write_bytes(original)
        with self.assertRaisesRegex(release.ReleaseError, 'unknown fixture state'):
            isolated_publisher(prepared, lambda *args: (_ for _ in ()).throw(release.ReleaseError('unknown fixture state')))
        self.assertEqual(creds, ['synthetic-exchange'])

    def test_github_receipt_preserves_every_retained_asset(self):
        config = release.preflight(self.repo, self.config)
        intent = release.make_intent(config, 'v1.2.11')
        asset_names = ['cli_1.2.11_Linux_x86_64.tar.gz', 'cli_1.2.11_Linux_arm64.tar.gz',
                       'cli_1.2.11_Darwin_x86_64.tar.gz', 'cli_1.2.11_Darwin_arm64.tar.gz', 'checksums.txt']
        files = [self.desc(intent, name, name.encode(), 'checksums' if name == 'checksums.txt' else 'archive')
                 for name in asset_names]
        base = 'https://github.com/example/cli/releases/'
        assets = [{'id': ordinal, 'name': desc['name'], 'download_url': base + 'download/v1.2.11/' + desc['name'],
                   'file': {**desc}} for ordinal, desc in enumerate(files, start=1)]
        github = {'intent': intent, 'files': files, 'release': {'id': 1, 'url': base + 'tag/v1.2.11', 'tag': 'v1.2.11',
                  'commit': intent['source_commit'], 'draft': False, 'assets': assets}}
        result = release.github_for_npm(github, intent, files)
        self.assertIs(result['public'], True)
        self.assertEqual([item['name'] for item in result['assets']], asset_names)
        self.assertNotIn('file', result['assets'][0])
        assets[0]['file']['sha256'] = 'a' * 64
        with self.assertRaisesRegex(release.ReleaseError, 'descriptor or URL mismatch'):
            release.github_for_npm(github, intent, files)

    def test_signer_acceptance_changes_only_darwin_descriptors(self):
        config = release.preflight(self.repo, self.config)
        intent = release.make_intent(config, 'v0.0.1')
        inbox, outbox = self.root / 'inbox', self.root / 'outbox'
        inbox.mkdir()
        outbox.mkdir()
        files = []
        for platform, arch in sorted(release.TARGETS):
            name = f'{platform}-{arch}/cli'
            data = name.encode()
            (inbox / name).parent.mkdir()
            (inbox / name).write_bytes(data)
            files.append(dict(self.desc(intent, name, data, 'binary'), goos=platform, goarch=arch))
        calls = []

        def fake_signer(argv, cwd, env, data=None):
            self.assertEqual(argv[0], 'rcodesign')
            self.assertNotIn('GITHUB_TOKEN', env)
            self.assertNotIn('NODE_AUTH_TOKEN', env)
            calls.append(argv[1])
            if argv[1] == 'sign':
                path = Path(argv[-1])
                path.write_bytes(path.read_bytes() + b':signed')
            return subprocess.CompletedProcess(argv, 0, b'', b'for package upload 00000000-0000-4000-8000-000000000000 to finish')

        build = {'intent': intent, 'files': files}
        secret = {'p12': b'fixture', 'password': 'fixture', 'issuer': 'fixture', 'key_id': 'fixture', 'key': 'fixture'}
        with patch.object(release, 'run', fake_signer), patch.dict(os.environ, {'NODE_AUTH_TOKEN': 'not-a-real-token'}):
            result = release.signed(build, intent, inbox, outbox, secret)
        self.assertEqual(calls, ['sign', 'verify', 'notary-submit'] * 2)
        for desc in result:
            self.assertEqual('signing' in desc, desc['goos'] == 'darwin')
            self.assertEqual(release.digest((outbox / desc['name']).read_bytes()), desc['sha256'])


if __name__ == '__main__':
    unittest.main()
