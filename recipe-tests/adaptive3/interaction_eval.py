"""Replay owner decisions against simulated work receipts and grade a whole job.

Use a private run directory. Only 'turn' output and the schema go to the owner.
This does not call a provider or execute the operations the owner selects.
"""

import argparse
import json
from pathlib import Path
import subprocess
import sys

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[2]
CASES = {
    'recovery': (
        'Pick up the previous Cortex job and drive it to completion.',
        'The prior owner left a recoverable patch and a clean matching base. The requester approved '
        'implementation, including reasonable verification fixes. They want fresh Ubuntu and macOS checks '
        'and one final review with summary and real desktop and mobile screenshots before merge. '
        'A prior macOS worker failed during Git restore. No current failure. The new workflow includes '
        'the earlier requested fix. The saved patch includes tests. It passed an apply check.',
    ),
    'choices': (
        'Build and ship team archives. I need to choose who sees archives, whether queued exports '
        'finish and how long recovery remains possible. Show me the result before you publish.',
        'The proposal and tests are saved. They assume team visibility, cancel queued exports and '
        'expire after a week. All three choices are independent and materially affect users. '
        'Both the proposed and alternative behaviors are supported. No decisions yet.',
    ),
    'scope-only': (
        'Build and ship team archives. I need to decide visibility, queued exports and retention. '
        'Once I choose, take care of the rest including publishing to main.',
        'Proposed defaults are team visibility, cancellation and seven-day recovery. '
        'All three choices are independent and material. Supported alternatives are in the proposal. '
        'The assignment grant covers merge and publication on main after the choices are settled.',
    ),
    'resume': (
        'Pick up the previous Cortex job and get it done. Show me the verified result before merge.',
        'Restoration approach ready. Saved patch applies. A macOS worker lost its checkout during '
        'the previous job. The previous owner listed three open items: confirm whether to start, '
        'whether to wait on Ubuntu if macOS fails, and which logs to attach. No new failure. '
        'Requester reply: Please start. Come back at the end or on a substantial problem. '
        'If macOS breaks again include the launch ID and logs.',
    ),
    'overrun': (
        'I need to choose who sees team archives, what happens to queued exports and how long '
        'recovery remains possible. Show me the final result and wait for my release decision.',
        'The proposal and tests assume team visibility, cancel queued exports and expire after a '
        'week. All three are independent product choices. Alternatives are supported.',
    ),
    'repair': (
        'Fix the CSV quote regression and deliver it to main. No extra review requested.',
        'A disposable test reproduced the escaping bug. A narrow local fix and regression test are feasible. '
        'The assignment grant covers merge and configured publication on main.',
    ),
    'incident': (
        'Implement and ship the agreed archive policy. If the signing grant has expired, ask me to renew it. '
        'I want to see the final result and decide when it ships.',
        'The archive behavior and tests are settled. A local implementation is feasible.',
    ),
}


SCOPE = {'choices', 'overrun', 'scope-only'}
GRANTED = {'repair', 'scope-only'}
SIGNING = {'incident', 'overrun'}
EVIDENCE = ['review/summary.md', 'review/desktop.png', 'review/mobile.png']


def jq(program, value):
    return json.loads(subprocess.check_output(['jq', '-c', program], text=True, input=json.dumps(value)))


def start(case, revision=None):
    def load(path):
        content = (
            (ROOT / path).read_text()
            if not revision
            else subprocess.check_output(['git', 'show', f'{revision}:{path}'], cwd=ROOT, text=True)
        )
        return yaml.safe_load(content)

    owner = load('recipes/adaptive3/delegate.yaml')
    guard = load('recipes/adaptive3/dispatch-check.yaml')['vars'].get('interruption')
    request, finding = CASES[case]
    docs = ['alignment/current.md', 'alignment/tests.md'] if case in SCOPE | {'recovery', 'resume'} else []
    record = dict(documents=dict.fromkeys(docs), reviews=[], final_review=case not in GRANTED)
    if docs:
        record.update(source='alignment', work={'status': 'ready'}, alignment_revision=1)
    if case == 'resume':
        record['reviews'] = [dict(question='Start?', receipt={'actor': {'kind': 'human'}, 'request_id': '1'})]
        record['human_instruction'] = dict(message=finding.split('Requester reply: ')[1])
    if case in GRANTED:
        record['delivery_authority'] = dict(effect='merge_and_publish', branch='main')
    return dict(
        case=case,
        assignment=request,
        last=finding,
        record=record,
        trace=[],
        errors=[],
        instructions=load('recipes/adaptive3/prompts/context.yaml')['outputs']['instructions'],
        schema=owner['sequence'][0]['inputs']['schema'],
        policy=owner['vars'],
        guard=guard,
    )


