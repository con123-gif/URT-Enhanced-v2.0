"""
Native NOV7 two-body decay spectral support — energy exchange 2026-12-08T135100Z.
Conditional local computation and kinematic lemma; independent CI/review pending.

PROVENANCE
AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d; STATE.md
dd68baf057d534da9f1b36a4f01bb2ca747f2c00; RESEARCH_STATE.md
91e1c96fdf5cc470174397d83fde377bc05685fd (relevant opening).
All seven named Dec 8 packages recovered and relevant reports inspected.
OCT28 docs/CATHEDRAL_MULTIPLATONIC_INTERACTING_FIELD_ACTION_2026-10-28.md
blob 05b1a061552207185794f1603b7dab247694d765; NOV7
research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, checked by git hash-object.
Library title search returned no matches; previous energy_exchange checkpoints
115004Z and 125549Z recovered from attachments. Prior exact pointwise balance,
recycled unital lift and canonical swap obstruction are not duplicated.
Original-action Dec 8 package already gives OCT28 source Grams and driven
response. Sibling hidden_selector 134351Z (c0a28caa0872398ad05e50171ad4e1f0a3bf7397)
identifies OCT28 y18 decay and y16 pair annihilation; manager 130815Z
(a4635d77167cb03166332770515e7486fd5426cc) audits OCT28 scattering and NOV7
clock measure; source_interactions 131933Z (74a0242e1df2390118f80a76ae12ba68269018e6)
concerns a distinct charged Hopf kernel. OCT28 calculation below is an
independent check, not claimed novel. NOV7 full portal clock-resolved spectral
support is the new calculation within recovered records, not exhaustive history.

PROOF
Conditional canonical Lorentzian continuation in 3+1 dimensions with native
mass unit, weak coupling and free dispersion. OCT28 history masses sqrt18,4;
vertex squared masses 0,5-sqrt5,6,5+sqrt5. The actual per-polarization ordered
Gram G_s(i,j)=Tr(P_s[(C V_i C^T)*(C V_j C^T)])/4, * entrywise.
P3 nonzero pairs low/middle A=3/2+3sqrt5/5 and middle/high B=3/2-3sqrt5/5.
P5 low/high=1/2 and middle/middle=1. Constants vanish.
Only y18 -> low+middle is open. Distinct-particle tree width per k^2 in
native units = 4 A sqrt(-66+38sqrt5)/(16 pi 18^(3/2)). y16 has no
single-particle two-body decay, but sibling work shows pair annihilation.

NOV7: K=(D^2+Cbridge)|vertices (D^2 edge block is not the original action,
but this vertex block is correct), R=C Plinear. Source P_s(Rx)^2.
Use actual original source prefix, remove only unused Delta and eta
assignments and stop before entropy and relative-gain definitions. No
desired rail input. This is a stripped common unit-gain vertex test, not
a derivation of either coefficient. Assume external Lorentzian time,
24-clock as internal ring, not time itself. For vertex eigenvalues λ_i,
a_i(m)^2=λ_i+r²(2-2cos(θ-2πm/24)); M_s(k)^2=μ_s+r²(2-2cos(2θ-2πk/24)),
μ=(18,16), r=pi/e. Fourier orthogonality and charge conservation give
k=m+n mod24 and a vertex factor 1/sqrt24. For actual vertex eigenspace E_i,
H_i=R E_i R^T, G_s(i,j)=Tr(P_s(H_i*H_j))/4, independently checked by
contracting the quartet and vertex eigenvectors. Portal whitening can mix
degree-1 and degree-2 tetrahedral moments; do not assume parity blocks.

Define W_s(k)=sum_{m,i,j open} G_s(i,j) sqrt((M²-(a+b)²)(M²-(a-b)²))
 / (24 M³), b=a_j(k-m). Ordered enumeration counts both permutations.
This is a stripped two-body spectral phase-space weight, NOT an absolute
width for complex NOV7 fields. Only with a common Lorentzian normalization
and equal vertex coefficients would it be proportional to a decay rate.
Different couplings, occupations and Bose factors change actual rates.

At original theta both sectors are open at every clock index. The P5
history loses its OCT28 tree-level kinematic protection. The ratio W5/W3
is NOT a stationary odds or reverse/forward exchange ratio.

All-phase kinematic lemma: lowest source-active vertex λ=2 (numerical
dodecahedral fiveplet reconstruction) and lowest collective dipole λ<3
(Rayleigh bound (18-2sqrt5)/5 in diag(4,2,4,3-sqrt5,5-sqrt5)+5I-11^T).
P5 candidate pair (2,2), P3 pair (2,λdip). Their actual positive overlaps
are numerically verified here, not certified algebraically. At any θ,k
choose m,n with covariant angles δ/2±ε, δ=wrapped(2θ-2πk/24), |ε|≤π/24.
Concavity gives (a+b)^2 ≤ 2(λ_i+λ_j)+8r²(1-c cos ε), c=cos(δ/2)∈[0,1].
Hence M²-(a+b)^2 ≥8−4r²(1+c²−2c cos ε) ≥8−4r²>0 by convexity in c
and cos ε≥1/2. Openness holds for any phase given those masses and
nonzero overlaps; golden angle not necessary. 257 phase controls verify
the bound. No fitted parameters or target coupling.

NEXT GAP: prove exact NOV7 overlap and derive actual kinetic clock and
canonical normalization, inverse two-body creation, energy-conserving
reservoir with number-changing reactions. Vacuum escape drains both
species, not a nonzero attractor. Closed finite ring does not imply escape.
No stationary bias, physical gate closure, Q161 result, RH work, source
edits, laboratory validation or fresh CI. Independent review pending.

REPRODUCE: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/original/nov7.py
Python3 numpy scipy sympy mpmath git. Same executable arithmetic as
local certificate. Captured stdout:
OCT exact ordered source Grams (per quartet polarization): [Matrix([
[0,                 0,                 0,                 0],
[0,                 0, 3*sqrt(5)/5 + 3/2,                 0],
[0, 3*sqrt(5)/5 + 3/2,                 0, 3/2 - 3*sqrt(5)/5],
[0,                 0, 3/2 - 3*sqrt(5)/5,                 0]]), Matrix([
[0,   0, 0,   0],
[0,   0, 0, 1/2],
[0,   0, 1,   0],
[0, 1/2, 0,   0]])]
OCT 3 1 2 threshold margin 0.1306431932262933
OCT 3 2 3 threshold margin -0.8968431035197223
OCT open pairs: [(1, 2)]
OCT 5 1 3 threshold margin -0.3525017989656430
OCT 5 2 2 threshold margin -0.8989794855663562
OCT open pairs: []
OCT open Kallen polynomial -66 + 38*sqrt(5) unit-coefficient width / mass unit 0.01289706523297244
NOV7 active stiffnesses, full eigenspace multiplicity, projected trace:
2.000000000000 5 6.062527115918
2.380853305645 3 27.945693984520
4.000000000000 3 2.339557084371
6.000000000000 8 5.552409886572
6.302083262051 3 0.033373432167
7.407563051787 3 0.320047939099
8.437364425517 3 0.481372977739
9.000000000000 3 0.681425444613
NOV7 nonzero ordered branch Gram count 64 sum 5.683281572999745
NOV7 nonzero ordered branch Gram count 64 sum 1.000000000000001
NOV7 sector 3 open ordered channels min/max 126 192 threshold margin min/max 0.7071492117427995 1.4136103696584943 spectral weight min/max 0.1841804059330696 0.23102059689011675
weights: 0.194583944733,0.196773101074,0.199149253677,0.200495852349,0.213678960373,0.227859961695,0.23102059689,0.230714215041,0.225114353728,0.205048354807,0.199170840779,0.199297830406,0.197350342673,0.195256769247,0.194729723578,0.192479651403,0.190012667927,0.187578330758,0.189620139368,0.184180405933,0.1900197192,0.191830934948,0.190023640865,0.19237970463
NOV7 sector 5 open ordered channels min/max 78 118 threshold margin min/max 0.49548894335454463 1.1710427732862598 spectral weight min/max 0.013901022742787312 0.015461437476592503
weights: 0.015052587604,0.0148223042294,0.014213831497,0.0140779284789,0.0144672844335,0.0153886025492,0.0153327722645,0.0153219966371,0.0152044676222,0.0142876114956,0.0139010227428,0.0143366957313,0.0148019598891,0.0152468623774,0.0153418542415,0.0149691008823,0.0152742149356,0.0150941692171,0.0150492637253,0.0151732414943,0.0151557652598,0.015042740561,0.0154614374766,0.0151959563913
NOV7 paired spectral weight ratio P5/P3 range 0.06636971971719213 0.08238249567012584
ALL ASSERTIONS PASSED
Lowest-branch witness weights P3[0,1], P5[0,0]: 1.1233981159720872 0.1623988085557662
Uniform squared-mass kinematic lower bound: 2.6571771717810098
257-phase control, minimum of best allowed squared-mass gaps: 4.303967311255516
ALL EXTENDED ASSERTIONS PASSED
"""
import numpy as np
import sympy as s
from pathlib import Path
import subprocess, sys
from itertools import combinations, product

