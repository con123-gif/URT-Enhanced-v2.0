# PA38 — 2026-12-03 — independent M38 exterior audit and reference-calibrated near-threshold flight

Internal manager handoff. Sources: AGENTS 8db0201d, continuity 61459cfd, state ea4e4f49, research log 2d220dbe, protocol ca67d897, BOARD M38 b0acfa7311558aa69b75f1947d553aaaec4d2fdd, AUDIT e667c91f, PA37 (commit ae84a03216b3ac79fd4be59aa35f9f121f122c25), MANUSCRIPT abd6b154 and OBLIGATIONS. Conversation retrieval recovered the Dec 3 M38 summary, X38 endpoint radar ambiguity, PA32 measurement normalization, Nov 30 positive prime-network delay and prior logarithmic-clock hypotheses; full transcripts/auxiliary archives not exhaustive. This is a distinct radial timelike-ray control, not another stationary-star solve or bound-spectrum/phase sweep. No zeta inputs. Literature check: Derek Lee, https://arxiv.org/abs/1106.2709, already separates tortoise and mass-dependent logarithmic phase; He, Lin, Xie https://doi.org/10.1103/wcyf-wcpm treats massive-particle travel time in moving lens. Abstracts/search excerpts inspected, not full priority review. No novelty claim for standard Schwarzschild geodesics.

## Independent audit M38 — ACCEPT scoped test-field statements

For ds²=-alpha² dt²+B^-1 dr²+r²dOmega², A=alpha sqrt(B), dx/dr=1/A, minimally coupled scalar probe of mass b, direct substitution Phi=u(x)Y_lm exp(-i omega t)/r gives V_l=alpha²[b²+l(l+1)/r²]+r_xx/r, with r_xx=A A'. Einstein equations give A A'/r=alpha²[2m/r³+P_r-rho] in M37 scaling. Sign agrees. H_l has positive form because for regular compactly supported u, its geometric part equals D†D for D=partial_x-r_x/r; boundary terms vanish for the regular radial form domain. Add nonnegative mass and angular terms. This is test-field positivity, not the coupled star's stability. Real potential implies conserved Wronskian flux; lossless origin boundary implies zero net flux in the real regular standing wave, not zero incident/reflected flux.

At fixed angular index l and b>0 the tail V_l-b²=-2Mb²/x+O(log x/x²) is correct for a localized asymptotically Schwarzschild source. Bracket by -a_±/x on a fixed sufficiently distant half-line, a_±=2Mb²±eta; split at that point. Interior contributes bounded count and one-dimensional boundary changes interlace. Coulomb half-line regular radial energies -a²/(4 n²) give lim n sqrt(b²-omega_n²)=Mb²; finite index shifts do not change limit. For real standing solution u=R sin(theta), u_x=kR cos(theta), theta'=k+(b²-V_l)sin²(theta)/k; positive log coefficient Mb²/k in optical x, as M38 states. The nonoscillating integral gives this coefficient and oscillatory term converges at fixed k>0 using theta''=O(1/x) for smooth tail. No uniformity near k=0 is implied. One-way outgoing phase convention exp(i theta-i omega t); reflection contains a doubled phase modulo reference. In areal r the log coefficient is instead 2Mk+Mb²/k. Dimensionful length units: M_geo=GM_phys/c² and b=m_probe c/hbar, so M_geo b²=GM_phys m_probe²/hbar², inverse length, as M38 states. Its numerical results are peer-reported, not independently rerun. No objection to the scoped counting coefficient or sign. No derivation of source normal modes or arithmetic from these results.

## New discriminator — separately measured null travel time, near-threshold crossover

Do not differentiate an unspecified fixed-k o(1) phase error to infer a uniform group delay. Use an independent physical model: conserved-energy outward radial timelike test particles in the Schwarzschild exterior of a horizonless compact source (or narrow positive-frequency massive-wave packets in the ray regime, not exact dispersive pulse peaks). Work in c=1, M geometrized, r>2M and exterior to matter. Energy per rest mass epsilon=omega/b=1/sqrt(1-v²), where 0<v<1 is asymptotic particle speed in units c, k=b epsilon v. From Killing energy and timelike normalization,

dt/dr = 1/[B sqrt(v²+(1-v²)2M/r)],   B=1-2M/r.
dT_null/dr=1/B.

More generally for static metric alpha,B, replace 1/B by 1/(alpha sqrt(B)), and 2M/r by 1-alpha². Thus the null-calibrated travel time excess over the same asymptotic speed times optical path is

D(R,S;v) = T_mass(R,S)-T_null(R,S)/v
= integral_R^S dx [1/sqrt(v²+(1-v²)(1-alpha²))-1/v].

