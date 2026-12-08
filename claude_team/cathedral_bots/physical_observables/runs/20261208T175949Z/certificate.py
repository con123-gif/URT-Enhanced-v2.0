"""
Joint native charge-one/charge-two alignment and variational lift.
20261208T175949Z. Conditional constructive model, not physical identification.
Manager replay requested. No RH work or gate closure.

Run: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/cathedral_constructed_joint_dynamics_2026_11_07.py
Python 3, numpy, scipy, git, native source dependencies.
Original NOV7 Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348,
research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py.
Geometry prefix executes with Delta and eta assignments removed. Q101/Q124 contact
enumeration reconstructed from native incidence; complete original Q101/Q124 scripts
not rerun here. Unknown hidden gain g=0,1 controls only, no target or measured input.
Omit the explicitly Delta-dependent entropy term. The Q101 discrete contact chart
and optional contact energy are hybrid premises, not derived from NOV7.

Prior 165302Z included only P3 Schur term. Restore actual vertex stiffness
K=(D²+Cbridge)|vertices, charge-one clock and both hidden Schur blocks.
L_q=2I-e^(iq theta)S-e^(-iq theta)S^T. At flat and native golden holonomy
the minimizing Fourier modes satisfy m2=2m1 mod 24 (0,0 and 9,18).
For each contact s, X=Iico^T s, v=Eglobal X, h_i=P_i(C Plinear v)^2.
For arbitrary histories and charge-one phases, spectral lower bounds give the
site cost optional E(s)+v^T K v/2+r² lambda1 ||v||²/2+
sum_i g_i² [1/4-1/(2(E_i+r² lambda2))]||h_i||².
Here E_i=18,16, g_3=1,g_5=g. Taking one minimizing contact at every
site and phase exp(2pi i m1 j/24) attains every bound simultaneously.
Thus global restricted minimum equals 24 times lowest site cost; numerical
finite classification of minima, not exact algebraic enumeration of degeneracies.
Eight cases, 7104 single defects and 512 random controls: all select 24 barrier
words, six Y classes, rank-one squared generation slot 3.7699689438.
Full-rank ground contacts are not selected by this combined hybrid.

Repair: at fixed X optimize all 50 vertex amplitudes. Let Q=Eglobal^T,
B=K+r² lambda1 I. Q annihilates ker B. W=B^+ Q^T (Q B^+ Q^T)^(-1)
is the exact constrained energy minimizer, with effective metric
(Q B^+ Q^T)^(-1). KKT and portal identity checked. Same sitewise bound
and coherent Fourier solution prove restricted minimum after relaxation.
Golden full allowed domain: -195.76518756070666, 24 minimizers, rank one.
Ground-only manifold: -140.08238270096584, 24 numerical minimizers, 12
Y classes; three rank-one residues, source squares .0791733955,.7768266045,1.352.
The latter is an independently defined contact-sector restriction, not derived
selection: unrestricted hybrid has a lower rank-one minimum. Fixed frames of all
five solids need not admit full A5 on the chart; no exact orbit degeneracy claim.
No spontaneous symmetry breaking in thermodynamic limit, physical pole masses,
species-specific interaction, hidden gain or charge normalization derived.
Next: derive fixed conserved occupation sector from native charge-one dynamics,
rather than scaling contact energy. Apply relaxed metric at fixed occupation and
test full-rank Y; in parallel use actual Q96 generators and connected current
fluctuations with sibling continuum slab propagator to derive species self-energy.
Do not choose a history or coupling to fit observations.

Provenance: STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00,
leading RESEARCH_STATE 91e1c96fdf5cc470174397d83fde377bc05685fd,
AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d. All seven specified Dec8
archives materialized and principal report openings inspected. Previous local
115154Z and 125917Z backups and published c99c30779d37b874f1534411c1b5a37aa08ab56e,
0c595c10863e0a144aaee2697200077bca11f01b, cd573a05709c706ab68f54ea9ddb489e373462f6
read. Sibling reports de5a39cb2cc5075566de44a078b35567848151b9,
d5fb30a4a59518daabd6b180929aea05127add92,a728e3d803cc2f398e0c5dceb013e7a243eddab0
read for coordination. Private title search empty; historical retrieval incomplete.
Two local executions yielded byte-identical stdout. No independent manager replay
or CI review yet. Original archives and source files unchanged.

EXACT CAPTURED OUTPUT:
native source blob, allowed 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 444
local E, geom, norm, h3,h5 classes [[-12.47213596   6.05805091   3.0889579    6.4          2.13333333]
 [-12.47213596   6.25222795   3.0889579    6.4          2.13333333]
 [-12.47213596   6.31840767   3.0889579    6.4          2.13333333]
 [-11.23606798   5.11837444   3.0889579    9.26216701   0.        ]
 [-11.23606798   5.19033528   3.0889579    9.26216701   0.        ]
 [-11.23606798   5.30677036   3.0889579    9.26216701   0.        ]
 [-11.23606798   5.42320544   3.0889579    9.26216701   0.        ]
 [-11.23606798   5.49516627   3.0889579    9.26216701   0.        ]
 [-11.23606798  12.33664611   5.98338509   1.61783299   7.46666667]
 [-11.23606798  12.41438806   5.98338509   1.61783299   7.46666667]
 [-11.23606798  12.48056779   5.98338509   1.61783299   7.46666667]
 [-11.23606798  12.53082314   5.98338509   1.61783299   7.46666667]
 [-11.23606798  12.53660426   5.98338509   1.61783299   7.46666667]
 [-10.           1.88764227   1.52786405   0.           0.        ]
 [-10.           8.7566087    4.42229124   6.4          2.13333333]
 [-10.           8.99525998   4.42229124   6.4          2.13333333]
 [-10.           9.11169506   4.42229124   6.4          2.13333333]
 [-10.           9.22234903   4.42229124   6.4          2.13333333]]
angle 0.0 modes [0, 0] contact True gain 0.0 minimum -194.6965854515537 count 24 onsite gap 3.1204949096473005 one-site gap 2.2562272558594145 zero defects 4 mass-square slots [[-0.0, 0.0, 3.7699689438]]
selected original contact energies [-10.0] source Y classes 6
angle 0.0 modes [0, 0] contact True gain 1.0 minimum -194.6965854515537 count 24 onsite gap 3.5871615763139655 one-site gap 2.2562272558594145 zero defects 4 mass-square slots [[-0.0, 0.0, 3.7699689438]]
selected original contact energies [-10.0] source Y classes 6
angle 0.0 modes [0, 0] contact False gain 0.0 minimum 45.30341454844631 count 24 onsite gap 5.288991501567351 one-site gap 2.2562272558594074 zero defects 4 mass-square slots [[-0.0, 0.0, 3.7699689438]]
selected original contact energies [-10.0] source Y classes 6
angle 0.0 modes [0, 0] contact False gain 1.0 minimum 45.30341454844631 count 24 onsite gap 5.288991501567351 one-site gap 2.2562272558594074 zero defects 4 mass-square slots [[-0.0, 0.0, 3.7699689438]]
selected original contact energies [-10.0] source Y classes 6
angle 2.399963229728653 modes [9, 18] contact True gain 0.0 minimum -194.6496786861942 count 24 onsite gap 3.122592832956239 one-site gap 2.2540664706785947 zero defects 4 mass-square slots [[-0.0, 0.0, 3.7699689438]]
selected original contact energies [-10.0] source Y classes 6
angle 2.399963229728653 modes [9, 18] contact True gain 1.0 minimum -194.6496786861942 count 24 onsite gap 3.5893020920818195 one-site gap 2.2540664706785947 zero defects 4 mass-square slots [[-0.0, 0.0, 3.7699689438]]
selected original contact energies [-10.0] source Y classes 6
angle 2.399963229728653 modes [9, 18] contact False gain 0.0 minimum 45.350321313805814 count 24 onsite gap 5.291134578722695 one-site gap 2.2540664706785876 zero defects 4 mass-square slots [[-0.0, 0.0, 3.7699689438]]
selected original contact energies [-10.0] source Y classes 6
angle 2.399963229728653 modes [9, 18] contact False gain 1.0 minimum 45.350321313805814 count 24 onsite gap 5.291134578722695 one-site gap 2.2540664706785876 zero defects 4 mass-square slots [[-0.0, 0.0, 3.7699689438]]
selected original contact energies [-10.0] source Y classes 6
ALL ASSERTIONS PASSED
relaxed lift angle 0.0 domain size 444 min -195.81248688690798 minimizers 24 Y classes 6 source squares [[-0.0, 0.0, 3.7699689438]] lift energy reduction range [0.04649589313975899, 2.99908187742005]
relaxed lift angle 0.0 domain size 60 min -140.20093203563428 minimizers 24 Y classes 12 source squares [[0.0791733955, 0.7768266045, 1.352]] lift energy reduction range [0.04649589313975899, 2.99908187742005]
ground-only residue ranks [0.9999999999999996, 0.9999999999999994, 0.9999999999999999] mass-slot ratios [0.31924756254045605, 0.7580078435576671] projector residual 4.440892098500626e-16
relaxed lift angle 2.399963229728653 domain size 444 min -195.76518756070666 minimizers 24 Y classes 6 source squares [[-0.0, 0.0, 3.7699689438]] lift energy reduction range [0.046479536438008395, 2.9971365484364867]
relaxed lift angle 2.399963229728653 domain size 60 min -140.08238270096584 minimizers 24 Y classes 12 source squares [[0.0791733955, 0.7768266045, 1.352]] lift energy reduction range [0.046479536438008395, 2.9971365484364867]
ground-only residue ranks [0.9999999999999996, 0.9999999999999994, 0.9999999999999999] mass-slot ratios [0.31924756254045605, 0.7580078435576671] projector residual 4.440892098500626e-16
RELAXED LIFT ASSERTIONS PASSED
"""
import sys,subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from itertools import combinations
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
src=p.read_text().split('# For any 50-component complex vertex scalar')[0]
d={}; exec('\n'.join(l for l in src.splitlines() if not l.startswith(('Delta=','eta='))),d)
N=d['N'];r=d['r'];theta=d['theta']; V=d['points']; C=d['C']; P3=d['P3'];P5=d['P5'];I=d['Iico'];U=d['Eglobal'];phi=d['phi'];
# Actual centered Q101 contact energy and 444 Q124 allowed histories.
edges=[(i,j) for i,j in combinations(range(12),2) if abs(np.sum((V[i]-V[j])**2)-4)<1e-10]
s=1-2*((np.arange(8192)[:,None]>>np.arange(13))&1); E=sum(s[:,i]*s[:,j] for i,j in edges)+phi*s[:,12]*s[:,:12].sum(1); keep=E<=-10+1e-10; E=E[keep];s=s[keep,:12];assert len(E)==444
# Minimal norm whole-five lift from Q101; cochain edges and faces zero.
v=s@I@U.T; idx=[i for g in d['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(d['D']@d['D']+d['Cbridge'])[np.ix_(idx,idx)]; f=(v@d['Plinear'].T@C.T)**2; H=[f@P3,f@P5]; n=np.sum(v*v,1); h=np.array([np.sum(x*x,1) for x in H]); geom=.5*np.einsum('xi,ij,xj->x',v,K,v)
P=V@np.linalg.solve(V.T@V,V.T); Kopp=np.array([[int(np.linalg.norm(a+b)<1e-9) for b in V] for a in V]); R=(np.eye(12)-Kopp)/2-P; L=eigh(P)[1][:,-3:]; R=eigh(R)[1][:,-3:];Y=np.einsum('vi,xv,vj->xij',L,f@C,R)
print('native source blob, allowed', '7f21bb5e0dc44ab0ba6a7b84106e344f8c092348',len(s)); print('local E, geom, norm, h3,h5 classes',np.unique(np.round(np.c_[E,geom,n,h.T],9),axis=0))
# Fourier eigenvalue convention: L_q = 2I-e^(iq theta) shift-adjoint pair.
shift=np.roll(np.eye(N),1,axis=0); clock=lambda q,a:2*np.eye(N)-np.exp(1j*q*a)*shift-np.exp(-1j*q*a)*shift.T
for a in [0.,theta]:
    freq=2*np.pi*np.arange(N)/N; modes=[int(np.argmin(2-2*np.cos(q*a-freq))) for q in (1,2)]; l=[float((2-2*np.cos(q*a-freq)).min()) for q in (1,2)]; assert modes[1]==2*modes[0]%N
    A=[b*np.eye(N)+r*r*clock(2,a) for b in (18,16)]; inv=[np.linalg.inv(x) for x in A]; c=np.array([.25-.5/(b+r*r*l[1]) for b in (18,16)]); assert min(c)>0
    for contact in [True,False]:
        for gain in [0.,1.]:
            weights=np.array([1.,gain*gain]); costs=contact*E+geom+.5*r*r*l[0]*n+(c*weights)@h; opt=np.flatnonzero(costs<costs.min()+1e-9); other=np.flatnonzero(costs>costs.min()+1e-9); j=opt[0]
            # Joint sharp spectral lower bound attained by a single contact and charge-one Fourier mode.
            phase=np.exp(1j*freq[modes[0]]*np.arange(N));
            def value(ids,ph):
                W=ph[:,None]*v[ids]; e=float(np.sum(contact*E[ids]+geom[ids]))+.5*r*r*np.vdot(W,clock(1,a)@W).real
                for k in range(2):
                    Z=ph[:,None]**2*H[k][ids];e+=weights[k]*(.25*np.vdot(Z,Z).real-.5*np.vdot(Z,inv[k]@Z).real)
                return e
            ids=np.full(N,j); base=value(ids,phase); assert abs(base-N*costs.min())<1e-9
            # Nonconstant candidates and isolated substitution defects, no fitted constants.
            defect=[]; rng=np.random.default_rng(20261208)
            for k in range(len(E)):
                for sign in (1,-1):
                    ii=ids.copy();ii[0]=k;ph=phase.copy();ph[0]*=sign; defect.append(value(ii,ph)-base)
            for k in range(64):
                ii=rng.integers(len(E),size=N); ph=np.exp(2j*np.pi*rng.random(N)); assert value(ii,ph)>=base-1e-8
            defect=np.array(defect);assert defect.min()>-1e-8
            vals=np.linalg.eigvalsh(Y[opt]@Y[opt].transpose(0,2,1)); uniq=np.unique(np.round(vals,10),axis=0)
            print('angle',a,'modes',modes,'contact',contact,'gain',gain,'minimum',base,'count',len(opt),'onsite gap',float(costs[other].min()-costs.min()),'one-site gap',float(defect[defect>1e-8].min()),'zero defects',sum(abs(defect)<1e-8),'mass-square slots',uniq.tolist())
            print('selected original contact energies',np.unique(np.round(E[opt],9)).tolist(),'source Y classes',len(np.unique(np.round(Y[opt].reshape(-1,9),9),axis=0)))
            for row in uniq:
                if np.min(np.diff(row))>1e-8 and row[0]>0:print('source mass-slot ratios',np.sqrt(row[:2]/row[1:]).tolist())
print('ALL ASSERTIONS PASSED')
# Repair: replace the minimal Euclidean lift by the exact minimum-energy
# lift at fixed portal coordinate. Keep full native 50x50 stiffness.
# Charge-one clock minimum supplies lower bound for arbitrary histories;
# a coherent Fourier mode attains it for every uniform contact.
X=s@I; Q=U.T; tol=1e-10
for a in [0.,theta]:
    freq=2*np.pi*np.arange(N)/N; m=int(np.argmin(2-2*np.cos(a-freq))); l1=float((2-2*np.cos(a-freq)).min()); l2=float((2-2*np.cos(2*a-freq)).min()); assert (2*m)%N==int(np.argmin(2-2*np.cos(2*a-freq)))
    B=K+r*r*l1*np.eye(len(K)); Binv=np.linalg.pinv(B,rcond=1e-11); assert np.linalg.norm(Q@(np.eye(len(K))-Binv@B))<tol
    metric=np.linalg.inv(Q@Binv@Q.T); W=Binv@Q.T@metric; assert np.linalg.norm(Q@W-np.eye(8))<tol
    ve=X@W.T; ge=.5*np.einsum('xi,ij,xj->x',ve,B,ve); g0=.5*np.einsum('xi,ij,xj->x',X,metric,X);assert np.max(abs(ge-g0))<tol; assert np.max(ge-geom-.5*r*r*l1*n)<tol
    # Independently compare constrained KKT stationarity.
    assert np.linalg.norm((np.eye(len(K))-U@U.T)@B@W)<tol
    c=np.array([.25-.5/(b+r*r*l2) for b in (18,16)]); costs=E+ge+c@h
    for subset in [np.arange(len(E)),np.flatnonzero(E<E.min()+1e-9)]:
        ii=subset[costs[subset]<costs[subset].min()+1e-9]; ss=np.unique(np.round(np.linalg.eigvalsh(Y[ii]@Y[ii].transpose(0,2,1)),10),axis=0)
        print('relaxed lift angle',a,'domain size',len(subset),'min',float(N*costs[ii[0]]),'minimizers',len(ii),'Y classes',len(np.unique(np.round(Y[ii].reshape(-1,9),9),axis=0)),'source squares',ss.tolist(),'lift energy reduction range',[float(np.min(geom+.5*r*r*l1*n-ge)),float(np.max(geom+.5*r*r*l1*n-ge))])
        # Actual rank-one residues in fixed contact ground manifold.
        if len(subset)==60:
            G=Y[ii]@Y[ii].transpose(0,2,1); w,u=np.linalg.eigh(G); pj=np.einsum('xij,xkj->xjik',u,u); assert np.min(np.diff(w,axis=1))>1e-8; assert np.max(abs(pj@pj-pj))<tol; print('ground-only residue ranks',np.trace(pj[0],axis1=1,axis2=2).tolist(),'mass-slot ratios',np.sqrt(w[0,:2]/w[0,1:]).tolist(),'projector residual',float(np.max(abs(pj@pj-pj))))
print('RELAXED LIFT ASSERTIONS PASSED')
