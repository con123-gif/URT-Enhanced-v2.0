"""Conditional full-momentum positive transfer. Python NumPy SciPy.
Usage: python certificate.py v61.py nov7.py previous_certificate.py
"""
import sys,hashlib,itertools
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.sparse.linalg import eigsh,LinearOperator
from numpy.polynomial.hermite import hermgauss
old=Path(sys.argv[3]).read_bytes();blob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
assert blob(old)=='13f79043bf777a6e70137558d3d87a6628e1142f'
s=old.decode();ns={};exec(s.split('rng=np.random.default_rng(8)')[0],ns)
exec(s[s.index('nov=Path(sys.argv[2])'):s.index('# Mean field:')],ns)
slab=ns['slab'];v=ns['v'];gams,_=v.gamma_matrices();r=float(v.R_EXACT);sv=ns['sval'][0];kap=ns['kappa'];quart=ns['l3']
print('native input r,s,kap,l',r,sv,kap,quart)
def onebody(L,q,h):
 p=2*np.pi*(np.arange(L)+.5)/L;U=np.exp(1j*np.arange(L)[:,None]*p)/np.sqrt(L);profile=np.cos(2*np.pi*np.arange(L)/L);profile/=np.linalg.norm(profile)
 S=U.conj().T@(np.sin(q*profile)[:,None]*U);C=U.conj().T@((1-np.cos(q*profile))[:,None]*U)
 return np.kron(np.diag(np.sin(p)),gams[0])+np.kron(S,gams[1])+np.kron(np.eye(L)*sv*h*h,gams[2])+np.kron(r*(np.diag(1-np.cos(p))+C),gams[3])
def occ(n,sector,i,a):
 if sector==1:return np.r_[np.arange(n),n+a]
 if sector==-1:return np.delete(np.arange(n),i)
 if i<0:return np.arange(n)
 return np.where(np.arange(n)==i,n+a,np.arange(n))
def direct(O,n,sector,li,la,ri,ra):
 return np.array([[np.linalg.det(O[np.ix_(occ(n,sector,i,a),occ(n,sector,j,b))]) for j,b in zip(ri,ra)] for i,a in zip(li,la)])
def single_overlap(A,B,li,la,ri,ra):
 n=A.shape[1]//2;O=A.conj().T@B;M=O[:n,:n];U=O[n:,:n];V=O[:n,n:];X=O[n:,n:];det=np.linalg.det(M)
 if np.linalg.cond(M)>1e6:return direct(O,n,0,li,la,ri,ra)
 I=np.linalg.inv(M);P=U@I;Q=I@V;R=X-U@Q
 out=np.empty((len(li),len(ri)),complex);out[0,0]=1
 out[1:,0]=P[la[1:],li[1:]];out[0,1:]=Q[ri[1:],ra[1:]]
 out[1:,1:]=out[1:,0,None]*out[None,0,1:]+I[ri[None,1:],li[1:,None]]*R[la[1:,None],ra[None,1:]]
 return det*out
def basis(e,sector,cap):
 n=len(e)//2;ground=sum(e[:n]);
 if sector==0:
  i,a=np.indices((n,n));i=i.ravel();a=a.ravel();d=e[n+a]-e[i];order=np.argsort(d,kind='stable');order=order[d[order]<=d[order[min(cap,len(d))-1]]+1e-10] if cap else order[:0]
  return np.r_[-1,i[order]],np.r_[-1,a[order]],np.r_[ground,ground+d[order]]
 if sector==1:return np.full(n,-1),np.arange(n),ground+e[n:]
 return np.arange(n),np.full(n,-1),ground-e[:n]