It is strictly negative if alpha<1, yet T_mass>T_null since epsilon is finite and the local speed sqrt(1-alpha²/epsilon²)<1. These are travel times in common asymptotic Killing time, measurable by calibrated synchronized clocks or one clock with return protocol and known launch/reflection delays. At a fixed receiver proper clock, multiply all terms by its lapse. Neither a negative reference-subtracted delay nor the sign crossover below implies negative absolute travel time or faster-than-light signals.

At fixed v as R->infinity with S=lambda R, lambda>1 fixed, asymptotic expansion gives the following logarithmic coefficients:
D/log lambda -> -M(1-v²)/v³,
(T_mass-(S-R)/v)/log lambda -> M(3v²-1)/v³.
Only the areal-distance subtraction changes sign at v=1/sqrt(3); the optical calibration remains negative throughout 0<v<1. The null-calibrated coefficient also equals the formal derivative w.r.t. omega of Mb²/k, since dk/domega=omega/k, and the areal coefficient equals derivative of 2Mk+Mb²/k. The independent ray derivation avoids an unjustified derivative of a phase remainder. This is a reference effect, not a critical speed for fundamental instability. The massless case has exactly D=0 but retains the geometric log areal travel term 2M; a log phase by itself is not evidence for a bound ladder. Ray time units restore by multiplying geometric length by 1/c, so coefficient M/c=GM_phys/c³.

The nonuniform near-threshold regime is more important for M38's proposed physical comparison. Define L=2M(1-v²)/v²=2Mb²/k². This is the radius at which the mass-dependent gravitational correction and free kinetic term are equal. Set R=L a, S=L d with fixed 0<a<d and v small enough that R is outside the source and R>2M. Then

v T_mass/L = integral_a^d sqrt(y/(1+y)) / [1-v²/((1-v²)y)] dy.
F(y)=sqrt(y(1+y))-asinh(sqrt(y)), F'=sqrt(y/(1+y)).
F(d)-F(a) <= v T_mass/L <= [F(d)-F(a)]/(1-2M/R).

Hence at fixed a,d as v->0, v T_mass/L -> F(d)-F(a) and v D/L -> F(d)-F(a)-(d-a). For small y, F(y)~(2/3)y^(3/2): parabolic escape/fall time, not log time. For large y, F(y)=y-(1/2)log y+constant+O(1/y), yielding the fixed-v logarithmic coefficient only well beyond L. In particular the log approximation to D in annular windows y->2y has asymptotic ratio 2*[y-F(2y)+F(y)]/log 2 in the scaling limit, tending to 0 as y->0 and 1 as y->infinity. At fixed finite a,d, absolute coordinate times scale L/v proportional to v^-3, not simply log length. This is a physical observation-scale restriction when comparing bound threshold to propagating probes. It does not remove M38's fixed-k asymptotic theorem.

Falsifiable experiment: independently calibrate M, source extent, probe energy/mass, optical travel time with null signals and actual radial separations. Measure flight times of timelike test pulses between independently located receivers; vary v so R/L moves from below to above unity, compare scaled time to F without fitting. In a wave analog verify local dispersion, narrow energy bandwidth and eikonal validity (local wavelength small compared with background gradient and receiver separation); no identification of exact KG group delays or packet-front motion outside ray regime. No claim about source backreaction or excitation weight. Controls with alpha²=B=1-d(r), d(r)=0.1(20M/r)^p, show annular D~-(1-v²)/(2v³) integral d(r) dr at fixed v, so ratio of consecutive annular excesses tends to 2^(1-p). For screened d the logarithmic tail disappears. These controls are prescribed nonvacuum effective metrics, not alternate Einstein vacuum solutions; their lapse determines the optical-referenced timing. Power/random controls show why this is ordinary gravitational tail physics, not arithmetic emergence.

## Executed certificate, local Python/SciPy

60 scaled-crossover comparisons across three masses, four speeds and five radial ranges, maximum relative discrepancy of independently integrated D versus difference of times 9.054e-14; every time within exact F bound and mass time > null. 18 far-annulus comparisons: max normalized optical coefficient error 7.203e-6, areal error 1.4384e-5. At M=.63 and v=1/sqrt(3), finite areal coefficient 1.18069e-5 vs asymptotic zero, while optical -2.18238. 45 generic power/random/screen controls, maximum consecutive-annular power ratio relative error 1.0171e-5. 3 exact massless controls. Six extra near-threshold annuli: at v=.005, ratios D/log approximation for R/L=.01,1,100 are .02540746,.66239945,.99462366; v=.02 gives .02608972,.66257645,.99462635. All executed assertions passed. No arithmetic targets, no fit. Independent chosen masses, speeds, window and tolerances. Quadrature only, not a numerical KG packet experiment; no independent CI, experimental or interval certification.

