import numpy as np
from itertools import product, combinations
from collections import Counter
from scipy.linalg import eigh
from scipy.optimize import minimize
np.set_printoptions(precision=10,suppress=True)
phi=(1+np.sqrt(5))/2
v=np.array([(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)])
edges=[(i,j) for i,j in combinations(range(12),2) if abs(np.sum((v[i]-v[j])**2)-4)<1e-10]
faces=[f for f in combinations(range(12),3) if all(e in edges for e in combinations(f,2))]
C=np.array([[int(i in f) for i in range(12)] for f in faces]); L=3*np.eye(20)-np.array([[int(len(set(f)&set(g))==2) for g in faces] for f in faces]); Ph=np.eye(20)-C@np.linalg.solve(C.T@C,C.T); P3=Ph@(5*np.eye(20)-L)/2; P5=Ph-P3
K=(np.linalg.norm(v[:,None]+v[None,:],axis=2)<1e-10).astype(float); P=v@np.linalg.solve(v.T@v,v.T); Pl=P+(np.eye(12)+K)/2-np.ones((12,12))/12; Pp=(np.eye(12)-K)/2-P
words=np.array(list(product((-1,1),repeat=12))); E=sum(words[:,i]*words[:,j] for i,j in edges); M=words.sum(1); cost=E-phi*abs(M); g=words[abs(cost-cost.min())<1e-10]; assert len(g)==60; g=g[g.sum(1)==4]; assert len(g)==30
F=(g@Pl.T@C.T)**2; H3=F@P3; H5=F@P5; n3=np.sum(H3**2,1); n5=np.sum(H5**2,1); assert np.ptp(n3)<1e-10 and np.ptp(n5)<1e-10
# A5 orbit check: map oriented triangular frames; no external group data.
f0=faces[0]; A=v[list(f0)].T; rots=[]
for f in faces:
 for k in range(3):
  B=v[list(f[k:]+f[:k])].T; R=B@np.linalg.inv(A)
  if np.linalg.det(R)<0: B=B[:,[0,2,1]]; R=B@np.linalg.inv(A)
  dist=np.linalg.norm((v@R.T)[:,None]-v[None,:],axis=2); p=dist.argmin(1); assert dist.min(1).max()<1e-10; rots.append(p)
assert len({tuple(p) for p in rots})==60
assert len({tuple(g[0][np.argsort(p)]) for p in rots})==30
# Exact equality classes numerically checked against separation gap.
def classes(H, rays=False):
 D=H@H.T/np.sqrt(np.sum(H**2,1)[:,None]*np.sum(H**2,1)[None,:]); D=abs(D) if rays else D
 return Counter(np.sum(D>1-1e-10,axis=1)),float(np.max(D[D<1-1e-10]))
print('ground orbit',len(g),'norm squares',n3[0],n5[0]); print('P3 vector/ray classes',classes(H3),classes(H3,True)); print('joint ray classes',classes(np.c_[H3,H5],True))
# NOV7 charge-two inverse on 24-clock, with only original unweighted P3 source.
N=24; r=np.pi/np.e; theta=2*np.pi/phi**2; k=2*np.pi*np.arange(N)/N; lam=2-2*np.cos(k-2*theta); a=18+r*r*lam; m=np.argmin(a); G=np.exp(1j*np.arange(N)[:,None]*k[None,:])/np.sqrt(N); A=(G*a)@G.conj().T; inv=(G/a)@G.conj().T; w=G[:,m]*np.sqrt(N); bound=N*n3[0]/a[m]
# Max Q = h* A^-1 h; true nonlinear reduced action includes -Q/2.
def Q(H):return np.vdot(H,inv@H).real
H=w[:,None]*H3[0]; assert abs(Q(H)-bound)<1e-10
print('clock winding, lowest/second eigenvalues, max Q',m,a[m],np.sort(a)[1],bound)
# Full H64 embedding check, energy elimination versus complete history.
pairs=[]; left=set(range(12))
while left:
 i=min(left); j=int(K[i].argmax()); pairs.append((i,j)); left-={i,j}
occ=np.zeros((64,20)); Hb=15*np.eye(64)
for x in range(64):
 chosen={p[(x>>i)&1] for i,p in enumerate(pairs)}
 occ[x]=[set(f)<=chosen for f in faces]
 for i,j in combinations(range(6),2):Hb[x,x^(1<<i)^(1<<j)]=-1
U=occ@Ph/np.sqrt(2); assert np.linalg.norm(U.T@U-Ph)<1e-10; assert np.linalg.norm(Hb@U@P3-18*U@P3)<1e-10
Y=inv@H@U.T; b=H@U.T; clock=A-18*np.eye(N); direct=(np.vdot(Y,Y@Hb)+np.vdot(Y,clock@Y)).real/2-np.vdot(Y,b).real; assert abs(direct+bound/2)<1e-10
# Local single-site domain-defect excitation; optimize all phases with fixed words.
rng=np.random.default_rng(190); penalties=[]
for j in range(1,len(g)):
 h=H3[np.r_[j,np.zeros(N-1,int)]]
 def fun(z):return -Q(np.exp(1j*z[:,None])*w[:,None]*h)
 res=minimize(fun,np.zeros(N),method='BFGS',options={'gtol':1e-7}); penalties.append((bound+res.fun)/2)
