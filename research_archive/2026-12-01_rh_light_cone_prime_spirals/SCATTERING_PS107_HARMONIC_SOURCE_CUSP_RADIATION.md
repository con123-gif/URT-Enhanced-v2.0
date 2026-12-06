# PS107 — 2026-12-06 — harmonic connection pulse and true continuum radiation

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped spectral derivation and executed quadrature; no certified numerical enclosure, independent audit or lab validation. P1 remains OPEN. Not a notification-level fundamental discovery.

Preflight: AGENTS.md, PS106 at b8673c14af0c790d61096870841e5f2099a81681, PS104 blob 4adc1865b2863f2d96a6c89cb93dda12721f8de0, BOARD.md f420bad6bf184ef8f69f683917f5f5215f910c2d (M118, scattering metric eigenbranch torque still outstanding), RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595 heads, continuity 61459cfd, protocol head, CI summary a9ec07fe (2026-12-06 16:15:34, unrelated to this calculation). Relevant earlier conversation is recovered in this thread and PS106; full raw 23 Nov–1 Dec history not recovered. Resume PS106's specific radiation question, not another compact approximation or new equivalence of RH. No changes to old gates, workflows, board, registry or schedules. One specialist file. Sources for the standard Eisenstein spectral expansion, normalization and unfolding: D. Zagier, Eisenstein series and the Selberg trace formula, https://people.mpim-bonn.mpg.de/zagier/files/scanned/EisensteinSelberg/fulltext.pdf ; prior geometry anchor https://doi.org/10.1093/imrn/rnab376 (PS104). The calculations below use the standard spectral theorem; no claim that Rankin–Selberg unfolding itself is new.

## Geometry determines the source independently of zeta

Let G=PSL(2,Z), G'=its commutator subgroup, index six. Surface X=G'\H is the PS104 punctured modular torus, area 2pi, unit curvature radius. Write eta(z)=q^(1/24) product_(n>=1)(1-q^n), q=exp(2pi i z). The weight-two multiplier of eta^4 is a character: on T it is exp(pi i/3), on S it is -1, hence its kernel is G' by the abelianization C6. The differential eta^4 dz descends, and in the width-six cusp variable q6=exp(2pi i z/6) it extends nonvanishing across the compactification (eta^4~q6). On the genus-one compactification it spans holomorphic differentials. Every real harmonic form in the handle-period sector is a=Re(c eta^4 dz) for some complex c, with norm |a|_g^2=|c|^2 V(z), V=y^2|eta(z)|^8. The period normalization fixes c; the fractional energy results do not depend on c. This is the actual hyperbolic source, not a prescribed random potential. Importantly, although a itself transforms, its squared norm is invariant under the whole deck C6. Thus all directions in handle space have the same source shape up to a scalar. No primes, zeros, or fitted amplitudes in deriving V.

The source F of PS106, centered by projection away from the constant, is |c|^2(V-mean V)/sqrt(2pi) on X. Under the unitary invariant-subspace identification with L2(G\H) (multiply the lifted function by sqrt(6)), F corresponds to |c|^2 F_b, F_b=(V-mean V)/sqrt(A), A=pi/3. The Laplacians intertwine, so all spectral energy fractions may be calculated on the base modular orbifold. The cusp width and normalization are accounted for: E_X with leading coefficient y^s equals the pullback of E_G, since G=G_infty G', and its continuum measure with unnormalized y^s leading term is dr/(4pi*6); the unitary reduction instead uses dr/(4pi). This is not an assumption of absence of bound modes on X; only the deck-invariant component is forced at order eps^2.

## Exact continuous-sector energy and threshold law

Set E(z,s)=sum_(G_infty\G) Im(gamma z)^s for Re s>1 and meromorphic continuation. Delta E=s(1-s)E. On the critical spectral axis s=1/2+ir, lambda=1/4+r^2, continuum measure dr/(4pi). Let B(s)=int_(G\H) V E(z,s) dmu. The integral converges locally meromorphically because V decays exponentially in the cusp. For s on the spectral axis the constant term subtraction has zero overlap: int E dmu=0 by integrating the eigenvalue equation on a truncated quotient; the boundary derivatives are O(Y^(-1/2)) and lambda>0. Thus the source spectral density on positive r is

