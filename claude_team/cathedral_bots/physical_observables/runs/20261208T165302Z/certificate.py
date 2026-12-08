#!/usr/bin/env python3
"""
Manager candidate: conditional coherent vacuum alignment from native P3 exchange.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py (Python 3, numpy, scipy).
Local certificate executed 2026-12-08; no independent review or CI yet.

Construction: restrict the NOV7 Schur action to its P3 term and introduce
the Q124 contact energy E(s) at each of 24 clock sites, allowing a free
charge-one phase beta_j of the contact portal (h_j=e^(2i beta_j)P3(C Pl s_j)^2).
This is a new hybrid restricted model, NOT the entire native action.
No Delta, target value, or measured number enters. Native r=pi/e,
theta=2pi/phi^2, A3=18I+r^2 L24(charge 2).
S=sum E(s_j)+1/4 ||h||^2-1/2 <h,A3^-1 h>.
By the spectral bound A3^-1 <= I/lambda_min, S >= sum
[E(s_j)+(1/4-1/(2 lambda_min))||h(s_j)||^2].
All 444 allowed contacts enumerated: same 60 minima at flat and golden
clock; positive cost gap to all other histories. Lowest eigenspace is
one-dimensional in clock coordinates, its Fourier eigenvector has
constant modulus. Taking any ground contact and its charge-two source
phase from that eigenvector attains the global lower bound. Every
minimizer must have ground contacts and a single common projective h3
line. Numerical classification: 30 signed h3 vectors, 15 lines, four
ground contacts per line, all with identical full Y in a given line.
Thus the full generation source is fixed within each ground sector,
up to its overall charge phase, without selecting a preferred word.
A5 acts covariantly by incidence and portal equivariance, so rotated
solutions have exactly equal action; the global spin flip leaves f
unchanged. Projective Y-class equality checked numerically rather than
certified in exact arithmetic. Each local Gram has 3 rank-one residues;
mass-slot ratios remain the previously archived Q161 ratios. A5 averaging
is not used. Finite model does not demonstrate thermodynamic spontaneous
symmetry breaking, quantum vacuum selection, or physical pole masses.
No claim that the free portal phases minimize the omitted charge-one
kinetic energy. Need to reinsert that kinetic term and P5 dynamics with
a derived relative amplitude, then check collective minimizers.

Independent repair candidate: on a connected ring add the neutral source
kinetic energy r^2/2 sum ||Y(s_j)-Y(s_{j+1})||_F^2 to local contact
energy. This is a declared new extension, coefficient inherited from
the NOV7 kinetic metric but not uniquely forced. Nonnegative sum proves
uniform Y class among all ground minima; finite positive defect energy.
Gauge-neutral generation frames assumed. Rank-one residues and relational
overlap |u_i^T v_j|^2 are diagnostics; same orientation with common
real Y still has identity mixing between species. No independent
species-selective vertex derived. Alternative conditional graded
dispersion at archived nonflat Astar uses original v61 Wilson r,M,
charges 0,1/3,2/3,1 and common unit Y insertion; gives charge-dependent
finite grid squared gaps. Those are Euclidean spectral minima, not
physical rest masses; charge shifts may change sampling, and q=1/3 and
1 are equal on both grids. Unit insertion is a hypothesis/control, not
a derived normalization; next repair: solve charge-specific source
self-energy with full nonflat fluctuations and gauge-covariant chiral
contractions, before identifying any physical pole. EM and hidden
prerequisites remain open.

Provenance: Q101 MOVING_ARF_DERIVATION.py SHA256
cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831,
Q124 Q124_NATIVE_CHARGED_BARRIER.py SHA256
8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298;
independent fast reconstruction of their specified geometry/contact
operators (not execution of complete source scripts: original import
timed out). NOV7 action SHA256
5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd.
STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE.md
91e1c96fdf5cc470174397d83fde377bc05685fd (relevant opening), AGENTS.md
a45bff80c17a9ffcfe344ffd61366806e726226d. Seven requested archives
materialized and reports inspected; private search no hits, prior
mounted checkpoints inspected. Previous orbit theorem commit
cd573a05709c706ab68f54ea9ddb489e373462f6; sibling reports
5922e121041bc58682c3acbccd99f1239a687121,
d90abafd04daf10235fcdd4af3254bdae20ff15d,
077de788c2905aab1a7fa64e9d7476ff4f58ff4b read. Historical retrieval
incomplete. No alteration of original files or promotion.

Executed output (selected exact captured lines, full output private):
ground 60
ground distinct 30 5 15
projective h3 line = Y class PASS
clock 0.0 lambda_min 18.000000000000004 spectral_gap 0.09102613657772807 ground_energy -265.1979295866566 local_cost_gap 0.17336419723318386 defect_min_nonzero 0.010832753867248357
clock 2.399963229728653 lambda_min 18.01022872513786 spectral_gap 0.030230392817141905 ground_energy -265.1955063769765 local_cost_gap 0.17328875326577808 defect_min_nonzero 0.010782270332299504
neutral alignment single defect 1.9019317911469034 zero defect histories 4
rank-one eigenvalues [0.0791734 0.7768266 1.352    ] mass-slot ratios [0.31924756 0.75800784] max relational offdiagonal 1.0000000000000009 same-domain mixing identity to roundoff.
Wilson 12 0.0 E2min 0.6255870202427679 graded generation gaps [0.8395001  1.18423546 1.40626705]
Wilson 12 0.3333333333333333 E2min 0.20230117010208515 graded generation gaps [0.53054177 0.98950886 1.24671615]
Wilson 12 0.6666666666666666 E2min 0.04370583602851986 graded generation gaps [0.35054134 0.90583246 1.18139995]
Wilson 12 1.0 E2min 0.20230117010208445 graded generation gaps [0.53054177 0.98950886 1.24671615]
Wilson 24 0.0 E2min 0.6255870202427679 graded generation gaps [0.8395001  1.18423546 1.40626705]
Wilson 24 0.3333333333333333 E2min 0.02087851103662288 graded generation gaps [0.31630983 0.89314339 1.17169898]
Wilson 24 0.6666666666666666 E2min 0.04370583602851986 graded generation gaps [0.35054134 0.90583246 1.18139995]
Wilson 24 1.0 E2min 0.020878511036622895 graded generation gaps [0.31630983 0.89314339 1.17169898]
PASS
"""
import numpy as np
from itertools import product,combinations
from scipy.linalg import eigh
phi=(1+np.sqrt(5))/2
V=np.array([(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)])
edges=[(i,j) for i,j in combinations(range(12),2) if abs(np.sum((V[i]-V[j])**2)-4)<1e-10]; faces=[a for a in combinations(range(12),3) if all(x in edges for x in combinations(a,2))];C=np.array([[int(i in f) for i in range(12)] for f in faces]); A=np.array([[int(len(set(i)&set(j))==2) for j in faces] for i in faces]); Ph=np.eye(20)-C@np.linalg.solve(C.T@C,C.T); LL=3*np.eye(20)-A; P3=Ph@(5*np.eye(20)-LL)/2; P5=Ph@(LL-3*np.eye(20))/2
P=V@np.linalg.solve(V.T@V,V.T); K=np.array([[int(np.linalg.norm(v+w)<1e-10) for w in V] for v in V]); Pl=P+(np.eye(12)+K)/2-np.ones((12,12))/12; Pp=(np.eye(12)-K)/2-P; L=eigh(P)[1][:,-3:]; R=eigh(Pp)[1][:,-3:]
words=1-2*((np.arange(8192)[:,None]>>np.arange(13))&1); E=sum(words[:,i]*words[:,j] for i,j in edges)+phi*words[:,12]*words[:,:12].sum(1); masks=np.flatnonzero(E<=-10+1e-11); E=E[masks]; f=(words[masks,:12]@Pl.T@C.T)**2; h=f@P3; h5=f@P5; Y=np.einsum('vi,xv,vj->xij',L,f@C,R); g=np.flatnonzero(E<E.min()+1e-10)
print('E',np.unique(np.round(E,9),return_counts=True)); print('ground',len(g)); print('norms',np.unique(np.round((h*h).sum(1),10),return_counts=True)); print('ground distinct',len(np.unique(np.round(h[g],9),axis=0)),len(np.unique(np.round(h5[g],9),axis=0)),len(np.unique(np.round(Y[g].reshape(-1,9),9),axis=0)))
for z in (h,h5,f,Y.reshape(-1,9)):
 v=z[g]; D=np.sum((v[:,None]-v[None,:])**2,axis=2); print('dist',np.unique(np.round(D,9),return_counts=True)); print('min',D[D>1e-9].min())
