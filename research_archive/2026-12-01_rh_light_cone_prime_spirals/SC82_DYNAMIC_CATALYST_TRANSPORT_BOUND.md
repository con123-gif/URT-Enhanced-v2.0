# SC82 — dynamic catalytic phase does not remove the finite-time broadband transport bottleneck
2026-12-05. Spiral Computation; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Hamiltonian inequality. P1/G1 OPEN. Root AGENTS and continuity (61459cfddab270c187cf628ed60b84749d290a0c) read, BOARD 3a0f0f14124eaa9a56417578a8718e7e2e05a870 (M79) tail read; exact SC81 commit fa61c5034ca66507265f6a0b7ab5ec61a87aeb73 diff retrieved, SC80 and SC79 scope recovered through SC81. Prior conversation retrieval returned 1 Dec golden-tunnel controls (golden frequency rank 101/201), constructed prime resonators and causal receiver discussions; full transcripts and raw historical receipts not retrieved, no reuse of their numerical claims as verified evidence. Earlier SC81 established small-catalyst bright conversion and a random ensemble bound in the reflection-fixed linear sector. This cycle removes reflection, fixed mediator phase and random-phase assumptions, at the cost of an explicit duration restriction. Separate research project: no old Cathedral queue, registry, protected workflow, board or other specialist edits; exhaustive auxiliary retrieval and unrelated Cathedral preflight incomplete. No novelty priority claim.

## Model and exact deterministic transport obstruction
Use SC81's N even periodic momenta j, a receiver a, reservoir z, two mediator modes b,c. A_+=sum conj(a_j) z_(j-1), A_-=sum conj(a_j) z_(j+1), D_j=4J sin^p(pi j/N), p=2,4, J>0. Hamiltonian H=sum D_j |a_j|² + 2K Re[b conj(c) A_+ + c conj(b) A_-], K>0. Canonical equations i dot v=partial H/partial conj(v). Positive carrier terms proportional to the separately conserved actions may be added as in SC81. Q=||a||²+||z||²=1, B=|b|²+|c|², H are exactly conserved, global solutions by boundedness. Prepare a=0, hence H=0; z arbitrary deterministic phases, occupations |z_j(0)|²<=M/N for M independent of N. No reflection or equality of mediator populations, no externally specified phase history or detuning drive. K has frequency/action units; kappa=K B has frequency units in Q=1 convention; use J as frequency unit. Define P(t)=||a(t)||² and r_j=min(j,N-j). At all times,
  sum D_j |a_j|² <= 2 kappa sqrt(P(1-P)) <= kappa.
Proof: |b conj(c)|<=B/2 and each |A_±|<=sqrt(P(1-P)), apply H=0. Thus action in receiver with r>=m is bounded by kappa/d_m, d_m=4J sin^p(pi m/N), 1<=m<=N/2.

Independent transport restriction: define f_j=clip(1-max(0,r_j-m)/w,0,1), w positive integer. F=sum f_j (|a_j|²+|z_j|²). The diagonal dispersion does not affect F; paired currents between a_j and z_(j±1) cancel except for the difference of the f weights. Explicitly, up to a common choice of current sign,
  F'=2 Im sum_j [K b conj(c) conj(a_j) z_(j-1)(f_j-f_(j-1)) + K c conj(b) conj(a_j) z_(j+1)(f_j-f_(j+1))].
Since cyclic adjacent r differ by at most one, |F'|<= 2 kappa sqrt(P(1-P))/w<=kappa/w, independently of the trajectory-dependent mediator phases and populations. This is a momentum-index transport estimate, NOT a claim of real-space superluminal or causal speed. No stochastic closure.
Consequently for every t>=0, integer m,w>=1 with m<=N/2,
  P(t) <= F(0) + kappa t/w + kappa/d_m
       <= M[2(m+w)+1]/N + kappa t/w + kappa/[4J (2m/N)^p].
First inequality: receiver contribution for r<=m is at most F(t); the complementary part is bounded by detuning. Second: f support contains at most 2(m+w)+1 sites even if this exceeds N, and sine concavity. These are all-time inequalities (not necessarily small for all t). They use the physical relative phase only through the conserved mediator action; no approximation to the mediator equations.
Let epsilon=kappa/J<=1. For jointly N->infty, epsilon->0 and kappa t/N->0, choose m=max(1,floor((N/2)*epsilon^(1/(p+1)))) or ceil of that expression (use ceil to avoid reducing detuning), w=max(1,ceil(sqrt(N*kappa*t))). For sufficiently small epsilon and large N, m<=N/2 and w<=N/2. This yields
  P(t)=O_M,p(epsilon^(1/(p+1)) + sqrt(kappa t/N) + 1/N).