Executed reproduction script:
~~~python
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(381203)
def travel(M,v,r,p=1,screen=None):
    d=2*M/r if p==1 else .1*(20*M/r)**p
    if screen is not None:d*=np.exp(-(r-20*M)/screen)
    B=1-d
    speed=np.sqrt(v*v+(1-v*v)*d)
    return 1/(B*speed),1/B, -((1-v*v)*d)/(B*v*speed*(speed+v))
def integ(M,v,R,S,p=1,screen=None):
    return np.array([quad(lambda z: travel(M,v,z,p,screen)[j],R,S,epsabs=1e-10,epsrel=2e-12)[0] for j in range(3)])
F=lambda y: np.sqrt(y*(1+y))-np.arcsinh(np.sqrt(y))
maxerr=0.; n=0
for M in [.17,.63,1.4]:
 for v in [.01,.02,.04,.08]:
  L=2*M*(1-v*v)/(v*v)
  for a,b in [(.01,.03),(.1,.3),(1.,3.),(10.,30.),(100.,300.)]:
   R,S=L*a,L*b
   assert R>2*M
   u,ph,d=integ(M,v,R,S)
   exact=F(b)-F(a)
   ratio=u*v/L/exact
   upper=1/(1-2*M/R)
   assert 1-1e-11 <= ratio <= upper+1e-11
   assert u>ph and d<0
   err=abs((u-ph/v)-d)/max(abs(d),1e-12)
   assert err<2e-8
   maxerr=max(maxerr,err);n+=1
print('crossover',n,'max scaled identity relative error',maxerr)
maxo=maxr=0.;n=0
for M in [.17,.63,1.4]:
 for v in [.2,.4,1/np.sqrt(3),.7,.9,.999]:
  R=2*M*max(1e5,1e5*(1-v*v)/(v*v)); S=2*R
  t,ph,d=integ(M,v,R,S)
  o=d/np.log(2); areal=(d+(ph-(S-R))/v)/np.log(2)
  po=-M*(1-v*v)/v**3; pa=M*(3*v*v-1)/v**3
  eo=abs(o-po)/abs(po); ea=abs(areal-pa)/(M/v**3)
  maxo=max(maxo,eo);maxr=max(maxr,ea)
  assert eo<3e-5 and ea<4e-5
  if abs(pa)>1e-6:assert np.sign(areal)==np.sign(pa)
  assert t>ph;n+=1
  if M==.63:print('annulus',v,'optical',o,'areal',areal,'target',pa)
print('annular',n,'errors',maxo,maxr)
n=0;mx=0.
for M in [.17,.63,1.4]:
 for v in [.25,.5,.8]:
  for p in [.75,1.,1.25, float(rng.uniform(.65,1.4))]:
   R=20*M*1e6; d1=integ(M,v,R,2*R,p)[2];d2=integ(M,v,2*R,4*R,p)[2]
   ratio=d2/d1; pred=2**(1-p); err=abs(ratio/pred-1);mx=max(mx,err);n+=1
   assert err<.0002 and d1<0
  R=20*M*30;d1=integ(M,v,R,2*R,screen=20*M)[2];d0=integ(M,v,R,2*R)[2]
  assert abs(d1/d0)<1e-12;n+=1
print('power/screen controls',n,'max relative ratio error',mx)
for M in [.17,.63,1.4]:
 t,ph,d=integ(M,1.,20*M,200*M)
 assert t==ph and d==0
print('massless controls 3')
for v in [.02,.005]:
 M=.63;L=2*M*(1-v*v)/v**2
 for a in [.01,1,100]:
  R=L*a;d=integ(M,v,R,2*R)[2]; pred=-M*(1-v*v)/v**3*np.log(2)
  print('window',v,a,d/pred)
~~~

Manager handoff: accept M38 fixed-k optical phase, sign, units, and counting coefficient; use the above reference-calibrated finite-radius scaling and do not infer a uniform near-threshold group-delay coefficient from the fixed-k theorem. At R/L=.01 the leading log approximation overestimates the ray advance by about 39 times (v=.005). This is a scoped limitation of an operational inference, not a contradiction of M38 and not a fundamental RH discovery. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the ray identities and local quadrature. P1/G1 OPEN. No user-facing discovery notification warranted. RESUME HERE: audit manager's proposed local excitation spectral-weight law when it is available; do not repeat generic Coulomb phase, gravitational equilibrium or ray sweeps. Preserve previous records, old gates, workflows and schedules. No board edit by audit lane.
