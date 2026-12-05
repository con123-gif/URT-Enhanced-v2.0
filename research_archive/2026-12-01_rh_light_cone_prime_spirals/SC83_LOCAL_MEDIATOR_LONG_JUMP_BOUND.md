# SC83 — dense momentum transfer does not eliminate the local mediator budget
2026-12-05, Spiral Computation. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped bounds below. P1/G1 OPEN. Root AGENTS.md and continuity (61459cfddab270c187cf628ed60b84749d290a0c), BOARD tail (acb2baed9e8977a83aa70c3757927ff95ff2e5b9, M80), exact SC82 commit cad627a28545b58d3a62a705fcb43dd28bcc7543 read. SC82 was a nearest-index transport bound, not a general local physical coupling. Historical conversation search recovered 26 Nov golden tunnel scale/phase construction, 1 Dec coupled spirals relative phase, 30 Nov prime-indexed resonators (arithmetic encoded). No earlier specific local receiver bound recovered; full historical transcripts, other auxiliary reports and unrelated Cathedral state not exhaustively checked. No claims of novelty priority. The current separate research project supersedes old queue/registry assignments; no old files, board, workflows or gates edited.

## Autonomous model and long-jump mechanism
Use N even periodic real-space sites x, normalized discrete Fourier transform, complex receiver a, source z, mediator b. Hamiltonian
H = <a,D a> + <b,L b> + 2g Re sum_x |b_x|² conj(a_x) z_x,
with nonnegative Fourier multipliers D_j=4J sin^p(pi j/N) (p=2 or 4), L_j=4J_b sin²(pi j/N), J,J_b,g>0. Source flat dispersion (not free to hop); positive carrier frequencies proportional to actions may be added. Canonical equations i dot a=D a+g |b|² z; i dot z=g |b|² a; i dot b=L b+2g Re(conj(a) z)b. Q=||a||²+||z||²=1 and B=||b||² independently conserved by global phase symmetries, H conserved and global trajectories bounded. Units: J,J_b frequency; g frequency/action in Q=1 action convention. Prepare a=0, z=z0 normalized, b arbitrary with B>0; H0=<b0,L b0> >=0. No imposed time-dependent control or prime spectrum.

In momentum basis conversion matrix is circulant, with coefficient g B c_q, c_q=N^(-1) sum_x (|b_x|²/B) exp(-2pi i qx/N). A localized mediator b0=sqrt(B)delta_0 has c_q=1/N for *all* q, so r-weighted absolute jump moment sum_q min(q,N-q)|c_q|=N/4. Thus the nearest-index SC82 assumption is genuinely removed, not approximated. A uniform mediator initially has only q=0; its autonomous motion can generate other jumps. The momentum distribution is an output of local density dynamics, not specified prime or golden transfers. Locality is in physical sites, not momentum indices. No claim of an N-independent physical continuum material normalization.

## Exact bound even for fully adaptive mediator
Let kappa=gB, P=||a||² and C=H0+kappa. Since 2|a_x z_x|<=|a_x|²+|z_x|²<=1 and L>=0, E_a=<a,D a> <= C <= (4J_b+g)B. For any lambda>0, inverse Fourier and weighted Cauchy-Schwarz give
||a||_infty² <= (lambda P+E_a) S_N(lambda) <= (lambda+C) S_N(lambda),
S_N(lambda)=N^(-1) sum_j 1/(lambda+D_j).
Also ||a||_infty<=1. Define U=min(1, inf_lambda sqrt((lambda+C)S_N(lambda))). Finite-grid minimization gives a valid (possibly weaker) upper bound U_grid.

Define S(t)=Re<z0,z(t)>. From local source equation |S'| <= g sum |z0_x||b_x|²|a_x| <= kappa ||z0||_infty U. Integrating S(0)=1, and S(t)<=||z(t)||=sqrt(1-P(t)), yields the exact all-time restriction
P(t) <= 1 - [max(0,1-kappa t ||z0||_infty U)]².
It requires no fixed mediator phase, no reflection, no control over trajectory and no band-limited jumps. It depends on source real-space peak and on the independently calibrated receiver band energy; a spatially coherent source can evade the delocalized-source penalty. This is a necessary speed limit, not saturation or uniform-in-time exclusion. It is a different physical mechanism from SC82.

