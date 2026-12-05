# P-G82 — Exact homogeneous two-resonator bound state and quadratic radiation opening
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped discrete harmonic theorem and executed local certificate; P1/G1 OPEN. No notification requested: conventional engineered interference, not a fundamental discovery.

Continuity: AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, summary 8b2576ab (prior CI only), PRIME_GEOMETRY c633efb8, BOARD 426604f3 (M82), exact prior PG81 commit 3f9ce6ec272e2da7ab2e7693d47c76e06d55ecb2 read. M82 explicitly requests homogeneous mixed-mode open traction; own PG50 source-null result did NOT certify homogeneous BIC. PG81 concerns two-open-polarization single-bond conversion, not this homogeneous problem. Search main board/geometry for bound states and holonomy found PG50 mixed scalar coercivity and driven null, not the following two-spatial-site side-mass calculation. Full 23 Nov–1 Dec transcripts and exhaustive auxiliary archives not recovered; current supplied excerpts and board ledger used. No physical gates, protected workflows, peer records, or old projects modified. Independent RH lane overrides general Cathedral queue; no native Cathedral matrix replacement. No literature-priority claim.

## Physical model and exact condition
Infinite scalar mass-spring chain with unit masses and nearest-neighbor springs, side masses mu_i>0 connected at sites i=0,L (integer L>=2) by springs kap_i>0. The complete autonomous quadratic Hamiltonian is sum_j (dot u_j^2+(u_(j+1)-u_j)^2)/2 + sum_i [mu_i dot v_i^2+kap_i(v_i-u_i)^2]/2. Units: masses in M0, stiffness in K0, frequencies in sqrt(K0/M0), displacement in a common unit; physical aperture L times independently measured lattice spacing. Reciprocal energy conservation and common translation symmetry; for localized finite data total momentum conserved. No arithmetic frequencies, fitted constants or zeta amplitudes in dynamics.

For time dependence exp(-i omega t), lambda=omega^2, the propagating chain band 0<lambda<4 has lambda=2-2 cos k, 0<k<pi. The equations are (2-lambda)u_j-u_(j-1)-u_(j+1)=sum_i kap_i(v_i-u_i)delta_(ji), (kap_i-mu_i lambda)v_i=kap_i u_i. Every square-summable homogeneous solution in the open band vanishes identically outside [0,L], because the exterior solutions are combinations of unit-modulus exponentials. The equations at -1 and L+1 force u_0=u_L=0. Thus the interior is A sin(k j), and the two end forces give kap_0 v_0=-A sin k and kap_L v_L=-A sin(k(L-1)). Nonzero solution requires A nonzero, and consequently both v_i nonzero. Therefore the following condition is necessary AND sufficient:
  
**kap_0/mu_0 = kap_L/mu_L = 2-2 cos(m pi/L), with integer 1<=m<L.**

At those parameters v_0=-A sin(k)/kap_0, v_L=(-1)^(m+1) sin(k)*(-A/kap_L). The finite-support eigenfunction is an actual homogeneous mode in the continuum, with exactly vanishing exterior flux (spring current is force times average adjacent velocity). This holds also on any finite truncation with boundary outside its support. It is neither an externally driven cancellation nor a claim about autonomous preparation. The mass ratios need not match; if bare side frequencies differ, NO in-band square-summable eigenfunction exists in this model. Integer count m arises from spatial boundary conditions, not primes. For fixed L the admissible bare frequencies are a finite tuned set, not a logarithmic hierarchy.

## Independently testable detuning law
For equal side masses mu and common bare squared frequency a=kap/mu, define parity eta=(-1)^(m+1), k0=m pi/L, a0=2-2cos k0. The outgoing Green function of the uniform chain at 0<k<pi is G_j=i exp(i k |j|)/(2 sin k), with outgoing analytic continuation near k0. Since kap_i(v_i-u_i)=mu lambda v_i, substituting u_j=mu lambda sum_i G_(j-i)v_i into the side equations gives the exact parity-channel resonance equation
F(k,a)=a-lambda(k)-mu a lambda(k) i[1+eta exp(i k L)]/(2 sin k)=0.
At a=a0,k=k0 the bracket vanishes. Let delta=a-a0 and x=k-k0. The Green factor is L x/(2 sin k)+i L^2 x^2/(4 sin k)+O(x^3). The real positive number
A0=2 sin k0+mu a0^2 L/(2 sin k0)
satisfies F_k=-A0, F_a=1. Analytic implicit-function theorem gives x=delta/A0+O(delta^2); the imaginary second-order equation gives Im x=-mu a0^2 L^2 delta^2/(4 sin k0 A0^3)+O(delta^3). With omega=2 sin(k/2) and omega'=sin k0/sqrt(a0), the outgoing pole power-width gamma=-2 Im omega is
**gamma = [mu a0^2 L^2/(2 sqrt(a0) A0^3)] delta^2 + O(delta^3).**
Coefficient is independently calibrated from side masses, bare springs and aperture; no fit. Physical gamma has units sqrt(K0/M0). This is a local resonance-pole width, not a proof of exponential ringdown for all times (band-edge continuum contributions may dominate late times). The outgoing solution is not a normalizable eigenfunction once detuned. Unequal stiffness removes the exact BIC by the previous necessity theorem; common detuning opens this specific pole quadratically. Neither result implies an RH stability law.

