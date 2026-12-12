import numpy as np,itertools as it,hashlib,sys,time
from pathlib import Path
from scipy.special import roots_laguerre,iv
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator,eigsh,cg
src=Path(sys.argv[1]).read_bytes();assert hashlib.sha1(('blob '+str(len(src))+'\0').encode()+src).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in src.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
V=(ns['Eglobal'][:,0]+ns['Eglobal'][:,3])/np.sqrt(2);inds=[i for name in ns['names'] for i in range(ns['geom'][name]['offset'],ns['geom'][name]['offset']+ns['geom'][name]['V'])];D=ns['D'];m=V@(D@D+ns['Cbridge'])[np.ix_(inds,inds)]@V;g=np.array([np.linalg.norm(ns[p]@(ns['C']@ns['Plinear']@V)**2) for p in ['P3','P5']]);c=ns['r']**2;mu=[18,16];d=.5
print('native',m,g,c,flush=True)
def rad(n,a):
 u,w=roots_laguerre(n);return np.sqrt(u/a),w
def root(w,x,k):
 l,U=eigh(np.sqrt(np.outer(w,w))*iv(k,x));assert l[0]>-1e-12*max(1,l[-1]);return (U*np.sqrt(np.maximum(l,0)))@U.T

def run(R,S,L,H,G,hs):
 f=np.array(list(it.product(range(-L,L+1),*[range(-H,H+1)]*4)));M=len(f);q=R*S*S;shape=(q,q,M);dim=q*q*M;n,h,j,k,l=f.T;u=n-2*h-2*j;v=-n-2*k-2*l;assert np.all(u+v+2*(h+j+k+l)==0)
 r,w=rad(R,m/2+1.5*c);a,x=rad(S,mu[0]/2+c+hs/2);b,y=rad(S,mu[1]/2+c+hs/2);w*=np.exp(-(g@g/4)*r**4);loc=list(it.product(r,a,b))
 rr=np.array([root(w,c*np.outer(r,r),i) for i in range(L+4*H+1)]);aa=np.array([root(x,c*np.outer(a,a),i) for i in range(H+1)]);bb=np.array([root(y,c*np.outer(b,b),i) for i in range(H+1)])
 def kron(A,B,C):return np.einsum('fij,fkl,fmn->fikmjln',A,B,C).reshape(-1,q,q)
 A=kron(rr[abs(u)],aa[abs(h)],bb[abs(j)]);B=kron(rr[abs(v)],aa[abs(k)],bb[abs(l)]);gc=iv(abs(n),d)/iv(0,d)
 def rt(v):
  x=v.reshape(shape).transpose(2,0,1);return ((A@x@B.transpose(0,2,1))*gc[:,None,None]).transpose(1,2,0)
 df=f[:,None,:]-f[None,:,:];ix=tuple(np.moveaxis(df%G,-1,0));t=2*np.pi*np.arange(G)/G;P,Q,U,T,Z=np.ix_(t,t,t,t,t);ang=[P,Q,U,T,Z,2*P+Q-T,2*P+U-Z];cs=[np.cos(a) for a in ang];sn=[np.sin(ang[k]) for k in [0,5,6]];W=np.empty((q,q,M,M));J=np.empty((3,q,q,M,M))
 for i,(r,a,b) in enumerate(loc):
  for j,(s,e,f_) in enumerate(loc):
   args=[c*r*s,g[0]*r*r*a,g[1]*r*r*b,g[0]*s*s*e,g[1]*s*s*f_,hs*a*e,hs*b*f_];z=np.exp(sum(x*y for x,y in zip(args,cs)));W[i,j]=np.fft.fftn(z).real[ix]/G**5
   for k,(coef,sine) in enumerate(zip([args[0],2*args[5],2*args[6]],sn)):J[k,i,j]=np.fft.fftn(z*coef*sine).imag[ix]/G**5
   if i==j==0:args0=args
 alias=np.max(abs(J.sum(0)+W*df[:,:,0]))/np.max(W)
 def apply(v,W_=W):return rt(np.einsum('ijab,ijb->ija',W_,rt(v))).ravel()
 op=LinearOperator((dim,dim),matvec=apply,dtype=float);rng=np.random.default_rng(81)
 if dim==243:
  mat=np.column_stack([op@v for v in np.eye(dim)]);es,Us=eigh(mat);assert es[0]>-1e-11*es[-1];lam=es[-1];p=Us[:,-1]
 else:
  es,Us=eigsh(op,k=1,which='LA',v0=rng.normal(size=dim),tol=1e-12);lam=es[0];p=Us[:,0]
 S_=lambda v:op@v/lam;res=np.linalg.norm(S_(p)-p);vs=np.array([apply(p,j)/lam for j in J]);v=vs.sum(0);N=np.broadcast_to(n,shape).ravel();np_=N*p;ward=np.linalg.norm(v+np_-S_(np_));assert np.max(abs(vs@p))<1e-9
 z=v.copy();C=[]
 for i in range(6):C.append(float(v@z));z=S_(z)
 Rop=LinearOperator((dim,dim),matvec=lambda x:x-S_(x)+p*(p@x),dtype=float);u,info=cg(Rop,v,rtol=1e-11,atol=1e-15);assert info==0
 response=2*v@u;contact=-p@apply(p,W*df[:,:,0]**2)/lam
 basis=[];z=v/np.linalg.norm(v)
 for i in range(18):
  basis.append(z);w=S_(z);Q=np.array(basis)
  for _ in range(2):w-=Q.T@(Q@w)
  norm=np.linalg.norm(w)
  if norm<1e-15:break
  z=w/norm
 Q=np.array(basis);K=Q@np.column_stack([S_(z) for z in Q]);e,U=eigh((K+K.T)/2);wt=U[0]**2;ii=np.flatnonzero((e>0)&(wt>1e-9))[-1];z=Q.T@U[:,ii]
 out=dict(dim=dim,lam=float(lam),res=float(res),alias=float(alias),ward=float(ward),C=C,gram=(vs@vs.T).tolist(),gap=float(-np.log(e[ii])),weight=float(wt[ii]),ritz=float(np.linalg.norm(S_(z)-e[ii]*z)),contact=float(contact),response=float(response),static=float(contact+response))
 if dim==243:
  weights=(Us.T@v)**2;idx=np.flatnonzero((es>0)&(weights>1e-9*C[0]))[-1];out['dense_gap']=float(-np.log(es[idx]/lam));out['dense_response']=float(2*np.sum(weights[:-1]/(1-es[:-1]/lam)))
  if hs and G==13:
   ds=np.unique(df.reshape(-1,5),axis=0);da,db,dc,dd,de=ds.T;x,z1,z2,z3,z4,y1,y2=args0;val=np.zeros(len(ds))
   for k,l in it.product(range(-6,7),repeat=2):val+=iv(k,y1)*iv(l,y2)*iv(da-2*k-2*l,x)*iv(db-k,z1)*iv(dc-l,z2)*iv(dd+k,z3)*iv(de+l,z4)
   zz=np.exp(sum(x*y for x,y in zip(args0,cs)));out['bessel_error']=float(np.max(abs(val-np.fft.fftn(zz).real[tuple((ds%G).T)]/G**5)))
 print('case',R,S,L,H,G,hs,out,flush=True)
if __name__=='__main__':
 start=time.monotonic()
 for R,S,L,H,G,hs in [(1,1,1,1,13,0.),(1,1,1,1,13,c),(1,1,1,1,17,c),(2,1,1,1,13,c),(3,1,1,1,13,c),(2,2,1,1,9,c),(2,2,1,1,13,c),(3,2,1,1,13,c)]:run(R,S,L,H,G,hs)
 print('compute seconds',time.monotonic()-start,flush=True)
