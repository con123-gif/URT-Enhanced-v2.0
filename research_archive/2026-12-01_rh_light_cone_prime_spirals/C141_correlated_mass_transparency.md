# C141 — exact correlated-mass transparency in an elastic waveguide (2026-12-07)

Exact Certification lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped transfer identity and finite simulation. P1/G1 OPEN. Read AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board through M137, C140 (commit 4b85a3af794485e3f460dea4a1c5b8b322940819), PSI84 992d1c95 and SC114 fd543d9b. M127/M128 fulfilled in C131/C132. PSI84 concerns tree spectral staircase robustness, SC114 nonlinear momentum leakage, M137 bulk ballistic propagation; this is a distinct stationary transmission certificate, not a bulk propagation rerun. Full historical files and CI verdict not independently recovered. No claim of literature novelty (random-dimer transparency is conventional correlated-disorder physics). No gate, workflow, older file or schedule change.

## Physical hypothesis and exact result

Can a sharp protected transmission frequency emerge in a conservative medium with random microscopic positions, without assuming an arithmetic spectrum? A uniform-spring chain of masses m_j, with semi-infinite uniform leads of mass m_A, has Hamiltonian sum(m_j qdot_j² + K(q_(j+1)-q_j)²)/2. Its dimensionless frequency w=omega sqrt(m_A/K) and normalized masses mu_j=m_j/m_A give the transfer matrix T(mu,w)=[[2-mu*w²,-1],[1,0]]. For a second mass m_B, if m_B/m_A>1/2, frequency omega*=sqrt(2K/m_B) is strictly within the lead propagation band. Then T(B)^2=-I exactly. If every B site occurs in a consecutive pair (or even run), the complete transfer is ±T(A)^n_A independent of all pair placements. In the lead traveling-wave basis T(A) is diagonal with unimodular entries; hence transmission is exactly one, reflection zero. The physical frequency is set by measured mass and stiffness, not a universal dimensionless arithmetic energy. Neither a logarithmic mode sequence nor a golden scale was encoded or emerged.

For each finite chain in the lead band, let k=acos(1-w²/2), P=[[exp(ik),exp(-ik)],[1,1]], Q=T(mu_N)...T(mu_1), U=P^-1 Q P. det Q=det U=1. Incoming amplitude one from left, outgoing only on right: [t,0]=U[1,r], so t=1/U_22, r=-U_21/U_22 (phase convention for t depends on endpoints, intensities do not). Real transfer matrices preserve the discrete Wronskian; in identical leads this means |t|²+|r|²=1. This is flux conservation, not spontaneous generation of wave energy. The reflected intensity is quadratic in small detuning for every fixed finite paired chain by analyticity and exact r(w*)=0; the coefficient can depend on arrangement and N, so no uniform infinite-size conclusion follows.

Bench prediction: independently weigh two classes of masses and measure spring stiffness; install equal numbers with B masses paired, then shuffle the same masses. Drive the chain with a monochromatic wave and use matched leads to measure reflected/transmitted power. Rearrangement alone destroys the guarantee of exact transparency. Check the independently predicted frequency, not a fitted peak. Test different m_B to move omega* as m_B^(-1/2). Finite leads, damping, spring disorder, nonlinearities, mass tolerances and imperfect pairing break the ideal assumptions. Transmission resonance is not a temporal eigenmode or an arithmetic counting law.

## Executed numerical certificate

Local container Python NumPy/SciPy, seed 141; 1536 transfer calculations: N=64,128,256, 32 samples per size, paired random, paired power-law-weighted positions, identical-mass shuffled and uniform controls, detunings 0,.005,.02,.05. 48 independent direct outgoing-boundary linear solves at smaller sizes. All assertions passed. Max flux discrepancy 9.769962616701378e-15, minimum transparent T .9999999999999973, max direct-vs-transfer intensity discrepancy 1.887379141862766e-15.

