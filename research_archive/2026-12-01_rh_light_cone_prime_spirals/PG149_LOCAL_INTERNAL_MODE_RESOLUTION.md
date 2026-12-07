# P-G149 — Local internal-mode resolution obstruction in a conserving waveguide lattice
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped theorem and numerical model; P1/G1 OPEN. Manager handoff. No notification: this is a restriction on a candidate, not decisive falsification of the broad physical-law hypothesis.

Preflight: root AGENTS, leading RESEARCH_STATE and RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD through M149, own PRIME_GEOMETRY and CONE_ENERGY keyword searches; exact preceding PG148 ed4290a9f8b036334b4f0771ef24d9ba90b10948 read. PG148 rules out additive physical 3D momentum realization, not internal mode space. G2/M1 arithmetic partition law remains prior. Board already has two-chain spectral energy and nonlinear mixing studies; this test instead concerns resolution of conserved internal charges by finite-range translation-averaged measurements, not transport, mode mixing or another winding calculation. Historical complete conversations, all auxiliary specialist files and CI not exhaustively checked. No claim of literature priority or native Cathedral operator. Previous work and gates unchanged.

## Independent physical model and exact discriminator

A periodic ring of N identical complex coupled-mode amplitudes a_j, with canonical first-order conservative equation i da/dt=H a. H=omega0 I+sum_{d=1}^q(h_d S^d+conj(h_d) S^{-d}), S a_j=a_(j+1), Hermitian and strictly positive. This is a linear conservative coupled-mode waveguide model (e.g. tight-binding optical amplitudes); time is physical time, h_d and omega0 have units angular frequency; multiply a^* H a by a fixed action unit to obtain energy. In numerical units omega0=1. Unitary Fourier modes b_k have k=2pi l/N and positive frequencies omega_k=omega0+2 Re sum_d h_d exp(i d k), derived from local couplings. No prime energies, zeta modes, golden constants or fitted couplings used. Mode energies E_k=omega_k |b_k|² and total E=sum E_k are conserved. Total action sum |a_j|² is also conserved. For a fixed choice of this physical eigenbasis, w_k=E_k/E, C=1-sum w_k² is the exact formal cone-defect analogue if energy occupies orthogonal internal directions. It is not physical spacetime invariant mass.

The spatially summed energy correlations Q_r=<a,S^r H a>/E=sum w_k exp(i r k) are conserved because H and S commute. They have quadratic measurement range at most r+q lattice sites (periodic distance). Parseval gives 1-C=(1/N)sum_(r=0)^(N-1)|Q_r|². This is an exact recovery of the formal internal cone with sufficiently extensive mode information, not independent arithmetic selection. In particular a detector restricted to correlations Q_0,...,Q_R (and conjugates) cannot determine C even with exact time histories.

Sharp result: assume Q_1=...=Q_R=0, Q_0=1 and 0<=R<N. For any lattice point k_j, D_j(k)=sum_(r=0)^R exp(i r(k-k_j)). Then sum_k w_k |D_j(k)|²=R+1 because all nonconstant difference moments vanish. The contribution at k_j is w_j(R+1)², so w_j<=1/(R+1). Thus sum w²<=1/(R+1), while sum w²>=1/N by Cauchy-Schwarz. The defect range is exactly [1-1/(R+1),1-1/N] whenever m=R+1 divides N: compare uniform energy occupations on all N modes vs uniform on an equally spaced coset of m Fourier modes. Both produce identical measured Q_r at all times for r<=R and exactly the same conserved total energy. Their defect difference 1/m-1/N remains nonzero as N->infinity at fixed detector range. This excludes reconstruction by any nonlinear function of these restricted correlations, not only linear estimators. The bound is not a theorem about all possible local observations; spatially resolved measurements, other observables and longer-baseline correlations can distinguish these states.

Stronger simultaneous control: compare uniform action distribution |b_k|²=1/N and uniform action on a coset of m equally spaced modes, with m dividing N and m>max(R,2q). All translation-invariant U(1)-invariant quadratic spatial averages of range <=R are then identical, since their kernels are Laurent polynomials in exp(ik) of degree <=R; this includes the total action and all corresponding real and imaginary correlators. Total energy equals omega0 in both since q<m. Squaring omega_k produces a Laurent polynomial of degree <=2q<m, so its average over the m-point coset and over all N frequencies equals the same number A=omega0²+2 sum |h_d|² (N>2q). The two energy-normalized purities are A/(N omega0²) and A/(m omega0²), respectively. Their defect gap equals (1+2 sum |h_d|²/omega0²)(1/m-1/N). No requirement to select frequencies by arithmetic or vary initial phases to make these measurements identical. Anomalous quadratic observables breaking U(1), local site-resolved measurements, nonquadratic data and inhomogeneous probes are outside this stronger theorem. In either experiment a detector measuring the first previously missing appropriate Fourier correlation or the full mode spectrum can distinguish the preparations. This explicitly distinguishes the existence of a formal infinite-dimensional internal cone from an independently locally observable physical conservation law. The normal-mode occupations are prepared, not dynamically selected.

## Executed physical-model experiment

