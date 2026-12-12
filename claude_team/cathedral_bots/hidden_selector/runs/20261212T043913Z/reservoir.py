import sys, hashlib, itertools as it, numpy as np
from pathlib import Path
from scipy.linalg import eigh
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import expm_multiply
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha256(raw).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
ns={};exec('\n'.join(x for x in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not x.startswith(('Delta=','eta='))),ns)
ix=np.concatenate([np.arange(v['offset'],v['offset']+v['V']) for v in ns['geom'].values()]);K=(ns['D']@ns['D']+ns['Cbridge'])[np.ix_(ix,ix)]; w,U=eigh(K);R=ns['C']@ns['Plinear']; Q=np.column_stack([eigh(ns['P'+str(s)])[1][:,-4:] for s in [3,5]])
bands=[]
for val in np.unique(np.round(w,9)):
 v=U[:,abs(w-val)<1e-7]; a,s,_=np.linalg.svd(R@v,full_matrices=False); active=s>1e-9
 if active.any():bands.append((float(w[abs(w-val)<1e-7].mean()),a[:,active]*s[active]))
sel=[next((l,b) for l,b in bands if b.shape[1]==d) for d in (3,5)];N=ns['N'];r=ns['r'];theta=ns['theta'];k=int(np.argmin(1-np.cos(theta-2*np.pi*np.arange(N)/N)));t=2*k%N
A=np.column_stack([b for l,b in sel]); om=np.sqrt(np.repeat([l for l,b in sel],[3,5])+2*r*r*(1-np.cos(theta-2*np.pi*k/N))); hh=np.sqrt(np.repeat([18.,16.],4)+2*r*r*(1-np.cos(2*theta-2*np.pi*t/N)))
T=np.einsum('fa,fi,fj->aij',Q,A,A);T/=np.sqrt(N*om[None,:,None]*om[None,None,:]); T[abs(T)<1e-12]=0
print('bands',[(round(l,10),b.shape[1]) for l,b in sel],'windings',k,t,'tensor norm2',np.sum(T*T,axis=(1,2)).round(10),flush=True)
# A4 rotations act on face centres, induced hidden and retained band coordinates.
fc=np.array([ns['points'][f].mean(axis=0) for f in ns['faces']]); S=np.zeros((8,8)); cov=0.
for shift in range(3):
 for signs in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]:
  dst=np.roll(fc,shift,axis=1)*signs; dist=np.linalg.norm(dst[:,None]-fc[None,:],axis=-1); perm=dist.argmin(axis=1); assert dist[np.arange(20),perm].max()<1e-10
  P=np.zeros((20,20));P[perm,np.arange(20)]=1; D=Q.T@P@Q; V=np.linalg.pinv(A)@P@A; S+=D/12
  cov=max(cov,np.linalg.norm(P@Q-Q@D),np.linalg.norm(P@A-A@V),np.linalg.norm(np.einsum('aij,ip,jq->apq',T,V,V)-np.einsum('ab,bij->aij',D,T)))
assert cov<1e-10 and np.linalg.norm(S@S-S)<1e-10
print('A4 covariance residual',cov,'singlet ranks',np.trace(S[:4,:4]),np.trace(S[4:,4:]),flush=True)
charges=np.repeat([1,-1,2,-2],8); energies=np.r_[om,om,hh,hh]; nmode=32

def act(st,i,cr):
 m=st.count(i)
 if not cr and not m:return None,0.
 if cr:return tuple(sorted(st+(i,))),np.sqrt(m+1.)
 a=list(st);a.remove(i);return tuple(a),np.sqrt(m)

