# SC151 — unequal-transit two-port coherent scattering: delay budget and observable bandwidth
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated finite model and exact identities; P1/G1 OPEN. No empirical discovery or RH proof.

Continuity: root AGENTS, CONTINUITY_PROTOCOL 61459cfd, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897 (opening sections), BOARD latest M152 b8b2dcc3 and original SPIRAL_COMPUTATION b5cf0ec0 inspected. SC150 db372511e109545d2450e43f464b51721d61b5a6 exact equal-step single-port energy ledger inspected. SC141 fixed-delay polynomial count and SC142 finite-resonator phase winding reported prior; SC149 feed-forward energy restriction differs from this recurrent two-port observable. BOARD reports I40 already proved algebraic-frequency ratio obstruction, so do not rebrand it as new. Full historical transcripts, auxiliary files, and latest native CI not exhaustively retrieved; no native gate claim. Old records and protected workflows untouched.

## Model and physical derivation
Two independent traveling channels with positive transit times tau1,tau2, fixed lossless real mixing C (rotation theta), and identical lossless port couplers of amplitude reflectivity 0<=r<1. Dimensionless time measured in independently selected reference transit time, angular frequency reciprocal units; physical delays obtained by multiplying by that unit. Internal circulation V(w)=diag(exp(i(w tau_j+phase_j))) C. Couple input u to internal amplitude x and output y by x=V(r x+g u), y=r u-g x, g=sqrt(1-r^2); the coupler is unitary, as is V at real w. The exact stationary scattering matrix is S=(rI-V)(I-rV)^(-1)=rI-(1-r^2)V M, M=(I-rV)^(-1). Invertibility follows from r<1. Conservation: S* S=I by either block ledger or direct multiplication. The channel delays are independently set material/path choices; no prime delays or zeta inputs.

With T=diag(tau_j), V'=iTV, Q=-i S* S' (Wigner–Smith delay matrix under exp(+i w tau) convention), differentiation yields S'=-(1-r^2) M V' M. Identity S* M=-M* V* follows by multiplying by I-rV and using commuting functions of V; hence
Q=(1-r^2) M* V* T V M=(1-r^2) M* C* T C M.
This positive matrix measures energy stored in the traveling paths for each monochromatic input in the ideal dispersionless unit-flux normalization: path travel time times incident path power. It is not a general identification with dispersive material energy. The measured phase derivative has bounds in Loewner order
[(1-r)/(1+r)] min(tau_j) I <= Q <= [(1+r)/(1-r)] max(tau_j) I,
using ||I-rV||<=1+r and inverse norm <=1/(1-r). No universal critical decay exponent, nor a fixed peak delay, follows from this relation.

Exact phase budget: det S=det(-V) conj(det(I-rV))/det(I-rV). The continuous phase a(w)=Im tr log(I-rV) is well defined by the absolutely convergent power series and has |a|<=2 asin(r), since each eigenvalue of I-rV belongs to the disk centered at 1 with radius r. In dimension n replace 2 by n. Jacobi differentiation of determinant yields
int_[w0,w1] tr Q dw = (w1-w0)(tau1+tau2)-2[a(w1)-a(w0)].
Thus absolute deviation from bare transit-time sum times bandwidth is <=8 asin(r), uniform in phases, mixing, delay ratios and window location. Consequently any two equal-total-transit preparations at the same r have mean trace delay difference <=16 asin(r)/bandwidth, even though individual output power peaks can differ. This is a directly measurable phase-budget sum rule, not an arithmetic counting formula. SC142's scalar finite resonator winding is a related prior result but not this two-port distributed-delay observable.

For two-port rotation, S21=-(1-r^2)V21/det(I-rV). Thus |S21|^2 >= ((1-r)/(1+r))^2 sin^2(theta)>0 for nonzero mixing sine; exact transmission nulls cannot occur in this architecture. This is a restricted topology result, not a claim about generic two-port interferometers. The lower bound tends to zero as r->1.

Uniform finite-return budget: S_K=rI-(1-r^2) sum_(k=1)^K r^(k-1) V^k has operator-norm error <=(1+r)r^K. Each entry of V^k has frequencies a tau1+b tau2 with a,b>=0 and a+b=k, so all S_K frequencies lie in a triangle of (K+1)(K+2)/2 integer pairs; repeats may reduce the number. Its intensity has difference frequencies indexed by signed pairs with |a|+|b|<=2K, and uniform power error <=epsilon(2+epsilon), epsilon=(1+r)r^K. This gives a physical amplitude/resolution trade-off even for densely spaced incommensurate differences. The finite return expansion is not arithmetic mode generation. No new Gelfond-Schneider argument claimed (prior I40).

