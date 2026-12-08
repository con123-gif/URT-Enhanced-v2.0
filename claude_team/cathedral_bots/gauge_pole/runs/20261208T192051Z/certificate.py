"""Q161 full compact determinant HMC and conditional collective circle integration.
2026-12-08T192051Z; LOCAL COMPUTE; manager audit requested; no gate closure.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py REPO_ROOT
Full native spectrum reconstructed from Q125 and v61, no measured constants,
no inserted Delta, no fitted or divided charge. kappa=.005 and zero are
investigator-selected sensitivity controls, not native scale selection.
The publication assembles the prior source setup and direct determinant
gradient with the new locally executed HMC and circle routines. The assembled
file itself has not been run in CI. Local HMC used previous checkpoint
native.npz (SHA256 645a2054d05b628f9077c83b7c7ddb558f3a023741f2a379a98f8ea217a69f5a)
and best nonflat A0 from 181642Z run. Native source import independently rerun
in the circle experiment, 888 modes, 196 zeros, mass sum 108799.20496127623.

Construction: S(A)=-1/2 sum_q c_q sum_m Tr log(h_q(A)^2+kappa^2 mu_m).
This is full finite graded induced determinant, with no added bare term.
Sample all 528 compact link angles modulo 6*pi, including torons and gauge
directions. Mass metric in HMC is the nonflat Hessian plus longitudinal
projector (sampler kinetic energy only). Metropolis correction preserves
the compact density exp(-S) dA times Gaussian momentum; volume factor V
is essential because prior gradient is per-site. This is a short local
chain, not an ergodicity or equilibrium certificate. 10 warmup steps adjust
step size, then fixed step size. Actual 50 retained states, one chain.
No independently selected kappa, continuum limit, or physical pole.

Charge-one conserved insertion: each of eight complementary two-step paths
has displacement d=(2,-1,-1,-1); six repeats close on (6,2,2,2).
For k=(pi,pi,pi,0), k.d=0 mod 2pi. Average their imaginary Wilson loops
relative to individual constant background phases, divide by 12 (total
temporal length), Fourier normalize by sqrt(V). This is a compact,
gauge-invariant observable X; its derivative at A0 is exactly the
previous conserved current j(k), and the linear Gaussian variance is
j^* H^-1 j. A0 phase reference is investigator-selected; X is not an
unconditionally identified physical electromagnetic potential.
Measured Var(X) here is a finite-volume diagnostic, not a physical alpha.
The full connected variance includes nonlinear loop phase and toron mixing;
Gaussian comparison uses same nonlinear observable, not only linearization.

Executed HMC output:
metric eigen range 0.07536404816007893 13375.322436949076
linear Wilson variance 0.00024231746561740518 derivative -0.5245032449424858 -0.524503244908119
reversibility 8.881784197001252e-15
step 10 accept 7 h 0.04702733793531003 obs [0.005688658596115284, 0.8278339258752906, 0.5442372708026415]
step 20 accept 16 h 0.04702733793531003 obs [0.01866627306942763, 0.7399552776282761, -0.6505035153866964]
step 30 accept 25 h 0.04702733793531003 obs [-0.033817569304971304, -0.9695679377479894, 0.04744263863558177]
step 40 accept 34 h 0.04702733793531003 obs [0.01086888267939427, 0.9015241832013984, 0.34761270414729256]
step 50 accept 42 h 0.04702733793531003 obs [0.005947403012322035, 0.7143005319034224, -0.6595370826032335]
step 60 accept 50 h 0.04702733793531003 obs [-0.002277764666593947, 0.33175210590356236, 0.920555062583313]
RESULT {"n":50,"accept":0.86,"max_delta_H":0.8932220338799652,"variance":0.00030655905452374,"linear_variance":0.00024231746561740518,"gauss_nonlinear_variance":0.0001172224415444413,"mean":[0.00044258220195826366,0.3600507183259903,0.1280624200046558],"gauss_mean":[-0.00010620140374853387,0.09047992084670207,0.029070575568037747],"inverse_coefficient":2076.6627603174625,"gauss_inverse":2627.2137286741836}
Gauge transformation and finite-difference derivative assertions passed.
No confidence interval or convergence claim. Large temporal winding phase
excursions occur; reference-dependent sine variance cannot yet distinguish
true transverse screening from winding phase mixing. Next: run multiple
conjugate and toron initial states, integrate both complex quadratures,
use winding-neutral Wilson pair / rectangular loops with endpoint charge
one, finite-size scaling, autocorrelation and uncertainty estimates.

Independent collective-circle calculation (not full Haar marginal):
fix all uniform link angles except first toron winding or one curvature
direction; integrate exp(-S) with total action, compare Gaussian mixture.
Locally completed at least two cases (6,2,kappa=0):
toron minima 4, variance 1.0872692361441061e-05, harmonic mixture variance
1.0872582172583023e-05, reported quadrature relative error 1.10e-11.
curvature minima 4, two equal-depth wells at t=-3pi/2 and t=0:
Wilson mean (0.5000002914480614,-0.5000002913891305),
variance .4999994171626383 vs harmonic mixture .5000013877561873,
quadrature relative error 1.0632988537397502e-11.
Thus single-saddle variance may miss an order-one sector-mixture contribution
even for stiff individual minima. This is a restricted conditional circle,
not evidence for full lattice equilibrium or a photon pole. Other volume
controls were initiated; results not claimed here until completed.

Provenance: AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d;
claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00;
leading Q161 docs/RESEARCH_STATE.md; prior gauge_pole 181642Z public
certificate and matching private checkpoint retrieved; native source Q125
SHA256 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943.
All seven named Dec8 packages materialized, main report openings read;
hidden exchange/native charge report and source read. Manager latest report
191342Z blob 694a2fba09e531083667a8220b50020f3b0faf0e and continuum sibling
183113Z results b1bdaa8a37f20ec8298eb81e27ac17bcb7575f1a read.
Private search returned empty, metadata listing recovered prior checkpoint.
No original files or RH archives changed. No notification candidate.
"""
import sys,runpy,hashlib,json
from pathlib import Path
from itertools import product
import numpy as np
from scipy.linalg import eigh,null_space
from scipy.optimize import minimize