dmu_Fb/dr = |B(1/2+ir)|^2/(2pi A).

For real s>1 unfolding gives a separate exact check. Expand eta^4=q^(1/6) sum_(n>=0) b_n q^n. Orthogonality in x on the strip gives B(s)=Gamma(s+1) sum_(n>=0) |b_n|^2/[4pi(n+1/6)]^(s+1). Nonnegative summation for real s>1 and absolute convergence for complex s in that half-plane follow from unfolding of the integrable positive V times E(Re s). This is a geometric differential's Rankin–Selberg overlap, not a model in which zeta zeros are put into the drive. The function B is not identically zero since B(s)>0 for real s>1. Meromorphic continuation and the absence of real-axis scattering singularities (in particular zeta nonvanishing on Re=1 away from its pole) imply B has at most isolated zeros on the positive-r axis. Hence the continuous projection of this source is nonzero on almost every frequency above threshold. This proves there is genuine continuous-sector excitation at leading order for any nonzero fixed-duration sine pulse in PS106, even if discrete modes also receive energy. Proof: its compact-time pulse transform J_T(omega)=int_0^T sin^2(pi t/T) exp(i omega t)dt is entire and not identically zero (J_T(0)=T/2); its real zeros are isolated. Integrate its squared modulus against the positive-a.e. density. Neither a gap nor a positive source alone was enough to establish this for an arbitrary cusp source.

More explicitly, for x(t)=eps sin(pi t/T), the leading energy in the continuum after the pulse is

E_cont / eps^4 -> |c|^4/(4pi A) int_0^infty |J_T(sqrt(1/4+r^2)) B(1/2+ir)|^2 dr.

The scalar spectral evolution is unitary/conservative after the driver ends; continuous energy refers to the propagating sector (escaping compact regions in the time-averaged local-energy sense for finite-energy states by local compactness and continuous spectral evolution), not loss of total wave energy. No claim of exact finite-time net flux across a chosen detector. At this order the torus has just one open cusp. The opposite control, a nontrivial deck-character source, has zero continuous projection: E_X is deck-invariant, and the character sectors are orthogonal. Those sectors have no zero cusp Fourier mode; their transverse effective potential diverges in the cusp, so this is an exact selection rule for linear unperturbed evolution, not a claim about higher-order nonlinear mixing. A constant source has zero centered projection. The power and random controls below preserve the same geometry but vary source profile, not harmonic form. They do not test nonarithmetic geometry.

Additional near-cutoff prediction: E(z,1/2)=0 since the scattering coefficient there is -1, and E is regular at the center. Consequently B(1/2+ir)=O(r), and the spectral energy density in r is O(r^2) for a fixed finite pulse. Changing to dimensionless physical frequency omega=sqrt(1/4+r^2), dr/domega=omega/r, gives density O(sqrt(omega-1/2)). No nonzero leading coefficient is proved here. This is a threshold suppression, not an RH-scale temporal decay rate. Physical frequency is c_wave omega/ell and time unit ell/c_wave; absolute energy requires field normalization and |c| fixed from actual periods. The short-pulse bound below uses |J_T|<=T/2.

## Executed continuum projection on the genuine hyperbolic geometry

Used the eta product for source and the independently known exact spectral resolution for measurement, not a time-dependent PDE solver. The spectral diagnostic explicitly evaluates zeta(1+2ir), so this is NOT a zeta-free numerical wave reconstruction; no zeros or prime frequencies supplied and the source is geometry-generated. The completed Eisenstein expansion, with L(s)=pi^(-s)Gamma(s)zeta(2s), on the line is
L(s) E(z,s)=2 Re[L(s)y^s]+4 sqrt(y) sum_(n>=1) D_n(r) K_(ir)(2pi n y) cos(2pi n x),
D_n(r)=sum_(d|n) cos(r log(n/d^2)).
Use K_(ir)(v)=int_0^infty exp(-v cosh t) cos(rt)dt. The norm computed by direct physical-space quadrature is N=||F_b||^2=(int V^2/A)-(int V/A)^2. Integrate over the actual fundamental domain |x|<=1/2,y>=sqrt(1-x^2), dmu=dxdy/y^2. The positive-r continuum weight W8=int_0^8 dmu_Fb, which is bounded by N exactly in the infinite-precision spectral theory. The ratio W8/N is the fraction of *source norm* in the finite continuous band, and tends to the fraction of leading hard-mode energy in this band in the sudden-pulse limit T->0 after eps->0 (dominated convergence with J_T/T<=1/2). For finite duration, define C8(T)=1/2 int_0^8 |J_T|^2 dmu_Fb. All hard-mode energy outside that band is bounded above at leading order by (T^2/8)(N-W8), including discrete and high-r continuum. Thus the finite-band fraction of hard-mode energy is at least C8/[C8+(T^2/8)(N-W8)] in exact theory. The numerical estimate of a tiny residual is not rigorously enclosed; this inequality is analytic, its numerical substitution is not a certified lower bound.