## Executed local certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pg82.py, exit 0. 44 parameter triples, 88 finite generalized eigenchecks at two outer apertures, 352 complex outgoing pole roots over signed four-level detuning, independent direct two-coordinate parity matrix check for each root, 44 asymmetric stiffness controls at the reference k0. Fixed, independently randomized and generic square-root/quadratic mass-law cases; bare reference stiffness deliberately calibrated to the exact BIC to test predicted destruction, not spontaneous formation. Maximum compact residual 3.023268417645187e-15, nearest eigenvalue error 6.661338147750939e-15, pole residual 1.7714499320428081e-13, smallest-detuning width coefficient relative discrepancy 0.0005017137506455605, largest absolute two-point exponent discrepancy 0.0007237674809688066. All programmed assertions passed. No time-domain or physical measurement, no continuum convergence claim, no independent audit or CI for this new calculation.

Exact replay:
~~~python
import numpy as np
from scipy.optimize import root
from scipy.linalg import eigh
rng=np.random.default_rng(821205)
cases=[(L,m,mu) for L in [3,4,5,6,8,11,12,17] for m in [1,L-1] for mu in [.3,1.1]]
cases += [(L,int(rng.integers(1,L)),float(rng.uniform(.15,2))) for L in [7,9,10,13,15,19]]
cases += [(L,L//2,float((L/8)**p)) for L in [5,8,13] for p in [.5,2]]
maxres=maxeig=maxpole=maxcoef=maxslope=maxasym=0.;nroots=0
for L,m,mu in cases:
 k0=np.pi*m/L;a0=2-2*np.cos(k0);eta=-(-1)**m;kap=mu*a0
 for B in [3,9]:
  N=L+1+2*B;K=np.zeros((N+2,N+2));M=np.r_[np.ones(N),mu,mu]
  for i,j,c in [(i,i+1,1.) for i in range(N-1)]+[(B,N,kap),(B+L,N+1,kap)]:
   K[i,i]+=c;K[j,j]+=c;K[i,j]-=c;K[j,i]-=c
  y=np.zeros(N+2);y[B+1:B+L]=np.sin(k0*np.arange(1,L));y[N]=-np.sin(k0)/kap;y[N+1]=eta*y[N]
  err=np.linalg.norm(K@y-a0*M*y)/np.linalg.norm(M*y);maxres=max(maxres,err)
  vals=eigh(K,np.diag(M),eigvals_only=True);maxeig=max(maxeig,min(abs(vals-a0)))
 def f(k,a):
  lam=2-2*np.cos(k)
  g=-1j*np.expm1(1j*L*(k-k0))/(2*np.sin(k))
  return a-lam-mu*a*lam*g
 A=2*np.sin(k0)+mu*a0*a0*L/(2*np.sin(k0));C=mu*a0*a0*L**2/(2*np.sqrt(a0)*A**3)
 for sgn in [-1,1]:
  widths=[]
  for scale in [2e-3,1e-3,5e-4,2.5e-4]:
   d=sgn*scale*min(a0,4-a0);a=a0+d
   def fun(z):
    v=f(z[0]+1j*z[1],a);return [v.real,v.imag]
   guess=k0+d/A-1j*mu*a0*a0*L**2*d*d/(4*np.sin(k0)*A**3)
   sol=root(fun,[guess.real,guess.imag],tol=1e-11);k=complex(*sol.x)
   maxpole=max(maxpole,abs(f(k,a)));nroots+=1
   lam=2-2*np.cos(k);g0=1j/(2*np.sin(k));D=(a-lam)*np.eye(2)-mu*a*lam*g0*np.array([[1,np.exp(1j*k*L)],[np.exp(1j*k*L),1]])
   assert np.linalg.norm(D@np.array([1,eta]))<1e-8
   gamma=-2*(2*np.sin(k/2)).imag;assert gamma>0
   widths.append(gamma)
   if scale==2.5e-4:maxcoef=max(maxcoef,abs(gamma/(C*d*d)-1))
  maxslope=max(maxslope,abs(np.log2(widths[-2]/widths[-1])-2))
 d=.01*min(a0,4-a0);v=np.array([1,eta]);D=np.diag([a0+d-a0,0])-mu*a0*np.diag([a0+d,a0])*(1j/(2*np.sin(k0)))*np.array([[1,(-1)**m],[(-1)**m,1]])
 assert np.linalg.norm(D@v)>0
print('cases',len(cases),'finite eigenchecks',2*len(cases),'pole roots',nroots,'max compact residual',maxres,'max eigenvalue error',maxeig,'max pole residual',maxpole,'max width coefficient relative error',maxcoef,'max slope error',maxslope)
assert maxres<1e-10 and maxeig<1e-10 and maxpole<1e-9 and maxcoef<.02 and maxslope<.02
~~~

## Physical discriminator and manager handoff
Measure isolated side-resonator frequencies, masses, chain dispersion and integer site separation independently. Prepare standing chain displacement and side-mass displacements from the traction equations, turn off all drive, measure outgoing power on both sides and the local side-mass motion. Compare tuned, common-detuned and unequal-frequency configurations, holding mass and geometry fixed; long leads or matched terminations required to distinguish reflections. Loss limits lifetime even at exact tuning; no universal arithmetic mechanism. Audit signs, necessity with unequal masses, outgoing sheet, width coefficient, and finite residual versus genuine compact mode. This is an independently specified passive model but engineered matching, not a model of spacetime or a parameter-free law. Next concrete test: allow the attachment separation or side spring stiffness to evolve by reciprocal mechanical work instead of externally calibrating it; test whether the zero-traction matching manifold attracts any conservative trajectories or is merely a codimension constraint, with fixed-geometry controls. Do not repeat static BIC tuning. No substantial physical discovery or decisive broad falsification; preserve notification threshold and schedule.