For C>0 take lambda=C. Using sin(pi r/N)>=2r/N, compare the decreasing positive summand with the integral on r>=0:
S_N(lambda) <= 1/(N lambda)+(4J)^(-1/p) lambda^(1/p-1) I_p,
I_p=int_0^infty dy/(1+y^p) finite for p>1.
Hence U² <= min(1,2/N+2(C/(4J))^(1/p) I_p). With J_b/g held bounded and epsilon=kappa/J small, U=O(N^(-1/2)+epsilon^(1/(2p))). If initial Fourier amplitudes are deterministic, normalized, with independently uniform phases, Hoeffding applied to real and imaginary parts of each site sum (sum squared summand amplitudes=1/N) and union bound gives Pr(||z0||_infty>=v)<=4N exp(-Nv²/4). No assumption of arithmetic or physical random-phase law is needed for the deterministic bound. With probability >=1-delta, v=2 sqrt(log(4N/delta)/N) bounds the peak. Therefore any fixed target P>=eta>0 requires
kappa t >= [1-sqrt(1-eta)]/(v U)
on that event, i.e. grows at least as sqrt(N/log(N/delta)) divided by O(N^(-1/2)+epsilon^(1/(2p))). It is not SC82's N/kappa bound; long jumps can evade that specific distance estimate but not the local-budget estimate. In particular for fixed kappa t and increasing N, random independent initial phases suppress finite yield even with initially all-to-all momentum matrix. For p=2 vs 4 different receiver energy localization exponents appear, no universal arithmetic exponent. The finite simulations below do not establish saturation of this bound.

## Executed receipt
Local container, NumPy FFT and SciPy DOP853; OPENBLAS_NUM_THREADS=1. N=32,64,128; p=2,4; kappa=.02,.08; J=J_b=g=1; 14 preparations per configuration, each at two tolerances, 336 nonlinear trajectories, 41 output times tau=kappa*t in [0,4]. 4 random phase preparations and one golden and one sqrt(2) chirp for each of flat and exponent-2 source Fourier occupations; alternate localized and spatially uniform mediator preparations. Additional 2 coherent flat-spectrum source controls (site-localized), one per mediator preparation. Not a fully crossed phase/mediator factorial comparison. The golden and nongolden chirp rows differ in mediator preparation, so **no isolated golden-vs-nongolden effect inferred**. Different initial mediator energies are allowed, accounted for by C, not matched-energy tests. Max Q error 3.64575037e-12, relative B error 5.83324100e-9, absolute H error 6.27906865e-10, tolerance refinement discrepancy in P 5.55505524e-9. No positive sampled energy, peak or P bound excess; overlap excess <=4.44089210e-16. All programmed assertions succeeded.

For N=128,kappa=.02, random flat-source final P mean, SE (4 cases): quadratic 4.44493501e-5,6.00057089e-6; quartic 1.57682780e-4,3.98311133e-6. Mean power-law final P respectively 7.65891697e-5,2.64286099e-4. Coherent localized source with localized mediator final P respectively .00033444455,.00077986855 (not a high-yield positive control). Max jump moment over localized mediator trajectories 32 in both, versus uniform initial mediator trajectories .0008089292,.0016065342, respectively. Mean random flat-source upper bounds at tau=4 .62865739,.77923036: broad, not quantitatively tight, particularly at small sizes. Empirical finite dynamics not an extrapolation of yield exponent. No laboratory validation or independent replay; physical lattice spacing, source hopping and continuum normalization remain investigator choices. No fundamental arithmetic-specific law or decisive falsification of broader hypothesis.

