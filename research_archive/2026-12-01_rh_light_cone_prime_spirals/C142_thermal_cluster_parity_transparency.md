# C142 — thermal clustering does not select dispersed even-run transparency (2026-12-07)

Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped combinatorial result and finite static-wave experiment. P1/G1 OPEN. Prior C141 (6cc70451d9c1505f05b87b36131cfae79df3e480) established exact B-dimer transparency with imposed correlations; this tests independent thermodynamic generation of those correlations, not a repeat. M137 board (07873047b837a1423c14965d9c4ac80ba2f67976) retains manager bulk propagation and lists M127/M128, already fulfilled by C131/C132. Read AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, recent commits and M137 handoff. Commit search dimer found M72/M74 capture, I123 reciprocal dimer, AS1 spin dimer etc., not this fixed-composition equilibrium test; Kawasaki/lattice gas searches empty, not exhaustive historical or literature verification. No new CI verdict checked. No changes to prior files, gates, workflows or schedules.

## Hypothesis and exact physical prediction

Can ordinary attractive interactions generate the structural correlations needed for the protected C141 transmission frequency without prescribing pairs? Take a binary lattice gas with A light and B heavy particles, open ends, fixed B count even; configurational energy E=-J times number of adjacent heavy-heavy pairs, J>0, in thermal equilibrium at temperature T. The distribution is conditional Gibbs with b=J/(k_B T), dimensionless. Freeze snapshots before probing with an ideal identical-spring elastic chain, mass ratio 1.5 and uniform light leads. This is a two-stage equilibrium/linear-wave model, not autonomous closed wave-material dynamics. Equilibrium exchanges conserve particle number, not configuration energy (thermal bath). No primes or zeta data.

If there are k heavy clusters (maximal runs), there are B-k heavy-heavy bonds. The number of configurations is g_k=C(B-1,k-1) C(A+1,k), since the heavy run lengths are positive compositions and the internal light gaps are positive while end gaps may vanish. If every heavy run has even length, the count is h_k=C(B/2-1,k-1) C(A+1,k) for k<=B/2, zero otherwise. Gibbs cluster weights proportional to g_k exp(-bk). Thus the exact probability of the structural parity guarantee is sum(h_k exp(-bk))/sum(g_k exp(-bk)). This is a lower bound on perfect transmission probability, not an equality: other cancellations may transmit exactly.

At fixed finite b, A=B=M even and M tending to infinity, this structural probability decays exponentially. Indeed conditional h_k/g_k <=2^{-(k-1)} by comparing binomial product factors (M/2-j)/(M-j) for j=1,...,k-1. For any 0<c<d<1/(1+exp(b/2)), the adjacent Gibbs weight ratio r_k=exp(-b)(M-k)(M+1-k)/(k(k+1)) is decreasing in k, and is uniformly >1+epsilon for all k<=floor(dM) at sufficiently large M. Hence probability k<=floor(cM) bounded by M(1+epsilon)^[-(floor(dM)-floor(cM))] via the single weight at floor(dM) in the denominator. Remaining terms bounded by 2^{-floor(cM)+1}. This proves exponential suppression of the structural guarantee, not of transmission itself. At fixed finite size and b->infinity the ground states have a single heavy run (even), not dispersed dimers; the limits need not commute. Ordinary attraction clusters rather than enforcing parity.

C141 transfer at omega*=sqrt(2K/m_B), within lead band for chosen mass ratio, gives T_B squared = -I; all-even heavy runs guarantee reflectionless transmission, regardless of arrangement. Wronskian conservation gives transmission+reflection=1. Bench discriminator: prepare equilibrated binary mixtures of different lengths at calibrated J and T, freeze arrangement, count even runs and measure transmission at independently predicted omega*. Compare with imposed paired structures and shuffled equal-count controls. At fixed b, increasing length suppresses probability of the all-even structural guarantee even if small specimens appear transparent. Not a universal statement about all material interactions; pair-selective or frustrated interactions may differ.

## Executed numerical results

Local Python NumPy/SciPy, seed 142. Exhaustive enumeration 70+924+12870=13864 configurations for N=8,12,16; integer counts matched exactly. 6912 transfer evaluations (three sizes, six thermal and three control ensembles, 256 samples each), 24 additional independent direct scattering solves with transfer comparison; max direct discrepancy 1.7763568394002505e-15. Flux defect asserted <1e-9 per evaluation; all-even and paired controls asserted |T-1|<1e-10. Exact Gibbs probability vs Monte Carlo checked within 5 binomial standard errors +2/256. All assertions passed. Fifteen log-space large-N sums, crosschecked at N=128 with exact integer count formula.

N=128 rows b=0,2,4,6,8,12: exact mean k=32.5,17.600222,7.949798,3.343983,1.555555,1.012333; exact all-even probability rounded to 8 decimal places=0,0.00000884,0.01311098,0.25834834,0.74419442,0.99374824; sample median T=.02659916,.30496729,.64363182,.86631016,1,1. Paired uniform and power-position median T=1, shuffled .03174326. At b=4, log(all-even probability) for N=128,256,512,1024,4096: -4.3343054,-9.1340551,-18.7409427,-37.9581977,-153.2676350. At b=8: -.2954530,-.8953340,-2.2300714,-4.9452183,-21.2910190. Finite-size near-perfect transmission at low temperature is consistent with phase separation, not spontaneous dispersed dimers.

Limitations: investigator-selected nearest-neighbor attraction, mass ratio, temperature range and seed; exact independent equilibrium sampling rather than executed time evolution, frozen disorder, ideal springs, identical leads, no coupled material-wave energy conservation across stages, no independent CI or laboratory replay. Power-position control refers to placement, not frequency. No emergent arithmetic spectrum or broad RH falsification. No literature priority claim.

