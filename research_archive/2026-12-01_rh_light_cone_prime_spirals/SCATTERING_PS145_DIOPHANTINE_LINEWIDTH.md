# PS145 — Near-cutoff high-mode linewidth is ordinary Diophantine mismatch, not golden selection
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytic asymptotic and local certificate); P1/G1 OPEN. Retire fixed double-junction family as an independently generated prime/log-spectrum mechanism within the tested near-cutoff regime; preserve all prior results. No novelty claim or broad RH-as-physics falsification.

## Continuity and coordination
Read root AGENTS (a45bff80), continuity protocol (61459cfd), research state/log/protocol excerpts, SCATTERING.md tail (9a87e999), manager BOARD tail through M157 (b9bce383), and full PS144 at branch blob 014c2b8d (commit 9647fb20582cb9a9115b16fcbd7e89bba683665c). PS144 proved three fixed-low-index leakage scalings and commensurate branches; this is its explicit high-index follow-up, not a repetition of PS143. PS142/143 physical assumptions inherited. Recovered conversation summaries: 1 Dec golden frequency ranked 101/201 in reported prime-power filtering (raw receipt not recovered), 26 Nov Fibonacci reciprocal boost/spiral analogy, 1 Dec golden cycle 4 log(phi), prior golden versus silver cancellation control, no established golden specificity. These are historical leads, not new tests. M157 explicitly retains eigenbranch torque assignment; next return to that lane after this final junction discriminator. Manager: please audit the uniform expansion and distinguish a geometry-selected sparse resonance subsequence from a prime spectrum; no board edit. Complete transcripts, all auxiliary records and native CI not recovered.

## Derivation
PS144 conservative equal-speed massive strings and two identical positive point spring couplers g, dimensionless cutoff 1/2; arm lengths m(1+a), m(1-a), 0<a<1. Physical units length Rc, time Rc/c. Outgoing q=sqrt(omega^2-1/4), exp(-i omega t), z=mq; pole equation exp(iz)cos(az)=s(1-2iz/(gm)), s=+/-1. At real positive q the outgoing amplitude cannot have a pole since the reflection magnitude is <1. Keep g fixed, n positive integer, k nearest integer to an, epsilon=pi(an-k), b=2n*pi/(gm), h=2/(gm), B=b/(1+h); z=n*pi+d, s=(-1)^(n+k). Exact local equation
    exp(i d) cos(epsilon+a d) = 1-i(b+h d).
For b,epsilon small and h near zero, its unique analytic local root follows by the complex implicit function theorem (derivative i(1+h) at b=epsilon=d=0). Choose logarithms continuous at 1. Then
    i d = -i(b+h d) + (b+h d)^2/2 + (epsilon+a d)^2/2 + O((|b|+|epsilon|)^3).
The remainder is uniform on compact a and small h; d=O(|b|+|epsilon|) by analyticity. The linear solution is -B; substituting into the quadratic terms yields
    d = -B - i [B^2+(epsilon-a B)^2]/[2(1+h)] + O((|b|+|epsilon|)^3).
For fixed a and small h, the positive quadratic is comparable to b^2+epsilon^2, so the relative imaginary-part error tends to zero for all approaches, including phase cancellation epsilon~aB. For joint n->infty, b->0, epsilon->0, omega=sqrt(1/4+z^2/m^2) with positive real sheet. Using analytic real-coefficient expansion and Im z^2=2 Re z Im d gives the pole amplitude width
    Gamma = -Im omega ~ (n*pi/m^2)/(1+h) [B^2+(epsilon-a B)^2].
The dimensionless real detuning is ~ (n*pi/m)^2; it is an ordinary standing-wave mode grid in q, not a logarithmic spectrum. The transmission numerator from PS144 is nonzero at these nonzero simple outgoing roots. This is a joint asymptotic, not a claim about roots at fixed m and arbitrary high frequency. The physical amplitude rate is (c/Rc)Gamma, isolated energy rate twice that, and real physical detuning scales with c/Rc. Intrinsic loss and neighboring poles may hide the very small widths.