root=Path(sys.argv[1]); src=next(root.rglob('Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'))
print('Q125 sha256',hashlib.sha256(src.read_bytes()).hexdigest(),flush=True)
d=runpy.run_path(str(src)); S=np.asarray(d['S']); axis=d['axis']; eig=np.array([eigh(x)[1][:,1] for x in S]); HR=np.zeros((444,444),complex); HL=HR.copy()
for i,j,_ in d['links']:
    a,b=d['jfield'][i,j]; w=float(a)+np.sqrt(5)*float(b); u=(np.eye(2)+S[i]@S[j])/np.sqrt(2*(1+axis[i]@axis[j]))
    HR[i,j]=1j*w; HL[i,j]=1j*w*np.vdot(eig[i],u@eig[j]); HR[j,i]=HR[i,j].conjugate(); HL[j,i]=HL[i,j].conjugate()
mu=np.r_[eigh(HR,eigvals_only=True),eigh(HL,eigvals_only=True)]**2
assert len(mu)==888 and sum(mu<1e-12)==196; assert abs(sum(mu)-4*(16896+4608*np.sqrt(5)))<1e-7
v=d['v61']; g,g5=v.gamma_matrices(); r=float(v.R_EXACT); M=float(v.M_EXACT); D=np.array(v.DIRECTIONS); I=np.eye(4)
print('spectrum',len(mu),sum(mu<1e-12),sum(mu),flush=True)
F=g5@np.array([(g[a+1]-r*I)/2 if a<3 else (g[0]-I)/16 for a in range(11)])
B=F.conj().transpose(0,2,1); onsite=(3*r+1-M)*g5
pairs=[(1.,6),(2/3,18),(1/3,18)]; assert abs(sum(q*q*c for q,c in pairs)-16)<1e-12
rng=np.random.default_rng(20261208)
star=np.pi*np.array([.75]*3+[-.25+.75*(-sum(b)) for b in product([0,-1],repeat=3)])
tri=[]
for j,b in enumerate(D[3:],3):
    for i in range(3):
        if b[i+1]==-1:
            l=np.flatnonzero(np.all(D==b+D[i],axis=1))[0]; tri.append(np.eye(11)[j]+np.eye(11)[i]-np.eye(11)[l])