Executed replay (removed one misleading inline drafting comment; code unchanged):
~~~python
import numpy as np
from math import comb
from itertools import combinations
from scipy.special import logsumexp
rng=np.random.default_rng(142)
def counts(A,B):
 k=np.arange(1,min(B,A+1)+1);g=np.array([comb(B-1,int(i)-1)*comb(A+1,int(i)) for i in k],dtype=object)
 h=np.array([comb(B//2-1,int(i)-1)*comb(A+1,int(i)) if i<=B//2 else 0 for i in k],dtype=object)
 return k,g,h
def law(A,B,beta):
 k,g,h=counts(A,B);lg=np.log(np.array(g,float))-beta*k;w=np.exp(lg-logsumexp(lg));p=np.dot(w,np.array([x/y for x,y in zip(h,g)]));return k,w,p
def compose(n,k):
 c=np.sort(rng.choice(np.arange(1,n),k-1,replace=False));return np.diff(np.r_[0,c,n])
def draw(A,B,k):
 b=compose(B,k);a=compose(A+2,k+1)-1;a[1:-1]+=1
 x=[]
 for i in range(k):x.extend([0]*a[i]);x.extend([1]*b[i])
 x.extend([0]*a[-1]);return np.array(x),bool(np.all(b%2==0))
def trans(x):
 w2=2/1.5;theta=np.arccos(1-w2/2);P=np.array([[np.exp(1j*theta),np.exp(-1j*theta)],[1,1]])
 Q=np.eye(2)
 for m in 1+.5*x:Q=np.array([[2-m*w2,-1],[1,0]])@Q
 U=np.linalg.solve(P,Q@P);T=abs(1/U[1,1])**2;R=abs(U[1,0]/U[1,1])**2
 assert abs(T+R-1)<1e-9
 return T
for N in (8,12,16):
 A=B=N//2;k,g,h=counts(A,B);G=[0]*len(k);H=G.copy()
 for ix in combinations(range(N),B):
  x=np.zeros(N,int);x[list(ix)]=1;z=np.diff(np.r_[0,x,0]);runs=np.flatnonzero(z==-1)-np.flatnonzero(z==1);i=len(runs)-1;G[i]+=1;H[i]+=int(np.all(runs%2==0))
 assert list(g)==G and list(h)==H
 print('enumerated',N,sum(G),sum(H))
for N in (32,64,128):
 A=B=N//2
 for beta in (0.,2.,4.,6.,8.,12.):
  k,w,p=law(A,B,beta);tt=[];even=[];ks=[]
  for j in range(256):
   c=int(rng.choice(k,p=w));x,e=draw(A,B,c);assert len(x)==N and x.sum()==B
   t=trans(x);assert not e or abs(t-1)<1e-10;tt.append(t);even.append(e);ks.append(c)
  se=np.sqrt(p*(1-p)/len(even));assert abs(np.mean(even)-p)<5*se+2/len(even)
  print(N,beta,'mean clusters',round(float(k@w),6),'exact even',round(float(p),8),'sample even',round(float(np.mean(even)),6),'median T',round(float(np.median(tt)),8),'mean T',round(float(np.mean(tt)),8))
 for name in ('paired_uniform','paired_power','shuffled'):
  tt=[]
  for j in range(256):
   u=np.zeros(N//2,int);weights=(1+np.arange(N//2))**(-.8);u[rng.choice(N//2,N//4,replace=False,p=weights/weights.sum() if name=='paired_power' else None)]=1;x=np.repeat(u,2)
   if name=='shuffled':x=rng.permutation(x)
   t=trans(x);assert name=='shuffled' or abs(t-1)<1e-10;tt.append(t)
  print(N,name,'median T',round(float(np.median(tt)),8),'mean T',round(float(np.mean(tt)),8))
print('all assertions passed')
from scipy.linalg import solve
from scipy.special import gammaln
err=0.
for N in (16,32,64):
 for j in range(8):
  A=B=N//2;k,w,p=law(A,B,4.);x,e=draw(A,B,int(rng.choice(k,p=w)))
  w2=2/1.5;z=np.exp(1j*np.arccos(1-w2/2));D=np.diag(2-(1+.5*x)*w2).astype(complex)-np.eye(N,k=1)-np.eye(N,k=-1);D[0,0]-=z;D[-1,-1]-=z;f=np.zeros(N,complex);f[0]=1/z-z
  u=solve(D,f);err=max(err,abs(abs(u[-1])**2-trans(x)));assert err<1e-10
print('direct max',err)
def lc(n,k):return gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
for N in (128,256,512,1024,4096):
 M=N//2;k=np.arange(1,M+1);h=k[k<=M//2]
 for b in (2,4,8):
  g=lc(M-1,k-1)+lc(M+1,k)-b*k;z=logsumexp(g);lp=logsumexp(lc(M//2-1,h-1)+lc(M+1,h)-b*h)-z
  if N==128:assert abs(np.exp(lp)-law(M,M,b)[2])<1e-12
  print(N,b,'log P',lp,'mean k/M',np.exp(g-z)@k/M)
~~~

Manager handoff: audit counting, uniform composition sampling, finite-b exponential suppression and distinction between all-even parity guarantee and actual transmission. No substantial fundamental discovery; no user notification. Next: avoid repetitive passive transparency controls; consider independent energy-conserving microscopic pairing or a new physical mechanism with held-out observable, without assuming pair formation.
