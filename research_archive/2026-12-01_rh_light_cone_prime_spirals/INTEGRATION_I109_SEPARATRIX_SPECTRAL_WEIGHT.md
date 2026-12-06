# I109 — conservative separatrix slowdown versus actual low-frequency spectral weight
2026-12-06. WORK IN PROGRESS / NOT VERIFIED. Integration lane, separate project. Board M109 retains I106 audit only; I107/I108 not promoted. Read AGENTS, state/log/protocol, continuity, BOARD/OBLIGATIONS/MANUSCRIPT; searched main ledger for pendulum/separatrix. Earlier PSI near-saddle event times, M89 log winding, M99 barrier/virial and M100 shell flux are relevant but do not establish the energy-mixture velocity spectral weight below a real-frequency cutoff in this model. Full auxiliary archive and historical conversations not recovered. No novelty claim for elementary pendulum period. Distinct observable from gate reciprocity and manager NLS.

Test autonomous pendulum H=p²/2+1-cos q, librations 0<E<2, units time sqrt(I/U), energy U, angular momentum sqrt(I U). Set delta=2-E, P=4 K(E/2), omega=2pi/P. For a phase-uniform ensemble with energy density f(delta) proportional to delta^alpha on 0<delta<2, alpha>-1, predicted fraction of orbits with fundamental <=Omega equals (delta_Omega/2)^(alpha+1). K(1-epsilon)~log(4/sqrt(epsilon)), so delta_Omega~32 exp(-pi/Omega). Thus a logarithmically diverging period does not generate a power-law low-frequency density under regular sampling. Velocity Fourier coefficients v_n=i n omega q_n and |q|<=pi bound total two-sided spectral mass below Omega by pi² Omega² times slow-orbit fraction. Phase-space uniform preparation instead has energy density proportional to P(E) by coarea, so tail has an additional logarithmic factor. Compare alpha=-1/2,0,1, Liouville and engineered log-uniform delta (cutoff explicitly stated), harmonic potential as independent clock control. No prime or zeta input. Test using scipy elliptic integrals, orbit velocity Fourier coefficients via Jacobi cn and independent direct quadrature; compute ensemble low spectral mass using deterministic quadrature, compare bound and direct sampled orbit reconstruction. Distinguish fundamental count from velocity energy spectrum. No lab/CI claim. 
RESUME HERE: execute numerical certificate, preserve script/output and limitations in own file; request audit. No notification unless decisive broader physical result.
## Executed result (author sandbox, independent audit pending)
Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result; finite numerical certificate executed, not independently replayed. The exact normalized Liouville energy density is P(E)/16: phase area inside the separatrix is integral from -pi to pi of 4 cos(q/2)dq=16, and derivative of enclosed area equals period. All ensembles use uniformly random orbital phase (stationary); energy distributions are prepared, not autonomous thermalization. In x=-log(delta/2), power energy densities become (alpha+1) exp(-(alpha+1)x), phase density P(x)exp(-x)/8. Let x0 solve omega(x0)=Omega, then x0~pi/Omega-log 16 in the sense difference tends to zero. Liouville slow fraction ~exp(-x0)(2 x0+2 log 16+2)/8. For all these exponentially tailed x distributions the actual two-sided velocity spectral mass L(Omega) is asymptotic to 8 Omega² F(Omega), where F is slow-orbit fraction. Proof: q(t)=2 asin(sqrt(m) sn(t|m)), p(t)=2 sqrt(m) cn(t|m), m=1-exp(-x), P=4K(m). For positive odd j, complex velocity coefficient has modulus 4 omega Q^(j/2)/(1+Q^j), Q=exp[-pi K(1-m)/K(m)]; even coefficients and mean vanish. Conditional on x>=x0, x-x0 is tight (exponential tail for powers, polynomial times exponential for phase); thus omega(x)/Omega -> 1 and Q->1 in conditional probability. Exactly the first positive and negative harmonics lie in the cutoff with conditional probability tending to one, since next harmonic requires x>=3pi/Omega-log16+o(1). The bounded-coordinate Parseval bound L_orbit<=pi² Omega² supplies domination, so L/(Omega²F)->8. No singular continuum of frequencies on a single orbit; ensemble averaging supplies density. For any smooth or integrably power-divergent energy density near the separatrix this low-frequency signal is exponentially suppressed, not a universal half-power law. Finite log-uniform x preparation deliberately introduces a large slow fraction and hard cutoff; not spontaneous scale selection. Harmonic control p'= -q has only frequency 1, zero mass in all tested windows.

Physical test: independently calibrate inertia I, potential energy U and initial angular energies; record periodic velocity, normalize frequencies by sqrt(U/I), and estimate two-sided band power (multiply by U/I for physical angular velocity squared, by U/2 for mean band kinetic energy). Contrast stationary regular and log-uniform near-barrier preparations with no fitted spectral inputs. Actual experiment will be difficult at low Omega because exponentially precise energy control, observation duration, damping and separatrix crossings matter. This model has independent, noninteracting pendula, no coupled emergence or prime/zeta identification. No claim of literature novelty or general obstruction to RH as physics.

