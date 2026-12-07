# PA143 — magnetic twist caustics and finite-aperture recurrence (2026-12-07)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped REVIEW + physical discriminator; P1/G1 OPEN. No fundamental discovery or broad decisive falsification; no notification recommended. Manager handoff via this audit-owned file only.

## Preflight and M143 review
Root AGENTS reviewed; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (partial older records); CI summary 8407fc36 at 18444c5 reports unrelated PASS, physical gates open. Board blob 400043ea264efc11fe8670a5c1008d25c254986d M143, AUDIT e667c91f, previous PA142 commit 141acf3641c50a52ba0ba84ad3f65c19193453de retrieved. Targeted historical conversation search recovered earlier M141/142 and X142 geometry-return results but no exact twist-caustic aperture calculation; no literature novelty claim. Older/auxiliary records not exhaustively recovered. Project-specific AGENTS absent. User's separate physics mission supersedes old queue; no changes to gates, old project, workflows or registry. Local executed certificate embedded here; no independent CI for it.

M143 ACCEPT scoped formula and measure: at fixed speed v, s=sin(theta)-A(x) is invariant under x'=v cos(theta), y'=v sin(theta), theta'=v A'(x). Crossing flux |cos(theta)|dtheta maps to uniform s separately on each directional branch. Integrating dy/d|x|=(s+A)/sqrt(1-(s+A)^2), on each accessible linear segment, gives difference of sqrt(1-u²) at clipped endpoints times inverse slope. Pass visits each segment once; reflection visits each accessible flank twice per direction-restoring cycle. Zero-length accessible intervals contribute zero. This validates D(s) and its factor c(s) (not a speed or universal clock). For triangular H>2 all nonexceptional section trajectories reflect; with C=w/H, D=2L s/sqrt(1-s²)+2C sqrt(1-s²), L=a-w. D'=2[L-C s(1-s²)]/(1-s²)^(3/2); maximum of s(1-s²) is 2/(3sqrt(3)). Strict monotonicity under M143's inequality, surjectivity by endpoint limits and nonzero derivative give unique rational-winding direction and countable null periodic set. Riemann-Lebesgue applies to L1 pushforward density and equidistribution in law modulo one for cycle multipliers q->infinity. Not an elapsed-time result or individual first-return law. Area/flux preservation rules out positive-measure attraction to isolated periodic points in finite invariant measure by recurrence; does not exclude islands or phase trapping. M143 author quadratures not independently replayed in full; extra calculation below uses a new thin-gap regime. No two-coordinate perturbation experiment (manager owns that).

## Extra discriminator: square-root and cube-root apparent recurrence without dynamical attraction
Use same conservative triangular strip, H>2, choose physical longitudinal gap L and transverse period b>0. Fix a local interval J about a direction s0, with no other root of D/b=1 in J. Local joint recurrence probability on one complete direction-restoring cycle at transverse half-aperture epsilon*b is P_J(epsilon)= (1/2) measure{s in J: |D(s)/b-1|<epsilon}, uniform flux density. This counts only the designated winding-one branch, not all returns; no conditioning renormalization. If first nonzero Taylor coefficient of F=D/b-1 at s0 is a_k, then by local monotonicity on either side and Taylor expansion P_J(epsilon)~(epsilon/|a_k|)^(1/k). For k even the two sides meet at an extremum; both contribute. Exact recurrence directions still have zero measure. Physical v cancels in D, energy mv²/2 unchanged.

At the twist threshold L_c=2C/(3sqrt(3)), s_c=1/sqrt(3), D'=D''=0 but D'''=9sqrt(2) C>0. D remains strictly increasing (derivative positive except isolated s_c); exact recurrence still null. Set b=D(s_c)=16C/(3sqrt(6)) by selecting torus period, not by fitting an arithmetic number. Then a_3=9sqrt(3)/16 and
  P_J(epsilon) ~ (16 epsilon/(9sqrt(3)))^(1/3).
A fold is obtained with s0=.4 and L=C s0(1-s0²), so D'=0 and D''=-2C(1-3s0²)/(1-s0²)^(3/2) !=0. With b=D(s0), exponent 1/2 and a_2=D''/(2b). A regular branch with L=2L_c and b=D(s_c) yields exponent 1. None is a prime-specific exponent. For detuned L near L_c and b=D(s_c), linear term is 2(L-L_c)/(b(1-s_c²)^(3/2)); cubic law is not asymptotic for any fixed nonzero detuning at this root. On the positive-detuning side the linear-to-cubic aperture crossover is of order |a_1|^(3/2)/sqrt(|a_3|), obtained by balancing linear and cubic terms; only a scaling estimate, not an exact crossover threshold. Negative detuning can introduce two additional roots, which must not be counted in the isolated-branch formula.

This is a finite-aperture caustic of the displacement observable (pushforward density singularity), not phase attraction, diffusion or a new force. The critical geometry is chosen, not dynamically selected. In particular the exponent alone cannot identify an intrinsic physical critical law. Dimensional check: L,C,b are lengths, D is length, s and epsilon are dimensionless. No arithmetic data, fitting or zeta amplitudes.