C=np.array(tri); assert len(C)==12 and np.max(abs(C@D))==0
assert np.max(abs(C@star-1.5*np.pi))<1e-12
def grid(nt,n):
    shape=np.array([nt,n,n,n]); ids=np.array(list(np.ndindex(*shape))); return shape,ids,2*np.pi*(ids+[.5,0,0,0])/shape
def evals(eu):
    X=onsite+np.einsum('pj,jab->pab',eu,F)+np.einsum('pj,jab->pab',eu.conj(),B)
    return X,np.einsum('pab,pba->p',X,X).real/4
def compressed(k):
    m=k*k*mu; _,ix=np.unique(np.round(m,12),return_inverse=True); w=np.bincount(ix); mm=np.bincount(ix,weights=m)/w; assert np.max(abs(m-mm[ix]))<1e-11
    return mm,w
def obj(A,pD,mm,w):
    val=0.; grad=np.zeros(11)
    for q,c in pairs:
        eu=np.exp(1j*(pD+q*A)); X,E=evals(eu); den=E[:,None]+mm
        if np.min(den)<1e-20: return 1e100,np.zeros(11)
        J=1j*q*(eu[:,:,None,None]*F-eu.conj()[:,:,None,None]*B)
        dE=np.einsum('pab,pjba->pj',X,J).real/2
        val-=2*c*np.mean(np.log(den)@w); grad-=2*c*np.mean(((1/den)@w)[:,None]*dE,axis=0)
    return val,grad
def hessian(A,shape,ids,pD,mm,w,mode):
    k=2*np.pi*np.array(mode)/shape; idx=np.ravel_multi_index(((ids+mode)%shape).T,shape); H=np.zeros((11,11),complex)
    for q,c in pairs:
        eu=np.exp(1j*(pD+q*A)); ev=eu[idx]; X,ex=evals(eu); Y=X[idx]; inv=1/(ex[:,None]+mm); prod=inv*inv[idx]; aa=prod@w; bb=prod@(w*mm); gam=inv@w
        J=1j*q*(F[None]*eu[:,:,None,None]-B[None]*ev.conj()[:,:,None,None]); W=-q*q*(F[None]*eu[:,:,None,None]+B[None]*eu.conj()[:,:,None,None]); T=Y[:,None]@J@X[:,None]
        H+=c*(np.einsum('p,pjab,pkab->jk',aa,T,J.conj(),optimize=True)-np.einsum('p,pjab,pkab->jk',bb,J,J.conj(),optimize=True))/len(ids)
        H[np.diag_indices(11)]-=c*np.einsum('p,pab,pjba->j',gam,X,W)/len(ids)
    assert np.max(abs(H-H.conj().T))<1e-7
    return (H+H.conj().T)/2
def source(k):
    jstar=np.zeros(11,complex)
    for b in range(3,11):
        comp=np.flatnonzero(np.all(D==np.array([2,-1,-1,-1])-D[b],axis=1))[0]
        jstar[b]+=1/16;jstar[comp]+=np.exp(-1j*D[b]@k)/16
    return jstar.conj()
def audit(A,shape,ids,pD,mm,w):
    minval=float('inf'); neg=0; ward=0; zero=0; worst=None; charges=[]; tor=None
    for mode in ids:
        other=(-mode)%shape
        if tuple(mode)>tuple(other):continue
        H=hessian(A,shape,ids,pD,mm,w,mode); k=2*np.pi*mode/shape
        if mode.any():
            gv=1-np.exp(-1j*D@k); ward=max(ward,np.linalg.norm(H@gv)/(np.linalg.norm(H)*np.linalg.norm(gv))); N=null_space(gv.conj()[None]); Hq=N.conj().T@H@N
        else: N=np.eye(11); Hq=H;tor=np.linalg.eigvalsh(Hq).tolist()
        ev=np.linalg.eigvalsh(Hq); mul=1 if np.array_equal(mode,other) else 2
        neg+=int(sum(ev<-1e-6))*mul;zero+=int(sum(abs(ev)<=1e-6))*mul
        if ev[0]<minval: minval=float(ev[0]);worst=mode.tolist()
        if mode[0]*2*shape[1]==mode[1]*shape[0] and mode[1]>0 and not mode[2:].any() and ev[0]>1e-6:
            j=source(k); assert abs(np.vdot(j,gv))<1e-12; b=N.conj().T@j; response=np.vdot(b,np.linalg.solve(Hq,b)).real; charges.append({'mode':mode.tolist(),'alpha_inv_Gaussian':float(4*np.pi/(k[1]**2*response))})
    assert ward<1e-10
    return dict(min=minval,worst=worst,negative=neg,extra_zero=zero,ward=ward,toron_eigenvalues=tor,static=charges)

