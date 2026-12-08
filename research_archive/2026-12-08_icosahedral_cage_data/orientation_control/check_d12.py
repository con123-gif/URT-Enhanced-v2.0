"""No-fit return and reversal checks on the Chessex D12 label sequence."""
import hashlib
import json
import re
from pathlib import Path
from collections import Counter
from itertools import pairwise
from urllib.request import urlopen
from scipy.optimize import brentq
from scipy.stats import binom, binomtest
import numpy as np

HERE = Path(__file__).resolve().parent
LABELS_SHA = "844f63d1df14d6680b2ceb8fd497422c463ca64abd40a2036b7075583f53bfc6"
SUMMARY_SHA = "16d5fa1b8aa09787c1eeb6f39e0e2e340052370792039f81a72a9db84362ad3c"
COMMIT = 'ab1622f78d4b23c9e75aaabfa50b7f06db9685e0'
URL = (f'https://raw.githubusercontent.com/markfickett/dicehistogram/{COMMIT}/'
       'data/151027d12chessexgeminicoppersteel/')


def source_bytes(name, sha):
    local = HERE / name
    if local.exists():
        data = local.read_bytes()
    else:
        with urlopen(URL + name, timeout=20) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != sha:
        raise ValueError(f'Source hash mismatch for {name}')
    return data


labels = source_bytes('labels.csv', LABELS_SHA)
clusters = source_bytes('summary.json', SUMMARY_SHA)
headings, numbers = [], []
for row in labels.decode().splitlines():
    if row.startswith('#'):
        headings.append(row)
    else:
        numbers.append(int(row))
groups = [int(v) for v in headings[-1].split('were: ')[1].split()]
frames = sorted((int(re.fullmatch(r'DSC_(\d+)\.JPG', filename).group(1)), label)
                for label, group in zip(groups, json.loads(clusters), strict=True)
                for filename in group)
ids, reconstructed = zip(*frames)
assert list(reconstructed) == numbers
assert len(set(ids)) == len(ids)
breaks = [n for n in range(1, len(ids)) if ids[n] != ids[n-1]+1]
cuts = [0, *breaks, len(numbers)]
segments = [numbers[a:b] for a,b in pairwise(cuts)]
pairs = [p for seg in segments for p in pairwise(seg)]
same = sum(a == b for a,b in pairs)
print('runs',len(numbers),'segments',[(ids[a],ids[b-1],b-a) for a,b in pairwise(cuts)])
print('consecutive pairs',len(pairs),'same face',same,'frequency',same/len(pairs))
for predicted in (1/12,52/217):
    print('same-face exact binomial',predicted,binomtest(same,len(pairs),predicted).pvalue)
print('Clopper-Pearson 95%',binomtest(same,len(pairs)).proportion_ci())
excursions=[]
for seg in segments:
    visits=[j for j,v in enumerate(seg) if v==1]
    excursions.extend(seg[i:j+1] for i,j in pairwise(visits))
decisive=[p for p in excursions if len(p)>=4 and p[1] != p[-2]]
up=sum(p[1] < p[-2] for p in decisive)
print('complete excursions, decisive by endpoint order, ascending',len(excursions),len(decisive),up)
result=binomtest(up,len(decisive))
print('exact reversal p, label-order ascending CI', result.pvalue, result.proportion_ci())
n = len(decisive)
low = max(k for k in range(n//2) if binomtest(k, n).pvalue <= .05)
high = n-low
power_threshold = brentq(lambda q: binom.cdf(low, n, q)+binom.sf(high-1, n, q)-.80, .5, .99)
print('rejection region <= and >=, 80% power at ascending probability or complement',
      low, high, power_threshold)
edges=[(i,j) for i in range(1,13) for j in range(i+1,13)]
vects=[]
for p in excursions:
    counts=Counter(pairwise(p))
    vects.append([counts[i,j]-counts[j,i] for i,j in edges])
vects=np.array(vects,dtype=int)
usable=vects[np.any(vects != 0,axis=1)]
observed=int(sum(usable.sum(axis=0)**2))
# Each complete excursion is conditionally equiprobable in either direction
# under every reversible time-homogeneous Markov kernel. Its edge vector flips
# sign. Conditional on the unoriented excursions, sample the exact null.
draws=99999
rng=np.random.default_rng(101)
hits=0
for start in range(0,draws,1000):
    batch=min(1000,draws-start)
    signs=2*rng.integers(0,2,(batch,len(usable)),dtype=np.int64)-1
    stat=np.square(signs@usable).sum(axis=1)
    hits += int((stat>=observed).sum())
print('omnibus reversal nonzero vectors, squared circulation, null >=, sampled, rank p, MC CI',len(usable),observed,hits,draws,(1+hits)/(1+draws),binomtest(hits,draws).proportion_ci())
