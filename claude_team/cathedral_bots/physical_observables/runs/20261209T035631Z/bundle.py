"""
Physical observables 20261209T035631Z: anisotropic and mixed-basis NOV7 quantum trial.
CONDITIONAL construction; local execution, manager independent reproduction requested.
No physical gate closure, RH work, target insertion or fitted coefficients.

Provenance: original NOV7 geometry blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348
research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py.
Read Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, opening RESEARCH_STATE
3e308e61b16e9b270f3ad036d564d14143ebaafd, AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d,
compute guidance 4107762f38fb4e83a1fdc84644a709bf345456b4, seven Dec8 report openings,
prior physical_observables 025324Z, manager 031600Z, source_interactions 032023Z
(08239b9492443120b61f8c970bfbf123957fdaa0). Full historical queue/CI not reconciled.
Previous 025324Z bundle path confirmed. No changes outside dedicated directory.

Derivation: reuse manager's conditional quantum trial, unit stripped NOV7 portal/contact,
canonical quantum time, complex vertex and history fields of charges 1 and 2, fixed
clock holonomy. These are hypotheses, not derived physical kinetics or coupling.
F_i is native face map of orthonormal source-active stiffness mode. For independent
complex Gaussian amplitudes with E|z_ik|^2=1/x_ik, let W_sij=||P_s(F_i .* F_j)||^2.
Conditional history Gaussian centered at the holomorphic quadratic portal divided
by D_sij,kj'=O_s,k+j'^2+v_s,k+j'*(x_ik+x_jj'). The manager's conditional kinetic
gradient cost fixes D. Wick factor 2 for ordered pairs (including coincident pair).
Exact trial energy relative to free vacuum:
E=1/2 sum_ik(x_ik+w_ik^2/x_ik-2w_ik)
 +2 sum_sl(v_sl+O_sl^2/v_sl-2O_sl)
 +sum_sijkj' W_sij*(1/2-1/D)/(N*x_ik*x_jj').
Rebuild active basis by SVD. First reproduce rank-multiplicity common-width optimum.
Diagonalize log-width gradient matrices in each eigenspace:
 2 sum_s,b,k,j' [(-1/2+1/D+v*x_i/D^2)/(N*x_i*x_b)] T_s,b^T T_s,b.
Free gradient scalar within block. Optimize independent extra log scale per active
mode (shared across momenta) plus 48 history widths. Arbitrary SVD basis control.
Two rank-five blocks split 2+3, consistent with common A4 restriction, not SSB.

Second constructive route: mix basis across distinct stiffnesses with common real
orthogonal R while retaining widths and reoptimizing conditional centers via D.
L0=diag(lambda_i), d_i=sum_k 1/x_ik, C_sij=sum_kj'(1/2-1/D)/(N*x_ik*x_jj').
Exact energy change from free potential = sum_i d_i[(R^T L0 R)_ii-lambda_i]/2.
Portal becomes sum_sij C_sij ||P_s((F R)_i .* (F R)_j)||^2.
Derivative wrt FR = 4 sum_sj C_sij (FR)_j .* P_s((FR)_i .* (FR)_j).
Tangent gradient = skew(R^T[(L0 R) diag(d)+F^T dE/d(FR)]).
Geodesic Armijo descent R -> R exp(-step*gradient) preserves orthogonality.
Two starts, analytic tangent gradient independently central-difference checked.
This improves the variational upper bound, not the exact vacuum energy.
Mixed route hits iteration cap at nonzero gradient, no local/global minimum claim.

Actual Q161 normalized fiveplet and hidden complex contraction reconstructed.
Y±=M f^2_l+A± h_l, A-=conj(A+). Full equal-time covariance is conditional
noise A± diag(1/v_l) A±* plus ordered-pair sum with coefficient
2/(N*x_i*x_j) of y±_ij y±_ij*, y±_ij=M(F_i .* F_j)+A± Pb^T(F_i .* F_j)/D.
This retains direct/induced cross covariance; it is not an A5 average. Because
all F/width/center coefficients are real, opposite contractions yield conjugate
covariance matrices. Partial trace over right triplet gives left covariance.
All 24 momenta, both contractions tested. They remain maximally mixed in these
trial states despite anisotropic precision and basis optimization; covariance
under all 12 common proper rotations tested. No physical species assignment,
rank-one physical pole, dynamical Gauss constraint, chiral coupling, hidden
reverse amplitude, absolute charge, physical mass, weak/strong or cosmology closure.
Variational width/rotation coordinates not adjustable Hamiltonian coefficients.
Manager should reproduce, alternate full width optimization with basis rotations,
then calculate neutral connected dynamical correlators with Gauss projection.
Reproduce: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python -u bundle.py nov7.py
Dependencies numpy scipy mpmath. Original geometry prefix only, Delta/eta removed.

Exact final captured stdout (local check.py, code below):
active ranks [5 3 3 5 3 3 3 3] native frequencies [2.         2.38085331 4.         6.         6.30208326 7.40756305
 8.43736443 9.        ] Phi 1.0504497488713938
isotropic energy, gradient 49.48223593186291 9.871884437684386e-08
block log-gradient eigenspectrum 0 [-4.89208706 -4.89208706 -4.46852714 -4.46852714 -4.46852714]
block log-gradient eigenspectrum 1 [-11.89180412 -11.89180412 -11.89180412]
block log-gradient eigenspectrum 2 [-2.5539163 -2.5539163 -2.5539163]
block log-gradient eigenspectrum 3 [-4.89470774 -4.89470774 -1.98707517 -1.98707517 -1.98707517]
block log-gradient eigenspectrum 4 [-0.02842401 -0.02842401 -0.02842401]
block log-gradient eigenspectrum 5 [-0.13114988 -0.13114988 -0.13114988]
block log-gradient eigenspectrum 6 [-0.38093443 -0.38093443 -0.38093443]
block log-gradient eigenspectrum 7 [-0.53078777 -0.53078777 -0.53078777]
split energy, gain, gradient, scales 49.41174057417139 0.07049535769152016 1.318712346161377e-07 [1.00454165 1.00454165 0.99691188 0.99691188 0.99691188 0.99953352
 0.99953352 0.99953352 0.99998261 0.99998261 0.99998261 1.02346781
 1.02346781 0.9840264  0.9840264  0.9840264  0.99999976 0.99999976
 0.99999976 0.99999606 0.99999606 0.99999606 0.99999741 0.99999741
 0.99999741 0.99999659 0.99999659 0.99999659]
split energy, gain, gradient, scales 49.411740574171404 0.07049535769150594 1.3178785561625272e-07 [1.00454165 1.00454165 0.99691188 0.99691188 0.99691188 0.99953352
 0.99953352 0.99953352 0.99998261 0.99998261 0.99998261 1.02346781
 1.02346781 0.9840264  0.9840264  0.9840264  0.99999976 0.99999976
 0.99999976 0.99999606 0.99999606 0.99999606 0.99999741 0.99999741
 0.99999741 0.99999659 0.99999659 0.99999659]
common group covariance max residual 8.02083540908978e-15
split left covariance eig min/max by sorted index [0.33333333 0.33333333 0.33333333] [0.33333333 0.33333333 0.33333333] conjugacy residual 0.0 hidden noise trace min 1.6958765294889706 max five-hidden cross norm 0.0005284930151048769
isotropic left covariance eig min/max [0.33333333 0.33333333 0.33333333] [0.33333333 0.33333333 0.33333333] max change 3.885780586188048e-16
FINAL PASS: conditional trial energy and static generation covariances only
mixed basis initial gradient 4.676140400904784 directional fd error 9.778043874586473e-09
mixed basis initial/final energy 49.41174057417134 47.163036099050814 gain from split 2.248704475120576 iterations 400 grad 0.0033903697330380693
mixed basis initial/final energy 49.488805902791285 47.163043973356366 gain from split 2.2486966008150233 iterations 400 grad 0.003396156336242326
mixed basis group residual 8.979063850939184e-15 left spectra min/max [0.33333333 0.33333333 0.33333333] [0.33333333 0.33333333 0.33333333] source covariance conjugacy 0.0 max cross norm 0.0009282482437550498
SECOND ROUTE PASS: energy descent, not global stationarity or physical vacuum
"""
import sys, hashlib, numpy as np
from pathlib import Path
from scipy.linalg import eigh
from scipy.optimize import minimize
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
assert 'Delta' not in s and 'eta' not in s
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)];lam,U=eigh(K);X=s['C']@s['Plinear'];P=np.array([s['P3'],s['P5']]);Pb=np.column_stack([eigh(p)[1][:,-4:] for p in P]);N=s['N'];clock=2*np.pi*np.arange(N)/N;Phi=N*s['theta']%(2*np.pi)
# Orthogonal source-active subspace in each native stiffness eigenspace.
F=[];V=[];ls=[];groups=[]
for v in np.unique(lam.round(9)):
 u=U[:,abs(lam-v)<1e-7];_,sv,vt=np.linalg.svd(X@u,full_matrices=False);a=u@vt[sv>1e-8].T
 if a.shape[1]:
  groups.extend([len(ls)]*a.shape[1]);ls.append(v);V.append(a);F.append(X@a)