for z in (h,h5):
 e=E+(1/4-1/36)*(z*z).sum(1);print('min corrected',len(np.flatnonzero(e<e.min()+1e-9)),e.min(),e[g[0]],np.unique(np.round(e,9)))
for i in g:
    ids=g[np.abs(np.abs(h[g]@h[i])-np.dot(h[i],h[i]))<1e-9]
    assert len(ids)==4
    assert np.max(abs(Y[ids]-Y[i]))<1e-10
print('projective h3 line = Y class PASS')
N=24; r=np.pi/np.e; theta=2*np.pi/phi**2; norms=np.sum(h*h,axis=1)
for angle in (0.,theta):
    shift=np.roll(np.eye(N),1,axis=0)*np.exp(2j*angle)
    A3=18*np.eye(N)+r*r*(2*np.eye(N)-shift-shift.conj().T)
    w,U=eigh(A3); inv=np.linalg.inv(A3); c=.25-.5/w[0]; costs=E+c*norms
    assert np.array_equal(np.flatnonzero(costs<costs.min()+1e-9),g)
    assert w[1]-w[0]>1e-5
    mode=U[:,0]*np.sqrt(N); assert np.max(abs(abs(mode)-1))<1e-10
    H=mode[:,None]*h[g[0]]
    energy=lambda H,inds:float(E[inds].sum()+.25*np.sum(abs(H)**2)-.5*np.vdot(H,inv@H).real)
    inds=np.full(N,g[0]); base=energy(H,inds); assert abs(base-N*costs.min())<1e-10
    defects=[]
    for i in range(len(E)):
        for sign in (1,-1):
            HH=H.copy(); HH[0]=mode[0]*sign*h[i]; ii=inds.copy();ii[0]=i
            defects.append(energy(HH,ii)-base)
    defects=np.array(defects); assert defects.min()>-1e-10
    print('clock',angle,'lambda_min',w[0],'spectral_gap',w[1]-w[0],'ground_energy',base,'local_cost_gap',min(costs[np.setdiff1d(np.arange(len(E)),g)])-costs.min(),'defect_min_nonzero',min(defects[defects>1e-9]))
