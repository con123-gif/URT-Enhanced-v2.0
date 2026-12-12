# Independent matrix solution of first-loop stopping law; analytic charge continuity.
import sys
from control import *
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
adj=[tuple(map(int,np.flatnonzero(row))) for row in face_adj]
paths=[(0,)];idx={(0,):0}
for p in paths:
 for v in adj[p[-1]]:
  if v not in p:
   q=p+(v,);idx[q]=len(paths);paths.append(q)
n=len(paths);ii=[];jj=[];vv=[];rhs=np.zeros((n,2));rhs[:,0]=3
for i,p in enumerate(paths):
 ii.append(i);jj.append(i);vv.append(3)
 for v in adj[p[-1]]:
  if len(p)>1 and v==p[-2]:j=idx[p[:-1]]
  elif v not in p:j=idx[p+(v,)]
  else:
   rhs[i,1]+=int(len(p)-p.index(v)==5);continue
  ii.append(i);jj.append(j);vv.append(-1)
A=coo_matrix((vv,(ii,jj)),shape=(n,n)).tocsc();sol=spsolve(A,rhs)
print('independent sparse first cycle',n,sol[0], 'residual',np.max(abs(A@sol-rhs)))
assert np.max(abs(sol[0]-[2929649/130829,966605/1569948]))<1e-10
M=effects(True);s=setup(2,M);rng=np.random.default_rng(771)
for arr in s[:6]:arr[:]+=.03*(rng.normal(size=arr.shape)+1j*rng.normal(size=arr.shape))
s[6][:]+=rng.normal(size=24);s[7][:]=rng.normal(size=24)
reset(s,M)
z,v,y,u,d,w,t,e,res=s;_,(gz,gy,gd,J,gr),js,jf,jd=calc(s,M)
_,jz,_=links(z,t,1);_,jy,_=links(y,t,2);_,jdet,_=links(d,t,2)
qzdot=-pair(z,gz).imag;qydot=-2*pair(y,gy).imag;qddot=-2*pair(d,gd).imag
errz=np.max(abs(qzdot-(-js+np.roll(jz,1)-jz)))
erry=np.max(abs(qydot-(js-jd.sum(axis=1)+np.roll(jy,1)-jy)))
errd=np.max(abs(qddot-(jd.sum(axis=1)+np.roll(jdet,1)-jdet)))
residual=qzdot+qydot+qddot
for (b,p),g in zip(res,gr):residual-=2*pair(b,g).imag
print('continuity source, hidden, detector, full',errz,erry,errd,np.max(abs(residual+J-np.roll(J,1))))
assert max(errz,erry,errd,np.max(abs(residual+J-np.roll(J,1))))<1e-12