V=np.column_stack(V);F=np.column_stack(F);g=np.array(groups);ls=np.array(ls);A=len(ls);n=len(g);ranks=np.bincount(g);assert np.linalg.norm(F@F.T-X@X.T)<1e-10
w=np.sqrt(ls[:,None]+2*s['r']**2*(1-np.cos(clock-Phi/N)));O=np.sqrt(np.array([18.,16.])[:,None]+2*s['r']**2*(1-np.cos(clock-2*Phi/N))); c=(np.arange(N)[:,None]+np.arange(N)[None,:])%N
print('active ranks',ranks,'native frequencies',ls,'Phi',Phi)
# E = free width costs + ordered Wick portal. All v optimized in common-within-block model.
def weights(F):
 T=np.einsum('fi,fj->fij',F,F);return np.einsum('fij,sfh,hij->sij',T,P,T).clip(0)
def evaluator(W,w,rank):
 m=len(w); aa,bb,kk,ll=np.indices((m,m,N,N));i=(aa*N+kk).ravel();j=(bb*N+ll).ravel();cc=(kk+ll).ravel()%N;h=np.stack([cc,cc+N]);o=O.ravel()[h];wg=(np.broadcast_to(W[:,:,:,None,None],(2,m,m,N,N))/N).reshape(2,-1);wf=w.ravel();rf=np.repeat(rank,N);of=O.ravel()
 def fun(q,detail=False):
  x=wf*np.exp(q[:m*N]);v=of*np.exp(q[m*N:]);xx=x[i];yy=x[j];vv=v[h];D=o**2+vv*(xx+yy);f=wg/(xx*yy);M=.5-1/D
  E=.5*np.dot(rf,x+wf**2/x-2*wf)+2*np.sum(v+of**2/v-2*of)+(f*M).sum()
  gx=.5*rf*(x-wf**2/x);gv=2*(v-of**2/v);fx=f*(-M+vv*xx/D**2);fy=f*(-M+vv*yy/D**2);fv=f*vv*(xx+yy)/D**2
  gx+=np.bincount(i,fx.sum(0),minlength=m*N)+np.bincount(j,fy.sum(0),minlength=m*N);gv+=np.bincount(h.ravel(),fv.ravel(),minlength=2*N)
  if detail:return E,np.r_[gx,gv],x.reshape(m,N),v.reshape(2,N)
  return E,np.r_[gx,gv]
 return fun
