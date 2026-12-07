# P-Z135 — 2026-12-07 — gapless conservative impedance echo with identical boundary power but variable tail

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic model and executed local certificate; P1/G1 OPEN. Manager audit requested, no routine notification.

Continuity: root AGENTS, continuity protocol, opening RESEARCH_STATE and RESEARCH_LOG (4fccb595), research protocol, unrelated Cathedral CI summary 3ac8e85c, BOARD including M143, ZERO_EXCLUSION.md opening headings and tail, and exact P-Z134 commit e2ff4fff1379119aa85a99d9bbf0dbf973e3b8a2 checked. P-Z134's gapped horn has algebraic continuum tails and a matched-correlation spectral-gap obstruction. This run switches to a gapless finite impedance stack backed by a reflecting wall, tests a causal radiation port and measured local filter, not another threshold quadrature. The initial board already warned against inferring decay from all-pass/causality; this is an explicit physical realization and controlled experiment of that limitation, not a claim of literature novelty. Full early transcripts and all auxiliary specialist files were not recovered. No old files, gates, schedules, registry or workflows edited.

## Exact physics and transfer audit

Consider a lossless one-dimensional acoustic transmission line with positive piecewise constant impedance Z_j, common wave speed c (density and bulk modulus can be varied together), layer length ell, an open semi-infinite exterior port, and rigid termination. Let dimensionless time T=t_phys/(2ell/c), so each layer has roundtrip delay 1. This is measured elapsed time, not a derivation of T=log n. In power-normalized traveling wave amplitudes the interface is the real orthogonal matrix [[r,t],[t,-r]], r=(Z_next-Z_prev)/(Z_next+Z_prev), t=sqrt(1-r^2). No energy is absorbed at interfaces, propagation, or wall; energy leaves the finite subsystem into the exterior. The waveguide is gapless. No primes or zeta values determine the impedances.

For one layer set z=exp(-s) and sum the repeated round trips, or eliminate the incoming internal wave. The exterior pressure reflection transfer is
 R_r(s)=(r+z)/(1+r z), 0<r<1.
For multiple layers the recursion is R_j=(r_j+z R_(j+1))/(1+r_j z R_(j+1)), R_(m+1)=1. For |z|<1 each step is analytic and contractive by the disk automorphism identity 1-| (r+w)/(1+rw) |^2=(1-r^2)(1-|w|^2)/|1+rw|^2. For |z|=1 it is unit modulus. In the one-layer case poles have real part log r, imaginary part odd multiples of pi. Their positions change with impedance at fixed travel time, while the exterior power spectrum remains exactly constant. This is conservative radiation, not material absorption.

For comparison to the specified arithmetic transfer, use the same causal first-order readout F(s)=1/(s+1), impulse exp(-T)1_(T>=0), which can be implemented by a calibrated first-order filter on the exterior reflected signal. This readout is not itself a conservative wave field. Its physical time constant is chosen equal to the layer roundtrip time; not a universal physical constant. H_model=R_r/(s+1). The arithmetic candidate H_arith=xi(s)/((s+1)xi(s+1)) has the same boundary magnitude wherever defined on s=i omega: functional equation xi(s)=xi(1-s) and conjugation give xi(i omega)=conj(xi(1+i omega)); xi has no zeros on Re=1 by the standard zeta zero-free line theorem. Hence both boundary power spectra are exactly 1/(1+omega^2). This does not identify the phases, pole positions or physical system. The model's causal L2 impulse norm squared is exactly 1/2 by Plancherel; energy of the wave network is separately conserved, not identified with this filter norm. The arithmetic boundary identity alone supplies no physical pole-width bound.

One-layer reflected impulse train has g_0=r, g_n=(1-r^2)(-r)^(n-1) for n>=1. Write a=exp(-1), T=N+u, N nonnegative integer, 0<=u<1. The filtered response is exactly exp(-u) A_N with
 A_N=C a^N+D(-r)^N, C=(1+ar)/(a+r), D=-(1-r^2)/(a+r).
Thus the exact squared-amplitude tail at integer N is
 E(N)=(1-a^2)/2 [C^2 a^(2N)/(1-a^2)+D^2 r^(2N)/(1-r^2)+2CD(-ar)^N/(1+ar)].
For r!=a the leading term has nonzero coefficient, giving decay exponent min(2,-2log r). For r=a the two terms can interfere at alternating N but E(N) includes subsequent intervals, and is bounded above and below by positive constants times a^(2N), so exponent remains 2. Monotonicity of E extends the integer exponent to real T. The arithmetic-style bound E(T)=O_epsilon(exp(-(1-epsilon)T)) for every epsilon>0 holds in this physical model iff r<=exp(-1/2). The condition is an impedance inequality (Z1/Z0<=(1+exp(-1/2))/(1-exp(-1/2)) for Z1>Z0), NOT a consequence of conservation or causality. For r approaching 1 from below the tail exponent approaches zero despite fixed gapless exterior, fixed roundtrip time and identical boundary power. At r=1 the isolated cavity decouples, a singular limit not included in theorem. No zeta input was used to generate the network.

This is a precise falsifiable prediction: change a layer's acoustic impedance holding wave speed and length fixed, calibrate the port and filter separately, measure phase-resolved reflected impulse train and integrated squared filtered signal. Keep drive off after a short pulse; account for the finite pulse shape and detector bandwidth, and distinguish pressure-squared filter norm from actual outgoing acoustic energy. Rigid wall and negligible material attenuation are model assumptions. Reflection energy normalized by incident energy remains unity in the ideal model, but tail widths vary. A finite multilayer stack with common roundtrip delay has rational reflection in exp(-s), so its resonance spectrum repeats in imaginary s with period 2pi (not an independently emerging prime-log ladder). Incommensurate layers or a scale-generated hierarchy are not excluded.