In particular arbitrary mediator dynamics and arbitrary phases cannot give finite yield from bounded broadband occupations on time t=o(N/kappa) in the weak-coupling limit. Equivalently if P(t)>=eta>0 fixed, sufficiently small epsilon and large N imply kappa*t>=c_(eta,M,p) N. This is a necessary time scaling, not a proof that O(N/kappa) capture is attainable. The bound is not the sharper SC81 ensemble exponent or its uniform-in-time vanishing; neither property is extended here. At fixed N with bright resonant input the SC81 escape is not contradicted: M scales with N. Nor is the lower bound independent of mode geometry: replacing nearest-index steps with long jumps changes the current bound.

## Physical discriminator
Independently calibrate receiver dispersion, mediator coupling and total mediator action. Prepare reservoir broadband with bounded maximum modal occupation, receiver empty, and unequal counterpropagating mediator populations with varied relative phases. Measure absolute converted action and both mediator intensities, not normalized spectral purity alone. Compare receiver quadratic/quartic dispersion, flat vs generic exponent-2 power-law occupations, golden vs sqrt(2) phase preparation, and independent random phases. At fixed weak coupling and finite scaled duration, increase N while maintaining bounded occupations. The inequality forbids order-one yield as epsilon->0 and kappa*t/N->0 even if mediator populations oscillate strongly. Observed capture exceeding the bound (with independently measured parameters and measurement uncertainties accounted for) falsifies this nearest-index conservative Hamiltonian description. Additional momentum jumps, losses, forcing, detuned reservoir or initial receiver action are outside assumptions. No target arithmetic spectrum encoded; no fundamental physical identification.

## Executed numerical receipt
Local container NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1. Full nonlinear mediator equations, no parity reduction. N=32,64,128; p=2,4; kappa=.02,.08, J=K=1; 12 preparations per configuration, each at two tolerances, 288 trajectory integrations total, 61 output times on tau=kappa*t in [0,6]. Flat and power-law profiles, four random phases and two deterministic golden/non-golden controls per profile. Initial mediator normalized populations .13,.29,.54,.81,.37,.67; independent relative phases. Q,B,H checked (B error expressed relative to initial B), every integer ramp checked against its bound at each sampled time. All programmed assertions passed. Max Q error 1.8830714765272205e-11, relative B 7.489564524121306e-13, H 7.117454195459949e-11, absolute receiver action timestep/tolerance refinement discrepancy 4.8713882372375394e-9. No positive receiver bound excess; ramp excess <=6.661338147750939e-16. Max mediator population fraction change .8064823362357202; max wrapped phase change 3.1329702785848705 radians across runs (initial phase subtracted; undefined at exact zero, not a winding count). Full mediator motion is present. Small sample uncertainty, finite duration, and broad upper envelope (often trivial at N=32). No claim of saturation or limiting exponent measured.
N=128, kappa=.02, flat final P means (four random preparations), SE, golden, nongolden: p=2 .0393550743,.0037448002,.0494449973,.0262335340; p=4 .1173202964,.0070190505,.0931487152,.1094774928. Power-law random mean final respectively .0701953831,.1706867124. Maximum P over all 12 preparations and sampled times respectively .0982444448,.2566368090; optimized flat ramp upper bound at final time .6739749680,.8458719668. Golden not universally superior. These are finite controls, not statistics of nature. Physical initial energy varies with B if carrier terms included.