# Exact OCT28 reconstruction (native ico incidence and Laplacians).
phi=(1+s.sqrt(5))/2
v=[]
for a,b in product([-1,1],repeat=2):
    v.extend([(0,a,b*phi),(a,b*phi,0),(b*phi,0,a)])
v=list(map(s.Matrix,v))
E={e for e in combinations(range(12),2) if s.simplify((v[e[0]]-v[e[1]]).dot(v[e[0]]-v[e[1]]))==4}
F=[f for f in combinations(range(12),3) if all(e in E for e in combinations(f,2))]
assert (len(E),len(F))==(30,20)
C=s.Matrix(20,12,lambda i,j:int(j in F[i])); L=s.Matrix(12,12,lambda i,j:5 if i==j else -int(tuple(sorted((i,j))) in E))
Lf=s.Matrix(20,20,lambda i,j:3 if i==j else -int(len(set(F[i])&set(F[j]))==2)); I=s.eye(12); Ph=s.eye(20)-C*(C.T*C).inv()*C.T
Ps=[(5*s.eye(20)-Lf)*Ph/2,(Lf-3*s.eye(20))*Ph/2]
lam=[0,5-s.sqrt(5),s.Integer(6),5+s.sqrt(5)]
V=[]
for a in lam:
    p=I
    for b in lam:
        if a!=b:p=p*(L-b*I)/(a-b)
    V.append(p.applyfunc(s.simplify))