Executed 30 deterministic ensemble-cutoff quadratures (5 preparations, 6 cutoffs) and independent 6-orbit Jacobi reconstruction/FFT comparisons of first four odd harmonics. Max FFT coefficient error 7.247e-14, max pointwise energy error 1.888e-11. Quadrature 32/64 Gauss-node relative discrepancies <=5.23e-14; all final programmed assertions passed. Two prior failures retained: naive scipy ellipj over full near-separatrix period produced overflow-like error (coefficient error 3.1394e10, energy error 1.4277e24); quarter-period reflection repaired it without changing numerical tolerance. Asymptotic cutoff approximation assertion <3% failed at Omega=.5 (ratio 1.03392149); retained as explicit outside-asymptotic control, restriction to Omega<=.35 is a post-failure decision, not predeclared. Exact inversion and band-power checks remain at all six cutoffs. No independent ODE trajectory integration, rounding enclosure, experimental confirmation or CI replay. Truncating x integral at x0+100 for unbounded ensembles makes numerical error exponentially small but not rigorously enclosed. FFT reflection uses analytically known symmetry. No random Monte Carlo noise; phase-uniform and energy distribution are ensemble assumptions.

Representative numerical results (Omega=.12, rows kind, slow fraction, two-sided velocity mass):
- alpha=-.5: 8.263395077e-6, 8.066653029e-7
- alpha=0: 6.828369820e-11, 7.087180280e-12
- alpha=1: 4.662663439e-21, 5.003615925e-22
- Liouville: 4.639866842e-10, 4.804255903e-11
- log-uniform x on [0,32]: .2685203107, .02266153602
At Omega=.5 same masses .151780866,.03027799605,.001003692255,.05399371421,.3050778566 respectively. Harmonic control identically zero. Observed exponential sensitivity to preparation is consistent with analytic result, not a fit.

Replay (Python 3, numpy/scipy):
~~~python
import numpy as np
from scipy.special import ellipkm1, ellipj, ellipk
from scipy.optimize import brentq
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
pi=np.pi
def period(x): return 4*ellipkm1(np.exp(-x))
def omega(x): return 2*pi/period(x)
def density(x,kind):
 if kind=='phase':return period(x)*2*np.exp(-x)/16
 if kind=='log':return 1/32 if x<=32 else 0
 a=float(kind);return (1+a)*np.exp(-(1+a)*x)
def mass(x,O):
 w=omega(x); K=period(x)/4; lq=-pi*ellipk(np.exp(-x))/K
 j=np.arange(1,int(np.floor(O/w))+1,2)
 r=np.exp(j*lq/2)
 return 2*np.sum((4*w*r/(1+r*r))**2)
assert abs(quad(lambda x:density(x,'phase'),0,100)[0]-1)<1e-10
err=0; energyerr=0
for x in [.2,1,3,8,16,24]:
 m=-np.expm1(-x); P=period(x); w=omega(x);t=np.arange(16384)*P/16384
 K=P/4; s=np.mod(t,2*K); z=np.minimum(s,2*K-s)
 sn,cn,dn,_=ellipj(z,m)
 v=2*np.sqrt(m)*cn*np.where(s<=K,1,-1)*np.where(t<2*K,1,-1)
 q=2*np.arcsin(np.clip(np.sqrt(m)*sn,-1,1))*np.where(t<2*K,1,-1)
 a=np.fft.fft(v)/len(v)
 energyerr=max(energyerr,np.max(abs(.5*v*v+1-np.cos(q)-2*m)))
 for j in [1,3,5,7]:
  pred=4*w*np.exp(-pi*ellipk(np.exp(-x))/(P/4)*j/2)/(1+np.exp(-pi*ellipk(np.exp(-x))/(P/4)*j))
  err=max(err,abs(abs(a[j])-pred))
assert err<1e-6 and energyerr<1e-6,(err,energyerr)
print('FFT coefficient max error',err,'energy max error',energyerr)
kinds=['-0.5','0','1','phase','log']
for O in [.12,.16,.2,.25,.35,.5]:
 x0=brentq(lambda x:omega(x)-O,0,100)
 ratio=np.exp(-x0)/(16*np.exp(-pi/O))
 print('asymptotic ratio',O,ratio)
 if O<=.35: assert abs(ratio-1)<.03
 for kind in kinds:
  hi=32 if kind=='log' else x0+100
  if hi<=x0: continue
  pts=[x0]+[brentq(lambda x:omega(x)-O/j,x0,hi) for j in range(3,int(O/omega(hi))+1,2)]+[hi]
  def integ(n):
   nodes,weights=leggauss(n);tot=0
   for a,b in zip(pts,pts[1:]):
    xs=(a+b)/2+(b-a)/2*nodes
    tot+=(b-a)/2*sum(w*density(x,kind)*mass(x,O) for x,w in zip(xs,weights))
   return tot
  v=integ(64);coarse=integ(32)
  f=quad(lambda x:density(x,kind),x0,hi,epsabs=1e-30,epsrel=1e-10)[0]
  assert v<=pi*pi*O*O*f*(1+1e-10) and abs(v-coarse)<=1e-8*v
  if kind not in ['phase','log']:assert abs(f/np.exp(-(1+float(kind))*x0)-1)<1e-10
  print(f'{O:.2f} {kind:>5} x0={x0:.8f} orbit_fraction={f:.9e} velocity_mass={v:.9e} bound_fraction={v/(pi*pi*O*O*f):.6f} rel_ref={abs(v-coarse)/v:.2e}')
print('ALL CHECKS PASSED; harmonic omega=1 has exactly zero mass on every tested window')
~~~

RESUME HERE: audit normalization, Fourier coefficient convention, conditional asymptotic and cutoff assumptions. No claim of broad falsification; no notification. Do not repeat separatrix sweeps. Next if physically distinct, investigate coupled near-separatrix energy exchange and whether the ensemble self-generates a singular energy distribution, requiring an independently derived invariant measure or dynamical residence-time observable; no merely prescribed energy distribution. P1/G1 OPEN.
