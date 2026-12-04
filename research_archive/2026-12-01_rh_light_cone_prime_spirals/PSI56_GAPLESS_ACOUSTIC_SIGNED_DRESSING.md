# PSI56 — 2026-12-04 — gapless acoustic dressing and the signed infrared threshold

Preflight: root AGENTS blob a45bff80c17a9ffcfe344ffd61366806e726226d; research state, research log and research protocol openings, continuity protocol, BOARD M66 tail (many-channel microscopic escape), owned SPIRAL_INTERACTIONS tail, PSI55 exact commit d7e7e4307bce74dfc40a0cc6a70926394bd38c1e. The latter establishes finite-gapped-oscillator operator-level cancellation versus zero-mean fluctuation. This run replaces its gapped mediator by an actual local gapless harmonic chain, but uses a solvable conditional static strain quench, NOT a mobile-particle inelastic scattering calculation. Directory listing did not expose file names; complete peer auxiliary notes and old transcripts not recovered. Prior art includes one-dimensional deformation-potential infrared divergence (https://doi.org/10.1103/PhysRevB.14.3346) and correlated acoustic bath interference (https://doi.org/10.1103/ltk8-fpv3). Not a novelty claim. No changes to old archives, gates, workflows or schedules.

## Physical model and conservation

Periodic acoustic chain of N identical masses m separated by lattice spacing a with nearest-neighbor spring stiffness K. H_b=sum p_j²/(2m)+K(u_{j+1}-u_j)²/2, with rigid translation mode omitted (it is decoupled). A stationary localized two-state defect in occupied branch n=1 applies a local strain force H_int=n D sum_j w_j (u_{j+1}-u_j)/a, with real finite-support dimensionless weights w_j; n commutes with H. D has energy units. Defect branch n=0 is force-free. The total post-preparation Hamiltonian is autonomous and bounded below: finite elastic square-completion cost, since the source is a gradient and has no net force. Initial vacuum in the unshifted chain, defect prepared in occupied branch at t=0. This is a quench preparation, not a continuously driven source; work to prepare it is external. Separate independent probe particle on a nearest-neighbor chain with hopping J and H_w=2J-J(S+S†), prepared as (|0>+|1>)/sqrt(2). Its joint return with the defect/bath is measured; there is no dynamical probe-to-bath backreaction in this separable model. This is a deliberately solvable control of spectral dressing, not the full PSI55 scattering geometry.

Use units m=K=a=hbar=J=1; frequencies in sqrt(K/m), times inverse frequency, energies hbar sqrt(K/m); J chosen equal to this energy for test only. Dimensionless D in these units. With q=2pi l/N, l=1,...,N-1, omega_q=2 sin(q/2), the strain Fourier matrix element is proportional to (exp(iq)-1)/sqrt(2N omega_q). Thus |g_q|²=D² omega_q |F(q)|²/(2N), F(q)=sum_j w_j exp(iq j). Exact signed cross terms |F|²=sum w_j²+2 sum_{i<j}w_iw_j cos(q(i-j)). No fitted or arithmetic frequency enters.

For H_b+H_int=sum omega b†b+g b†+g* b, completing the square gives shift Delta=sum |g|²/omega and coherent displacement beta_q(t)=g_q(exp(-i omega_q t)-1)/omega_q. Vacuum energy convention is zero. Exact conservation: E_b=sum omega|beta|²=2 sum |g|²(1-cos omega t)/omega, E_int=2Re sum g* beta=-E_b; H_w separately conserved (initial expectation J). Defect energy constant. Vacuum return B(t)=exp(i Delta t -sum |g|²(1-exp(-i omega t))/omega²). Its modulus is exp(-W), W=sum |g|²(1-cos omega t)/omega². The squared ground-state overlap is Z_N=exp(-sum |g|²/omega²). In infinite chain with nonzero net strain weight the displacement is not square summable, so a dressed Fock vacuum does not exist in the original representation; finite-time return still has a well-defined limit. The energy shift remains finite. No ground-state vector assumed there.

## Independent asymptotic prediction

Let S0=sum w_j. Two traveling directions give continuum J_b(omega)=D² omega |F(2 arcsin(omega/2))|²/[2pi sqrt(1-omega²/4)] for 0<omega<2. Real weights imply even |F|². Define alpha=D² S0²/(2pi). (In physical units alpha=D_phys²/(2pi hbar m a² omega0³), omega0=sqrt(K/m).) J_b/omega²=alpha/omega+O(omega) at zero. If S0=0 the density instead is O(omega) after division by omega², since F(q)=i q sum j w_j+O(q²). Subtract alpha 1_{omega<1}/omega; remainder integrable, including square-root upper band edge. Riemann-Lebesgue gives W(t)=alpha log t+C+o(1) (using integral_0^1 (1-cos omega t)/omega=log t+Euler constant+o(1)). For balanced weights W tends to finite constant, so |B| tends to nonzero Z_infinity. For unbalanced weights B decays with continuously variable alpha. For separate independent acoustic baths cross terms disappear and alpha=D² sum w_j²/(2pi), even for balanced signed weights. Thus exact operator-level signed balance on the *same long-wavelength field* protects the bare exponent in this particular observable; a sum of forces in distinguishable baths does not.

Finite-N Z_N obeys -log Z_N=alpha log N+O(1), from harmonic sums at both ends of q interval and a bounded integrable remainder; balanced case converges by Riemann sum. For w=(1,-1) at adjacent bonds |F|²=omega², hence -log Z_infinity=2D²/pi exactly. For the independent wave probe, A(t)=exp(-2it)[J_0(2t)+i J_1(2t)], by elementary Fourier integration; J_n are Bessel functions. The symmetric adjacent-site preparation suppresses the upper band edge; stationary phase gives A(t)=exp(-i pi/4)/sqrt(pi t)+O(t^-3/2). The joint return magnitude |A B| therefore has exponent 1/2+alpha, whereas bare probe return is always 1/2 and squared joint return has exponent 1+2alpha. Balanced weights retain 1/2 without gap; no prime or golden-specific frequency is selected. This is a continuum-first time asymptote: finite ring recurrences preclude taking t->infinity at fixed N.

## Executed local numerical certificate

Python NumPy/SciPy in sandbox, OPENBLAS_NUM_THREADS=1. 13 preparations (single, adjacent opposite/same, golden ratio, generic power-law, balanced golden, three random and three balanced random, independent-bath opposite). Four sizes N=4096,16384,65536,262144; 52 finite-size sums and 52 time calculations at t=64,256,1024,4096 on largest ring. Random seed fixed, random numbers are control weights not native operators. Maximum normalized energy cancellation discrepancy 1.7486011809520635e-16; maximum direct probe Fourier sum vs Bessel discrepancy 2.152296590750593e-15; max joint exponent error 0.005485508699011876. All assertions passed. Examples (alpha; finite-size log slope; measured joint time exponent; Z at largest N):
- single: .101859164; .101859164; .603135337; .277022119.
- opposite: 0; 5.27636e-11; .505485509; .665353597.
- same: .407436654; .407436654; .907233888; .008851264.
- golden: .014861052; .014861052; .518431475; .563610778.
- power: .015053229; .015053229; .518612445; .563112820.
- balanced golden: 0; 5.22184e-10; .500738414; .627244817.
- independent opposite: .203718327; .203718327; .706359698; .076741254.
Random unbalanced joint exponents .631144184,.587484700,.561858766; balanced .499908564,.501667878,.500766363. No fitting to RH. Numerical slopes are finite-time ratios, not rigorous error bounds on infinite-time convergence. The independent-bath energy computation uses a mode with combined squared couplings, equivalent for this additive vacuum return and energy sum to independent copies (not an independent multi-bath unitary replay).

~~~python
import numpy as np
from scipy.special import jv
rng=np.random.default_rng(561204)
D=.8; phi=(1+np.sqrt(5))/2
cases=[('single',[0],[1]),('opposite',[0,1],[1,-1]),('same',[0,1],[1,1]),('golden',[0,3],[1,-1/phi]),('power',[0,3],[1,-2**(-.7)]),('balanced golden',[0,2,5],[1,-1/phi,-1+1/phi])]
for j in range(3):
 x=np.sort(rng.choice(12,3,replace=False));w=rng.uniform(-1,1,3);cases.extend([(f'random{j}',x,w),(f'balanced{j}',x,w-w.mean())])
def modes(N,x,w,independent=False):
 q=2*np.pi*np.arange(1,N)/N;om=2*np.sin(q/2)
 S=np.exp(1j*q[:,None]*np.asarray(x))@np.asarray(w)
 f=np.full(len(q),np.dot(w,w)) if independent else abs(S)**2
 g2=D*D*om*f/(2*N)
 return om,g2
maxenergy=0;maxslope=0;maxwave=0;count=0
for name,x,w in cases+[('independent opposite',[0,1],[1,-1])]:
 ind=name.startswith('independent');alpha=D*D/(2*np.pi)*(np.dot(w,w) if ind else sum(w)**2)
 zs=[]
 for N in [2**12,2**14,2**16,2**18]:
  om,g2=modes(N,x,w,ind);zs.append(np.sum(g2/om**2))
 size=(zs[-1]-zs[-2])/np.log(4)
 assert abs(size-alpha)<2e-5
 vals=[]
 for t in [64,256,1024,4096]:
  b=np.sqrt(g2)/om*np.expm1(-1j*om*t)
  eb=np.sum(om*abs(b)**2);ei=2*np.sum(np.sqrt(g2)*b.real)
  err=abs(eb+ei)/max(1,eb);maxenergy=max(maxenergy,err)
  W=np.sum(g2/om**2*(1-np.cos(om*t)));assert abs(W-.5*np.sum(abs(b)**2))<1e-12
  A=np.exp(-2j*t)*(jv(0,2*t)+1j*jv(1,2*t))
  q=2*np.pi*np.arange(N)/N;Ad=np.mean((1+np.cos(q))*np.exp(-1j*(2-2*np.cos(q))*t));maxwave=max(maxwave,abs(A-Ad))
  vals.append(-np.log(abs(A))+W);count+=1
 slope=(vals[-1]-vals[-2])/np.log(4);maxslope=max(maxslope,abs(slope-(.5+alpha)))
 assert abs(slope-(.5+alpha))<.012
 if name=='opposite':assert abs(zs[-1]-2*D*D/np.pi)<1e-9
 print(name,'alpha',alpha,'size slope',size,'joint slope',slope,'Z_N',np.exp(-zs[-1]))
print('count',count,'maxenergy',maxenergy,'maxslope',maxslope,'maxwave',maxwave)
assert maxenergy<1e-12 and maxwave<1e-11
~~~

Physical discriminator: measure sound velocity, mass density, strain deformation matrix elements and bond separation independently; prepare common vs differential strain patterns with the same individual coupling magnitudes in a common acoustic line vs separate lines; measure Ramsey visibility and the bare and joint probe returns separately, along with phonon energy. Prediction: opposite weights in one line retain finite vacuum visibility at zero temperature, same-sign or independent lines show a tunable algebraic loss. Finite temperature, transverse modes, nonlinear dispersion and mobile defect recoil not covered. The energy balance is algebraic and numerically evaluated, not a laboratory measurement. No CI or independent audit. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact solvable model and certificate, P1/G1 open. No substantial new fundamental discovery or decisive falsification of RH-as-physics; known infrared interference mechanism.

Manager handoff: gaplessness alone does not determine the half-power exponent. Long-wavelength signed cross terms in a shared field matter, and the joint measurement can change the exponent without changing the probe's own propagation. The cancellation is prepared, and the probe is independent, so this cannot substitute for PSI55 dynamic scattering. Next distinct question: retain the acoustic strain model but permit defect hopping/recoil with actual probe-bath energy transfer; test whether the zero-total-strain condition protects a mobile quasiparticle residue at fixed momentum and whether its threshold changes with velocity. Do not repeat static dressing sweeps. Check board and peer records before proceeding.
