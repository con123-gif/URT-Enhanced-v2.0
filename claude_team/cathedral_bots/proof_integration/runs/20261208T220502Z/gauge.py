# Local Gauss invariant open path projection, full NOV7 cyclic source.
from pathlib import Path
exec(Path(__file__).with_name('multi.py').read_text().split('# Exact Gaussian slab chain')[0])
from scipy.linalg import cholesky,solve_triangular,cho_solve
from scipy.special import ive

def run(L,d,seed,steps,gain=1):
 rng=np.random.default_rng(seed);J=L+1;D=J*N;w=np.full(J,d);w[[0,-1]]=d/2
 W=w.copy();W[[0,-1]]=0;ts=np.arange(J)[:,None]*N+np.arange(N);nxt=np.roll(ts,-1,axis=1)
 A0=rng.uniform(-np.pi,np.pi,N);inc=rng.normal(scale=np.sqrt(d),size=(L,N));G=A0+np.vstack([np.zeros(N),np.cumsum(inc,axis=0)])
 P0=np.zeros((D,D));ii=np.arange(L*N);P0[ii,ii]+=1/d;P0[ii+N,ii+N]+=1/d;P0[ii,ii+N]=-1/d;P0[ii+N,ii]=-1/d;P0[ts[0],ts[0]]+=1;P0[ts[-1],ts[-1]]+=1
 masses=[np.r_[m,dark],np.r_[np.repeat(18.,4),np.repeat(16.,4),hd]]
 def factors(G):
  out=[]
  for q,mm in enumerate(masses,1):
   base=P0.astype(complex);base[ts,ts]+=2*r*r*w[:,None];base[nxt,ts]-=r*r*w[:,None]*np.exp(1j*q*G);base[ts,nxt]-=r*r*w[:,None]*np.exp(-1j*q*G)
   fac={}
   for v in np.unique(mm):
    B=base.copy();B[ts,ts]+=v*w[:,None];fac[v]=cholesky(B,lower=True,check_finite=False)
   out.append(fac)
  return out
 def draws(fac,mm):
  x=np.empty((len(mm),D),complex)
  for v,C in fac.items():
   inds=np.where(mm==v)[0]
   if len(inds):
    z=rng.normal(size=(D,len(inds)))+1j*rng.normal(size=(D,len(inds)));x[inds]=solve_triangular(C.conj().T,z,lower=False,check_finite=False).T
  return x.reshape(-1,J,N)
 def hidden(x,fac):
  f=(R@x[:len(m)].reshape(len(m),-1)).reshape(20,J,N)**2
  h=np.concatenate([np.einsum('fa,fji->aji',v,f) for v in V]);rhs=gain*h*W[None,:,None];mu=np.empty_like(rhs);cov=[]
  for s,v in enumerate((18.,16.)):
   C=fac[v];mu[4*s:4*s+4]=cho_solve((C,True),rhs[4*s:4*s+4].reshape(4,D).T,check_finite=False).T.reshape(4,J,N)
  lw=-np.sum(abs(h)**2*W[None,:,None])/4+np.vdot(rhs,mu).real/2;assert lw<=1e-8
  return lw,mu
 fac=factors(G);x=draws(fac[0],masses[0]);lw,mu=hidden(x,fac[1]);rows=[];acc=np.zeros(3);eps=.35
 for it in range(steps+200):
  fac=factors(G);lw,mu=hidden(x,fac[1]);prior=draws(fac[0],masses[0]);xp=prior.copy();xp[:len(m)]=np.sqrt(1-eps**2)*x[:len(m)]+eps*prior[:len(m)];lp,mp=hidden(xp,fac[1]);
  if np.log(rng.random())<lp-lw:x=xp;lw,mu=lp,mp;acc[0]+=1
  else:x[len(m):]=prior[len(m):]
  # Rao-Blackwell sector twist at central temporal bond; exact integration of y.
  if it>=200:
   f=(R@x[:len(m)].reshape(len(m),-1)).reshape(20,J,N)**2
   h=np.concatenate([np.einsum('fa,fji->aji',v,f) for v in V])*gain*W[None,:,None]
   cut=L//2+1;left=h.copy();left[:,cut:]=0;right=h.copy();right[:,:cut]=0;cross=[]
   for s,v in enumerate((18.,16.)):
    cl=cho_solve((fac[1][v],True),left[4*s:4*s+4].reshape(4,D).T,check_finite=False).T.reshape(4,J,N)
    cross.append(np.vdot(right[4*s:4*s+4],cl))
   cross=np.array(cross);var= cross.real-cross.imag**2;parity=np.exp(-2*cross.real)
  y=draws(fac[1],masses[1]);y[:8]+=mu
  # link conditional sufficient statistic includes ALL 254 complex modes
  b=[np.sum(np.roll(z,-1,axis=2).conj()*z,axis=0)*r*r*w[:,None] for z in (x,y)]
  def ll(a,i):return sum(np.sum((b[q-1][:,i]*np.exp(1j*q*a)).real) for q in (1,2))
  if it==0:
   chi=rng.normal(size=N);Gp=G+np.roll(chi,-1)-chi;xx=x*np.exp(1j*chi);yy=y*np.exp(2j*chi);a=sum(np.sum((b[q-1]*np.exp(1j*q*G)).real) for q in (1,2));bb=[np.sum(np.roll(z,-1,axis=2).conj()*z,axis=0)*r*r*w[:,None] for z in (xx,yy)];a2=sum(np.sum((bb[q-1]*np.exp(1j*q*Gp)).real) for q in (1,2));assert abs(a-a2)<1e-9;assert abs(hidden(xx,factors(Gp)[1])[0]-lw)<1e-8
  # reversible prior proposals: common angular rotation; one Gaussian increment pCN
  for i in rng.permutation(N):
   old=G[:,i].copy();new=old+rng.normal(scale=.25)
   if np.log(rng.random())<ll(new,i)-ll(old,i):G[:,i]=new;A0[i]+=new[0]-old[0];acc[1]+=1
   k=rng.integers(L);v=inc[k,i];vv=np.sqrt(1-.4**2)*v+.4*rng.normal(scale=np.sqrt(d));old=G[:,i].copy();new=old.copy();new[k+1:]+=vv-v
   if np.log(rng.random())<ll(new,i)-ll(old,i):G[:,i]=new;inc[k,i]=vv;acc[2]+=1
  if it>=200:
   j=L//2;f=np.sum(abs(mu[:,j])**2,axis=1).reshape(2,4).sum(axis=1);raw=np.sum(abs(y[:8,j])**2,axis=1).reshape(2,4).sum(axis=1);loop=np.cos(G.sum(axis=1));rect=np.cos(G[j+1]-G[j]).mean();rows.append(np.r_[f,raw,loop[j],loop[j+1],rect,lw,var,parity])
 rows=np.array(rows);a=rows.mean(axis=0);f=a[1]/max(a[0]+a[1],1e-300);blocks=np.array_split(rows,5);print('CASE',L,d,seed,gain,'accept',acc/np.array([steps+200,(steps+200)*N,(steps+200)*N]),'source',a[:2],'fraction',f,'raw_fraction',a[3]/sum(a[2:4]),'loop',a[4],'connected_loop',np.mean(rows[:,4]*rows[:,5])-a[4]*a[5],'rectangle',a[6],'sector_L2',a[8:10],'parity',a[10:12],'sector_L2_blocks',[v[:,8:10].mean(axis=0).tolist() for v in blocks],'blocks',[(v[:,1].mean()/max(v[:,:2].sum(axis=1).mean(),1e-300),v[:,4].mean(),v[:,6].mean()) for v in blocks],flush=True);assert np.isfinite(rows).all()
