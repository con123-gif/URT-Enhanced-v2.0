# PA123 — fixed-angular-momentum kinetic law and independent M123 audit
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped classical ensemble identities. P1/G1 OPEN.

Preflight: AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 0379e471 (M123), PA122 cf021a66 (commit 4bd3b347), summary 655439c1 (CI pass on unrelated e25ceec). Recovered portions of Nov30–Dec1 conversations: arithmetic cone, prime delay and spiral cancellation, not independent physical identification; later log orbit, shell and angular-momentum conditioning. Full historical and auxiliary retrieval incomplete. No novelty priority claim; no old queue, registry, gate, workflow or schedule changes.

## Independent M123 audit: ACCEPT with scope
Equal unit masses, COM removed, orthonormal planar Jacobi q,p in R4. H=K+G log R+U(n), K=p²/2, R=|q|, n=q/R, G=sum positive g_i; U=sum g_i log r_i(n). Reference units implicit; all logarithms dimensionless. L=Jq dot p, J simultaneous right-angle rotations. Write p=(L/R)Jn+v, v in the orthogonal three-space. The angular momentum delta contributes 1/R, and the energy delta over v gives 4pi sqrt(2) sqrt([E-G log R-U-L²/(2R²)]_+). This establishes M123's coarea formula. Rescale R=R_m x, R_m=exp((E-U)/G). F(a)=integral_0^1 x² sqrt([-log x-a/x²]_+) dx is continuous at 0 by dominated convergence, F(0)=Gamma(3/2)/3^(3/2), support a<1/(2e). Binary circles disjoint, measure comparable to s ds, R_m comparable to s^(-a_i), a_i=g_i/G. Fixed L integrable iff every a_i<2/3. Tail substitute s=|L|^(-1/a_i)y: compact y support and majorant C y^(1-3a_i), so D(E,L)~C_E |L|^(3-2/b), b=max a_i, positive C_E, ties add. Hence k-th absolute moment of normalized unrestricted shell finite iff b<2/(4+k), equality logarithmically divergent. All finite unrestricted shells have infinite second moment since b>=1/3. Joint shell density bounded on compact L by D(E,0); no hidden singularity at zero. M123's numerical evidence not independently replayed, its leading asymptotic and small-a replacement not absolute error bounds.

## Additional physical prediction: conditional kinetic variance
At fixed E,L, retain the kinetic-energy delta as independent observable. For k>=0 and R_k=exp((E-k-U)/G), integrate the radial delta first after resolving p:
d²D/(dL dk) in informal notation (joint K,L shell density) = (4pi sqrt(2)/G) integral_S3 R_k³ sqrt([k-L²/(2R_k²)]_+) dn.
Here D(E,L) is the marginal over k, so more precisely call the RHS d_E(L,k). No division by rotation group. At L=0 the distribution is Gamma(shape=3/2, rate=3/G), already PA122. At every finite L with b<2/3 the conditional mean K is exactly G/2. Proof: let A=L²/(2R_k²), A'=2A/G, R_k'=-R_k/G. Differentiate R_k³ [k-A]_+^(3/2): derivative=(3/2)R_k³ sqrt([k-A]_+) (1-2k/G) on positive support and zero elsewhere. Boundary terms vanish at k=0 and infinity. Integrate k then n; absolute integrability follows from comparison with R_k³ sqrt(k), and angular integrability b<2/3. Thus mean is independent of L, no time ergodicity required.

For |L|→infinity, each binary sector a=a_i has R_k=A_E(s,angles)e^(-k/G)s^(-a), A_E continuous positive at s=0. Set s=|L|^(-1/a)y; local joint density scaled by |L|^(2/a-3) converges at k>0 to a positive factor times
 e^(-2k/(a G)) k^(1/a-1).
Indeed substitute y=(sqrt(2k) A_E(0)e^(-k/G))^(1/a) z, leaving integral_0^1 z^(1-3a) sqrt(1-z^(2a)) dz, finite for a<2/3. For dominance use upper bound A_E<=C, support y<= (sqrt(2k) C exp(-k/G))^(1/a), and bound square root by sqrt(k); integrating y yields C' exp(-2k/(aG)) k^(1/a-1), integrable against all nonnegative polynomial moments. Outside binary neighborhoods R_k sqrt(2k) bounded uniformly in k, so no contribution for sufficiently large L. Largest a=b dominates; ties have identical k dependence. Dominated convergence including k integration proves normalized conditional K tends in distribution and all nonnegative integer moments to Gamma(shape=1/b, rate=2/(bG)). Mean G/2, variance bG²/4. This differs from zero-L variance G²/6: for equal bonds limiting variance is G²/12, exactly half; inverse-index b=6/11 gives 3G²/22; changing bond allocation changes result continuously. No arithmetic or zeta input. Positive homogeneous power potential has bounded L at fixed E, so this high-L regime does not exist there; analytic control only. Physical fixed-core or finite vessel also bounds L at fixed E for confining log interactions with bounded-below individual potentials; ideal limiting prediction cannot be directly extrapolated at fixed cutoff. Ensemble preparation rather than a single orbit's time series is necessary. Measure kinetic variance in calibrated fixed-E narrow-L ensembles while independently varying coupling ratios and physical cutoffs. No laboratory or autonomous temporal spectrum, no RH-law inference.

