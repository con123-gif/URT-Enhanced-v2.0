#!/usr/bin/env python3
"""Native Q161 mass redistribution / annealed mixture bound, 2026-12-08 13:35 UTC.
Scoped exact inequalities + local numerical evidence, not a gate closure.

QUESTION. Retain the original Wilson vertices, physical conserved unit-charge
source, 888 mass modes and charge-square sum 16. Can changing mass weights or
annealing over mass-only charge-conjugation-symmetric states repair coupling?
m is squared lattice mass. Domain 0<=m<=9/25 follows from the original 12
noncentral flips, each current magnitude <10, hence ||H_L,R||<=120, for
|kappa|<=1/200. This is a theorem domain, not a fitted scale. No Delta or
experimental target enters the computation.

EXACT CONDITIONAL THEOREM. Let K(m) be the per-mass native Hermitian Q161
bubble/seagull Hessian (including charge-square sum 16), restricted to g-perp.
g=1-exp(-i D k). The unit current row is the average of all eight complementary
two-step temporal paths divided by duration two: each complementary sum is
(2,-1,-1,-1), so at k=(s/2,s,0,0), row*g=0 by telescoping. Write b=N* j.
For positive K and any probability p, (integral K dp)^-1 <= integral K^-1 dp
by the Schur complement of the positive block matrix [K I; I K^-1].
Thus alpha_inv=4*pi*888/(s^2 b*(integral K dp)^-1 b) is bounded below by
the minimum pure-mass response. Positive additional bare curvature only
raises it. For a positive annealed ensemble Z(A)=sum w_i exp(-S_i(A)),
H_eff=E H_i-Cov(grad S_i); if each action is even under A->-A at the flat
background, gradients vanish and this is a convex combination, obeying the
same bound. This does not cover A-dependent priors, nonzero conditional
currents, changed vertices, spectral total or fluctuating backgrounds.

ANALYTIC TAIL. E(p)^2>=1/4: if any |sin p_i|>=1/2 this is immediate.
Otherwise cos p_i>0.86 or <-0.86. All positive: temporal amplitude
|prod cos(p_i/2)|>.89, scalar offset a+r sum(1-cos p_i)<.3612, so E>.5.
Any negative: temporal amplitude <sqrt(.07)<.265, offset >.851, so E>.5.
Use a=1-M in (.20,.21), r in (.35,.36). For x=(m-.18)/.18 the inverse
factors expand with ratio <=.42. z=1/[(ex+m)(ey+m)] coefficient bound
6(l+1)*.42^l; gamma=1/(ex+m) bound 3*.42^l. C=Tr(T J*), V=Tr(J J*),
U=Tr(X W); norms bounded by 2048,32,128 using ||X||,||Y||<8 and
sum ||J_i||_F^2 and sum ||W_i||_F^2<25 (spatial 3*4*(1+r)^2,
temporal 8*4*(1/4)^2). Degree-40 norm tail computed below. For Taylor
polynomial P(x), derivative bound B=sum l(l-1)||P_l|| gives interpolation
error <=B h^2/8. Subtract tail+interpolation from endpoint matrices;
Loewner monotonicity and inverse Jensen then bound all masses/mixtures.
The coefficients, norms, source and eigensolves are double precision;
the extra 1e-9 allowance is engineering only, NOT a rigorous rounding
enclosure. No claim of a mathematically certified numerical interval.

PROVENANCE. Original Q161 certificate SHA256
fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366,
v61 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75.
State blobs dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and
91e1c96fdf5cc470174397d83fde377bc05685fd; AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d.
Seven base package reports and relevant sources inspected; prior private
spectral toron checkpoint read; Library search did not recover recent ZIPs.
Sibling manager 130815Z (49 flat channels, divergent measure),
source_interactions 131933Z (left cyclic rank >=136), gauge_pole 132231Z
(finite-volume curvature sign) read. Not full historical audit or CI.
Initial full Q125 import timed out after printing 444+444 and 43 classes;
AST extraction replaces the heavy import. No full Q125 rerun claimed.
First two-grid polynomial run timed out after n20, so final n20-only run
was executed to completion. Independent n24 direct-only run completed.
User's append-only bot directory supersedes registry/log changes.

REPRODUCE: OPENBLAS_NUM_THREADS=1 python certificate.py ROOT
ROOT = repo root or extracted native source tree. NumPy/SciPy.
To repeat n24 grid-only control run with --grid24.
Final n20 exact stdout:
SOURCE_SHA256 fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366 V61_SHA256 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75
{"n": 20, "k": 0.1, "mass_samples": 73, "mass_min": 0.0, "mass_max": 0.36, "min_class_eig": 0.0006387646505620309, "class_min": 5705.913101489917, "class_max": 8721.142266904972, "min_mass": 0.36, "random_controls": 100, "random_min": 6804.080826112085, "max_jensen_ratio": 0.9879038277877843, "taylor_degree": 40, "analytic_tail": 5.229073409224743e-09, "interpolation_bound": 1.5181917802676882e-08, "second_derivative_norm_bound_numeric": 0.03183878928371943, "direct_poly_discrepancy": 1.7773697375317386e-15, "engineering_roundoff_allowance": 1e-09, "continuous_mass_floor_conditional_numeric": 5705.721842855666, "mesh_points": 1025}
ALL ASSERTIONS PASSED
Earlier n24 grid-only output:
{"n": 24, "k": 0.05, "mass_samples": 73, "mass_min": 0.0, "mass_max": 0.36, "min_class_eig": 0.00015990059007821528, "class_min": 5710.718262289168, "class_max": 8730.685082918862, "min_mass": 0.36, "random_controls": 100, "random_min": 6810.5087872696995, "max_jensen_ratio": 0.9878897375026017}
ALL ASSERTIONS PASSED

Scope: conditional off-grid symmetric finite quadrature and projected
Gaussian response, not exact finite periodic or interacting continuum
pole. Historical 137.035999178 comparison only afterward. The numerical
floor is far larger, giving evidence that mass redistribution alone fails.
NEXT: directed rounding of the original vertex blocks or validated BZ
integration; then derive a genuine source ensemble with nonzero currents,
where covariance may lower stiffness. Original common measure is divergent
in manager's audit. No independent review, no proof of full theory.
"""
import sys, json, hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
import ast
from fractions import Fraction
from itertools import product
root=Path(sys.argv[1]); src=root/'research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'
vpath=root/'research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py'
tree=ast.parse(vpath.read_text()); names={'M_EXACT','R_EXACT'}
parts=[x for x in tree.body if (isinstance(x,ast.FunctionDef) and x.name=='gamma_matrices') or (isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id in names for t in x.targets))]
ns={'np':np,'Fraction':Fraction};exec(compile(ast.Module(body=parts,type_ignores=[]),str(vpath),'exec'),ns)
r=float(ns['R_EXACT']);M=float(ns['M_EXACT']);gams,g5=ns['gamma_matrices']();I4=np.eye(4,dtype=complex)
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)])
F=np.array([(gams[a+1]-r*I4)/2 if a<3 else (gams[0]-I4)/16 for a in range(11)])
B=np.array([(-gams[a+1]-r*I4)/2 if a<3 else (-gams[0]-I4)/16 for a in range(11)])
masses=np.linspace(0,9/25,73)
print('SOURCE_SHA256',hashlib.sha256(src.read_bytes()).hexdigest(), 'V61_SHA256',hashlib.sha256(vpath.read_bytes()).hexdigest(),flush=True)