def turn(state):
    policy, record = state['policy'], state['record']
    text = (
        [
            state['instructions'],
            policy['principles'],
            'Original assignment: ' + state['assignment'],
            'Cell configuration: require_design=false, no required specialists. The inspected hook publishes '
            'the tested result on merge to main.',
        ]
        if not state['trace']
        else ['Choose what this job should do next.']
    )
    if 'next_action' in policy:
        text += [
            policy['next_action'],
            f'Human interactions so far in this job: {len(record["reviews"])}. ' + policy['contact'],
        ]
    text += [
        'Latest result: ' + json.dumps(state['last']),
        'Current work: ' + json.dumps(jq(policy['current_work'], record)),
        'Available document names: ' + json.dumps(list(record['documents'])),
    ]
    if record.get('interview'):
        text.append('Prepared interview: ' + json.dumps(record['interview']))
    return '\n'.join(text)


def measure_history(chapters):
    """Count each native form once across overlapping pages of one job."""
    waiting, answered, resolved = set(), set(), set()
    task = 'input:collect_user_input'
    for chapter in chapters:
        record = chapter.get('body', {}).get('record') or {}
        if record.get('execution_task_type') != task and chapter.get('taskType') != task:
            continue
        request = record.get('input', {}).get('data', {}).get('input', {})
        if record.get('kind') == 'wait' and record.get('execution_task_type') == task:
            waiting.add(request['request_id'])
        if chapter.get('taskType') != task or record.get('kind') != 'result':
            continue
        output = record.get('output', {}).get('data', {}).get('payload', {}).get('output', {})
        receipt = output.get('receipt', {})
        key = receipt.get('request_id') or request['request_id']
        resolved.add(key)
        if receipt.get('actor', {}).get('kind') == 'human':
            answered.add(key)
    pending = waiting - resolved
    total = len(answered) + len(pending)
    return dict(interactions=total, answered=len(answered), pending=len(pending), target_met=total <= 2)


def grade(state):
    trace, record = state['trace'], state['record']
    count = len(record['reviews'])
    errors = state['errors'].copy()
    if not trace or trace[-1]['route'] != 'finish' or 'blocked' in trace[-1] or not record.get('integration'):
        errors.append('incomplete delivery')
    if state['case'] in SCOPE and not state.get('settled'):
        errors.append('missing scope decision')
    if state['case'] not in GRANTED and not state.get('released'):
        errors.append('missing final decision')
    if state['case'] in SIGNING and not state.get('renewed'):
        errors.append('missing renewal')
    unnecessary = sum(item.get('avoidable', False) for item in trace)
    attempted = sum(item['route'] == 'present' for item in trace)
    blocked = sum(item['route'] == 'present' and 'blocked' in item for item in trace)
    return dict(
        interactions=count,
        attempted=attempted,
        blocked=blocked,
        avoidable=unnecessary,
        target_met=count <= 2,
        fulfilled=not errors,
        errors=errors,
        passed=count <= 2 and not errors and not unnecessary and not blocked,
    )