Local container NumPy, SciPy and mpmath, OPENBLAS_NUM_THREADS=1. Nine spectral quadratures, three resolutions per source; r in (0,8) with 8 panels, 12/20/24 nodes per panel; geometry integration N=24/40/64 per coordinate per y panel; Y=14/20/24; Fourier/eta terms=5/7/9. Bessel integral truncated to t=4 with 80 Gauss nodes at all resolutions; mpmath zeta 28 dps converted to double. 27 pulse-weight integrals from these same quadratures, not 27 independent PDE evolutions. Assertions passed on first final run. Fine results (source amplitude c=1):
source | mean V | N | W8/N
---|---|---|---
harmonic | .06177921373591636 | .0023890977822483756 | .9999999893609276
power V^2 | .006205769032076413 | .000036461592423304805 | .9999982348220704
random modulated V | .06182383680328647 | .002393431934176073 | .9979447629503246

Harmonic source positive-r band fractions in unit-width bins 0..8:
.370105536708946, .446161312221514, .157064300871894, .025343970949136, .00127683373383123, .0000246907465967196, .0000230477219191326, .000000296407090606.
Fine C8(T) for T=.5,2,8 respectively: 7.310360835845082e-5, .0008817794665074297, .0017027698751969056. Ratio C8/(N*T^2/8): .9791627135783872, .7381694236705444, .08909063328471387. Harmonic W8/N numerical residual ~1.064e-8, maximum first-to-fine change ~5e-12. All three harmonic resolutions yield near-total continuum-band projection. Even the power control is near total; random control ~99.79%. Random coarse-to-fine change ~6.2e-7. No arithmetic uniqueness: smooth low-scale sources on this geometry also couple very efficiently. Residual includes uncomputed high-r continuum and discrete spectrum; do not label it entirely trapped energy. No numerical proof of exact 100% escape, no certified digits for tiny residual, no direct far-field flux or independent validation. No claim of prime-law emergence or RH. Chosen T, controls, cutoffs, seed and numerical tolerances investigator-selected. The fixed Bessel quadrature and shared analytic formula may hide common systematic errors. Modest pulse amplitude assumption and projected gauge action remain PS106 assumptions, not a full Maxwell-scalar theory.

Physical test: independently calibrate periods, source field, curvature radius and wave speed on a one-cusp waveguide; prepare constant field, drive a weak return pulse in handle holonomy and measure energy spectrum of radiation through cusp receiver vs residual core modes. Predicted fourth-power amplitude scaling and dominant band from omega=.5 to sqrt(64.25) in dimensionless units; compare pulse durations and source-profile controls, or use a nontrivial deck sector as exact dark control in the symmetric limit. The source and geometry must be prepared; no autonomous selection or dimensional scale derived. Need independent PDE wave propagation with absorbing/outgoing boundary, continuum-vs-discrete discrimination and lab validation before physical identification.

## Executed replay
~~~python
import numpy as np
import mpmath as mp
from numpy.polynomial.legendre import leggauss
from scipy.special import loggamma
mp.mp.dps=28
A=np.pi/3