Exact executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(821205)
phi=(1+np.sqrt(5))/2
rows=[]
for N in [32,64,128]:
 j=np.arange(N); r=np.minimum(j,N-j); ncase=12
 for p in [2,4]:
  D=4*np.sin(np.pi*j/N)**p
  for kappa in [.02,.08]:
   # K=1, B=kappa. b=sqrt(B)*u; tau=B*t. Mediator responds at rate 1/B in tau.
   occ=np.stack([np.ones(N)/N]*6+[(1+r/(N/2))**(-2)/np.sum((1+r/(N/2))**(-2))]*6)
   theta=rng.uniform(0,2*np.pi,(ncase,N));theta[4]=theta[10]=2*np.pi*j*j/phi**2;theta[5]=theta[11]=2*np.pi*j*j/np.sqrt(2)
   fractions=np.tile([.13,.29,.54,.81,.37,.67],2); rel=rng.uniform(0,2*np.pi,ncase)
   u=np.stack([np.sqrt(fractions),np.sqrt(1-fractions)*np.exp(1j*rel)],axis=1)
   y0=np.concatenate([np.zeros((ncase,N)),np.sqrt(occ)*np.exp(1j*theta),u],axis=1).ravel()
   def quantities(y):
    a,z=y[:,:N],y[:,N:2*N]; b,c=y[:,-2],y[:,-1]; q=b*c.conj(); Ap=np.sum(a.conj()*np.roll(z,1,axis=1),axis=1); Am=np.sum(a.conj()*np.roll(z,-1,axis=1),axis=1)
    return a,z,b,c,q,Ap,Am
   def rhs(t,y):
    a,z,b,c,q,Ap,Am=quantities(y.reshape(ncase,-1)); h=q[:,None]
    da=D*a/kappa+h*np.roll(z,1,axis=1)+h.conj()*np.roll(z,-1,axis=1)
    dz=h.conj()*np.roll(a,-1,axis=1)+h*np.roll(a,1,axis=1)
    db=c*(Am+Ap.conj())/kappa; dc=b*(Ap+Am.conj())/kappa
    return (-1j*np.concatenate([da,dz,db[:,None],dc[:,None]],axis=1)).ravel()
   ts=np.linspace(0,6,61)
   # precompute all integer ramp bounds, including exact initial mass (stronger than M cap)
   m,w=np.meshgrid(np.arange(1,N//2+1),np.arange(1,N//2+1),indexing='ij');m=m.ravel();w=w.ravel()
   f=np.clip(1-np.maximum(0,r[None,:]-m[:,None])/w[:,None],0,1)
   initial=occ@f.T; det=4*np.sin(np.pi*m/N)**p
   bounds=np.minimum(1,np.min(initial[:,:,None]+ts[None,None,:]/w[None,:,None]+kappa/det[None,:,None],axis=1))
   def run(tol):
    sol=solve_ivp(rhs,(0,ts[-1]),y0,t_eval=ts,method='DOP853',rtol=tol,atol=tol*.05);assert sol.success
    P=[];eQ=eB=eH=eBound=eRamp=0.; maxB=0.; maxphase=0.
    for it,y in enumerate(sol.y.T):
     a,z,b,c,q,Ap,Am=quantities(y.reshape(ncase,-1)); A=abs(a)**2;Z=abs(z)**2;P.append(A.sum(axis=1));
     eQ=max(eQ,np.max(abs((A+Z).sum(axis=1)-1)));eB=max(eB,np.max(abs(abs(b)**2+abs(c)**2-1)));eH=max(eH,np.max(abs(A@D+2*kappa*np.real(q*Ap+q.conj()*Am))));eBound=max(eBound,np.max(P[-1]-bounds[:,it]));eRamp=max(eRamp,np.max((A+Z)@f.T-initial-ts[it]/w));maxB=max(maxB,np.max(abs(abs(b)**2-fractions)));maxphase=max(maxphase,np.max(abs(np.angle(q*np.exp(1j*rel)))))
    assert max(eQ,eB,eH)<2e-6 and max(eBound,eRamp)<2e-6
    return np.array(P).T,(eQ,eB,eH,eBound,eRamp,maxB,maxphase),sol.nfev
   coarse,_,_=run(2e-8); fine,err,nfev=run(2e-10); ref=np.max(abs(coarse-fine));assert ref<2e-6
   row=(N,p,kappa, *err,ref,nfev, np.mean(fine[:4,-1]), np.std(fine[:4,-1],ddof=1)/2, fine[4,-1],fine[5,-1],np.mean(fine[6:10,-1]),np.max(fine),np.max(bounds[:4,-1]));rows.append(row);print(row,flush=True)
print('trajectories',len(rows)*ncase*2,'maxQ,B,H,bound,ramp,ref',*[max(x[i] for x in rows) for i in [3,4,5,6,7,10]],flush=True)
~~~

## RESUME HERE / manager handoff
SC81 reflection and randomized covariance not required for new finite-time obstruction; full nonlinear dynamics tested. This is standard conservation plus bounded current, no fundamental discovery or decisive broad falsification; no notification. Independent audit and physical implementation outstanding; no CI execution claimed. Next investigate whether autonomous long-jump coupling with an independently derived distribution of mediator momenta can change transport speed without imposing the desired spectrum; replace nearest-step Lipschitz bound with actual measured jump moment and compare energy conservation. Avoid further routine sweeps of the same nearest-neighbour family. No arithmetic inference, no schedule changes.