def build(cap):
 basis=[s for n in range(cap+1) for s in it.combinations_with_replacement(range(nmode),n) if sum(charges[i] for i in s)==0]; idx={s:i for i,s in enumerate(basis)}; m=len(basis); e0=np.array([sum(energies[i] for i in s) for s in basis]); H=diags(e0).tocsr(); Flist=[];Ylist=[]
 for a in range(8):
  inter={}; fi=[];fj=[];fv=[];yi=[];yj=[];yv=[]
  terms=[(i,j,T[a,i,j]*(2 if i!=j else 1)) for i in range(8) for j in range(i,8) if T[a,i,j]!=0]
  for col,st in enumerate(basis):
   for ind,cr in ((16+a,False),(24+a,True)):
    x,b=act(st,ind,cr)
    if x is not None: yi.append(inter.setdefault(x,len(inter)));yj.append(col);yv.append(b/np.sqrt(hh[a]))
   for i,j,v in terms:
    for ii,ic in ((i,False),(i+8,True)):
     x,b=act(st,ii,ic)
     if x is None:continue
     for jj,jc in ((j,False),(j+8,True)):
      y,c=act(x,jj,jc)
      if y is not None:fi.append(inter.setdefault(y,len(inter)));fj.append(col);fv.append(v*b*c)
  F=coo_matrix((fv,(fi,fj)),shape=(len(inter),m)).tocsr();Y=coo_matrix((yv,(yi,yj)),shape=(len(inter),m)).tocsr();Flist.append(F);Ylist.append(Y)
 C=sum((F.T@Y+Y.T@F for F,Y in zip(Flist,Ylist)))*(-.5); W=sum(F.T@F for F in Flist)*.25
 H=(H+C+W).tocsr(); assert abs(H-H.T).max()<1e-12
 n3=np.array([sum(16<=i<20 or 24<=i<28 for i in s) for s in basis]);n5=np.array([sum(20<=i<24 or 28<=i<32 for i in s) for s in basis]); nv=np.array([sum(i<16 for i in s) for s in basis]);
 starts=np.zeros((m,8)); starts[idx[()],0]=1
 for a in range(4):starts[idx[(16+a,24+a)],1]=.5; starts[idx[(20+a,28+a)],2]=.5
 for a in range(8):starts[idx[(a,8+a)],3]=1/np.sqrt(8)
 for s in range(2):
  D=S[4*s:4*s+4,4*s:4*s+4]; D2=np.eye(4)-D
  for a,b in it.product(range(4),repeat=2):
   row=idx[(16+4*s+a,24+4*s+b)]; starts[row,4+2*s]=D[a,b]; starts[row,5+2*s]=D2[a,b]/np.sqrt(3)
 assert np.max(abs(np.sum(starts*starts,axis=0)-1))<1e-10
 vinds=np.where((nv==2)&(n3+n5==0))[0]; hinds=np.where((n3+n5==2)&(nv==0))[0];P=starts[:,1:3]; print('cap',cap,'basis',m,'nnz',H.nnz,'two-cubic norm P3/P5',np.linalg.norm((C@C@P)[vinds],axis=0),'direct pair block',np.linalg.norm(C[vinds,:][:,hinds].data),flush=True)
 # Second-order free resolvent at bare hidden-pair energy, all retained intermediates.
 for s in range(2):
  x=C@starts[:,1+s]; support=abs(x)>1e-13; den=2*hh[4*s]-e0[support]; assert min(abs(den))>1e-6
  y=np.zeros(m);y[support]=x[support]/den
  print('pair sector',s,'min detuning',min(abs(den)),'resolvent amplitude norm',np.linalg.norm((C@y)[vinds]),flush=True)
 if cap==3:
  lam,V=eigh(H.toarray()); Wv=V.T@starts; ens=np.zeros((3,8)); groups=np.split(np.arange(m),np.where(np.diff(lam)>1e-9)[0]+1)
  for ids in groups:
   q=abs(V[:,ids]@Wv[ids])**2
   for j,n in enumerate([n3,n5,nv]):ens[j]+=n@q
  print('diagonal ensemble P5', (ens[1]/(ens[0]+ens[1])).round(9).tolist(),'energy groups',len(groups),flush=True)
 initial_E=np.einsum('ij,ij->j',starts,H@starts); print('initial E',initial_E,flush=True)
 states=expm_multiply(-1j*H,starts,start=0,stop=12,num=25,endpoint=True); prob=abs(states)**2
 err=max(np.max(abs(prob.sum(axis=1)-1)),max(np.max(abs(np.einsum('ij,ij->j',u.conj(),H@u).real-initial_E)) for u in states)); assert err<1e-8
 means=np.stack([np.einsum('i,tij->tj',n,prob) for n in [n3,n5,nv]],axis=1); avg=np.trapezoid(means,dx=.5,axis=0)/12
 print('norm/energy residual',err,'average n3 n5 nv',avg.round(9).tolist(),'tagged P5', (avg[1]/(avg[0]+avg[1])).round(9).tolist(),flush=True)
 print('final total hidden',means[-1,:2].sum(axis=0).round(9),'P5 time series min/max',means[:,1].min(axis=0).round(9),means[:,1].max(axis=0).round(9),flush=True)
for cap in map(int,sys.argv[2:]):build(cap)
print('PASS')
