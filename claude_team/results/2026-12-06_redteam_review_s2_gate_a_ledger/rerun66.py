#!/usr/bin/env python3
"""Red-team re-execution of every certificate the s2.gate_a_ledger ledger cites (its part iii), for the compute farm.

Written independently of the s2 runner: reads the cited check ids from ledger.toml, takes each one's `run` command
and `timeout` from research_archive/cathedral_arf_runner/registry.toml, runs it from the repository root with BLAS
threads pinned to 1, a few at a time, and writes out/rerun66.md (a table of exit codes and times) and
out/rerun66.json. Exits non-zero if any cited check is missing from the registry, fails, or times out.
Usage: python rerun66.py [--jobs N] [--only id1,id2]  (--only is for smoke tests)
"""
import json
import os
import subprocess
import sys
import time
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'cathedral_engine').is_dir())
LEDGER = ROOT / 'claude_team' / 'results' / '2026-12-04_s2_gate_a_ledger' / 'ledger.toml'
REGISTRY = ROOT / 'research_archive' / 'cathedral_arf_runner' / 'registry.toml'
OUT = HERE / 'out'


def main():
    jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else max(1, (os.cpu_count() or 2))
    led = tomllib.loads(LEDGER.read_text(encoding='utf-8'))
    reg = {c['id']: c for c in tomllib.loads(REGISTRY.read_text(encoding='utf-8'))['check']}
    cited = []
    for r in led['row']:
        for ch in r['checks']:
            if ch not in [c for _, c in cited]:
                cited.append((r['id'], ch))
    only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None   # smoke tests
    if only:
        cited = [(r, ch) for r, ch in cited if ch in only]
    missing = [ch for _, ch in cited if ch not in reg]
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', PYTHONHASHSEED='0')

    def run(item):
        row, ch = item
        if ch not in reg:
            return dict(row=row, id=ch, exit='missing', seconds=0.0, tail='')
        c = reg[ch]
        t = time.time()
        try:
            p = subprocess.run(c['run'], shell=True, cwd=ROOT, env=env, capture_output=True, text=True,
                               timeout=int(c.get('timeout', 600)))
            code, tail = p.returncode, (p.stdout + p.stderr)[-400:]
        except subprocess.TimeoutExpired:
            code, tail = 'timeout', ''
        return dict(row=row, id=ch, exit=code, seconds=round(time.time() - t, 1), tail=tail)

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        res = list(ex.map(run, cited))
    OUT.mkdir(exist_ok=True)
    (OUT / 'rerun66.json').write_text(json.dumps(res, indent=1))
    ok = [r for r in res if r['exit'] == 0]
    lines = ['# Red-team re-execution of the certificates cited by s2.gate_a_ledger', '',
             f'{len(ok)}/{len(res)} exit 0; wall {time.time() - t0:.1f} s with {jobs} workers; '
             f'summed {sum(r["seconds"] for r in res):.1f} s.', '', '| Row | Check id | Exit | Seconds |', '|---|---|---|---|']
    lines += [f'| {r["row"]} | `{r["id"]}` | {r["exit"]} | {r["seconds"]} |' for r in res]
    (OUT / 'rerun66.md').write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    bad = [r for r in res if r['exit'] != 0]
    for r in bad:
        print('NOT PASSING:', r['id'], r['exit'], r['tail'][-200:].replace('\n', ' | '))
    if missing or bad or (len(res) != 66 and not only):
        print(f'rerun66: FAIL ({len(bad)} not passing, {len(missing)} missing, {len(res)} cited)')
        sys.exit(1)
    print(f'rerun66: all {len(res)} cited certificates run here exit 0')


if __name__ == '__main__':
    main()