shape,ids,p=grid(6,2); V=len(ids); pd=p@D.T; mm,w=compressed(.005)
end=(ids[:,None,:]+D)%shape; dst=np.ravel_multi_index(end.transpose(2,0,1),shape); signs=np.where(ids[:,None,0]+D[:,0]>=shape[0],-1,1)
ix=4*np.arange(V)[:,None,None,None]+np.arange(4)[None,None,:,None]; iy=4*dst[:,:,None,None]+np.arange(4)[None,None,None,:]
ix=np.broadcast_to(ix,(V,11,4,4)); iy=np.broadcast_to(iy,(V,11,4,4)); H0=np.kron(np.eye(V),onsite)
def operator(a,q):
    hop=signs[:,:,None,None]*np.exp(1j*q*a)[:,:,None,None]*F
    H=H0.copy(); np.add.at(H,(ix,iy),hop);np.add.at(H,(iy,ix),hop.conj());return H,hop
def direct(a,check_sign=False):
    A=a.reshape(V,11); val=0.;grad=np.zeros_like(A)
    for q,c in pairs:
        H,hop=operator(A,q); assert np.max(abs(H-H.conj().T))<1e-12
        e,U=eigh(H,check_finite=False);den=e[:,None]**2+mm; assert np.min(den)>1e-20
        val-=c*.5*np.sum(np.log(den)@w)/V
        gg=-e*((1/den)@w); G=(U*gg)@U.conj().T
        grad+=c*2*np.real(np.sum(G[iy,ix]*(1j*q*hop),axis=(2,3)))/V
        if check_sign:
            other=eigh(operator(A,-q)[0],eigvals_only=True,check_finite=False)
            assert np.max(abs(np.sort(e**2)-np.sort(other**2)))<1e-9
    return val,grad.ravel()

# Full compact HMC (local experiment, using reconstructed prior source).
A0=np.array([2.356194492559828,-7.068583473705581,-7.068583470399458,8.639379522270634,1.5707960366392353,1.5707960405210404,8.639379519995337,-7.85398190150392,-.7853984437719195,-.78539841621979,-7.853981913937824])
a0=np.tile(A0,(V,1))
def full(a):
 e,g=direct(a.ravel());return V*e,V*g.reshape(V,11)
def metric(mode):
 H=hessian(A0,shape,ids,pd,mm,w,mode); gv=1-np.exp(-1j*D@(2*np.pi*mode/shape))
 if mode.any():H+=np.outer(gv,gv.conj())/np.vdot(gv,gv).real
 return H
H=np.array([metric(mode) for mode in ids]); partner=np.ravel_multi_index(((-ids)%shape).T,shape);assert np.max(abs(H-H[partner].conj()))<1e-7
E,U=np.linalg.eigh(H);assert min(E.ravel())>0
print('metric eigen range',float(min(E.ravel())),float(max(E.ravel())),flush=True)
def mat(a,power):
 y=np.fft.fftn(a.reshape(*shape,11),axes=(0,1,2,3),norm='ortho').reshape(V,11); y=np.einsum('pij,pj->pi',U,np.einsum('pji,pj->pi',U.conj(),y)*E**power); z=np.fft.ifftn(y.reshape(*shape,11),axes=(0,1,2,3),norm='ortho').reshape(V,11);assert np.max(abs(z.imag))<1e-7;return z.real
