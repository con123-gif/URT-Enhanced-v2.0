import sys,numpy as np
from scipy.linalg import eigh,cho_factor,cho_solve,block_diag
from pathlib import Path
src=Path(sys.argv[1]).read_text(); exec(src.split('rng=np.random.default_rng(20261107)')[0],globals())
K=D@D+Cbridge
for G in geom.values():
 o=G['offset']+G['V']; E=G['E']; K[o:o+E,o:o+E]-=G['b1'].T@G['b1']
w,V=eigh(K); V=V[:,w>1e-9];w=w[w>1e-9]
P=np.zeros((50,190))
for G in geom.values():
 a=G['v_offset'];o=G['offset'];v=G['V'];P[a:a+v,o:o+v]=np.eye(v)
X=Eglobal.T@P@V
F=C@Iico; fd,fq=F[:,:3],F[:,3:]
u3=eigh(P3)[1][:,-4:];u5=eigh(P5)[1][:,-4:]
assert max(np.linalg.norm(P3@np.einsum('ia,ib->iab',fd,fd).reshape(20,-1)),np.linalg.norm(P3@np.einsum('ia,ib->iab',fq,fq).reshape(20,-1)),np.linalg.norm(P5@np.einsum('ia,ib->iab',fd,fd).reshape(20,-1)),np.linalg.norm(P5@np.einsum('ia,ib->iab',fd,fq).reshape(20,-1)))<1e-10
print('geometry positive rank',len(w),'portal rank',np.linalg.matrix_rank(X),'bare mixed covariance norm',np.linalg.norm((X/w)@X.T - np.diag(np.diag((X/w)@X.T))),flush=True)
R=r*r

def cf(A): return cho_factor(A,lower=True,check_finite=False)
def inv(A): return cho_solve(cf(A),np.eye(len(A)),check_finite=False)
def ld(A): return 2*np.log(np.diag(cf(A)[0]).real).sum()
def quad(x,A): return np.vdot(x,A@x).real

def setup(n,psi=0,t=0,beta=1,gains=(1,1)):
 k=2*np.pi*np.arange(n)/n; U=np.exp(1j*np.outer(np.arange(n),k))/np.sqrt(n)
 def lam(e,ch):
  return e[None,:]+2*R*(1-np.cos(k[:,None]-ch*psi/n))+t*2*R*(ch/n)**2*np.cos(k[:,None]-ch*psi/n)
 A=lam(w,1); Y=lam(np.array([10.,16.,18.]),2)
 free=-np.log(A).sum()-np.sum(np.log(Y)@np.array([12,30,20]))
 Bk=np.einsum('ia,ka,ja->kij',X,1/A,X,optimize=True)
 B=np.einsum('sk,kij,tk->sitj',U,Bk,U.conj(),optimize=True).reshape(n*8,n*8)
 di=np.array([i*8+j for i in range(n) for j in range(3)]); qi=np.array([i*8+j for i in range(n) for j in range(3,8)])
 Q=B[np.ix_(qi,qi)]; Qinv=inv(Q); DQ=B[np.ix_(di,qi)]@Qinv
 S=B[np.ix_(di,di)]-DQ@B[np.ix_(qi,di)]; Si=inv(S)
 A3=(U*(1/Y[:,2]))@U.conj().T; A5=(U*(1/Y[:,1]))@U.conj().T
 M3=np.kron(.25*np.eye(n)-.5*A3,np.eye(4)); M5=np.kron(.25*np.eye(n)-.5*A5,np.eye(4))
 const=-free+ld(Q)+ld(S)
 return (Q,Qinv,DQ,Si,M3,M5,const,beta,gains)

def evalF(q,labels,data,interaction=True,details=False):
 Q,Qi,DQ,Si,M3,M5,const,beta,gains=data;n=len(q)//5
 f=q.reshape(n,5)@fq.T
 L=block_diag(*[2*gains[0]*(u3.T*fi)@fd for fi in f]); b5=(gains[1]*(f*f)@u5).ravel()
 # The label costs reproduce exp(-eta F) exactly only for beta=eta.
 if labels is not None:
  M3=M3+np.diag(np.repeat(.25*(labels==0),4)); M5=M5+np.diag(np.repeat(.25*(labels==1),4))
 if not interaction: L*=0;b5*=0
 H=Si+2*L.conj().T@M3@L; fac=cf(H); mu=DQ@q; v=Si@mu; m=cho_solve(fac,v,check_finite=False)
 logdetH=2*np.log(np.diag(fac[0]).real).sum()
 # Stable nonnegative completion: minimize shifted Gaussian plus positive portal quadratic.
 extra=.5*quad(m-mu,Si)+quad(L@m,M3)+quad(b5,M5)
 fval=const+logdetH+beta*(.5*quad(q,Qi)+extra)
 if details:return fval,mu,m,H,L
 return fval