W=weights(F);WG=np.zeros((2,A,A))
for a in range(A):
 for b in range(A):WG[:,a,b]=W[:,g==a][:,:,g==b].sum((1,2))
fun=evaluator(WG,w,ranks);sol=minimize(fun,np.zeros((A+2)*N),jac=True,method='L-BFGS-B',options={'ftol':1e-15,'gtol':1e-9,'maxiter':400});assert sol.success
E0,grad,x0,v0=fun(sol.x,True);print('isotropic energy, gradient',E0,max(abs(grad)))
# Gradient matrix of log-width scales, at isotropic x0 and fixed v0.
# C_a = sum_b,s 2 sum_{kl} [(-M+v*x_a/D^2)/(N*x_a*x_b)] T_s,b^*T_s,b.
# Freely orient axes inside each stiffness block along its first variation.
rot=np.eye(n)
for a in range(A):
 ix=np.flatnonzero(g==a);Fa=F[:,ix];C=np.zeros((len(ix),len(ix)))
 for b in range(A):
  Fb=F[:,g==b];xx=x0[a,:,None];yy=x0[b,None,:];vv=v0[:,c];D=O[:,c]**2+vv*(xx+yy);coef=2*np.sum((-.5+1/D+vv*xx/D**2)/(N*xx*yy),axis=(1,2))
  Tb=np.einsum('fi,fj->fij',Fa,Fb);C+=np.einsum('s,fij,sfh,hkj->ik',coef,Tb,P,Tb)
 e,R=eigh(C);rot[np.ix_(ix,ix)]=R;print('block log-gradient eigenspectrum',a,e)
