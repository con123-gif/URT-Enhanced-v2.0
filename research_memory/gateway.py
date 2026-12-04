"""Pure, deterministic state transitions for a single-writer research inbox."""
import hashlib
import json
import re
from pathlib import Path
import argparse

ID = re.compile(r'^[a-z0-9][a-z0-9_-]{0,99}$')

def identifier(value):
    if not isinstance(value, str) or not ID.fullmatch(value):
        raise ValueError('invalid identifier')
    return value

def required(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError('nonempty text required')
    return value.strip()

def fingerprint(item):
    text = ' '.join(required(item['claim']).casefold().split())
    return hashlib.sha256((item['project']+'\0'+text).encode()).hexdigest()

def empty():
    return {'version': 1, 'tasks': {}, 'inbox': {}, 'checkpoints': {}}

def apply(state, event):
    # The caller must commit with a non-force Git ref update and retry on conflict.
    s = json.loads(json.dumps(state))
    kind = event['kind']
    if kind == 'task':
        k = identifier(event['id'])
        if k in s['tasks']:
            raise ValueError('task exists')
        target = required(event['target'])
        project = identifier(event['project'])
        if any(t['project']==project and ' '.join(t['target'].casefold().split())==' '.join(target.casefold().split()) and t['status']!='done' for t in s['tasks'].values()):
            raise ValueError('duplicate active target')
        s['tasks'][k] = {'project':project, 'target':target, 'acceptance':required(event['acceptance']), 'status':'open', 'worker':None}
    elif kind == 'assign':
        k = identifier(event['task']); w = identifier(event['worker']); t = s['tasks'][k]
        if t['status'] != 'open' or any(x['worker']==w and x['status']=='active' for x in s['tasks'].values()):
            raise ValueError('task or worker already occupied')
        t.update(status='active', worker=w)
    elif kind == 'submit':
        if event.get('public_approved') is not True:
            raise ValueError('public approval required')
        k = identifier(event['id']); w = identifier(event['worker']); project = identifier(event['project'])
        if k in s['inbox']:
            raise ValueError('submission exists')
        item = {'worker':w,'project':project,'claim':required(event['claim']),'evidence':required(event['evidence']),'next_step':required(event['next_step']),'review':'pending'}
        # A text match is a review signal, never a mathematical equivalence test.
        item['fingerprint'] = fingerprint(item)
        item['similar'] = sorted(i for i, x in s['inbox'].items() if x['fingerprint']==item['fingerprint'])
        for other_id in item['similar']:
            other = s['inbox'][other_id]
            other['similar'] = sorted(set(other.get('similar', [])) | {k})
        s['inbox'][k] = item
    elif kind == 'checkpoint':
        if event.get('public_approved') is not True:
            raise ValueError('public approval required')
        k = identifier(event['task']); w = identifier(event['worker']); t = s['tasks'][k]
        if t['status']!='active' or t['worker']!=w:
            raise ValueError('worker does not own task')
        s['checkpoints'].setdefault(w, []).append({'task':k,'result':required(event['result']),'evidence':required(event['evidence']),'next_step':required(event['next_step'])})
    elif kind == 'review':
        i = s['inbox'][identifier(event['id'])]
        if i['review']!='pending' or event['decision'] not in ('accepted_for_followup','rejected','duplicate'):
            raise ValueError('invalid review')
        i.update(review=event['decision'], review_reason=required(event['reason']))
    elif kind == 'release':
        t = s['tasks'][identifier(event['task'])]
        if t['status']!='active':
            raise ValueError('not active')
        t.update(status='done' if event.get('done') is True else 'open', worker=None, disposition=required(event['reason']))
    else:
        raise ValueError('unknown event')
    return s

def resume(state, worker):
    identifier(worker)
    tasks = {k:v for k,v in state['tasks'].items() if v['worker']==worker and v['status']=='active'}
    history = state['checkpoints'].get(worker, [])
    return {'active_tasks':tasks,'latest_checkpoint':history[-1] if history else None,'active_checkpoint':next((c for c in reversed(history) if c['task'] in tasks), None),'pending_submissions':{k:v for k,v in state['inbox'].items() if v['worker']==worker and v['review']=='pending'}}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('state', type=Path)
    sub=p.add_subparsers(dest='command',required=True)
    sub.add_parser('init')
    a=sub.add_parser('apply'); a.add_argument('event',type=Path)
    r=sub.add_parser('resume'); r.add_argument('worker')
    args=p.parse_args()
    if args.command=='init':
        with args.state.open('x') as f: json.dump(empty(), f, indent=2)
        return
    state=json.loads(args.state.read_text())
    if args.command=='resume':
        print(json.dumps(resume(state,args.worker),indent=2)); return
    # Emit proposed state rather than overwrite. Manager reviews diff and commits.
    print(json.dumps(apply(state,json.loads(args.event.read_text())),indent=2))

if __name__=='__main__': main()
