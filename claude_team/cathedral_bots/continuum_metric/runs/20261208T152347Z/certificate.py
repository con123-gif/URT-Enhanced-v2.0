"""Conditional foliation transfer and DEC photon construction. See appended report."""
from pathlib import Path
from itertools import product
import sys,ast,hashlib
from fractions import Fraction
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize,brentq
p=Path(sys.argv[1]); raw=p.read_bytes(); sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();assert sha=='7d34dc24a88d2d809e2bab85c1a8073bf61ff94c'
# Only read native geometric Wilson coefficients and spin matrices; no frozen response evaluation.
env={'np':np,'Fraction':Fraction}; tree=ast.parse(raw)
for x in tree.body:
    if isinstance(x,ast.FunctionDef) and x.name=='gamma_matrices' or isinstance(x,ast.Assign) and any(isinstance(y,ast.Name) and y.id in ('R_EXACT','M_EXACT') for y in x.targets):exec(compile(ast.Module(body=[x],type_ignores=[]),str(p),'exec'),env)
g,g5=env['gamma_matrices']();r=float(env['R_EXACT']); M=float(env['M_EXACT']);I=np.eye(4)
print('source blob',sha,'r',r,'M',M)
# Archived finite stable candidate backgrounds; no minimization here.
A4=np.array([3.472031074526256,3.472031074525685,3.472031074527493,-6.550766936412776,1.6315037486757873,1.6315037486768025,5.5342592097133565,1.6315037486765867,5.534259209713362,5.534259209714391,13.715547471501422])
A6=np.array([2.2834949764012777,2.283494976401348,2.2834949764012937,-5.420307955815818,3.2539459337708823,3.253945933770822,0.9942279804774669,3.2539459337709,0.994227980477529,0.9942279804774801,9.66912636619368])
# native coordinate directions, then physical coframe spatial displacement
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)],float); V=D.copy();V[3:,1:]+=.5
# Native foliation: temporal complex average t, positive onsite b.
def parts(k,q,A):
    k=np.asarray(k);sp=k+q*A[:3];b=1-M+r*np.sum(1-np.cos(sp),axis=-1);s=np.sin(sp);t=np.mean(np.exp(1j*(k@V[3:,1:].T+q*A[3:])),axis=-1)
    return b,s,t

def energies(k,q,A,mu):
    b,s,t=parts(k,q,A);a=abs(t);c=(b*b+a*a+np.sum(s*s,axis=-1)+mu*mu)/(2*b*np.maximum(a,1e-300));return np.arccosh(np.maximum(c,1.))
# Native A4 wall with all unit transmissions, active top block; endpoint Yukawa
# coefficient is one in the *declared top-unit background*, not selected by this run.
N=13;n=N-1; B=np.eye(n)-np.eye(n,k=1); Y=np.zeros_like(B);Y[-1,0]=1
# Chiral mass hypothesis: put wall+endpoint Yukawa in the twisted mass slot.
def massmat(B):return np.block([[np.zeros_like(B),B.T],[B,np.zeros_like(B)]])
wall=massmat(B); hy=massmat(Y); grade=np.diag(np.r_[np.ones(n),-np.ones(n)])
assert np.linalg.norm(grade@wall+wall@grade)==0 and np.linalg.norm(grade@hy+hy@grade)==0
for h in (0.,1.,-1.):print('conditional endpoint Higgs h',h,'singulars',np.linalg.svd(B+h*Y,compute_uv=False))
# Construct exact positive transfer in gamma0 eigenbasis for arbitrary Hermitian internal mass.
_,U=eigh(g[0]);U=U[:,[2,3,0,1]]; assert np.linalg.norm(U.conj().T@g[0]@U-np.diag([1,1,-1,-1]))<1e-13

def transfer(k,q,A,mass):
    b,s,t=parts(k,q,A);a=abs(t);m=len(mass);K=1j*(np.kron(sum(si*gi for si,gi in zip(s,g[1:])),np.eye(m))+np.kron(g5,mass));U0=np.kron(U,np.eye(m));K=U0.conj().T@K@U0;d=2*m;C=K[:d,d:];assert np.linalg.norm(K[:d,:d])+np.linalg.norm(K[d:,d:])+np.linalg.norm(K[d:,:d]+C.conj().T)<1e-12
    return np.block([[a/b*np.eye(d),-C/b],[-C.conj().T/b,b/a*np.eye(d)+C.conj().T@C/(b*a)]])