G=[(C*p*C.T).applyfunc(s.simplify) for p in V]
for P in Ps: assert P*P==P and s.trace(P)==4
M=[]
for P in Ps:
    Q=s.Matrix(4,4,lambda i,j:s.simplify(s.trace(P*G[i].multiply_elementwise(G[j]))/4))
    M.append(Q)
A=s.Rational(3,2)+3*s.sqrt(5)/5; B=s.Rational(3,2)-3*s.sqrt(5)/5
assert M[0]==s.Matrix([[0,0,0,0],[0,0,A,0],[0,A,0,B],[0,0,B,0]])
assert M[1]==s.Matrix([[0,0,0,0],[0,0,0,s.Rational(1,2)],[0,0,1,0],[0,s.Rational(1,2),0,0]])
print('OCT exact ordered source Grams (per quartet polarization):',M)
for sector,mu,Q in zip([3,5],[18,16],M):
    open_pairs=[]
    for i in range(4):
        for j in range(i,4):
            if Q[i,j]==0:continue
            d=s.sqrt(mu)-s.sqrt(lam[i])-s.sqrt(lam[j]); print('OCT',sector,i,j,'threshold margin',s.N(d,16));
            if d>0:open_pairs.append((i,j))
    assert open_pairs==([(1,2)] if sector==3 else [])
    print('OCT open pairs:',open_pairs)
K=s.simplify((18-lam[1]-lam[2])**2-4*lam[1]*lam[2]); width=s.simplify(4*A*s.sqrt(K)/(16*s.pi*18**s.Rational(3,2)))
assert K>0
print('OCT open Kallen polynomial',K,'unit-coefficient width / mass unit',s.N(width,16))

p=Path(sys.argv[1]); raw=p.read_text(); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
prefix=raw.split('# For any 50-component complex vertex scalar')[0]
prefix='\n'.join(line for line in prefix.splitlines() if not line.startswith(('Delta=','eta=')))
ns={};exec(compile(prefix,str(p),'exec'),ns)
assert 'Delta' not in ns
D=ns['D']; Kfull=D@D+ns['Cbridge']; idx=[]
for g in ns['geom'].values():idx.extend(range(g['offset'],g['offset']+g['V']))
Kv=Kfull[np.ix_(idx,idx)]; Cn=ns['C']; R=Cn@ns['Plinear']; assert len(idx)==50
w,U=np.linalg.eigh(Kv); groups=[]
for i,a in enumerate(w):
    if not groups or abs(a-w[groups[-1][0]])>1e-8:groups.append([i])
    else:groups[-1].append(i)
branches=[]
for g in groups:
    Z=R@U[:,g]; H=Z@Z.T
    if np.trace(H)>1e-10: branches.append((float(w[g[0]]),len(g),H))
