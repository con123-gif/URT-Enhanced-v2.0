# Replay fluct.py first, then independent algebraic interval certificate of Berry rank.
import runpy,sys
from pathlib import Path
import numpy as np
from scipy.linalg import qr
import mpmath as mp
z=runpy.run_path(str(Path(__file__).with_name('fluct.py'))); globals().update({k:v for k,v in z.items() if not k.startswith('__')})
from mpmath import iv
iv.dps=45
rt=iv.sqrt(5); phi=(1+rt)/2
# Axes from original Q124 algebraic coefficients, NOT the floating eigenvectors.
ac=[]; ts=[]; norms=[]
for mask in d['masks']:
 a=[int(x)+int(y)*phi for x,y in d['charge']['Wcoef'][mask]]
 norm=iv.sqrt(sum(x*x for x in a)); a=[x/norm for x in a]; ac.append(a)
 x,y,zz=a
 t=[(1+zz,iv.mpf(0)),(x,y)] if float(zz.mid)>=0 else [(x,-y),(1-zz,iv.mpf(0))]
 ts.append(t); norms.append(iv.sqrt(sum(r*r+s*s for r,s in t)))
ph=[]
for i,j,_ in links:
 r=sum(a*c+b*f for (a,b),(c,f) in zip(ts[i],ts[j])); s=sum(a*f-b*c for (a,b),(c,f) in zip(ts[i],ts[j]))
 scale=iv.sqrt(2/(1+sum(a*b for a,b in zip(ac[i],ac[j]))))/(norms[i]*norms[j]); ph.append((r*scale,s*scale))
phn=np.array([complex(float(r.mid),float(s.mid)) for r,s in ph]); assert max(abs(abs(phn)-1))<1e-12
# Q(sqrt5) integer numerator pairs for F and J (denominator 2*D^4).
# Safe exact int64: every intermediate multiplication checked by global max bounds.
def mul(u,v):
 a,b=u;c,f=v
 assert 6*max(abs(a).max(),abs(b).max())*int(max(abs(c).max(),abs(f).max()))<2**63
 return a*c+5*b*f,a*f+b*c
def jpair(u,v):
 a,b=u;c,f=v
 A=a[ii]@W;B=b[ii]@W
 assert 120*int(max(abs(A).max(),abs(B).max()))*int(max(abs(c).max(),abs(f).max()))<2**63
 rr,ss=mul((A,B),(c[jj],f[jj]));return rr.sum(axis=1),ss.sum(axis=1)
def plus(*vs):return tuple(sum(v[k] for v in vs) for k in (0,1))
U=(words@Ca.T,words@Cb.T);F0=mul(U,U); pairs=[jpair(F0,F0)]
first=[];second=[];third=[]
for a in range(12):
 b=(Ca[:,a],Cb[:,a]); f1=tuple(2*x for x in mul(U,b)); f2=tuple(np.broadcast_to(x,U[0].shape) for x in mul(b,b))
 first.append(plus(jpair(f1,F0),jpair(F0,f1)))
 second.append(plus(jpair(f2,F0),jpair(f1,f1),jpair(F0,f2)))
 third.append(plus(jpair(f2,f1),jpair(f1,f2)))
pairs+=first+second # sufficient? see exact and numerical ranks
Den=2*int(D)**4
arr=[(a+np.sqrt(5)*b)/Den for a,b in pairs]
print('base+first exact vanished rows',np.where(sum(np.sum(np.abs(mat(v)),axis=1) for v in arr[:13])<1e-10)[0].size,flush=True)
print('base+first+pure second R/L numerical minima',*[eigvalsh(sum(h.conj().T@h for h in [mat(v,p) for v in arr]))[0] for p in (None,phn)],flush=True)
# rank witness with selected rows of the exact coefficient stack (not using Gram inverse).
T=np.vstack([mat(v,phn) for v in arr]); _,_,perm=qr(T.conj().T,pivoting=True,mode='economic'); select=perm[:N]; T0=T[select]; del T
inv=np.linalg.inv(T0); L=2**20
Rr=np.rint(inv.real*L).astype(np.int64); Ri=np.rint(inv.imag*L).astype(np.int64)
Tr=np.rint(T0.real*L).astype(np.int64); Ti=np.rint(T0.imag*L).astype(np.int64)
# Verify EVERY selected row using interval algebraic entries; structural zeros exact.
edgeby=[[] for _ in range(N)]
for k,(i,j,_) in enumerate(links):edgeby[i].append((j,k,1));edgeby[j].append((i,k,-1))
maxerr=iv.mpf(0); cnt=0
for row,srow in enumerate(select):
 block,i=divmod(int(srow),N); a,b=pairs[block]; allowed=set()
 for j,k,sgn in edgeby[i]:
  allowed.add(j); q=(int(a[k])+int(b[k])*rt)/Den;r,s=ph[k]
  # H_ij=i J phase; H_ji=conjugate
  err=abs(-q*s-iv.mpf(int(Tr[row,j]))/L)+abs(sgn*q*r-iv.mpf(int(Ti[row,j]))/L)
  assert err.b < iv.mpf(2)/L
  if err.b>maxerr.b:maxerr=err
  cnt+=1
 assert not np.any(Tr[row,[j for j in range(N) if j not in allowed]]) and not np.any(Ti[row,[j for j in range(N) if j not in allowed]])
# Exact integer product, overflow bound checked. Use l1 complex norm, no floating inverse claim.
assert 2*N*int(max(abs(Rr).max(),abs(Ri).max()))*int(max(abs(Tr).max(),abs(Ti).max()))<2**63
Er=L*L*np.eye(N,dtype=np.int64)-Rr@Tr+Ri@Ti; Ei=-Rr@Ti-Ri@Tr
res=int(max(np.sum(abs(Er)+abs(Ei),axis=1))); norm=int(max(np.sum(abs(Rr)+abs(Ri),axis=1))); degree=max(map(len,edgeby))
# ||R||_inf <= norm/L, ||error||_inf <= 2 degree/L.
num=res+2*degree*norm; assert num<L*L
print('exact Berry invertibility certificate',dict(N=N,entries=cnt,degree=degree,res_num=res,norm_num=norm,error_bound_num=num,den=L*L,ratio=num/L**2),flush=True)
# exact modular rank using pure second only, reinitialize basis
basis.clear();
for a,b in pairs: add((a+244*b)%1009)
print('R modular base+first+pure second rank',len(basis),flush=True); assert len(basis)==N
print('certified common-kernel absence for BOTH chiral families, base+first+pure second',flush=True)