Fr=F@rot;Vr=V@rot
# Allow independent internal widths (one additional log scale per internal axis, shared over all clock modes), reoptimize history widths.
def split(F):
 ff=evaluator(weights(F),w[g],np.ones(n));qbase=np.r_[sol.x[:A*N].reshape(A,N)[g].ravel(),sol.x[A*N:]]
 def fun2(t,detail=False):
  q=qbase+np.r_[np.repeat(t[:n],N),t[n:]];E,G,x,v=ff(q,True)
  if detail:return E,x,v
  return E,np.r_[G[:n*N].reshape(n,N).sum(1),G[n*N:]]
 t=np.zeros(n+2*N);assert abs(fun2(t)[0]-E0)<1e-9
 rng=np.random.default_rng(1209);u=rng.normal(size=len(t));u/=np.linalg.norm(u);h=1e-5;fd=(fun2(t+h*u)[0]-fun2(t-h*u)[0])/(2*h);assert abs(fd-fun2(t)[1]@u)<1e-7
 res=minimize(fun2,t,jac=True,method='L-BFGS-B',options={'ftol':1e-15,'gtol':1e-8,'maxiter':300});assert res.success
 E,x,v=fun2(res.x,True);print('split energy, gain, gradient, scales',E,E0-E,max(abs(res.jac)),np.exp(res.x[:n]));return E,x,v
E,x,v=split(Fr);Ec,xc,vc=split(F);assert E<=E0+1e-9 and Ec<=E0+1e-9
# Actual common proper rotations of all five solids, not an A5 average.
pts=s['points'];faces=s['faces'];C=s['C'];cent=C@pts;base=pts[faces[0]].T;perms=[]
for f in faces:
 for j in range(3):
  R=pts[np.roll(f,j)].T@np.linalg.inv(base);perm=[];off=0;ok=True
  for gg in s['geom'].values():
   p=gg['points'];ds=np.linalg.norm((p@R.T)[:,None,:]-p[None,:,:],axis=2);i=np.argmin(ds,axis=1);ok &= ds[np.arange(len(p)),i].max()<1e-9;perm.extend(i+off);off+=len(p)
  if ok:perms.append(np.eye(50)[:,perm])
assert len(perms)==12
CV=(Vr*(1/x).mean(1))@Vr.T;errs=[np.linalg.norm(R@CV@R.T-CV)/np.linalg.norm(CV) for R in perms];print('common group covariance max residual',max(errs))
# Full generation source from Q161. Y+=M f^2 + Ap h; Y-=conjugate map, not species.
opp=np.argmin(np.linalg.norm(pts[:,None,:]+pts[None,:,:],axis=2),axis=1);L=s['whiten'](pts);L2=eigh((np.eye(12)-np.eye(12)[opp])/2-L@L.T)[1][:,-3:];S=np.einsum('ia,ib->abi',L,L2).reshape(9,12)*np.sqrt(20/3);Oface=np.zeros((20,12,12));J=np.zeros((20,20))
for i,f in enumerate(faces):
 for a,b in zip(f,f[1:]+f[:1]):Oface[i,a,b]=1;Oface[i,b,a]=-1
 for j,h in enumerate(faces):J[i,j]=sum(pts[t]@np.cross(cent[i],cent[j]) for t in set(f)&set(h))
J=np.where(abs(J)<1e-8,0,np.sign(J));H=np.einsum('ia,fij,jb->abf',L,Oface,L2).reshape(9,20)*np.sqrt(2/3);Ap=H@(P[0]-1j*J/np.sqrt(15)@P[1])@Pb;M=S@C.T
# Independent Wick construction of equal-time covariance at each total momentum.
def covs(F,x,v):
 T=np.einsum('fi,fj->fij',F,F).reshape(20,-1);B=Pb.T@T;F5=M@T;res=[];noise=[];cross=[];spect=[]
 for l in range(N):
  mats=[];Vv=v[:,l];o=O[:,l];Hn=np.repeat(1/Vv,4)
  for Amap in [Ap,Ap.conj()]:
   cov=(Amap*Hn)@Amap.conj().T;no=cov.copy();Cv=np.zeros((9,9),complex)
   for k in range(N):
    j=(l-k)%N;xx=x[:,k,None];yy=x[None,:,j];D=(o[:,None,None]**2+Vv[:,None,None]*(xx+yy)).reshape(2,-1);D=np.repeat(D,4,axis=0);mu=B/D;Y=F5+Amap@mu;f=(2/(N*xx*yy)).ravel();cov+=(Y*f)@Y.conj().T;Cv+=(F5*f)@(Amap@mu).conj().T
   assert np.linalg.eigvalsh(cov).min()>0;red=np.einsum('abcb->ac',cov.reshape(3,3,3,3));mats.append(cov);noise.append(np.trace(no).real);cross.append(np.linalg.norm(Cv));spect.append(np.linalg.eigvalsh(red)/np.trace(red).real)
  res.append(np.linalg.norm(mats[1]-mats[0].conj()));
 return np.array(spect),max(res),min(noise),max(cross)