assert np.linalg.norm(sum((h for _,_,h in branches),np.zeros((20,20)))-R@R.T)<1e-10
print('NOV7 active stiffnesses, full eigenspace multiplicity, projected trace:')
for a,d,h in branches: print(f'{a:.12f} {d} {np.trace(h):.12f}')
Pns=[ns['P3'],ns['P5']]; Gs=[]
for P in Pns:
    G=np.array([[np.trace(P@(H*J))/4 for _,_,J in branches] for _,_,H in branches]); assert G.min()>-1e-11
    G[abs(G)<1e-12]=0; Gs.append(G)
    ew,ev=np.linalg.eigh(P); hv=ev[:,ew>.5]; T=np.einsum('fa,fi,fj->aij',hv,R@U,R@U)
    assert np.linalg.norm(T-T.swapaxes(1,2))<1e-10
    active=[g for g in groups if np.trace((R@U[:,g])@(R@U[:,g]).T)>1e-10]
    for i,g in enumerate(active):
        for j,h in enumerate(active):assert abs(np.linalg.norm(T[:,g][:,:,h])**2/4-G[i,j])<1e-10
    print('NOV7 nonzero ordered branch Gram count',np.count_nonzero(G),'sum',G.sum())
N=ns['N']; r=ns['r']; theta=ns['theta']; l=np.array([a for a,_,_ in branches]); n=np.arange(N)
shift1=r*r*(2-2*np.cos(theta-2*np.pi*n/N)); shift2=r*r*(2-2*np.cos(2*theta-2*np.pi*n/N))
L24=2*np.eye(N,dtype=complex)
for j in n:L24[(j+1)%N,j]-=np.exp(1j*theta);L24[j,(j+1)%N]-=np.exp(-1j*theta)
F24=np.exp(2j*np.pi*np.outer(n,n)/N)/np.sqrt(N)
assert np.linalg.norm(r*r*L24@F24-F24*shift1)<1e-11
rates=[]
for sector,mu,G in zip([3,5],[18,16],Gs):
    W=[]; counts=[]; margins=[]
    for k in n:
        mass=np.sqrt(mu+shift2[k]); tot=0.; count=0; best=-np.inf
        for m in n:
            j=(k-m)%N
            a=np.sqrt(l+shift1[m])[:,None]; b=np.sqrt(l+shift1[j])[None,:]
            d=mass-a-b; support=G>0; best=max(best,d[support].max())
            ok=(d>0)&support; count+=int(ok.sum())
            rad=(mass**2-(a+b)**2)*(mass**2-(a-b)**2)
            tot+=np.sum(G[ok]*np.sqrt(rad[ok]))/(N*mass**3)
        W.append(tot); counts.append(count); margins.append(best)
    rates.append(np.array(W))
    print('NOV7 sector',sector,'open ordered channels min/max',min(counts),max(counts),'threshold margin min/max',min(margins),max(margins),'spectral weight min/max',min(W),max(W)); print('weights:',','.join(f'{x:.12g}' for x in W))
    assert np.all(np.array(W)>0)
ratio=rates[1]/rates[0];print('NOV7 paired spectral weight ratio P5/P3 range',ratio.min(),ratio.max());print('ALL ASSERTIONS PASSED')
assert abs(l[0]-2)<1e-10 and l[1]<3
print('Lowest-branch witness weights P3[0,1], P5[0,0]:',Gs[0][0,1],Gs[1][0,0])
assert Gs[0][0,1]>1e-3 and Gs[1][0,0]>1e-3
print('Uniform squared-mass kinematic lower bound:',8-4*r*r)
assert 8-4*r*r>0
min_gap=float('inf')
for phase in np.linspace(0,2*np.pi,257):
    sh1=r*r*(2-2*np.cos(phase-2*np.pi*n/N));sh2=r*r*(2-2*np.cos(2*phase-2*np.pi*n/N))
    for k in n:
        for a,b,mu in [(l[0],l[1],18),(l[0],l[0],16)]:
            gap=max(mu+sh2[k]-(np.sqrt(a+sh1[m])+np.sqrt(b+sh1[(k-m)%N]))**2 for m in n)
            assert gap>8-4*r*r-1e-10
            min_gap=min(min_gap,gap)
print('257-phase control, minimum of best allowed squared-mass gaps:',min_gap)
print('ALL EXTENDED ASSERTIONS PASSED')