## Executed local certificate (Python/SciPy, /tmp/pa123.py)
Computed full support of joint K density in each of three disjoint binary sectors for dimensionless G=1,E=0,L>=4, four profiles, four L values, two quadrature meshes (96 sector quadratures), plus 15 scalar Gamma moment quadratures. Unlike M123's marginal tail calculation, this retains K. Outside sectors u_i=|x_i|²/R²<.05 all r_i>=sqrt(.1), hence R_k sqrt(2k)<=sqrt(10/e)<4; sectors disjoint by triangle inequality and sum r_i²=3. In each sector A/A0 is positive and bounded, using exact distances. Radial root and weighted quadratures are floating point; no interval proof. All assertions passed; largest relative mesh discrepancy 5.413e-10; largest final variance difference <5e-4 (actual random profile about 1e-8 or smaller). Means .5 to displayed precision. Variance at L=4,16,256,65536:
flat .0833332647,.0833333333,.0833333333,.0833333333;
inverse-index .13635673,.13636359,.13636364,.13636364;
seeded random (.27530989,.32324116,.40144895) .09936018,.100182704,.100355997,.10036223;
(.6,.2,.2) .1499973,.14999997,.15,.15.
Zero-L variance .1666666666663 from scalar quadrature. Local execution, not independent CI replay; no trajectories, actual sampling, lab test or fixed-core calculation. Profiles, unit normalization, seed and L values are investigator-selected controls, not fitted constants. The quadrature uses gamma weights to remove known endpoint factors and is not an independent discovery of the exponent.

Reproduction (executed):
```python
import numpy as np
from scipy.special import roots_jacobi, roots_genlaguerre, gamma, beta
rng=np.random.default_rng(12345)
profiles={'flat':np.ones(3)/3,'power':np.array([1,.5,1/3])/(1+.5+1/3),'random':rng.dirichlet([15,15,15]),'between':np.array([.6,.2,.2])}
def sector(g,L,n):
 a,b,d=g; A0=2**(-a/2)*1.5**(-(1-a)/2)
 assert a<2/3
 x,kw=roots_genlaguerre(n,1/a-1); K=x*a/2
 c=(np.sqrt(2*K)*A0*np.exp(-K)/L)**(2/a)
 C=np.cos(2*np.pi*np.arange(n)/n)[None,:]
 def rel(w):
  u=c[:,None]*w**(2/a); aa=1.5-u; bb=np.sqrt(3*u*(1-u))*C
  return ((aa+bb)/1.5)**(-b/2)*((aa-bb)/1.5)**(-d/2)
 lo=np.zeros((n,n));hi=np.ones((n,n))*1.5
 assert np.max(c*1.5**(2/a))<.05 and np.all(rel(hi)<hi)
 for _ in range(48):
  mid=(lo+hi)/2; mask=mid<rel(mid);lo=np.where(mask,mid,lo);hi=np.where(mask,hi,mid)
 wm=(lo+hi)/2
 power=1/a-2.5
 v,vw=roots_jacobi(n,.5,power);v=(v+1)/2;vw=vw*2**(-1.5-power)
 z=np.zeros_like(wm)
 for V,W in zip(v,vw):
  w=wm*np.sqrt(V);A=rel(w); z+=W*A**3*np.sqrt(np.maximum(0,1-w*w/A**2)/(1-V))
 corr=np.mean(z*wm**(2/a-3),axis=1)
 fac=(1/a)*L**(3-2/a)*A0**(2/a)*2**(1/a-1.5)*(a/2)**(1/a)
 return fac*np.array([np.dot(kw,corr*K**m) for m in range(3)])
def calc(g,L,n):
 z=sum(sector(np.roll(g,i),L,n) for i in range(3));return z[1]/z[0],z[2]/z[0]-(z[1]/z[0])**2,z[0]
for name,g in profiles.items():
 print(name,g,'asymptotic variance',max(g)/4)
 for L in [4.,16.,256.,65536.]:
  x=np.array(calc(g,L,24));y=np.array(calc(g,L,48));print(L,y,'ref',max(abs(x/y-1)));assert abs(y[0]-.5)<1e-7 and max(abs(x/y-1))<2e-6
 assert abs(y[1]-max(g)/4)<.0005
from scipy.integrate import quad
for shape,rate in [(1.5,3),*((1/max(g),2/max(g)) for g in profiles.values())]:
 z=np.array([quad(lambda k:k**(shape-1+j)*np.exp(-rate*k),0,np.inf,epsabs=1e-11)[0] for j in range(3)]);m=z[1]/z[0];v=z[2]/z[0]-m*m;assert abs(m-.5)<1e-9 and abs(v-shape/rate**2)<1e-9
 print('gamma',shape,rate,m,v)
```

## Manager handoff / RESUME HERE
Accept M123 scoped coarea and tail theorem. Additional observable shows universal conditional mean does not imply universal fluctuations, even at fixed actual conserved L. Do not spend more cycles on static log-shell moments. Next audit manager's physically distinct autonomous clock or spectral generator: require actual measured temporal events, independently calibrated microscopic scale, conserved energy and controls, no encoded zeta frequencies. No fundamental discovery or decisive broad falsification; no user notification. No protected files or schedules altered.
