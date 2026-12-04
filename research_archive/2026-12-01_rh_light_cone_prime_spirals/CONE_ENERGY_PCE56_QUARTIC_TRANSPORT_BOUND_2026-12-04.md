# PCE56 — connected quartic harmonic graph does not imply large conservative transport

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact identities and bound of the finite resonant envelope; native long-time identification and independent manager audit pending. P1/G1 OPEN. Direct continuation of PCE55 commit 4700a2ca94e7158b735609e747d5cd3f3d9ee9b3 (full commit diff fetched). PCE54 established finite cubic multiplicative components, PCE55 established native finite-time third harmonic seed. Read AGENTS, continuity, research state/log/protocol, main CONE_ENERGY blob 66f5f61a, BOARD 4a949ad8 (M59 tail), separate Cathedral CI summary 02f7c15e (not this certificate). Local AGENTS absent; prior auxiliary records/full historical conversations incompletely reconciled. This note belongs only to Cone Energy; manager may audit exact sign/normalization, finite-cutoff condition and conservation argument. No other files or schedules changed. No literature novelty claim.

## Physical derivation

Same native string as PCE55: x in [0,pi], sine Galerkin modes, tension and transverse density normalized to 1, stretch modulus kappa>0, axial density mu>0, c=sqrt(kappa/mu). H=< (u_t²+mu*w_t²+u_x²+kappa*(w_x+u_x²/2)²)/2 > with <>=2/pi integral. Retain modes through N (all odd transverse modes for the pure fundamental preparation, even longitudinal through at least 2N). Take u=A sum_j Re(z_j exp(-ijt))sin(jx), with z slowly varying on tau=A²t. In the following coefficient calculation u is divided by A, w by A², z held fixed over one fast period. Set S=u_x²/2 and write S=sum_{m>=0,l} S_{m,l} cos(mx) exp(-ilt). For every nonzero m the axial forced particular solution gives w_x coefficient -c²m²/(c²m²-l²) S_{m,l}, since the modal equation is w_m''+c²m² w_m=-c² m S_m. Hence strain response e_{m,l}=R_{m,l} S_{m,l} with R=1 for m=0, R=-l²/(c²m²-l²) for m>0. Assume c>2N so all denominators on forced support are nonzero and R<=0 for m>0. This is a strong speed/cutoff condition, not a generic continuum assumption. A homogeneous free axial oscillation has no direct resonant transverse forcing at this order under this condition. No arbitrary fitted constants or arithmetic spectra introduced.

The resonant envelope is defined by z'_d=i F_{d,d}/d, where F_d=-kappa d <cos(dx)e u_x> and F_{d,d} is the coefficient of exp(-idt). This follows from the resonant part of q_d''+d²q_d=-id A³ z'_d exp(-idt)+conjugate. Exact identities *for this envelope* follow from the real averaged quartic functional
V(z)=kappa/2 sum_{m,l} h_m R_{m,l}|S_{m,l}|², h_0=2, h_{m>0}=1.
The response is real self-adjoint with respect to fast time and spatial inner products. V=kappa/2 time_average <S e>; varying bar(z_d) gives -F_{d,d}/2. Thus z'_d=-(2i/d) partial_{bar(z_d)}V. V is conserved by this Hamiltonian vector field. Time-translation symmetry z_j->exp(ij theta)z_j implies conservation of E=sum_j j²|z_j|² (twice the normalized quadratic transverse energy); explicitly dE/dtau=-4 Re(i sum_j j bar(z_j) partial_bar V)=0 by invariance. Weak bending beta_physical=A² B contributes B/4 sum_j j^4 |z_j|² to V and -i B j³ z_j/2 to the ODE. The exact bound below uses B=0. No finite-time-to-infinite-time averaging theorem is asserted for the native string.

## Nonzero co-propagating quartic interactions, and all odd harmonics

For positive i,j,k with d=i+j+k<=N, the ordered contribution to the sum-frequency source uses spatial m=i+j and l=i+j (no other spatial sign can give d). The ordered pair contribution to S is i*j*z_i*z_j/16, and R=-1/(c²-1). Multiplying by k*z_k/2 and spatial cosine factor 1/2 gives
z'_d contains i_complex*g sum_{i+j+k=d} i*j*k*z_i*z_j*z_k, g=kappa/[64(c²-1)].
This recovers PCE55 for d=3 and agrees with its sign. Other resonant monomials with negative time indices have signed sum d, and do not cancel the all-positive coefficient. From z_1(0)=1, others zero, analyticity and parity give
z_{2a+1}(tau)=(i_complex*g*tau)^a C_a + O(tau^{a+1}),
C_0=1, a*C_a=sum_{r+s+t=a-1}(2r+1)(2s+1)(2t+1) C_r C_s C_t.
To justify leading order, at each differentiation order j the accessible maximum index is 2j+1, equivalently the order of an input mode 2r+1 is at least r. For an output d=2a+1, three positive time indices require total input order at least a-1; with two positive and one negative, r+s-t=a, so input order >=a. With one positive and two negative, r-s-t=a+1, so order >=a+1. Thus only all-positive terms contribute at order a-1 to the derivative. Induction gives the stated positive recursion and all odd modes in any retained cutoff have nonzero leading Taylor coefficient. E.g. C_1=1, C_2=9/2. This is connectivity and local population, NOT guaranteed macroscopic transport, universal frequency ratios, primes or zeta.

