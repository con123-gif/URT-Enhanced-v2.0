# D1 addendum — bias-independent parity calibration and stationary holdout
Run 20261213T134325Z, after the core D report. Native signed-event model only; no measured data, parameter fit, physical detector, or selection of kappa.

For each spatial mark l, the signed weighted matrix V_l=S_l^T q annihilates the constant vector on both sides, exactly. Hence all stationary pair probabilities independent of kappa. Group ordered label pairs by repeated, adjacent, nonadjacent nonantipodal, antipodal. For each class c the two-step matrix C_c(kappa)=sum_{(i,j) in c} T_j(kappa)T_i(kappa) satisfies C_c1=p_c1 and 1^T C_c=p_c1^T for every kappa; checked as degree-two exact matrix coefficient identities. Consequently from any post-event hidden state the next disjoint pair class law is p_c and disjoint pair classes are iid. From the stationary initial law, conditioning on every pair-class outcome leaves the hidden state uniform, so a subsequent disjoint triple-score holdout starts stationary even conditional on the calibration result (given true parity). This is stronger than using overlapping pairs as iid.

Exact categorical vectors: even (9185,25171,10093,1835)/46284; odd (8429,23281,11983,2591)/46284. Match G fractions under native bit orientation. Equal decision-cost likelihood classifier: take 3207 disjoint pairs (6414 signed labels) as frozen calibration, decide even iff product p_even(c)/p_odd(c)>=1, then use parity-specific score on following separate fixed window count. For either true parity, Markov inequality on sqrt of likelihood ratio under the wrong-class event yields error <=H^n, H=sum_c sqrt(p_even p_odd)=.9978480170104655. At n=3207 H^n=.0009989098975007992, rigorously upper certified by integer rational square-root ceilings. No parity probability is fitted or assumed; equal decision costs are an explicitly declared analysis design. This calibrates model parity, not a physical parity detector. Conditional null of either selected triple score remains zero at both parities, but for claimed chirality direction account for classifier error or use common score. If true parity is independently physically known, no calibration is needed. Holdout observations must not overlap calibration labels. Missing events, drifting orientation or changed generator invalidate this guarantee; include independently characterized censoring and no-drive controls. Reproduction uses `audit.py` from main REPLAY archive in same folder, and `OPENBLAS_NUM_THREADS=1 python -u parity_calibration.py`. Exact source and stdout follow.

Previous main publication readback confirmed: replay commit 630c86aa59ae3aa0e60a0f9a31ca85fee7047c1d, blob 0db52dd1b7c14a21df3ee67f050b0517e604a459; report commit 3beec67d4bdd03f72956464f6c4bcfe8950744ae, blob f0cf054b4d3838e5ff46afea0f1a986f6aae6aa0. Core private checkpoint saved. Pickup 13:43:25 UTC, final constructive test around 13:52 UTC; elapsed wall proxy below 600s, active time unmetered. No idle padding or schedule changes. R1/D/G/V review requested through append-only report; no notification threshold met.