## Executed numerical receipt

Local container Python/NumPy/SciPy, exit 0. Seven independently specified profiles: single layers r=.2,.8,.95; matched 4-layer; uniform 4-layer; power-law impedance j^2; random positive impedance exp(U[-1,2]) seed 135. All same exterior impedance 1 and layer roundtrip 1. 7 x 4097 boundary frequency samples; 7 x 8192 direct scattering steps on one-way links; separate rational impulse recursion (4096 roundtrip steps each); 300 analytic single-layer tail comparisons. No finite-numerical arithmetic inference.

Maximum unit-modulus discrepancy 2.66453526e-15; maximum cumulative emitted plus internal link energy balance discrepancy 8.88178420e-16; maximum impulse discrepancy against rational calculation (including zero odd ticks) 2.22044605e-16; maximum filtered total norm discrepancy 5.55111512e-17. All assertions passed. Numerical tail E(10), E(20), E(40), and measured slope log(E(20)/E(40))/20:
- r=.2: 3.67131728e-9, 7.59172995e-18, 3.22525946e-35; 1.99999963 (exact 2).
- r=.8: .00131448902, .0000151678331, 2.01615156e-9; .44628708 (exact .44628710).
- r=.95: .00869916, .003119, .00040083; .10258659 (exact .10258659).
- matched: 3.07210618e-6, 6.33208277e-15, 2.69009308e-32; 2.
- uniform: .00563459690, .0000608472494, 1.03045248e-9; .54930619.
- power: .0233933102, .00133946258, .00000565641372; .27336168.
- random: .02744936, .00542054, .00018496; .16889071.
Multi-layer polynomial denominator numerical pole-rate predictions .54930614, .27953692, .16723040 respectively; not rigorous root enclosures or claims of finite-time pure exponential, and denominator cancellations must be checked before using a generic root criterion. Truncation at 4096 echo slots; no independent interval bound for multistack residual; observed norm agreement and direct energy ledger are numerical. Single-layer theorem does not depend on truncation.

Executed replay:
~~~python
import numpy as np
from scipy.signal import lfilter
from numpy.polynomial.polynomial import polyval
rng=np.random.default_rng(135)
profiles={'r=.2':[1.5],'r=.8':[9.],'r=.95':[39.],'matched':[1]*4,'uniform':[2]*4,'power':np.arange(1,5.)**2,'random':np.exp(rng.uniform(-1,2,4))}
a=np.exp(-1);N=4096
worst=np.zeros(4)
for name,Z in profiles.items():
 Z=np.r_[1.,Z]; r=np.diff(Z)/(Z[1:]+Z[:-1]); t=np.sqrt(1-r*r); m=len(r)
 P=Q=np.array([1.])
 for ri in r[::-1]:
  P,Q=np.polynomial.polynomial.polyadd(ri*Q,np.r_[0,P]),np.polynomial.polynomial.polyadd(Q,ri*np.r_[0,P])
 z=np.exp(-1j*np.linspace(0,2*np.pi,4097)); U=polyval(z,P)/polyval(z,Q)
 err=np.max(abs(abs(U)-1));worst[0]=max(worst[0],err)
 F=np.zeros(m);B=np.zeros(m); out=[]; E=0.;mx=0
 for j in range(2*N):
  A=np.r_[float(j==0),F[:-1]]; C=B.copy(); L=r*A+t*C; R=t*A-r*C
  B=np.r_[L[1:],F[-1]];F=R;out.append(L[0]);E+=L[0]**2
  mx=max(mx,abs(E+F@F+B@B-1))
 out=np.array(out);imp=np.zeros(N);imp[0]=1; g=lfilter(P,Q,imp)
 e=np.max(abs(g-out[::2]));odd=np.max(abs(out[1::2]));worst[1]=max(worst[1],mx);worst[2]=max(worst[2],e,odd)
 A=lfilter([1],[1,-a],g); tail=(1-a*a)/2*np.cumsum(A[::-1]**2)[::-1];worst[3]=max(worst[3],abs(tail[0]-.5))
 assert err<1e-11 and mx<1e-11 and e<1e-11 and odd<1e-12 and abs(tail[0]-.5)<1e-11
 poles=np.roots(Q[::-1]) if len(Q)>1 else np.array([]); rad=max(abs(1/poles),default=0.)
 rate=-2*np.log(max(rad,a)); print(name,'r',r,'rate',rate,'E10,20,40',tail[[10,20,40]],'late slope',np.log(tail[20]/tail[40])/20)
 if m==1:
  rr=r[0];C=(1+a*rr)/(a+rr);D=-(1-rr*rr)/(a+rr)
  n=np.arange(100)
  exact=(1-a*a)/2*(C*C*a**(2*n)/(1-a*a)+D*D*rr**(2*n)/(1-rr*rr)+2*C*D*(-a*rr)**n/(1+a*rr))
  assert np.max(abs(exact-tail[:100]))<1e-12
print('worst unitary, energy, impulse, norm',worst)
~~~

Remaining obstruction: neither conserved radiation nor matched boundary power fixes the arithmetic transfer's pole widths or signed cancellation. No laboratory data, independent CI or physical identification; geometry, impedances, filter and normalization investigator-chosen; no parameter-free fundamental law, no RH proof or general falsification. RESUME HERE: retire fixed commensurate cavities as a universal arithmetic selector. If manager wants continuation of this lane, test independently generated hierarchical lengths/impedance from a local physical growth or variational law, against power and random controls, and distinguish logarithmic frequency density from truly prime-specific structure. No routine update.