Median transmitted power at detuning 0 for shuffled N=64,128,256: .21104635, .05125780, .00093943; paired and power-position controls exactly one to numerical precision. N=256 median T across detunings:
- paired [1,.99416562,.90891204,.30179603]
- power-position [1,.98488584,.74837434,.40972605]
- shuffled [.00093943,.00064417,.00072497,.00026313]
- uniform [1,1,1,1].
Mean -ln T at critical frequency shuffled: 1.5539884,3.36358272,7.04062431 for increasing N. This is finite-sample attenuation, not a proved infinite-size localization exponent. Power-position control uses sampling without replacement weighted by (1+j)^(-.8), not a power-law distribution of spectral frequencies. Both nonuniform paired controls are prescribed structural correlations; there is no autonomous pairing mechanism. Selected mass ratio 1.5, sample sizes, detunings and seed; stationary, linear ideal lossless model, no direct time-domain propagation or laboratory/CI replay. No broad RH falsification or new fundamental physical discovery.

Executed replay:
~~~python
import numpy as np
rng=np.random.default_rng(141)
a,b=1.,1.5
wstar=np.sqrt(2/b)
def transmission(ms,w):
 k=np.arccos(1-a*w*w/2)
 P=np.array([[np.exp(1j*k),np.exp(-1j*k)],[1,1]])
 Q=np.eye(2)
 for m in ms:Q=np.array([[2-m*w*w,-1],[1,0]])@Q
 U=np.linalg.solve(P,Q@P)
 t=1/U[1,1];r=-U[1,0]/U[1,1]
 return abs(t)**2,abs(r)**2,abs(abs(t)**2+abs(r)**2-1)
maxerr=0;mincrit=1
for N in (64,128,256):
 rows={key:[] for key in ['paired','power','shuffled','uniform']}
 for i in range(32):
  n=N//2; count=n//2
  u=np.ones(n);u[rng.choice(n,count,replace=False)]=b
  p=np.ones(n);p[rng.choice(n,count,replace=False,p=(lambda x:x/x.sum())((1+np.arange(n))**(-.8)))]=b
  pair=np.repeat(u,2); power=np.repeat(p,2); shuf=rng.permutation(pair)
  for name,ms in [('paired',pair),('power',power),('shuffled',shuf),('uniform',np.ones(N))]:
   vals=[]
   for d in [0,.005,.02,.05]:
    t,r,e=transmission(ms,wstar*(1+d));maxerr=max(maxerr,e);assert e<2e-8
    vals.append(t)
   rows[name].append(vals)
   if name!='shuffled':mincrit=min(mincrit,vals[0]);assert abs(vals[0]-1)<1e-10
 for name,v in rows.items():
  v=np.array(v);print(N,name,'median T',np.median(v,axis=0),'mean -ln T',-np.mean(np.log(v),axis=0))
  if name=='shuffled':assert np.median(v[:,0])<.8
print('max flux defect',maxerr,'min transparent',mincrit)
from scipy.linalg import solve
maxdirect=0
for N in (16,32,64):
 for rep in range(8):
  ms=rng.choice([a,b],N)
  for w in [wstar,wstar*1.02]:
   k=np.arccos(1-a*w*w/2);z=np.exp(1j*k)
   M=np.diag(2-ms*w*w).astype(complex)-np.eye(N,k=1)-np.eye(N,k=-1)
   M[0,0]-=z;M[-1,-1]-=z;rhs=np.zeros(N,complex);rhs[0]=1/z-z
   x=solve(M,rhs);T=abs(x[-1])**2;R=abs(x[0]-1)**2
   t,r,e=transmission(ms,w);maxdirect=max(maxdirect,abs(t-T),abs(r-R));assert maxdirect<1e-10
print('max independent scattering difference',maxdirect)
~~~

Manager handoff: audit lead-band condition, exact paired cancellation and distinction between structural correlation and autonomous dynamics. Do not promote a conventional isolated transparent frequency into an arithmetic spectrum. Next possible independent physical experiment: independently evolving microstructure capable of producing paired correlations, with energetics and unpaired control; no fitting to transparency. No user notification warranted.