Local container OPENBLAS_NUM_THREADS=1 python /tmp/pg149.py, exit 0. 108 real-space complex DOP853 trajectories, 27 geometry/coupling cases x four preparations. N=96,192,384; R=1,3,7; nearest hopping -0.2, power-law finite range d=1..3 with h_d=-.12/d^1.5, and seeded complex random translation-invariant hopping (Hermitian conjugate reverse). Independent seeded phases for every preparation, positive dispersion checked. Real-space evolution uses shifts, independent Fourier exact solution used for comparison, four sample times 0,.37,2,8 in inverse onsite-frequency units. Maximum absolute sampled conservation discrepancy 5.494058541444247e-10; maximum difference between theoretically indistinguishable measured correlations/energies 2.5538168448966216e-11; maximum defect-gap prediction discrepancy 3.565259198978765e-12; maximum norm error of ODE vs exact Fourier evolution 2.8481275622047464e-10. All programmed assertions passed. At N=384, equal-energy preparation gaps at R=1,3,7 are .4973958333333333,.2473958333333333,.1223958333333333 across all three coupling controls. Equal-action stronger gap at R=1: nearest .3571875 (m=3), power .1264920138888889 (m=8), random .130562197142315 (m=8); at R=7: nearest .1321875, power .1264920138888889, random .12507560593323253 (all m=8). These are model predictions at matched measurements; not fits. Finite periodic lattice, linear conservative first-order dynamics, chosen couplings, no laboratory validation, CI or independent replay. No prime selection or RH-specific threshold emerges. The obstruction does not apply to arbitrary nonlinear fields or arbitrary local tomography. The controls demonstrate that the effect is generic.

Executed reproduction (same algorithm):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(149)
count=0; max_cons=max_blind=max_pred=max_flow=0.; examples=[]
for N in (96,192,384):
 for R in (1,3,7):
  m=R+1
  assert N%m==0
  for label,hops in [('nearest',np.array([-.2])),('power',-.12/np.arange(1,4)**1.5),('random',rng.uniform(-.12,.12,3)+1j*rng.uniform(-.08,.08,3))]:
   q=len(hops); k=2*np.pi*np.arange(N)/N
   omega=1+2*sum((h*np.exp(1j*(d+1)*k)).real for d,h in enumerate(hops));assert min(omega)>0
   def H(a):return a+sum(h*np.roll(a,-d-1)+h.conjugate()*np.roll(a,d+1) for d,h in enumerate(hops))
   def obs(a,L):
    b=np.fft.fft(a,norm='ortho'); E=omega*abs(b)**2;w=E/E.sum()
    ha=H(a);Q=np.array([np.vdot(a,np.roll(ha,-r)) for r in range(L+1)])/E.sum()
    A=np.array([np.vdot(a,np.roll(a,-r)) for r in range(L+1)])
    return E.sum(),A,Q,1-w@w
   def evolve(w,energy_weight,L):
    global count,max_cons,max_flow
    n=w/omega if energy_weight else w
    a0=np.fft.ifft(np.sqrt(n)*np.exp(1j*rng.uniform(0,2*np.pi,N)),norm='ortho');times=[0.,.37,2.,8.]
    sol=solve_ivp(lambda t,a:-1j*H(a),(0,8),a0,t_eval=times,rtol=2e-10,atol=2e-12,method='DOP853');assert sol.success
    out=[]
    for t,a in zip(times,sol.y.T):
     exact=np.fft.ifft(np.fft.fft(a0,norm='ortho')*np.exp(-1j*omega*t),norm='ortho');max_flow=max(max_flow,np.linalg.norm(a-exact));o=obs(a,L);out.append(o)
    for o in out:
     z=out[0];max_cons=max(max_cons,abs(o[0]-z[0]),np.max(abs(o[1]-z[1])),np.max(abs(o[2]-z[2])),abs(o[3]-z[3]))
    count+=1;return out[-1]
   u=np.ones(N)/N;v=np.zeros(N);v[(np.arange(m)*(N//m)+1)%N]=1/m
   a=evolve(u,True,R);b=evolve(v,True,R)
   max_blind=max(max_blind,np.max(abs(a[2]-b[2])));max_pred=max(max_pred,abs(a[3]-b[3]-(1/m-1/N)))
   m2=next(d for d in range(max(R,2*q)+1,N+1) if N%d==0)
   v2=np.zeros(N);v2[(np.arange(m2)*(N//m2)+1)%N]=1/m2
   a2=evolve(u,False,R+q);b2=evolve(v2,False,R+q)
   max_blind=max(max_blind,abs(a2[0]-b2[0]),np.max(abs(a2[1][:R+1]-b2[1][:R+1])))
   pred=np.mean(omega**2)*(1/m2-1/N);max_pred=max(max_pred,abs(a2[3]-b2[3]-pred))
   if N==384:examples.append((R,label,m,m2,a[3]-b[3],a2[3]-b2[3],pred))
print('trajectories',count,'max conservation',max_cons,'max blind',max_blind,'max prediction',max_pred,'max ODE vs exact',max_flow)
for x in examples:print(x)
assert max(max_cons,max_blind,max_pred,max_flow)<2e-8
~~~

## Physical test and resume

Use an independently calibrated periodic coupled resonator array, prepare broad equal-energy modal population vs sparse evenly spaced population, matched total energy, verify nearest spatially averaged complex correlations via coherent detection and separately record full Fourier-plane power. For R=1 and N=96, predicted defect gap 1/2-1/96=.4895833333 despite identical zero first energy correlation. Equal-action comparison additionally matches all range-one U(1)-invariant averaged quadratic probes when m>max(1,2q); measure calibrated dispersion and gap from the formula above. Finite losses, inhomogeneity, detector averaging and nonlinear mode conversion limit exact equality; monitor these independently. No claim of actual measurement. Manager audit: exact finite Fourier positivity bound, weighted purity and physical measurement scope. Next: test a genuinely local interacting field with a conserved channel-resolved observable not reducible to these global Fourier charges, or derive a scoped obstruction to simultaneous conservation and mixing; distinguish local observable from global spectral statistics. Avoid overlapping integration's nonlinear FFT mixing study. Do not edit manager board, protected workflows, old gates, schedules or past evidence.