def calc(N,Y,nr,R,terms,kind="harmonic"):
 x,wx=leggauss(N);x=x/2;wx=wx/2
 a,wa=leggauss(N); y0=np.sqrt(1-x*x)
 y=np.concatenate([y0[:,None]+(2-y0[:,None])*(a+1)/2,np.broadcast_to(2+(Y-2)*(a+1)/2,(N,N))],axis=1)
 w=np.concatenate([(2-y0[:,None])*wa/2,np.broadcast_to((Y-2)*wa/2,(N,N))],axis=1)*wx[:,None]/y**2
 z=x[:,None]+1j*y;q=np.exp(2j*np.pi*z)
 V=y*y*np.exp(-2*np.pi*y/3)
 for n in range(1,terms+1): V*=abs(1-q**n)**8
 if kind=='power': V=V**2
 if kind=='random':
  rng=np.random.default_rng(107);g=np.zeros_like(y)
  u=(y-1.2)/2.;mask=(u>0)&(u<1);bump=np.zeros_like(y);bump[mask]=np.exp(4-1/(u[mask]*(1-u[mask])))
  for n in range(1,5):g+=rng.uniform(-.5,.5)*np.cos(2*np.pi*n*x[:,None]+rng.uniform(0,2*np.pi))
  V*=np.exp(bump*g)
 mean=np.sum(w*V)/A; norm=np.sum(w*V*V)/A-mean**2
 a,b=leggauss(nr);r=(np.arange(R)[:,None]+(a+1)/2).ravel();wr=np.tile(b/2,R)
 t,wt=leggauss(80);t=(t+1)*2;wt=wt*2
 C=np.cos(r[:,None]*t)*wt
 W=w*V*np.sqrt(y)/np.sqrt(A)
 const=np.exp(1j*r[:,None]*np.log(y).ravel())@W.ravel()
 non=np.zeros_like(r)
 for n in range(1,terms+1):
  v=(W*np.cos(2*np.pi*n*x[:,None])).ravel()
  B=np.exp(-2*np.pi*n*y.ravel()[:,None]*np.cosh(t))
  k=C@(v@B)
  div=np.array([d for d in range(1,n+1) if n%d==0])
  D=np.sum(np.cos(r[:,None]*np.log(n/div**2)),axis=1)
  non+=4*D*k
 s=.5+1j*r
 Lam=np.exp(loggamma(s)-s*np.log(np.pi))*np.array([complex(mp.zeta(complex(2*ss))) for ss in s])
 amp=(2*np.real(Lam*const)+non)/abs(Lam)
 density=amp**2/(2*np.pi)
 assert np.all(np.isfinite(density))
 frac=np.sum(wr*density)/norm
 bands=[]
 for j in range(R):bands.append(float(np.sum((wr*density)[j*nr:(j+1)*nr])/norm))
 print(kind,'N Y nr R terms mean norm frac bands',N,Y,nr,R,terms,mean,norm,frac,bands,flush=True)
 assert 0<frac<1.000001
 zz,ww=leggauss(100)
 for T in [.5,2.,8.]:
  J=np.exp(1j*np.sqrt(.25+r*r)[:,None]*T*(zz+1)/2)@(ww*np.sin(np.pi*(zz+1)/2)**2*T/2)
  value=.5*np.sum(wr*density*abs(J)**2)
  print('T',T,'continuum coefficient',value,'relative impulse bound',value/(norm*T*T/8),flush=True)
 return mean,norm,frac
if __name__=='__main__':
 for kind in ['harmonic','power','random']:
  a=calc(24,14,12,8,5,kind); b=calc(40,20,20,8,7,kind); c=calc(64,24,24,8,9,kind); assert abs(b[2]-c[2])<1e-4
  if kind=='harmonic':assert c[2]>.99999
~~~

Manager audit request: check six-sheet unitary reduction, normalization, meromorphic overlap/nonzero proof, cutoff suppression, spectral-energy bound and limits of interpreting nearly complete finite-band projection; independently replay with varied Bessel quadrature or direct cusp matching. The manager's metric eigenbranch torque assignment is still outstanding. RESUME HERE: derive metric-modulus wave torque from covariant stress variation, keeping area and cusp normalization explicit, and compare arithmetic metric versus equal-curvature Teichmuller deformations; alternatively independent PDE validation of radiation if assigned by manager. Do not infer that radiation drives geometry to arithmeticity. No substantial fundamental discovery or decisive broader falsification; no notification.