err=0.; mins=1.;rng=np.random.default_rng(20261208)
for A in [np.zeros(11),A4,A6]:
    for q in (0.,1/3,2/3,1.):
        for k in rng.uniform(-np.pi,np.pi,(6,3)):
            for h in [0.,1.]:
                mass=wall+h*hy;T=transfer(k,q,A,mass);w=eigh(T,eigvals_only=True);assert w[0]>0;mins=min(mins,w[0]);assert np.linalg.norm(T-T.conj().T)<1e-10
                expected=np.repeat(energies(k,q,A,eigh(mass,eigvals_only=True)),2); target=np.sort(np.r_[-expected,expected]);err=max(err,max(abs(np.log(w)-target)))
assert err<1e-8
print('positive transfer checks',3*4*6*2,'min eigenvalue',mins,'log-spectrum error',err)
# Exact pole and local dispersion around global (multi-start numerical) minimum.
# E² = m_gap² + k^T G k; G is half Hessian E². Compare several mesh sizes.
for name,A in [('flat',np.zeros(11)),('curved4',A4),('curved6',A6)]:
    for q in (0.,1/3,2/3,1.):
        for mname,mu in [('chiral',0.),('wall',float(min(abs(eigh(wall,eigvals_only=True))))),('wall_H',float(min(abs(eigh(wall+hy,eigvals_only=True)))) )]:
            f=lambda x:float(energies(x,q,A,mu)**2); grid=np.array(list(product(np.arange(8)*np.pi/4,repeat=3))); seeds=grid[np.argsort(energies(grid,q,A,mu))[:8]]; opts=[minimize(f,x,method='BFGS',tol=1e-10) for x in seeds];best=min(opts,key=lambda z:z.fun); k0=(best.x+np.pi)%(2*np.pi)-np.pi
            step=1e-3;G=np.zeros((3,3));f0=f(k0)
            for i in range(3):
                e=np.eye(3)[i]*step;G[i,i]=(f(k0+e)+f(k0-e)-2*f0)/(2*step**2)
                for j in range(i):
                    d=np.eye(3)[j]*step;G[i,j]=G[j,i]=(f(k0+e+d)-f(k0+e-d)-f(k0-e+d)+f(k0-e-d))/(8*step**2)
            ev=eigh(G,eigvals_only=True);assert ev[0]>-1e-5
            print('pole',name,q,mname,'gap',np.sqrt(f0),'k',np.round(k0,7),'G_eigs',np.round(ev,8))
            print('finite grids',[(L,float(np.min(energies(np.array(list(product(2*np.pi*np.arange(L)/L,repeat=3))),q,A,mu)))) for L in (8,16,32)])
# Second route: exact DEC Gaussian on the native 3 square/24 triangle cell.
# Centered link Fourier basis. Construct top and bottom oriented triangles.
faces=[]
for i in range(3):
    for j in range(i+1,3):faces.append([(i,1,np.zeros(4)),(j,1,V[i]),(i,-1,V[j]),(j,-1,np.zeros(4))])
for j in range(3,11):
    for i in range(3):
        if V[j,i+1]!=-.5:continue
        l=next(l for l in range(3,11) if np.array_equal(V[l],V[j]+V[i]))
        # top: origin -> j -> j+i -> origin. bottom: origin -> i -> i+j -> origin.
        faces.append([(j,1,np.zeros(4)),(i,1,V[j]),(l,-1,np.zeros(4))]);faces.append([(i,1,np.zeros(4)),(j,1,V[i]),(l,-1,np.zeros(4))])
assert len(faces)==27

def curl(p):
    c=np.zeros((27,11),complex)
    for a,face in enumerate(faces):
        for j,s,x in face:c[a,j]+=s*np.exp(1j*p@(x+V[j]/2))
    return c

def K(p):return curl(-p).T@curl(p)/2 # original face democracy, overall coupling cancels pole
for p0 in rng.uniform(-np.pi,np.pi,(30,4)):
    c=curl(p0);v=2j*np.sin(V@p0/2);assert np.linalg.norm(c@v)<1e-12;assert min(eigh(K(p0),eigvals_only=True))>-1e-12
# At axial k, solve two identical transverse Schur complements by reflection in y.
# Project onto y-odd, z-even representation: physical y link plus two temporal
# combinations. Build reflection matrices for centered link orientation.
def reflection(i):
    R=np.zeros((11,11));ref=V.copy();ref[:,i]*=-1
    for j,v in enumerate(ref):
        for l,u in enumerate(V):
            if np.array_equal(v,u):R[l,j]=1
            if np.array_equal(v,-u):R[l,j]=-1
    assert np.linalg.norm(R@R-np.eye(11))==0
    return R