## Exact nonlinear self-detuning bound

Normalize E=1 by initial z_1=1, other modes zero. Put e_j=j²|z_j|². The spatial constant strain S_0(t)=1/4 sum_j j² Re(z_j exp(-ijt))². Orthogonality in time gives V_mean=kappa/64+kappa/128 sum e_j² (since variance of the squared individual cosine is 1/8, cross-covariances vanish for distinct positive integer j). The virtual axial term V_virtual<=0 for c>2N. Initially only S_{2,+2}=S_{2,-2}=1/16 contribute to V_virtual (the static response is zero), so V_virtual(0)=-kappa/[256(c²-1)]. Conservation of V implies
1-sum e_j² <= 1/[2(c²-1)].
Let L=1-e_1. Nonnegative e_j and sum e_j=1 give sum e_j² <= (1-L)²+L². Hence 2L(1-L)<=1/[2(c²-1)]. By continuity from L(0)=0, the large-root component is inaccessible:
**L(tau) <= (1-sqrt(1-1/(c²-1)))/2 for all envelope time.**
The E-invariant makes the finite polynomial ODE globally bounded. The bound is O(c^-2) as c grows, even though every odd mode has a nonzero source. It is a genuine signed energy constraint: negative virtual strain interaction cannot compensate the loss of diagonal self-energy from spreading across modes. No random-phase approximation. The result concerns standing waves with this preparation, finite N and no bending; it cannot be extrapolated uniformly to N->infty at fixed c. Higher-order native effects, axial free-mode corrections at longer times and additional resonance channels are outside its scope. Contrast PCE55: increasing stiffness does not remove the fixed-time third-harmonic coefficient, but in this strong-speed envelope its competition with larger mean self-energy limits fractional redistribution. The two statements are compatible and the limits are not interchangeable.

## Executed certificate

Python NumPy/SciPy locally, 24 independent sampled fast Fourier force/energy comparisons, 84 directional complex gradient checks (4 vectors per each of 3 speed choices for cutoffs 5 and 7), 6 first/second Taylor checks each, 12 nonlinear envelope integrations (6 base + 6 weak-bending power-law controls). Random seed 561204. Speed choices include integer and random nonresonant, kappa normalized to 1 in the envelope (equivalent time rescaling, mu set by c). Each trajectory tau 0..500, 1001 samples. All final assertions passed. Maximum direct FFT discrepancy 3.6880726988814706e-17; gradient discrepancy 3.5358539919172817e-10; E drift 5.969003069594692e-12; absolute V drift 2.795402798128066e-13. Peak L at c=11, N=5: 6.316541434218988e-05 vs exact ceiling .0020876917903447922; weak bending B=.03: 8.913192449799135e-06. c=15 N=5: 1.893805615011316e-05 vs .0011173198321788314; B=.03: 2.51665588381181e-06. Same c N=7: 1.893805772200948e-05 (small cutoff change only). c=19 N=7: 7.474380532218687e-06 vs .0006949273684919155; B=.03: 9.675742897095191e-07. Random c=16.480055209210377 N=5: 1.3091962089343789e-05, B=.03 1.7191141197132084e-06. Random c=15.071771572593152 N=7: 1.8587589885563075e-05, B=.03 2.468412691359049e-06. Peak weighted fifth harmonic amplitude for c=11 base .00024127138153798996. Bending is a weak n^4 term in native squared frequencies scaled by A², not an arbitrary spectral fit. No full native long-time integration performed in this run. All parameter choices are illustrative and investigator-selected.

Lab discriminator: independently calibrate longitudinal/transverse speed ratio and small-amplitude dispersion of a finite-mode guide, prepare only the fundamental standing transverse oscillation, monitor energy in odd harmonics over amplitude-scaled time and compare against bound within the controlled envelope regime. A speed scan and weak positive bending control distinguish initial coherent source from long-time redistribution; finite cutoff is a physical/model assumption requiring independently established isolation of higher modes. A large observed leak under these assumptions would falsify applicability of the envelope model, not RH. Damping and drive, continuum convergence, initial free axial action, finite linewidth, and nonuniform long-time limits need separate controls. This is a scoped theoretical obstruction, not a fundamental physical discovery.

