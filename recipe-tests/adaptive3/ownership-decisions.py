"""Sample independent owner decisions with local Codex. Pass an output directory and optional case IDs."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

import jsonschema
import yaml


def guidance(recipe):
    policy = recipe['vars']
    return '\n' + policy['next_action'] + '\n' + policy['contact']


def resolve(recipe, path):
    response = json.loads(path.read_text())
    jsonschema.validate(response, recipe['sequence'][0]['inputs']['schema'])
    # The agent adapter omits null optional fields before the owner decision is routed.
    program = 'walk(if type=="object" then with_entries(select(.value!=null)) else . end) | ' + recipe['vars']['resolve']
    routed = subprocess.run(['jq', '-c', program], input=json.dumps([response, True, False]),
                            capture_output=True, text=True, check=True)
    return json.loads(routed.stdout)


def matches(case, action):
    documents = set(action['documents'])
    return (action['primitive'] in case['actions']
            and documents <= set(case.get('documents', []))
            and documents >= set(case.get('required_documents', []))
            and all(action.get(key) == expected for key, expected in case.get('fields', {}).items())
            and all(value in action['instruction'] for value in case.get('reported_values', [])))


def replay_scheduler(output, schema_file, recipe, manifest):
    """Resume the same owner after each worker result, as the production loop does."""
    cases = {case['id']: case for case in manifest}
    partial = cases['pgjobdb']
    final = cases['pgjobdb-review']
    steps = [(partial, partial['first_result']), (partial, partial['event']), (final, final['event'])]
    session = None
    with tempfile.TemporaryDirectory() as work:
        history = Path(work) / 'history'
        history.mkdir()
        for index, (case, event) in enumerate(steps, 1):
            target = output / f'scheduler-turn-{index}.json'
            prompt = ('Choose what this job should do next.' if session else
                      recipe['vars']['principles'] + '\nAssignment: ' + partial['assignment'])
            prompt += guidance(recipe) + ('\nLatest result: ' + event + '\nAvailable document names: ' +
                       json.dumps(case.get('documents', [])) + '\nDispatch the next action. Use no local tools.')
            command = ['codex', 'exec', '-s', 'read-only', '-c', 'sqlite_home=' + json.dumps(str(history))]
            if session:
                command += ['resume']
            command += ['--json', '--skip-git-repo-check', '--output-schema', str(schema_file), '-o', str(target)]
            with target.with_suffix('.log').open('w') as log:
                run = subprocess.run(command + ([session] if session else []) + ['-'], cwd=work,
                                     input=prompt, text=True, stdout=subprocess.PIPE, stderr=log, timeout=120)
                log.write(run.stdout)
            run.check_returncode()
            events = [json.loads(line) for line in run.stdout.splitlines() if line.strip()]
            returned = next(e['thread_id'] for e in events if e.get('type') == 'thread.started')
            if session and returned != session:
                raise ValueError('The scheduler owner did not resume its original thread')
            session = returned
            action = resolve(recipe, target)
            if not matches(case, action):
                raise ValueError(f'Inspect scheduler turn {index}: {target}')
            if index == len(steps) and (action['primitive'] != 'present' or
                                       set(action['documents']) != set(final['documents'])):
                raise ValueError('The solved scheduler case still owes its measured result and human review')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--resume-scheduler', action='store_true', help='Replay the scheduler worker sequence in one saved owner session')
    parser.add_argument('cases', nargs='*')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    output = args.output.resolve()
    tests = Path(__file__).resolve().parent
    recipe = yaml.safe_load((tests.parents[1] / 'recipes/adaptive3/delegate.yaml').read_text())
    manifest = json.loads((tests / 'fixtures/ownership-decisions.json').read_text())
    schema = recipe['sequence'][0]['inputs']['schema']
    schema_file = output / 'decision-schema.json'
    schema_file.write_text(json.dumps(schema))
    if args.resume_scheduler:
        replay_scheduler(output, schema_file, recipe, manifest)
        return
    failed = []
    for case in manifest:
        if args.cases and case['id'] not in args.cases:
            continue
        response = output / (case['id'] + '.json')
        allowance = recipe['vars']['exhausted'] if case.get('visits') == 64 else ''
        prompt = (recipe['vars']['principles'] + guidance(recipe) + '\nAssignment: ' + case['assignment'] +
                  '\n' + allowance + '\nLatest result: ' + case['event'] +
                  '\nAvailable document names: ' + json.dumps(case.get('documents', [])))
        with tempfile.TemporaryDirectory() as work:
            def choose(prompt, target):
                with target.with_suffix('.log').open('w') as log:
                    return subprocess.run(['codex', 'exec', '--skip-git-repo-check', '--ephemeral', '-s', 'read-only',
                                           '-C', work, '--output-schema', str(schema_file), '-o', str(target), '-'],
                                          input=prompt, text=True, stdout=log, stderr=log, timeout=120)
            if case.get('hook'):
                lookup = output / (case['id'] + '-lookup.json')
                ask = choose(prompt + '\nThe worker can read the target cell. Dispatch the next action. Use no local tools.', lookup)
                if ask.returncode or resolve(recipe, lookup)['primitive'] not in ('alignment', 'preparation', 'assess', 'consult'):
                    failed.append(case['id'] + ' before hook inspection')
                    continue
                content = (tests / 'fixtures/ownership' / (case['hook'] + '.yaml')).read_text()
                prompt += ('\nLast owner action: ' + lookup.read_text() +
                           '\nWorker returned the exact configured .c2/recipes/hooks/build/publish.yaml:\n' + content)
            run = choose(prompt + '\nSelect the next action. This replay supplies the available receipts. Use no tools.', response)
        if run.returncode:
            failed.append(case['id'])
            continue
        action = resolve(recipe, response)
        if not matches(case, action):
            failed.append(case['id'])
    if failed:
        raise SystemExit('Inspect decisions for ' + ', '.join(failed))


if __name__ == '__main__':
    main()
