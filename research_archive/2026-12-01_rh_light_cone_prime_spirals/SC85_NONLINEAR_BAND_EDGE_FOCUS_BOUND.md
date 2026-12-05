# SC85 — autonomous Kerr focusing near the upper lattice band: conserved localization/receiver ceiling
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped inequalities; P1/G1 OPEN. Manager handoff in this file only. Preflight: root AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d; continuity 61459cfddab270c187cf628ed60b84749d290a0c; research state 91e1c96fdf5cc470174397d83fde377bc05685fd; protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461; manager M82 BOARD 426604f39d664ee49e78d597ee7790a2b77b31c4; SC84 source blob 88f8dc63880cdde08bc01beb181c8aad1bd0afb0 commit e43c8e238d0c6dfd38500c0292f5c038cb82bdb0. Prior conversation search recovered Dec 1 golden tunnel relative phase, Nov 26 recursive spiral geometry, Nov 30 p-way split model (encoded arithmetic), Dec 2 homogeneous Kerr centroid obstruction (different observable, no autonomous winding), no verified prior bound for this reciprocal nonlinear near-upper-band receiver. Historical recovery incomplete; prior raw certificates not rerun. Separate user-directed research supersedes old Cathedral queue, no old queue/registry/workflow/gate edits. No novelty priority claim.

## Model and exact energy inequality
Even periodic N sites, D=J(2I-S-S*) for shift S, J>0, receiver a and source z. Independent mediator b with self-adjoint L bounded above by lambda_b. Let H=<a,Da>+<z,Dz>+<b,Lb> -(u/2) sum|z_x|^4 + 2g Re sum |b_x|^2 conj(a_x) z_x, u>0 (focusing onsite cubic), real g. Hamilton equations i a'=Da+g|b|²z; i z'=Dz-u|z|²z+g|b|²a; i b'=Lb+2g Re(conj(a)z)b. H,Q=||a||²+||z||²=1,B=||b||²>0 are constant by Hamiltonian dynamics and two phase symmetries. Finite smooth bounded dynamics global. Initial a=0, ||z||=1. Frequencies J,u,g times normalized action as appropriate; kappa=|g|B is frequency; time in units of J^-1 in experiment. No prime frequencies encoded.

Define G=4J+lambda_b B-H(0)>=0, P=||a||², M=||z||_infty. Deficit K_z=<z,(4JI-D)z>=J sum |(-1)^x z_x-(-1)^(x-1) z_(x-1)|² (even N). Similarly K_a and K_b=lambda_b B-<b,Lb> are nonnegative. Exactly,
K_a+K_z+K_b+(u/2)sum|z|^4=G+2g Re sum |b|² conj(a)z <= G+2kappa M sqrt(P).
This gives an all-time focusing limitation at upper kinetic band, independent of actual source self-focusing, receiver and mediator feedback. For f_x=(-1)^x z_x, ||f||²=1-P, total variation TV(sum of absolute adjacent differences of |f|²) <=2||f|| ||difference f|| by Cauchy-Schwarz. On a cycle range(max-min) <=TV/2, hence M² <= (1-P)/N+sqrt((1-P)K_z/J). Thus K_z >= J (M²-1/N)_+². Also sum|z|^4>=M^4. In particular
(u/2) M^4 + J (M²-1/N)_+² <= G+2 kappa M.
Let m_* be the largest m in [0,1] satisfying this scalar inequality. The left-minus-right function is strictly convex for positive m and nonpositive at zero, so if its value at 1 is positive use the unique positive crossing, otherwise m_*=1. Then M(t)<=m_* for all t. The receiver rate is |P'|<=2 kappa M sqrt(P), so with initial P=0, sqrt(P)<=kappa integral M <= kappa t m_* (regularize sqrt(P+epsilon) and take epsilon down). Physical prediction:
P(t)<=min(1,(kappa t m_*)²).
Can tighten with measured P in the energy bound; no assumption about the phase of b, localization history, or linearity of the source. For fixed u>0, from (u/2)M^4<=G+2kappa M either M^4<=4G/u or M^3<=8kappa/u, giving the simpler m_* upper bound min(1,max((4G/u)^(1/4),(8kappa/u)^(1/3))). Consequently any joint near-upper-band weak-coupling limit G,kappa->0 with u fixed has P->0 uniformly at bounded normalized interaction time kappa t, even though the source can self-focus. This is not claimed for generic broadband occupations with O(J) G, for fixed nonzero kappa, other nonlinearity signs, or much longer times. The sign matters: at lower band, focusing energy can cancel positive gradient energy, so the corresponding small-energy argument is unavailable. Note this is a conservation result with a bounded lattice band, not a continuum collapse theorem. A source-only focusing term is deliberately assumed rather than derived from arithmetic.