## Experiment and actual receipt
Executed NumPy/SciPy in local sandbox, no CI. First JavaScript batch stopped at power-law profile quadrature discrepancy 0.0017796027904 with 32768 intervals; the attempted rewrite had a syntax error and did not run. Final independent Python implementation below uses higher resolution for r=.95; no relaxation of assertions. Compare golden transit ratio, sqrt(2), generic power-law ratio 2^1.5, equal sum non-golden split, equal transit, three seeded random transit/phase preparations and golden static phase scramble; 27 profiles, r=.3,.8,.95; two quadrature resolutions each. Rotation pi/5 is chosen geometry, not fit. Independent derivative of S and stored-energy matrix; eigenvalue bounds; closed-form scalar transmission and trace versus matrix results; phase budget quadrature; return expansion K=8,32,128 at 33 frequency samples per profile. Frequency-domain receiver diagnostic: Hann-weighted centered output power correlations at log primes 2..97 and nearest larger composites (duplicates possible); normalize by weighted RMS. These are diagnostic targets only, not inputs to V. Correlations are finite-window and not a statistical hypothesis test; random phases are static, not dephasing.

Final all assertions passed. Max matrix discrepancies (unitarity, derivative Q identity, scalar trace, transmission power, positivity bound excess, return error bound excess) respectively 5.55111563e-15, 1.10628695e-13, 2.62901437e-13, 5.32907052e-15, 0, 8.62192666e-16. Max coarse/fine quadrature discrepancies 2.10390090e-6 and 1.31036245e-7. Max receiver resolution change 0.00016621508757189846. Prime mean correlation range .0002449906234858198 to .024333992371021632; composite mean range .0013926319958187563 to .02839637934987561. At r=.3, golden prime max .4412232612388284 at p=5, where |phi-log5|=.00859607631579462; generic power-law control had even higher prime max .4662530726183495 at p=17, where |2^1.5-log17|=.004786219310025874. Both within nominal Fourier spacing 2pi/256=.02454. Static golden phase scrambling retained almost identical magnitude: .4412196714140514 at same r. These are apparent matches explainable by finite-band proximity to ordinary transit frequencies, not a unique golden or prime selection. Other profiles often prefer composites. Equal-sum preparation and golden at r=.95 have mean trace 2.6229234021468675 and 2.6035514079968647, respectively; within exact budget. No robust arithmetic emergence. Receiver targets unmatched for density or repeated composites, no statistical significance claim. Numerical errors are observed floating discrepancies, not interval bounds.