# Heat transfer Fourier Gauss projection: direct angular quadrature on a two-link ring.
# Temporal free matter Bessel factor and heat rotor factor; compare to Wilson weight.
def gauss_test():
 t=np.arange(128)*2*np.pi/128;d=.25;n1,n2,h1,h2=1,-1,1,-1;q1=n1-n2-2*h1;q2=-q1
 # integrate gauge characters multiplied by all temporal Fourier labels
 p1=q1+2*h1-n1+n2;p2=q2+2*h2-n2+n1;v=np.mean(np.exp(1j*p1*t))*np.mean(np.exp(1j*p2*t));bad=np.mean(np.exp(1j*(p1+1)*t));assert abs(v-1)<1e-12 and abs(bad)<1e-12
 # exact Fourier coefficients of wrapped heat kernel vs independently sampled periodic Gaussian
 k=np.arange(-8,9);K=np.exp(-((t[:,None]+2*np.pi*k)**2)/(2*d)).sum(axis=1);K/=K.mean();c=np.array([np.mean(K*np.exp(-1j*n*t)).real for n in range(5)]);assert np.max(abs(c-np.exp(-d*np.arange(5)**2/2)))<1e-12
 print('Gauss character',q1,q2,'heat coefficients',c,'Wilson half',ive(np.arange(5),.5)/ive(0,.5),flush=True)
gauss_test()
cases=[(5,.2,101,1),(5,.2,202,1),(9,1/9,101,1),(5,.2,101,0),(9,2/9,101,1)]
for L,d,seed,gain in (cases if len(sys.argv)<3 else [cases[int(i)] for i in sys.argv[2:]]):run(L,d,seed,800,gain)
print('ALL ASSERTIONS PASSED')