## Executed experiment
Local container Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1 python /tmp/sc85.py, exit 0. N=24,48,96; J=g=1,u=2,B=.04, tau=kappa*t in [0,2], 101 sample times, two eps values (.05,.4), increment magnitude power exponents 0 and 2, lower/upper source band, six randomized orderings and golden, non-golden and ordered phase controls per group, two tolerances. Total 432 individual trajectories (216 preparations at two numerical tolerances); 24 batches at each tolerance. Mediator dynamical with L=D and fixed initial staggered Gaussian envelope; source phase control uses permutation of identical signed bond increments, so initial source norm, nonlinear energy AND kinetic energy are matched within each group, checked numerically at 1e-13. Exact reason: sum of increments zero and each term in the kinetic energy is (2-2cos increment)/N (or 2+2cos increment at upper edge), independent of permutation. Groups differ in energy across exponent, eps and edge. Randomized orderings are not iid Fourier phases. Upper and lower paired, not independent draws. All programmed assertions succeeded; max Q drift 2.30765684e-9, relative B drift 3.81963017e-9, absolute H drift 9.52251522e-9, positive discrete Sobolev excess zero, max coarse/fine P or peak discrepancy 6.69854227e-8. Every sampled peak and P satisfied the respective ceilings within tolerance. These are numerical checks, not rigorous error enclosures. No extrapolation to infinite N or G,kappa->0 from these runs.

N=24, eps=.05, exponent 0: lower edge average random max peak .542314888 versus upper .226297869, initial peak .204124145. Final mean P lower .00172463701 (SE .00033249534), upper .00141530404 (SE .00002213451). Upper G=.04635778674, m_*=.47444094; lower root clipped at 1. N=96, eps=.05, exponent 0 upper G=.01510778771, m_*=.39789133, mean random max peak .119011919 (initial .102062073), final mean P .00104668795 (SE .00000795384); golden/non-golden final P .00105105/.00105493. N=96, eps=.4, exponent 0: lower/upper random peak .28207168/.21444836, final P .00068335809/.00093049311. Exponent 2, same N and eps: lower/upper peak .22827569/.17667696, final P .00079879831/.00108336918. Thus less localization at upper edge in these paired controls does not imply lower final yield in every case. N=24 lower eps=.05 exponent 0 golden P .00060178 vs non-golden .00196916; lower eps=.4 exponent 0 golden .0032805 vs non-golden .00286116. No universal golden advantage. Only six random samples per group, SE descriptive, no independent significance claim. The peak ceilings are loose; at tau=2 the P ceiling may be trivial for some groups. No independently generated prime-log spectrum. Physical prediction is the all-time envelope and the joint limiting exclusion, not a fitted numerical exponent.