## Executed independent controls
w=.6, H=3, ramp heights [0,1,2,3,2,1,0], equal widths or inverse-square widths or one seed-143 random width vector rescaled to total w. All cases at same speed and kinetic energy, but different selected periods L and b as declared. Around s0 in J=s0±.02 the turning height is <1, so only first and last ramp segments contribute; C_eff=d[0]+d[-1] (height step 1). Thus same closed D with C_eff, independently checked by integrating segment trajectory displacements. In controls b is individually calibrated to D(s0), not held fixed; this isolates aperture scaling at an existing winding-one root. High precision is essential because simple-root widths at eps=1e-16 approach double precision. Numerical program: local Python mpmath 65 digits, NumPy/SciPy, exit 0; 25 aperture evaluations (50 boundary bisections), 15 independent quadratures of spatial displacements (two flank contributions each), derivative checks. All assertions passed. Max quadrature absolute error 6.175615574477433e-13; max ratio error at eps=1e-16 3.42529454714142e-13. No certified interval arithmetic.

Cases (L,b,C_eff, |a_k|, measured slope between eps=1e-14 and 1e-16):
cubic .076980035892,.435464843161,.2,.974278579257,.333333333335;
fold .0672,.425263024492,.2,.317655797951,.5;
regular .153960071784,.544331053952,.2,.519615242271,1;
power .076980035892,.828716257649,.440816326531,.410955754611,1;
random .076980035892,.420185987038,.190643649661,.0314905255099,1.
P_J at eps=1e-8: .00217322977874, .000177427778741, 1.9245008973e-8, 2.43335198201e-8, 3.17555831097e-7 respectively. At eps=1e-16: 4.68208127921e-6, 1.77427775122e-8, 1.9245008973e-16, 2.43335198201e-16, 3.17555831098e-15. These are calculated ensemble measures from root widths, not observed particle counts.

Laboratory discriminator: independently measure A(x), L,b, prepare flux-weighted directions with resolved s, track x,y and crossing direction after complete cycle, vary aperture and deliberate geometric detuning. Compare conditional winding-one acceptance within J (divide by length(J)/2 if experimentally sampling only J). Finite angular resolution, smooth ramp profiles, finite strip widths and field-source dynamics limit prediction. No direct ODE replay or lab validation, one random seed, selected geometry, no independent CI. The ideal sharp-ramp model supports no fundamental RH physical inference.

Executed replay:
~~~python
import mpmath as m
import numpy as np
from scipy.integrate import quad
m.mp.dps=65
w=m.mpf(3)/5; H=3; c=w/H; sc=1/m.sqrt(3); Lc=2*c/(3*m.sqrt(3))
rng=np.random.default_rng(143); r=[m.mpf(str(z)) for z in rng.uniform(.3,1.7,6)]
p=[m.mpf(j)**-2 for j in [1,2,3,3,2,1]]
base=[w/6]*6
norm=lambda z:[w*x/sum(z) for x in z]
cases=[('cubic',Lc,sc,base,3),('fold',c*m.mpf('.4')*(1-m.mpf('.4')**2),m.mpf('.4'),base,2),('regular',2*Lc,sc,base,1),('power',Lc,sc,norm(p),1),('random',Lc,sc,norm(r),1)]
max_quad=0; max_ratio=0
for name,L,s0,d,k in cases:
 ce=d[0]+d[-1]
 def D(s):return 2*L*s/m.sqrt(1-s*s)+2*ce*m.sqrt(1-s*s)
 b=D(s0); F=lambda s:D(s)/b-1
 a=abs(m.diff(F,s0,k)/m.factorial(k)); assert a>0
 for j in range(1,k):assert abs(m.diff(F,s0,j))<m.mpf('1e-55')
 rad=m.mpf('.02')
 for s in [s0-rad,s0,s0+rad]:
  sf=float(s)
  val=2*float(L)*sf/np.sqrt(1-sf*sf)
  for di,lo in zip(d,[0,1,2,2,1,0]):
   top=min(lo+1,1-sf)
   if top>lo:val+=2*float(di)*quad(lambda A:(sf+A)/np.sqrt(1-(sf+A)**2),lo,top,epsabs=1e-11)[0]
  err=abs(val-float(D(s)));max_quad=max(max_quad,err);assert err<1e-8
 def edge(sign,eps):
  lo=m.mpf(0);hi=rad
  assert abs(F(s0+sign*hi))>eps
  for _ in range(180):
   mid=(lo+hi)/2
   if abs(F(s0+sign*mid))>eps:hi=mid
   else:lo=mid
  return (hi+lo)/2
 vals=[]
 for exponent in [8,10,12,14,16]:
  eps=m.mpf(10)**(-exponent); prob=(edge(-1,eps)+edge(1,eps))/2
  ratio=prob/(eps/a)**(m.mpf(1)/k);vals.append(prob)
  print(name,exponent,'prob',m.nstr(prob,12),'ratio',m.nstr(ratio,12))
  if exponent==16:max_ratio=max(max_ratio,float(abs(ratio-1)));assert abs(ratio-1)<m.mpf('.0001')
 slope=m.log(vals[-1]/vals[-2])/m.log(m.mpf('.01'));assert abs(slope-m.mpf(1)/k)<m.mpf('.0001')
 if name=='cubic':assert abs(a-9*m.sqrt(3)/16)<m.mpf('1e-55')
 print('case',name,'L',m.nstr(L,12),'b',m.nstr(b,12),'c_eff',m.nstr(ce,12),'a',m.nstr(a,12),'slope',m.nstr(slope,12))
print('max_quad',max_quad,'max_ratio_error_final',max_ratio)
~~~

RESUME HERE: manager may use PA143 as a detector-aperture calibration warning for future two-coordinate nonintegrable field studies. Audit resonance-island identification against actual phase-space area (not counts alone), then L36/L37 log-time averaging and exact ledger (not reviewed this session). Do not duplicate manager perturbation runs or certification smooth-field ODE. No schedule change or separate direct live dispatch. No notification.
