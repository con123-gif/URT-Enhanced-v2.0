#!/usr/bin/env python3
"""Q161 transverse instability survives enlargement of the spatial lattice.
2026-12-08. Conditional finite determinant, flat background, no physical gate closure.

Previous gauge-pole run certified positive single-link curvature at NS=4.
That is insufficient: at bosonic momentum (pi/3,0,0,0), the first spatial
link polarization is transverse (D_0 dot k=0) and has strictly negative
curvature below -1446 for every |kappa|<=1/200, all 888 mass modes.
Real sine/cosine combinations are physical negative Hessian directions.
Numerical full Fourier census: 69 negative nonzero-momentum eigenvalues
at NS=2, 27 at NS=4, at both kappa=0 and 1/200. Constant block separate.
No selected kappa, no measured input, no Delta or 64 division.

PROOF: h(p)=onsite gamma5+sum_j(P_j z_j+P_j^dagger conjugate z_j).
Clifford h^2=E^2 I. The transverse diagonal is 16 times sum over masses
of BZ average Re Tr(G_y J G_x J^dagger-G_x W), G=(h+i sqrt(m))^-1.
For spatial link at temporal momentum J=i(Pz-P^dagger conjugate z),
W=-(Pz+P^dagger conjugate z), both exact fourth-root phases.
Approximate 12th roots with error <2e-12, so ||h-hhat||<=44e-12,
||h||,||hhat||<10. Exact integer Clifford and gap tests give both gaps
>4/5. Resolvent error <=44e-12/(4/5)^2. Trace error bounded by
err*2/gap*||J||F^2+err*||W||1. For m>=0 real part of G differs from
h^-1 by <=m/gap^3, imaginary part <=sqrt(m)/gap^2. Cross traces are
real before multiplication by i, so real trace difference bounded
by m*(3||J||F^2/gap^4+||W||1/gap^3). Use ||J||F^2<=4(1+r^2),
||W||1<=8. Q125 exact mass sum=4(16896+4608 sqrt5) kappa^2,
sqrt5<9/4. Charge square sum 16. Integer/rational certificate below.

Provenance: read AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d;
STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00; leading Q161 entries
of docs/RESEARCH_STATE.md 91e1c96fdf5cc470174397d83fde377bc05685fd;
previous gauge_pole 20261208T132231Z/certificate.py
b616cfa9363d3c2a8b021e77c297c30959cfdff8; physical_observables sibling
20261208T125917Z/certificate.py d019ab12dd5b70b7b3cb219cd5e644db93e98b3c.
Manager path attempted 404. Seven Dec 8 package reports inspected;
Library prior checkpoint title search returned unrelated results.
Source v61 SHA256 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75,
Q125 SHA256 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943.
Original Q161 thermodynamic photon certificate blob
7878722468aa965d675f50757bbbe6df1870f255.
Actual original Q125 imports completed this run, including source Ward
checks. Independent CI/review pending. No RH work. Finite determinant
only, no bare term, no full compact measure or photon pole. Positive bare
curvature may stabilize but cannot lower a stable Gaussian inverse
coupling for unchanged current. Next: minimum native positive face
coefficient for transverse stability; then compact stationary branches.

REPRODUCE: OPENBLAS_NUM_THREADS=1 python certificate.py [REPO_ROOT]
With no argument exact rational proof only. With repo root also rerun
original source extraction and complete Fourier census. Dependencies
numpy scipy sympy and original source dependencies. Exact and numeric
sections executed separately locally, assembled here for publication.

Captured exact output:
massless per unit charge/mass diagonal -0.25109413880298925 rounding bound 1.3243903494904376e-09 all-mass upper bound -1446.4242447158906
exact rational negative transverse curvature certificate PASS
Captured source mass moment 108799.20496127623, zero count 196.
Captured numeric outputs:
Nt,Ns,k 6 2 0 gap 0.6816043197577912 modes 31 toron_eigs [-42027.834747356, -42027.834747356, -42027.834747356, 0.444743899, 887.925869828, 887.925869828, 887.925869828, 887.925869828, 887.925869828, 887.925869828, 887.925869828] min_transverse (-37982.73809177426, (1, 0, 0, 0), 3, 2) negative_nonzero_count 69 maxWard 1.1458986277371398e-16 herm 2.3437142008433856e-13
Nt,Ns,k 6 2 0.005 gap 0.6816043197577912 modes 31 toron_eigs [-41896.037457936, -41896.037457936, -41896.037457936, 0.436402371, 881.239296905, 881.239296905, 881.239296905, 884.594138854, 884.594138854, 884.594138854, 884.886350341] min_transverse (-37879.83385192605, (1, 0, 0, 0), 3, 2) negative_nonzero_count 69 maxWard 9.231215803470623e-17 herm 2.2737367544323206e-13
Nt,Ns,k 6 4 0 gap 0.6816043197577912 modes 199 toron_eigs [-4501.464745927, -4501.463295044, -4501.463295044, 0.055653745, 230.435329301, 230.435329301, 230.510156763, 274.082464609, 274.082464609, 274.09691263, 313.980443124] min_transverse (-3571.061010599149, (1, 0, 0, 0), 3, 2) negative_nonzero_count 27 maxWard 2.0300044702646236e-15 herm 9.374856803373542e-13
Nt,Ns,k 6 4 0.005 gap 0.6816043197577912 modes 199 toron_eigs [-4483.95222312, -4483.950833172, -4483.950833172, 0.05460853, 229.330910188, 229.330910188, 229.405301487, 273.318146557, 273.318146557, 273.332506037, 313.23935959] min_transverse (-3558.868517676905, (1, 0, 0, 0), 3, 2) negative_nonzero_count 27 maxWard 8.466383844059592e-15 herm 9.646648066153115e-13
"""
import numpy as np
from fractions import Fraction as Q
from itertools import product
import sympy as s
L=10**15; rn=355508034923519; mn=790940592107124; den=16*L
I=s.eye(2); sx=s.Matrix([[0,1],[1,0]]); sy=s.Matrix([[0,-s.I],[s.I,0]]); sz=s.diag(1,-1)
g=[s.kronecker_product(sx,I)]+[s.kronecker_product(sy,a) for a in [sx,sy,sz]]; g5=s.kronecker_product(sz,I); I4=s.eye(4)
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product([0,-1],repeat=3)])
P=[g5*(g[a+1]*L-rn*I4)*8 if a<3 else g5*(g[0]-I4)*L for a in range(11)]
def ints(m):return tuple(np.array([[int(f(m[i,j])) for j in range(m.cols)] for i in range(m.rows)],dtype=object) for f in (s.re,s.im))
Ps=[ints(x) for x in P]; onsite=ints(16*(3*rn+L-mn)*g5)
Z=10**12;c=866025403784;assert Q(c-1,Z)**2<Q(3,4)<Q(c+1,Z)**2
phase=[(Z,0),(c,Z//2),(Z//2,c),(0,Z),(-Z//2,c),(-c,Z//2),(-Z,0),(-c,-Z//2),(-Z//2,-c),(0,-Z),(Z//2,-c),(c,-Z//2)]
Hden=den*Z; eh=Q(44,Z); gap=Q(4,5)
def mul(a,b):
    ar,ai=a;br,bi=b;return ar@br-ai@bi,ar@bi+ai@br
def adj(a):return a[0].T,-a[1].T
def tr(a):return sum(a[0].diagonal())
def h(ix):
    hr=onsite[0]*Z;hi=onsite[1]*Z
    for (pr,pi),i in zip(Ps,ix):
        x,y=phase[i];ar=pr*x-pi*y;ai=pr*y+pi*x;hr=hr+ar+ar.T;hi=hi+ai-ai.T
    E=sum((hr*hr+hi*hi).flat)//4;assert sum((hr*hr+hi*hi).flat)==4*E
    h2=mul((hr,hi),(hr,hi));assert np.array_equal(h2[0],E*np.eye(4,dtype=int).astype(object)) and not h2[1].any()
    assert Q(E,Hden**2)-20*eh>gap**2
    return (hr,hi),E
f=Q(0)
for p in np.ndindex(6,4,4,4):
    ix=(D@(np.array(p)*[2,3,3,3]+[1,0,0,0]))%12; iy=(ix+2*D[:,0])%12
    X,Ex=h(ix);Y,Ey=h(iy)
    pr,pi=Ps[0];x,y=phase[ix[0]];assert x%Z==0 and y%Z==0;x//=Z;y//=Z
    ar=pr*x-pi*y;ai=pr*y+pi*x
    J=(-(ai+ai.T),ar-ar.T);W=(-(ar+ar.T),-(ai-ai.T))
    f+=Q(tr(mul(mul(mul(Y,J),X),adj(J)))*Hden**2,Ey*Ex*den**2)-Q(tr(mul(X,W))*Hden,Ex*den)
f/=384
jf=4*(1+Q(rn,L)**2);wn=Q(8);err=eh/gap**2
rounderr=err*(2/gap)*jf+err*wn
masssum=4*Q(1,40000)*(16896+4608*Q(9,4)); bound=16*(888*(f+rounderr)+masssum*(3*jf/gap**4+wn/gap**3))
print('massless per unit charge/mass diagonal',float(f),'rounding bound',float(rounderr),'all-mass upper bound',float(bound))
assert bound< -1000
print('exact rational negative transverse curvature certificate PASS')

import sys
if len(sys.argv)==1:sys.exit(0)
from pathlib import Path
import runpy,math,ast,hashlib
from scipy.linalg import eigh,null_space
root=Path(sys.argv[1]); source=next(root.rglob('Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'))
d=runpy.run_path(str(source)); S=np.asarray(d['S']); axis=d['axis']; eig=np.array([np.linalg.eigh(x)[1][:,1] for x in S]); HR=np.zeros((444,444),complex); HL=HR.copy()
for i,j,_ in d['links']:
    a,b=d['jfield'][i,j]; w=float(a)+math.sqrt(5)*float(b); u=(np.eye(2)+S[i]@S[j])/math.sqrt(2*(1+axis[i]@axis[j])); HR[i,j]=1j*w; HL[i,j]=1j*w*np.vdot(eig[i],u@eig[j]); HR[j,i]=HR[i,j].conjugate(); HL[j,i]=HL[i,j].conjugate()
mu=np.r_[eigh(HR,eigvals_only=True),eigh(HL,eigvals_only=True)]**2
assert len(mu)==888 and sum(mu<1e-12)==196; assert abs(sum(mu)-4*(16896+4608*np.sqrt(5)))<1e-7
p=next(root.rglob('Newton_Cathedral_Full_v61.py')); raw=p.read_text(); tree=ast.parse(raw); env={'np':np,'Fraction':Q}
fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='gamma_matrices'); exec(compile(ast.Module(body=[fn],type_ignores=[]),str(p),'exec'),env)
for x in tree.body:
    if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('R_EXACT','M_EXACT') for t in x.targets): exec(compile(ast.Module(body=[x],type_ignores=[]),str(p),'exec'),env)