## parity_calibration.py
```python
"""Bias-robust parity calibration from disjoint spatial-label pairs; exact law.
Calibration uses geometry alone, not measured data. Frozen holdout classification.
"""
from pathlib import Path
exec(Path(__file__).with_name('audit.py').read_text().split('for parity in (0,1):')[0])
from scipy.stats import binom
from math import ceil
from scipy.special import logsumexp
one=sp.ones(20,1); k=sp.symbols('k'); out=[]
for par in (0,1):
    ids=[i for i in range(64) if i.bit_count()%2==par]; a=A[np.ix_(ids,ids)]; ss=S[np.ix_(ids,ids)]; ll=labels[np.ix_(ids,ids)]; act=np.where(np.any(ss,axis=1))[0]
    q=(15*sp.eye(32)-sp.Matrix(a-(ss!=0))).inv().extract(act.tolist(),act.tolist());sa=ss[np.ix_(act,act)];la=ll[np.ix_(act,act)];
    U=[sp.Matrix((la==l).astype(int))*q for l in range(12)]; V=[sp.Matrix((sa*(la==l)).T)*q for l in range(12)]
    # signed within-label degree cancels at every source/destination; independent of k
    assert all(t*one==sp.zeros(20,1) and one.T*t==sp.zeros(1,20) for t in V)
    groups=[[],[],[],[]]
    for i,j in it.product(range(12),repeat=2):groups[0 if i==j else 1 if adj[i,j] else 3 if anti[i]==j else 2].append((i,j))
    probs=[]
    for g in groups:
        C0=sum((U[j]*U[i] for i,j in g),sp.zeros(20));C1=sum((U[j]*V[i]+V[j]*U[i] for i,j in g),sp.zeros(20));C2=sum((V[j]*V[i] for i,j in g),sp.zeros(20));p=(one.T*C0*one)[0]/20
        assert C0*one==p*one and one.T*C0==p*one.T
        for C in (C1,C2):assert C*one==sp.zeros(20,1) and one.T*C==sp.zeros(1,20)
        probs.append(p)
    assert sum(probs)==1;out.append(probs);print('parity',par,'repeat,adjacent,nonadjacent nonanti,antipodal',probs,[float(x) for x in probs])
# Because each class kernel preserves the uniform law up to a scalar for all k,
# disjoint pair categories are iid and post-calibration hidden state remains uniform even given outcome.
# Fixed binary alternative: classify on antipodal/nonadjacent/repeat/adjacent (all checked); freeze using max theoretical Hellinger separation.
for j in range(4):
    p0,p1=map(float,[out[0][j],out[1][j]]); h=sqrt(p0*p1)+sqrt((1-p0)*(1-p1));
    # likelihood ratio with equal decision costs/prior for classifier only, not assumed physical mixture
    n=ceil(log(.001)/log(h));a=log(p0/p1);b=log((1-p0)/(1-p1));cut=-n*b/(a-b)
    if p0>p1:
        # classify 0 for k >= ceil(cut), 1 otherwise
        cutoff=ceil(cut); err0=binom.cdf(cutoff-1,n,p0);err1=binom.sf(cutoff-1,n,p1)
    else:
        cutoff=int(np.floor(cut));err0=binom.sf(cutoff,n,p0);err1=binom.cdf(cutoff,n,p1)
    print('binary class',j,'Bhattacharyya',h,'N pairs for each error <=.001 by Markov bound',n,'threshold',cut,'actual model errors',err0,err1)
# Categorical Hellinger bound on two likelihood errors: E_p sqrt(q/p) = h^n
h=sum(sqrt(float(a*b)) for a,b in zip(*out));n=ceil(log(.001)/log(h));print('all 4 categories Bhattacharyya',h,'N pairs',n,'bound',h**n)
# Rigorous one-sided certificate for N=3207 using integer ceiling sqrt of rational products.
from math import isqrt
D=10**15
upper=0
for a,b in zip(*out):
    z=a*b; num=int(z.p)*D*D; den=int(z.q); m=isqrt(num//den)
    if m*m*den<num:m+=1
    assert (m-1)**2*den<num<=m*m*den
    upper+=m
assert 1000*upper**3207 <= D**3207
print('rigorous Hellinger upper',str(Fraction(upper,D)),'and 1000*upper^3207 <= D^3207: PASS')

```

## stdout
```text
parity 0 repeat,adjacent,nonadjacent nonanti,antipodal [9185/46284, 25171/46284, 10093/46284, 1835/46284] [0.19844870797683864, 0.5438380433843228, 0.21806671852043902, 0.03964653011839945]
parity 1 repeat,adjacent,nonadjacent nonanti,antipodal [8429/46284, 23281/46284, 11983/46284, 2591/46284] [0.18211476968282775, 0.5030031976492957, 0.25890156425546623, 0.055980468412410334]
binary class 0 Bhattacharyya 0.9997834665672504 N pairs for each error <=.001 by Markov bound 31899 threshold 6066.943992349048 actual model errors 9.886412396801823e-05 0.0001027411747221361
binary class 1 Bhattacharyya 0.999164071885215 N pairs for each error <=.001 by Markov bound 8261 threshold 4324.193613336705 actual model errors 0.00010336343538596953 9.812049007475464e-05
binary class 2 Bhattacharyya 0.9988506301174651 N pairs for each error <=.001 by Markov bound 6007 threshold 1430.1632470210698 actual model errors 9.559169960330442e-05 0.00010582626451001841
binary class 3 Bhattacharyya 0.9992623166266466 N pairs for each error <=.001 by Markov bound 9361 threshold 443.41310593014776 actual model errors 9.551754666411513e-05 0.00010470092949004058
all 4 categories Bhattacharyya 0.9978480170104655 N pairs 3207 bound 0.0009989098975007992
rigorous Hellinger upper 249462004252617/250000000000000 and 1000*upper^3207 <= D^3207: PASS

```
