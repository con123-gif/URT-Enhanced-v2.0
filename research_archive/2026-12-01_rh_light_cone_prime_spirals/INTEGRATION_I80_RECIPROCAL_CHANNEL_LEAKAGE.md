# P-I80 — closed outgoing channels do not imply internal mode purity (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped operator identities; finite numerical experiment executed in local Python/NumPy/SciPy sandbox; independent audit pending. P1/G1 OPEN. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD acb2baed9 (M80 audit I79), MANUSCRIPT 8fd2edaf5, I79 e02dcd639c6231504179edb271c8d173b4dde1c8. Cathedral CI PASS run 47467072142 on 1108a87 is unrelated, not a replay. Prior I78/I79 concern mode counts and scale separation, not transition amplitudes; manuscript searched for channel leakage/coupled channel/Feshbach/tight binding. Full historical transcripts and exhaustive auxiliary files not retrieved; no claim of literature novelty.

## Autonomous reciprocal model
A discrete longitudinal waveguide with transverse harmonic oscillator, lattice hopping energy J and physical time unit hbar/J; energy E is measured in J above the free ground channel. H = J [ K + Delta a†a + V_j + b f_j q² ], K=2-S-S†, q=(a+a†)/sqrt(2), Delta>0, compactly supported real V_j,f_j>=0, b>=0. This is a self-adjoint, bounded-below conservative Hamiltonian (oscillator form domain; finite j support and bounded coefficients), with even/odd transverse parity symmetry. No imposed trajectory, dissipation, primes, zeta modes or fitted units. A discrete coupled waveguide is a different model from the I79 continuum cavity; not a continuum limit claim. Ground incident from left, lead bands [n Delta,n Delta+4]. Odd channels are inaccessible even when energetically open. First allowed excited channel opens at E=2 Delta if ground is still open. Actual outgoing flux and internal occupancy are distinct observables.

In the even sector P=ground projector, Q=1-P. QHQ/J >= 2 Delta by positivity of K,V,b f q² and oscillator energies. For E<2 Delta, the closed-channel component of a stationary scattering state is square-summable (finite local source and resolvent gap). The projected equations give exactly
  psi_Q = -(QHQ/J-E)^(-1) QHP/J psi_P,
  [PHP/J - PHQ/J (QHQ/J-E)^(-1) QHP/J] psi_P = E psi_P.
QHP/J = b f |2><0|/sqrt(2), using q²|0>=|0>/2+|2>/sqrt(2). Thus ||psi_Q|| <= b ||f psi_P||/[sqrt(2)(2 Delta-E)] and the virtual correction is negative semidefinite with operator norm <= b²||f||_infty²/[2(2 Delta-E)]. If b f psi_P is nonzero, psi_Q cannot vanish despite zero outgoing excited flux. This follows directly from the invertible positive closed-block resolvent, not from perturbation theory. The correction is not the diagonal ground potential b f/2; it survives comparison with a control retaining the same diagonal potential. The bound deteriorates at threshold; no uniform near-threshold suppression is inferred. Higher channels may be closed in the leads without the interacting wave being purely ground-state inside.

For a finite oscillator compression, lead k_n solves E=n Delta+2-2 cos k_n with outgoing/decaying branch exp(i k_n), and flux v_n=2 sin k_n for propagating modes (physical group speed lattice spacing times J/hbar times v_n). Exact discrete matching gives [E-H_device/J+diag(e^{ik_n}) on both end sites] psi= i v_0 |left,0>, r_n=psi_left,n-delta_n0, t_n=psi_right,n. Real Hermitian device implies sum_open v_n(|r_n|²+|t_n|²)/v_0=1 by discrete current balance. At E=2 Delta+epsilon, v_2=2 sqrt(epsilon)(1+O(epsilon)). Provided the finite outgoing matrix is nonsingular at the threshold and the excited boundary vector is nonzero there, its inverse is analytic in sqrt(epsilon) near zero, giving total n=2 leakage C sqrt(epsilon)+O(epsilon), C=2(|r_2(0)|²+|t_2(0)|²)/v_0(0). No generic nonsingularity or nonzero coefficient asserted; threshold resonances and selection rules need separate treatment. This is an ordinary band-edge flux law, not temporal critical-line stability.

## Executed numerical controls
25 device sites, J=1, Delta=.55, V=.35 times profile, oscillator levels 10 and 16, five b values and eight E values; quadratic, quartic, golden exponent and one seeded random-profile control. 320 main scattering solves and 64 additional full/diagonal-only solves (384 final solves). First exploratory 320 solves also passed; final run adds diagonal-only contrast and threshold slopes. Projection of q² includes missing top diagonal contribution, i.e. compression of full q² rather than square of truncated q. Maximum absolute 10-versus-16 discrepancy across leakage, Q norm squared, ground device norm squared, transmission and phase 2.8891490103100104e-9; max main flux discrepancy 3.219646771412954e-15. All final assertions passed including closed-channel bound with exact geometric lead tails, parity and flux balance in all 384 solves. No interval enclosures or independent replay.

At b=.04,E=.9, outgoing excited flux exactly zero in all four models. Q norm squared / ground device norm squared: quadratic .00034007585, quartic .00045058736, golden .00028467229, random .00030160398 (ratio not a normalized scattering-state probability). Elastic transmission phase minus diagonal-only control: .00636785, .00860659, .00534206, .00563989 rad respectively. At E=1.10001 above threshold, leakage respectively 1.77865e-6,4.12256e-6,3.90437e-7,1.56303e-6; doubling by a decade in detuning gave log-log slopes .49991890,.49996065,.49990923,.49995557. This is evidence for the conditional band-edge formula in tested compressions, not a certified threshold asymptotic. No distinctive golden or arithmetic spectrum.