k=np.array([np.pi,np.pi,np.pi,0]); mode=np.array([3,1,1,0]); phase=np.exp(-1j*ids@k); assert max(abs(phase.imag))<1e-12
b=np.arange(3,11); c=np.array([np.flatnonzero(np.all(D==np.array([2,-1,-1,-1])-D[j],axis=1))[0] for j in b]); stepdst=dst[dst[:,b[0]],c[0]]; assert all(np.array_equal(dst[dst[:,j],l],stepdst) for j,l in zip(b,c))
route=[np.arange(V)]
for _ in range(6):route.append(stepdst[route[-1]])
assert np.array_equal(route[0],route[-1])
def angles(a):
 block=np.stack([a[:,j]+a[dst[:,j],l] for j,l in zip(b,c)],axis=1); return sum(block[r] for r in route[:-1])
ref=angles(a0)
def obs(a):
 W=np.exp(1j*(angles(a)-ref)); X=np.dot(phase.real,W.imag.mean(axis=1)/12)/np.sqrt(V);return np.array([X,float(W.real.mean()),float(W.imag.mean())])
rg=np.random.default_rng(822); vv=rg.normal(size=a0.shape); gauge=rg.normal(size=V); assert np.max(abs(obs(vv)-obs(vv+gauge[:,None]-gauge[dst])))<1e-12
j=source(k); hi=H[np.ravel_multi_index(mode,shape)]; variance=np.vdot(j,np.linalg.solve(hi,j)).real
lin=np.dot(phase, vv@j.conj()).real/np.sqrt(V); actual=obs(a0+1e-6*vv)[0]/1e-6;assert abs(actual-lin)<1e-8
print('linear Wilson variance',variance,'derivative',actual,lin,flush=True)
e0,g0=full(a0); x=a0+.001*rg.normal(size=a0.shape); en,gr=full(x); eg,gg=full(x+gauge[:,None]-gauge[dst]);assert abs(eg-en)<1e-6 and np.linalg.norm(gg-gr)<1e-5
def kin(z):return .5*np.sum(z*mat(z,-1))
def leap(x,en,gr,mom,h,L):
 y=x.copy(); z=mom-h*gr/2
 for j in range(L):
  y=(y+h*mat(z,-1)+3*np.pi)%(6*np.pi)-3*np.pi; ee,g=full(y); z-=h*g*(.5 if j==L-1 else 1)
 return y,ee,g,z
mom=mat(rg.normal(size=x.shape),.5); y,ee,g,z=leap(x,en,gr,mom,.02,3); xx,_,_,zz=leap(y,ee,g,-z,.02,3); rev=np.max(abs((xx-x+3*np.pi)%(6*np.pi)-3*np.pi));assert rev<1e-8;print('reversibility',rev,flush=True)
rows=[]; h=.08
for i in range(60):
 mom=mat(rg.normal(size=x.shape),.5); y,ee,g,z=leap(x,en,gr,mom,h,5); err=ee+kin(z)-en-kin(mom); acc=np.log(rg.random())<-err
 if acc:x,en,gr=y,ee,g
 if i<10:h*=1.08 if acc else .7
 o=obs(x); rows.append([en-e0,err,int(acc),h,*o])
 if i%10==9:print('step',i+1,'accept',sum(r[2] for r in rows),'h',h,'obs',o.tolist(),flush=True)
 np.save('hmc_chain.npy',np.array(rows))
a=np.array(rows)[10:]; control=np.array([obs(a0+mat(rg.normal(size=a0.shape),-.5)) for _ in range(2000)]); cv=float(np.var(a[:,4],ddof=1)); gv=float(np.var(control[:,0],ddof=1)); print('RESULT',json.dumps(dict(n=len(a),accept=float(a[:,2].mean()),max_delta_H=float(max(abs(a[:,1]))),variance=cv,linear_variance=variance,gauss_nonlinear_variance=gv,mean=a[:,4:].mean(axis=0).tolist(),gauss_mean=control.mean(axis=0).tolist(),inverse_coefficient=4*np.pi/(2*np.pi**2*cv) if cv>0 else None,gauss_inverse=4*np.pi/(2*np.pi**2*variance))),flush=True)