def run(n,steps,seed,mode):
 beta,gains=(eta,(1,Delta)) if mode=='native' else (1.,(1.,1.))
 h=0.003; t=0.0003
 data=setup(n,beta=beta,gains=gains); plus=setup(n,h,beta=beta,gains=gains);minus=setup(n,-h,beta=beta,gains=gains); tp=setup(n,t=t,beta=beta,gains=gains);tm=setup(n,t=-t,beta=beta,gains=gains)
 Q,Qi=data[:2]; chol=np.linalg.cholesky(Q/beta);rng=np.random.default_rng(seed); q=chol@(rng.normal(size=5*n)+1j*rng.normal(size=5*n));lab=np.zeros(n,dtype=int) if mode=='native' else None
 def bare(q):return .5*beta*quad(q,Qi)
 F0=evalF(q,lab,data); obj=F0-bare(q); out=[]; ends=[]; acc=0; s=.45; block=0
 for i in range(steps):
  q1=np.sqrt(1-s*s)*q+s*chol@(rng.normal(size=5*n)+1j*rng.normal(size=5*n)); f1=evalF(q1,lab,data);o1=f1-bare(q1)
  if np.log(rng.random())<obj-o1: q,F0,obj=q1,f1,o1;acc+=1;block+=1
  if lab is not None:
   j=rng.integers(n); l1=lab.copy(); l1[j]^=1; f1=evalF(q,l1,data); prior=(1 if l1[j] else -1)*2*np.log(Delta)
   if np.log(rng.random())<F0-f1+prior:lab=l1;F0=f1;obj=F0-bare(q)
  if i<steps//4 and (i+1)%100==0:
   s=np.clip(s*np.exp(.4*(block/100-.35)),.05,.9);block=0
  if i>=steps//4 and i%8==0:
   a=evalF(q,lab,plus);b=evalF(q,lab,minus);j=(a-b)/(2*h); d=(a+b-2*F0)/h**2;contact=(evalF(q,lab,tp)-evalF(q,lab,tm))/(2*t)
   out.append([j,d,contact, np.mean(lab) if lab is not None else 0.])
   _,_,dm,H,_=evalF(q,lab,data,details=True)
   cov=2*inv(H)/beta
   # Translation-average exact conditional unit-dipole spectral intensity.
   vals=[]
   for k in (0,1,2):
    Vmode=np.kron(np.exp(2j*pi*k*np.arange(n)/n)[:,None]/np.sqrt(n),np.eye(3))
    vals.append((np.linalg.norm(Vmode.conj().T@dm)**2+np.trace(Vmode.conj().T@cov@Vmode).real)/3)
   ends.append(vals)
 out=np.array(out)
 def stat(x):
  j,d,c,p=x.T; cur=d.mean()-np.mean(j*j); return np.array([c.mean(),c.mean()-d.mean()+np.mean(j*j),cur,j.mean(),d.mean(),np.mean(j*j),p.mean()])
 v=stat(out); blocks=np.array([stat(x) for x in np.array_split(out,20)]); se=blocks.std(0,ddof=1)/np.sqrt(len(blocks))
 print(mode,n,seed,'steps',steps,'measurements',len(out),'acc',acc/steps,'proposal',s,'D,P,K,J,EFeff2,VarJeff,label5',v.tolist(),'batchSE',se.tolist(),flush=True)
 # pointwise derivative convergence and exact independent full 8n Gaussian formula at a frozen quadrupole, via determinant of block Hessian
 h2=h/2; a=evalF(q,lab,setup(n,h2,beta=beta,gains=gains)); b=evalF(q,lab,setup(n,-h2,beta=beta,gains=gains));aa=evalF(q,lab,plus);bb=evalF(q,lab,minus)
 print('fd differences',abs((a-b)/(2*h2)-(aa-bb)/(2*h)),abs((a+b-2*F0)/h2**2-(aa+bb-2*F0)/h**2),flush=True)
 ends=np.array(ends); avg=ends.mean(0); ese=np.array([x.mean(0) for x in np.array_split(ends,20)]).std(0,ddof=1)/np.sqrt(20)
 print('endpoint dipole spectra k=0,1,2',avg.tolist(),'batchSE',ese.tolist(),'ratio k1/k2',avg[1]/avg[2],flush=True)
 np.savez(f'{mode}_{n}_{seed}.npz',samples=out,summary=v,se=se,ends=ends)

if __name__=='__main__': run(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