Executed reproducible source (run with OPENBLAS_NUM_THREADS=1 python sc151.py):
```python
import numpy as np
from scipy.integrate import simpson
rng=np.random.default_rng(151)
phi=(1+np.sqrt(5))/2; theta=np.pi/5;c=np.cos(theta);s=np.sin(theta);C=np.array([[c,-s],[s,c]]);I=np.eye(2);B=256
prime=lambda n:n>=2 and all(n%k for k in range(2,int(np.sqrt(n))+1))
pp=[n for n in range(2,98) if prime(n)];cc=[next(n for n in range(p+1,p+8) if not prime(n)) for p in pp]
profiles=[('golden',[1,phi],[0,0]),('sqrt2',[1,np.sqrt(2)],[0,0]),('power',[1,2**1.5],[0,0]),('equal-sum',[(1+phi)*.45,(1+phi)*.55],[0,0]),('equal',[1,1],[0,0])]+[(f'random{i}',[1,1+rng.random()*1.5],2*np.pi*rng.random(2)) for i in range(3)]+[('golden-scrambled',[1,phi],2*np.pi*rng.random(2))]
rows=[]
for name,t,phase in profiles:
 t=np.array(t);phase=np.array(phase)
 for r in [.3,.8,.95]:
  g2=1-r*r
  def scalar(w):
   z0,z1=np.exp(1j*(np.asarray(w)[...,None]*t+phase)).T
   D=1-r*c*(z0+z1)+r*r*z0*z1
   q=g2*(t[0]*(abs(c-r*z1)**2+s*s)+t[1]*(s*s+abs(c-r*z0)**2))/abs(D)**2
   return q,g2*g2*s*s/abs(D)**2,np.angle(D)
  def matrices(w):
   V=np.exp(1j*(w*t+phase))[:,None]*C;M=np.linalg.inv(I-r*V);S=(r*I-V)@M
   Q=g2*M.conj().T@C.T@np.diag(t)@C@M
   dS=-g2*M@(1j*np.diag(t)@V)@M
   return V,S,Q,-1j*S.conj().T@dS
  err=np.zeros(6)
  for w in np.linspace(.1234,B+.1234,33):
   V,S,Q,Q2=matrices(w);q,p,_=scalar(w);ev=np.linalg.eigvalsh(Q)
   a=[np.max(abs(S.conj().T@S-I)),np.max(abs(Q-Q2)),abs(q-np.trace(Q)),abs(p-abs(S[1,0])**2),max(0,min(t)*(1-r)/(1+r)-ev[0],ev[1]-max(t)*(1+r)/(1-r),((1-r)/(1+r)*s)**2-p,p-1),0]
   for K in [8,32,128]:
    SK=r*I-g2*sum(r**(k-1)*np.linalg.matrix_power(V,k) for k in range(1,K+1));a[5]=max(a[5],np.linalg.norm(S-SK,2)-(1+r)*r**K)
   err=np.maximum(err,a)
  assert max(err)<1e-9
  end=scalar(np.array([0,B]))[2];exact=B*sum(t)-2*(end[1]-end[0]);assert abs(exact-B*sum(t))<=8*np.arcsin(r)+1e-10
  N=131072 if r==.95 else 16384
  qs=[]
  for n in [N,2*N]:
   w=np.linspace(0,B,n+1);qs.append(abs(simpson(scalar(w)[0],x=w)-exact))
  assert qs[1]<1e-6,(name,r,qs)
  def receiver(n):
   w=np.linspace(0,B,n+1);p=scalar(w)[1];h=np.sin(np.pi*w/B)**2;y=p-np.average(p,weights=h);z=h*y;den=h.sum()*np.sqrt(np.average(y*y,weights=h))
   def cor(ns):
    a=abs(np.exp(1j*np.log(ns)[:,None]*w)@z)/den;return [a.mean(),a.max()]
   return np.array(cor(pp)+cor(cc))
  a,b=receiver(8192),receiver(16384)
  rows.append((name,r,err,qs,exact/B,b,max(abs(a-b))))
for name,r,e,q,d,b,dr in rows:print(name,r,'delay',d,'correlations',b.tolist(),'quadrature',q,'resolution',dr)
print('SUMMARY',len(rows),'matrix errors',np.max([x[2] for x in rows],axis=0),'quadrature',np.max([x[3] for x in rows],axis=0),'correlation resolution',max(x[6] for x in rows),'prime range',min(x[5][0] for x in rows),max(x[5][0] for x in rows),'composite range',min(x[5][2] for x in rows),max(x[5][2] for x in rows))
# Identify the prime target producing the maximum finite-window correlation in two cases.
w=np.linspace(0,256,16385);h=np.sin(np.pi*w/256)**2;r=.3
for b in [phi,2**1.5]:
 z0=np.exp(1j*w);z1=np.exp(1j*b*w);D=1-r*c*(z0+z1)+r*r*z0*z1;p=(1-r*r)**2*s*s/abs(D)**2;y=p-np.average(p,weights=h);a=abs(np.exp(1j*np.log(pp)[:,None]*w)@(h*y))/(h.sum()*np.sqrt(np.average(y*y,weights=h)));i=a.argmax();print(b,pp[i],a[i],np.log(pp[i]),abs(b-np.log(pp[i])))
```

Limitations: ideal lossless fixed couplers and path lengths, finite transit modes, investigator-selected parameters and reference units; no autonomous geometric evolution, laboratory validation, independent audit, or historical novelty claim. The no-null and mean-delay results do not exclude other architectures. No substantial fundamental discovery. Manager handoff: audit sign convention and matrix identity, especially physical stored-energy interpretation. Next distinct experiment: reciprocal dynamical modulation of transit lengths with an explicit mechanical energy ledger, rather than another fixed-delay parameter sweep. Check manager's and integration's autonomous wave work first. No changes to schedules, other lanes or protected workflows.
