# Import original module; sys.argv[1] must be nov7.py.
from marginal import *
rng=np.random.default_rng(5612)
for n in (4,8,24):
 for psi in (0.,.7):
  for mode in ('equal','native'):
   beta,gains=(eta,(1,Delta)) if mode=='native' else (1.,(1.,1.))
   data=setup(n,psi,beta=beta,gains=gains); Q,Qi,DQ,Si,M3,M5,const,_,_=data
   q=np.linalg.cholesky(Q/beta)@(rng.normal(size=5*n)+1j*rng.normal(size=5*n)); labels=rng.integers(2,size=n) if mode=='native' else None
   fval,mu,m,H,L=evalF(q,labels,data,details=True)
   k=2*pi*np.arange(n)/n; U=np.exp(1j*np.outer(np.arange(n),k))/np.sqrt(n)
   A3=np.kron((U*(18+2*R*(1-np.cos(k-2*psi/n))))@U.conj().T,np.eye(4))
   D3=.25*np.eye(4*n); D5=.25*np.eye(4*n)
   if labels is not None:
    D3+=np.diag(np.repeat(.25*(labels==0),4));D5+=np.diag(np.repeat(.25*(labels==1),4))
   J=np.block([[Si+2*L.conj().T@D3@L,-L.conj().T],[-L,A3]])
   rhs=np.r_[Si@mu,np.zeros(4*n)]; jmean=cho_solve(cf(J),rhs);jinv=inv(J)
   err=max(np.linalg.norm(jmean[:3*n]-m),np.linalg.norm(jinv[:3*n,:3*n]-inv(H)),abs(ld(J)-ld(A3)-ld(H)))
   assert err<2e-10,err
   f=q.reshape(n,5)@fq.T;b5=(gains[1]*(f*f)@u5).ravel();A5=np.kron((U*(16+2*R*(1-np.cos(k-2*psi/n))))@U.conj().T,np.eye(4));y5=cho_solve(cf(A5),b5)
   dm=jmean[:3*n]; yy=jmean[3*n:]; bh=L@dm
   direct=.5*quad(dm-mu,Si)+.5*quad(yy,A3)-np.vdot(yy,bh).real+quad(bh,D3)+.5*quad(y5,A5)-np.vdot(y5,b5).real+quad(b5,D5)
   fref=const+ld(J)-ld(A3)+beta*(.5*quad(q,Qi)+direct)
   assert abs(fref-fval)<2e-9,(fref,fval)
   print(n,psi,mode,'joint mean/cov/det residual',err,'marginal action residual',abs(fref-fval))
 k=2*pi*np.arange(n)/n
 D0=P0=0.
 for es,qs,ms in [(w,1,np.ones(len(w))),(np.array([10,16,18]),2,np.array([12,30,20]))]:
  A=es[None,:]+2*R*(1-np.cos(k[:,None]));Ap=-2*R*qs/n*np.sin(k[:,None]);App=2*R*(qs/n)**2*np.cos(k[:,None]);D0+=np.sum(ms*App/A);P0+=np.sum(ms*(Ap/A)**2)
 print('free full D P K',n,D0,P0,D0-P0)
 for beta in [1.,eta]:
  a=[]
  for k in (0,1,2):
   lam=w+2*R*(1-np.cos(2*pi*k/n)); a.append(2*np.sum(X[:3]**2/lam)/(3*beta))
  print(n,beta,a,'ratio',a[1]/a[2])