sp,err,no,cr=covs(Fr,x,v);base,err0,_,_=covs(F,x0[g],v0);assert err<1e-9 and err0<1e-9
print('split left covariance eig min/max by sorted index',sp.min(0),sp.max(0),'conjugacy residual',err,'hidden noise trace min',no,'max five-hidden cross norm',cr)
print('isotropic left covariance eig min/max',base.min(0),base.max(0),'max change',np.max(abs(sp-base)))
print('FINAL PASS: conditional trial energy and static generation covariances only')
# Second constructive route: permit the precision eigenbasis to mix different
# native stiffness eigenspaces; retain exact free potential cost of that mixing.
from scipy.linalg import expm
L0=np.diag(ls[g]); inv=(1/x).sum(1);coef=np.zeros((2,n,n))
for k in range(N):
 for j in range(N):
  xx=x[:,k,None];yy=x[None,:,j];l=(k+j)%N;D=O[:,l,None,None]**2+v[:,l,None,None]*(xx+yy)
  coef+=(.5-1/D)/(N*xx*yy)
assert np.max(abs(coef-coef.transpose(0,2,1)))<1e-13
baseportal=np.sum(coef*weights(Fr));basefree=.5*np.dot(np.diag(L0),inv)
def orient(R):
 F1=Fr@R;T=np.einsum('fi,fj->fij',F1,F1);PT=np.einsum('sfh,hij->sfij',P,T)
 val=.5*np.dot(np.diag(R.T@L0@R),inv)-basefree+np.einsum('sij,fij,sfij->',coef,T,PT)-baseportal+E
 dF=4*np.einsum('sij,sfij,fj->fi',coef,PT,F1);G=(L0@R)*inv+Fr.T@dF
 Q=R.T@G;Q=(Q-Q.T)/2
 return val,Q
rng=np.random.default_rng(811);J0=rng.normal(size=(n,n));J0=(J0-J0.T)/2;J0/=np.linalg.norm(J0);h=1e-5
fd=(orient(expm(h*J0))[0]-orient(expm(-h*J0))[0])/(2*h);e0,G=orient(np.eye(n));assert abs(fd-np.sum(G*J0))<1e-7 and abs(e0-E)<1e-10
print('mixed basis initial gradient',np.linalg.norm(G),'directional fd error',abs(fd-np.sum(G*J0)))
best=None
for start in [np.eye(n),expm(.15*J0)]:
 R=start;val,G=orient(R);initial=val;step=.05
 for it in range(400):
  gn=np.linalg.norm(G)
  if gn<1e-7:break
  for bt in range(25):
   Rn=R@expm(-step*G);vn,Gn=orient(Rn)
   if vn<=val-1e-4*step*gn**2+1e-13:break
   step*=.5
  else:break
  R,val,G=Rn,vn,Gn;step=min(step*1.3,.2)
 print('mixed basis initial/final energy',initial,val,'gain from split',E-val,'iterations',it+1,'grad',np.linalg.norm(G))
 assert np.linalg.norm(R.T@R-np.eye(n))<1e-10 and val<=initial+1e-10
 if best is None or val<best[0]:best=(val,R)
val,R=best;V1=Vr@R;CV1=(V1*(1/x).mean(1))@V1.T;covmax=max(np.linalg.norm(p@CV1@p.T-CV1)/np.linalg.norm(CV1) for p in perms);sp1,err1,no1,cr1=covs(Fr@R,x,v);assert err1<1e-9
print('mixed basis group residual',covmax,'left spectra min/max',sp1.min(0),sp1.max(0),'source covariance conjugacy',err1,'max cross norm',cr1)
print('SECOND ROUTE PASS: energy descent, not global stationarity or physical vacuum')