Exact executed replay (Python):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(851205)
phi=(1+np.sqrt(5))/2
J=1.; u=2.; g=1.; B=.04; k=g*B; T=2.; ts=np.linspace(0,T,101)
maxerr=np.zeros(5); count=0
# All source phases are permutations of the same signed bond increments in a group.
for N in (24,48,96):
 x=np.arange(N); stagger=(-1.)**x; D=4*np.sin(np.pi*x/N)**2
 def op(v): return np.fft.ifft(D*np.fft.fft(v,axis=-1,norm='ortho'),axis=-1,norm='ortho')
 def kin(v): return np.sum(abs(v-np.roll(v,1,axis=-1))**2,axis=-1)
 for eps in (.05,.4):
  for exponent in (0,2):
   q=(1+np.arange(N//2)/(N/2))**(-exponent); inc=eps*np.r_[q,-q]
   perm=[rng.permutation(N) for _ in range(6)]
   perm += [np.argsort((x/phi**2)%1),np.argsort((x/np.sqrt(2))%1),np.arange(N)]
   names=['random']*6+['golden','nongolden','ordered']
   z0=np.exp(1j*np.c_[np.zeros(len(perm)),np.cumsum(inc[np.array(perm)],axis=1)[:,:-1]])/np.sqrt(N)
   assert np.ptp(kin(z0))<1e-13
   for edge in (0,1):
    Z=z0*(stagger if edge else 1); a0=np.zeros_like(Z)
    # Same dynamic upper-band mediator for every phase: localized periodic envelope.
    v=np.exp(-np.minimum(x,N-x)**2/18)*stagger; v=v/np.linalg.norm(v)
    b0=np.broadcast_to(v,Z.shape).copy().astype(complex)
    n=len(Z); y0=np.stack([a0,Z,b0],axis=1).ravel()
    def energy(a,z,b): return kin(a)+kin(z)+B*kin(b)-u/2*np.sum(abs(z)**4,axis=1)+2*k*np.sum(abs(b)**2*np.real(a.conj()*z),axis=1)
    E0=energy(a0,Z,b0); assert np.ptp(E0)<1e-13
    G=4*(1+B)-E0
    def root(G):
     f=lambda m: u/2*m**4+J*max(0,m*m-1/N)**2-G-2*k*m
     return 1. if f(1)<=0 else brentq(f,0,1,xtol=1e-14)
    mstar=np.array([root(Gi) for Gi in G]); lim=np.minimum(1,(ts[:,None]*mstar)**2)
    def rhs(t,y):
     a,z,b=y.reshape(n,3,N).transpose(1,0,2); v=abs(b)**2
     return (-1j*np.stack([op(a)/k+v*z,(op(z)-u*abs(z)**2*z)/k+v*a,(op(b)+2*g*np.real(a.conj()*z)*b)/k],axis=1)).ravel()
    def run(tol):
     sol=solve_ivp(rhs,(0,T),y0,t_eval=ts,method='DOP853',rtol=tol,atol=tol*.05);assert sol.success
     P=[]; M=[]; er=np.zeros(4)
     for y in sol.y.T:
      a,z,b=y.reshape(n,3,N).transpose(1,0,2);p=np.sum(abs(a)**2,axis=1); m=np.max(abs(z),axis=1); P.append(p);M.append(m)
      # Sobolev: M^2 <= ||z||^2/N + ||z|| sqrt(K_def), even N
      norm=np.sum(abs(z)**2,axis=1);kd=kin(z*stagger)
      er=np.maximum(er,[np.max(abs(p+norm-1)),np.max(abs(np.sum(abs(b)**2,axis=1)-1)),np.max(abs(energy(a,z,b)-E0)),np.max(m*m-norm/N-np.sqrt(norm*kd))])
     P=np.array(P);M=np.array(M); assert np.max(er)<2e-6
     assert np.max(M-mstar)<2e-6 and np.max(P-lim)<2e-6
     return P,M,er
    p,m,e=run(2e-8);P,M,E=run(2e-10);ref=max(np.max(abs(p-P)),np.max(abs(m-M)));assert ref<2e-6
    maxerr=np.maximum(maxerr,[*E,ref]);count+=2*n
    print('N eps exponent edge',N,eps,exponent,edge,'G,mstar',G[0],mstar[0],'random P final mean SE',P[-1,:6].mean(),P[-1,:6].std(ddof=1)/np.sqrt(6),'random peak max mean',M[:,:6].max(axis=0).mean(),'gold non ordered P',P[-1,6:],'max peak',M.max(),'ref',ref)
print('count',count,'errors',maxerr)
~~~

## Manager handoff / RESUME HERE
A concrete test uses a calibrated Kerr-coupled wave array with bounded cosine band: independently measure band maximum, initial Hamiltonian energy including mediator, local nonlinearity and wave action, then compare actual maximum site intensity and absolute converted action against m_* and tau² m_*². Energy-matched phase-gradient permutations remove the prior phase/energy confound within groups. Lower-band self-focusing can occur yet does not automatically feed a receiver; actual overlap and phase detuning matter. The band-edge obstruction does not exclude ordinary broad spectra (G=O(J)), nonlocal or different-sign nonlinearities, forced loss/gain, long-time transfer, nor the RH-as-physics hypothesis. No hardware validation or independent audit. Choices without user specifying them: nearest-neighbour even ring, focusing onsite source-only cubic, chosen coupling strengths, mediator envelope, finite observation time and control permutations; no fits to arithmetic. Next distinct investigation: derive independent low-band self-focusing threshold and resonance/receiver overlap constraint from conserved action and energy, test whether localized nonlinear excitations can remain resonant and transfer nonzero action without externally preparing them. Avoid redoing static linear mixers; use an absolute yield and spatial localization observable. Prior research and schedules unchanged, no CI execution claimed. Not a substantial new fundamental physical discovery or decisive broad falsification; no routine notification.