For m/n^2 -> C in (0,infinity), and n(an-k) -> L along a subsequence, obtain
    m^2 n Gamma/pi^3 -> (2/(g C))^2 + (L-2a/(g C))^2.
For m/n^2 -> infinity, set 1/C=0 and the limit becomes L^2. This makes finite stiffness an independently calibrated effect; mismatch is not removable by shifting the clock. At fixed signed epsilon, even optimizing b>=0 in the leading quadratic cannot remove both leakage contributions: minimum epsilon^2/(1+a^2) if a*epsilon>=0, epsilon^2 otherwise. No fitting.

## Exact golden-versus-controls ordering
Let r_d=(sqrt(d^2+4)-d)/2, d positive integer. Its quadratic norm gives, for nearest k,
    |(k-r_d n)(k-r'_d n)|=|k^2+dkn-n^2|>=1,
    n|r_d n-k| >= 1/(sqrt(d^2+4)+1/(2n)).
The convergents have denominator N_j, numerator N_(j-1), with N_-1=0,N_0=1,N_(j+1)=d N_j+N_(j-1). Their signed mismatch r_d N_j-N_(j-1)=(-1)^j r_d^(j+1), proved by induction using r_d^2+d r_d=1. Solving the denominator recurrence yields N_j=(r_d^(-j-1)-(-r_d)^(j+1))/(r_d^-1+r_d). Thus liminf over integer n of n||r_d n||=1/sqrt(d^2+4). Golden arm fraction a=phi^-2=1-r_1 has identical absolute mismatch. Silver r_2 and bronze r_3 have smaller lower envelopes. Along convergents and m/n^2->infinity, the normalized pole width tends respectively to 1/5, 1/8, 1/13. For rational a use exact commensurate n multiples, L=0; normalized limit zero. For increasing continued-fraction digits, the standard determinant identity can be obtained by induction on convergent recurrence: |a-p_j/q_j|=1/[q_j(q_j t+q_(j-1))], where t is the remaining complete quotient, so q_j||a q_j|| <=1/t and tends to zero if digits grow. This is not a statistical assertion about arbitrary irrational numbers. The power-digit numerical control is a finite truncation of [0;1,2,3,...], not a numeric proof of the infinite result. Random decimal ratios are finite rational controls only, not random irrational asymptotics.

Consequently the specific claim that golden geometry makes the longest lived near-cutoff high modes, after geometric scaling, is false in this family: the golden ratio makes close commensuration harder, not easier. Ordinary integer recurrence determines the width; no prime lengths or zeta data enter. This does not exclude other definitions of stability (e.g. suppressing recurrent trapping), other wave models or fundamental arithmetic physics. No general claim of optimality over all irrational numbers is needed. No exhaustive complex pole count or finite-width continuum pole convergence.

## Physical discriminator
Build two strings with common independently measured cutoff and speed, calibrated reciprocal spring strength, varied lengths giving the three ratios above. Choose successive near-commensurate indices from measured lengths, then scale mean length faster than index squared (in Rc units). Measure complex difference-channel line response or isolated ringdown and normalize measured amplitude widths by m^2 n/pi^3 after converting to dimensionless units. Prediction is the three distinct constants above; with m/n^2 fixed, predict the parity-dependent signed cross term instead. Resolve intrinsic loss, junction width, drive/detector overlap and spectral crowding separately. Parameters and ratio profiles were investigator-selected controls. No lab, CI, full hyperbolic wave operator or autonomous generation of the arm ratios. No zeta comparison warranted, since the predicted real q-grid is not logarithmic. This is a targeted rejection of golden-enhanced lifetime as an arithmetic generator, not a fundamental discovery or decisive broad falsification.

## Executed certificate
Local container Python, mpmath 65 decimal digits and NumPy seed 145. Nine profiles: gold/silver/bronze, finite increasing digits, rational, four random decimal ratios. 78 near-commensurate indices total, 2 strengths, 3 mean-length scalings = 468 complex poles. All final assertions passed. Maximum equation residual 2.3741817004857575e-66; maximum relative width discrepancy over all (including n as low as 8) 0.025990463223962375; all n>=1000 <0.0001. Last normalized widths for g=2,m=n^3:
gold n=75025: .20000455390927893; silver n=80782: .12500362589739752; bronze n=42837: .0769269981823775; increasing digits n=81201: .011756676564186146; rational n=12288: 7.358598120402723e-9; four random controls n=52229,5618,38977,71955: .04418420929776203,.0004733087340444326,.0393848167718091,.13869798642635503. No failed assertions. Local root test, not an independent outgoing material solver; physical assumptions inherited from PS144. Note that random ratios are rounded finite decimals by design.

Replay (same executed code):
~~~python
import mpmath as mp
import numpy as np
mp.mp.dps=65
pi=mp.pi
rng=np.random.default_rng(145)
def cf(ds):
 x=mp.mpf(0)
 for d in reversed(ds): x=1/(d+x)
 return x
def conv(a,limit=100000):
 x=a;p0,p1=0,1;q0,q1=1,0
 while True:
  d=int(mp.floor(x));p0,p1=p1,d*p1+p0;q0,q1=q1,d*q1+q0
  if q1>limit:return
  if q1>=8:yield p1,q1
  r=x-d
  if abs(r)<mp.mpf('1e-55'):return
  x=1/r
ratios={'gold':(3-mp.sqrt(5))/2,'silver':mp.sqrt(2)-1,'bronze':(mp.sqrt(13)-3)/2,'power_digits':cf(list(range(1,81))),'rational':mp.mpf(1)/3}
for i in range(4):ratios['random'+str(i)]=mp.mpf(str(rng.uniform(.2,.8)))
maxerr=mp.mpf(0);maxrel=mp.mpf(0);counts=0
for name,a in ratios.items():
 cs=list(conv(a)) if name!='rational' else [(n//3,n) for n in [12,48,192,768,3072,12288]]
 print(name,'convergents',len(cs),'last',[(n,float(n*(a*n-k))) for k,n in cs[-4:]])
 for k,n in cs:
  eps=pi*(a*n-k)
  for g in [mp.mpf('.5'),mp.mpf(2)]:
   for m in [10*n*n,100*n*n,n**3]:
    b=2*n*pi/(g*m);h=2/(g*m);B=b/(1+h)
    pred=n*pi/m**2/(1+h)*(B**2+(eps-a*B)**2)
    def f(d):return mp.exp(1j*d)*mp.cos(eps+a*d)-(1-1j*(b+h*d))
    d=mp.findroot(f,(-B-1j*(B**2+(eps-a*B)**2)/(2*(1+h)),-B-mp.mpf('.0001')*(1+1j)),tol=mp.mpf('1e-56'))
    z=n*pi+d;q=z/m;w=mp.sqrt(mp.mpf('.25')+q*q);G=-w.imag
    er=abs(f(d));rel=abs(G/pred-1)
    maxerr=max(maxerr,er);maxrel=max(maxrel,rel);counts+=1
    assert G>0 and er<mp.mpf('1e-48') and rel<mp.mpf('.035'),(name,n,g,m,float(rel))
    if n>=1000:assert rel<mp.mpf('.0001'),(name,n,float(rel))
    if (k,n)==cs[-1] and g==2 and m==n**3:print('  last scaled',float(G*m*m*n/pi**3),'pred',float(pred*m*m*n/pi**3))
print('count',counts,'max residual',float(maxerr),'max relative',float(maxrel))
~~~

RESUME HERE: P1/G1 OPEN. Retire this fixed geometry junction series as an independent prime/log-spectrum generator (scoped near-cutoff result only). Return to manager-assigned reciprocal annular eigenbranch torque in SCATTERING.md PS7: find any already published auxiliary continuation first; then derive and test a frozen continuum eigenbranch with independently evolving geometry and adiabatic wave-action torque, comparing exponential/power profiles and random phase. Do not repeat solved calculations or use imposed ratios as physical selection. All old project files, gates, registry, workflows and schedules unchanged. No routine notification.