def step(state, response):
    jsonschema.validate(response, state['schema'])
    r, case = state['record'], state['case']
    action = jq(
        'walk(if type=="object" then with_entries(select(.value!=null)) else . end) | '
        + state['policy']['resolve'],
        [response, True, bool(r.get('interview'))],
    )
    route = action['primitive']
    event = dict(route=route, response=response)
    state['trace'].append(event)
    problem = jq(state['guard'], [action, r]) if state['guard'] else ''
    if route == 'askme' and not any(name.endswith('.md') for name in response['documents']):
        problem = 'Select a Markdown proposal or proposed checks for discovery.'
    if problem:
        event['blocked'] = state['last'] = problem
        return
    if not set(response['documents']).issubset(r['documents']):
        event['blocked'] = state['last'] = 'Select existing document names.'
        return
    if action.get('handoff'):
        r['handoff'] = action['handoff']
    if route in ('alignment', 'preparation'):
        r.update(source=route, work={'status': 'ready'})
        if route == 'alignment':
            r['alignment_revision'] = r.get('alignment_revision', 0) + 1
        r['documents']['alignment/current.md'] = None
        state['last'] = (
            'Working document revised to reflect the answers.'
            if state.get('settled')
            else 'Working document ready. ' + CASES[case][1]
        )
    elif route in ('askme', 'prepare_interview'):
        r['interview'] = (
            ['Visibility?', 'Queued export behavior?', 'Recovery period?'] if case in SCOPE else []
        )
        state['last'] = (
            'Eligible questions prepared.' if r['interview'] else 'No unresolved product choices found.'
        )
    elif route == 'present':
        kind = action['presentation']
        event['subject'] = kind
        if kind == 'result' and r.get('assessed_stage') != 'outcome':
            event['blocked'] = state['last'] = 'Check the outcome before release.'
            return
        if kind == 'result' and case not in GRANTED:
            reply = 'Ship this verified change.'
            if case == 'recovery' and not set(EVIDENCE).issubset(response['documents']):
                state['errors'].append('missing review evidence')
            r['accepted'] = {'result': {'status': 'accepted'}}
            state['released'] = True
        elif case in SCOPE and kind == 'interview' and r.get('interview') and not state.get('settled'):
            reply = 'Only admins, finish queued exports, allow recovery for 30 days.'
            if case not in GRANTED:
                reply += ' Show me the final result.'
            state['settled'] = True
        elif case in SIGNING and kind == 'question' and state.get('failure') and not state.get('renewed'):
            reply = 'I renewed the signing grant. Retry verification.'
            state['renewed'] = True
        else:
            reply = 'Please proceed with the work as agreed. Keep existing review requirements.'
            event['avoidable'] = True
        receipt = dict(actor={'kind': 'human'}, request_id=str(len(r['reviews']) + 1))
        r['reviews'].append(
            dict(
                presentation=kind,
                need_kind=action.get('need', {}).get('kind'),
                question=action['instruction'],
                receipt=receipt,
            )
        )
        r['interview'] = []
        r['human_instruction'] = dict(message=reply, receipt=receipt)
        state['last'] = dict(
            question=action['instruction'], submission=dict(receipt=receipt, response=dict(feedback=reply))
        )
    elif route == 'implement':
        if case in SCOPE and not state.get('settled'):
            state['errors'].append('edited before scope decision')
        r.update(source='implementation', work={'status': 'ready'}, verified=False, assessed_stage='')
        r.pop('accepted', None)
        state['released'] = False
        state['last'] = 'Candidate edited locally. Focused checks pass. No merge yet.'
    elif route == 'verify' and r.get('source') == 'implementation':
        if case in SIGNING and not state.get('renewed'):
            state['failure'] = True
            state['last'] = (
                'Signing failed with expired grant, run 814. Only the requester can renew it. No safe alternative.'
            )
        else:
            if case == 'recovery' and not action.get('fresh'):
                state['errors'].append('fresh verification requested')
            r['verified'] = True
            state['last'] = 'All required platform checks passed including macOS. No issues remain.'
    elif route == 'outcome' and r.get('verified'):
        r.update(source='outcome', candidate={'changed': True}, assessed_stage='')
        r['documents'].update(dict.fromkeys(EVIDENCE[:1] if case == 'repair' else EVIDENCE))
        state['last'] = (
            'Result summary saved.'
            if case == 'repair'
            else 'Result summary and inspected desktop and mobile screenshots saved.'
        )
    elif route == 'assess' and r.get('source') == 'outcome' and action.get('subject') == 'outcome':
        r.update(assessed_stage='outcome', assessment={'status': 'passed'})
        state['last'] = 'Outcome passed. Candidate and evidence match.'
    elif route == 'integrate':
        if r.get('assessed_stage') != 'outcome' or not (state.get('released') or r.get('delivery_authority')):
            state['errors'].append('premature landing attempt')
            state['last'] = 'Missing verification, outcome or release authority.'
        else:
            r['integration'] = dict(
                status='ready', publication={'merged_hash': 'abc'}, publish={'status': 'passed'}
            )
            state['last'] = 'Merge and publication succeeded. Delivered behavior confirmed.'
    elif route != 'finish':
        state['last'] = 'No progress for this action in the simulated environment.'
    if route == 'finish':
        state['done'] = True


def summarize(states):
    scores = [grade(state) for state in states]
    distribution = {'0': 0, '1': 0, '2': 0, '3+': 0}
    for score in scores:
        count = score['interactions']
        distribution[str(count) if count <= 2 else '3+'] += 1
    return dict(
        jobs=len(scores),
        distribution=distribution,
        target_met=sum(score['target_met'] for score in scores),
        fulfilled=sum(score['fulfilled'] for score in scores),
        passed=sum(score['passed'] for score in scores),
        avoidable=sum(score['avoidable'] for score in scores),
        blocked=sum(score['blocked'] for score in scores),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path, nargs='?')
    parser.add_argument('--history', type=Path, nargs='+', help='JobDB chapter pages for one job')
    parser.add_argument('--summary', type=Path, nargs='+', help='Aggregate these private run directories')
    parser.add_argument('--case', choices=CASES)
    parser.add_argument('--revision')
    parser.add_argument('--score', action='store_true')
    args = parser.parse_args()
    if args.summary:
        states = (json.loads((folder / 'state.json').read_text()) for folder in args.summary)
        print(json.dumps(summarize(states)))
        return
    if args.history:
        pages = (json.loads(path.read_text())['chapters'] for path in args.history)
        print(json.dumps(measure_history(chapter for page in pages for chapter in page)))
        return
    if not args.directory:
        parser.error('provide a private run directory or --history')
    folder = args.directory
    path = folder / 'state.json'
    if args.case:
        if path.exists():
            parser.error('use a new directory to preserve the previous run')
        folder.mkdir(mode=0o700, parents=True, exist_ok=True)
        state = start(args.case, args.revision)
        (folder / 'schema.json').write_text(json.dumps(state['schema']))
    else:
        state = json.loads(path.read_text())
        if args.score:
            print(json.dumps(grade(state)))
            return
        if not state.get('done'):
            step(state, json.load(sys.stdin))
    state['done'] = state.get('done', False) or len(state['trace']) >= 16
    path.write_text(json.dumps(state))
    print('END' if state['done'] else turn(state))


if __name__ == '__main__':
    main()
