#!/usr/bin/env python3
"""Gauge pole: fixed-Nt finite-volume spatial-link curvature changes sign.
2026-12-08, 13:22 UTC run. Conditional Q161 determinant; not physical pole.

PROVENANCE
Read AGENTS.md (a45bff80c17a9ffcfe344ffd61366806e726226d),
claude_team/STATE.md (dd68baf057d534da9f1b36a4f01bb2ca747f2c00),
and relevant leading docs/RESEARCH_STATE.md records
(91e1c96fdf5cc470174397d83fde377bc05685fd), newtons-cathedral.
Read manager runs/20261208T130815Z/REPORT.md and physical_observables
runs/20261208T125917Z/certificate.py; also previous gauge-pole and
spectral-normalization checkpoints. Seven Dec 8 base package reports
inspected, not every historical certificate rerun.
Original source paths:
research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py
(SHA256 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75);
research_archive/2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py
(moment=16896+4608 sqrt5);
research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py.
Full Q125 import timed out after 12 seconds; partial source log:
Ground state theorem: phi-centre gives 60, 30+30; robust 1<t<3: PASS
All five 190-cochain Hodge-Dirac Tr D²=720, Tr D⁴=3456: PASS
Full H64 source isometry and native 18/16 hidden energies: EXACT PASS
The complete mass spectrum was not re-executed. Its original exact
second moment and count 888 are source premises, not estimated masses.
No experimental input or rail mismatch used. No RH work.

THEOREM (conditional determinant only)
At fixed AP Nt=6, increasing periodic Ns from 2 to 4 reverses the
single spatial-link flat-background curvature sign for the original
Q161 determinant, simultaneously for every |k|<=1/200. On 6x4^3
spatial curvature >2909, time-link curvature >308. Previous worker
certified negative spatial curvature <-7527 on 6x2^3 for |k|<=.01.
Neither single-link test establishes full Hessian positivity, a vacuum,
confinement, nor a physical coupling. This eliminates that specific
small-volume negative sign as a volume-independent obstruction.
Spectral sibling already excluded /64 as a canonical finite Laurent
Grassmann determinant; this work does not propose an action divisor.

PROOF
h(p)=(3r+1-M)gamma5+sum_j(P_j exp(i p.d_j)+P_j* exp(-i p.d_j)),
P_j=gamma5 F_j, F_j=(gamma_(j+1)-rI)/2 for space, (gamma0-I)/16
for time. Clifford relations give h(p)^2=E(p)^2 I.
On 6x4^3, all phases are 12th roots. Replace sqrt(3)/2 by c/10^12,
c=866025403784, certified within 1/10^12 by exact squaring.
Each complex phase error <2/10^12. Since each ||P_j||<1,
||h-hhat||<=44/10^12. Both norms <10 by triangle inequality
(onsite <2, spatial pairs <=3(1+r), temporal pairs <=8/4).
Thus |Tr(h^2-hhat^2)/4| <=20*44/10^12. Exact rational minimum
of Tr(hhat^2)/4 certifies E>4/5. For each rounded inverse Rhat,
||I-hhat Rhat|| <=4 max_ij(|Re|+|Im|), exact integer residual.
||Rhat|| <=(1+res)/(gap-eh)<2; error vs h^-1 <=(res+2eh)/gap.
Fourier transform on two endpoints gives G with block error
<= inverse error+4/10^12, local norm error <= twice that.
For J=[0,iP;-iP*,0], W=[0,-P;-P*,0],
f(m)=Re Tr(G_m J G_m J-G_m W) from -log|det(h+i sqrt(m)I)|.
At zero mass rounding error <= localerr*(2/gap+localerr)*||J||F^2
+localerr*||W||1. For spatial J norm squared=2(1+r^2), W trace norm=4;
time 1/16, 1/2. Write G_m=R_m-i I_m: ||R_m-R_0||<=m/gap^3,
||R_m||<=1/gap, ||I_m||<=sqrt(m)/gap^2. Expanding the real trace
yields |f(m)-f(0)|<=m(3||J||F^2/gap^4+||W||1/gap^3).
Full Q161 sum of 888 squared masses=4 k^2 (16896+4608 sqrt5),
charge-squared sum=16. Bound |k|<=1/200 with sqrt5<9/4.
Therefore full lower bound =
16[888(fhat-rounderr)-sum_m_upper*(3||J||F^2/gap^4+||W||1/gap^3)].
All final comparisons exact rational, numerical inverse only proposes
entries. Independent numeric volume scan follows the exact test.

REPRODUCE
OPENBLAS_NUM_THREADS=1 python certificate.py REPO_ROOT
(or use extracted native source tree as REPO_ROOT).
With no argument, run the exact standalone certificate only.
Dependencies NumPy, SymPy. No independent CI or review yet.
Captured exact arithmetic run output:
minimum rational momentum Ehat^2 0.6816043197572164 residual upper 7.522591082051888e-10 local inverse error upper 2.108647770512972e-09
link 0 massless unit curvature 0.27942510015537714 rounding bound 2.0310347339048766e-08 full lower bound 2909.5109041481624
link 3 massless unit curvature 0.026132960202396728 rounding bound 1.3838000996770376e-09 full lower bound 308.72832889462086
exact rational residual and all-mass lower bounds passed

Captured independent numeric scan, each row Nt Ns then
[spatial curvature, time curvature] over masses [0,.01,.1,.36]:
6 2 [[-0.8425057338, -0.8408346148, -0.8215848073, -0.7496023269], [0.061518383, 0.060531128, 0.0527689312, 0.037849137]]
6 4 [[0.2794251001, 0.2769540646, 0.2564863684, 0.2106456082], [0.0261329602, 0.025889213, 0.0238809301, 0.0194516297]]
8 6 [[0.3322199125, 0.3294915663, 0.306623522, 0.2538863249], [0.0230853825, 0.0229019908, 0.0213652163, 0.0178170176]]
12 8 [[0.3374171309, 0.334646366, 0.311392229, 0.25762972], [0.0227284607, 0.0225539435, 0.0210848231, 0.0176539088]]
16 12 [[0.338190363, 0.3354086969, 0.3120599175, 0.2580798251], [0.0226826383, 0.0225095564, 0.0210510308, 0.017636793]]
20 16 [[0.3382152292, 0.3354327497, 0.3120778337, 0.258087961], [0.0226823814, 0.022509308, 0.0210508449, 0.0176367058]]
24 20 [[0.3382164382, 0.3354338943, 0.3120785452, 0.2580881696], [0.0226823984, 0.0225093238, 0.0210508535, 0.0176367075]]
all assertions passed

The 56 numerical mass-volume-link checks are controls, not selected
physical masses; not a continuum limit proof. Exact and numerical
sections were executed separately in the sandbox, combined here
for reproduction. No physical gate closed. Next: bound full transverse
finite-momentum Hessian on large volumes, then compact gauge-fixed
ensemble with derived admissibility/bare measure and actual conserved
Wilson-current correlators. Do not infer a photon pole from individual
coordinate curvatures.
"""
import numpy as np
import sympy as s
from fractions import Fraction as Q
from itertools import product
L=10**15; rn=355508034923519; mn=790940592107124; den=16*L
I=s.eye(2); sx=s.Matrix([[0,1],[1,0]]); sy=s.Matrix([[0,-s.I],[s.I,0]]); sz=s.diag(1,-1)
g=[s.kronecker_product(sx,I)]+[s.kronecker_product(sy,a) for a in [sx,sy,sz]]; g5=s.kronecker_product(sz,I); I4=s.eye(4)
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product([0,-1],repeat=3)])
P=[g5*(g[a+1]*L-rn*I4)*8 if a<3 else g5*(g[0]-I4)*L for a in range(11)]
def ints(m): return tuple(np.array([[int(f(m[i,j])) for j in range(m.cols)] for i in range(m.rows)],dtype=object) for f in (s.re,s.im))
Ps=[ints(x) for x in P]; onsite=ints(16*(3*rn+L-mn)*g5)
Z=10**12; c=866025403784; R=10**10
assert Q(c-1,Z)**2<Q(3,4)<Q(c+1,Z)**2
phase=[(Z,0),(c,Z//2),(Z//2,c),(0,Z),(-Z//2,c),(-c,Z//2),(-Z,0),(-c,-Z//2),(-Z//2,-c),(0,-Z),(Z//2,-c),(c,-Z//2)]
eh=Q(44,Z); Hden=den*Z; sums={a:[np.zeros((4,4),object) for _ in range(6)] for a in [0,3]}
res=Q(0); emin=None
for p in np.ndindex(6,4,4,4):
    ix=(D@ (np.array(p)*[2,3,3,3]+[1,0,0,0]))%12
    hr=onsite[0]*Z; hi=onsite[1]*Z
    for (pr,pi),i in zip(Ps,ix):
        x,y=phase[i]; ar=pr*x-pi*y; ai=pr*y+pi*x; hr=hr+ar+ar.T; hi=hi+ai-ai.T
    ehat=Q(sum((hr*hr+hi*hi).flat),4*Hden**2); emin=ehat if emin is None else min(emin,ehat)
    h=hr.astype(float)/Hden+1j*hi.astype(float)/Hden; u=np.linalg.inv(h)
    ar=np.rint(u.real*R).astype(np.int64).astype(object); ai=np.rint(u.imag*R).astype(np.int64).astype(object)
    er=hr@ar-hi@ai-Hden*R*np.eye(4,dtype=int).astype(object); ei=hr@ai+hi@ar
    residual=Q(4*max((abs(er)+abs(ei)).flat),Hden*R); res=max(res,residual)
    for a,t in sums.items():
        x,y=phase[ix[a]]
        for j,b in enumerate([ar*Z,ai*Z,ar*x+ai*y,ai*x-ar*y,ar*x-ai*y,ai*x+ar*y]): t[j]+=b
gap=Q(4,5); assert emin-20*eh>gap**2
assert (1+res)/(gap-eh)<2
err=(res+2*eh)/gap
localerr=2*(err+Q(4,Z)); assert localerr<Q(1,10**7)
summ=4*Q(1,40000)*(16896+4608*Q(9,4))
print('minimum rational momentum Ehat^2',float(emin),'residual upper',float(res),'local inverse error upper',float(localerr))
for a,t in sums.items():
    def mat(j):return s.Matrix([[s.Rational(t[j][i,k],384*R*Z)+s.I*s.Rational(t[j+1][i,k],384*R*Z) for k in range(4)] for i in range(4)])
    G=s.BlockMatrix([[mat(0),mat(2)],[mat(4),mat(0)]]).as_explicit(); p=P[a]/den; z=s.zeros(4)
    J=s.BlockMatrix([[z,s.I*p],[-s.I*p.H,z]]).as_explicit(); W=s.BlockMatrix([[z,-p],[-p.H,z]]).as_explicit()
    f=s.re(s.trace(G*J*G*J-G*W)); f=Q(int(f.p),int(f.q))
    jf=2*(1+Q(rn,L)**2) if a<3 else Q(1,16); wn=Q(4) if a<3 else Q(1,2)
    assert s.trace(J.H*J)==s.Rational(jf.numerator,jf.denominator)
    rounderr=localerr*(2/gap+localerr)*jf+localerr*wn
    lower=16*888*(f-rounderr)-16*summ*(3*jf/gap**4+wn/gap**3)
    print('link',a,'massless unit curvature',float(f),'rounding bound',float(rounderr),'full lower bound',float(lower))
    assert lower> (2800 if a==0 else 300)
print('exact rational residual and all-mass lower bounds passed')

# Independently executed numerical volume scan; optional original source.
import sys, pathlib, ast, hashlib
if len(sys.argv)>1:
    source=next(pathlib.Path(sys.argv[1]).rglob('Newton_Cathedral_Full_v61.py'))
    raw=source.read_text(); tree=ast.parse(raw); gamma=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='gamma_matrices'); ns={'np':np}; exec(compile(ast.Module(body=[gamma],type_ignores=[]),str(source),'exec'),ns)
    gams,g5=ns['gamma_matrices'](); r=355508034923519/10**15; M=790940592107124/10**15
    D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product([0,-1],repeat=3)])
    I=np.eye(4); F=np.array([(gams[a+1]-r*I)/2 if a<3 else (gams[0]-I)/16 for a in range(11)]); B=np.array([(-gams[a+1]-r*I)/2 if a<3 else (-gams[0]-I)/16 for a in range(11)])
    print('v61 sha256',hashlib.sha256(raw.encode()).hexdigest())
    def calc(nt,n,ms):
        p=2*np.pi*(np.array(list(np.ndindex(nt,n,n,n)))+[.5,0,0,0])/np.array([nt,n,n,n]); z=np.exp(1j*p@D.T)
        h=g5@((3*r+1-M)*I+np.einsum('pj,jab->pab',z,F)+np.einsum('pj,jab->pab',z.conj(),B)); e=np.einsum('pab,pba->p',h,h).real/4
        assert np.min(e)>.25 and np.max(abs(h@h-e[:,None,None]*I))<1e-12
        rows=[]
        for a in [0,3]:
            P=g5@F[a]; J=np.zeros((8,8),complex); W=J.copy(); J[:4,4:]=1j*P; J[4:,:4]=-1j*P.conj().T; W[:4,4:]=-P; W[4:,:4]=-P.conj().T
            fs=[]
            for m in ms:
                g=(h-1j*np.sqrt(m)*I)/(e[:,None,None]+m); g0=g.mean(axis=0); gp=(g*z[:,a].conj()[:,None,None]).mean(axis=0); gm=(g*z[:,a][:,None,None]).mean(axis=0); G=np.block([[g0,gp],[gm,g0]])
                fs.append(np.trace(G@J@G@J-G@W).real)
            rows.append(fs)
        return np.array(rows)
    for nt,n in [(6,2),(6,4),(8,6),(12,8),(16,12),(20,16),(24,20)]:
        a=calc(nt,n,[0,.01,.1,.36]); print(nt,n, np.round(a,10).tolist(),flush=True)
        if n==2: assert abs(a[0,0]+.8425057338)<1e-8
        if n>=6: assert min(a.ravel())>0
    print('all assertions passed')