def blocks(n,k,mm,poly=False):
    pp=np.asarray([(np.pi*(2*t+1)/n,*[2*np.pi*j/n for j in b]) for t in range(n) for b in product(range(n),repeat=3)])
    H=np.zeros((len(mm),11,11),complex)
    for pos in range(0,len(pp),4096):
        uu=pp[pos:pos+4096]@D.T-(D@k)[None,:]/2; vv=uu+(D@k)[None,:]
        eu=np.exp(1j*uu);ev=np.exp(1j*vv);P=len(uu)
        X=(3*r+1-M)*np.broadcast_to(I4,(P,4,4)).copy();Y=X.copy()
        X+=np.einsum('jab,pj->pab',F,eu)+np.einsum('jab,pj->pab',B,eu.conj())
        Y+=np.einsum('jab,pj->pab',F,ev)+np.einsum('jab,pj->pab',B,ev.conj())
        X=g5@X;Y=g5@Y
        ex=np.einsum('pab,pba->p',X,X).real/4;ey=np.einsum('pab,pba->p',Y,Y).real/4
        J=1j*np.einsum('ab,pjbc->pjac',g5,F[None,:,:,:]*eu[:,:,None,None]-B[None,:,:,:]*ev.conj()[:,:,None,None])
        W=-np.einsum('ab,pjbc->pjac',g5,F[None,:,:,:]*eu[:,:,None,None]+B[None,:,:,:]*eu.conj()[:,:,None,None])
        T=np.einsum('pab,pjbc,pcd->pjad',Y,J,X,optimize=True)
        C=np.einsum('pjab,pkab->pjk',T,J.conj()).reshape(P,121)
        V=np.einsum('pjab,pkab->pjk',J,J.conj()).reshape(P,121)
        U=np.einsum('pab,pjba->pj',X,W)
        if poly:
            assert min(ex.min(),ey.min())>=.25
            ell=np.arange(len(mm));ax=1/(ex+.18);ay=1/(ey+.18)
            gx=ax[:,None]*(-.18*ax[:,None])**ell
            gy=ay[:,None]*(-.18*ay[:,None])**ell
            z=np.zeros_like(gx)
            for l in ell: z[:,l]=np.sum(gx[:,:l+1]*gy[:,l::-1],axis=1)
            mz=.18*(z+np.column_stack((np.zeros(P),z[:,:-1])))
            H+=((z.T@C)-(mz.T@V)).reshape(-1,11,11)
            H[:,np.arange(11),np.arange(11)]-=gx.T@U
        else:
            dx=ex[:,None]+mm;dy=ey[:,None]+mm;z=1/(dx*dy)
            H+=((z.T@C)-(z.T@V)*mm[:,None]).reshape(-1,11,11)
            H[:,np.arange(11),np.arange(11)]-=(1/dx).T@U
    H*=16/len(pp);return (H+H.conj().transpose(0,2,1))/2

