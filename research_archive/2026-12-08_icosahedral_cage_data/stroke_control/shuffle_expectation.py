"""Expected repeat counts under a time permutation within each recorded tracer."""
from collections import Counter, defaultdict
from fractions import Fraction
import json
from pathlib import Path
import sys


def run(directory):
    grouped = defaultdict(Counter)
    for line in (directory/'events.jsonl').read_text().splitlines():
        r = json.loads(line)
        pairs = sum(r['hist'])
        if not pairs:
            continue
        counts = Counter(event[2] for event in r['strokes'])
        size = sum(counts.values())
        # Every pair of distinct fixed slots in a random ordering has this probability.
        repeat = Fraction(sum(n*(n-1) for n in counts.values()), size*(size-1))
        for group in r['groups']:
            totals = grouped[group]
            totals.update(dict(pairs=pairs,observed=r['hist'][0],expected=pairs*repeat,
                               centers=1,first_observed=int(r['first']==0),first_expected=repeat))
    return {g:{key:(float(value) if isinstance(value,Fraction) else value)
               for key,value in row.items()} for g,row in grouped.items()}


if __name__=='__main__':
    folder=Path(sys.argv[1])
    contents=json.dumps(run(folder),indent=2)
    (folder/'shuffle_summary.json').write_text(contents+'\n')
    print(contents)