print('one-site optimized domain cost min/max',min(penalties),max(penalties),'zero count',sum(abs(x)<1e-8 for x in penalties)); print('full history elimination residual',abs(direct+bound/2))
# Rank-one poles of declared full Q161 local Y; pure selected states, not averaged.
B=eigh(P)[1][:,-3:]; D=eigh(Pp)[1][:,-3:]; Ys=np.einsum('vi,xv,vj->xij',B,F@C,D); Uu,s,Vh=np.linalg.svd(Ys); R=np.einsum('xik,xjk->xkij',Uu,Uu); avg=R.mean(0); assert np.max(abs(avg-np.eye(3)[None]/3))<1e-10; assert np.max(abs(np.trace(R,axis1=2,axis2=3)-1))<1e-10
print('singulars',s[0]);print('selected residues in left eigenbasis',np.diagonal(R[0]@R[0],axis1=1,axis2=2).sum(1)); print('A5 average residue error',np.max(abs(avg-np.eye(3)[None]/3)))
# Distinct charge effects in conditional charge-q probe on SAME native clock (q from Q96).
# Probe is not native NOV7 charge-one cochain or charge-two history field.
# Use integer primitive charge units q=0,1,2,3; link angle theta/3 ensures q/3.
for q in (0,1,2,3):
 a_q=r*r*(2-2*np.cos(k-q*theta/3)); j=int(a_q.argmin()); out=np.sqrt(s[0]**2+a_q[j]); print('probe primitive q',q,'winding',j,'pole candidates',out,'ratios',out[2]/out[1],out[1]/out[0])
# control: q=0 and flat links must recover original singular values; no free scale fitted.
print('PASS')
# Parent charge-one clock, using isometric NOV7 lift x=P_l s -> Eglobal Iico^T s.
# Only clock term of parent retained, not full all-five potential.
X=g@Pl.T; nx=np.sum(X**2,1); assert np.ptp(nx)<1e-10
l1=2-2*np.cos(k-theta); m1=int(l1.argmin()); w1=G[:,m1]*np.sqrt(N); assert m==2*m1%N
print('parent vector/ray classes',classes(X),classes(X,True),'norm square',nx[0]); print('parent winding/min/gap',m1,l1[m1],np.sort(l1)[1]-l1[m1]); print('parent clock energy min',N*nx[0]*r*r*l1[m1]/2)
# Equalities: parent charge-one clock forces all X on same ray; no ray duplicates.
# Exact separation of full source using Q(s)=s^T Pl t over Q(sqrt5).
import sympy as sp
vv=sp.Matrix([(0,a,b*(1+sp.sqrt(5))/2) for a,b in product((-1,1),repeat=2)]+[(a,b*(1+sp.sqrt(5))/2,0) for a,b in product((-1,1),repeat=2)]+[(a*(1+sp.sqrt(5))/2,0,b) for a,b in product((-1,1),repeat=2)])
PP=sp.simplify(vv*(vv.T*vv).inv()*vv.T+(sp.eye(12)+sp.Matrix(K.astype(int)))/2-sp.ones(12)/12)
S=sp.Matrix(g.tolist()); XX=(S*PP*S.T).applyfunc(sp.expand); sq=XX[0,0]; assert all(XX[i,i]==sq for i in range(30)); assert all(XX[i,j]!=sq and XX[i,j]!=-sq for i in range(30) for j in range(i)); print('exact parent ray distinctness',30,'norm square',sq)
# One-site defect rigorous lower bound from projection on lowest clock mode, valid for all phases.
# For h fixed except one site, ||P_min H||^2 <= ((N-1)^2+1+2(N-1)|dot|)/N.
corr=abs(X[1:]@X[0])/nx[0]; parent_bound=r*r*(np.sort(l1)[1]-l1[m1])*(N-1)/N*nx[0]*(1-corr)
print('all-phase domain energy lower bound parent min/max',parent_bound.min(),parent_bound.max())
# Hessian phase stability of joint clock functional at aligned history. h phase=2 parent phase.
# analytic parent eigenvalue 2 r² ||X||² cos(k_m1-theta)(1-cos(k)),
# h inverse term Hessian 4 ||h||² [inv(m)-(.5(inv(m+j)+inv(m-j)))].
parent_hess=r*r*nx[0]*np.cos(k[m1]-theta)*(2-2*np.cos(k)); bspec=1/a; j=np.arange(N); hist_hess=4*n3[0]*(bspec[m]-(bspec[(m+j)%N]+bspec[(m-j)%N])/2); Hess=parent_hess+hist_hess
assert abs(Hess[0])<1e-12 and min(Hess[1:])>0
print('joint phase Hessian min positive/max',min(Hess[1:]),max(Hess))
# Independently check a Hessian directional second difference.
z=rng.normal(size=N); z-=z.mean(); z/=np.linalg.norm(z)
def energy(z):
 xx=w1[:,None]*np.exp(1j*z[:,None])*X[0]; hh=w[:,None]*np.exp(2j*z[:,None])*H3[0]; return r*r*np.sum(abs(np.roll(xx,-1,axis=0)-np.exp(1j*theta)*xx)**2)/2-Q(hh)/2
analytic=np.sum(abs(G.conj().T@z)**2*Hess); d=1e-3; fd=(energy(d*z)+energy(-d*z)-2*energy(np.zeros_like(z)))/d**2; assert abs(analytic-fd)<1e-5; print('phase FD / analytic',fd,analytic,'abs error',abs(fd-analytic)); print('JOINT PASS')