Executed code (OPENBLAS_NUM_THREADS=1 python pce56.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from collections import defaultdict
from math import pi
rng=np.random.default_rng(561204)
def build(ns,c,k,beta=0):
    ns=np.array(ns);N=len(ns); p=defaultdict(list)
    for a,i in enumerate(ns):
      for b,j in enumerate(ns):
       for s in (-1,1):
        for t in (-1,1):
         for m in (i+j,abs(i-j)):
          l=s*i+t*j
          R=1 if m==0 else -l*l/(c*c*m*m-l*l)
          p[m,l].append((a,s,b,t,i*j/16,R))
    terms=defaultdict(float)
    for (m,l),items in p.items():
     for a,s,b,t,B,R in items:
      for j,kj in enumerate(ns):
       for u in (-1,1):
        d=l+u*kj
        if d<=0 or d not in ns:continue
        dest=int(np.where(ns==d)[0][0])
        mult=int(m+kj==d)+int(abs(m-kj)==d)
        if mult:terms[dest,a,s,b,t,j,u]+=-k*B*R*kj*mult/4
    rows=np.array(list(terms)); coeff=np.array(list(terms.values()))
    d,a,s,b,t,j,u=rows.T
    def rhs(tau,z):
      zz=np.stack([z.conj(),z]);v=coeff*zz[(s+1)//2,a]*zz[(t+1)//2,b]*zz[(u+1)//2,j]
      return 1j*np.array([v[d==i].sum() for i in range(N)])-1j*beta*ns**3*z/2
    def V(z):
      zz=np.stack([z.conj(),z]); v=0
      for (m,l),items in p.items():
       S=sum(B*zz[(s+1)//2,a]*zz[(t+1)//2,b] for a,s,b,t,B,R in items)
       v+=k/2*(2 if m==0 else 1)*items[0][-1]*abs(S)**2
      return v+beta/4*np.sum(ns**4*abs(z)**2)
    return rhs,V
def independent(ns,c,k,z):
    M=128; x=2*pi*np.arange(M)/M; t=x.copy(); ns=np.array(ns)
    q=np.real(z[:,None]*np.exp(-1j*ns[:,None]*t));ux=(np.cos(x[:,None]*ns)*ns)@q
    S=ux**2/2; sh=np.fft.fft2(S)/(M*M); f=np.fft.fftfreq(M)*M; m=f[:,None]; l=f[None,:];R=np.ones((M,M));mask=np.broadcast_to(m!=0,R.shape);den=c*c*m*m-l*l;R[mask]=-np.broadcast_to(l*l,R.shape)[mask]/den[mask]
    e=np.fft.ifft2(sh*R*M*M).real
    F=-k*(2/M)*(np.cos(x[:,None]*ns)*ns).T@(e*ux)
    return 1j*np.mean(F*np.exp(1j*ns[:,None]*t),axis=1)/ns, k/2*2*np.mean(S*e)
max_grad=max_fft=max_E=max_V=0; rows=[]
for ns in ([1,3,5],[1,3,5,7]):
 for c in (2*max(ns)+1.,2*max(ns)+5.,float(rng.uniform(2*max(ns)+1,2*max(ns)+9))):
  k=1.;rhs,V=build(ns,c,k);n=np.array(ns);g=k/(64*(c*c-1));z=np.zeros(len(n),complex);z[0]=1
  assert abs(rhs(0,z)[1]-1j*g)<1e-14
  h=1e-5;v1=rhs(0,z+h*rhs(0,z));v2=rhs(0,z-h*rhs(0,z));assert abs((v1[2]-v2[2])/(2*h)+9*g*g)<1e-13
  for _ in range(4):
   a=(rng.normal(size=len(n))+1j*rng.normal(size=len(n)))/n;a/=np.linalg.norm(n*a)
   r=rhs(0,a); rr,v=independent(ns,c+.000123,k,a);r2,V2=build(ns,c+.000123,k);err=max(np.max(abs(rr-r2(0,a))),abs(v-V2(a)));max_fft=max(max_fft,err);assert err<1e-12
   for j in range(len(n)):
    ej=np.eye(len(n))[j];dd=((V(a+h*ej)-V(a-h*ej))+1j*(V(a+1j*h*ej)-V(a-1j*h*ej)))/(2*h)
    err=abs(r[j]+1j*dd/n[j]);max_grad=max(max_grad,err);assert err<2e-9
  for beta in (0.,.03):
   rhs,V=build(ns,c,k,beta);sol=solve_ivp(rhs,(0,500),z,t_eval=np.linspace(0,500,1001),rtol=2e-10,atol=2e-13,method='DOP853');assert sol.success
   E=np.sum((n[:,None]*abs(sol.y))**2,axis=0);L=np.sum((n[1:,None]*abs(sol.y[1:]))**2,axis=0);drift=max(abs(E-1));vd=max(abs(np.array([V(x) for x in sol.y.T])-V(z)));max_E=max(max_E,drift);max_V=max(max_V,vd);assert drift<1e-8 and vd<1e-8
   bound=(1-np.sqrt(1-1/(c*c-1)))/2
   if beta==0:assert max(L)<bound+1e-8
   rows.append((ns,c,beta,max(L),bound,max(n[2]*abs(sol.y[2]))));print(rows[-1],flush=True)
print('errors',max_grad,max_fft,max_E,max_V,flush=True)
~~~

RESUME HERE: test the native finite-string averaging approximation directly for a fixed small cutoff and independently varied amplitude, with slaved vs free axial initial preparation; determine whether the envelope ceiling controls physical leakage on a fixed nonlinear time window, and then explore positive virtual-strain channels when c<=2N without interpreting resonance singularities as a proof of broad transport. No claim of fundamental RH connection, independent audit or empirical discovery. No routine user notification.