e,A=eigh(onebody(4,.41,.32));f,B=eigh(onebody(4,-.63,.17));li,la,_=basis(e,0,64);ri,ra,_=basis(f,0,64);O=single_overlap(A,B,li,la,ri,ra);ref=direct(A.conj().T@B,8,0,li,la,ri,ra);err=np.max(abs(ref-O));assert err<1e-10;print('minor identities',O.size,err)
def joint(L,ng,nh,cap,sector):
 k=2*np.pi/L;A,E,B,*_=slab(np.array([k,0,0]));aa=float(np.trace((A+E)/2).real/2);jj=float(-np.trace(B).real/2);ag=np.sqrt(aa*aa-jj*jj);assert jj>0
 z,w=hermgauss(ng);q=z/np.sqrt(ag);wq=w*np.exp(z*z)/np.sqrt(ag);Kg=np.sqrt(wq[:,None]*wq[None,:])*np.exp(-aa*(q[:,None]**2+q[None,:]**2)/2+jj*q[:,None]*q[None,:]);
 if nh==1:h=np.zeros(1);Kh=np.ones((1,1))
 else:
  z,w=hermgauss(nh);ah=L*(1+kap/2);jh=L;al=np.sqrt(ah*ah-jh*jh);h=z/np.sqrt(al);wh=w*np.exp(z*z)/np.sqrt(al);Kh=np.sqrt(wh[:,None]*wh[None,:])*np.exp(-ah*(h[:,None]**2+h[None,:]**2)/2+jh*h[:,None]*h[None,:]-L*quart*(h[:,None]**4+h[None,:]**4)/2)
 K=np.kron(Kg,Kh);assert np.linalg.eigvalsh(K)[0]>-1e-12
 Q=np.repeat(q,nh);HH=np.tile(h,ng);nodes=[];off=[0];n=2*L
 for a,b in zip(Q,HH):
  e,U=eigh(onebody(L,a,b));assert np.max(abs(e+e[::-1]))<1e-10
  i,j,energy=basis(e,sector,cap);nodes.append((U,i,j,energy));off.append(off[-1]+len(i))
 shift=sum(eigh(onebody(L,0,0),eigvals_only=True)[:n]);dim=off[-1];mat=np.zeros((dim,dim),complex)
 for x,(U,i,a,ee) in enumerate(nodes):
  sx=slice(off[x],off[x+1]);wx=np.exp(-(ee-shift)/2)
  for y in range(x+1):
   V,j,b,ff=nodes[y];sy=slice(off[y],off[y+1]);wy=np.exp(-(ff-shift)/2)
   if x==y:O=np.eye(len(i))
   elif sector==0:O=single_overlap(U,V,i,a,j,b)
   else:O=direct(U.conj().T@V,n,sector,i,a,j,b)
   block=K[x,y]*wx[:,None]*O*wy[None,:];mat[sx,sy]=block;mat[sy,sx]=block.conj().T
 assert np.linalg.norm(mat-mat.conj().T)<1e-10
 nev=min(16,dim-1) if sector==0 else 1;rg=np.random.default_rng(42);ev,U=eigsh(mat,k=nev,which='LA',tol=1e-11,v0=rg.normal(size=dim));ix=np.argsort(ev)[::-1];ev=ev[ix];U=U[:,ix];assert ev[-1]>0
 assert np.linalg.norm(mat@U[:,0]-ev[0]*U[:,0])/ev[0]<1e-8
 if sector==0:
  obs=[]
  for X in (Q,HH):
   x=np.repeat(X,np.diff(off));v0=x*U[:,0];v0-=U[:,0]*np.vdot(U[:,0],v0);var=np.vdot(v0,v0).real
   if var<1e-14:obs.append((var,[]));continue
   u0=U[:,0]
   def mv(a):
    b=a-u0*np.vdot(u0,a);b=mat@b;return b-u0*np.vdot(u0,b)
   op=LinearOperator((dim,dim),matvec=mv,dtype=complex);ee,V=eigsh(op,k=min(16,dim-2),which='LA',tol=1e-10,v0=v0);amp=abs(V.conj().T@v0)**2;peaks=sorted((float(-np.log(z/ev[0])),float(a)) for z,a in zip(ee,amp) if z>0 and a>1e-7)
   obs.append((float(var),peaks[:4]))
  print('neutral',L,ng,nh,cap,'dim',dim,'lambda',ev[0],'bare photon',np.arccosh(aa/jj),'insertions',obs,flush=True)
 return ev[0]
for L,ng,nh,cap in [(4,7,1,0),(4,7,1,64),(4,11,1,64),(8,7,1,64),(8,7,1,256),(8,11,1,256),(4,7,3,64),(4,9,5,64)]:
 l0=joint(L,ng,nh,cap,0);lp=joint(L,ng,nh,cap,1);lm=joint(L,ng,nh,cap,-1);err=abs(np.log(lp/lm));assert err<1e-8
 print('addition/removal',L,ng,nh,cap,-np.log(lp/l0),-np.log(lm/l0),'symmetry',err,flush=True)
print('ALL ASSERTIONS PASSED')