# Independent collective-circle experiment, global quadrature of the restricted action.
from scipy.optimize import minimize_scalar
from scipy.integrate import quad_vec
def circle(nt,n,kappa,kind):
 shape,ids,p=grid(nt,n); V=len(ids); pd=p@D.T; mm,w=compressed(kappa)
 base=np.pi*np.array([.75,-2.25,-2.25,2.75,.5,.5,2.75,-2.5,-.25,-.25,-2.5]) if n==2 else D@(3*np.pi*np.ones(4)/(2*shape))
 j=next(j for j in range(3,11) if D[j,1]==-1); l=np.flatnonzero(np.all(D==D[j]+D[0],axis=1))[0]; tri=np.eye(11)[0]+np.eye(11)[j]-np.eye(11)[l]; assert np.max(abs(tri@D))==0
 if kind=='toron': direction=D[:,1]/n; observable=n*np.eye(11)[0]
 else: direction=np.eye(11)[0]; observable=tri
 period=6*np.pi; assert abs(float(observable@direction)-1)<1e-12
 def action(t):
  a=base+t*direction; val=0.
  for q,c in pairs:
   eu=np.exp(1j*(pd+q*a)); h=onsite+np.einsum('pj,jab->pab',eu,F)+np.einsum('pj,jab->pab',eu.conj(),B); E=np.sum(abs(h)**2,axis=(-1,-2))/4; val-=2*c*np.sum(np.log(E[:,None]+mm)@w)
  return val
 assert abs(action(period)-action(0))<1e-6
 mesh=np.linspace(-period/2,period/2,145); vals=np.array([action(x) for x in mesh]); mins=[]
 for i in range(len(mesh)-1):
  if vals[i]<=vals[(i-1)%(len(mesh)-1)] and vals[i]<=vals[i+1]:
   res=minimize_scalar(action,bounds=(mesh[i]-(mesh[1]-mesh[0]),mesh[i]+(mesh[1]-mesh[0])),method='bounded',options={'xatol':1e-11}); x=(res.x+period/2)%period-period/2; e=action(x)
   if not any(abs((x-y[0]+period/2)%period-period/2)<1e-5 for y in mins):mins.append((x,e))
 assert mins; emin=min(e for x,e in mins); points=list(mesh); curvs=[]
 for x,e in mins:
  h=.0002; curv=(action(x+h)+action(x-h)-2*e)/h**2; assert curv>0; curvs.append(curv)
  for a in (-12,-6,-3,-1,0,1,3,6,12):points.append((x+a/np.sqrt(curv)+period/2)%period-period/2)
 points=sorted(set(points)); phase=float(observable@base)
 def integrand(t):
  z=np.exp(1j*(phase+t)); w=np.exp(-(action(t)-emin)); return w*np.array([1,z,z*z],complex)
 result=[]
 for tol in (1e-6,1e-9):
  v,err=quad_vec(integrand,-period/2,period/2,epsabs=tol*1e-3,epsrel=tol,points=points,limit=2000); z=v[1]/v[0]; z2=v[2]/v[0]; var=1-abs(z)**2; assert var>=-1e-10
  result.append((z,z2,var,float(err/abs(v[0]))))
 assert abs(result[0][0]-result[1][0])<1e-6
 lw=np.array([-(e-emin)-.5*np.log(c) for (x,e),c in zip(mins,curvs)]); ww=np.exp(lw-max(lw));ww/=sum(ww); gauss=sum(w*np.exp(1j*(phase+x)-.5/c) for (x,e),c,w in zip(mins,curvs,ww)); z,z2,var,err=result[-1]
 row=dict(nt=nt,n=n,kappa=kappa,kind=kind,minima=len(mins),minimum_locations=[float(x) for x,e in mins],relative_depths=[float(e-emin) for x,e in mins],curvatures=curvs,mean=[z.real,z.imag],variance=var,gaussian_mean=[gauss.real,gauss.imag],gaussian_variance=1-abs(gauss)**2,quadrature_relative_error=err,action_gain=float(action(0)-emin));print('RESULT',json.dumps(row),flush=True)
for k in (0.,.005):
 for nt,n in ((6,2),(8,4)):
  for kind in ('toron','curvature'):circle(nt,n,k,kind)
