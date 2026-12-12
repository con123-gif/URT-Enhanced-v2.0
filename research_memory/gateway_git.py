"""Apply one approved gateway event in a disposable clone; never reset user work."""
import argparse
import json
import subprocess
import tempfile
from pathlib import Path
from gateway import apply

STATE = 'research_memory/gateway_state.json'

def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], stderr=subprocess.PIPE).decode().strip()

def push(root, branch):
    return subprocess.run(['git', '-C', str(root), 'push', '--porcelain', 'origin', 'HEAD:refs/heads/'+branch], capture_output=True, text=True)

def commit_event(remote, branch, event, attempts=3):
    if not 1 <= attempts <= 10:
        raise ValueError('attempts must be 1..10')
    git('.', 'check-ref-format', 'refs/heads/'+branch)
    for attempt in range(1, attempts+1):
        with tempfile.TemporaryDirectory(prefix='research-gateway-') as tmp:
            root = Path(tmp)/'repo'
            git(tmp, 'clone', '--single-branch', '--branch', branch, '--', remote, str(root))
            base = git(root, 'rev-parse', 'HEAD')
            state = json.loads(git(root, 'show', 'HEAD:'+STATE))
            proposed = apply(state, event)
            (root/STATE).write_text(json.dumps(proposed, indent=2)+'\n', encoding='utf-8')
            git(root, 'add', '--', STATE)
            git(root, 'commit', '-m', 'gateway: '+event['kind'], '--', STATE)
            commit = git(root, 'rev-parse', 'HEAD')
            result = push(root, branch)
            # Verify the remote even if push returned failure: a lost reply is possible.
            git(root, 'fetch', '--no-tags', 'origin', 'refs/heads/'+branch)
            observed = git(root, 'rev-parse', 'FETCH_HEAD')
            included = subprocess.run(['git','-C',str(root),'merge-base','--is-ancestor',commit,observed], capture_output=True).returncode
            if included == 0:
                if json.loads(git(root, 'show', commit+':'+STATE)) != proposed:
                    raise RuntimeError('committed state mismatch')
                return {'commit':commit,'observed_head':observed,'attempts':attempt,'state':proposed}
            if included != 1:
                raise RuntimeError('cannot verify remote ancestry')
            if result.returncode == 0 or observed == base:
                raise RuntimeError('push not verified: '+result.stderr.strip())
            # Remote advanced without our commit. Reapply against a fresh clone.
    raise RuntimeError('concurrent updates exhausted retry budget')

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('remote'); p.add_argument('branch'); p.add_argument('event',type=Path)
    a=p.parse_args()
    print(json.dumps(commit_event(a.remote,a.branch,json.loads(a.event.read_text())),indent=2))

if __name__=='__main__': main()
