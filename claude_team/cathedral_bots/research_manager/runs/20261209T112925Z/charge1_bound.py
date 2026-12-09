"""Charge-one minmax comparison using reduced Gaussian compression. NumPy/SciPy.
Run OPENBLAS_NUM_THREADS=1 python charge1_bound.py nov7.py
No target values or experimental data used. Statistical enclosures assume exact IID.
"""
import hashlib,sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.special import gammaincc
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
g={};exec('\n'.join(s for s in raw.decode().split('def hidden_source')[0].splitlines() if not s.startswith(('Delta=','eta='))),g)
idx=[i for a in g['geom'].values() for i in range(a['offset'],a['offset']+a['V'])]
K=(g['D']@g['D']+g['Cbridge'])[np.ix_(idx,idx)]; R=g['C']@g['Plinear']; l,U=eigh(K); keep=l>1e-8;l=l[keep];U=U[:,keep];assert len(l)==49
Ci=g['C']; L=g['Lface']; Ph=np.eye(20)-Ci@np.linalg.solve(Ci.T@Ci,Ci.T); P=np.array([Ph@(5*np.eye(20)-L)/2,Ph@(L-3*np.eye(20))/2]);assert max(np.linalg.norm(p@p-p) for p in P)<1e-12
r2=(np.pi/np.e)**2
def params(l):
 e=2*np.arcsinh(np.sqrt(l)/(2*np.sqrt(r2)));return np.exp(-e),1/(r2*np.sinh(e)),e
t,c,e=params(l); b,d,ep=params(np.array([16,14])); _,_,e0=params(np.array([18,16]));F=np.exp(4*sum(e0-ep));eta=np.prod((1+d)**-4)
# whitened x coordinates; source rank 8, all other standard complex Gaussians independent.
A=(R@U)*np.sqrt(c);Q,s,Vh=np.linalg.svd(A,full_matrices=False);rank=np.sum(s>1e-10);assert rank==8
B=Q[:,:rank]*s[:rank]; assert np.linalg.norm(B@Vh[:rank]-A)<1e-12
# Charge +/-1: one vertex excitation and no hidden is P1. All other states either >=3 vertex quanta
# or >=1 hidden and >=1 vertex. Thus free eigenvalues outside P1 <= max(tmax^3,tmax*bmax).
a=t.max(); k=max(a**3,a*b.max()); assert a>k
# P1 C^2 P1 = eta E[uu* exp(-sum ||P_s (Bx)^2||^2/(4(1+d_s)))] in whitened coordinates.
# In bright/dark splitting, bright block E[zz* w], dark block E[w] I. No cross block.
# Truncated X=zz* w 1_{||z||²<=L} satisfies ||X||<=L and E[X²]<=E[||z||² zz*]=(rank+1)I.
# Missing tail <= E[||z||² 1_{||z||²>L}]=rank*gammaincc(rank+1,L).
# Matrix Bernstein with centered norm <= L (0<=EX<=I), dimension rank, variance <=rank+1.
# One-sided failure <=rank*exp[-n eps²/(2(rank+1)+(2/3)L eps)]. Scalar dark Hoeffding.
N=2**20;Lcap=48.; fail=1e-9; v=rank+1; zlog=np.log(rank/fail); eps=Lcap*zlog/(3*N)+np.sqrt((Lcap*zlog/(3*N))**2+2*v*zlog/N);tail=rank*gammaincc(rank+1,Lcap); de=np.sqrt(np.log(1/fail)/(2*N))
print('rank',rank,'F',F,'eta',eta,'a',a,'k',k,'no-portal comparison',F*a,'stat margins',eps,tail,de)
for gain in [0.,1.]:
 for seed in [120912,120913]:
  rng=np.random.default_rng(seed); M=np.zeros((rank,rank),complex); total=0.; clips=0
  for j in range(N//4096):
   z=(rng.normal(size=(4096,rank))+1j*rng.normal(size=(4096,rank)))/np.sqrt(2); h=(z@B.T)**2;w=np.exp(-gain**2*sum(np.sum(abs(h@p.T)**2,axis=1)/(4*(1+ds)) for p,ds in zip(P,d))); norm=np.sum(abs(z)**2,axis=1);ok=norm<=Lcap;clips+=np.count_nonzero(~ok);M+=z.conj().T@((w*ok)[:,None]*z);total+=sum(w)
  M/=N;mean=total/N;top=np.linalg.eigvalsh(M)[-1]; upper=min(1,max(top+eps+tail,mean+de)); cp=eta*upper; bound=F*(k+(a-k)*cp)
  print('gain,seed,mean,gram top,clip count,compression upper,charge1 upper',gain,seed,mean,top,clips,cp,bound)
  if gain==0: assert abs(mean-1)<1e-12 and np.linalg.norm(M-np.eye(rank),2)<.015
  else: assert bound<.22572709
print('ALL STATISTICAL CHECKS PASSED (not deterministic interval)')