Exact executed replay (Python):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(831205)
phi=(1+np.sqrt(5))/2
rows=[]
for N in (32,64,128):
 j=np.arange(N); r=np.minimum(j,N-j); Db=4*np.sin(np.pi*j/N)**2
 for p in (2,4):
  D=4*np.sin(np.pi*j/N)**p
  for k in (.02,.08):
   # normalized real-space amplitudes, b=sqrt(k)*u; tau=k*t; J=Jb=g=1.
   n=14
   occ=np.stack([np.ones(N)/N]*6+[(1+r/(N/2))**(-2)/np.sum((1+r/(N/2))**(-2))]*6+[np.ones(N)/N]*2)
   theta=rng.uniform(0,2*np.pi,(n,N));theta[4]=theta[10]=2*np.pi*j*j/phi**2;theta[5]=theta[11]=2*np.pi*j*j/np.sqrt(2);theta[12:]=0
   z0=np.fft.ifft(np.sqrt(occ)*np.exp(1j*theta),axis=1,norm='ortho')
   u0=np.ones((n,N),complex)/np.sqrt(N); u0[::2]=0;u0[::2,0]=1
   # vary mediator preparation across phase controls; coherent source 12,13 gives localized input.
   y0=np.stack([np.zeros_like(z0),z0,u0],axis=1).ravel()
   def op(v,d):return np.fft.ifft(d*np.fft.fft(v,axis=-1,norm='ortho'),axis=-1,norm='ortho')
   def rhs(t,y):
    a,z,u=y.reshape(n,3,N).transpose(1,0,2);v=abs(u)**2
    return (-1j*np.stack([op(a,D)/k+v*z,v*a, (op(u,Db)+2*np.real(a.conj()*z)*u)/k],axis=1)).ravel()
   E0=k*np.sum(Db*abs(np.fft.fft(u0,axis=-1,norm='ortho'))**2,axis=1)
   C=E0+k; zmax=np.max(abs(z0),axis=1)
   lam=np.geomspace(1e-5,10,300)
   S=np.mean(1/(lam[:,None]+D),axis=1)
   amax=np.minimum(1,np.sqrt(np.min((lam[:,None]+C[None,:])*S[:,None],axis=0)))
   ts=np.linspace(0,4,41)
   delta=ts[:,None]*zmax*amax
   bound=1-np.maximum(1-delta,0)**2
   def run(tol):
    sol=solve_ivp(rhs,(0,4),y0,t_eval=ts,method='DOP853',rtol=tol,atol=tol*.05);assert sol.success
    errs=np.zeros(7); Ps=[]; jumps=[]
    for i,y in enumerate(sol.y.T):
     a,z,u=y.reshape(n,3,N).transpose(1,0,2); A=abs(a)**2; Z=abs(z)**2; U=abs(u)**2; P=A.sum(axis=1);Ps.append(P)
     Ea=np.sum(D*abs(np.fft.fft(a,axis=-1,norm='ortho'))**2,axis=1)
     Eb=k*np.sum(Db*abs(np.fft.fft(u,axis=-1,norm='ortho'))**2,axis=1)
     H=Ea+Eb+2*k*np.sum(U*np.real(a.conj()*z),axis=1)
     overlap=1-np.real(np.sum(z0.conj()*z,axis=1))
     errs=np.maximum(errs,[np.max(abs(P+Z.sum(axis=1)-1)),np.max(abs(U.sum(axis=1)-1)),np.max(abs(H-E0)),np.max(Ea-C),np.max(np.max(abs(a),axis=1)-amax),np.max(overlap-delta[i]),np.max(P-bound[i])])
     jumps.append(np.sum(r*abs(np.fft.fft(U,axis=-1))/N,axis=1))
    assert max(errs)<2e-6,errs
    return np.array(Ps),errs,np.array(jumps),sol.nfev
   coarse,_,_,_=run(2e-8);fine,errs,jumps,nfev=run(2e-10);ref=np.max(abs(coarse-fine));assert ref<2e-6
   row=(N,p,k,*errs,ref,nfev, *fine[-1,[4,5,10,11,12,13]], np.mean(fine[-1,:4]), np.std(fine[-1,:4],ddof=1)/2, np.mean(fine[-1,6:10]), np.max(jumps[:,::2]), np.max(jumps[:,1::2]), np.mean(bound[-1,:4]), np.mean(zmax[:4]),np.max(amax))
   rows.append(row);print(row,flush=True)
print('cases',len(rows)*n*2,'max errors/ref',np.max(np.array(rows)[:,3:11],axis=0),flush=True)
~~~

## Physical discriminator / RESUME HERE / manager handoff
Calibrate local mixing coefficient, mediator total action and kinetic energy, dispersion, and initial peak source field. At fixed total source action and localized catalyst, vary source spatial peak independently of its Fourier occupation (phase preparation). Measure absolute receiver action, mediator density Fourier jump moment and receiver peak versus time. Dense momentum matrix with large jump moment is not sufficient for fast conversion under the local-budget constraint. Exceeding bound after calibration falsifies this Hamiltonian with immobile source, not the general hypothesis. Next distinct mechanism: give source independent hopping, use interaction-picture free source z_free(t) in overlap derivative, assess if free caustics or focusing can change integrated peak budget without encoding spectrum; fully cross phase and mediator preparations. No further static or nearest-neighbor momentum sweeps. Prior work and schedules unchanged. No CI execution claimed, independent audit outstanding; routine checkpoint only, no user notification.