g,g5=env['gamma_matrices'](); r=float(env['R_EXACT']); M=float(env['M_EXACT']); I=np.eye(4)
F=np.array([(g[a+1]-r*I)/2 if a<3 else (g[0]-I)/16 for a in range(11)]); B=np.array([(-g[a+1]-r*I)/2 if a<3 else (-g[0]-I)/16 for a in range(11)])
print('source sha256',hashlib.sha256(raw.encode()).hexdigest(),'mass moment',sum(mu),flush=True)
def audit(nt,n,kappa):
    shape=np.array([nt,n,n,n]); ids=np.array(list(np.ndindex(*shape))); p=2*np.pi*(ids+[.5,0,0,0])/shape; eu=np.exp(1j*p@D.T); X=g5@((3*r+1-M)*I+np.einsum('pj,jab->pab',eu,F)+np.einsum('pj,jab->pab',eu.conj(),B)); ex=np.einsum('pab,pba->p',X,X).real/4; assert np.max(abs(X@X-ex[:,None,None]*I))<1e-12
    mm=kappa*kappa*mu; inv=1/(ex[:,None]+mm); gam=inv.sum(axis=1); W=-g5@(F[None]*eu[:,:,None,None]+B[None]*eu.conj()[:,:,None,None]); sea=16*np.einsum('p,pab,pjba->j',gam,X,W)/len(p)
    vals=[]; wards=[]; tor=None; diag=[]; herm=[]
    for mode in ids:
        partner=(-mode)%shape
        if tuple(mode)>tuple(partner):continue
        idx=np.ravel_multi_index(((ids+mode)%shape).T,shape); Y=X[idx]; ev=eu[idx]; z=inv*inv[idx]; a=z.sum(axis=1); b=z@mm
        J=1j*g5@(F[None]*eu[:,:,None,None]-B[None]*ev.conj()[:,:,None,None]); T=Y[:,None]@J@X[:,None]
        H=16*(np.einsum('p,pjab,pkab->jk',a,T,J.conj(),optimize=True)-np.einsum('p,pjab,pkab->jk',b,J,J.conj(),optimize=True))/len(p); H[np.diag_indices(11)]-=sea
        herm.append(np.max(abs(H-H.conj().T))); H=(H+H.conj().T)/2; diag.append(np.diag(H).real)
        if not mode.any():tor=np.linalg.eigvalsh(H); continue
        gv=1-np.exp(-1j*D@(2*np.pi*mode/shape)); wards.append(np.linalg.norm(H@gv)/(np.linalg.norm(H)*np.linalg.norm(gv))); N=null_space(gv.conj()[None]); evs=np.linalg.eigvalsh(N.conj().T@H@N); vals.append((float(evs[0]),tuple(map(int,mode)),int(sum(evs< -1e-7)),1 if np.array_equal(mode,partner) else 2))
    assert max(wards)<1e-11 and max(herm)<1e-7
    assert sum(x[3] for x in vals)==len(ids)-1
    print('Nt,Ns,k',nt,n,kappa,'gap',min(ex),'modes',len(vals),'toron_eigs',np.round(tor,9).tolist(),'min_transverse',min(vals),'negative_nonzero_count',sum(x[2]*x[3] for x in vals),'maxWard',max(wards),'herm',max(herm),flush=True)
    return vals,tor
for n in (2,4):
    for k in (0,1/200):audit(6,n,k)