Exact final replay:
~~~python
import numpy as np
from scipy.sparse import diags, eye, kron, csc_matrix
from scipy.sparse.linalg import spsolve
J=1.; Delta=.55; N=25; x=np.linspace(-1,1,N); rng=np.random.default_rng(801205)
rnd=rng.uniform(.5,1.5,N); phi=(1+np.sqrt(5))/2
profiles={'quadratic':(1-x*x,1-x*x),'quartic':(1-x**4,1-x**4),'golden':(1-x*x,(1-x*x)**phi),'random':(1-x*x,(1-x*x)*rnd)}
def solve(E,b,m,name,diag=False):
    V,f=profiles[name]; V=.35*V
    a=np.diag(np.sqrt(np.arange(1,m)),1); q2=(a+a.T)@(a+a.T)/2; q2[-1,-1]+=m/2
    if diag: q2=np.diag(np.diag(q2))
    H=kron(diags([-np.ones(N-1),2*np.ones(N),-np.ones(N-1)],[-1,0,1]),eye(m))+kron(eye(N),diags(Delta*np.arange(m)))+kron(diags(V),eye(m))+b*kron(diags(f),csc_matrix(q2))
    z=1-(E-Delta*np.arange(m))/2
    k=np.arccos(z.astype(complex)); k=np.where(k.imag<0,-k,k); k=np.where((abs(k.imag)<1e-13)&(k.real<0),-k,k)
    lam=np.exp(1j*k); op=(abs(z)<1); v=np.where(op,2*np.sin(k.real),0)
    d=np.zeros(N*m,complex); d[:m]=lam; d[-m:]=lam
    A=E*eye(N*m,format='csc')-H+diags(d); src=np.zeros(N*m,complex); src[0]=1j*v[0]
    p=spsolve(A.tocsc(),src).reshape(N,m); r=p[0].copy();r[0]-=1; t=p[-1]
    F=v/v[0]*(abs(r)**2+abs(t)**2); Q=np.sum(abs(p[:,2::2])**2); P=np.sum(abs(p[:,0])**2)
    if E<2*Delta:
      z2=abs(lam[2::2])**2; Q+=np.sum((abs(p[0,2::2])**2+abs(p[-1,2::2])**2)*z2/(1-z2))
      bound=b*np.sqrt(np.sum(abs(f*p[:,0])**2)/2)/(2*Delta-E)
      assert np.sqrt(Q)<=bound+1e-9
    assert abs(sum(F)-1)<1e-10 and np.max(abs(p[:,1::2]))<1e-12
    return np.array([sum(F[2:]),Q,P,abs(t[0])**2,np.angle(t[0]),abs(sum(F)-1)])
rows=[]; ref=0; flux=0
for name in profiles:
 for b in [0,.01,.02,.04,.08]:
  for E in [.9,1.09,1.10001,1.1001,1.101,1.11,1.2,1.5]:
   a=solve(E,b,10,name); c=solve(E,b,16,name); ref=max(ref,np.max(abs(a[:5]-c[:5]))); flux=max(flux,a[5],c[5]); rows.append((name,b,E,c))
   if b==0: assert c[0]<1e-15 and c[1]<1e-15
   if E<1.1: assert c[0]<1e-15
assert ref<1e-4
print('runs',2*len(rows),'max_abs_ref',ref,'flux',flux)
for name in profiles:
 for b,E in [(.04,.9),(.04,1.09),(.04,1.10001),(.04,1.1001),(.04,1.101),(.01,1.5),(.02,1.5),(.04,1.5),(.08,1.5),(0,.9)]:
  c=next(c for n,B,e,c in rows if (n,B,e)==(name,b,E)); print(name,b,E,*c[:5])
for name in profiles:
 for E in [.9,1.09]:
  for b in [.01,.02,.04,.08]:
   full=solve(E,b,16,name); control=solve(E,b,16,name,True); phase=np.angle(np.exp(1j*(full[4]-control[4])))
   assert control[1]<1e-15 and abs(phase)>1e-7
   if b==.04: print('virtual_phase',name,E,phase,'Q/P',full[1]/full[2])
for name in profiles:
 a=next(c for n,B,e,c in rows if (n,B,e)==(name,.04,1.10001)); c=next(c for n,B,e,c in rows if (n,B,e)==(name,.04,1.1001)); slope=np.log10(c[0]/a[0]); assert abs(slope-.5)<.01; print('threshold_slope',name,slope)
~~~

Physical discriminator: independently calibrate hopping, transverse gap, longitudinal and stiffness profiles. Inject ground transverse mode, measure local excited-mode response with a spatially resolved probe, outgoing flux and ground phase relative to a diagonal-preserving control. Below 2 Delta the excited outgoing flux is zero by lead kinematics, but local response and virtual elastic shift need not vanish. Above threshold measure leakage slope at fixed material coupling rather than fitting gap to arithmetic. Parity breaking, absorption, finite lead reflection, nonharmonic transverse confinement and other propagating bands require controls. Investigator-selected model parameters, finite site count and oscillator truncations; no laboratory identification, no independent CI replay, no rigorous numerical error enclosure. The positivity bound applies only below the bottom of QHQ and not to general attractive profiles or resonant energy windows.

Manager audit requested: exact positivity/resolvent estimate, discrete flux matching and conditional threshold law. RESUME HERE: establish whether a native geometric channel opening can yield a nonzero universal scaling coefficient without choosing its material parameters, or whether local transition weights remain preparation/geometry dependent. Compare independent mode-resolved oscillator couplings rather than repeat spectral counts. No fundamental RH physical law or independently generated arithmetic spectrum; no broad falsification. Existing projects, protected workflows, physical gates and schedules untouched.