rows=[]
for n,step in ([(24,.05)] if '--grid24' in sys.argv else [(20,.1)]):
    k=np.array([step/2,step,0,0]);g=1-np.exp(-1j*D@k);N=null_space(g.conj()[None,:]);row=np.zeros(11,complex)
    lookup={tuple(d):i for i,d in enumerate(D)}
    for i in range(3,11):
        j=lookup[tuple(np.r_[1,-1-D[i,1:]])];row[i]+=1/16;row[j]+=np.exp(-1j*D[i]@k)/16
    assert abs(row@g)<1e-13
    b=N.conj().T@row.conj();H=blocks(n,k,masses);K=N.conj().T@H@N
    eig=np.linalg.eigvalsh(K);mineig=float(eig.min())
    inv=lambda A: float(np.vdot(b,np.linalg.solve(A,b)).real)
    out=dict(n=n,k=step,mass_samples=len(masses),mass_min=float(masses.min()),mass_max=float(masses.max()),min_class_eig=mineig)
    if mineig>0:
        values=np.array([4*np.pi*888/(step**2*inv(a)) for a in K]);out.update(class_min=float(values.min()),class_max=float(values.max()),min_mass=float(masses[values.argmin()]))
        rng=np.random.default_rng(161);worst=0.;min_random=np.inf
        for p in rng.dirichlet(np.ones(len(masses)),100):
            C=np.einsum('i,ijk->jk',p,K);q=inv(C);bound=sum(p[i]*inv(a) for i,a in enumerate(K));assert q<=bound+1e-10
            worst=max(worst,q/bound);min_random=min(min_random,4*np.pi*888/(step**2*q))
        out.update(random_controls=100,random_min=min_random,max_jensen_ratio=worst)
    if '--grid24' in sys.argv:
        print(json.dumps(out),flush=True)
        continue
    L=40;coeff=N.conj().T@blocks(n,k,np.arange(L+1),True)@N
    poly_at=lambda x: np.einsum('i,ijk->jk',x**np.arange(L+1),coeff)
    discrepancy=max(np.linalg.norm(poly_at((m-.18)/.18)-A,2) for m,A in zip(masses,K))
    t=.42
    ztail=lambda l:6*t**(l+1)*((l+2)/(1-t)+t/(1-t)**2)
    tail=16*(2048*ztail(L)+32*.18*(ztail(L)+ztail(L-1))+128*3*t**(L+1)/(1-t))
    sec=sum(l*(l-1)*np.linalg.norm(coeff[l],2) for l in range(2,L+1))
    xgrid=np.linspace(-1,1,1025);interpolation=sec*(2/1024)**2/8
    margin=tail+interpolation+1e-9
    mats=np.array([poly_at(x)-margin*np.eye(10) for x in xgrid]);assert np.linalg.eigvalsh(mats).min()>0
    floor=min(4*np.pi*888/(step**2*inv(A)) for A in mats)
    assert discrepancy<1e-9 and floor>5000
    out.update(taylor_degree=L,analytic_tail=tail,interpolation_bound=interpolation,second_derivative_norm_bound_numeric=sec,direct_poly_discrepancy=discrepancy,engineering_roundoff_allowance=1e-9,continuous_mass_floor_conditional_numeric=floor,mesh_points=len(xgrid))
    rows.append(out);print(json.dumps(out),flush=True)
print('ALL ASSERTIONS PASSED',flush=True)
