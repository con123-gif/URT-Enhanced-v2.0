#!/usr/bin/env python3
"""Local, reproducible research memory. No network or external dependencies."""
import argparse
import hashlib
import json
import math
import re
import subprocess
from collections import Counter
from pathlib import Path

STATUSES = {'proved', 'numerically_verified', 'conjectured', 'disproved', 'unresolved'}
ID = re.compile(r'^[a-z0-9][a-z0-9_-]{0,100}$')
TOKEN = re.compile(r'[^\W_]+', re.UNICODE)
SCOPES = ('docs/', 'research_archive/', 'AGENTS.md', 'FIELD_NOTEBOOK.md')
SUFFIXES = {'.md', '.txt', '.py', '.lean', '.tex', '.json', '.toml'}
LIMIT = 500_000


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args])


def tokens(text):
    return TOKEN.findall(text.casefold())


def validate(note):
    for key in ('id', 'project', 'title', 'claim', 'status', 'source', 'next_step'):
        if key not in note:
            raise ValueError('missing ' + key)
    for key in ('id', 'project', 'title', 'claim', 'status', 'next_step'):
        if not isinstance(note[key], str) or not note[key].strip():
            raise ValueError('invalid ' + key)
    if not ID.fullmatch(note['id']) or note['status'] not in STATUSES:
        raise ValueError('invalid id or status')
    src = note['source']
    if not isinstance(src, dict) or not all(isinstance(src.get(k), str) and src[k].strip() for k in ('path', 'ref', 'locator')):
        raise ValueError('source requires path, immutable commit ref, locator')
    if not re.fullmatch(r'[0-9a-f]{40}', src['ref']):
        raise ValueError('source ref must be a full Git commit SHA')
    p = Path(src['path'])
    if p.is_absolute() or '..' in p.parts or '\\' in src['path'] or src['path'].startswith('-'):
        raise ValueError('source path must be repository-relative')
    if note['status'] in {'proved', 'numerically_verified', 'disproved'}:
        if not isinstance(note.get('evidence'), str) or not note['evidence'].strip():
            raise ValueError('status requires evidence; recording is not verification')
    links = note.get('links', [])
    if not isinstance(links, list) or any(not isinstance(x, str) or not ID.fullmatch(x) or x == note['id'] for x in links):
        raise ValueError('invalid links')
    return note


def check_source(root, note):
    src = note['source']
    git(root, 'cat-file', '-e', src['ref'] + '^{commit}')
    git(root, 'cat-file', '-e', src['ref'] + ':' + src['path'])


def record(root, note, approved):
    if not approved:
        raise ValueError('explicit public approval required; never publish private material')
    validate(note)
    check_source(root, note)
    folder = root / 'research_memory' / 'records'
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / (note['id'] + '.json')
    with path.open('x', encoding='utf-8') as f:
        f.write(json.dumps(note, ensure_ascii=False, indent=2) + '\n')
    return path


def corpus(root):
    # Index committed public research only, not untracked working files or chat archives.
    ref = git(root, 'rev-parse', 'HEAD').decode().strip()
    entries = git(root, 'ls-tree', '-r', '-z', ref).split(b'\0')
    for entry in entries:
        if not entry:
            continue
        meta, rawpath = entry.split(b'\t', 1)
        mode, kind, blob = meta.decode().split()
        path = rawpath.decode('utf-8', errors='replace')
        structured = path.startswith('research_memory/records/') and path.endswith('.json')
        if kind != 'blob' or mode not in ('100644', '100755'):
            continue
        if not structured and (not path.startswith(SCOPES) or Path(path).suffix not in SUFFIXES):
            continue
        if int(git(root, 'cat-file', '-s', blob)) > LIMIT:
            continue
        body = git(root, 'cat-file', 'blob', blob).decode('utf-8', errors='replace')
        note = validate(json.loads(body)) if structured else None
        if note:
            check_source(root, note)
        yield {'path': path, 'ref': ref, 'sha256': hashlib.sha256(body.encode()).hexdigest(), 'text': body, 'note': note}


def search(docs, query, limit=8, project=None, status=None):
    terms = set(tokens(query))
    if not terms:
        raise ValueError('search requires words')
    docs = [d for d in docs if (not project or (d['note'] or {}).get('project') == project) and (not status or (d['note'] or {}).get('status') == status)]
    counts = [Counter(tokens(d['path'] + ' ' + d['text'])) for d in docs]
    df = Counter(t for c in counts for t in terms if c[t])
    results = []
    for d, c in zip(docs, counts):
        score = sum((1 + math.log(c[t])) * math.log(1 + len(docs)/(1 + df[t])) for t in terms if c[t])
        if score:
            lines = [(i, line.strip()) for i, line in enumerate(d['text'].splitlines(), 1) if terms.intersection(tokens(line))]
            results.append({'score': round(score, 5), 'path': d['path'], 'ref': d['ref'], 'status': (d['note'] or {}).get('status', 'unclassified'), 'source': (d['note'] or {}).get('source'), 'matches': [{'line': i, 'text': line[:500]} for i, line in lines[:5]]})
    return sorted(results, key=lambda r: (-r['score'], r['path']))[:limit]


def graph(docs):
    notes = {d['note']['id']: d['note'] for d in docs if d['note']}
    return {'nodes': sorted(notes), 'edges': sorted([a, b] for a, n in notes.items() for b in set(n.get('links', [])) if b in notes), 'unresolved_links': sorted([a, b] for a, n in notes.items() for b in set(n.get('links', [])) if b not in notes)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=Path.cwd())
    sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('search'); s.add_argument('query'); s.add_argument('--limit', type=int, default=8); s.add_argument('--project'); s.add_argument('--status', choices=sorted(STATUSES))
    sub.add_parser('graph')
    r = sub.add_parser('record'); r.add_argument('file', type=Path); r.add_argument('--public-approved', action='store_true')
    a = p.parse_args()
    if a.cmd == 'record':
        print(record(a.root, json.loads(a.file.read_text(encoding='utf-8')), a.public_approved))
    elif a.cmd == 'graph':
        print(json.dumps(graph(list(corpus(a.root))), indent=2))
    else:
        if a.limit < 1:
            p.error('--limit must be positive')
        print(json.dumps(search(list(corpus(a.root)), a.query, a.limit, a.project, a.status), indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