# Independent neutral source-gradient extension on one native connected 24-ring.
Z=Y.reshape(-1,9); ref=g[0]; z=Z[ref]; d2=np.sum((Z-z)**2,axis=1)
neutral=E-E[ref]+r*r*d2
assert neutral.min()>-1e-10
print('neutral alignment single defect',min(neutral[neutral>1e-9]),'zero defect histories',sum(abs(neutral)<1e-9))
G=Y[g]@Y[g].transpose(0,2,1); w,U=eigh(G[0]); w2,U2=np.linalg.eigh(G)
assert np.max(abs(w2-w))<1e-10
res=np.einsum('xik,xjk->xkij',U2,U2)
assert np.max(abs(np.trace(res,axis1=2,axis2=3)-1))<1e-10
assert np.max(abs(res@res-res))<1e-10
mix=abs(U.T@U2)**2
print('rank-one eigenvalues',w,'mass-slot ratios',np.sqrt(w[:2]/w[1:]),'max relational offdiagonal',np.max(mix[:,~np.eye(3,dtype=bool)]),'same-domain mixing',abs(U.T@U)**2)
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)])
Astar=np.pi*np.array([.75,.75,.75,-.25,.5,.5,1.25,.5,1.25,1.25,2.])
rw=355508034923519/10**15; M=790940592107124/10**15
for n in (12,24):
    p=2*np.pi*np.array(list(product(range(n),repeat=4)))/n; pp=p@D.T
    gaps=[]
    for q in (0.,1/3,2/3,1.):
        a=pp+q*Astar; s=3*rw+1-M-rw*np.cos(a[:,:3]).sum(1)-np.cos(a[:,3:]).mean(1)
        ev=s*s+(np.sin(a[:,:3])**2).sum(1)+np.sin(a[:,3:]).mean(1)**2
        gaps.append(float(ev.min())); print('Wilson',n,q,'E2min',ev.min(),'graded generation gaps',np.sqrt(ev.min()+w))
    assert np.ptp(gaps)>1e-3
print('PASS')