Ry,Rz=reflection(2),reflection(3);P=(np.eye(11)-Ry)@(np.eye(11)+Rz)/4;_,Q=eigh(P);Q=Q[:,-round(np.trace(P)):];assert len(Q.T)==3
# Choose physical link y as first basis, remaining two optical directions.
y=np.eye(11)[:,1];assert np.linalg.norm(P@y-y)<1e-13;_,O=eigh(P-np.outer(y,y));Q=np.column_stack([y,O[:,-2:]])
def schur(E,k):
    m=Q.T@K(np.array([1j*E,k,0,0]))@Q;v=m[0,0]-m[0,1:]@np.linalg.solve(m[1:,1:],m[1:,0]);assert abs(v.imag)<1e-9;return v.real
for L in (8,16,32,64,128):
    k=2*np.pi/L;E=brentq(lambda E:schur(E,k),0,2*k); print('DEC photon',L,'k',k,'E',E,'speed',E/k,'pole_residual',schur(E,k));assert abs(E/k-1)<.1
print('ALL ASSERTIONS PASSED')
# Third (constructive repair) route: use transfer time as external canonical
# time, keep the three native spatial links, spin-wall grade for Wilson lift.
# Hypothesis, not the original tensor-sum H_local nor the foliation recurrence.
beta=g[0];alpha=np.array([1j*beta@a for a in g[1:]]);assert np.linalg.norm(beta@beta-I)<1e-14
for i in range(3):
    assert np.linalg.norm(alpha[i]@beta+beta@alpha[i])<1e-14
    for j in range(3):assert np.linalg.norm(alpha[i]@alpha[j]+alpha[j]@alpha[i]-2*(i==j)*I)<1e-14
# All terms are Hermitian; chiral grading makes Wilson lift anticommute
# with mass, retaining correct massive speed without a mass-dependent tuning.
def canon(k,mass,graded=True):
    w=r*np.sum(1-np.cos(k));return np.kron(np.einsum('i,iab->ab',np.sin(k),alpha),np.eye(len(mass)))+np.kron(beta,mass+w*(grade if graded else np.eye(len(mass))))
maxerr=0.; perr=0.; mine=1.; endpoint=[0,2*n-1]; trace=[]
for h in (0.,1.,-1.):
    mass=wall+h*hy;ms=eigh(mass,eigvals_only=True);mu=min(abs(ms)); assert np.linalg.norm(grade@mass+mass@grade)==0
    for k in rng.uniform(-np.pi,np.pi,(24,3)):
        H=canon(k,mass);sq=np.sum(np.sin(k)**2)+(r*np.sum(1-np.cos(k)))**2
        ref=np.kron(I,mass@mass+sq*np.eye(len(mass)));maxerr=max(maxerr,np.linalg.norm(H@H-ref));w,U=eigh(H);T=(U*np.exp(-w))@U.conj().T;ev=eigh(T,eigvals_only=True);mine=min(mine,min(ev));perr=max(perr,max(abs(np.sort(-np.log(ev))-w)));assert min(ev)>0
    # endpoint spectral weights for smallest mass multiplet, exact projection
    # of H^2 at k=0 (sum of positive and negative pole residues).
    ev,VV=eigh(mass@mass);P0=VV[:,ev-ev[0]<1e-10];z=float(np.sum(abs(P0[endpoint])**2)/len(endpoint));trace.append(z)
    for L in (8,16,32,64,128):
        k=np.array([2*np.pi/L,0.,0.]);w=eigh(canon(k,mass),eigvals_only=True);E=min(abs(w));c=np.sqrt(max(0.,E*E-mu*mu))/k[0];w0=eigh(canon(k,mass,False),eigvals_only=True);c0=(min(abs(w0))**2-mu**2)/k[0]**2
        print('canonical candidate',h,L,'mass',mu,'E',E,'speed',c,'ungraded c²',c0,'endpoint trace fraction',z);assert abs(c-1)<.11
assert maxerr<1e-10 and perr<1e-10
print('canonical checks',72,'square error',maxerr,'positive transfer log error',perr,'min transfer eigenvalue',mine,'endpoint fractions',trace)
print('CANONICAL ASSERTIONS PASSED')
