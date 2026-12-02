# Spiral computation — 2026-12-01, first redirected cycle

Executed in JavaScript tool sandbox; independent numerical audit pending. Reproduce with `node spiral_compute.js`. AGENTS.md, BOARD.md (c3a5883fe802b5178b4b022c49185b0b08c1f13a), SPIRAL_INTERACTIONS.md (10545d3a3e4e5332518d8ab3dd07d376ea281efc), OBLIGATIONS.md (0aaf8b0fcc5c9be232ed42750d742e473c32727b) read. Prior 23 Nov scans reported no golden-specific signal; raw receipts not retrieved. Old project untouched. JavaScript used for exact source persistence instead of proposed Python filename.

## Experiment
Use all actual prime powers n in (X,2X], a=Lambda(n)/sqrt(n), u=log(n/X), D=sum a². H=c X/log X, c=1/4,1,4. Triangular Gram normalized intensity at tau=0,H computed by exact finite sum (floating evaluation); all supported pairs positive at these centers. Independently compute at tau=0 via sliding interval width 1/H, splitting at every atomic/continuum edge, exact atomic integration and 3-point Gauss-Legendre for continuum. Center before squaring by subtracting density sqrt(X)exp(u/2). Cross and cont are normalized integrals of atomic*continuum and continuum². Check exact atomic overlap identity and centered expansion with absolute tolerance 1e-8. Centered quadrature is numerical, not certified error. 128 independent phase-scrambled replicates per row using fixed LCG seed 20261201; scramble is a computational control, not an arithmetic assumption. Exact theoretical control mean 1 and variance 1/2 sum b_ij² with b=2 a_i a_j kernel/D, by orthogonality of independent uniform phases. Sample SD measures control variability, not uncertainty in prime arithmetic. Report both. Prime sieve uses true prime powers through 131072.

Separate equal-main-expansion control: S=psi, lambda=4,phi^4,8. Evaluate v=(W(log(lambda*x))-sqrt(lambda)W(log x))/sqrt(1+lambda), W(log x)=(psi(x)-x)/sqrt(x), at 2048 equally spaced log x in [log1024,log16384]. This equals (psi(lambda*x)-lambda psi(x))/sqrt(lambda*x*(1+lambda)). Report RMS and RMS adjacent increments (divide by logStep for finite-difference rate, not classical derivative at jumps). Main term cancels for every lambda. Not a zero-mode fit or equal-radius synthetic spiral; controls have different log lags, so no significance test for golden specificity.

## Executed receipt
```json
{
  "rows": [
    {
      "X": 1024,
      "c": 0.25,
      "n": 142,
      "pairs": 732,
      "raw0": 5.830117285055145,
      "rawH": 5.411708875197607,
      "centered": 0.395453578914992,
      "scrMean": 0.9978404628989674,
      "scrSD": 0.1516068465797447,
      "exactScrSD": 0.14848420388255715,
      "cross": 5.468252588723595,
      "cont": 5.501841471307013
    },
    {
      "X": 1024,
      "c": 1,
      "n": 142,
      "pairs": 163,
      "raw0": 1.9211521440966053,
      "rawH": 1.8157091554421068,
      "centered": 0.5468082780256535,
      "scrMean": 0.9973375283998427,
      "scrSD": 0.059328411571980225,
      "exactScrSD": 0.06029797107675972,
      "cross": 1.3819708272061644,
      "cont": 1.3895977883413821
    },
    {
      "X": 1024,
      "c": 4,
      "n": 142,
      "pairs": 23,
      "raw0": 1.07210772919211,
      "rawH": 1.0548340785753658,
      "centered": 0.729089276807141,
      "scrMean": 1.0012643835446204,
      "scrSD": 0.011714609774972502,
      "exactScrSD": 0.011567084093794307,
      "cross": 0.345651207063493,
      "cont": 0.3482839617420332
    },
    {
      "X": 4096,
      "c": 0.25,
      "n": 474,
      "pairs": 2551,
      "raw0": 5.968683353008512,
      "rawH": 5.529719988645866,
      "centered": 0.4630676569271491,
      "scrMean": 1.0053605497603393,
      "scrSD": 0.0807113959795282,
      "exactScrSD": 0.08181189607698264,
      "cross": 5.542556403740473,
      "cont": 5.579497111399532
    },
    {
      "X": 4096,
      "c": 1,
      "n": 474,
      "pairs": 550,
      "raw0": 1.9556231488478113,
      "rawH": 1.851038876527304,
      "centered": 0.5754598112874141,
      "scrMean": 0.9991229568645783,
      "scrSD": 0.03199480381279249,
      "exactScrSD": 0.033921481569149335,
      "cross": 1.3896510012624175,
      "cont": 1.399138664964424
    },
    {
      "X": 4096,
      "c": 4,
      "n": 474,
      "pairs": 79,
      "raw0": 1.0915682535407152,
      "rawH": 1.0729919777440833,
      "centered": 0.7462305805987315,
      "scrMean": 1.000624841928432,
      "scrSD": 0.007365041416218373,
      "exactScrSD": 0.008014996895771086,
      "cross": 0.3476944738551582,
      "cont": 0.35005127476838693
    },
    {
      "X": 16384,
      "c": 0.25,
      "n": 1629,
      "pairs": 8837,
      "raw0": 6.028038127307992,
      "rawH": 5.586505571362511,
      "centered": 0.45959017795513474,
      "scrMean": 0.9962346813138835,
      "scrSD": 0.04270551103059629,
      "exactScrSD": 0.04441240465619854,
      "cross": 5.583578239422834,
      "cont": 5.598708529492877
    },
    {
      "X": 16384,
      "c": 1,
      "n": 1629,
      "pairs": 1918,
      "raw0": 1.9974671638881034,
      "rawH": 1.8951688717474848,
      "centered": 0.6054668583279704,
      "scrMean": 0.9998396934273338,
      "scrSD": 0.018710582920064247,
      "exactScrSD": 0.018918845326174556,
      "cross": 1.3964611394053095,
      "cont": 1.4009219732505562
    },
    {
      "X": 16384,
      "c": 4,
      "n": 1629,
      "pairs": 290,
      "raw0": 1.1155005405503926,
      "rawH": 1.0957896372957603,
      "centered": 0.7675327451842118,
      "scrMean": 1.0003242730002797,
      "scrSD": 0.005750119238595124,
      "exactScrSD": 0.005302736402113809,
      "cross": 0.3491380492141942,
      "cont": 0.35030830306202193
    },
    {
      "X": 65536,
      "c": 0.25,
      "n": 5735,
      "pairs": 31430,
      "raw0": 6.124926958228454,
      "rawH": 5.68165696924809,
      "centered": 0.5216318370990756,
      "scrMean": 1.0009519804438598,
      "scrSD": 0.025092529195956427,
      "exactScrSD": 0.023940724592385443,
      "cross": 5.597191698913508,
      "cont": 5.591088276698375
    },
    {
      "X": 65536,
      "c": 1,
      "n": 5735,
      "pairs": 7034,
      "raw0": 2.0496817531866425,
      "rawH": 1.9435425055091253,
      "centered": 0.6482878480276054,
      "scrMean": 0.9992363196886523,
      "scrSD": 0.009838615410182263,
      "exactScrSD": 0.010376975876430751,
      "cross": 1.3997604448616119,
      "cont": 1.3981269845636723
    },
    {
      "X": 65536,
      "c": 4,
      "n": 5735,
      "pairs": 1033,
      "raw0": 1.1285437164909933,
      "rawH": 1.1094568129907179,
      "centered": 0.7781050607516249,
      "scrMean": 0.9996657019027421,
      "scrSD": 0.0033481761431056758,
      "exactScrSD": 0.003153165218321412,
      "cross": 0.3499962923385395,
      "cont": 0.3495539289384966
    }
  ],
  "dilation": [
    {
      "lambda": 4,
      "rms": 0.2247642558649625,
      "deltaRMS": 0.0856880227190546,
      "baseRMS": 0.2233051334392057,
      "logStep": 0.0013544644466242214
    },
    {
      "lambda": 6.854101966249686,
      "rms": 0.24094611938143543,
      "deltaRMS": 0.08497775206637227,
      "baseRMS": 0.2233051334392057,
      "logStep": 0.0013544644466242214
    },
    {
      "lambda": 8,
      "rms": 0.22462680704062485,
      "deltaRMS": 0.08601317996050109,
      "baseRMS": 0.2233051334392057,
      "logStep": 0.0013544644466242214
    }
  ],
  "maxerr": 7.909228827429615e-13,
  "seed": 20261201,
  "replicates": 128
}
```

## Scope and next step
Finite numerical evidence only. Raw intensity includes coherent positive mean and is not a signed RH diagnostic. Centering removes that mean in the measured cases; it does not establish any cutoff-uniform estimate. Randomized control omits deterministic arithmetic and is not a model of RH. No physical identification, no fitted constants, no claim of proof. RESUME HERE: derive and test the centered local residual at nonzero tau using complex interval sums and a second independent quadrature resolution; compare scaling across larger dyadic cutoffs before attempting a bound. No edits to peers or protected workflows.

## Cycle 2 — 2026-12-01: all-harmonic finite reduction and signed joint-sector experiment

Preflight: AGENTS.md and BOARD M2 (809fdef2bc5a986ea7bffa681c156f68173a9b8a), owned first-cycle note/script (commit 216fad56d490f0be7387b25fb78a7623c002309d), AUDIT A2b/c (9c2f3265e4ea52f10527e51c93a0b10ebc7dbe19), CONE_ENERGY C2, OBLIGATIONS v2/I2 inspected. M2 is independently accepted; I2 remains a candidate lower bound and is not used. Historical raw conversation receipts not recovered. No changes to previous project or other lanes.

### SC2a: exact finite evaluation of the complete resolved Bessel sector (not a truncation)

Use M2's S(x)=sum_(1<=m<=x) k(m/x), k(u)=4u acos(u)-2 sqrt(1-u²), and c_b(y)=sum_(l<=y/b) mu(bl)/l². Let L_D(y) be the full M2 rational Bessel sum with b<=D<=floor(y), all positive a coprime to b, without the constant term. Insert the finite identity 1_(gcd(a,b)=1)=sum_(r|gcd(a,b))mu(r). The absolute a convergence from M2 permits this finite divisor expansion. Substituting a=rj, each sum over j equals (S(ry/b)-1)/(br), by M2, including integer x. Therefore exactly

L_D(y)=sum_(b<=D) c_b(y)/b sum_(r|b) mu(r)/r [S(ry/b)-1]
      =sum_(q<=D) [S(y/q)-1]/q sum_(r<=D/q) mu(r)c_(qr)(y)/r².

This gives the actual low sector with no Bessel truncation error, by finite circular-kernel sums. The full D=floor(y) case reduces its coefficient of [S(y/q)-1] to mu(q)/q: expand c, group m=rl, and use sum_(r|m)mu(r)=1_(m=1). This recovers the exact echo h(log y)=C(y)+L_floor(y)(y), with C(y)=sum_(d<=y)mu(d)/d. This finite evaluation is a computational delta to M2, not a novel literature claim or a bound for the total echo. Independent review pending.

### SC2b: executed numerical experiment

Actual arithmetic mu and totient via prime sieve through 131072. Local Python/NumPy/SciPy with OPENBLAS_NUM_THREADS=1, exit 0, no CI/native replay. Direct h, exact-form finite L_D (floating evaluation), and independently truncated Bessel series compared. Ten full-group tests (five integer plus five offset endpoints) maximum echo difference 4.340278136893971e-15, max coefficient difference 5.551115123125783e-16; fail-on-error tolerances 1e-9 and 1e-13.

Bessel comparison rows y, D, finite L_D, absolute errors at numerator truncation J=32768 and 131072:
```
64 4 -0.03108579145043678 0.00014085499557932313 7.043768577184514e-05
64.375 4 0.006790103542867357 3.916752907250076e-08 9.674521827748861e-09
256 6 -0.022572749765609204 6.952329775295613e-05 3.4766542917948756e-05
256.375 6 -0.006751005762638577 1.694486614824825e-08 4.298582086635638e-09
1024 10 -0.00687773917058824 3.53015738995717e-05 1.7652859665024875e-05
1024.375 10 0.002656397153797617 6.522616544536036e-09 1.5516138178982286e-09
```
Integer endpoints show slower convergence. These are numerical differences, not certified Bessel error bounds. The finite reduction bypasses the infinite sum.

For six dyadic-scale windows [Y,2Y], D=floor(Y^(1/3)), use two independent stratified samples of 128 log-uniform radii each (seed 20261201). Define high Q=h-L_D-C, joint R=C+Q=h-L_D. For each replicate average squared values over its 128 radii (uniform in T), multiply by Y. Report mean across two replicates and absolute replicate difference. Corr is the uncentered normalized inner product <C,Q>/(||C||||Q||), not Pearson correlation. Ratio is ||R||²/(||C||²+||Q||²), the latter denominator exactly the expected energy under an independent symmetric relative sign (0/pi phase) control; no probabilistic assumption on arithmetic, no simulated sign-flip trials needed for that expectation. Actual Q is inferred by subtracting the exact low and constant sectors from direct h, not an independent high-harmonic sum. Columns: Y,D, mean [Y E(h²),Y E(L²),Y E(C²),Y E(Q²),Y E(R²),corr,ratio], replicate abs differences in same order.
```
64 4 [0.0808898672509531,0.03499905821657533,0.02255222548812931,0.11004391531005764,0.0477326495091077,-0.8517729744756267,0.3599659342310716] [0.007471703977819336,0.00439954283262451,0.0002887535938347098,0.0017606606345277193,0.001399158472050667,0.005740539093293862,0.0049883741768809164]
256 6 [0.10485584046854213,0.04903796836909903,0.01667069139881697,0.09640513938174303,0.04692754037320644,-0.8247797883825567,0.4152503199977878] [0.00017036422427381404,0.0008299941084171439,0.0013121329215662683,0.003730724166364441,0.00034866924042981084,0.018825108621584707,0.02160247015683303]
1024 10 [0.1222304610430372,0.0533907611204666,0.019692127208846208,0.13975479120617762,0.0798680049602748,-0.7585784381774481,0.5007552836803817] [0.02423665363420345,0.01109072623491722,0.0004962159803288853,0.005018067097564111,0.0056660948624990964,0.014969304314640497,0.021334711622792824]
4096 16 [0.12505560615849187,0.0540487358944153,0.014589624268599657,0.10479531221107108,0.0655276788240684,-0.688640215240315,0.5489173195537078] [0.002654476004652101,0.009184594230100346,0.0005105118953090057,0.002232025845201255,0.000673029388167129,0.00708134293317586,0.0069723794447918985]
16384 25 [0.13539258389333575,0.06640847769610839,0.025358843814312707,0.1500065786350709,0.07966119485211935,-0.7757248509153083,0.4543451637897833] [0.0284140613269927,0.0027228428793610315,0.0008225473265027691,0.002247927078840972,0.002085835234160671,0.023408135637803418,0.019849354463098934]
65536 40 [0.12042067476638502,0.054786919032487336,0.018131741644816575,0.12555646495812955,0.07865756013633407,-0.6816377913473923,0.5472026011454293] [8.959332759193861e-05,0.006082767269455648,0.0006190866077504902,0.020883162981594622,0.011967804949724464,0.041884943793044194,0.006119149712661809]
```
The normalized inner product is negative in every window; joint energy is 36–55% of the sign-control expectation. Thus dropping the cross term loses measured cancellation. But finite data do not bound the coherent joint remainder at arbitrarily large Y. Replicate differences are a numerical sampling diagnostic, not rigorous confidence intervals; no asymptotic fit. The prior golden/non-golden experiment remains separate; no golden claim in this circular-kernel calculation.

### Exact executed code (copy fenced block to rh_spiral_m2.py; run OPENBLAS_NUM_THREADS=1 python rh_spiral_m2.py)
```python
import numpy as np
from scipy.special import j0,j1
from math import gcd, isqrt
N=131072
mu=np.ones(N+1,dtype=np.int64); mu[0]=0
phi=np.arange(N+1,dtype=np.int64)
for p in range(2,N+1):
    if phi[p]==p:
        phi[p::p]-=phi[p::p]//p
        mu[p::p]*=-1
        if p*p<=N: mu[p*p::p*p]=0
M=np.zeros(N+1); M[1:]=np.cumsum(mu[1:]/np.arange(1,N+1))
n=np.arange(1,N+1,dtype=float); a=phi[1:]/n

def k(u):
    return 4*u*np.arccos(u)-2*np.sqrt(np.maximum(0,1-u*u))
def S(x):
    return np.sum(k(n[:int(x)]/x))
def echo(y):
    return np.dot(a[:int(y)],k(n[:int(y)]/y))
def coeff(y,D):
    m=int(y)
    return np.array([np.dot(mu[b:m+1:b],1/n[:m//b]**2) for b in range(1,D+1)])
def low(y,D):
    c=coeff(y,D)
    # Mobius inclusion-exclusion, exactly summing all Bessel harmonics
    v=np.array([S(y/q)-1 for q in range(1,D+1)])
    z=np.zeros(D)
    for r in range(1,D+1):
        if mu[r]:
            q=np.arange(1,D//r+1)
            z[q-1]+=mu[r]*c[q*r-1]/(q*r*r)
    return np.dot(z,v),z

def wave(y,D,J):
    aa=np.arange(1,J+1,dtype=np.int64); c=coeff(y,D); total=0.
    for b in range(1,D+1):
        if not c[b-1]: continue
        v=aa[np.gcd(aa,b)==1].astype(float); z=2*np.pi*v*y/b
        total+=c[b-1]*np.sum(j1(z)/(v*b)-(1-j0(z))/(np.pi*y*v*v))
    return total

def main():
    err=0.; ce=0.
    for y in [8,8.375,17,17.375,64,64.375,128,128.375,256,256.375]:
        m=int(y); l,z=low(y,m)
        err=max(err,abs(echo(y)-M[m]-l)); ce=max(ce,np.max(np.abs(z-mu[1:m+1]/n[:m])))
    assert err<1e-9 and ce<1e-13
    print('full-group echo error, coefficient error',err,ce)
    for y in [64,64.375,256,256.375,1024,1024.375]:
        D=int(y**(1/3)+1e-12); l,_=low(y,D)
        e1=abs(wave(y,D,32768)-l);e2=abs(wave(y,D,131072)-l)
        assert max(e1,e2)<0.005
        print('wave',y,D,l,e1,e2)
    rng=np.random.default_rng(20261201)
    for Y in [64,256,1024,4096,16384,65536]:
        D=int(Y**(1/3)+1e-12); P=128
        reps=[]
        for _ in range(2):
            ys=Y*np.exp(np.log(2)*(np.arange(P)+rng.random(P))/P)
            rows=[]
            for y in ys:
                h=echo(y); l,_=low(y,D); c=M[int(y)]; high=h-l-c; joint=h-l
                rows.append([h,l,c,high,joint])
            r=np.array(rows); e=np.mean(r*r,axis=0); reps.append(np.r_[Y*e, np.mean(r[:,2]*r[:,3])/np.sqrt(e[2]*e[3]),e[4]/(e[2]+e[3])])
        rr=np.array(reps)
        print('window',Y,D,'mean',np.mean(rr,axis=0).tolist(),'rep_diff',np.abs(rr[0]-rr[1]).tolist())
if __name__=='__main__':main()
```

RESUME HERE: use SC2a to test the actual joint remainder at D=floor(sqrt(Y)) and the C2 mesoscopic averaging receiver on matched log-uniform sampling, measuring whether the mean level or local fluctuations dominate. G1 remains open; preserve cross term, no standalone Mertens route, no physical identification or RH claim.


## SC3 — 2026-12-01: mesoscopic versus macroscopic coherent level, extended to Y=2^20

Preflight: root AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity protocol, BOARD M3 c55a1461494105c544e0d5850dfa3a6c0ef0eae2, CONE_ENERGY C3 fb05b4e2bf1a708e63acf1ed274fb46477503c39, own SC2 212473e87b13ef8ddd4c8c639e1398794c6f1c8b and previous commit 7513e3cac7e188cbac606c87aa7fa3adb3fc7e1a read. C3 already does small-scale exact weighted cells and Gram bands, so extend to much larger scales with an aggregated sieve, quantify coherent level at multiple resolutions and independent relative-sign control. Prior full conversation receipts not recovered beyond board/current history. No edits to peers, old archive or workflows. G1 OPEN.

### Exact computational reduction (no fitted parameters)

Use the original divisor split C2 (NOT reduced-denominator SC2 sector). Let a(n)=totient(n)/n, M_D=sum_(d<=D)mu(d)/d, and c_D(n)=a(n)-sum_(d|n,d<=D)mu(d)/d. Regroup the finite sum by n=dm:

R_D(y)=M_D+sum_(n<=y)c_D(n) k(n/y).
B_D(y)=-M_D/y+(1/y)sum_(n<=y)c_D(n) w(n/y), where w(u)=2(sqrt(1-u²)-u acos u), k=-(u w)'.

Thus B_D'(y)=R_D(y)/y² and the exact weighted mean on [x,z] equals [B_D(z)-B_D(x)]/(1/x-1/z). No activation boundary term because w(1)=0. This is C3.1 aggregated before evaluation, avoiding an explicit cell-by-divisor matrix and repeated divisor sums. The sieve to N takes O(N sum_(d<=D)1/d) additions after computing mu and totient; a primitive evaluation at y uses O(floor(y)) operations and O(N) stored arrays. No general proof-search complexity claim.

Measure with probability dnu=2Y dy/y² on [Y,2Y], D=floor(sqrt Y), J=ceil(Y/sqrt D). Exact weighted mean of R_D and all 16 equal-radius macrocell means from endpoints. For macrocell probabilities p_i and means m_i, the exact deterministic mean is sum p_i m_i; the expected squared mean under independent symmetric signs applied to the 16 actual cell values is sum (p_i m_i)^2. This is a 0/pi phase control of the macroscopic receiver, not a random model for arithmetic. Compare mesoscopic projection with direct R_D and full h at matched stratified samples. All energies multiplied by Y. Coarse cell energy and scalar are finite exact formulas evaluated in float64, not certified error intervals. Mesoscopic and point energies are sampled with two independent 64-point stratified replicates uniform in nu; report replicate discrepancies, not confidence intervals.

### Actual executed output (local Python NumPy/SciPy; OPENBLAS_NUM_THREADS=1, exit 0, no CI)

Sieve through 2,097,152. Fourteen independent direct divisor vs aggregated receiver checks (two per scale) at abs tolerance 2e-8; two independently integrated weighted cell means at tolerance 1e-8; seven mean recombination checks at tolerance 1e-10. All passed. Rows:
Y D J | Y*global mean² | Y*16-cell coarse energy | Y*sign-control expected mean² | replicate mean [full echo energy, joint point energy, mesoscopic projection energy, fluctuation error] | abs replicate differences in same order.

```
256 16 64 0.00119342425141 0.0224359551861 0.00180226208749 [0.08361635724508085, 0.03733001968586301, 0.03780226110097287, 0.002831799268053315] [0.010624053492726299, 0.0007686952537058131, 0.004503890516168237, 0.001086698322932963]
1024 32 182 2.84862151542e-06 0.0244229604461 0.00166344156192 [0.13766812954841606, 0.06328658236590193, 0.062602720307869, 0.0022008538838901902] [0.06819011811442463, 0.0018257572935782215, 0.004509955003822452, 1.3331044277750843e-06]
4096 64 512 0.000610518018804 0.0143699768331 0.0010612393832 [0.09916618292898641, 0.043058864097810914, 0.044694955165559755, 0.001134486866145739] [0.028004590224458642, 0.003048721194695486, 0.002981685463571186, 0.0003855854944107628]
16384 128 1449 1.98181416512e-05 0.0163041488503 0.00103087195059 [0.11261886921749226, 0.06236399242831632, 0.062368142426111606, 0.0005811366399508598] [0.06441942200502927, 0.0016167267659388182, 0.002124043645334389, 0.000393913016169104]
65536 256 4096 0.000609398904166 0.0142864099962 0.00111354018356 [0.183064104904818, 0.07071460966766079, 0.07035476439651228, 0.00028032066812820426] [0.048622218003140066, 0.010318987132659885, 0.010849571316117052, 5.2749189973593706e-05]
262144 512 11586 0.000622605950396 0.0388028578409 0.00306676099596 [0.2299963837600153, 0.10685989398448355, 0.10583185283367624, 0.0002003576035325188] [0.0021667130621380593, 0.05786539813691108, 0.056600627329583444, 4.962828186388601e-05]
1048576 1024 32768 0.000897961186269 0.0335186052489 0.00295482430989 [0.17784339674548533, 0.10611680598826076, 0.10716047599337751, 9.757825142882458e-05] [0.06443342887660167, 0.007059721393757656, 0.005927622751460554, 6.417616887424823e-05]
```

Interpretation: smoothing does not remove the joint level; at largest scale the measured fluctuation error is about 0.092% of sampled joint energy. The exact (up to float) 16-cell projection retains approximately 31% of sampled mesoscopic energy, while the global scalar is only about 0.84%. The deterministic global mean² is below the macrocell sign-control expectation at every measured scale (largest ratio 0.304). This does NOT pay the scalar uniformly, nor exclude slowly varying off-line modes; the finite coherent macrostructure remains even after cancellation across the full window. No extrapolation, no claim of a unique golden mechanism; golden controls in SC1 remain separate. This experiment is on the rational-wave echo, not another prime-phase/golden fit. The estimated energy at Y=262144 has large replicate discrepancy and must not be interpreted as a trend.

### Executed code (copy to spiral_coherent_levels.py, run OPENBLAS_NUM_THREADS=1 python spiral_coherent_levels.py)

```python
import numpy as np
from math import isqrt, ceil
from scipy.integrate import quad

# Exact weighted cell integrals, evaluated in float64. No fitted constants.
YS=[256,1024,4096,16384,65536,262144,1048576]
N=2*max(YS)
mu=np.ones(N+1,dtype=np.int8); mu[0]=0
phi=np.arange(N+1,dtype=np.int64)
for p in range(2,N+1):
    if phi[p]==p:
        phi[p::p]-=phi[p::p]//p; mu[p::p]*=-1
        if p*p<=N: mu[p*p::p*p]=0
n=np.arange(1,N+1,dtype=float)
a=phi[1:]/n

def k(u):return 4*u*np.arccos(u)-2*np.sqrt(np.maximum(0,1-u*u))
def w(u):return 2*(np.sqrt(np.maximum(0,1-u*u))-u*np.arccos(u))
def eval_at(v,coef,kernel):
    m=int(v); return np.dot(coef[:m],kernel(n[:m]/v))
def direct(v,D):
    return sum(float(mu[d])/d*(k(n[:int(v/d)]*d/v).sum()-1) for d in range(1,D+1) if mu[d])

def main():
    rng=np.random.default_rng(20261201)
    print('Y D J | Y mean^2 (exact) | Y energy 16 coarse cells (exact) | Y randomized-sign mean^2 (16 cells) | mean of replicate [Y full level energy,Y joint point energy,Y mesoscopic energy,Y fluctuation error] | absolute replicate diff')
    for Y in YS:
        D=isqrt(Y); J=ceil(Y/np.sqrt(D)); Nloc=2*Y
        low=np.zeros(Nloc+1)
        for d in range(1,D+1): low[d::d]+=float(mu[d])/d
        M=np.sum(mu[1:D+1]/n[:D]); c=a[:Nloc]-low[1:]
        def R(v):return M+eval_at(v,c,k)
        def H(v):return eval_at(v,a,k)
        def B(v):return (M+0.0)*(-1/v)+eval_at(v,c,w)/v
        def cell(x,y):return (B(y)-B(x))/(1/x-1/y)
        for v in [Y+.125,1.73*Y]:
            assert abs(R(v)-(H(v)-direct(v,D)))<2e-8
        # Weighted primitive is independently checked at modest scale with activation points.
        if Y==256:
            for x,y in [(256.125,260.25),(381.75,386.5)]:
                q=quad(lambda v:R(v)/v**2,x,y,points=np.arange(ceil(x),int(y)+1),epsabs=1e-13)[0]/(1/x-1/y)
                assert abs(q-cell(x,y))<1e-8
        v=np.linspace(Y,2*Y,17); wt=2*Y*(1/v[:-1]-1/v[1:]); vals=np.array([cell(x,y) for x,y in zip(v[:-1],v[1:])]); mean=cell(Y,2*Y)
        assert abs(wt@vals-mean)<1e-10
        coarse=Y*(wt@(vals**2)); sign=Y*np.sum((wt*vals)**2)
        # nu=2Y dy/y^2. Sample uniformly in its CDF, using stratified samples.
        reps=[]
        for _ in range(2):
            u=(np.arange(64)+rng.random(64))/64; ys=Y/(1-u/2)
            row=[]
            for y in ys:
                j=min(J-1,int((y-Y)*J/Y)); x=Y+j*Y/J; z=Y+(j+1)*Y/J
                h=H(y); r=R(y); m=cell(x,z); row.append([h*h,r*r,m*m,(r-m)**2])
            reps.append(Y*np.mean(row,axis=0))
        print(Y,D,J,format(Y*mean**2,'.12g'),format(coarse,'.12g'),format(sign,'.12g'),np.mean(reps,axis=0).tolist(),np.abs(np.subtract(*reps)).tolist(),flush=True)
if __name__=='__main__':main()
```

RESUME HERE: use the same exact primitive to inspect dyadic scale correlations of the signed scalar Q(2Y)-2Q(Y) (C3.4) and contrast with phase-scrambled dyadic sequence, including exact finite telescoping, rather than repeating local shift or Gram experiments. G1 remains OPEN; none of SC3's finite measurements proves the needed all-scale estimate.


## SC4 — 2026-12-01: full echo dilation correlations and exact nonzero-gain identity

Preflight: AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity protocol 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M4 21330a0797eaa60a80e82b2f2c7fee6f99485819 (explicitly permits dyadic continuation), CONE_ENERGY C1/C3/C4 56437d7b52c4df9be6f2c6df3cda4321a658d347 and own SC3 eb56e13aaad3a4f0803d62abdf8bf4b3f602c4b2 read. Earlier discussions are represented in board and current conversation; no newly recovered raw historic receipts. This is the actual full totient echo, not its truncated divisor split, nor the different M4 smooth receiver. No change to peer or old files.

### Exact scale identity and obstruction
Use C1's w(u)=2(sqrt(1-u²)-u acos u), k=-(uw)', both zero for u>=1. Let Q(y)=sum_(n<=y) totient(n)/n w(n/y)-3y/(2pi). For any r>1 and y>=1, the full weighted cell mean is
 m_r(y) = [r y/(r-1)] int_y^(ry) h(log v) dv/v² = [Q(ry)-r Q(y)]/(r-1).
This follows by differentiating Q(y)/y; the continuum term cancels exactly. No quadrature is required to compute m_r. Generalizes C3.4 from r=2. Let y_j=y_0 r^j, A_j=sqrt(y_j) Q(y_j), B_j=sqrt(y_j) m_r(y_j). Then
 (r-1) B_j=r^(-1/2) A_(j+1)-r A_j.
The exact finite inverse is
 Q(y_0)=r^(-J) Q(y_J)-(r-1)sum_(j=0)^(J-1) r^(-j-1) m_r(y_j).
Retain the boundary term (bounded via C1). No new equivalence claim.

New exact finite energy decomposition (expand squares, collect the telescoping endpoint):
 (r-1)² sum_(j=0)^(J-1) B_j² =
 (r-r^(-1/2))² sum_(j=0)^(J-1) A_j²
 +sqrt(r) sum_(j=0)^(J-1) (A_(j+1)-A_j)²
 +(r^(-1)-sqrt(r))(A_J²-A_0²).
Thus even perfect adjacent coherence cannot eliminate nonzero bulk amplitude; the symbol r^(-1/2)e^(i theta)-r has minimum modulus r-r^(-1/2)>0 at every real frequency. On bi-infinite l² this also gives the lower gain by the reverse triangle inequality; on finite records the endpoint term is indispensable. For independent signs applied to A_j, the exact conditional expected squared output is [r² sum A_j²+r^(-1) sum A_(j+1)²]/(r-1)². Positive adjacent correlation reduces energy versus sign controls but does not pay the bulk. This isolates a limitation of treating cross-scale coherence as the proof mechanism; no bound on arithmetic A_j is proved. Sampling a few chains cannot establish uniform control or exclude zero modes.

### Executed comparison
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. Sieve to 2^21. Four offsets (0,1/4,1/2,3/4) for each r on the common nominal radius range 256 to 2^21; lengths differ with r. No fitted parameters. Phase control = independent 0/pi signs at the actual sample magnitudes, 8192 seeded realizations per r (not a probability model for primes, not a formal significance test). Lag cosine is uncentered; slow trends can contribute. Float64 results and longdouble crosschecks at first, middle and final node of each chain; not rigorous error intervals. The initial quadrature with default limit 50 failed due to subdivision exhaustion; repeated with limit 2000, three activation-aware quadratures passed tolerance 2e-9. 48 finite-chain identity checks passed (three per chain). No CI.
Actual output:
```
quadrature 3/3
dyadic pairs 49 lag_cos 0.26180819508047953 RMS_A_left 0.014622669492899695 RMS_B 0.028240452609068732 energy/control 0.8585155650807835 sign_percentile 0.0699462890625 MC_mean/analytic 0.999292750078398 max_wide_diff 1.683866136335116e-06 max_telescope_error 0.0 checks 12
golden pairs 71 lag_cos 0.7774414997648157 RMS_A_left 0.014893686301319856 RMS_B 0.028043991270055513 energy/control 0.4370040354807598 sign_percentile 0.0 MC_mean/analytic 0.9982361125784787 max_wide_diff 3.3731247242787393e-06 max_telescope_error 4.336808689942018e-19 checks 12
non-golden exp(.5) pairs 69 lag_cos 0.7787152188959295 RMS_A_left 0.014745717416859967 RMS_B 0.027157319710157557 energy/control 0.4476397535337596 sign_percentile 0.0 MC_mean/analytic 0.9997743883537038 max_wide_diff 5.961944712513587e-06 max_telescope_error 4.336808689942018e-19 checks 12
non-golden 1.5 pairs 85 lag_cos 0.8066944446218004 RMS_A_left 0.014776723254007185 RMS_B 0.030023800638813544 energy/control 0.3740155063200147 sign_percentile 0.0 MC_mean/analytic 1.0016406905403463 max_wide_diff 2.2531608698805883e-06 max_telescope_error 8.673617379884035e-19 checks 12
```
The golden r=1.618... has similar normalized cancellation to its nearby non-golden control exp(.5)=1.6487...; r=1.5 has stronger relative cancellation, and exp(.5) smaller actual output RMS than the golden ratio. This does not establish unique golden behavior. Output energy remains nonzero. Zero counts below observed in the simulations mean 0/8192, not a probability of zero. No asymptotic or physical claim.

### Executed code (save as spiral_sc4.py)
```python
import numpy as np
from scipy.integrate import quad
from math import sqrt, exp, pi, log
N=2**21
phi=np.arange(N+1,dtype=np.int64)
for p in range(2,N+1):
    if phi[p]==p: phi[p::p]-=phi[p::p]//p
n=np.arange(1,N+1,dtype=np.float64); a=phi[1:]/n
c=3/(2*pi)
def q(y,wide=False):
    m=int(y)
    if wide:
        z=np.longdouble(y); u=n[:m].astype(np.longdouble)/z
        w=2*(np.sqrt((1-u)*(1+u))-u*np.arccos(u))
        return float(np.sum(phi[1:m+1].astype(np.longdouble)/n[:m]*w,dtype=np.longdouble)-3*z/(2*np.arccos(np.longdouble(-1))))
    u=n[:m]/y
    return float(np.dot(a[:m],2*(np.sqrt((1-u)*(1+u))-u*np.arccos(u)))-c*y)
def h(y):
    u=n[:int(y)]/y
    return float(np.dot(a[:len(u)],4*u*np.arccos(u)-2*np.sqrt((1-u)*(1+u))))
for x,r in [(32.25,2),(45.125,(1+sqrt(5))/2),(62.5,exp(.5))]:
    y=r*x
    direct=quad(lambda z:h(z)/z**2,x,y,points=np.arange(int(x)+1,int(y)+1),epsabs=1e-12,limit=2000)[0]*r*x/(r-1)
    formula=(q(y)-r*q(x))/(r-1)
    assert abs(direct-formula)<2e-9,(direct,formula)
print('quadrature 3/3')
rng=np.random.default_rng(20261201)
for label,r in [('dyadic',2.),('golden',(1+sqrt(5))/2),('non-golden exp(.5)',exp(.5)),('non-golden 1.5',1.5)]:
    P=0.; L=0.; R=0.; S=0.; obs=0.; expected=0.; endpoints=0.; checks=0; diffs=[]; maxinv=0.; pairs=0; runs=[]
    for offset in np.arange(4)/4:
        y=256*r**(offset+np.arange(100)); y=y[y<=N]
        qs=np.array([q(t) for t in y]); A=np.sqrt(y)*qs
        # verify cancellation-sensitive endpoints with wider arithmetic
        for j in [0,len(y)//2,len(y)-1]:
            diffs.append(abs(A[j]-sqrt(y[j])*q(y[j],True)))
        l=A[:-1]; rr=A[1:]; B=(rr/sqrt(r)-r*l)/(r-1)
        assert np.max(np.abs(B-np.sqrt(y[:-1])*(qs[1:]-r*qs[:-1])/(r-1)))<2e-9
        # finite inverse telescope, includes the terminal value
        reconstructed=qs[-1]/r**(len(qs)-1)-(r-1)*np.dot(B/np.sqrt(y[:-1]),r**(-1.-np.arange(len(B))))
        maxinv=max(maxinv,abs(reconstructed-qs[0])); assert abs(reconstructed-qs[0])<1e-12
        lhs=np.sum(((r-1)*B)**2)
        rhs=(r-r**(-.5))**2*np.dot(l,l)+sqrt(r)*np.sum((rr-l)**2)+(1/r-sqrt(r))*(A[-1]**2-A[0]**2)
        assert abs(lhs-rhs)<1e-12*max(1,lhs)
        checks+=3; P+=l@rr; L+=l@l; R+=rr@rr; pairs+=len(B)
        obs+=B@B; expected+=(r*r*(l@l)+(rr@rr)/r)/(r-1)**2
        runs.append(A)
    sims=np.zeros(8192)
    for A in runs:
        sign=rng.choice([-1.,1.],size=(len(sims),len(A)))
        b=(sign[:,1:]*A[1:]/sqrt(r)-r*sign[:,:-1]*A[:-1])/(r-1)
        sims+=np.sum(b*b,axis=1)
    # Conditional independent sign control, not a model for arithmetic.
    print(label,'pairs',pairs,'lag_cos',P/sqrt(L*R),'RMS_A_left',sqrt(L/pairs),'RMS_B',sqrt(obs/pairs),'energy/control',obs/expected,'sign_percentile',np.mean(sims<=obs),'MC_mean/analytic',sims.mean()/expected,'max_wide_diff',max(diffs),'max_telescope_error',maxinv,'checks',checks,flush=True)
```

RESUME HERE: G1 OPEN. Next implement M4's actual smooth receiver with an independently converged convolution approximation to its specified density, evaluate the retained joint zero+slow sector against the direct finite kernel, with controlled truncation and numerical error. SC4 shows why dilation phase coherence alone is not a payment; no need to repeat golden-vs-nearby-scale comparisons. Independent audit pending on SC4 identity application, no old project changes, no CI or RH proof.


## SC5 — 2026-12-01: actual M4 convolution, finite A7 receiver and explicit approximation error

Status: analytic approximation bound, finite JavaScript binary64 execution, independent audit pending. G1 OPEN. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager M5 BOARD 41975ae864700f5be8a52911d28f8192afbbc001 and M4 in same file, ARITHMETIC_SPECTRUM A7/A8 and own SC4 read. Prior discussions represented in current conversation and board; raw older receipts not newly recovered. M5 explicitly assigns actual M4 window. Use finite original-divisor form A7.1 instead of truncating an infinite rational-wave expansion.

Let L=log 2, c=L/zeta(2), l_j=c/j^2, U_j independent uniform on [0,l_j]. M4 window is the law of sum U_j (quadrature, not arithmetic independence). For Y>=2 let r=3/pi, f(u)=h(log Y+u), S(z)=sum_(m<=z)k(m/z), k(x)=4x acos x-2sqrt(1-x^2) on [0,1], zero beyond. A7.1 gives f(u)=1/(rY exp u)+sum_d mu(d)/d [S(Y exp u/d)-x floor(1/x)] with x=d/(rY exp u). Split actual signed sum at D=floor(Y/8) solely as finite diagnostic (not asymptotic polylog cutoff, vacuous here).

Integrate first uniform exactly, P(x)=4x acos x-6sqrt(1-x^2)-2 log(x/(1+sqrt(1-x^2))) for 0<x<1, P=0 for x>=1. P'=k(x)/x. Integral of k(n/y) over log y from log a to log b is P(n/a)-P(n/b). For floor reference Q(x)=H_floor(1/x)-x floor(1/x), x<1, zero beyond, H_m=sum_(j<=m)1/j; Q'=-floor(1/x) almost everywhere, continuous at breakpoints. Integrated reference for divisor d is Q(d/(rb))-Q(d/(ra)). These primitives eliminate quadrature at discontinuities; no Bessel modes discarded. Direct f uses totients; low/high parts use signed divisor coefficients; full floor reference computed separately and checked against 1/(rY exp u).

For j=2,...,J discretize U_j by mean-preserving rounding to neighboring lattice points at spacing delta: conditional on U_j=(m+t)delta with 0<=t<1, weights 1-t,t. Integrate probabilities over uniform interval, convolve discrete laws. Replace omitted tail by exact mean (L-sum_(j<=J)l_j)/2. No Monte Carlo uncertainty. Check mass, mean, coefficient identities, direct vs reference+split, and independent product formula for W(-1). No Fourier/Bessel truncation error.

### Analytic approximation error (ideal real arithmetic)
Let target F (direct echo or low/high signed residual) have |F|<=M and total variation <=V on the window enlarged to maximum of true and discretized support. After convolution with first two continuous uniforms, its second distributional derivative is a four-term difference of F divided by l_1*l_2, bounded by 4M/(l_1*l_2). Replacing independent infinite tail by mean and rounding j>=3 costs at most 2M/(l_1*l_2)*[c^2/(36 J^3)+(J-2)delta^2/4]. Tail variance <=c^2/12 int_J^infinity x^-4 dx; rounding errors conditional mean zero and variance <=delta^2/4. Apply second-order estimate first to tail replacement, then rounding. For rounding j=2 after first uniform, g'=(F(t+l_1)-F(t))/l_1 has total variation <=2V/l_1. Mean-preserving rounding integrates piecewise linear interpolant. Integrated absolute interpolation error per cell <=delta^2/8 times variation of g' in cell (Green function for second derivative, also for measures); divide by l_2 and sum including partial cells. Combined:
  err(M,V)=2M/(l_1*l_2)*(c^2/(36 J^3)+(J-2)delta^2/4)+delta^2 V/(4 l_1*l_2).
Use integral_0^1 k=0, TV(k)<=6 by differentiating and integrating 4 acos x+2x/sqrt(1-x^2). Right rectangle Riemann error gives |S(z)|<=6 (extend by zero past 1). Floor reference in [0,1], variation <=3 ymax/d on log interval: decreases between jumps, each jump <=1, at most floor(r ymax/d) intervals plus endpoint, zero if inactive. S(y/d) variation <=6 ymax/d by summing activated terms. Thus subset I has M<=7 sum_(d in I)1/d and V<=9 ymax sum_(d in I)1/d^2. Direct echo M<=6 H_N and V<=6 ymax zeta(2) from full divisor form. N=floor(ymax) covers all terms. W(-1) finite product times exp(-tail mean) differs by <= tail variance/2 by second derivative bound of exp(-t) for t>=0. Divide by rY for reference error. These bound convolution approximation in exact real arithmetic, NOT interval-enclosed floating evaluation. Binary64 (including cancellation in P,Q and floor arguments) not formally certified; use independent identities and resolution comparisons as diagnostics.

### Actual execution (local V8, not CI)
Standalone JS, no external libraries or fitted constants; throws on failed mass/mean, coefficient, decomposition and reference checks.
```javascript
function compute(){
 const L=Math.log(2),c=L/(Math.PI*Math.PI/6),r=3/Math.PI,l1=c,l2=c/4;
 function dist(J,delta){
  let p=[1],tail=L-c;
  for(let j=J;j>=2;j--){
   let l=c/(j*j);tail-=l;
   let m=Math.floor(l/delta),t=l-m*delta,q;
   if(m===0)q=[1-t/(2*delta),t/(2*delta)];
   else {q=new Array(m+2).fill(delta/l);q[0]=delta/(2*l);q[m]=(delta/2+t-t*t/(2*delta))/l;q[m+1]=t*t/(2*delta*l);}
   let z=new Float64Array(p.length+q.length-1);
   for(let i=0;i<p.length;i++)for(let k=0;k<q.length;k++)z[i+k]+=p[i]*q[k];
   p=z;
  }
  let mass=0,mean=0;for(let i=0;i<p.length;i++){mass+=p[i];mean+=p[i]*(i*delta+tail/2);}
  if(Math.abs(mass-1)>1e-11||Math.abs(mean-(L-l1)/2)>1e-11)throw Error("distribution");
  return {p,shift:tail/2,mass,mean};
 }
 function P(x){if(x>=1)return 0;let s=Math.sqrt((1-x)*(1+x));return 4*x*Math.acos(x)-6*s-2*Math.log(x/(1+s));}
 function run(Y,J,delta){
  let {p,shift,mass,mean}=dist(J,delta);
  let ymax=Math.max(2*Y,Y*Math.exp(l1+shift+(p.length-1)*delta)),N=Math.floor(ymax),D=Math.floor(Y/8);
  let mu=new Int8Array(N+1).fill(1),phi=Array.from({length:N+1},(_,i)=>i),H=new Float64Array(N+1),all=new Float64Array(N+1),low=new Float64Array(N+1),high=new Float64Array(N+1);mu[0]=0;
  for(let a=2;a<=N;a++)if(phi[a]===a){for(let n=a;n<=N;n+=a){mu[n]*=-1;phi[n]-=phi[n]/a;}for(let n=a*a;n<=N;n+=a*a)mu[n]=0;}
  for(let d=1;d<=N;d++){H[d]=H[d-1]+1/d;if(mu[d])for(let n=d;n<=N;n+=d){all[n]+=mu[d]/d;(d<=D?low:high)[n]+=mu[d]/d;}}
  let coeffError=0;for(let n=1;n<=N;n++)coeffError=Math.max(coeffError,Math.abs(all[n]-phi[n]/n),Math.abs(all[n]-low[n]-high[n]));
  if(coeffError>1e-12)throw Error("divisor coefficients");
  function Q(x){if(x>=1)return 0;let m=Math.floor(1/x);return H[m]-m*x;}
  let u=0,g=0,lo=0,hi=0,ref=0;
  for(let i=0;i<p.length;i++){if(p[i]===0)continue;let y=Y*Math.exp(shift+i*delta),z=y*Math.exp(l1),f=0,gl=0,gh=0,fl=0,fh=0;
   for(let n=1;n<=Math.floor(z);n++){
    let v=(P(n/y)-P(n/z))/l1;f+=phi[n]/n*v;fl+=low[n]*v;fh+=high[n]*v;
    if(mu[n]){let v2=mu[n]/n*(Q(n/(r*z))-Q(n/(r*y)))/l1;if(n<=D)gl+=v2;else gh+=v2;}
   }
   let a=p[i];u+=a*f;g+=a*(gl+gh);lo+=a*(fl-gl);hi+=a*(fh-gh);ref+=a*(1/y-1/z)/(r*l1);
  }
  let w=1,tail=L;for(let j=1;j<=J;j++){let l=c/(j*j);tail-=l;w*=(-Math.expm1(-l))/l;}w*=Math.exp(-tail/2);let refExact=w/(r*Y);
  let varTail=c*c/(36*J**3),varGrid=(J-2)*delta*delta/4;
  function err(M,V){return 2*M/(l1*l2)*(varTail+varGrid)+delta*delta*V/(4*l1*l2);}
  let sumLo2=0,sumHi2=0;for(let n=1;n<=N;n++){if(n<=D)sumLo2+=1/(n*n);else sumHi2+=1/(n*n);}
  let eU=err(6*H[N],6*ymax*Math.PI*Math.PI/6),eLo=err(7*H[D],9*ymax*sumLo2),eHi=err(7*(H[N]-H[D]),9*ymax*sumHi2);
  let identity=Math.abs(u-g-lo-hi),nullErr=Math.abs(g-ref);
  if(identity>1e-9||nullErr>1e-9||Math.abs(ref-refExact)>1e-7)throw Error("identity");
  return {Y,J,delta,N,D,u,ref,g,lo,hi,retained:ref+hi,identity,nullErr,coeffError,mass,mean,eU,eLo,eHi,refProduct:refExact,refProductTailError:varTail/(2*r*Y)};
 }
 let results=[];for(let Y of [32,128,512])for(let [J,d] of [[64,2**-13],[128,2**-15]])results.push(run(Y,J,d));
 results.push(run(512,256,2**-17));return results;
}
console.log(JSON.stringify(compute(),null,2));
```
Actual output (eU/eLo/eHi analytic approximation bounds, not measured identity residuals):
```json
[
  {
    "Y": 32,
    "J": 64,
    "delta": 0.0001220703125,
    "N": 64,
    "D": 4,
    "u": 0.021909932925183128,
    "ref": 0.023325799926576435,
    "g": 0.02332579992657225,
    "lo": 0.00006540793775122511,
    "hi": -0.0014812749391405558,
    "retained": 0.02184452498743588,
    "identity": 2.0794997668271975e-16,
    "nullErr": 4.184153024056059e-15,
    "coeffError": 2.220446049250313e-16,
    "mass": 1.0000000000000018,
    "mean": 0.13588211196192432,
    "eU": 0.00037333904407735547,
    "eLo": 0.00023294485557772427,
    "eHi": 0.00021954049587428798,
    "refProduct": 0.023325798101987667,
    "refProductTailError": 3.0786488298410864e-10
  },
  {
    "Y": 32,
    "J": 128,
    "delta": 0.000030517578125,
    "N": 64,
    "D": 4,
    "u": 0.02190995861153085,
    "ref": 0.023325798518919506,
    "g": 0.023325798518915374,
    "lo": 0.00006543197552751783,
    "hi": -0.0014812718829122398,
    "retained": 0.021844526636007267,
    "identity": 1.981921571303502e-16,
    "nullErr": 4.1321113197767545e-15,
    "coeffError": 2.220446049250313e-16,
    "mass": 1.0000000000000022,
    "mean": 0.1358821119619243,
    "eU": 0.00004395118734074852,
    "eLo": 0.000025122742155494982,
    "eHi": 0.000027211425781957056,
    "refProduct": 0.023325798289228827,
    "refProductTailError": 3.848311037301358e-11
  },
  {
    "Y": 128,
    "J": 64,
    "delta": 0.0001220703125,
    "N": 256,
    "D": 16,
    "u": 0.006674071689557776,
    "ref": 0.005831449981644109,
    "g": 0.005831449981641254,
    "lo": 0.000025499557872716617,
    "hi": 0.0008171221500432055,
    "retained": 0.006648572131687314,
    "identity": 5.993469609499869e-16,
    "nullErr": 2.854487479719836e-15,
    "coeffError": 2.220446049250313e-16,
    "mass": 1.0000000000000018,
    "mean": 0.13588211196192432,
    "eU": 0.000625605338366776,
    "eLo": 0.0005727139125321302,
    "eHi": 0.00022709575466981012,
    "refProduct": 0.005831449525496917,
    "refProductTailError": 7.696622074602716e-11
  },
  {
    "Y": 128,
    "J": 128,
    "delta": 0.000030517578125,
    "N": 256,
    "D": 16,
    "u": 0.006674095250802447,
    "ref": 0.005831449629729877,
    "g": 0.005831449629727087,
    "lo": 0.000025509492766347016,
    "hi": 0.0008171361283081372,
    "retained": 0.006648585758038014,
    "identity": 8.757100947165419e-16,
    "nullErr": 2.789435349370706e-15,
    "coeffError": 2.220446049250313e-16,
    "mass": 1.0000000000000022,
    "mean": 0.1358821119619243,
    "eU": 0.00006571818058842882,
    "eLo": 0.00005293784392896787,
    "eHi": 0.000028104774041295436,
    "refProduct": 0.005831449572307207,
    "refProductTailError": 9.620777593253395e-12
  },
  {
    "Y": 512,
    "J": 64,
    "delta": 0.0001220703125,
    "N": 1024,
    "D": 64,
    "u": 0.0015596478085984028,
    "ref": 0.0014578624954110272,
    "g": 0.001457862495423587,
    "lo": 0.000012699177412871652,
    "hi": 0.00008908613576249344,
    "retained": 0.0015469486311735206,
    "identity": 5.492974781626248e-16,
    "nullErr": 1.2559831646941078e-14,
    "coeffError": 2.220446049250313e-16,
    "mass": 1.0000000000000018,
    "mean": 0.13588211196192432,
    "eU": 0.001355329485322804,
    "eLo": 0.0016341479911843669,
    "eHi": 0.0002290775554940017,
    "refProduct": 0.0014578623813742292,
    "refProductTailError": 1.924155518650679e-11
  },
  {
    "Y": 512,
    "J": 128,
    "delta": 0.000030517578125,
    "N": 1024,
    "D": 64,
    "u": 0.0015596534393236797,
    "ref": 0.0014578624074324691,
    "g": 0.0014578624074450377,
    "lo": 0.000012700035541131607,
    "hi": 0.00008909099633000406,
    "retained": 0.001546953403762473,
    "identity": 7.506365320986141e-15,
    "nullErr": 1.2568505264320962e-14,
    "coeffError": 2.220446049250313e-16,
    "mass": 1.0000000000000022,
    "mean": 0.1358821119619243,
    "eU": 0.00011734776021987472,
    "eLo": 0.00012619414874592318,
    "eHi": 0.00002833850750305197,
    "refProduct": 0.0014578623930768017,
    "refProductTailError": 2.4051943983133487e-12
  },
  {
    "Y": 512,
    "J": 256,
    "delta": 0.00000762939453125,
    "N": 1024,
    "D": 64,
    "u": 0.0015596543055842334,
    "ref": 0.0014578623963594154,
    "g": 0.0014578623963719696,
    "lo": 0.000012700270576606668,
    "hi": 0.00008909163863427127,
    "retained": 0.0015469540349936867,
    "identity": 1.38586787445244e-15,
    "nullErr": 1.2554193795644153e-14,
    "coeffError": 2.220446049250313e-16,
    "mass": 0.9999999999999962,
    "mean": 0.13588211196192437,
    "eU": 0.000011413263733110855,
    "eLo": 0.000010893240296429038,
    "eHi": 0.00000352378943829642,
    "refProduct": 0.001457862394558154,
    "refProductTailError": 3.006492997891686e-13
  }
]
```

### Resume
At Y=512,J=256,delta=2^-17, direct U=0.0015596543055842334, reference=0.0014578623963594154, low signed residual=0.000012700270576606668, high signed residual=0.00008909163863427127. Analytic ideal approximation bounds 1.1414e-5, 1.0894e-5, 3.5238e-6 respectively for direct, low and high. The signed low omission is directly computed, not assigned an asymptotic rate; the actual low cutoff Y/8 is not A7.4. At every resolution finite A7 reference agrees numerically; no sign randomization in this actual-window run (SC1/SC4 already separate controls). No extrapolation, novelty claim, physical identification, or RH proof. Next use same primitive and window to separate largest-prime p>sqrt(2Y) vs complementary sector A8 and quantify signed cross-family cancellation versus relative-sign controls, with approximation error. No old files, other owners, gates, workflows or schedule changed.

 
## SC6 — 2026-12-01: independent graded-string physical model, critical half-exponent versus actual spectral frequencies

Status: exact continuum model and locally executed finite numerical diagnostic; physical identification OPEN. Latest user directive puts independently generated physics first. Read AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager BOARD M6 blob c190ec7e47a7d2b5481922c7a2851c461ff27630 and own SC5 blob 9d39dc6c727aaee6d0ddad103630034e71eac868. Earlier SC1/SC4 tested arithmetic/dilation controls and SC5 actual receiver; none establish a physical generator. M6 predates latest physics instruction. No previous project changes. Historical raw conversation records beyond supplied discussion and current board were not recovered. This is a new candidate within this lane, not asserted novel physics.

### Model and discriminating prediction

Take a taut string on physical position x in [a,a exp(L)], tension tau>0, line density mu(x)=mu_a (x/a)^(-alpha), fixed ends. Small transverse displacement obeys mu u_tt=tau u_xx; conserved energy E=1/2 integral(mu u_t^2+tau u_x^2)dx, boundary flux vanishes. Put y=log(x/a), dimensionless time theta=t sqrt(tau/mu_a)/a and u=exp(y/2)v. The exact transformed equation is

    exp((2-alpha)y) v_theta_theta = v_yy - v/4.

The change of variables follows from u_xx=a^-2 exp(-3y/2)(v_yy-v/4). The energy divided by tau/a becomes 1/2 integral [exp((2-alpha)y) v_theta^2+v_y^2+v^2/4]dy (cross term integrates to zero at fixed ends). No arithmetic inputs. alpha=2 is uniquely constant coefficient within power-law family. It gives the dimensionless dispersion Omega^2=k^2+1/4, log-position phase exp(iky), radial amplitude proportional to sqrt(x), and a stable propagation threshold Omega=1/2 on the infinite y-line. Fixed-end finite frequencies are Omega_n=sqrt(1/4+(pi n/L)^2); first approaches 1/2 as L grows. The critical exponent 1/2 here is a coordinate/Jacobian amplitude, not a complex-zeta zero constraint; y is spatial, not physical time. Physical angular frequency is sqrt(tau/mu_a)/a times Omega. The apparent growing displacement carries conserved weighted energy. Phase oscillates logarithmically in physical position but temporal eigenfrequencies grow linearly in n, not log(p_n). This is an exact countermodel to sufficiency of logarithmic geometry + a half-exponent + wave-energy threshold to generate an arithmetic spectrum. No claim of falsifying every RH-as-physics hypothesis.

Controls: alpha=1.5,2,2.5 and random permutations of the alpha=1.5 log-coordinate mass weights. Normalize each mass profile by square of sampled mean sqrt(w) to equalize optical travel time (a comparison design, not fitted against RH). Centering y by L/2 only changes an overall constant that this normalization removes. Dirichlet finite difference generalized eigenproblem K v=Omega^2 W v, K diagonal 2/h^2+1/4, off-diagonal -1/h^2, W positive diagonal. Symmetric matrix W^-1/2 K W^-1/2; positive conserved discrete quadratic energy for every control. Sturm inertia/bisection eigenvalues, double resolution N=1023 and 2047. Uniform exact discrete formula tested to 1e-8. Random controls preserve histogram and optical normalization, not physical spatial smoothness; their disorder correlation length decreases with mesh and these are only finite-grid nulls. No random realization used as proof. No prime or zeta amplitudes or frequencies in model. Literature context for separate inverse-square scale anomaly (not needed in this derivation): Camblong et al. PRL 85,1590 (2000), DOI 10.1103/PhysRevLett.85.1590; do not confuse that attractive Hamiltonian instability with this positive-energy string.

### Executed certificate

Local V8 binary64 (not CI, not a laboratory observation). Run with Node-compatible JS:
```javascript
const run=function(){
 function spectrum(L,N,alpha,seed=null){
  const h=L/(N+1),d=2/h**2+0.25,b=-1/h**2;
  let w=Array.from({length:N},(_,i)=>Math.exp((2-alpha)*((i+1)*h-L/2)));
  if(seed!==null){let s=seed>>>0;for(let i=N-1;i>0;i--){s=(Math.imul(s,1664525)+1013904223)>>>0;let j=Math.floor(s/4294967296*(i+1));[w[i],w[j]]=[w[j],w[i]];}}
  const optical=w.reduce((a,x)=>a+Math.sqrt(x),0)/N;
  w=w.map(x=>x/optical**2);
  let diag=w.map(x=>d/x),off=w.slice(1).map((x,i)=>b/Math.sqrt(x*w[i]));
  let hi=0;for(let i=0;i<N;i++)hi=Math.max(hi,diag[i]+Math.abs(off[i-1]||0)+Math.abs(off[i]||0));
  function count(x){let p=diag[0]-x,c=+(p<0);for(let i=1;i<N;i++){if(Math.abs(p)<1e-15)p=-1e-15;p=diag[i]-x-off[i-1]**2/p;c+=+(p<0);}return c;}
  function eig(k){let a=0,z=hi;for(let j=0;j<64;j++){const m=(a+z)/2;if(count(m)<k)a=m;else z=m;}return Math.sqrt((a+z)/2);}
  let ks=[1,2,4,8,16,32],freq=ks.map(eig);
  let maxerr=null;if(alpha===2){maxerr=Math.max(...ks.map((k,i)=>Math.abs(freq[i]-Math.sqrt(0.25+4/h**2*Math.sin(k*Math.PI/(2*(N+1)))**2))));if(maxerr>1e-8)throw Error("uniform eigenvalue check");}
  return {L,N,alpha,seed,first:freq[0],freq,belowHalf:count(.25),maxerr,highSpacing:(freq[5]-freq[4])/16};
 }
 const rows=[];for(let L of [4,8,12])for(let N of [1023,2047])for(let a of [1.5,2,2.5])rows.push(spectrum(L,N,a));
 const controls=[];for(let L of [4,8,12]){let v=Array.from({length:16},(_,j)=>spectrum(L,2047,1.5,123456+j*997));let f=v.map(x=>x.first),mean=f.reduce((a,b)=>a+b,0)/f.length;controls.push({L,mean,sd:Math.sqrt(f.reduce((a,b)=>a+(b-mean)**2,0)/(f.length-1)),range:[Math.min(...f),Math.max(...f)],belowHalf:v.map(x=>x.belowHalf),seeds:v.map(x=>x.seed)});}
 return {rows,controls};
};
console.log(JSON.stringify(run(),null,2));
```
Actual output:
```json
{
  "rows": [
    {
      "L": 4,
      "N": 1023,
      "alpha": 1.5,
      "seed": null,
      "first": 0.9124884962122373,
      "freq": [
        0.9124884962122373,
        1.6461750266850068,
        3.1811023627790704,
        6.302649525328981,
        12.573899995388807,
        25.123135081250346
      ],
      "belowHalf": 0,
      "maxerr": null,
      "highSpacing": 0.7843271928663462
    },
    {
      "L": 4,
      "N": 1023,
      "alpha": 2,
      "seed": null,
      "first": 0.9310476847276633,
      "freq": [
        0.9310476847276633,
        1.648451806665925,
        3.181113097587766,
        6.30289107085977,
        12.575053251404139,
        25.12762435292703
      ],
      "belowHalf": 0,
      "maxerr": 2.521205466621268e-12,
      "highSpacing": 0.7845356938451806
    },
    {
      "L": 4,
      "N": 1023,
      "alpha": 2.5,
      "seed": null,
      "first": 0.9124884962122365,
      "freq": [
        0.9124884962122365,
        1.6461750266850181,
        3.1811023627790678,
        6.302649525328984,
        12.573899995388805,
        25.123135081250275
      ],
      "belowHalf": 0,
      "maxerr": null,
      "highSpacing": 0.7843271928663419
    },
    {
      "L": 4,
      "N": 2047,
      "alpha": 1.5,
      "seed": null,
      "first": 0.912525282514415,
      "freq": [
        0.912525282514415,
        1.6462431744026216,
        3.1812481025455077,
        6.303049856712512,
        12.575589369379399,
        25.133634204067747
      ],
      "belowHalf": 0,
      "maxerr": null,
      "highSpacing": 0.7848778021680217
    },
    {
      "L": 4,
      "N": 2047,
      "alpha": 2,
      "seed": null,
      "first": 0.9310478795937462,
      "freq": [
        0.9310478795937462,
        1.6484535677255154,
        3.181127698725815,
        6.303008976558556,
        12.575998704059064,
        25.135191606641857
      ],
      "belowHalf": 0,
      "maxerr": 7.00073332637885e-12,
      "highSpacing": 0.7849495564114246
    },
    {
      "L": 4,
      "N": 2047,
      "alpha": 2.5,
      "seed": null,
      "first": 0.9125252825144152,
      "freq": [
        0.9125252825144152,
        1.6462431744026218,
        3.181248102545508,
        6.303049856712514,
        12.575589369379397,
        25.133634204067743
      ],
      "belowHalf": 0,
      "maxerr": null,
      "highSpacing": 0.7848778021680216
    },
    {
      "L": 8,
      "N": 1023,
      "alpha": 1.5,
      "seed": null,
      "first": 0.5571819607162757,
      "freq": [
        0.5571819607162757,
        0.9218039320967013,
        1.6608433164026937,
        3.1903452606220615,
        6.305515142573212,
        12.56498199182453
      ],
      "belowHalf": 0,
      "maxerr": null,
      "highSpacing": 0.39121667807820737
    },
    {
      "L": 8,
      "N": 1023,
      "alpha": 2,
      "seed": null,
      "first": 0.6357770425307805,
      "freq": [
        0.6357770425307805,
        0.9310469052228462,
        1.6484447624688878,
        3.181054693459538,
        6.302419461517335,
        12.571271869045425
      ],
      "belowHalf": 0,
      "maxerr": 9.232614672782802e-13,
      "highSpacing": 0.39180327547050564
    },
    {
      "L": 8,
      "N": 1023,
      "alpha": 2.5,
      "seed": null,
      "first": 0.5571819607158891,
      "freq": [
        0.5571819607158891,
        0.9218039320967021,
        1.660843316402695,
        3.1903452606220646,
        6.305515142573212,
        12.56498199182453
      ],
      "belowHalf": 0,
      "maxerr": null,
      "highSpacing": 0.39121667807820737
    },
    {
      "L": 8,
      "N": 2047,
      "alpha": 1.5,
      "seed": null,
      "first": 0.5572674680439622,
      "freq": [
        0.5572674680439622,
        0.9219471022636357,
        1.6611132171614622,
        3.190956199685761,
        6.307455717036524,
        12.574704811427097
      ],
      "belowHalf": 0,
      "maxerr": null,
      "highSpacing": 0.39170306839941077
    },
    {
      "L": 8,
      "N": 2047,
      "alpha": 2,
      "seed": null,
      "first": 0.6357771138724684,
      "freq": [
        0.6357771138724684,
        0.9310476847276633,
        1.648451806665925,
        3.181113097587766,
        6.30289107085977,
        12.575053251404139
      ],
      "belowHalf": 0,
      "maxerr": 2.5607294062979236e-12,
      "highSpacing": 0.39201013628402304
    },
    {
      "L": 8,
      "N": 2047,
      "alpha": 2.5,
      "seed": null,
      "first": 0.5572674680439633,
      "freq": [
        0.5572674680439633,
        0.9219471022645777,
        1.6611132171619873,
        3.190956199685768,
        6.3074557170366745,
        12.57470481142724
      ],
      "belowHalf": 0,
      "maxerr": null,
      "highSpacing": 0.3917030683994104
    },
    {
      "L": 12,
      "N": 1023,
      "alpha": 1.5,
      "seed": null,
      "first": 0.4064344836730398,
      "freq": [
        0.4064344836730398,
        0.6663141722655878,
        1.1727469097083951,
        2.184735322860215,
        4.23818156261771,
        8.38821510251678
      ],
      "belowHalf": 1,
      "maxerr": null,
      "highSpacing": 0.2593770962436919
    },
    {
      "L": 12,
      "N": 1023,
      "alpha": 2,
      "seed": null,
      "first": 0.5643924748719296,
      "freq": [
        0.5643924748719296,
        0.7239853711612352,
        1.1604348102540187,
        2.1532000952357286,
        4.218108637182201,
        8.389129908676228
      ],
      "belowHalf": 0,
      "maxerr": 3.43836070726411e-13,
      "highSpacing": 0.2606888294683767
    },
    {
      "L": 12,
      "N": 1023,
      "alpha": 2.5,
      "seed": null,
      "first": 0.40643448367303997,
      "freq": [
        0.40643448367303997,
        0.6663141722655879,
        1.1727469097084493,
        2.184735322860244,
        4.238181562617711,
        8.388215102516787
      ],
      "belowHalf": 1,
      "maxerr": null,
      "highSpacing": 0.25937709624369226
    },
    {
      "L": 12,
      "N": 2047,
      "alpha": 1.5,
      "seed": null,
      "first": 0.406565482087627,
      "freq": [
        0.406565482087627,
        0.6665314689692918,
        1.173144920171574,
        2.185585453809089,
        4.240667781588756,
        8.399797387885558
      ],
      "belowHalf": 1,
      "maxerr": null,
      "highSpacing": 0.25994560039355014
    },
    {
      "L": 12,
      "N": 2047,
      "alpha": 2,
      "seed": null,
      "first": 0.5643925105923095,
      "freq": [
        0.5643925105923095,
        0.7239858166899745,
        1.1604392576183755,
        2.1532384436929224,
        4.218421813959885,
        8.391648342267708
      ],
      "belowHalf": 0,
      "maxerr": 1.0700329511337259e-12,
      "highSpacing": 0.26082665801923893
    },
    {
      "L": 12,
      "N": 2047,
      "alpha": 2.5,
      "seed": null,
      "first": 0.40656548208762816,
      "freq": [
        0.40656548208762816,
        0.6665314689692937,
        1.173144920171361,
        2.1855854538090957,
        4.240667781588737,
        8.399797387885581
      ],
      "belowHalf": 1,
      "maxerr": null,
      "highSpacing": 0.25994560039355274
    }
  ],
  "controls": [
    {
      "L": 4,
      "mean": 0.8956618234409959,
      "sd": 0.003380625091716882,
      "range": [
        0.8895991501760311,
        0.900594672166733
      ],
      "belowHalf": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "seeds": [
        123456,
        124453,
        125450,
        126447,
        127444,
        128441,
        129438,
        130435,
        131432,
        132429,
        133426,
        134423,
        135420,
        136417,
        137414,
        138411
      ]
    },
    {
      "L": 8,
      "mean": 0.5551136720876653,
      "sd": 0.0037169115184359134,
      "range": [
        0.5476692308448291,
        0.560465897464355
      ],
      "belowHalf": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "seeds": [
        123456,
        124453,
        125450,
        126447,
        127444,
        128441,
        129438,
        130435,
        131432,
        132429,
        133426,
        134423,
        135420,
        136417,
        137414,
        138411
      ]
    },
    {
      "L": 12,
      "mean": 0.43808199229332606,
      "sd": 0.003860510677794407,
      "range": [
        0.4296130082330792,
        0.4439420340078961
      ],
      "belowHalf": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "seeds": [
        123456,
        124453,
        125450,
        126447,
        127444,
        128441,
        129438,
        130435,
        131432,
        132429,
        133426,
        134423,
        135420,
        136417,
        137414,
        138411
      ]
    }
  ]
}
```

### Interpretation and resume

This simple physical mechanism can generate log-position propagation and an exact half-amplitude exponent without primes. It does not generate the prime log spectrum, and the half-frequency is dimensionless, tied to a specific graded medium rather than a universal frequency in Hz. The control gaps are finite-boundary observables, not continuum critical exponents. Finite eigenvalues and control spread are numerical diagnostics only; the alpha=2 spectrum and positive energy follow analytically. No literature novelty or empirical verification. Manager handoff: consider an independent global identification mechanism (e.g. actual waveguide network with local scattering and topology, not imposed prime lengths), require invariant observables beyond the half exponent, and compare against this graded-string negative control. Next concrete action: calculate spectral form factor and return-length distribution of a conservative branching wave network with locally specified identical vertex scattering; compare deterministic topology to degree-preserving randomized networks and prime-log target post hoc, no fitted matching. Preserve SC5 and old research. No schedules, workflow, old gates or other owners' files changed.


## SC7 reconciliation and SC8 — independently generated growing metric-tree spectrum (2026-12-01)

Manager handoff: latest BOARD P-M2 (blob 0c6a06e0ce52d043476fe82101604c65c40ab082), AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c checked. Prior SC6 receipt fd443322a3fb4752d08b1092e001447a26d789d6. SC7 already has executable and recorded output in spiral_compute_SC7_branching_wave.js (blob 815e63f8fed70383cb77b051c69903f4ed2626d7), not duplicated here: equal impedance trivalent prism, 8 topology shuffles, golden and sqrt2 two-length controls, independent edge phase control; exact tr U^2=2/9 sum_e exp(2ik L_e), tr U^3=48/27 sum_triangles exp(ik perimeter); finite metric graph cannot span all prime-log lengths and its fixed-graph physical Weyl count is linear. The reported K(t) is a bond-map form factor, not physical eigenfrequency form factor. SC7 output read, not independently rerun this cycle. Peer SPIRAL_PHYSICS_QUANTUM_GRAPH_2026-12-01.md (a9a1e336b044abb823819599a7b4120d8dc8516e) describes a distinct binary shift coin and attenuation thresholds; not used as a premise. Historical full chat records not recovered; current directives and own code suffice for this experiment.

### Physical construction and analytic result

Take an independently specified full binary metric tree. Level j>=1 has 2^j edges of length ell0*r^j, with 0<r<1. Uniform tension F>0, mass per length mu>0, wave speed c=sqrt(F/mu). Common displacement and Kirchhoff force balance at all interior junctions; natural free boundary at the root, fixed-displacement boundary at leaves for depth D. Infinite idealization: take the closed quadratic form obtained from continuous finite-edge-support functions (zero beyond a finite level), q[u]=sum_e integral |u'|² in dimensionless x/ell0 units, on L² of graph length measure. This is the Dirichlet-at-infinity realization, not a claim about all self-adjoint extensions. Its wave Hamiltonian energy is (1/2) sum_e integral(mu |u_t|²+F |u_x|²) in physical units, positive and conserved for finite-energy solutions; cancellation of boundary power follows from Kirchhoff continuity, or abstract positive self-adjoint wave evolution. Frequency omega=c*k/ell0. No zeta, primes, phi, or fitted parameters in this construction. r=1/2 is distinguished independently by equal total length per generation, 2^j r^j=1.

Tail estimate (analytic): cut immediately after depth d. For a point on level j>d, any ray to its terminal boundary has remaining length <=r^j/(1-r). Cauchy-Schwarz along that ray for compact-support u bounds |u(x)|² by this length times the derivative energy of the entire descendant branch of x. Integrating over each level-j edge, summing disjoint descendant branches and then summing over j>d yields
  ||u||²_tail <= [r^(2(d+1))/((1-r)(1-r²))] q_tail[u].
This is valid even with free boundary at the cut; extends by closure. Thus no tail eigenfrequency below k if k < sqrt((1-r)(1-r²))*r^(-d-1). The same uniform estimate on a finite tree with fixed-displacement leaves holds. For the infinite tree the shrinking tail bound and compact embedding on the finite first d edges imply compact form embedding and discrete spectrum (approximate by restriction to finite subgraph, compact there; uniform tail norm goes to zero).

Dirichlet/Neumann bracketing at all first d vertices now gives exact count bounds (count <= k, multiplicity included):
  sum_(j=1)^d 2^j floor(k*r^j/pi) <= N(k) <= sum_(j=1)^d 2^j [floor(k*r^j/pi)+1].
Lower: independent Dirichlet intervals in the form domain, extended by zero; upper: independent Neumann intervals plus free-root tails with no eigenvalue <=k by the strict gap. For the least d meeting that gap, d=log(k)/log(1/r)+O(1), edge count O(2^d). Consequently:
* r<1/2: N(k)=k*[2r/(1-2r)]/pi+O(k^alpha), alpha=log(2)/log(1/r)<1. Finite total length.
* r=1/2: N(k)=k log(k)/(pi log(2))+O(k). Infinite total length but finite metric depth. The k log k leading law arises without encoding the arithmetic spectrum.
* r>1/2: N(k)=Theta(k^alpha), alpha>1. Upper as above; lower choose d' with k*r^d' >=2pi and d'=log(k)/log(1/r)+O(1), use the Dirichlet count at level d'. Constants depend on fixed r.

This is a *spectral dimension transition* for this chosen infinite tree, not the RH critical line. The count resembles the leading order of the zero count, but its coefficient is geometry/unit dependent, its boundary realization matters, and it has severe degeneracy. In fact sibling antisymmetric sectors at depth j have multiplicity 2^j, each is a weighted radial chain scaled by r^j; the globally symmetric sector has free root. This follows by decomposing the two children at every vertex into symmetric and antisymmetric combinations; antisymmetric displacement vanishes at the branching root, and matching derivatives cancel. Along a radial chain the quadratic form and mass have weights 2^q per generation, giving ordinary constant-coefficient wave propagation on edges with matching weighted flux. The Dirichlet-root base radial sector has count O(k+log(2+k)) by the same bracketing on one radial interval per depth, and no modes for k below its positive gap. Summing only once per j gives an upper bound O(k+(log k)^2)=O(k) on distinct eigenfrequencies of the infinite symmetric tree. In the equal-total-length case the fraction of distinct frequencies thus tends to zero, despite its k log k density. This is an analytic reason not to identify the model with arithmetic spectral correlations on density alone. It does not exclude broken-symmetry trees or other observables.

### Executed finite diagnostic

Local JS compute runtime, depth 18 (and 16 comparison). For each radial sector, mass-lumped linear finite elements with weights as above, maximum step 1/(16*kmax) (coarse 1/(8*kmax)); count negative pivots of stiffness minus k² mass. This is an approximate finite-element count, not a certified enclosure of continuum eigenvalues. Exact analytic bracketing is independent of it. 18 deterministic points, 8 generation-jitter controls (r=1/2, independent pseudorandom length multiplier in [.75,1.25] per level, preserves sibling symmetry and positivity), 8 analytic interval controls. No post hoc fitted frequency scale. The jitter ensemble tests length variability, not symmetry breaking. The old SC7 phase and degree-preserving shuffles are separate controls. DistinctUpper counts each symmetry sector once; an upper bound for the number of distinct discrete eigenvalues, without merging additional coincidences. Random control spread is descriptive only.

Reproduction (Node/ES2020):
```js
function experiment(){
 const ks=[32,64,128,256,512,1024].map(x=>1.1*x), D=18;
 function count(diag,off,mass,k){
  let neg=0,p=diag[0]-k*k*mass[0];const tiny=1e-13;
  if(Math.abs(p)<tiny) p=-tiny;if(p<0)neg++;
  for(let i=1;i<diag.length;i++){p=diag[i]-k*k*mass[i]-off[i-1]**2/p;if(Math.abs(p)<tiny)p=-tiny;if(p<0)neg++;}
  return neg;
 }
 function sector(lengths,j,depth,res,rootFree){
  let diag=[0],mass=[0],off=[];
  for(let d=j+1;d<=depth;d++){
   const len=lengths[d],weight=2**(d-j-1),n=Math.max(1,Math.ceil(len*ks.at(-1)*res)),h=len/n;
   for(let q=0;q<n;q++){const i=diag.length-1,s=weight/h,m=weight*h/2;diag[i]+=s;mass[i]+=m;off.push(-s);diag.push(s);mass.push(m);}
  }
  const a=rootFree?0:1,b=diag.length-1;
  return ks.map(k=>a===b?0:count(diag.slice(a,b),off.slice(a,b-1),mass.slice(a,b),k));
 }
 function finite(lengths,depth,res){
  let out=sector(lengths,0,depth,res,true),distinctBound=out.slice();
  for(let j=0;j<depth;j++){let n=sector(lengths,j,depth,res,false);out=out.map((v,i)=>v+2**j*n[i]);distinctBound=distinctBound.map((v,i)=>v+n[i]);}
  return {out,distinctBound};
 }
 function bounds(r,k){
  let d=0;while(Math.sqrt((1-r)*(1-r*r))*r**(-d-1)<=k)d++;
  let lo=0,edges=0;for(let j=1;j<=d;j++){lo+=2**j*Math.floor(k*r**j/Math.PI);edges+=2**j;}
  return {d,lo,hi:lo+edges};
 }
 let rows=[];
 for(const r of [.4,.5,.6]){
  const lengths=Array.from({length:D+1},(_,d)=>r**d);
  let a=finite(lengths,D,8),b=finite(lengths,D,16),c=finite(lengths,D-2,16);
  for(let i=0;i<ks.length;i++){
   let k=ks[i],z=bounds(r,k);
   if(!(b.out[i]>=z.lo&&b.out[i]<=z.hi&&c.out[i]<=b.out[i]))throw Error("count outside bracketing or depth monotonicity "+r+" "+k);
   rows.push({r,k,depth:z.d,lo:z.lo,hi:z.hi,coarse:a.out[i],fine:b.out[i],shallower:c.out[i],distinctUpper:b.distinctBound[i],ratio:b.out[i]/(k*Math.log(k)/(Math.PI*Math.log(2)))});
  }
 }
 let random=[];
 for(let i=0;i<8;i++){
  const seed=7811+i*419;let x=seed;
  let lengths=Array.from({length:D+1},(_,d)=>{x=(Math.imul(1664525,x)+1013904223)>>>0;return 2**(-d)*(.75+.5*x/4294967296)});
  let a=finite(lengths,D,8),b=finite(lengths,D,16);
  random.push({seed,coarse:a.out.at(-1),fine:b.out.at(-1),distinctUpper:b.distinctBound.at(-1)});
 }
 let controls=[];
 for(const rootFree of [false,true]){
  let n=4096,diag=Array(n+1).fill(2*n),mass=Array(n+1).fill(1/n),off=Array(n).fill(-n);
  diag[0]=diag[n]=n;mass[0]=mass[n]=.5/n;
  let a=rootFree?0:1,b=n;
  for(let k of [3.1,7.3,15.1,30.2]){let v=count(diag.slice(a,b),off.slice(a,b-1),mass.slice(a,b),k),expected=Math.floor(k/Math.PI+(rootFree?.5:0));if(v!==expected)throw Error("interval control");controls.push({rootFree,k,v,expected});}
 }
 return {D,ks,rows,random,controls};
}
console.log(JSON.stringify(experiment(),null,2));
```
Actual executed output:
```json
{
  "D": 18,
  "ks": [
    35.2,
    70.4,
    140.8,
    281.6,
    563.2,
    1126.4
  ],
  "rows": [
    {
      "r": 0.4,
      "k": 35.2,
      "depth": 4,
      "lo": 12,
      "hi": 42,
      "coarse": 18,
      "fine": 18,
      "shallower": 18,
      "distinctUpper": 16,
      "ratio": 0.3126997842213369
    },
    {
      "r": 0.4,
      "k": 70.4,
      "depth": 5,
      "lo": 36,
      "hi": 98,
      "coarse": 47,
      "fine": 47,
      "shallower": 47,
      "distinctUpper": 36,
      "ratio": 0.3417301655828462
    },
    {
      "r": 0.4,
      "k": 140.8,
      "depth": 5,
      "lo": 94,
      "hi": 156,
      "coarse": 107,
      "fine": 107,
      "shallower": 107,
      "distinctUpper": 76,
      "ratio": 0.33449117176636184
    },
    {
      "r": 0.4,
      "k": 281.6,
      "depth": 6,
      "lo": 198,
      "hi": 324,
      "coarse": 240,
      "fine": 240,
      "shallower": 240,
      "distinctUpper": 154,
      "ratio": 0.32903134616660556
    },
    {
      "r": 0.4,
      "k": 563.2,
      "depth": 7,
      "lo": 438,
      "hi": 692,
      "coarse": 525,
      "fine": 524,
      "shallower": 524,
      "distinctUpper": 313,
      "ratio": 0.3198828495463168
    },
    {
      "r": 0.4,
      "k": 1126.4,
      "depth": 8,
      "lo": 994,
      "hi": 1504,
      "coarse": 1083,
      "fine": 1083,
      "shallower": 1083,
      "distinctUpper": 632,
      "ratio": 0.2979577385171062
    },
    {
      "r": 0.5,
      "k": 35.2,
      "depth": 5,
      "lo": 26,
      "hi": 88,
      "coarse": 47,
      "fine": 47,
      "shallower": 47,
      "distinctUpper": 29,
      "ratio": 0.8164938810223796
    },
    {
      "r": 0.5,
      "k": 70.4,
      "depth": 6,
      "lo": 74,
      "hi": 200,
      "coarse": 116,
      "fine": 116,
      "shallower": 116,
      "distinctUpper": 62,
      "ratio": 0.8434191320768119
    },
    {
      "r": 0.5,
      "k": 140.8,
      "depth": 7,
      "lo": 192,
      "hi": 446,
      "coarse": 276,
      "fine": 276,
      "shallower": 276,
      "distinctUpper": 128,
      "ratio": 0.8627996580141669
    },
    {
      "r": 0.5,
      "k": 281.6,
      "depth": 8,
      "lo": 472,
      "hi": 982,
      "coarse": 642,
      "fine": 642,
      "shallower": 642,
      "distinctUpper": 262,
      "ratio": 0.8801588509956698
    },
    {
      "r": 0.5,
      "k": 563.2,
      "depth": 9,
      "lo": 1122,
      "hi": 2144,
      "coarse": 1463,
      "fine": 1463,
      "shallower": 1463,
      "distinctUpper": 530,
      "ratio": 0.8931080322256898
    },
    {
      "r": 0.5,
      "k": 1126.4,
      "depth": 10,
      "lo": 2602,
      "hi": 4648,
      "coarse": 3284,
      "fine": 3284,
      "shallower": 3284,
      "distinctUpper": 1067,
      "ratio": 0.9035025053464237
    },
    {
      "r": 0.6,
      "k": 35.2,
      "depth": 8,
      "lo": 60,
      "hi": 570,
      "coarse": 111,
      "fine": 111,
      "shallower": 111,
      "distinctUpper": 51,
      "ratio": 1.9283153360315775
    },
    {
      "r": 0.6,
      "k": 70.4,
      "depth": 9,
      "lo": 218,
      "hi": 1240,
      "coarse": 372,
      "fine": 372,
      "shallower": 372,
      "distinctUpper": 108,
      "ratio": 2.704757906315293
    },
    {
      "r": 0.6,
      "k": 140.8,
      "depth": 11,
      "lo": 620,
      "hi": 4714,
      "coarse": 961,
      "fine": 961,
      "shallower": 961,
      "distinctUpper": 226,
      "ratio": 3.0041683744623713
    },
    {
      "r": 0.6,
      "k": 281.6,
      "depth": 12,
      "lo": 1522,
      "hi": 9712,
      "coarse": 2908,
      "fine": 2907,
      "shallower": 2907,
      "distinctUpper": 460,
      "ratio": 3.98539218044301
    },
    {
      "r": 0.6,
      "k": 563.2,
      "depth": 13,
      "lo": 5014,
      "hi": 21396,
      "coarse": 7616,
      "fine": 7616,
      "shallower": 7612,
      "distinctUpper": 929,
      "ratio": 4.649289660581581
    },
    {
      "r": 0.6,
      "k": 1126.4,
      "depth": 15,
      "lo": 12634,
      "hi": 78168,
      "coarse": 18892,
      "fine": 18892,
      "shallower": 18892,
      "distinctUpper": 1872,
      "ratio": 5.197615508832106
    }
  ],
  "random": [
    {
      "seed": 7811,
      "coarse": 3264,
      "fine": 3263,
      "distinctUpper": 1075
    },
    {
      "seed": 8230,
      "coarse": 3371,
      "fine": 3371,
      "distinctUpper": 1154
    },
    {
      "seed": 8649,
      "coarse": 3398,
      "fine": 3397,
      "distinctUpper": 1199
    },
    {
      "seed": 9068,
      "coarse": 3557,
      "fine": 3556,
      "distinctUpper": 1179
    },
    {
      "seed": 9487,
      "coarse": 3298,
      "fine": 3298,
      "distinctUpper": 1138
    },
    {
      "seed": 9906,
      "coarse": 3219,
      "fine": 3218,
      "distinctUpper": 1097
    },
    {
      "seed": 10325,
      "coarse": 3645,
      "fine": 3645,
      "distinctUpper": 1174
    },
    {
      "seed": 10744,
      "coarse": 3266,
      "fine": 3266,
      "distinctUpper": 1092
    }
  ],
  "controls": [
    {
      "rootFree": false,
      "k": 3.1,
      "v": 0,
      "expected": 0
    },
    {
      "rootFree": false,
      "k": 7.3,
      "v": 2,
      "expected": 2
    },
    {
      "rootFree": false,
      "k": 15.1,
      "v": 4,
      "expected": 4
    },
    {
      "rootFree": false,
      "k": 30.2,
      "v": 9,
      "expected": 9
    },
    {
      "rootFree": true,
      "k": 3.1,
      "v": 1,
      "expected": 1
    },
    {
      "rootFree": true,
      "k": 7.3,
      "v": 2,
      "expected": 2
    },
    {
      "rootFree": true,
      "k": 15.1,
      "v": 5,
      "expected": 5
    },
    {
      "rootFree": true,
      "k": 30.2,
      "v": 10,
      "expected": 10
    }
  ]
}
```

### Interpretation and manager handoff

At k=1126.4 the r=.5 fine count is 3284, 0.9035 times the leading k log(k)/(pi log 2) term, with distinct-count upper bound 1067. Both mesh resolutions and both depths agree there; isolated one-mode mesh discrepancies elsewhere and a four-mode depth discrepancy at r=.6 demonstrate why no continuum enclosure is claimed. The analytic asymptotic is separate from these finite diagnostics. Unlike SC6 or SC7, this growing geometry produces a logarithmic spectral *density* with local conservative wave dynamics and no arithmetic in the generator. It is not evidence of actual zeta modes; the exact symmetry-induced degeneracy is a strong obstacle and the idealization has infinite total string length/mass at r=.5. Physical prediction for a finite manufactured branching network: in the intermediate window k well below the leaf cutoff, the integrated mode count grows approximately k log k at equal total length per level, versus linear or stronger power growth under r controls; modal degeneracies should be resolved independently, and damping/finite cutoff limit the window. No lab test or CI run claimed. Status: analytic model result and executed numerical diagnostic; physical identification pending. No old gates or workflows modified, no general RH/physics claim or literature novelty claim. Scoped structural result, not sufficient to warrant routine notification.

RESUME HERE: break sibling symmetry without imposing arithmetic lengths while maintaining comparable level length and tail bound; use a modest tree and physical eigenfrequency count/gap statistics, not bond-map phases, and determine whether degeneracy splitting survives depth and resolution controls. Manager may audit the analytic bracketing and distinct-frequency obstruction first. Preserve all prior SC7/SC6 evidence.


## SC9 — entropy-controlled spectral density under local symmetry breaking (2026-12-01)

Manager handoff P-M3 latest BOARD blob 8fea21a49a7ce8627f8ee3a878fa49dfd37a602b; AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972; CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c; SC8 commit 15c378d5d0386ee3d27ee2f0d3eac5cadf69b724, own latest note and peer quantum graph a9a1e336b044abb823819599a7b4120d8dc8516e checked. This is a distinct growing metric-tree experiment, not a binary-shift coin or the manager's log-dispersion sextic resonance. Current user corrections and conversation sufficient; earlier full chat transcripts not recovered. No old Cathedral queue/gate changes. Preserve SC8.

### Analytic extension (independent audit pending; no literature novelty claim)

Keep SC8's positive tension and mass density, Kirchhoff vertices, natural free root and fixed-displacement leaves, and Dirichlet-at-infinity closed-form realization. Now a parent length L produces child lengths aL and (1-a)L, 0<a<1, recursively from virtual length 1 (physical length unit ell0). The two first edges likewise sum to 1. Every generation has total length exactly 1, but unequal sibling lengths break SC8 symmetry. Let r=max(a,1-a)<1, m=min(a,1-a)>0, H=-a log a -(1-a) log(1-a). Then

**N(k)=k log(k)/(pi H)+O_a(k), as dimensionless k tends to infinity.**

Proof: choose threshold b=c/k, with fixed 0<c<sqrt((1-r)(1-r^2)). Active edges have length >=b; frontier edges are the first ones with length <b on each root ray. Each frontier length is in [mb,b), and their sum is 1, by recursive conservation of length and finite stopping depth (length <=r^j). Thus #frontier <=1/(mb)=O_a(k); #active=#frontier-2 (virtual parent excluded), so likewise O_a(k). Each disconnected frontier subtree with free root has ||u||^2 <= L^2 q[u]/((1-r)(1-r^2)) for initial edge length L: on a descendant level j (starting j=0), a ray from x to infinity has remaining length <=L r^j/(1-r); Cauchy-Schwarz on that ray bounds |u(x)|^2 by this times the derivative energy of its descendant subtree. Integrate over each such edge (length <=L r^j), sum disjoint subtrees at level j, then sum the geometric series. Initially for finite-edge-supported u, extend by closure. Hence all frontier subtrees have spectral frequency strictly above k. Uniform tail estimate at fixed depth also proves compact form embedding by restriction to finite compact first levels, as in SC8.

Dirichlet/Neumann bracketing at active endpoints (including cuts at parent of each frontier edge) now gives |N(k)-(k/pi) sum_active L| <= #active. No count approximation other than this explicitly bounded error. Select a path with independent child probabilities a and 1-a, so probability of visiting any edge equals its length. Write S_j=sum_{i<=j} X_i, X_i in {-log a,-log(1-a)} with those probabilities; length=exp(-S_j). Define tau=first j>=1 with S_j>log(1/b)=t, strict as in frontier definition. Then sum_active L=E(tau-1). Since increments bounded above and below by positive constants, tau bounded deterministically for fixed t>0. Summing conditional expectations E[X_i 1_{tau>=i}]=H P(tau>=i) gives E S_tau=H E tau (no unbounded optional stopping issue). Overshoot 0<S_tau-t<=-log m, so E tau=t/H+O_a(1). Insert into bracketing to obtain result.

This shows that the coefficient of logarithmic spectral density changes with **branching entropy**, even when total length per generation and wave speed are unchanged. Balanced H=log 2 gives SC8 exactly. Golden split a=phi^(-2) and 1-a=phi^(-1) has no special role in this derivation. Physical angular frequency omega=c_wave k/ell0, c_wave=sqrt(F/mu). Dimensionally the leading count is (omega ell0/c_wave) log(omega ell0/c_wave)/(pi H). A finite fixed-depth tree eventually has ordinary linear Weyl law; logarithmic count refers only to infinite growing idealization/intermediate bands. Infinite mass/length at uniform material density remains a real obstruction to a literal infinite finite-mass device. No connection to RH follows from the counting law.

### Independent finite frequency method and controls

For finite depth with Dirichlet leaves, the quadratic form q-k^2 mass decomposes at non-Dirichlet edge poles into a Dirichlet-edge sector plus the unique edge Helmholtz solutions interpolating vertex values. Cross terms vanish by integration by parts. Count negative edge eigenvalues via floor(kL/pi) away from poles. On free vertices the remaining real symmetric Dirichlet-to-Neumann form divided by positive k has each edge contribution diagonal cot(kL), off-diagonal -csc(kL). Tree leaf elimination is a congruence, counting negative pivots; at an internal node with accumulated child contribution d the parent correction is cot-csc^2/(d+cot)=(cot*d-1)/(d+cot). Add root sign. This computes the number below k in exact arithmetic away from poles/zero pivots, with no spatial mesh. Floating-point bisection is not an interval enclosure or certified gap calculation. At finite depths 10 and 12, test k=35.2,70.4,140.8 and reconstruct all eigenfrequencies to the nominal 2e-8 bisection width; count monotonicity asserted at each recursion. Twenty interval checks use the exact total-length-1 Dirichlet-Dirichlet line (depth 1, degree-2 root), three balanced count checks compare prior SC8 independent FEM. Each case verifies level length and count monotonicity in depth. Seven independently specified models: symmetric, golden, two non-golden fixed splits, and three random independent per-parent splits in [.35,.65], all exactly conserve parent length. Same local wave law; no zeta data, target-fitting, or assumed arithmetic lengths.

Executed twice in local JS runtime; complete reproducible code below (Node/ES2020). Numerical uncertainty: depth drift reported, fixed near-gap threshold 1e-6, random seeds are descriptive controls not a statistical confidence interval. Exact coincidences are not proven by floating-point proximity. Adjacent gap ratio excludes pairs of gaps both <=1e-6; consequently balanced ratio is not directly comparable to nondegenerate spectra. No CI or lab execution asserted.

```js
function experiment(){
 const kmax=140.8, cuts=[35.2,70.4,140.8], depth=12, eps=2e-8;
 function lengths(D,a,seed=0){
  const L=new Float64Array(2**(D+1)); L[1]=1;
  let s=seed>>>0;
  for(let i=1;i<2**D;i++){
   let x=a;
   if(seed){s=(Math.imul(s,1664525)+1013904223)>>>0; x=.35+.3*(s/2**32);}
   L[2*i]=L[i]*x;L[2*i+1]=L[i]*(1-x);
  }return L;
 }
 function counter(L){
  const diag=new Float64Array(L.length/2);
  return k=>{
   if(k<=0)return 0;
   diag.fill(0);let n=0;
   for(let i=L.length-1;i>=2;i--){
    let x=k*L[i], sn=Math.sin(x), ct=Math.cos(x)/sn;
    if(Math.abs(sn)<1e-14)throw Error("edge pole: "+k);
    n+=Math.floor(x/Math.PI);
    if(i<diag.length){
     let p=diag[i]+ct;
     if(Math.abs(p)<1e-15)throw Error("pivot: "+k);
     n+=+(p<0);
     diag[i>>1]+=(ct*diag[i]-1)/p;
    }else diag[i>>1]+=ct;
   }return n+(diag[1]<0?1:0);
  }
 }
 function spectrum(N,K){
  const out=[];
  function rec(a,b,na,nb){
   if(na===nb)return;
   if(b-a<eps){for(let j=na;j<nb;j++)out.push((a+b)/2);return}
   const m=(a+b)/2,n=N(m);
   if(n<na||n>nb)throw Error("nonmonotone count "+[a,m,b,na,n,nb]);
   rec(a,m,na,n);rec(m,b,n,nb);
  }
  rec(0,K,0,N(K));return out;
 }
 function stats(arr){
  const gaps=arr.slice(1).map((x,i)=>x-arr[i]),gaps2=gaps.filter(x=>x>1e-6);
  const ratios=gaps.slice(1).map((x,i)=>Math.max(x,gaps[i])>1e-6?Math.min(x,gaps[i])/Math.max(x,gaps[i]):null).filter(x=>x!==null);
  return {modes:arr.length,distinct_at_1e_6:arr.length-gaps.length+gaps2.length,near_zero_gaps:gaps.length-gaps2.length,mean_gap_ratio:ratios.reduce((s,x)=>s+x,0)/ratios.length,ratio_sample:ratios.length};
 }
 let controls=0;for(let a of [.5,.3819660112501051,.4,.61]){const N=counter(lengths(1,a));for(let k of [1,3.2,6.4,9.5,24.4]){if(N(k)!==Math.floor(k/Math.PI))throw Error("interval control");controls++}}
 const prior=counter(lengths(depth,.5));for(let i=0;i<cuts.length;i++){if(prior(cuts[i])!==[47,116,276][i])throw Error("SC8 mismatch");controls++}
 const cases=[];
 for(let [name,a,seed] of [["balanced",.5,0],["golden_split",(3-Math.sqrt(5))/2,0],["nongolden_0.4",.4,0],["nongolden_0.35",.35,0],["random_1",.5,991],["random_2",.5,7823],["random_3",.5,20261201]]){
  let L=lengths(depth,a,seed),N=counter(L),Nshort=counter(lengths(depth-2,a,seed));
  let arr=spectrum(N,kmax), short=spectrum(Nshort,kmax);
  let count=cuts.map(k=>N(k)),countShort=cuts.map(k=>Nshort(k));
  let levelErr=0;for(let d=1;d<=depth;d++){let sum=0;for(let i=2**d;i<2**(d+1);i++)sum+=L[i];levelErr=Math.max(levelErr,Math.abs(sum-1))}
  if(levelErr>1e-12||count.some((x,i)=>x<countShort[i]))throw Error("geometry/depth");
  let drift=arr.length===short.length?Math.max(...arr.map((x,i)=>Math.abs(x-short[i]))):null;
  let H=-a*Math.log(a)-(1-a)*Math.log(1-a);
  cases.push({name,a,seed,counts:count,counts_D10:countShort,levelErr,stats_D12:stats(arr),stats_D10:stats(short),max_depth_frequency_shift:drift,entropy:seed?null:H,leading_ratio:seed?null:count.at(-1)/(kmax*Math.log(kmax)/(Math.PI*H))});
 }
 return {kmax,depth,eps,controls,cases};
}
console.log(JSON.stringify(experiment(),null,2));
```

Actual output (second execution):
```json
{
  "kmax": 140.8,
  "depth": 12,
  "eps": 2e-8,
  "controls": 23,
  "cases": [
    {
      "name": "balanced",
      "a": 0.5,
      "seed": 0,
      "counts": [
        47,
        116,
        276
      ],
      "counts_D10": [
        47,
        116,
        276
      ],
      "levelErr": 0,
      "stats_D12": {
        "modes": 276,
        "distinct_at_1e_6": 128,
        "near_zero_gaps": 148,
        "mean_gap_ratio": 0.3156692287985194,
        "ratio_sample": 166
      },
      "stats_D10": {
        "modes": 276,
        "distinct_at_1e_6": 128,
        "near_zero_gaps": 148,
        "mean_gap_ratio": 0.3157501338893411,
        "ratio_sample": 166
      },
      "max_depth_frequency_shift": 0.3627193793654442,
      "entropy": 0.6931471805599453,
      "leading_ratio": 0.8627996580141669
    },
    {
      "name": "golden_split",
      "a": 0.3819660112501051,
      "seed": 0,
      "counts": [
        43,
        116,
        272
      ],
      "counts_D10": [
        43,
        116,
        272
      ],
      "levelErr": 1.3766765505351941e-14,
      "stats_D12": {
        "modes": 272,
        "distinct_at_1e_6": 271,
        "near_zero_gaps": 1,
        "mean_gap_ratio": 0.4120674986504325,
        "ratio_sample": 270
      },
      "stats_D10": {
        "modes": 272,
        "distinct_at_1e_6": 271,
        "near_zero_gaps": 1,
        "mean_gap_ratio": 0.41948448331721455,
        "ratio_sample": 270
      },
      "max_depth_frequency_shift": 0.8639989629386946,
      "entropy": 0.6650183864440036,
      "leading_ratio": 0.8157892498695941
    },
    {
      "name": "nongolden_0.4",
      "a": 0.4,
      "seed": 0,
      "counts": [
        44,
        117,
        274
      ],
      "counts_D10": [
        44,
        117,
        272
      ],
      "levelErr": 1.3100631690576847e-14,
      "stats_D12": {
        "modes": 274,
        "distinct_at_1e_6": 274,
        "near_zero_gaps": 0,
        "mean_gap_ratio": 0.5480435784571289,
        "ratio_sample": 272
      },
      "stats_D10": {
        "modes": 272,
        "distinct_at_1e_6": 272,
        "near_zero_gaps": 0,
        "mean_gap_ratio": 0.5302557066885903,
        "ratio_sample": 270
      },
      "max_depth_frequency_shift": null,
      "entropy": 0.6730116670092565,
      "leading_ratio": 0.831665291272806
    },
    {
      "name": "nongolden_0.35",
      "a": 0.35,
      "seed": 0,
      "counts": [
        49,
        119,
        280
      ],
      "counts_D10": [
        49,
        119,
        279
      ],
      "levelErr": 9.769962616701378e-15,
      "stats_D12": {
        "modes": 280,
        "distinct_at_1e_6": 280,
        "near_zero_gaps": 0,
        "mean_gap_ratio": 0.5424215255306564,
        "ratio_sample": 278
      },
      "stats_D10": {
        "modes": 279,
        "distinct_at_1e_6": 279,
        "near_zero_gaps": 0,
        "mean_gap_ratio": 0.5345132812184779,
        "ratio_sample": 277
      },
      "max_depth_frequency_shift": null,
      "entropy": 0.6474466390346325,
      "leading_ratio": 0.8175935059680466
    },
    {
      "name": "random_1",
      "a": 0.5,
      "seed": 991,
      "counts": [
        45,
        112,
        268
      ],
      "counts_D10": [
        45,
        112,
        267
      ],
      "levelErr": 2.1094237467877974e-15,
      "stats_D12": {
        "modes": 268,
        "distinct_at_1e_6": 268,
        "near_zero_gaps": 0,
        "mean_gap_ratio": 0.5488786288429862,
        "ratio_sample": 266
      },
      "stats_D10": {
        "modes": 267,
        "distinct_at_1e_6": 267,
        "near_zero_gaps": 0,
        "mean_gap_ratio": 0.5432182335809428,
        "ratio_sample": 265
      },
      "max_depth_frequency_shift": null,
      "entropy": null,
      "leading_ratio": null
    },
    {
      "name": "random_2",
      "a": 0.5,
      "seed": 7823,
      "counts": [
        45,
        113,
        271
      ],
      "counts_D10": [
        45,
        113,
        271
      ],
      "levelErr": 1.1102230246251565e-15,
      "stats_D12": {
        "modes": 271,
        "distinct_at_1e_6": 271,
        "near_zero_gaps": 0,
        "mean_gap_ratio": 0.5161967026651457,
        "ratio_sample": 269
      },
      "stats_D10": {
        "modes": 271,
        "distinct_at_1e_6": 271,
        "near_zero_gaps": 0,
        "mean_gap_ratio": 0.5109194959007248,
        "ratio_sample": 269
      },
      "max_depth_frequency_shift": 0.5960368365049931,
      "entropy": null,
      "leading_ratio": null
    },
    {
      "name": "random_3",
      "a": 0.5,
      "seed": 20261201,
      "counts": [
        46,
        112,
        270
      ],
      "counts_D10": [
        46,
        112,
        270
      ],
      "levelErr": 1.3322676295501878e-15,
      "stats_D12": {
        "modes": 270,
        "distinct_at_1e_6": 270,
        "near_zero_gaps": 0,
        "mean_gap_ratio": 0.526693924324962,
        "ratio_sample": 268
      },
      "stats_D10": {
        "modes": 270,
        "distinct_at_1e_6": 270,
        "near_zero_gaps": 0,
        "mean_gap_ratio": 0.5126526335202879,
        "ratio_sample": 268
      },
      "max_depth_frequency_shift": 0.4356513351202693,
      "entropy": null,
      "leading_ratio": null
    }
  ]
}
```

### Interpretation and handoff

At depth 12, balanced count 276 with 148 near-zero gaps; golden split 272 with one, and both non-golden fixed splits and all three random controls have zero at this threshold. Splitting is therefore not unique to golden geometry. Golden adjacent-gap ratio ~0.412, non-golden ~0.542–0.548, random ~0.516–0.549. No comparison with zeta zeros was made and no universal spacing inference is warranted: depth shift up to ~0.864 where equal counts, and some cases gain modes from depth 10 to 12. The spectral count theorem is exact asymptotically for fixed a; finite ratios merely illustrate it. Physical test: manufacture equal-level-length wave networks with two different split fractions, identical tension and mass density, compare integrated counts in a widening intermediate band with independently calibrated wave speed; the normalized coefficient should approach 1/(pi H) if this idealization applies. Measure linewidth before using gap statistics. The result establishes a generic geometrical alternative to an arithmetic explanation of k log k density, not a new fundamental physical law or a decisive falsification of all RH-inspired physical models. Internal analytic result with independent audit pending; numerical receipts executed, empirical identification open. No reason for routine user notification.

RESUME HERE: distinguish the entropy-controlled count from actual local excitation spectral weight. Compute root-driven and bulk-driven modal response for split trees with conservative material normalization; compare total count to visible modes and test whether a finite-energy excitation can sample the logarithmic density, using non-golden and randomized controls. No competing queue. Manager may independently audit the frontier gap and stopping-time coefficient. Previous research, BOARD, physical gates, and workflows untouched.


## SC10 — finite-material-mass logarithmic spectrum and distributed observability (2026-12-01)

Manager handoff P-M4, BOARD blob 0518986a9902be448477ca10f61f3b86c1d25380; AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c, own SC9 commit eea81fc1bbfb8ca0cc3d354ecdfb6fbe85f3ee89, CERTIFICATION C10 blob 662403625d59ac482a609e59f7b1b1bd9c053507 read. C10 already establishes exact root-darkness in the balanced tree and is assigned activation of root residues under symmetry breaking. Here we instead remove SC9's infinite-material-mass limitation and bound spatially distributed prefix spectral mass, for arbitrary fixed sibling asymmetry; no root-residue computation or duplicate C10. The integration lane's finite-mass resonator populations are a separate system. Current user corrections and conversation used; earlier raw chat records unavailable. No change to BOARD, workflows, physical gates or prior work.

### 1. Conservative tapered waveguide, finite total material mass without changing optical length

Maintain the SC9 metric binary tree, with parent length L producing aL and (1-a)L, 0<a<1, dimensionless root length unit 1. Write r=max(a,1-a), H=-a log(a)-(1-a)log(1-a). On generation j>=1 introduce an independently specified taper w_j=q^j with r<q<1. A string realization has mass per length mu_j=mu_0 w_j and tension F_j=F_0 w_j (constant stress at constant material density); scalar transmission line/acoustic analogues have proportional spatial and inertial quadratic weights. Local wave speed c=sqrt(F_0/mu_0) is unchanged. Weighted Kirchhoff junctions, continuous displacement, free root, fixed leaves; ideal infinite model is closure of compactly supported continuous edge functions with this energy. Mechanical junctions may require external structural supports; the model does not include their mass, nonideal junctions, fabrication limits or damping.

In length units ell_0 and time ell_0/c the positive energy is E=1/2 sum_e w_j integral_e (u_t^2+u_x^2) dx. Edge equation u_tt=u_xx. At each vertex the boundary power sum equals u_t sum_e w_j outward derivative =0. Fixed leaves supply no power and free root has zero flux; finite model energy conserved and positive self-adjoint form realization gives conservative evolution for finite-energy data in the infinite idealization.

Unweighted length per level remains 1, so total wave-carrying material mass M=mu_0 ell_0 sum_{j>=1}q^j=mu_0 ell_0 q/(1-q), **finite**. Tension-weighted length has the same convergence. Finite mass here does not mean finite total unweighted geometric length, finite number of junctions, finite apparatus size in 3D, or nonzero minimum cross section.

Exact weighted tail estimate: for a frontier subtree beginning with length L and weight w, descendants at relative depth j have length <=L r^j and weight w q^j. A ray beginning at x on such an edge has total remaining resistance integral dx/w_e <= (L/w)(r/q)^j/(1-r/q). For compactly supported u, weighted Cauchy-Schwarz on the ray gives |u(x)|^2 at most this resistance times the descendant subtree derivative energy. Integrate over its starting edge with weighted measure at most w q^j L r^j; sum the disjoint subtrees at level j; then sum j. Extend by closure. Therefore

||u||_weighted^2 <= L^2 / [(1-r/q)(1-r^2)] * Q[u],

where Q=sum w_e integral |u'|^2. In particular uniform tail compactness follows since L<=r^j; finite prefix form embedding is compact. The same estimate holds for fixed finite leaves. This condition is sufficient, not a proof that q<=r fails.

Use SC9's frontier length b=c_*/k, fixed c_*<sqrt((1-r/q)(1-r^2)). Frontier subtrees have no modes below k; each active interval has constant positive w and its decoupled Dirichlet/Neumann eigenfrequencies are independent of w. As in SC9, the number of active edges is O_a(k), and their total **unweighted** length is E(tau-1)=log(k)/H+O_(a,q)(1), by length-weighted stopping paths. Dirichlet/Neumann form bracketing therefore gives

**N(k)=k log(k)/(pi H)+O_(a,q)(k), with total material mass mu_0 ell_0 q/(1-q)<infinity.**

Here k=omega ell_0/c, dimensionless. The result preserves the leading logarithmic coefficient under tapering and removes the necessity of divergent material mass in this ideal metric-tree mechanism. It does not establish a fundamental law of nature, an arithmetic spectrum, or literature novelty. Infinite taper and endpoint conditions remain substantive physical idealizations. A fixed finite depth has ordinary linear high-frequency Weyl growth; the logarithmic law applies in the infinite idealization or an intermediate window of increasingly deep samples.

### 2. Rigorous mass-normalized spatial accessibility bound, not just pole counting

Let A be the nonnegative weighted Laplacian and P_J multiplication by the characteristic function of the first J levels, a projection in L²(weighted length). Let E_k=1_[0,k²](A), and normalized eigenmodes u_n. The measurable spatial modal norm summed over those modes is

S_J(k)=Tr(P_J E_k P_J)=sum_{k_n<=k} integral_prefix w |u_n|² dx.

It is the summed coupling power of an orthonormal complete set of mass-weighted velocity-source channels confined to the prefix, or integrated local mode intensity. A finite-energy initial velocity g has total modal coupling sum ||g||² by Parseval; point impulse is not a finite-energy source. Do not equate pole count to coupling power. A finite set of normalized orthonormal drive profiles in the prefix has total band-integrated power at most S_J(k); nonorthonormal channels require their frame bound.

Spectral calculus gives E_k <= 2k²(A+k²)^(-1). Decouple every edge with free Neumann endpoints: this enlarges the form domain while retaining its value on continuous functions, hence (A+k²)^(-1) <= (A_N+k²)^(-1) in quadratic form order. Compress by P_J and trace; the prefix resolvent of the decoupled operator is a finite sum of Neumann interval resolvents (no global trace-class assumption needed). For each edge length L, sum over n>=0 of [k²+(pi*n/L)^2]^(-1) <= 1/k²+L/(2k) by a monotone integral. Consequently

**S_J(k) <= 2*#prefix_edges + k*J; S_J(k)/N(k)=O_(a,q,J)(1/log k) -> 0.**

Holds irrespective of golden vs non-golden splitting, symmetry-darkness or exact degeneracy (trace basis-independent). The prefix contains fraction 1-q^J of the entire material mass, arbitrarily close to one for fixed large J. For any fixed eta>0, the fraction of modes below k with prefix norm squared >=eta is <=S_J(k)/(eta N(k))->0. Thus in this infinite idealization a fixed finite prefix, even one containing almost all material, cannot carry an order-one mean mass-normalized intensity of the logarithmically numerous high-frequency modes. The prediction is about averaged mode shapes and finite-energy drive strength, not absence of weak observable poles or a universal impossibility of detecting them. A growing spatially distributed measurement region, sufficiently fine resolution and calibrated force profiles can evade the fixed-prefix restriction. No statement about all nonlinear or nonlocal observables.

### 3. Executed mesh-free numerical diagnostics

Nine configurations, depth 14/16, five k thresholds each, plus 6 deeper comparisons at depth 16/18. Compare uniform material, two tapers, golden and non-golden asymmetric splits, two seeded independent per-parent split controls, and non-length-conserving r=.4,.6 power controls (all tapered controls have finite limiting wave-carrying mass, with total mass ratio per generation 2r q for these latter cases). q=.7,.85 are model choices, not fitted to arithmetic. No primes/zeta values in generator. Each eigenvalue count uses SC9 form inertia with weight w multiplying each edge contribution. At regular k the interior Dirichlet poles count floor(kL/pi). Real Schur parent contribution after eliminating a child with accumulated d is w*(cot(kL)*d-w)/(d+w*cot(kL)). Counts are strict below k, and equal to non-strict when k is not an eigenfrequency. Root and edge pivot safeguards run; no interval-certified rounding bounds.

Additionally compute exact continuum prefix resolvent trace at negative spectral parameter -k², not a mode fit or a root residue. On each edge Dirichlet resolvent trace is (x coth x-1)/(2k²), x=kL. Vertex form divided by k has diagonal w*coth x, off-diagonal -w*csch x. Eliminate positive pivots p=d+w*coth x with stable parent correction w*(coth(x)*d+w)/p. For inverse of this vertex form, covariance diagonal C_i=1/p_i+(w*csch(x)/p_i)² C_parent, off-diagonal C_i,parent=(w*csch(x)/p_i)C_parent. Fixed leaves have zero covariance. Harmonic interpolation profiles are sinh(ky)/sinh(kL) and sinh(k(L-y))/sinh(kL). Their squared integrals I=(coth x-x*csch² x)/(2k) and product integral X=(x*coth x-1)csch x/(2k). Edge trace adds w/k*[I(C_i+C_parent)+2X C_i,parent] to Dirichlet trace. Follows from orthogonal resolvent-form decomposition into zero-vertex and interpolated sectors, not approximate quadrature. Hence 2k² trace_prefix/N is a computable upper bound on S_J/N in exact arithmetic, not the actual eigenmode fraction. Values >1 are merely noninformative bounds. Twenty-four independently exact constant-weight interval tests compare both count and resolvent trace to a single Dirichlet line of total length 1. All run, plus mass, depth monotonicity and trace bounds. Two local JS runs; second includes deeper cases and root-pivot check. Depth changes quantify finite-size sensitivity; controls are deterministic/descriptive, not statistical uncertainty or empirical validation.

Reproducible code, Node/ES2020:

```js
function experiment(){
 const ks=[70.4,140.8,281.6,563.2,1126.4], D=16;
 function tree(D,a,q,seed=0,fixedRatio=null){
  const n=2**(D+1),L=new Float64Array(n),W=new Float64Array(n);
  L[1]=W[1]=1;let s=seed>>>0;
  for(let i=1;i<2**D;i++){
   let z=a;
   if(seed){s=(Math.imul(s,1664525)+1013904223)>>>0;z=.35+.3*s/4294967296}
   L[2*i]=L[i]*(fixedRatio??z);L[2*i+1]=L[i]*(fixedRatio??(1-z));W[2*i]=W[2*i+1]=q*W[i];
  }return {L,W,D};
 }
 function count(t,k){
  const {L,W}=t, n=L.length, d=new Float64Array(n/2); let v=0;
  for(let i=n-1;i>=2;i--){
   const x=k*L[i],s=Math.sin(x),w=W[i],c=Math.cos(x)/s;
   if(Math.abs(s)<1e-13)throw Error("edge pole "+i+" "+k);
   v+=Math.floor(x/Math.PI);
   if(i<n/2){const p=d[i]+w*c;if(Math.abs(p)<1e-13)throw Error("pivot "+i+" "+k);
    v+=+(p<0);d[i>>1]+=w*(c*d[i]-w)/p;
   }else d[i>>1]+=w*c;
  }if(Math.abs(d[1])<1e-13)throw Error("root pivot");return v+(d[1]<0?1:0);
 }
 function prefixTrace(t,k,J){
  const {L,W}=t,n=L.length, m=n/2, d=new Float64Array(m), piv=new Float64Array(m), ratio=new Float64Array(m);
  for(let i=n-1;i>=2;i--){
   const x=k*L[i],c=1/Math.tanh(x),w=W[i];
   if(i<m){const p=d[i]+w*c, e=2*Math.exp(-x)/(-Math.expm1(-2*x));piv[i]=p;ratio[i]=w*e/p;d[i>>1]+=w*(c*d[i]+w)/p;}
   else d[i>>1]+=w*c;
  }
  piv[1]=d[1];const C=new Float64Array(Math.min(2**(J+1),n));
  C[1]=1/piv[1];let trace=0,totalL=0,totalM=0;
  for(let i=2;i<C.length;i++){
   const x=k*L[i],c=1/Math.tanh(x),e=2*Math.exp(-x)/(-Math.expm1(-2*x)),w=W[i];
   const cov=i<m?ratio[i]*C[i>>1]:0;
   C[i]=i<m?1/piv[i]+ratio[i]**2*C[i>>1]:0;
   const I=(c-x*e*e)/(2*k),X=(x*c-1)*e/(2*k);
   trace+=(x*c-1)/(2*k*k)+w/k*(I*(C[i]+C[i>>1])+2*X*cov);
   totalL+=L[i];totalM+=w*L[i];
  }
  const bound=(C.length-2)/k**2+totalL/(2*k);
  if(!(trace>0&&trace<=bound*(1+1e-10)))throw Error("trace bound");
  return {trace,totalL,totalM,bound};
 }
 let controls=0,maxErr=0;
 for(const a of [.35,.3819660112501051,.5,.61])for(const q of [.7,1])for(const k of [1,7.3,70.4]){
  const t=tree(1,a,q),actual=prefixTrace(t,k,1).trace, exact=(k/Math.tanh(k)-1)/(2*k*k);
  maxErr=Math.max(maxErr,Math.abs(actual-exact));if(Math.abs(actual-exact)>1e-12||count(t,k)!==Math.floor(k/Math.PI))throw Error("line control");
  controls++;
 }
 const cases=[];
 for(const [name,a,q,seed,fixedRatio] of [
 ["balanced_uniform",.5,1,0,null],["balanced_taper",.5,.7,0,null],
 ["golden_taper",(3-Math.sqrt(5))/2,.7,0,null],["golden_weaker_taper",(3-Math.sqrt(5))/2,.85,0,null],
 ["nongolden_0.35",.35,.7,0,null],["random_991",.5,.7,991,null],["random_7823",.5,.7,7823,null],
 ["subcritical_power",.5,.7,0,.4],["supercritical_power",.5,.7,0,.6]]){
  const t=tree(D,a,q,seed,fixedRatio),short=tree(D-2,a,q,seed,fixedRatio);
  let mass=0;for(let i=2;i<t.L.length;i++)mass+=t.L[i]*t.W[i];
  const b=q*(fixedRatio===null?1:2*fixedRatio),exactMass=b===1?D:b*(1-b**D)/(1-b);
  if(Math.abs(mass-exactMass)>1e-9)throw Error("mass");
  const rows=ks.map(k=>{
   const N=count(t,k),Nshort=count(short,k);if(N<Nshort)throw Error("depth monotonic");
   const T=prefixTrace(t,k,1),T3=prefixTrace(t,k,3);
   if(T3.trace<T.trace)throw Error("prefix monotonic");
   return {k,N,Nshort,root_edges_cap:2*k*k*T.trace/N,three_levels_cap:2*k*k*T3.trace/N,first_mass:T.totalM,three_mass:T3.totalM};
  });
  cases.push({name,q,a,seed,fixedRatio,mass,limitMass:b<1?b/(1-b):null,rows});
 }
 const high=[];
 for(const [name,a] of [["balanced",.5],["golden",(3-Math.sqrt(5))/2],["nongolden",.35]]){
  const q=.7,t=tree(18,a,q),short=tree(16,a,q);
  for(const k of [2252.8,4505.6]){
   const N=count(t,k),Nshort=count(short,k);if(N<Nshort)throw Error("depth monotonic high");
   const T=prefixTrace(t,k,1),T3=prefixTrace(t,k,3);
   if(T3.trace<T.trace)throw Error("prefix monotonic high");
   high.push({name,k,N,Nshort,root_edges_cap:2*k*k*T.trace/N,three_levels_cap:2*k*k*T3.trace/N});
  }
 }
 return {D,controls,maxErr,cases,high};
}
console.log(JSON.stringify(experiment(),null,2));
```

Actual second execution:

```json
{
  "D": 16,
  "controls": 24,
  "maxErr": 1.1102230246251565e-16,
  "cases": [
    {
      "name": "balanced_uniform",
      "q": 1,
      "a": 0.5,
      "seed": 0,
      "fixedRatio": null,
      "mass": 16,
      "limitMass": null,
      "rows": [
        {
          "k": 70.4,
          "N": 116,
          "Nshort": 116,
          "root_edges_cap": 0.6040229885057472,
          "three_levels_cap": 1.7833317772606856,
          "first_mass": 1,
          "three_mass": 3
        },
        {
          "k": 140.8,
          "N": 276,
          "Nshort": 276,
          "root_edges_cap": 0.5089371980676328,
          "three_levels_cap": 1.5147342994193296,
          "first_mass": 1,
          "three_mass": 3
        },
        {
          "k": 281.6,
          "N": 642,
          "Nshort": 642,
          "root_edges_cap": 0.438110072689512,
          "three_levels_cap": 1.309138110072689,
          "first_mass": 1,
          "three_mass": 3
        },
        {
          "k": 563.2,
          "N": 1463,
          "Nshort": 1463,
          "root_edges_cap": 0.3847345636819321,
          "three_levels_cap": 1.1519252677147407,
          "first_mass": 1,
          "three_mass": 3
        },
        {
          "k": 1126.4,
          "N": 3284,
          "Nshort": 3284,
          "root_edges_cap": 0.3428948436865611,
          "three_levels_cap": 1.0276695087291927,
          "first_mass": 1,
          "three_mass": 3
        }
      ]
    },
    {
      "name": "balanced_taper",
      "q": 0.7,
      "a": 0.5,
      "seed": 0,
      "fixedRatio": null,
      "mass": 2.3255789828757814,
      "limitMass": 2.333333333333333,
      "rows": [
        {
          "k": 70.4,
          "N": 118,
          "Nshort": 118,
          "root_edges_cap": 0.5951977401129945,
          "three_levels_cap": 1.7587562243629542,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 140.8,
          "N": 281,
          "Nshort": 281,
          "root_edges_cap": 0.5004744958481614,
          "three_levels_cap": 1.4901542110982384,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 281.6,
          "N": 650,
          "Nshort": 650,
          "root_edges_cap": 0.432974358974359,
          "three_levels_cap": 1.2940512820512822,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 563.2,
          "N": 1480,
          "Nshort": 1480,
          "root_edges_cap": 0.3804279279279279,
          "three_levels_cap": 1.1391441441441439,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 1126.4,
          "N": 3318,
          "Nshort": 3318,
          "root_edges_cap": 0.3394313843680932,
          "three_levels_cap": 1.0173397629093828,
          "first_mass": 0.7,
          "three_mass": 1.533
        }
      ]
    },
    {
      "name": "golden_taper",
      "q": 0.7,
      "a": 0.3819660112501051,
      "seed": 0,
      "fixedRatio": null,
      "mass": 2.3255789828688,
      "limitMass": 2.333333333333333,
      "rows": [
        {
          "k": 70.4,
          "N": 119,
          "Nshort": 119,
          "root_edges_cap": 0.5901960784309647,
          "three_levels_cap": 1.7439366995731473,
          "first_mass": 0.7,
          "three_mass": 1.5330000000000001
        },
        {
          "k": 140.8,
          "N": 295,
          "Nshort": 295,
          "root_edges_cap": 0.4767231638418079,
          "three_levels_cap": 1.419434609553638,
          "first_mass": 0.7,
          "three_mass": 1.5330000000000001
        },
        {
          "k": 281.6,
          "N": 660,
          "Nshort": 660,
          "root_edges_cap": 0.4264141414141414,
          "three_levels_cap": 1.2744444440594542,
          "first_mass": 0.7,
          "three_mass": 1.5330000000000001
        },
        {
          "k": 563.2,
          "N": 1502,
          "Nshort": 1496,
          "root_edges_cap": 0.37485574789169995,
          "three_levels_cap": 1.1224589436307135,
          "first_mass": 0.7,
          "three_mass": 1.5330000000000001
        },
        {
          "k": 1126.4,
          "N": 3434,
          "Nshort": 3427,
          "root_edges_cap": 0.32796544360318386,
          "three_levels_cap": 0.9829741797709184,
          "first_mass": 0.7,
          "three_mass": 1.5330000000000001
        }
      ]
    },
    {
      "name": "golden_weaker_taper",
      "q": 0.85,
      "a": 0.3819660112501051,
      "seed": 0,
      "fixedRatio": null,
      "mass": 5.24591051133109,
      "limitMass": 5.666666666666666,
      "rows": [
        {
          "k": 70.4,
          "N": 118,
          "Nshort": 118,
          "root_edges_cap": 0.5944130571243076,
          "three_levels_cap": 1.7555623318442677,
          "first_mass": 0.8499999999999999,
          "three_mass": 2.1866249999999994
        },
        {
          "k": 140.8,
          "N": 273,
          "Nshort": 273,
          "root_edges_cap": 0.5148012481345815,
          "three_levels_cap": 1.5324644036451702,
          "first_mass": 0.8499999999999999,
          "three_mass": 2.1866249999999994
        },
        {
          "k": 281.6,
          "N": 657,
          "Nshort": 657,
          "root_edges_cap": 0.4282203055414624,
          "three_levels_cap": 1.279700095257166,
          "first_mass": 0.8499999999999999,
          "three_mass": 2.1866249999999994
        },
        {
          "k": 563.2,
          "N": 1478,
          "Nshort": 1478,
          "root_edges_cap": 0.3808800681601764,
          "three_levels_cap": 1.1404350223024093,
          "first_mass": 0.8499999999999999,
          "three_mass": 2.1866249999999994
        },
        {
          "k": 1126.4,
          "N": 3366,
          "Nshort": 3365,
          "root_edges_cap": 0.33456349992297707,
          "three_levels_cap": 1.0027222112189431,
          "first_mass": 0.8499999999999999,
          "three_mass": 2.1866249999999994
        }
      ]
    },
    {
      "name": "nongolden_0.35",
      "q": 0.7,
      "a": 0.35,
      "seed": 0,
      "fixedRatio": null,
      "mass": 2.3255789828613236,
      "limitMass": 2.333333333333333,
      "rows": [
        {
          "k": 70.4,
          "N": 121,
          "Nshort": 121,
          "root_edges_cap": 0.5804407713390319,
          "three_levels_cap": 1.7150263562680506,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 140.8,
          "N": 296,
          "Nshort": 296,
          "root_edges_cap": 0.47511261261261256,
          "three_levels_cap": 1.4146366120045144,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 281.6,
          "N": 686,
          "Nshort": 686,
          "root_edges_cap": 0.41025267249757047,
          "three_levels_cap": 1.2261418720579307,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 563.2,
          "N": 1558,
          "Nshort": 1556,
          "root_edges_cap": 0.3613821138211382,
          "three_levels_cap": 1.0821138211370236,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 1126.4,
          "N": 3465,
          "Nshort": 3464,
          "root_edges_cap": 0.32503126503126506,
          "three_levels_cap": 0.9741798941798941,
          "first_mass": 0.7,
          "three_mass": 1.533
        }
      ]
    },
    {
      "name": "random_991",
      "q": 0.7,
      "a": 0.5,
      "seed": 991,
      "fixedRatio": null,
      "mass": 2.3255789828671327,
      "limitMass": 2.333333333333333,
      "rows": [
        {
          "k": 70.4,
          "N": 116,
          "Nshort": 116,
          "root_edges_cap": 0.6054597701149425,
          "three_levels_cap": 1.7890776220824063,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 140.8,
          "N": 276,
          "Nshort": 276,
          "root_edges_cap": 0.5095410628019325,
          "three_levels_cap": 1.5171497572637076,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 281.6,
          "N": 645,
          "Nshort": 644,
          "root_edges_cap": 0.4363307493540052,
          "three_levels_cap": 1.3040826873385003,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 563.2,
          "N": 1482,
          "Nshort": 1480,
          "root_edges_cap": 0.3799145299145299,
          "three_levels_cap": 1.1376068376068376,
          "first_mass": 0.7,
          "three_mass": 1.533
        },
        {
          "k": 1126.4,
          "N": 3320,
          "Nshort": 3314,
          "root_edges_cap": 0.3392269076305221,
          "three_levels_cap": 1.0167269076305223,
          "first_mass": 0.7,
          "three_mass": 1.533
        }
      ]
    },
    {
      "name": "random_7823",
      "q": 0.7,
      "a": 0.5,
      "seed": 7823,
      "fixedRatio": null,
      "mass": 2.3255789828670617,
      "limitMass": 2.333333333333333,
      "rows": [
        {
          "k": 70.4,
          "N": 118,
          "Nshort": 118,
          "root_edges_cap": 0.5951977401129795,
          "three_levels_cap": 1.7587336222399612,
          "first_mass": 0.7,
          "three_mass": 1.5330000000000001
        },
        {
          "k": 140.8,
          "N": 281,
          "Nshort": 281,
          "root_edges_cap": 0.5004744958481613,
          "three_levels_cap": 1.4901539954857168,
          "first_mass": 0.7,
          "three_mass": 1.5330000000000001
        },
        {
          "k": 281.6,
          "N": 650,
          "Nshort": 650,
          "root_edges_cap": 0.432974358974359,
          "three_levels_cap": 1.294051281936171,
          "first_mass": 0.7,
          "three_mass": 1.5330000000000001
        },
        {
          "k": 563.2,
          "N": 1489,
          "Nshort": 1488,
          "root_edges_cap": 0.378128497873293,
          "three_levels_cap": 1.132258786657712,
          "first_mass": 0.7,
          "three_mass": 1.5330000000000001
        },
        {
          "k": 1126.4,
          "N": 3337,
          "Nshort": 3327,
          "root_edges_cap": 0.33749875137348917,
          "three_levels_cap": 1.0115472979722306,
          "first_mass": 0.7,
          "three_mass": 1.5330000000000001
        }
      ]
    },
    {
      "name": "subcritical_power",
      "q": 0.7,
      "a": 0.5,
      "seed": 0,
      "fixedRatio": 0.4,
      "mass": 1.2726082187901953,
      "limitMass": 1.2727272727272725,
      "rows": [
        {
          "k": 70.4,
          "N": 47,
          "Nshort": 47,
          "root_edges_cap": 1.1947517730490784,
          "three_levels_cap": 2.8451873562190695,
          "first_mass": 0.5599999999999999,
          "three_mass": 1.049216
        },
        {
          "k": 140.8,
          "N": 105,
          "Nshort": 105,
          "root_edges_cap": 1.0711746031746032,
          "three_levels_cap": 2.582613319210219,
          "first_mass": 0.5599999999999999,
          "three_mass": 1.049216
        },
        {
          "k": 281.6,
          "N": 241,
          "Nshort": 241,
          "root_edges_cap": 0.9340802213001383,
          "three_levels_cap": 2.2656287675399818,
          "first_mass": 0.5599999999999999,
          "three_mass": 1.049216
        },
        {
          "k": 563.2,
          "N": 528,
          "Nshort": 528,
          "root_edges_cap": 0.8530176767676768,
          "three_levels_cap": 2.0751888888888885,
          "first_mass": 0.5599999999999999,
          "three_mass": 1.049216
        },
        {
          "k": 1126.4,
          "N": 1099,
          "Nshort": 1099,
          "root_edges_cap": 0.8197937518956627,
          "three_levels_cap": 1.99733042159539,
          "first_mass": 0.5599999999999999,
          "three_mass": 1.049216
        }
      ]
    },
    {
      "name": "supercritical_power",
      "q": 0.7,
      "a": 0.5,
      "seed": 0,
      "fixedRatio": 0.6,
      "mass": 4.927427098659779,
      "limitMass": 5.249999999999999,
      "rows": [
        {
          "k": 70.4,
          "N": 396,
          "Nshort": 396,
          "root_edges_cap": 0.21291245791245791,
          "three_levels_cap": 0.7672740740546177,
          "first_mass": 0.84,
          "three_mass": 2.1383039999999993
        },
        {
          "k": 140.8,
          "N": 1030,
          "Nshort": 1030,
          "root_edges_cap": 0.1638770226537217,
          "three_levels_cap": 0.593541488673139,
          "first_mass": 0.84,
          "three_mass": 2.1383039999999993
        },
        {
          "k": 281.6,
          "N": 3228,
          "Nshort": 3228,
          "root_edges_cap": 0.10463238331268071,
          "three_levels_cap": 0.37991391986782314,
          "first_mass": 0.84,
          "three_mass": 2.1383039999999993
        },
        {
          "k": 563.2,
          "N": 7619,
          "Nshort": 7616,
          "root_edges_cap": 0.08868267926674543,
          "three_levels_cap": 0.3224033250207815,
          "first_mass": 0.84,
          "three_mass": 2.1383039999999993
        },
        {
          "k": 1126.4,
          "N": 18891,
          "Nshort": 17859,
          "root_edges_cap": 0.07154270993241933,
          "three_levels_cap": 0.2602534822578653,
          "first_mass": 0.84,
          "three_mass": 2.1383039999999993
        }
      ]
    }
  ],
  "high": [
    {
      "name": "balanced",
      "k": 2252.8,
      "N": 7353,
      "Nshort": 7353,
      "root_edges_cap": 0.3063556824878735,
      "three_levels_cap": 0.9186363842422599
    },
    {
      "name": "balanced",
      "k": 4505.6,
      "N": 16139,
      "Nshort": 16139,
      "root_edges_cap": 0.2791643431026292,
      "three_levels_cap": 0.8372968172336167
    },
    {
      "name": "golden",
      "k": 2252.8,
      "N": 7446,
      "Nshort": 7446,
      "root_edges_cap": 0.3025293222311756,
      "three_levels_cap": 0.9071626824245679
    },
    {
      "name": "golden",
      "k": 4505.6,
      "N": 16767,
      "Nshort": 16729,
      "root_edges_cap": 0.2687083755790144,
      "three_levels_cap": 0.8059362636925707
    },
    {
      "name": "nongolden",
      "k": 2252.8,
      "N": 7806,
      "Nshort": 7784,
      "root_edges_cap": 0.28857716286617136,
      "three_levels_cap": 0.8653258177470321
    },
    {
      "name": "nongolden",
      "k": 4505.6,
      "N": 17106,
      "Nshort": 16970,
      "root_edges_cap": 0.2633832183639269,
      "three_levels_cap": 0.7899645348610623
    }
  ]
}
```

### Interpretation and manager handoff

At k=1126.4, balanced uniform D16 count 3284 with dimensionless mass 16; tapered q=.7 count 3318 with mass 2.325579 and limiting mass 2.333333. Golden/non-golden/random q=.7 controls count 3320–3465; all preserve total length per generation. The high-frequency prefix resolvent caps fall with k, consistent with the proven asymptotic obstruction; they are not measured mode amplitudes. Physical experimental prediction: change string cross section/tension proportionally by generation while holding speed and edge geometry fixed; the leading integrated logarithmic count should survive while total mass saturates, but intensity measured in a fixed initial region should lose relative weight as the frequency window grows. A finite apparatus only tests a finite window; junction masses, attenuation and minimum feature size can destroy it. No actual hardware or RH identification. Distinct from prior C10 root-only pole count; this is a weighted distributed spatial trace bound and finite mass construction, not a claim about pole visibility after perturbation.

Status: exact internal model derivation (independent audit pending), local numerical receipts, physical identification OPEN. No CI or experimental verification asserted. No substantial new fundamental physical discovery or decisive falsification of the broad RH-as-physics hypothesis, so no routine user notification.

RESUME HERE: test physical robustness of finite-mass taper to unavoidable positive junction inertia, using mass-matched taper vs constant per-junction mass controls; derive count and localization consequences without altering the independent root-residue lane. Manager may audit the weighted frontier bound and compressed resolvent inequality. Preserve all old research, prior SC9 evidence and physical gates.


## SC11 — junction inertia changes the spectral universality class (2026-12-02)

Manager P-M5 single-board assignment SC11; BOARD blob 3520c09cd7f586845a98c8ce035ad5ca864e4c39, AGENTS.md read, continuity blob 61459cfddab270c187cf628ed60b84749d290a0c, SC10 own blob 7cd68d4846c78c7130a969514edfe5ad88f00829 and previous commit 32d5e02f734e921fbd5d71686e6bffde1a01a680 read. Current conversation corrections supersede old proof objective. No older records edited, no changes to BOARD, physical gates, or workflows. Distinct from certification's root response: this is total spectral count and distributed vertex kinetic norm with independently specified positive point inertia.

### Model and exact result (independent audit pending)

Metric binary tree as SC10; child lengths aL,(1-a)L, root length scale 1, w_j=q^j, r=max(a,1-a)<q<1. String tension F_0 w_j, linear mass density mu_0 w_j; c=sqrt(F_0/mu_0), dimensionless frequency k=omega ell_0/c. At each non-root node v at the end of its incoming edge length L_v, add a point mass mu_0 ell_0 m_v, with m_v=b_v w_j L_v^beta, beta>0 and 0<b_min<=b_v<=b_max<infinity (fixed, independent of frequency). No mass at the free root. Infinite model is the closure of compactly supported continuous functions in the form plus norm, fixed leaves in finite truncations. Positive conserved energy is (dimensionless) 1/2[sum_e w_j int(u_t^2+u_x^2) dx+sum_v m_v |u_t(v)|^2]. Newton's junction equation m_v u_tt(v)=sum outward w_e u'_e(v) cancels boundary work exactly; root flux zero. Real nonnegative squared frequencies via positive form, no arithmetic terms. Finite total mass: edge contribution q/(1-q), node sum bounded by b_max sum_j R^j, R=q[a^beta+(1-a)^beta]. Assume R<1. With constant b_v=b, node total bR/(1-R). These are material idealizations: no minimum feature size, damping, nonideal 3D supports or finite apparatus claim.

**Theorem (idealized infinite system):**
- beta>=1: N(k)=k log(k)/(pi H)+O(k), H=-a log(a)-(1-a) log(1-a).
- 0<beta<1 with R<1: N(k)=Theta(k^d), d=2/(1+beta)>1. Moreover the average mass-normalized modal norm in the junction point masses tends to 1.
The second result applies even for arbitrarily small but fixed positive b_min. Finite material mass alone does NOT protect logarithmic spectral growth; the local inertia scaling does. No asserted universality outside this model.

Proof. For a subtree beginning at a node with incoming length L and weight w, all relative level j descendants have L_v<=L r^j, weights w q^j. Resistance from a node along a descending ray to its endpoint is at most (L_v/w_v)*(r/q)/(1-r/q); from a point on its incoming edge the bound is (L_v/w_v)/(1-r/q). For finite-support u, Cauchy-Schwarz along a ray bounds |u|^2 by resistance times descendant derivative energy. At each relative level descendant subtrees are disjoint (up to zero-measure vertices). Multiplying the vertex bound by m_v yields <= C L_v^(1+beta) times descendant energy. Integrating the edge bound against w_v dx yields <= C L_v^2 times derivative energy. Sum the geometric level bounds (r<1, beta>0), extend by closure. Thus the subtree edge norm squared <= C L^2 Q_sub and atom norm squared <= C L^(1+beta) Q_sub, where Q_sub is derivative form on descending edges (including the incoming edge if included in region). Root atom of subtree uses descendants only. Constants may depend on a,q,b_max,beta. For a fixed threshold on length, cut at the first incoming length <=B along each path, including that cut vertex's atom in its descendant subtree; no double-counting that atom. The subtree estimates imply uniform compactness of the form embedding since maximal frontier length B tends to zero and the finite prefix has compact embedding (including finite atoms).

Set s=min(2,1+beta). Use B=c_* k^(-2/s) with c_* small enough so every descendant subtree has Rayleigh quotient strictly greater than k^2. Cutting permits independent Neumann endpoints in the finite prefix, and independent zero-form vertex mass coordinates there (each adds at most one to the count). These enlarge the form domain without altering it on the original continuous functions. Conversely, Dirichlet interval modes with all vertex displacements zero are valid trial functions. The prefix consists of O_a(1/B) edges/vertices, since terminal lengths lie in [min(a,1-a)B,B], sum to 1, and a full binary tree has proportional total vertices. Its total unweighted length is log(1/B)/H+O_a(1) from SC9's length-weighted stopping-time proof (endpoint conventions change only O(1)). Thus lower/upper bracketing bounds for beta>=1 both equal k log(k)/(pi H)+O(k), using interval Dirichlet/Neumann counts kL/pi+O(1); finite vertex masses alter only the O(k) term. For beta<1 the upper bound is O(k log k + k^d)=O(k^d).

For the lower bound when beta<1, choose instead frontier scale B=C_* k^(-d) with C_* sufficiently large. At every frontier node use a piecewise linear hat equal to 1 at that node and 0 at its parent and children, zero elsewhere. Distinct frontier hats have disjoint edge interiors and distinct nonzero atom coordinates (antichain property). Energy of a hat is (w_v/L_v)[1+q/a+q/(1-a)], norm squared at least m_v>=b_min w_v L_v^beta. Thus its Rayleigh quotient <=[1+q/a+q/(1-a)]/(b_min L_v^(1+beta))<k^2 by L_v>=min(a,1-a)B and appropriate C_*. The span has the same quotient bound; number of hats >=1/B. Min-max gives N(k)>=c k^d. Bounded positive random factors do not affect the result. No assertion of an exact leading coefficient for the superlinear law, which may have log-periodic structure.

### Physical participation, not just available modes

Let P_edge denote projection onto the entire continuous string part of the mass Hilbert space, E_k the spectral projection <=k^2. For beta<1, set B=k^(-alpha) with 1<alpha<d. For every normalized eigenmode <=k^2 the total edge norm in descendant subtrees is <=C B^2 k^2 (sum disjoint subtree estimates). In the prefix use E_k<=2k^2(A+k^2)^(-1), then decouple all edges into Neumann intervals and all atoms into zero-form coordinates, as a quadratic-form enlargement. Compressed resolvent order and the elementary Neumann trace sum yield prefix EDGE trace of E_k <= 2 #prefix_edges + k length_prefix = O(k^alpha+k log k). No global trace of the fully decoupled zero coordinates is taken. Dividing by N(k) gives mean edge norm squared O(k^(alpha-d)+k log(k)/k^d + k^(2-2alpha)) ->0. Taking alpha=(d+2)/3 even gives O(k^(-2(d-1)/3)) (the log term is lower order since d>1). The complementary mean kinetic norm lies in the junction masses. This is a global statement, not a claim that any particular node has strong visibility. A finite-energy drive and a finite apparatus may sample only part of the spectral window; no root residue or damping inference.

Physical prediction: hold wave speed, geometry and total limiting added mass fixed, vary scaling of junction inertia relative to wL by changing the junction design. If measured material loading follows beta<1 rather than beta>=1, the intermediate asymptotic should change from k log k to a power k^(2/(1+beta)), and mode-shape measurements should show increased mass-normalized motion in junctions rather than strings. For fixed finite depth the ultimate large-k law is ordinary linear Weyl plus finite junction DOFs, so require increasing depth and compare a common converged window. For a finite total but arbitrarily small junction inertia with beta<1, crossover may be well beyond attainable frequencies; this is an asymptotic singular perturbation, not instantaneous destruction. A test must measure node and line masses independently; no fitted arithmetic constants.

### Executed local numerical receipt

Executed /tmp/sc11.py with OPENBLAS_NUM_THREADS=1 python, NumPy and SciPy, exit 0; second run corrected random control to a levelwise shuffle preserving total mass but not restricting each sibling pair to one high/one low mass. Such sibling-only shuffles in the first run were isomorphic and are not evidence of independent randomness. Below is equivalent to the executed second-run code (compact output formatting only). Mesh-free inertia counts from edge Dirichlet modes plus signed vertex Schur pivots of (A-k^2) form divided by k. At node j set z=d-k*m_j, pivot p=z+w cot(kL), parent contribution w*(cot(kL)*z-w)/p. For negative resolvent use z=d+k*m_j, coth and plus sign in numerator; positive pivot. Vertex inverse covariance uses ratio w*csch/p and diagonal recurrence as SC10. Atom trace contribution m_j C_j/k; continuous trace uses SC10's harmonic interpolation plus edge Dirichlet resolvent. Ratio is a RESOLVENT-WEIGHTED mean over finite model modes, not the hard-cutoff mean in the theorem. Rounding safeguards for real poles, no interval arithmetic; very short edges can suffer cancellation in hyperbolic trace formulas. FEM is an independent finite-dimensional approximation comparison, not a proof of exact frequencies. Code:

~~~python
import numpy as np
from scipy.linalg import eigh
from math import pi, log, floor

def tree(D,a,q,beta,M,seed=0):
    L=[np.array([1.])]; w=[np.array([1.])]; m=[np.array([0.])]
    R=q*(a**beta+(1-a)**beta)
    assert R<1
    c=M*(1-R)/R
    rng=np.random.default_rng(seed)
    for j in range(1,D+1):
        L.append((L[-1][:,None]*[a,1-a]).ravel()); w.append(np.full(2**j,q**j))
        z=c*w[-1]*L[-1]**beta
        if seed:
            assert a==.5
            factors=np.repeat([.5,1.5],2**(j-1)); rng.shuffle(factors); z=z*factors
        m.append(z)
    return L,w,m,R

def count(t,k,D,rootmass=0.):
    L,w,m,R=t;d=np.zeros(2**D); v=0
    for j in range(D,0,-1):
        x=k*L[j]; s=np.sin(x); assert np.min(abs(s))>1e-12
        c=np.cos(x)/s; v+=int(np.floor(x/pi).sum())
        if j==D: out=w[j]*c
        else:
            z=d-k*m[j]; p=z+w[j]*c
            assert np.min(abs(p)/(1+abs(z)+abs(w[j]*c)))>1e-14
            v+=int((p<0).sum());out=w[j]*(c*z-w[j])/p
        d=out.reshape(-1,2).sum(axis=1)
    p=d[0]-k*rootmass;assert abs(p)>1e-12
    return v+int(p<0)

def resolvent_fraction(t,k,D):
    L,w,m,_=t;d=np.zeros(2**D);piv={};rat={}
    for j in range(D,0,-1):
        x=k*L[j]; c=1/np.tanh(x); e=2*np.exp(-x)/(-np.expm1(-2*x))
        if j==D:out=w[j]*c
        else:
            z=d+k*m[j];p=z+w[j]*c;piv[j]=p;rat[j]=w[j]*e/p
            out=w[j]*(c*z+w[j])/p
        d=out.reshape(-1,2).sum(axis=1)
    C=1/d; atom=0.; edge=0.
    for j in range(1,D+1):
        x=k*L[j]; c=1/np.tanh(x);e=2*np.exp(-x)/(-np.expm1(-2*x));parent=np.repeat(C,2)
        if j<D:
            cov=rat[j]*parent; C=1/piv[j]+rat[j]**2*parent;atom+=(m[j]*C).sum()/k
        else:cov=np.zeros_like(parent);C=np.zeros_like(parent)
        I=(c-x*e*e)/(2*k); X=(x*c-1)*e/(2*k)
        edge+=((x*c-1)/(2*k*k)+w[j]/k*(I*(C+parent)+2*X*cov)).sum()
    assert atom>=0 and edge>0
    return atom/(atom+edge)

def fem(t,D,nsub):
    L,w,m,_=t;nvert=2**D-1; N=nvert+(2**(D+1)-2)*(nsub-1)
    K=np.zeros((N,N));B=np.zeros_like(K);idx=nvert
    for j in range(1,D+1):
        for i,l in enumerate(L[j]):
            node=2**j+i-1;parent=(node-1)//2; ww=w[j][i]
            ids=[parent]+list(range(idx,idx+nsub-1))+[node if j<D else -1];idx+=nsub-1
            for x,y in zip(ids[:-1],ids[1:]):
                h=l/nsub
                for s,u in enumerate([x,y]):
                    for z,v in enumerate([x,y]):
                        if u>=0 and v>=0:
                            K[u,v]+=ww/h*(1 if s==z else -1);B[u,v]+=ww*h/6*(2 if s==z else 1)
            if j<D:B[node,node]+=m[j][i]
    return np.sqrt(eigh(K,B,eigvals_only=True))

checks=0
for a in [.5,.3819660112501051,.35]:
    for k in [1.7,5.3,11.1,29.4,71.7]:
        t=tree(1,a,.7,1,0)
        assert count(t,k,1)==floor(k/pi);checks+=1
for mass in [.1,1,10]:
    t=tree(1,.5,.7,1,0)
    for k in [1.7,5.3,11.1,29.4,71.7]:
        x=k/2; n=floor(x/pi);r=x-n*pi
        expected=2*n+int(r>=pi/2 or 2*.7/np.tan(r)<k*mass)
        assert count(t,k,1,mass)==expected;checks+=1
femchecks=0
for a,q,beta in [(.5,.6,.4),(.3819660112501051,.7,.6),(.35,.7,1)]:
    t=tree(3,a,q,beta,2)
    eig=fem(t,3,24)
    for k in [3.1,7.3,12.7,19.1]:
        assert count(t,k,3)==int((eig<k).sum());femchecks+=1
print('reference checks',checks,'FEM count checks',femchecks)
ks=np.array([70.4,140.8,281.6,563.2,1126.4,2252.8,4505.6,9011.2])
for name,a,q,beta,M,seed in [
 ('zero',.5,.6,1,0,0),('local',.5,.6,1,2,0),
 ('fast',.5,.6,1.3,2,0),('slow',.5,.6,.4,2,0),
 ('slow_tiny',.5,.6,.4,.02,0),('slow_random1',.5,.6,.4,2,991),
 ('slow_random2',.5,.6,.4,2,7823),('golden_local',.3819660112501051,.7,1,2,0),
 ('golden_slow',.3819660112501051,.7,.6,2,0),('nongolden_slow',.35,.7,.6,2,0)]:
    D=19;t=tree(D,a,q,beta,M,seed);L,w,m,R=t
    actual=sum(z.sum() for z in m[1:D]);assert abs(actual-M*(1-R**(D-1)))<1e-10
    n=np.array([count(t,k,D) for k in ks]);s=np.array([count(t,k,D-2) for k in ks]);assert np.all(n>=s)
    hats=[]
    for k in ks:
        best=0
        for j in range(1,D):
            stiffness=w[j]/L[j]+(w[j+1]/L[j+1]).reshape(-1,2).sum(axis=1)
            best=max(best,int((stiffness<k*k*m[j]).sum()))
        hats.append(best)
    assert np.all(n>=hats)
    frac=[round(float(resolvent_fraction(t,k,D)),5) for k in ks[::2]]
    print(name,'atom_resolvent_fraction',frac,'R',round(R,6),'mass',round(actual,6),
          'counts',n.tolist(),'depthdelta',(n-s).tolist(),'hatlower',hats,
          'last doubling exponent',round(log(n[-1]/n[-2],2),5))
~~~

Actual second execution, 30 analytical reference checks (15 fixed-line, 15 midpoint point mass), 12 independent finite element count comparisons, 10 model configurations x 8 frequencies x 2 depths (plus four resolvent trace ratios per configuration), all assertions succeeded. Columns: R; actual interior junction mass D19; N(D19); N(D19)-N(D17); hat lower bounds; atom resolvent fractions at k=70.4,281.6,1126.4,4505.6. Exact numerical values from output, formatted:

~~~text
zero 0.6 0
N [118,281,651,1480,3318,7354,16142,35152]
delta [0,0,0,0,0,0,0,4] hats [0,0,0,0,0,0,0,0]
atom [0,0,0,0]
local 0.6 1.999797
N [168,382,855,1889,4136,8991,19416,41702]
delta [0,0,0,0,0,0,0,0] hats [32,64,128,256,512,1024,2048,4096]
atom [0.33791,0.27937,0.23635,0.20307]
fast 0.487351 1.999995
N [136,318,727,1633,3624,7967,17368,37094]
delta [0,0,0,0,0,0,0,0] hats [32,32,64,128,256,512,1024,2048]
atom [0.22393,0.14785,0.09811,0.06562]
slow 0.90943 1.63786
N [200,574,1495,3169,8744,22303,46040,160486]
delta [0,0,0,0,0,0,0,65536] hats [32,128,256,1024,2048,4096,16384,32768]
atom [0.59908,0.67406,0.73131,0.75575]
slow_tiny 0.90943 0.016379
N [118,281,653,1485,3335,7390,16792,36966]
delta [0,0,0,0,0,0,0,0] hats [2,4,8,32,64,256,512,2048]
atom [0.01941,0.0335,0.0576,0.09433]
slow_random1 0.90943 1.63786
N [199,534,1339,3475,8711,21375,56661,129855]
delta [0,0,0,5,150,210,2468,14489] hats [32,64,256,512,1024,4096,8192,32768]
atom [0.59037,0.66611,0.72415,0.74806]
slow_random2 0.90943 1.63786
N [200,530,1330,3477,8707,21451,56672,129930]
delta [0,0,0,3,140,218,2481,14466] hats [32,64,256,512,1024,4096,8192,32768]
atom [0.59031,0.66609,0.72415,0.74806]
golden_local 0.7 1.996743
N [168,337,839,1783,3759,8847,17600,42538]
delta [0,0,0,0,0,0,0,138] hats [16,26,64,99,256,386,638,1586]
atom [0.25282,0.20599,0.172,0.14576]
golden_slow 0.91738 1.576442
N [163,334,894,2160,4369,10444,25351,59516]
delta [0,0,0,0,0,0,138,4115] hats [16,26,64,163,386,1024,1586,4096]
atom [0.30601,0.3386,0.37183,0.39402]
nongolden_slow 0.913417 1.608194
N [160,383,888,2078,4916,10968,25295,56942]
delta [0,0,0,0,0,3,733,2277] hats [16,29,64,163,386,794,1586,4096]
atom [0.30804,0.339,0.3689,0.38365]
~~~

Interpretation: M=2 matches LIMITING total added masses, not finite D19 masses; slower loading leaves more mass beyond the truncation. Random controls match finite masses exactly at each level in balanced geometry. At k=4505.6, balanced local loading count 19,416, slow 46,040, zero 16,142, each count identical at D17/D19 for this sample. Weighted atom fractions 0.20307 vs 0.75575 are model diagnostics, not observed experimental participation. The slow balanced model has d=10/7; last numerical doubling ratio cannot estimate it reliably because of degeneracy and finite-depth sensitivity (e.g. 65,536 extra modes at D19 relative D17 at k=9011.2). The two randomized controls are descriptive, not a statistical confidence interval. Tiny loading illustrates crossover delay rather than a contradiction. Non-golden examples behave similarly. No primes or zeta entered the model, no empirically fitted constants, no CI or lab test. Status: exact model-internal derivation, independent audit pending; physical identification OPEN. This is a scoped robustness falsification, not evidence for or against every possible RH-as-physics mechanism, and no literature novelty claim. No routine user notification requested.

RESUME HERE: independently quantify the finite-depth crossover as a function of calibrated junction-to-edge mass ratio, and determine whether a physically realizable bounded fabrication hierarchy leaves a measurable logarithmic regime at all (compare beta=1 and beta<1 with equal finite mass, same geometry and depth). Do not duplicate certification root response. Manager may audit SC11 cut form, node mass localization estimate and random control. Previous research unchanged.


## SC12 — finite fabrication hierarchy and junction-mass crossover (2026-12-02)

Manager P-M6 board (blob db3069dbc314f467ddf9502c6384aca9370c0433), AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), continuity protocol (61459cfddab270c187cf628ed60b84749d290a0c), SC11 commit 895dc2c49fa7b4051001a879e292eb362d46c9b8 and current own blob 8b6a874eae8ba1397df4bbd4a2323d8c869d5515 read. This is the manager's finite-depth count/localization assignment, not certification's forcing lane. Explicit latest user physics-first instruction overrides older proof goals. Earlier discussion transcripts are only partially recovered through conversation and board; no earlier test imported as a fresh execution. No protected files, old project gates, schedules or BOARD changed.

### Uniform finite-depth theorem (internal derivation, audit pending)

Use the conservative SC11 binary tree, with finite depth D>=2, free root, fixed leaves, balanced split a=1/2, incoming lengths L_j=2^(-j), tension and linear density proportional to w_j=q^j, 1/2<q<1. Dimensionless k=omega ell_0/c, c=sqrt(F_0/mu_0). No node inertia at root or fixed leaves. At interior level j the point mass in units mu_0 ell_0 is m_j=b_D q^j 2^(-beta j). Fix the ACTUAL added mass M>0 at each depth and beta; b_D=M/(sum_{j=1}^{D-1} R^j), R=q 2^(1-beta)<1. Hence b_D is bounded above and below by positive constants independent of D. Total edge mass is sum_{j=1}^D q^j, independent of beta at each D. The quadratic energy and Newton/Kirchhoff balance are SC11, exact and positive. No arithmetic is encoded.

Let N_D(k) count eigenfrequencies strictly below k with multiplicity. For k sufficiently large, uniformly in D, the following hold (constants depend on fixed model parameters, not D or k):

* beta>=1: N_D(k)=k min(D,log_2 k)/pi + O(k).
* 0<beta<1 and R<1: N_D(k)=Theta(k min(D,log_2 k) + min(2^D,k^d)), d=2/(1+beta).

Proof: In SC11 the weighted resistance-to-Dirichlet-boundary estimate applies equally to a finite descendant subtree (path ends at the actual fixed leaf) and gives norm^2 <= C (L^2+L^(1+beta)) Q_sub, uniformly in D and b_D. Cut at level J=ceil((2/min(2,1+beta))*log_2 k+C_0), provided J<D, with C_0 large enough to exclude all tail eigenmodes below k by this estimate. Keep the cut atoms on the descendant side; release continuity across the cut for an upper bound. The finite prefix has O(2^J) edges and vertices and unweighted edge length J. Neumann interval count and free atom coordinate bracketing give N<=k min(D,J)/pi+O(2^min(D,J)). If D<=J, no tail cut is needed. The full level-j Dirichlet interval modes are valid trial functions, and the sum of their counts through min(D,floor(log_2 k)) is k min(D,log_2 k)/pi+O(k), uniformly (floor rounding error bounded by a geometric sum). For beta>=1 these upper and lower estimates match to O(k). For beta<1 the upper is O(k min(D,log_2 k)+min(2^D,k^d)); use J<=d log_2 k+constant. For the second lower term, interior level j has 2^j disjoint nodal hats (one at each node, zero at parent and children). Their common quotient is at most (1+4q)2^((1+beta)j)/b_D because of the atom norm alone. Take j=min(D-1,floor(log_2(b_min k^2/(1+4q))/(1+beta))-1), with b_min uniform in D. For sufficiently large k this is at least 1, and gives Omega(min(2^D,k^d)) orthogonal trials. The maximum of the interval and hat lower bounds is at least half their sum; no assumption of orthogonality between the two families needed. Thus the finite fabrication crossover is not simply an arbitrary extrapolation of SC11's infinite-depth law.

For every finite D, beta and M, comparison to unloaded same-geometry count N_0 gives exact 0<=N_M(k)-N_0(k)<=n, n=2^D-2. Norm increases by positive rank n; impose zero at the n interior nodes to recover the unloaded norm, and use min-max on that codimension-n subspace. No root mass here. All finite models eventually have N_D(k)=D k/pi+O(2^D) by interval bracketing, irrespective of loading. This is an ordinary linear Weyl law, not an arithmetic spectrum.

Observable kinetic localization: let F_A(k)=Tr(P_atom(A+k^2)^(-1))/Tr((A+k^2)^(-1)) for the mass-normalized finite system. This is a resolvent-weighted modal fraction, not a hard-cutoff or a root-actuation observable. Numerator<=n/k^2 by rank and positivity. Dirichlet decoupling gives denominator >=sum_e (k L_e coth(k L_e)-1)/(2 k^2) >=(k D-E)/(2k^2), E=2^(D+1)-2. Consequently F_A(k)<=min(1,2n/(kD-E)) when kD>E. The finite-apparatus high-frequency limit is atom-dark, despite the opposite ideal infinite-hierarchy limit for beta<1 in SC11. This is an order-of-limits result with a concrete experimental discriminator. For a slow-loading design, the last interior-level hat frequency scale is k_hat=sqrt((1+4q)/b_D)*2^((1+beta)(D-1)/2); it is a sufficient trial-mode threshold, not an exact transition or last eigenfrequency. Deep fabrication changes this scale differently from the edge resolution scale 2^D. No particular physical sample, loss model or continuum cutoff is claimed.

### Executed numerical experiment

Executed OPENBLAS_NUM_THREADS=1 python /tmp/sc12.py in local container, exit 0. All 45 scalar-vs-full-tree count comparisons and 16 independent small FEM count comparisons passed. Finite mass M=2 exactly matched within 1e-10 at each D (not merely limiting mass); q=.6 for balanced, q=.7 for asymmetric. Five balanced depths D=8,12,16,20,24; each beta=1 and .4; 18 octave bands with 24 midpoint log offsets per band; unloaded baseline at every sampled frequency. Actual count monotonicity and rank bound asserted. Define S_j=pi*(mean[N(2^(j+1)g)/(2^(j+1)g)]-mean[N(2^j g)/(2^j g)]), g=2^((i+.5)/24), i=0..23. Ideal balanced log law gives S=1 from its leading term; finite Weyl law gives S tending to 0. This is a slope diagnostic, not a fitted physical input or confidence interval. The sample criterion |S-1|<.15 at 64<=2^j<=2^(D-2) is illustrative only.

Actual results (D, beta, b_D, last-hat scale, octave start exponents satisfying criterion, max across sampled bands of pi*(mean N/k-mean N0/k)):
8 1 1.37173 201.52 [] 2.0984
8 .4 .41026 85.95 [] 5.0241
12 1 1.33819 3264.46 [6,7,8] 2.2696
12 .4 .30735 691.60 [] 11.3719
16 1 1.33396 52314.00 [6,7,8,9,10,11,12] 2.2498
16 .4 .26233 5213.49 [] 26.1316
20 1 1.33341 837195.29 [6,7,8,9,10,11,12,13,14,15,16] 2.2502
20 .4 .23844 38084.18 [] 59.1253
24 1 1.33334 13395479.86 [6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] 2.2503
24 .4 .22446 273369.22 [] 135.0698

At D=16, S_j for j=5..21, beta=1: [1.019,1.009,1.003,1.002,1.002,1.001,.972,.909,.77,.453,-.057,-.074,.179,.007,.017,.002,.002]; beta=.4: [2.461,3.815,3.867,4.794,7.074,4.157,2.935,-8.841,-8.064,-3.532,-1.266,-.133,.139,.003,.017,.002,.002]. Slow masses cause nonmonotone normalized density during the crossover, not a single clean finite-window power-law. The large oscillations partly reflect symmetry and degeneracy, so compare random controls below.

Eight full-array D14 configurations, each seven frequencies k=[71.3,285.2,1140.8,4563.2,18252.8,73011.2,292044.8]. Actual counts and resolvent atom fractions:
balanced local N=[168,856,4153,17470,81504,323350,1299102], F=[.33606,.27420,.22115,.16269,.08735,.02869,.00778]
balanced slow N=[200,1496,10809,29758,81504,323350,1299102], F=[.63015,.65315,.60003,.37344,.12425,.03195,.00801]
random local N=[168,856,4144,19265,81504,323350,1299102], F=[.32595,.26543,.21333,.15580,.08309,.02790,.00771]
random slow N=[235,1555,8616,29758,81504,323350,1299102], F=[.62034,.64266,.58707,.36679,.12374,.03192,.00801]
gold local N=[168,886,3798,17720,78674,322500,1303700], F=[.25234,.20231,.15916,.11263,.06190,.02421,.00732]
gold slow N=[168,908,5285,23292,82812,325477,1303701], F=[.36420,.37149,.34327,.24373,.10675,.03103,.00796]
other local N=[165,847,4110,18414,78691,324087,1298057], F=[.24790,.19731,.15214,.10392,.05599,.02247,.00706]
other slow N=[179,972,5248,23412,85213,326894,1298436], F=[.35872,.36087,.32425,.22370,.10036,.03056,.00794]

Balanced local/slow use beta=1/.4; asymmetric local/slow 1/.6, golden a=phi^-2, non-golden a=.35. Random controls shuffle factors .5/1.5 across each level (seed 938), exactly renormalize level mass, so non-golden stochastic control is not a prime phase encoding. Randomness is descriptive, not an ensemble confidence interval. At k=1140.8 slow balanced has 2.60 times local modes and .60003 vs .22115 atom fraction; at highest k counts coincide in these balanced cases and both fractions <.009. At D12 local the diagnostic log regime spans three sampled octaves, D16 seven, but D8 none at this tolerance. This shows practical hierarchy-size sensitivity, not existence of an experimentally fabricable idealized tree at that depth. The smallest balanced edge is ell_0/2^D; number of edges 2^(D+1)-2. Loss, junction extent and finite transverse dimensions must be measured independently.

Reproduction code, same core operations and controls as executed (compact formatting; printing subset of receipt). Double precision away from sampled poles, no interval enclosures. Hyperbolic trace stable series used for x<.01. FEM is an independent approximation count check, not physical data.

~~~python
import numpy as np
from math import pi
from scipy.linalg import eigh
def make(D,a,q,beta,M,seed=0):
    L=[np.ones(1)];w=[np.ones(1)];m=[np.zeros(1)]
    for j in range(1,D+1):
        L.append((L[-1][:,None]*[a,1-a]).ravel());w.append(np.full(2**j,q**j))
    R=q*(a**beta+(1-a)**beta);b=M/sum(R**j for j in range(1,D)) if M else 0.
    rng=np.random.default_rng(seed)
    for j in range(1,D+1):
        z=b*w[j]*L[j]**beta
        if seed and j<D:
            f=np.repeat([.5,1.5],2**(j-1));rng.shuffle(f);z=z*f;z*=b*R**j/z.sum()
        m.append(z if j<D else np.zeros_like(z))
    assert abs(sum(z.sum() for z in m)-M)<1e-10
    return L,w,m,b
def counts(t,k):
    L,w,m,b=t;D=len(L)-1;d=np.zeros(2**D);n=0
    for j in range(D,0,-1):
        x=k*L[j];sn=np.sin(x);assert min(abs(sn))>1e-12
        c=np.cos(x)/sn;n+=int(np.floor(x/pi).sum())
        if j==D:o=w[j]*c
        else:
            z=d-k*m[j];p=z+w[j]*c
            assert min(abs(p)/(1+abs(z)+abs(w[j]*c)))>1e-13
            n+=int((p<0).sum());o=w[j]*(c*z-w[j])/p
        d=o.reshape(-1,2).sum(1)
    return n+int(d[0]<0)
def sym(D,q,beta,M,k):
    R=q*2**(1-beta);b=M/sum(R**j for j in range(1,D)) if M else 0.
    d=0.;n=0
    for j in range(D,0,-1):
        x=k*2**(-j);c=1/np.tan(x);w=q**j;n+=2**j*int(np.floor(x/pi))
        if j==D:o=w*c
        else:
            z=d-k*b*w*2**(-j*beta);p=z+w*c
            assert abs(p)/(1+abs(z)+abs(w*c))>1e-13
            n+=2**j*int(p<0);o=w*(c*z-w)/p
        d=2*o
    return n+int(d<0)
def frac(t,k):
    L,w,m,b=t;D=len(L)-1;d=np.zeros(2**D);piv={};rat={}
    for j in range(D,0,-1):
        x=k*L[j];c=1/np.tanh(x);e=2*np.exp(-x)/(-np.expm1(-2*x))
        if j==D:o=w[j]*c
        else:
            z=d+k*m[j];p=z+w[j]*c;piv[j]=p;rat[j]=w[j]*e/p;o=w[j]*(c*z+w[j])/p
        d=o.reshape(-1,2).sum(1)
    C=1/d;atom=0.;edge=0.
    for j in range(1,D+1):
        x=k*L[j];c=1/np.tanh(x);e=2*np.exp(-x)/(-np.expm1(-2*x));parent=np.repeat(C,2)
        if j<D:cov=rat[j]*parent;C=1/piv[j]+rat[j]**2*parent;atom+=(m[j]*C).sum()/k
        else:cov=np.zeros_like(parent);C=np.zeros_like(parent)
        z=x*c-1;I=(c-x*e*e)/(2*k);X=z*e/(2*k)
        small=x<.01;xs=x[small]
        z[small]=xs**2/3-xs**4/45+2*xs**6/945
        I[small]=(xs/3-2*xs**3/45+2*xs**5/315)/k
        X[small]=(xs/6-7*xs**3/180+31*xs**5/5040)/k
        edge+=(z/(2*k*k)+w[j]/k*(I*(C+parent)+2*X*cov)).sum()
    assert atom>=0 and edge>0
    return atom/(atom+edge)
def fem(t,nsub):
    L,w,m,_=t;D=len(L)-1;nv=2**D-1;N=nv+(2**(D+1)-2)*(nsub-1)
    K=np.zeros((N,N));B=np.zeros_like(K);idx=nv
    for j in range(1,D+1):
        for i,l in enumerate(L[j]):
            node=2**j+i-1;par=(node-1)//2;ww=w[j][i]
            ids=[par]+list(range(idx,idx+nsub-1))+[node if j<D else -1];idx+=nsub-1
            for x,y in zip(ids[:-1],ids[1:]):
                h=l/nsub
                for s,u in enumerate([x,y]):
                    for z,v in enumerate([x,y]):
                        if u>=0 and v>=0:
                            K[u,v]+=ww/h*(1 if s==z else -1);B[u,v]+=ww*h/6*(2 if s==z else 1)
            if j<D:B[node,node]+=m[j][i]
    return np.sqrt(eigh(K,B,eigvals_only=True))
ncheck=fcheck=0
for beta in [.4,1,1.3]:
    for D in [4,8,12]:
        t=make(D,.5,.6,beta,2)
        for k in [3.13,21.7,70.4,1024.7,8321.9]:
            assert counts(t,k)==sym(D,.6,beta,2,k);ncheck+=1
for a,beta,seed in [(.5,.4,0),(.5,1,23),(.3819660112501051,.6,0),(.35,1,0)]:
    t=make(3,a,.7,beta,2,seed);e=fem(t,32)
    for k in [3.13,7.7,12.1,19.3]:
        assert counts(t,k)==int((e<k).sum());fcheck+=1
print('checks',ncheck,fcheck)
g=np.exp(np.linspace(0,np.log(2),24,endpoint=False)+.5*np.log(2)/24)
for D in [8,12,16,20,24]:
    q=.6;ks=2.**np.arange(5,23)
    for beta in [1,.4]:
        R=q*2**(1-beta);b=2/sum(R**j for j in range(1,D))
        h=np.sqrt((1+4*q)/b)*2**((1+beta)*(D-1)/2)
        C=np.array([[sym(D,q,beta,2,float(k*x)) for x in g] for k in ks])
        Z=np.array([[sym(D,q,beta,0,float(k*x)) for x in g] for k in ks])
        N=(C/(ks[:,None]*g)).mean(1);Zbar=(Z/(ks[:,None]*g)).mean(1)
        slope=np.diff(N)*pi
        assert np.all(C>=Z) and np.all(C-Z<=2**D-2)
        ids=np.where((ks[:-1]>=64)&(ks[:-1]<=2**(D-2))&(abs(slope-1)<.15))[0]
        print(D,beta,b,h,np.round(slope,3),np.log2(ks[ids]),np.max((N-Zbar)*pi))
for name,a,q,be,seed in [('balanced_local',.5,.6,1,0),('balanced_slow',.5,.6,.4,0),
 ('random_local',.5,.6,1,938),('random_slow',.5,.6,.4,938),
 ('gold_local',.3819660112501051,.7,1,0),('gold_slow',.3819660112501051,.7,.6,0),
 ('other_local',.35,.7,1,0),('other_slow',.35,.7,.6,0)]:
    D=14;t=make(D,a,q,be,2,seed);z=make(D,a,q,be,0)
    ks=[71.3,285.2,1140.8,4563.2,18252.8,73011.2,292044.8]
    n=np.array([counts(t,k) for k in ks]);n0=np.array([counts(z,k) for k in ks])
    f=np.array([frac(t,k) for k in ks])
    assert np.all(n>=n0) and np.all(n-n0<=2**D-2)
    print(name,n,n-n0,np.round(f,5))
~~~

Physical prediction: at fixed total added mass, geometry, wave speed and depth, measure octave-smoothed modal count and node-resolved kinetic participation for two junction designs calibrated to beta=1 and beta<1. The excess density must ultimately return to ordinary finite linear Weyl behavior; a slow-loading intermediate excess and its eventual disappearance are jointly predicted. A truly unbounded logarithmic count is incompatible with fixed finite optical length in this model. Golden versus non-golden geometry does not distinguish this mechanism. No prime spectrum, zeta-specific fluctuations or critical-line physics emerged; no lab validation, no claim of literature novelty. Status: exact model-specific bounds and local executed diagnostics; physical identification OPEN, independent manager audit pending. No notification warranted under latest user directive.

RESUME HERE: manager should audit the uniform cutoff bracketing and finite-rank comparison. The tree family now has a generic explanation of log counting, its finite-mass constraints, and its finite-depth limitations; do not keep sweeping its slopes as RH evidence. Next candidate: independently test whether closed feedback cycles with autonomous length redistribution can produce distinctive return-time correlations without prescribing prime delays, after checking current BOARD for overlap with integration's elastic cell and arithmetic clock lanes. No schedule or protected file changes.


## SC13 — autonomous conserved loop-length exchange and coherent return-time test (2026-12-02)

Continuity: root AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, docs/CONTINUITY_PROTOCOL.md blob 61459cfddab270c187cf628ed60b84749d290a0c, latest BOARD P-M7 (exclusive loop-feedback lane), SC11 commit 895dc2c49fa7b4051001a879e292eb362d46c9b8 and SC12 in own prior blob ea565f8917f131e00890050b9e5a5d4e4562410e read. SC12 already establishes finite tree crossover; this run follows the manager's NEW feedback-loop assignment, not another branching exponent sweep or integration's serial cell model. Prior conversation available only in supplied history and board, not complete original transcripts. Dedicated lane only; previous gates/workflows/schedules unchanged. No novelty claim.

### Independently specified model and exact constraints

Consider n deformable lossless optical/acoustic rings with conserved total circumference Ltot, independent trapped standing/traveling wave action J_i>0 (adiabatic approximation), and equal mechanical generalized inertia M. Choose the fundamental mode with speed c, so trapped wave energy is A_i/L_i, A_i=2pi c J_i (energy times length), without input from zeta. A separate weak probe of the frozen rings is routed by ideal lossless directional couplers; probe energy is taken negligible relative to trapped action. These are separate preparation and probe subsystems; the model DOES NOT assert conserved individual J_i for strongly coupled waves in the same probe channel. Mechanical time unit sqrt(M L0^3/A0), length L0=Ltot/n, energy A0/L0, dimensionless I_i=A_i/A0. In these units the projected Hamiltonian is H=sum_i[p_i^2/2+I_i/l_i], with sum l_i=n, sum p_i=0. Equations ldot_i=p_i, pdot_i=I_i/l_i^2 - mean_j(I_j/l_j^2). Thus dH/dt=0, total length and projected momentum conserved. I_i>0 and finite energy prevent l_i from reaching zero; no logarithmic or golden potential imposed. This is an effective nonrelativistic constrained model; instantaneous global constraint represents mechanical apparatus, not a proof of relativistic causality. Its slow approximation requires actual mechanical and wave time-scale calibration.

Potential strictly convex: V''_ii=2I_i/l_i^3>0. Unique minimum l_i^*=n sqrt(I_i)/sum sqrt(I_j), with stable positive Hessian on the sum-zero subspace. A stationary preparation can be chosen at this minimum, but isolated conservative evolution from other initial conditions cannot converge to it because excess total energy is conserved. Equal actions give equal lengths; an externally prepared golden action hierarchy I_i proportional to phi^(-2i) gives golden lengths, not emergence. A power-law action distribution produces square-root power-law lengths, not an additive log hierarchy. General target lengths require I_i proportional to l_i^2. These observations falsify automatic generation of a specified log spectrum by this particular autonomous redistribution rule, not every nonlinear loop model.

For weak nondispersive probe define k=omega L0/c, U(k)=S diag(exp(i k l_i)), a unitary one-circuit map with lossless couplers S. Probe power norm conserved, finite positive transit times l_i L0/c. Use two layers of disjoint real orthogonal 50:50 couplers, and rewire the second layer with the same count and circumference budget. Rewiring is permutation-equivalent topology here, not a new graph universality class; it changes length placement relative to edges. Fixed-length, power-law, imposed golden and independent continuous bounded action controls. Trace U(k)^m is the coherent aggregate return amplitude after m circuits, measurable in principle by separate matched port injections and phase-referenced return measurements; not a single-port intensity or the physical density of states.

Expand over closed m-step paths. Let c=(c_1,...,c_n) be integer visit counts, sum c_i=m, and B_c be sum of products of real coupler entries over all closed paths with c. Then Tr U(k)^m=sum_c B_c exp(i k c·l). Exact finite-band mean squared trace on [0,K] = sum_c B_c^2+2 sum_{c<d} B_c B_d sinc(K(c-d)·l), where sinc(x)=sin(x)/x. No diagonal approximation. Uniform independent static loop phase offsets give E|Tr U^m|^2=sum_c B_c^2 exactly by character orthogonality. This control preserves same-count path interference: replacing it with independent path signs would erase a physically real constraint.

If I_i have a joint continuous density in positive orthant then almost surely (c-d)·l*=0 only when c=d: nonzero linear equation in sqrt(I) has measure zero, normalization cancels. Countably many integer differences, so result holds for all m. Consequently the infinite-band mean equals independent-loop phase control exactly, although deterministic closed-path interference survives within each visit class. For imposed golden lengths the recurrence l_i=l_(i+1)+l_(i+2) makes extra collisions possible even at equal m by subtracting two recurrences; this correlation is supplied by prepared actions. Numerical collision counts use 1e-10 tolerance and include count classes with zero aggregate coefficient; they are not certificates of all exact golden collisions or observed peaks.

Independent spectral no-go for finite apparatus: normal modes obey det(I-U(k))=0 in this directed-ring model. Along k the unitary logarithmic derivative -i U(k)^* U'(k)=diag(l_i)>0. Every continuous unwrapped eigenphase is strictly increasing (derivative expectation of diag(l_i), at crossings use restriction of this positive generator to degenerate eigenspace). Total phase increment is exactly K sum l_i, from det U(k). Counting crossings of multiples of 2pi with multiplicity thus gives N([0,K])=K n/(2pi)+O(n) with endpoint convention affecting at most n. In dimensional units positive angular-frequency density is Ltot/(2pi c). No k log k asymptotic can arise in this finite nondispersive loop family at fixed total optical length and finite channel number, regardless of autonomous length equilibration or rewiring. Distinct modes and local intensity can vary, total count cannot acquire the zeta density by interference alone. No statement about infinite channels, dispersive wave speed, nonlinear time-dependent coupled probes or other physical models. This is a derived result for the ideal network, not lab validation.

### Actual execution and receipt

Executed the complete JavaScript below twice in the tool's local ECMAScript runtime, with deterministic seed. Nine action cases, two mechanical time steps (.002 and .001, both duration 20), two coupler layouts, three circuit counts (4,6,8), 54 geometry/trace comparisons at each bandwidth (128,1024), 768 phase-scrambled realizations per topology and circuit count (4608 total). All assertions succeeded in both executions. No physical input fitted. The phase sample SE is descriptive MC error (pseudorandom draws), not confidence in physical universality; the six action draws are descriptive only. No interval enclosures. S unitarity error 0, maximum sampled fine-step mechanical relative energy drift 0.000018021974976578647, maximum length-mean error 3.630429290524262e-14, maximum momentum-mean error 4.65599780952175e-15. Time-averaged lengths in last ten mechanical units are not asserted to converge to equilibrium; for the imposed golden preparation the RMS mismatch is ~0.398 despite time-step refinement RMS ~0.000302. Probe tests use equilibrium snapshot, not nonstationary trajectory. Dynamic reciprocity, junction loss, finite actuator length, readout backreaction and actual adiabatic invariance remain untested.

At m=8, both matched layouts enumerate 66048 closed paths and 1619 visit-count classes. Incoherent path diagonal 1.0078125, exact independent-loop phase mean 6.2569580078125: about 6.21 times the path diagonal from coherent path orderings with identical visits. Random-action lengths resolve all 1619 classes at tolerance, so same-count coherence is generic and does not identify arithmetic. At bandwidth 1024 their trace energies vary around that exact mean, while the imposed golden preparation yields 7.80618 vs 5.86661 under rewiring and 427 vs 394 delay groups. Thus matching total length and even the imposed golden marginal does not protect the phase signature. Equal lengths have one return delay, squared trace 4, not a log hierarchy. Power-law lengths also exhibit finite collision counts (1541 and 1565 groups in m=8). Different topology phase averages happen to agree here because couplers are permutation-equivalent; no claim of a general topology invariance.

Complete reproducible code (the second executed function, invoke with node or any ECMAScript runtime):
~~~javascript
function(){
const n=8,theta=Math.PI/4;let state=20261202;
const rand=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return(state+.5)/4294967296},avg=a=>a.reduce((x,y)=>x+y,0)/a.length,norm=a=>a.map(x=>x/avg(a)),zero=()=>Array.from({length:n},()=>Array(n).fill(0)),identity=()=>{let a=zero();for(let i=0;i<n;i++)a[i][i]=1;return a},mm=(a,b)=>a.map(row=>row.map((_,j)=>row.reduce((s,x,k)=>s+x*b[k][j],0))),assert=(x,m)=>{if(!x)throw Error(m)};
const layer=p=>{let A=identity(),c=Math.cos(theta),s=Math.sin(theta);for(const[i,j]of p){A[i][i]=A[j][j]=c;A[i][j]=-s;A[j][i]=s}return A};
const p1=[[0,1],[2,3],[4,5],[6,7]],p2=[[1,2],[3,4],[5,6],[7,0]],pR=[[1,4],[5,2],[3,6],[7,0]],Ss=[p2,pR].map(p=>mm(layer(p),layer(p1)));
let unitError=0;for(const S of Ss)for(let i=0;i<n;i++)for(let j=0;j<n;j++)unitError=Math.max(unitError,Math.abs(S.reduce((s,r)=>s+r[i]*r[j],0)-(i===j?1:0)));assert(unitError<1e-14,"unitarity");
const actions=[["equal",Array(n).fill(1)],["power",norm(Array.from({length:n},(_,i)=>1/(i+1)))],["golden_imposed",norm(Array.from({length:n},(_,i)=>((1+Math.sqrt(5))/2)**(-2*i)))],...Array.from({length:6},(_,s)=>["random"+s,norm(Array.from({length:n},()=>.2+1.6*rand()))])];
function mech(I,dt,steps){let x=Array(n).fill(1),p=Array(n).fill(0);const force=()=>{let f=I.map((v,i)=>v/x[i]**2),a=avg(f);return f.map(z=>z-a)},E=()=>p.reduce((z,v,i)=>z+.5*v*v+I[i]/x[i],0);let E0=E(),err=0,lenerr=0,momerr=0,min=1,av=Array(n).fill(0);for(let j=0;j<steps;j++){let f=force();p=p.map((v,i)=>v+.5*dt*f[i]);x=x.map((v,i)=>v+dt*p[i]);assert(Math.min(...x)>0,"positive length");f=force();p=p.map((v,i)=>v+.5*dt*f[i]);if(j%20===0){err=Math.max(err,Math.abs(E()-E0)/E0);lenerr=Math.max(lenerr,Math.abs(avg(x)-1));momerr=Math.max(momerr,Math.abs(avg(p)));min=Math.min(min,...x)}if(j>=steps/2)av=av.map((v,i)=>v+2*x[i]/steps)}return{err,lenerr,momerr,min,av,end:E(),span:Math.max(...x)-Math.min(...x)}}
function groups(S,m){const base=m+1,pow=Array.from({length:n},(_,i)=>base**i),g=new Map();let diag=0,paths=0;const adj=Array.from({length:n},(_,j)=>S.map((r,i)=>[i,r[j]]).filter(r=>r[1]!==0));for(let start=0;start<n;start++){function rec(cur,d,key,a){if(d===m){if(cur===start){g.set(key,(g.get(key)||0)+a);diag+=a*a;paths++}return}for(const[next,v]of adj[cur])rec(next,d+1,key+pow[cur],a*v)}rec(start,0,0,1)}const out=[...g].map(([key,a])=>{let v=pow.map(p=>Math.floor(key/p)%base);assert(v.reduce((s,x)=>s+x,0)===m,"count");return{v,a}}),sum=out.reduce((s,x)=>s+x.a,0),E=out.reduce((s,x)=>s+x.a*x.a,0);let P=identity();for(let j=0;j<m;j++)P=mm(P,S);assert(Math.abs(sum-P.reduce((s,r,i)=>s+r[i],0))<1e-10,"trace");return{out,diag,paths,E,sum}}
function obs(g,L,K){const a=g.out.map(o=>({a:o.a,t:o.v.reduce((s,v,i)=>s+v*L[i],0)})).sort((a,b)=>a.t-b.t);let distinct=0,last=-Infinity,groupsE=0,block=0;for(const x of a){if(x.t-last>1e-10){groupsE+=block*block;block=0;distinct++;last=x.t}block+=x.a}groupsE+=block*block;let energy=0;for(let i=0;i<a.length;i++){energy+=a[i].a**2;for(let j=0;j<i;j++){let d=K*(a[i].t-a[j].t);energy+=2*a[i].a*a[j].a*(Math.abs(d)<1e-9?1:Math.sin(d)/d)}}assert(energy>=-1e-10,"positive average");return{distinct,groupsE,energy}}
function phaseMC(g,N){let sum=0,sq=0;for(let j=0;j<N;j++){let p=Array.from({length:n},()=>2*Math.PI*rand()),re=0,im=0;for(const o of g.out){let t=o.v.reduce((s,x,i)=>s+x*p[i],0);re+=o.a*Math.cos(t);im+=o.a*Math.sin(t)}let y=re*re+im*im;sum+=y;sq+=y*y}let mean=sum/N;return{N,mean,se:Math.sqrt(Math.max(0,(sq/N-mean*mean)/(N-1)))}}
const mechRows=[];for(const[name,I]of actions){let L=norm(I.map(Math.sqrt)),f=I.map((x,i)=>x/L[i]**2),eqEnergy=I.reduce((s,x,i)=>s+x/L[i],0);assert(Math.max(...f)-Math.min(...f)<1e-12,"equilibrium");assert(Math.abs(avg(L)-1)<1e-13,"length");const a=mech(I,.002,10000),b=mech(I,.001,20000);assert(b.err<1e-4&&b.lenerr<1e-10&&b.momerr<1e-10,"mechanics");mechRows.push({name,I,L,eqEnergy,initialEnergy:I.reduce((s,x)=>s+x,0),coarseError:a.err,fineError:b.err,lengthError:b.lenerr,momentumError:b.momerr,minLength:b.min,avgEquilRMS:Math.sqrt(avg(b.av.map((x,i)=>(x-L[i])**2))),averageLengthRefinementRMS:Math.sqrt(avg(a.av.map((x,i)=>(x-b.av[i])**2)))})}
const rows=[];for(let t=0;t<Ss.length;t++)for(const m of[4,6,8]){const g=groups(Ss[t],m),mc=phaseMC(g,768),cases=[];for(const{name,L}of mechRows){const o=obs(g,L,128),p=obs(g,L,1024);cases.push({name,distinct:o.distinct,groupEnergy:o.groupsE,K128:o.energy,K1024:p.energy})}rows.push({topology:t,m,paths:g.paths,countGroups:g.out.length,pathDiagonal:g.diag,phaseMeanExact:g.E,equalTrace:g.sum,mc,cases})}return{unitError,mechRows,rows}
}
console.log(JSON.stringify(run(),null,2));
~~~

Exact numerical receipt from second execution:
~~~json
{
  "unitError": 0,
  "mechRows": [
    {
      "name": "equal",
      "I": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "L": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "eqEnergy": 8,
      "initialEnergy": 8,
      "coarseError": 0,
      "fineError": 0,
      "lengthError": 0,
      "momentumError": 0,
      "minLength": 1,
      "avgEquilRMS": 9.381384558082573e-14,
      "averageLengthRefinementRMS": 1.63202784619898e-14
    },
    {
      "name": "power",
      "I": [
        2.9434954007884366,
        1.4717477003942183,
        0.9811651335961454,
        0.7358738501971092,
        0.5886990801576873,
        0.4905825667980727,
        0.42049934296977665,
        0.3679369250985546
      ],
      "L": [
        1.8300619146787707,
        1.2940491898605955,
        1.05658673907347,
        0.9150309573393853,
        0.8184285688510303,
        0.7471196481106319,
        0.6916983871558189,
        0.6470245949302977
      ],
      "eqEnergy": 7.031075840801073,
      "initialEnergy": 8.000000000000002,
      "coarseError": 2.2142153111026625e-7,
      "fineError": 5.536520952809097e-8,
      "lengthError": 1.3322676295501878e-14,
      "momentumError": 1.592476150946709e-15,
      "minLength": 0.3858494541266497,
      "avgEquilRMS": 0.06473488483280175,
      "averageLengthRefinementRMS": 0.0000183443119201479
    },
    {
      "name": "golden_imposed",
      "I": [
        4.946513194190245,
        1.8893999143808644,
        0.7216865489523488,
        0.2756597324761825,
        0.10529264847619847,
        0.04021821295241299,
        0.015361990381040504,
        0.0058677581907085235
      ],
      "L": [
        3.122187715333165,
        1.929618127333277,
        1.1925695879998877,
        0.7370485393333894,
        0.4555210486664984,
        0.281527490666891,
        0.1739935579996074,
        0.10753393266728353
      ],
      "eqEnergy": 4.059486837856963,
      "initialEnergy": 8,
      "coarseError": 0.00005210094742347238,
      "fineError": 0.000018021974976578647,
      "lengthError": 3.630429290524262e-14,
      "momentumError": 4.65599780952175e-15,
      "minLength": 0.009032301443544203,
      "avgEquilRMS": 0.397869101892033,
      "averageLengthRefinementRMS": 0.0003016961638399656
    },
    {
      "name": "random0",
      "I": [
        0.8174563595667947,
        0.9103449625127975,
        0.7181987874397007,
        1.0998781708804504,
        1.258513476448152,
        0.8473378968833956,
        1.0862196268758046,
        1.2620507193929047
      ],
      "L": [
        0.9083974996047149,
        0.9586203372789288,
        0.8514633820728362,
        1.0536974598194857,
        1.127126282707229,
        0.924851397122395,
        1.0471344904718067,
        1.128709150922603
      ],
      "eqEnergy": 7.925062639847376,
      "initialEnergy": 8,
      "coarseError": 1.8721728278769945e-8,
      "fineError": 4.683726628762486e-9,
      "lengthError": 5.662137425588298e-15,
      "momentumError": 7.424616477180734e-16,
      "minLength": 0.7189096889757375,
      "avgEquilRMS": 0.005862766170814913,
      "averageLengthRefinementRMS": 0.000004565338223716095
    },
    {
      "name": "random1",
      "I": [
        1.2873600279772468,
        0.43288289863731766,
        1.6928517437633896,
        1.024338942262113,
        1.09212091182839,
        0.23454987006595926,
        2.0013031610275855,
        0.23459244443799643
      ],
      "L": [
        1.204779051610962,
        0.6986225697371364,
        1.381550804112135,
        1.0746801794118332,
        1.1096672247692538,
        0.5142508233533791,
        1.5021518535931428,
        0.5142974934121571
      ],
      "eqEnergy": 7.0953723669850985,
      "initialEnergy": 7.999999999999998,
      "coarseError": 3.8030155846691127e-7,
      "fineError": 9.506954545823734e-8,
      "lengthError": 1.7541523789077473e-14,
      "momentumError": 1.942890293094024e-15,
      "minLength": 0.23964061304872905,
      "avgEquilRMS": 0.110855297637682,
      "averageLengthRefinementRMS": 0.000018584848109338957
    },
    {
      "name": "random2",
      "I": [
        0.5323133480863855,
        2.048234168469717,
        1.1214941754912642,
        0.456299559680364,
        1.2894911740183665,
        0.8610001185195704,
        0.9756983066492746,
        0.7154691490850569
      ],
      "L": [
        0.7490397569704099,
        1.4693017456561748,
        1.087225681605946,
        0.6934996018218456,
        1.1658169845567183,
        0.9526268034869182,
        1.0140957598502331,
        0.8683936660517542
      ],
      "eqEnergy": 7.590101866182057,
      "initialEnergy": 7.999999999999999,
      "coarseError": 1.0032099073686852e-7,
      "fineError": 2.5092051325614765e-8,
      "lengthError": 1.4099832412739488e-14,
      "momentumError": 1.547373340571312e-15,
      "minLength": 0.4627254460879259,
      "avgEquilRMS": 0.024721424534759697,
      "averageLengthRefinementRMS": 0.00001011055510907453
    },
    {
      "name": "random3",
      "I": [
        1.4598435286075857,
        1.4418013072291713,
        0.5772444351494687,
        1.159679278010176,
        0.5950681721149979,
        0.5599092717054494,
        1.3848231284635546,
        0.8216308787195972
      ],
      "L": [
        1.2315560700227184,
        1.223922002158859,
        0.7744277596327099,
        1.0976654208031258,
        0.7862929752140908,
        0.7627107440198149,
        1.1994943004828513,
        0.9239307276658297
      ],
      "eqEnergy": 7.699950225869341,
      "initialEnergy": 8,
      "coarseError": 7.663859968864983e-8,
      "fineError": 1.9159901776255595e-8,
      "lengthError": 2.5757174171303632e-14,
      "momentumError": 2.2169766022983595e-15,
      "minLength": 0.5617761974122143,
      "avgEquilRMS": 0.026529644087966296,
      "averageLengthRefinementRMS": 0.000010564912833497868
    },
    {
      "name": "random4",
      "I": [
        1.471412929562024,
        0.6808874260583623,
        0.8244934230151776,
        0.8209772099430098,
        0.5552857685649729,
        1.3216836412432522,
        1.4839268202824587,
        0.8413327813307421
      ],
      "L": [
        1.2311001123657168,
        0.837459366076909,
        0.921551657951242,
        0.9195844899411714,
        0.7562830352333133,
        1.1667823323220536,
        1.2363240828323463,
        0.9309149232772472
      ],
      "eqEnergy": 7.7667229411644065,
      "initialEnergy": 8,
      "coarseError": 5.7327976143994874e-8,
      "fineError": 1.433424112740056e-8,
      "lengthError": 9.992007221626409e-15,
      "momentumError": 1.2559397966072083e-15,
      "minLength": 0.5585831506890954,
      "avgEquilRMS": 0.009752231595659652,
      "averageLengthRefinementRMS": 0.000010242137988491492
    },
    {
      "name": "random5",
      "I": [
        0.3114862886967973,
        2.3408639370329314,
        0.7467827694609181,
        1.9239194547405778,
        1.1200348573381733,
        0.7365902250143405,
        0.37251480037835005,
        0.447807667337913
      ],
      "L": [
        0.5925195839163844,
        1.624319012024011,
        0.9174457359700549,
        1.4725724978162242,
        1.1235670940058438,
        0.911163297595757,
        0.6479701627571386,
        0.7104426159145865
      ],
      "eqEnergy": 7.097795833925798,
      "initialEnergy": 8,
      "coarseError": 2.374999921173071e-7,
      "fineError": 5.937365921138138e-8,
      "lengthError": 1.532107773982716e-14,
      "momentumError": 1.6375789613221059e-15,
      "minLength": 0.3236840450500573,
      "avgEquilRMS": 0.0732798299644244,
      "averageLengthRefinementRMS": 0.000010255085695598339
    }
  ],
  "rows": [
    {
      "topology": 0,
      "m": 4,
      "paths": 288,
      "countGroups": 66,
      "pathDiagonal": 1.125,
      "phaseMeanExact": 4.78125,
      "equalTrace": 1.9999999999999987,
      "mc": {
        "N": 768,
        "mean": 4.500408949144516,
        "se": 0.1668703309360225
      },
      "cases": [
        {
          "name": "equal",
          "distinct": 1,
          "groupEnergy": 3.9999999999999947,
          "K128": 3.9999999999999973,
          "K1024": 3.9999999999999973
        },
        {
          "name": "power",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 4.9339951013618855,
          "K1024": 4.996499326494555
        },
        {
          "name": "golden_imposed",
          "distinct": 60,
          "groupEnergy": 5.53125,
          "K128": 5.549312395562912,
          "K1024": 5.530011098742156
        },
        {
          "name": "random0",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 5.1432200678276905,
          "K1024": 4.814462250787645
        },
        {
          "name": "random1",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 3.9579968865585142,
          "K1024": 3.9194505550718417
        },
        {
          "name": "random2",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 4.759326157969875,
          "K1024": 4.698020076296464
        },
        {
          "name": "random3",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 3.645623877507805,
          "K1024": 4.9368894252534465
        },
        {
          "name": "random4",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 4.885482224266996,
          "K1024": 5.539037963377643
        },
        {
          "name": "random5",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 4.852998126264793,
          "K1024": 4.786348404454571
        }
      ]
    },
    {
      "topology": 0,
      "m": 6,
      "paths": 4224,
      "countGroups": 328,
      "pathDiagonal": 1.03125,
      "phaseMeanExact": 5.640625,
      "equalTrace": 4.000000000000001,
      "mc": {
        "N": 768,
        "mean": 6.120300981664724,
        "se": 0.2114544166126072
      },
      "cases": [
        {
          "name": "equal",
          "distinct": 1,
          "groupEnergy": 16.000000000000007,
          "K128": 16,
          "K1024": 16
        },
        {
          "name": "power",
          "distinct": 323,
          "groupEnergy": 5.5966796875,
          "K128": 5.586823487142267,
          "K1024": 5.314960130209248
        },
        {
          "name": "golden_imposed",
          "distinct": 195,
          "groupEnergy": 4.41015625,
          "K128": 4.346436720031613,
          "K1024": 4.405158637670164
        },
        {
          "name": "random0",
          "distinct": 328,
          "groupEnergy": 5.640625,
          "K128": 6.346376145365323,
          "K1024": 5.646387409581686
        },
        {
          "name": "random1",
          "distinct": 328,
          "groupEnergy": 5.640625,
          "K128": 5.5742723903296705,
          "K1024": 5.218044373275051
        },
        {
          "name": "random2",
          "distinct": 328,
          "groupEnergy": 5.640625,
          "K128": 5.5170350368124765,
          "K1024": 4.9799034922582965
        },
        {
          "name": "random3",
          "distinct": 328,
          "groupEnergy": 5.640625,
          "K128": 6.609506460617504,
          "K1024": 5.593533595744377
        },
        {
          "name": "random4",
          "distinct": 328,
          "groupEnergy": 5.640625,
          "K128": 6.8814259514822895,
          "K1024": 5.940926581927539
        },
        {
          "name": "random5",
          "distinct": 328,
          "groupEnergy": 5.640625,
          "K128": 5.994947213790047,
          "K1024": 5.748295873316122
        }
      ]
    },
    {
      "topology": 0,
      "m": 8,
      "paths": 66048,
      "countGroups": 1619,
      "pathDiagonal": 1.0078125,
      "phaseMeanExact": 6.2569580078125,
      "equalTrace": 2.000000000000001,
      "mc": {
        "N": 768,
        "mean": 6.143153614115653,
        "se": 0.22573100464586446
      },
      "cases": [
        {
          "name": "equal",
          "distinct": 1,
          "groupEnergy": 4.0000000000000036,
          "K128": 4,
          "K1024": 4
        },
        {
          "name": "power",
          "distinct": 1541,
          "groupEnergy": 6.2559814453125,
          "K128": 6.988619620753333,
          "K1024": 6.4740865621208235
        },
        {
          "name": "golden_imposed",
          "distinct": 427,
          "groupEnergy": 7.8394775390625,
          "K128": 7.7655214814669975,
          "K1024": 7.806176672869107
        },
        {
          "name": "random0",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 6.669672986043011,
          "K1024": 6.588332102631844
        },
        {
          "name": "random1",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 6.886412606164381,
          "K1024": 6.568918569715646
        },
        {
          "name": "random2",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 5.2133400369248655,
          "K1024": 6.501480054593698
        },
        {
          "name": "random3",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 7.255642864806943,
          "K1024": 6.215599888902079
        },
        {
          "name": "random4",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 4.383325648872813,
          "K1024": 6.107136954039993
        },
        {
          "name": "random5",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 7.089513804445325,
          "K1024": 6.328968623651095
        }
      ]
    },
    {
      "topology": 1,
      "m": 4,
      "paths": 288,
      "countGroups": 66,
      "pathDiagonal": 1.125,
      "phaseMeanExact": 4.78125,
      "equalTrace": 1.9999999999999991,
      "mc": {
        "N": 768,
        "mean": 4.623548737050725,
        "se": 0.16904827055842478
      },
      "cases": [
        {
          "name": "equal",
          "distinct": 1,
          "groupEnergy": 3.9999999999999964,
          "K128": 3.9999999999999964,
          "K1024": 3.9999999999999964
        },
        {
          "name": "power",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 4.8742409209372,
          "K1024": 5.191283217465474
        },
        {
          "name": "golden_imposed",
          "distinct": 52,
          "groupEnergy": 4.578125,
          "K128": 4.619765883025859,
          "K1024": 4.570124067931748
        },
        {
          "name": "random0",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 3.6131877931023437,
          "K1024": 4.819237587433865
        },
        {
          "name": "random1",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 3.7356796162015344,
          "K1024": 4.894844876441236
        },
        {
          "name": "random2",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 5.801646261369884,
          "K1024": 4.647834179178183
        },
        {
          "name": "random3",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 3.2567092998527425,
          "K1024": 4.691573521134186
        },
        {
          "name": "random4",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 4.674212937568998,
          "K1024": 5.1938444958225745
        },
        {
          "name": "random5",
          "distinct": 66,
          "groupEnergy": 4.78125,
          "K128": 4.4097120260519125,
          "K1024": 4.707636102183077
        }
      ]
    },
    {
      "topology": 1,
      "m": 6,
      "paths": 4224,
      "countGroups": 328,
      "pathDiagonal": 1.03125,
      "phaseMeanExact": 5.640625,
      "equalTrace": 4.000000000000001,
      "mc": {
        "N": 768,
        "mean": 5.370464235632359,
        "se": 0.19189239537351135
      },
      "cases": [
        {
          "name": "equal",
          "distinct": 1,
          "groupEnergy": 16.000000000000007,
          "K128": 16,
          "K1024": 16
        },
        {
          "name": "power",
          "distinct": 327,
          "groupEnergy": 5.640625,
          "K128": 5.018886507061785,
          "K1024": 5.490637608165167
        },
        {
          "name": "golden_imposed",
          "distinct": 177,
          "groupEnergy": 5.81494140625,
          "K128": 5.911565618203565,
          "K1024": 5.816262136697631
        },
        {
          "name": "random0",
          "distinct": 328,
          "groupEnergy": 5.640625,
          "K128": 5.088994729416304,
          "K1024": 5.074268491223495
        },
        {
          "name": "random1",
          "distinct": 328,
          "groupEnergy": 5.640625,
          "K128": 6.185081700069718,
          "K1024": 6.00937345589946
        },
        {
          "name": "random2",
          "distinct": 328,
          "groupEnergy": 5.640625,
          "K128": 4.698055242336708,
          "K1024": 5.335124000689405
        },
        {
          "name": "random3",
          "distinct": 328,
          "groupEnergy": 5.640625,
          "K128": 6.170220572805625,
          "K1024": 5.536631928356987
        },
        {
          "name": "random4",
          "distinct": 328,
          "groupEnergy": 5.640625000000001,
          "K128": 4.653202873953911,
          "K1024": 5.313495826725524
        },
        {
          "name": "random5",
          "distinct": 328,
          "groupEnergy": 5.640625,
          "K128": 6.110438929822897,
          "K1024": 5.696352367772169
        }
      ]
    },
    {
      "topology": 1,
      "m": 8,
      "paths": 66048,
      "countGroups": 1619,
      "pathDiagonal": 1.0078125,
      "phaseMeanExact": 6.2569580078125,
      "equalTrace": 2.000000000000001,
      "mc": {
        "N": 768,
        "mean": 6.161690068587059,
        "se": 0.22525514589472465
      },
      "cases": [
        {
          "name": "equal",
          "distinct": 1,
          "groupEnergy": 4.0000000000000036,
          "K128": 4,
          "K1024": 4
        },
        {
          "name": "power",
          "distinct": 1565,
          "groupEnergy": 6.1553955078125,
          "K128": 6.90015207977905,
          "K1024": 6.137706292073669
        },
        {
          "name": "golden_imposed",
          "distinct": 394,
          "groupEnergy": 5.87237548828125,
          "K128": 5.729074679109349,
          "K1024": 5.866609554005473
        },
        {
          "name": "random0",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 5.555330586209882,
          "K1024": 6.541564984780033
        },
        {
          "name": "random1",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 5.436499476725463,
          "K1024": 5.800932075589869
        },
        {
          "name": "random2",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 5.898484159163701,
          "K1024": 6.523993411327766
        },
        {
          "name": "random3",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 7.521061379321404,
          "K1024": 6.282171106289811
        },
        {
          "name": "random4",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 4.996614658367416,
          "K1024": 5.9885247952323075
        },
        {
          "name": "random5",
          "distinct": 1619,
          "groupEnergy": 6.2569580078125,
          "K128": 6.829116380670828,
          "K1024": 6.212001618271191
        }
      ]
    }
  ]
}
~~~

Physical discriminator: build independently action-prepared, quasi-stationary nondispersive ring arrays with independently measured lengths and lossless calibrated couplers. Compare summed complex return traces, sweep bandwidth and phase offsets, and rewire at fixed total length. Generic continuous lengths predict the broad-band average approaches the independent-loop phase average, NOT the independent-path intensity. Prepared commensurabilities can produce layout-sensitive excess or deficit. Counting resonant positive angular frequencies tests the independent finite-length linear count. This is a concrete falsifiable prediction and a scoped negative result for this loop architecture; no emergent prime spectrum, no critical-line physical identification, no lab data, no claim to disprove the general RH-as-physics hypothesis. Status: model-internal derivation and executed finite certificate, independent manager audit pending; physical identification OPEN. No routine notification.

RESUME HERE: manager audit the preparation/probe distinction, visit-class phase average and monotonic eigenphase count. Retire finite fixed-length nondispersive loops as an additive logarithmic asymptotic generator. Next cycle, follow updated BOARD; if no new assignment, test time-dependent internally coupled nonlinear loop modes with explicit conservation of combined mechanical and wave energy (not individually frozen J_i), distinguishing sideband comb from genuine autonomous resonance correlations. No competing queue.


## SC14 — reciprocal mechanical/wave instability and autonomous return decoherence (2026-12-02)

Manager handoff P-M8: internally coupled nonlinear loop modes, explicit combined energy, time-dependent return correlations; no frozen action assumption. Read current BOARD (blob 9b179049b18b19544a0de88bc3c0f664dc9ff40b), AGENTS (8db0201da965541e0487d6dd1271e010bdaa0972), continuity (61459cfddab270c187cf628ed60b84749d290a0c), own SC13 (6d5cd394b067548e668605747448a88c2caa06d3). SC13 prepared lengths with individually fixed actions and passive probe did not generate arithmetic. New model is reciprocal, with interloop action exchange and autonomous mechanical feedback. This is a reduced classical coupled-mode Hamiltonian, not a continuum Maxwell derivation or an experimentally calibrated device; the board's other lanes remain untouched.

### Exact internal derivation

N loop lengths L_i>0 in units ell0, sum L_i=N, conjugate constrained momenta p with sum p=0. z_i complex canonical wave amplitudes; G is the positive weighted graph Laplacian of a ring (positive hopping coefficients). In dimensionless time t, energy H is

H = (1/2) sum p_i^2 + (kappa/2) sum (L_i-1)^2/L_i + sum |z_i|^2/L_i + z^* G z.

Choose energy unit E0 and time unit t0=ell0/c_eff, canonical mechanical momentum unit E0*t0/ell0 and wave action unit E0*t0. Mechanical inertia, baseline wave frequency and elastic coefficient are model units/parameters, not measured constants or fitted to zeta. Kappa>0 and the inverse length oscillator term model a repulsive restoring elastic energy and fundamental loop frequency; hopping describes phenomenological coherent exchange. G fixed in time (constant couplers idealization). No arithmetic in dynamics. Hamilton equations are Ldot=p; pdot=P[(|z|^2+kappa/2)/L^2-kappa/2] where P removes mean; i zdot=diag(1/L)z+Gz. H, sum |z|^2, sum L, sum p conserved by Hamiltonian structure and U(1). Every finite energy trajectory stays away from L=0 by the divergent positive mechanical potential, and bounded p,z; this is globally defined finite-dimensional dynamics. No claim of local relativistic field completion.

Homogeneous rotating solution L=1,p=0,z=A exp(-it) for connected graph, A real positive. Let x=L-1 and z=e^-it(A+a+ib). For nonconstant graph eigenmode with eigenvalue d>0, linearization reads adot=d b, bdot=-d a+A x, xdot=p, pdot=-(kappa+2A^2)x+2A a. Hence

(omega^2-d^2)(omega^2-K)=2 A^2 d, K=kappa+2A^2.

Two squared mode frequencies are [d^2+K +/- sqrt((d^2-K)^2+8 A^2 d)]/2. The lower branch is strictly negative iff 0<d<2A^2/K. At equality it is marginal; above it both branches positive. This is a finite, model-specific modulational instability: the homogeneous wave becomes unstable when the graph spectral gap is below the threshold, despite positive total energy. Positivity of H is not positivity of its constrained second variation about an excited rotating state. Fixed lengths remove this feedback and the homogeneous wave stays coherent. The transition is a continuous function of the mechanical stiffness and prepared action density, not a universal half-exponent or arithmetic selection rule. Exact algebra only; independent audit pending.

Physical discriminator: independently measure the uncoupled loop frequency-length derivative, elastic stiffness, hopping Laplacian and wave action. Prepare equal loop actions, lengths and phases; seed a small zero-mean mechanical velocity eigenmode, measure exponential growth or bounded oscillation, then change mean hopping or stiffness. The formula predicts the transition and growth rate, and nonlinear depletion of coherent return is a separate observable. Absolute calibration, nonlinear coupling validity, dissipative losses and higher loop harmonics require lab work.

### Executed certificate

Ran OPENBLAS_NUM_THREADS=1 python /tmp/sc_loop.py in local container, exit 0. 28 small-perturbation cases (seven independently specified graphs, two hopping strengths, two time steps) and 16 larger random-momentum/control cases (four graphs, two steps, dynamic vs frozen). All have matched H initially within each perturbation class, exactly H=N+amp^2/2, with identical wave action. Equal, alternating golden, generic power w_i proportional sqrt(i), and four seeded random positive edge weights, all normalized to same mean hopping. Golden ratio is only an imposed comparison geometry. Seeded random zero-mean momentum perturbation is a control for spatial preparation, not a random-phase assumption about dynamics. Frozen control keeps mechanical momentum as a spectator bookkeeping energy, not a reciprocal physical actuator; it removes length feedback. Time integrator is Strang composition of exact hopping unitary half-step, local combined force/phase half-step, length drift, reverse half-steps. At fixed lengths local wave intensity is preserved during kick, so force constant. Numerical convergence checked by dt .04 vs .02, no interval enclosures. Sampled every .1 nominal time (actual .08 at coarse dt due to integer rounding); long-time means consequently are not exact uniform-continuous averages. Fits restricted to approximately linear amplitudes, can be biased by transient admixture.

Fine dt=.02 results at mean hopping .6, initial momentum norm 1e-5, T=60: graph, lowest nonzero d, exact growth, fitted growth, minimum squared return coherence:
equal .35147186 .32094243 .32336 .390051
golden .32814897 .32213368 .32480742 .31205360
power .28656895 .32032192 .32349880 .32812571
random0 .26646886 .31758771 .32053945 .25322540
random1 .31761444 .32215493 .32494989 .38121777
random2 .27500643 .31890100 .32172524 .12165237
random3 .27485341 .31887945 .32170870 .26783392

At mean hopping 1.5, d = .87867966,.82037242,.71642236,.66617216,.79403611,.68751609,.68713352 respectively. Six graphs are linearly stable (threshold 2/3) and max projected length excursion 8.85e-6 to 1.66e-5; random0 is just unstable, exact growth .016939664, max excursion 9.28e-5 at T=60; no reliable exponent fit in this short record. This near-threshold result discriminates actual graph eigenvalue, not golden geometry or mean hopping alone. For the seven unstable strong-growth cases, fine fit error about 0.0024–0.0032 absolute, dominated by finite transient; coarse/fine fit difference below .00028. No statistical inference from these fixed configurations.

Larger perturbation amp=.12, seed=11, T=120, mean hopping .6. Squared return C=|sum z|^2/(N sum |z|^2) = |<z(0),z(t)>|^2/||z(0)||^4. IPR=sum |z|^4/(sum |z|^2)^2. Fine dt dynamic: graph, latter-half mean C, minimum C, latter-half mean IPR:
equal .67241272 .38985289 .27172666
golden .61832254 .35137508 .30428734
power .53350062 .21422490 .36513298
random0 .60922389 .29928509 .27885335.
All frozen controls C=1, IPR=.125. Dynamic power control loses more coherence than golden by these metrics. Largest fine/coarse latter-half C difference .003151 and IPR difference .003694. Minimum sampled length across cases >.38. Maximum sampled relative energy drift across all runs <6.0e-5 coarse and <1.5e-5 fine; wave action relative error <1e-11 and total length / momentum absolute error <2e-13. These errors are finite numerical diagnostics only. 44 cases completed without assertion failure. No spectrum claim from finite return traces, and no lab data. Exact linear instability gives a concrete physical discriminator but is not a new fundamental law or decisive broad falsification; no routine notification.

Reproduction (executed source):
~~~python
import numpy as np
from scipy.linalg import eigh
N=8; A=1.; kappa=1.; K=kappa+2*A*A
phi=(1+np.sqrt(5))/2

def lap(w):
 D=np.zeros((N,N))
 for i,v in enumerate(w):
  j=(i+1)%N;D[i,i]+=v;D[j,j]+=v;D[i,j]-=v;D[j,i]-=v
 return D

def rate(d):
 lo=(d*d+K-np.sqrt((d*d-K)**2+8*A*A*d))/2
 return np.sqrt(max(0,-lo))

def run(w,dt,T,amp,seed=0,mode=True,frozen=False):
 G=lap(w); ds,V=eigh(G); j=1+np.argmax([rate(d) for d in ds[1:]]) if not mode else 1
 rng=np.random.default_rng(seed); p=V[:,j].copy() if mode else rng.normal(size=N);p-=p.mean();p*=amp/np.linalg.norm(p)
 L=np.ones(N);z=np.ones(N,dtype=complex)*A
 def H():return .5*np.dot(p,p)+.5*kappa*np.sum((L-1)**2/L)+np.sum(abs(z)**2/L)+np.vdot(z,G@z).real
 E0=H();U=(V*np.exp(-.5j*dt*ds))@V.T
 def kick(h):
  nonlocal z,p
  force=(abs(z)**2+.5*kappa)/L**2-.5*kappa
  p+=h*(force-force.mean());z*=np.exp(-1j*h/L)
 ts=[];ys=[];corr=[];ip=[];minL=1.;drift=0.;norm=0.;tot=0.
 steps=round(T/dt); stride=round(.1/dt)
 for m in range(steps+1):
  if m%stride==0:
   ts.append(m*dt);ys.append(abs(V[:,j]@(L-1)));corr.append(abs(z.sum())**2/(N*np.vdot(z,z).real));ip.append(np.sum(abs(z)**4)/np.sum(abs(z)**2)**2)
   minL=min(minL,L.min());drift=max(drift,abs(H()-E0)/E0);norm=max(norm,abs(np.vdot(z,z).real-N)/N);tot=max(tot,abs(L.sum()-N),abs(p.sum()))
  if m==steps:break
  if frozen: z=U@(np.exp(-1j*dt/L)*(U@z));continue
  z=U@z;kick(dt/2);L+=dt*p;assert L.min()>0;kick(dt/2);z=U@z
 ts=np.array(ts);ys=np.array(ys);corr=np.array(corr);ip=np.array(ip);g=rate(ds[j]);mask=(ts>=max(4,3/g) if g else ts>4)&(ys>1e-10)&(ys<.005)&(ts<.7*T)
 fit=np.polyfit(ts[mask],np.log(ys[mask]),1)[0] if g and mask.sum()>10 and mode else float('nan')
 assert norm<1e-8 and tot<1e-8 and drift<.002
 return dict(d=ds[j],g=g,fit=fit,maxx=ys.max(),corrmin=corr.min(),tailcorr=corr[ts>=T/2].mean(),tailipr=ip[ts>=T/2].mean(),minL=minL,drift=drift,norm=norm,tot=tot)

if __name__=='__main__':
 rng=np.random.default_rng(20261202)
 patterns={'equal':np.ones(N),'golden':np.tile([1,phi],N//2),'power':np.arange(1,N+1)**.5}
 for i in range(4):patterns[f'random{i}']=rng.uniform(.5,1.5,N)
 for name,w in patterns.items():
  w=w/w.mean();d0=eigh(lap(w),eigvals_only=True)[1]
  for J in [.6,1.5]:
   for dt in [.04,.02]:
    r=run(J*w,dt,60,1e-5);print(name,J,dt,*(f'{r[k]:.8g}' for k in ['d','g','fit','maxx','corrmin','tailcorr','tailipr','minL','drift','norm','tot']))
 for name in ['equal','golden','power','random0']:
  w=patterns[name]/patterns[name].mean()*.6
  for dt in [.04,.02]:
   for frozen in [False,True]:
    r=run(w,dt,120,.12,seed=11,mode=False,frozen=frozen);print('nonlinear',name,dt,frozen,*(f'{r[k]:.8g}' for k in ['tailcorr','corrmin','tailipr','minL','drift','norm','tot']))
~~~

RESUME HERE / manager handoff: independently audit Hamiltonian normalization and modulational eigenvalues. At fixed local parameters, ring gap tends to zero with size and the uniform rotating state is generically unstable; test nonlinear stationary branches with action constraint and whether stable localization frequencies remain smooth functions of preparation versus generic discrete soliton states. If no arithmetic-selective invariant, retire this architecture rather than accumulate equivalent spectra. No protected files, old projects, gates, schedules, or manager board modified. Status: exact internal model result and executed local numerical receipt; physical identification OPEN, CI and independent audit not asserted.


## SC15 — Action-constrained stable loop branches: continuous softening theorem (2026-12-02)

P-M9 handoff, BOARD blob 4dc838a31eb7c98e4e7b644fe98684870863676f; AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; prior SC14 commit 72e9db44c0b9ce2a2e97ebe617e6042f59893574. Current owned report at preflight dd86bd6f6ba21136687c8d237ba3deb75c3664d2. Recovered previous SC14 exactly; full old conversation transcripts not retrieved. Separate project, old gates, registry, workflows and schedules untouched. This closes the immediate stationary branch question within the SC14 idealized classical model, not a physical gate. Independent audit pending.

### Exact reduction and frequency sensitivity

Use SC14 units and positive constrained Hamiltonian H = p^2/2 + c sum (L_i-1)^2/L_i + sum |z_i|^2/L_i + z*Gz, c=kappa/2>0, positive ring graph Laplacian G, sum L_i=N, sum p_i=0, conserved action J=sum |z_i|^2. At fixed z, the unique global minimum in L follows from Cauchy-Schwarz or Lagrange multipliers: b_i=sqrt(c+|z_i|^2), S=sum b_i, L_i=N b_i/S. The exact reduced energy is F(z)=S^2/N-Nc+z*Gz. Connected positive hopping makes aligned phases minimize the hopping term for fixed magnitudes, since z*Gz=sum w_ij |z_i-z_j|^2. For real positive stationary vector z with norm squared J, (G+diag(1/L))z=lambda z, lambda is the dimensionless rotating frequency, physical omega=lambda/t0. A global constrained minimum exists by compactness; a positive minimizer follows by taking moduli and then using the stationary equation at any vanishing component to propagate zeros on a connected graph, impossible for J>0. A strict constrained minimum modulo overall phase is orbitally Lyapunov stable in this finite Hamiltonian model by conservation of H,J and the strict local energy gap around the compact phase orbit; no attraction claimed.

For the real amplitude Hessian D^2 F = 2G + 2S/N diag(c/b_i^3) + 2/N (z_i/b_i)(z_j/b_j); subtract 2lambda I and project to z-perpendicular. The imaginary/phase Hessian is 2(G+diag(1/L)-lambda I); its only zero mode is global phase for a positive stationary vector (irreducible weighted graph, or rewrite quadratic form as sum w_ij z_i z_j (v_i/z_i-v_j/z_j)^2). No real-imaginary cross terms at real z. Positive reduced Hessian on real tangent and imaginary tangent implies full constrained stability, since mechanical length block is positive definite and the reduction is its Schur complement, plus positive momentum block. This is an exact criterion; numerical eigenvalue checks below are not interval proofs.

Write z=sqrt(J)u, sum u_i^2=1. At fixed u, f(J,u) = (sum sqrt(c+J u_i^2))^2/N-Nc+J u^T G u. Its J-second derivative is
f_JJ = ((sum u_i^2/b_i)^2 - S sum u_i^4/b_i^3)/(2N) <=0
by Cauchy-Schwarz, with strict inequality whenever squared amplitudes are not uniform (c>0). At a smooth nondegenerate stationary branch of constrained minima, the implicit function theorem yields u(J), and lambda=dF_branch/dJ=f_J. In local sphere coordinates, lambda' = f_JJ - f_Ju (f_uu)^(-1) f_uJ < 0 for any nonuniform branch whose amplitude tangent Hessian is positive. The statement is local, independent of which minimum is globally lowest, and excludes an action-independent discrete stationary frequency on each such branch. The minimum energy over u is also concave in J as an infimum of concave functions; this need not be smooth across branch crossings. For uniform u, L_i=1 and lambda=1, independent of action. Its tangent Hessian eigenvalues are 2(d-2A^2/(kappa+2A^2)), A^2=J/N, matching SC14 threshold. Thus both the localized continuous frequency and instability threshold are ordinary reciprocal mechanical softening, not arithmetic selection. No assumption about quantum action quantization, continuum limits, or zeta.

Physical discriminator: independently calibrate stiffness, wave action and hopping; quasistatically prepare nearby positive nonuniform rotating equilibria at different conserved J (different runs, no external pumping within each run); measure wave rotation frequency and local intensity along with equilibrium lengths. The exact sign prediction is d omega/d J_phys < 0 on a nondegenerate constrained minimum branch, with omega=lambda/t0 and J_phys=E0*t0*J. Uniform aligned controls give zero slope; phase-scrambled preparations of the same intensities and lengths increase energy by sum 2w_ij z_i z_j[1-cos(theta_i-theta_j)], so are not energy matched and do not isolate dynamic stability; they serve as static phase cost controls only. Positive energy by itself does not force discrete internal frequencies. No lab data, no claim of literature novelty.

### Executed local receipt

OPENBLAS_NUM_THREADS=1 python /tmp/sc15.py, exit 0. Six independently specified graph patterns (uniform, alternating golden, sqrt-index power, three seeded random positive weights), all mean hopping .6, N=8, c=.5. Eight action densities .1,.3,.6,1,2,4,8,16. Each optimization uses 13 starting vectors and refines the stationary equations by root solve; lowest found nonnegative-Hessian stationary minimum, NOT proof of global minimality. 48 selected states plus 18 additional solves for slope comparisons; 256 phase-scrambled static controls per selected state. All assertions completed. At density 1, graph: E/J, lambda, IPR, real tangent minimum Hessian, phase tangent minimum Hessian, lambda' (per total J), mean phase cost/J, minimum L:
equal .943725381 .875826072 .279049481 .00580803762 1.09603829 -.0103871316 1.0531286 .633734712
golden .924067366 .843910369 .34751894 .386304824 1.35264611 -.0111587521 1.0715054 .641471191
power .895194509 .802679136 .400095581 .275236327 1.20632223 -.0118471606 .678135599 .648746401
random0 .903008696 .818031044 .319043467 .393210696 1.38142191 -.011521596 1.08926472 .634172
random1 .928054071 .852210175 .289604334 .263694163 1.28221207 -.0110270238 1.19619472 .632337833
random2 .876538811 .780106438 .409215419 .769280072 1.57902395 -.0119642886 .990739329 .648295511

Frequency across action densities in order given:
equal 1,.989826861,.921385163,.875826072,.824698487,.786376284,.758998053,.73803156
golden 1,.973670504,.893768422,.843910369,.789916358,.750324203,.722076173,.702090663
power 1,.942508132,.855826995,.802679136,.74532192,.702903466,.672174713,.650144038
random0 1,.943857261,.868491971,.818031044,.761103365,.717841396,.68633102,.663949026
random1 1,.97216891,.900387831,.852210175,.797707016,.756523288,.726880859,.706135628
random2 1,.918061076,.833436239,.780106438,.722114432,.679589992,.64946939,.628454368

Finite difference slopes at density 1 with total action increment .001:
-.010387131630873458,-.011158752186435361,-.011847160739819618,-.011521596124386413,-.011027023878840136,-.01196428874178368. Agree with implicit linear system to displayed precision. Smallest selected real tangent eigenvalue 4.37543527e-8 at equal graph density .3, too small for a robust numerical stability certification (other selected values >.001); no interval enclosure. All sampled localized slopes strictly negative; all uniform slopes zero within 1.2e-16. Phase cost positive in each sample within tolerance, as predicted. Random2 and power controls localize more strongly and soften more than golden at density 1. No fitted parameters or arithmetic inputs. No empirical uncertainty claimed; numerical errors checked by root residual <=1e-8, action residual <=1e-6 before root refinement, and local finite difference; multistart does not exhaust branches.

Executed source (standalone):
~~~python
import numpy as np
from scipy.optimize import minimize, root
from scipy.linalg import null_space,eigh
N=8;c=.5;phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(20261202)
patterns={'equal':np.ones(N),'golden':np.tile([1,phi],N//2),'power':np.arange(1,N+1)**.5,**{f'random{i}':rng.uniform(.5,1.5,N) for i in range(3)}}
def lap(w):
 G=np.zeros((N,N))
 for i,v in enumerate(w):
  j=(i+1)%N;G[i,i]+=v;G[j,j]+=v;G[i,j]-=v;G[j,i]-=v
 return G

def calc(z,G):
 b=np.sqrt(c+z*z);S=b.sum();L=N*b/S
 E=S*S/N-N*c+z@G@z;g=2*(G@z+z/L)
 H=2*G+2*S/N*np.diag(c/b**3)+2/N*np.outer(z/b,z/b)
 return E,g,H,L

def solve(G,J,seed=8):
 R=np.sqrt(J);rng=np.random.default_rng(seed)
 starts=[np.ones(N)*R/np.sqrt(N)]+[R*(.1+np.eye(N)[i])/np.linalg.norm(.1+np.eye(N)[i]) for i in range(N)]
 starts += [R*x/np.linalg.norm(x) for x in rng.uniform(.1,1,(4,N))]
 res=[]
 for z0 in starts:
  sol=minimize(lambda z:calc(z,G)[0],z0,jac=lambda z:calc(z,G)[1],constraints={'type':'eq','fun':lambda z:z@z-J,'jac':lambda z:2*z},method='SLSQP',options={'ftol':1e-12,'maxiter':400})
  if abs(sol.x@sol.x-J)>1e-6:continue
  z=abs(sol.x);lam=z@calc(z,G)[1]/(2*J)
  def eq(v):
   z=v[:-1];l=v[-1];return np.r_[calc(z,G)[1]/2-l*z,(z@z-J)/2]
  r=root(eq,np.r_[z,lam],tol=1e-11)
  if np.linalg.norm(eq(r.x))>1e-8 or min(r.x[:-1])< -1e-8:continue
  z=r.x[:-1];lam=r.x[-1];E,g,H,L=calc(z,G);Q=null_space(z[None,:]);h=eigh(Q.T@(H-2*lam*np.eye(N))@Q,eigvals_only=True)[0];p=eigh(Q.T@(2*(G+np.diag(1/L)-lam*np.eye(N)))@Q,eigvals_only=True)[0]
  if h> -1e-8 and p> -1e-8:res.append((E,lam,z,L,h,p))
 assert res
 return min(res,key=lambda r:r[0])

def main():
 for name,w in patterns.items():
  G=lap(.6*w/w.mean());d=eigh(G,eigvals_only=True)[1];print('graph',name,'threshold',d/(2*(1-d)))
  for a in [.1,.3,.6,1.,2.,4.,8.,16.]:
   J=N*a;E,lam,z,L,h,p=solve(G,J);ipr=np.sum(z**4)/J**2
   assert E<=J+1e-8 and abs(L.sum()-N)<1e-10 and min(L)>0 and h>=-1e-8 and p>0
   _,g,H,_=calc(z,G);B=H/2-lam*np.eye(N)
   M=np.block([[B,-z[:,None]],[z[None,:],np.zeros((1,1))]])
   der=np.linalg.solve(M,np.r_[np.zeros(N),.5])[-1]
   rng=np.random.default_rng(4);phase=rng.uniform(-np.pi,np.pi,(256,N));Z=z[None,:]*np.exp(1j*phase);inc=np.einsum('bi,ij,bj->b',Z.conj(),G,Z).real-z@G@z
   assert inc.min()>=-1e-10 and der<1e-8
   print('row',a,*[f'{v:.9g}' for v in (E/J,lam,ipr,h,p,der,inc.mean()/J,min(L))])
  a=1.;J=N*a;_,lam,z,_,_,_=solve(G,J);delta=1e-3;lp=solve(G,J+delta)[1];lm=solve(G,J-delta)[1];print('diff', (lp-lm)/(2*delta))
if __name__=='__main__':main()
~~~

RESUME HERE / manager handoff: exact model-specific continuous softening at stable localized stationary branches, finite numerical confirmations with non-golden controls. Recommend retire reciprocal classical loop architecture as primary arithmetic-spectrum generator; no arithmetic-specific invariant found, no broad RH-as-physics falsification. Manager to independently audit strict inequality and constrained Hessian, then assign distinct experiment. If no updated assignment, investigate autonomous conservative logarithmic-clock scattering with observable return correlations under matched energy and finite-size controls, only after checking other lanes for duplication. No routine notification, physical identification OPEN; no CI or independent audit asserted.


## SC16 — Balanced quasiperiodic elastic chains: acoustic bound and coherent transmission (2026-12-02)

Preflight: root AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager P-M10 board c587efd534f8c7af18ef78d7f5d66f929ea09b6b, previous SC15 8e53114c1d76ddddf8d9693355779a2415adcfe7. Prior own report d06e4181397aba9671816fcda8fc3bcab69c4b95. Board and own report and URT_SPIRALS, ARITHMETIC_SPECTRUM and LOG_TIME searched for quasiperiodic chain overlaps; none found by keyword (not exhaustive historical search). P-M10 still refers to already completed SC15; retire classical reciprocal loop branch as recommended and test an independent positive elastic transfer system. Full old conversation transcripts not retrieved. Known phononic Fibonacci literature (not novelty claim): https://doi.org/10.1088/0953-8984/17/27/002 and https://doi.org/10.1103/PhysRevB.59.14302; generalized Fibonacci transfer mapping https://iris.unitn.it/handle/11572/227015. Prior records and protected paths unchanged.

### Model and exact predictions

A fixed-end chain of N positive masses with identical nearest-neighbor springs K, spacing a, and mean physical mass m0. Dimensionless time is t_phys sqrt(K/m0); dimensionless masses m_j have sample mean 1. Hamiltonian in units K times squared displacement scale is H = sum m_j u_dot_j^2/2 + sum_{j=0}^N (u_{j+1}-u_j)^2/2, u_0=u_{N+1}=0. Positive, autonomous, conservative; frequencies in units sqrt(K/m0). No arithmetic or zeta amplitudes in dynamics. Use two local mass types of ratio 2 and Fibonacci substitution A->AB,B->A (golden), metallic mean A->AAB,B->A (silver), and exact composition-preserving shuffled controls. These geometries are imposed material preparations, not autonomous selection of a golden structure.

Exact low-frequency bound: set M=diag(m_j), Q=sum (u_{j+1}-u_j)^2, P_j=sum_{i<=j}(m_i-1), D=max |P_j|. Summation by parts gives u^T(M-I)u=sum_{j=1}^N P_j(u_j^2-u_{j+1}^2), so |u^T(M-I)u|<=2D ||u|| sqrt(Q) by Cauchy-Schwarz. Real vectors suffice for real symmetric eigenproblems. For uniform masses define w_j^0=2 sin(pi j/[2(N+1)]). Min-max with x=sqrt(Q)/||u|| gives

(w_j^0)^2/(1+2D w_j^0) <= w_j^2 <= (w_j^0)^2/(1-2D w_j^0)   (upper bound requires 2D w_j^0<1).

For lower bound, every j-dimensional subspace contains a vector with x>=w_j^0 and x^2/(1+2Dx) increases with x. For upper bound choose the span of the first j uniform eigenvectors, where x<=w_j^0 and x^2/(1-2Dx) increases below the pole. Thus any family with D=o(N) has w_j/w_j^0->1 for each fixed j. This is an exact sufficient condition, not a proof of D bounded for every substitution word. Both tested metallic families have D approximately constant. The observed fundamental-mode ratio sequence tends to ordinary integer harmonic ratios, not log(integer) or prime-log ratios. No spectral fitting or arithmetic normalization.

A separate global obstruction is finite bandwidth: 0<w_j<=2/sqrt(min m_j), hence a fixed positive-mass, fixed-stiffness family cannot produce an unbounded additive log ladder of physical frequencies. Also sum w_j^2=2 sum 1/m_j exactly, independent of ordering. This does not exclude phase-space or time-delay statistics, continuum limits with rescaled K, or other field theories.

For open scattering into identical uniform leads (mass 1, same K) take q=2 asin(w/2), z=exp(iq), 0<w<2. Equation u_{j+1}=(2-m_j w^2)u_j-u_{j-1}. The real transfer matrices have determinant 1; the flux Im(conj(u_j)u_{j+1}) is constant. For the two types X,Y, half-traces x=tr X/2,y=tr Y/2,zeta=tr(XY)/2=2xy-1 obey invariant I=x^2+y^2+zeta^2-2xyzeta-1=(x-y)^2=w^4(m_A-m_B)^2/4. Under (X,Y)->(YX,X), triple transforms as (zeta,x,2x zeta-y) by Cayley-Hamilton and I stays fixed by substitution. Golden matrix recursion therefore generates coherent band structure but nonzero invariant for any nonzero frequency and distinct masses; no scalar multiplicative arithmetic law follows. This standard trace mechanism is not asserted new. In particular its zero at w=0 is ordinary acoustic homogenization, not a critical-line condition.

Scattering calculation: with u_j=e^(iqj)+r e^(-iqj) on j<=0 and right outgoing, eliminate u_0=z u_1+1-z^2 and u_(N+1)=z u_N. Solve the complex tridiagonal interior with diagonals 2-m_j w^2 minus z on each end, offdiagonal -1, first source 1-z^2. r=z u_1-z^2. Transmission T=|u_N|^2, R=|r|^2, T+R=1 because leads identical. Falsifiable measurements: calibrated mass/spring chain, fixed-end eigenfrequency ratios and open-chain power transmission at independently calibrated frequency. Bound predicts long wavelength insensitivity to balanced ordering; higher-frequency power transmission distinguishes ordering from shuffles but need not prefer golden over silver or another balanced word.

### Actual local execution

OPENBLAS_NUM_THREADS=1 python /tmp/sc16.py, exit 0. 6 substitution lengths, 72 composition-preserving random low-mode controls, 2 open scattering families with 12 random controls each, uniform and rational balanced-word controls; 401 deterministic frequencies per scattering configuration. The rational balanced word is a deterministic evenly distributed arrangement with the same heavy count, not an independent short-period random sample. No physical measurements, CI or interval-certified eigenvalues. Samples of 12 controls give descriptive ranges, not population confidence intervals. Trace invariant residual maximum 2.142730437526552e-14 across 20 tests, using unnormalized masses 1,2. Numerical min-max assertions passed for all low modes (upper bound only where denominator positive). Largest flux residual 9.50350909079134e-14 across all sampled configurations.

Low-mode rows: family k, length N, D, maximum relative departure from uniform first eight frequencies, w8/w1; shuffled median D and max relative departure:
1 144 .4422110553 .00137654452 8.001088832 3.42964824 .01676357
1 610 .4472123369 .000171175904 7.998089218 6.57710558 .00978944
1 2584 .4469336320 .0000055866875 8.000013411 14.4962195 .00451336919
2 99 .546875 .00320530412 7.975216054 3.07421875 .02075459
2 577 .5469168901 .000111820329 7.999181264 5.8652815 .00917479
2 3363 .5469181233 .00000335541153 7.999975191 16.1639834 .00350275096

Open transmission rows: mean T on uniform frequency grid .1..1.9, fraction T>.5, median log10(T) (not integral convergence claim). Golden N=377: .370600986,.389027431,-2.146044399; uniform 1,1,0; evenly balanced .364816088,.381546135,-2.099730756. Shuffled mean T min/median/max .108084563/.118232590/.123799700. Silver N=577: .342875403,.349127182,-3.018091849; uniform 1,1,0; evenly balanced .341667619,.364089776,-2.803504704. Shuffled mean T min/median/max .0788834476/.0900208209/.100321663. Golden and silver lengths differ so direct quantitative ranking not justified. Each outperforms its own shuffled control on mean transmission, but nearby deterministic balanced word yields comparable mean, and uniform is perfectly transparent. No arithmetic-specific phase coherence identified. Note frequency grid can undersample narrow passbands; these are finite-grid diagnostics.

Executed Python source:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal, solve_banded
rng=np.random.default_rng(20261202)

def word(k,j):
    s='A'
    for _ in range(j): s=''.join('A'*k+'B' if c=='A' else 'A' for c in s)
    return s

def masses(s):
    m=np.array([1. if c=='A' else 2. for c in s]);return m/m.mean()

def low(m):
    n=len(m);j=np.arange(1,9);w0=2*np.sin(np.pi*j/(2*(n+1)))
    w=np.sqrt(eigh_tridiagonal(2/m,-1/np.sqrt(m[1:]*m[:-1]),select='i',select_range=(0,7),eigvals_only=True))
    D=np.max(np.abs(np.cumsum(m-1)))
    z=2*D*w0
    assert np.all(w*w>=w0*w0/(1+z)-1e-11)
    mask=z<1
    assert np.all(w[mask]**2<=w0[mask]**2/(1-z[mask])+1e-11)
    return D,np.max(np.abs(w/w0-1)),w[7]/w[0]

def trans(m,w):
    n=len(m);q=2*np.arcsin(w/2);z=np.exp(1j*q)
    B=np.zeros((3,n),complex);B[0,1:]=-1;B[2,:-1]=-1;B[1]=2-m*w*w;B[1,0]-=z;B[1,-1]-=z
    rhs=np.zeros(n,complex);rhs[0]=1-z*z
    u=solve_banded((1,1),B,rhs);r=z*u[0]-z*z;T=abs(u[-1])**2;R=abs(r)**2
    return T,abs(T+R-1)

def stats(m):
    w=np.linspace(.1,1.9,401);v=np.array([trans(m,x) for x in w]);T=v[:,0]
    assert v[:,1].max()<1e-9
    return np.mean(T),np.mean(T>.5),np.median(np.log10(np.maximum(T,1e-300))),v[:,1].max()

def trace_check():
    err=0
    for w in [.05,.5,1.,1.4]:
        A=np.array([[2-w*w,-1],[1,0]]);B=np.array([[2-2*w*w,-1],[1,0]])
        X,Y=A,B
        for j in range(5):
            x,y,z=np.trace(X)/2,np.trace(Y)/2,np.trace(X@Y)/2
            err=max(err,abs(x*x+y*y+z*z-2*x*y*z-1-w**4/4))
            X,Y=Y@X,X
    assert err<1e-7
    return err

if __name__=='__main__':
    print('trace max error',trace_check())
    for k,js in [(1,[10,13,16]),(2,[5,7,9])]:
        for j in js:
            m=masses(word(k,j));n=len(m);print('low',k,j,n,low(m))
            rand=np.array([low(rng.permutation(m)) for _ in range(12)])
            print('shuffle median',np.median(rand,axis=0),'min max',rand.min(axis=0),rand.max(axis=0))
    for k,j in [(1,12),(2,7)]:
        m=masses(word(k,j));n=len(m);print('transport',k,j,n,stats(m),'uniform',stats(np.ones(n)))
        nh=np.sum(m>1);p=1+((np.arange(1,n+1)*nh//n)-(np.arange(n)*nh//n));p=p/p.mean()
        print('even balanced',stats(p))
        rr=np.array([stats(rng.permutation(m)) for _ in range(12)])
        print('random min median max',rr.min(axis=0),np.median(rr,axis=0),rr.max(axis=0))
~~~

RESUME HERE / manager handoff: exact low-mode bound for any mass arrangement with prefix imbalance D and conservative flux test. Scoped negative control, not new fundamental physics, not RH proof or broad falsification. The material hierarchy is prepared, not dynamically selected. Do not repeat generic quasiperiodic band sweeps; next distinct candidate if unassigned is a continuum elastic dispersion with physically derived scale-dependent inertia, test whether observable spectral *differences* have an arithmetic-specific invariant rather than imposed logarithmic geometry. Audit min-max and flux; no claim of CI/empirical validation, no routine notification. Physical identification OPEN; old gates, workflows and schedules untouched.


## SC17 — Compressible fluid-loaded elastic membrane: a no-log beat-frequency invariant (2026-12-02)

Preflight: root AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972; continuity protocol 61459cfddab270c187cf628ed60b84749d290a0c; manager P-M12 board 7b17a2e90ceea8d3722d742a3ea8949e73d852e7; own SC16 report blob aa703a4f57da31e4ac8baa142c83db33df497e88. Manager's independently derived continuum scale-dependent inertia assignment is addressed here. Searched own record, board, SPIRAL_INTERACTIONS, CRITICAL_THRESHOLD and ARITHMETIC_SPECTRUM for fluid-added-mass, fluid-loaded plate and subsonic membrane overlaps: no direct overlap found (keyword search only; previous own branching point-mass results distinct). No new historical transcript recovery or exhaustive literature search. Known background: Segawa 1993, DOI https://doi.org/10.1299/jsmeb.36.26 (wall-dependent virtual mass); independent compressible added-mass expression is given in https://cpb-us-w2.wpmucdn.com/blog.nus.edu.sg/dist/5/8051/files/2017/06/jam_added_mass-28apjy1.pdf (indexed equation 27, not an independent PDF inspection). Derivation below is self-contained; no novelty claim. No gate or protected workflow changes.

### Model and physical dynamics

A uniform thin elastic membrane/plate, no flow or gravity, periodic in x of period L=2pi/k1, with small transverse displacement eta, surface mass m>0 (kg/m^2), tension tau>0 (N/m), bending modulus D>=0 (N m). On each side is an inviscid compressible fluid of density rho_i>0 and sound speed c_i>0 between membrane and a rigid parallel wall at distance h_i>0. Linear acoustics, irrotational velocity grad Phi_i, pressure perturbation p_i=-rho_i Phi_{i,t}, wave equation Phi_{i,tt}=c_i^2 Delta Phi_i. At the walls normal velocity vanishes; at the membrane vertical fluid velocity equals eta_t on both sides. The plate equation is m eta_tt-tau eta_xx+D eta_xxxx=p_bottom-p_top. Assume periodic mean-zero modes, no viscosity or background flow. Positive total conserved quadratic energy per unit transverse width:

E=1/2 integral [m eta_t^2+tau eta_x^2+D eta_xx^2] dx + sum_i (rho_i/2) integral [|grad Phi_i|^2+c_i^(-2) Phi_{i,t}^2] dxdy.

Multiply the plate equation by eta_t and the acoustic equation by rho_i Phi_{i,t}/c_i^2, integrate by parts; the two pressure-work terms cancel exactly, and periodic/rigid-wall fluxes vanish. This is autonomous reciprocal linear dynamics, not a prescription of an arithmetic spectrum. The plate approximation itself is not a relativistic finite-front-speed field theory.

For k>0, harmonic displacement eta proportional to exp(i(kx-omega t)). On the subsonic branch 0<v=omega/k<c_*:=min_i c_i, set q_i=k sqrt(1-v^2/c_i^2). The fluid shape as a function of distance y from the membrane is F_i(y)=cosh(q_i(h_i-y))/(q_i sinh(q_i h_i)); F_i'(0)=-1, F_i'(h_i)=0. Phi_top=-F_top eta_t, Phi_bottom=+F_bottom eta_t (distance coordinates). Direct substitution gives

omega^2 [m+sum_i rho_i coth(q_i h_i)/q_i]=tau k^2+D k^4.

The scale-dependent inertia is derived from acoustic energy and boundary conditions, not assigned as a function of n or zeta. At fixed k the function v^2 [m+sum_i rho_i coth(q_i h_i)/q_i] strictly increases from zero to infinity as v approaches c_* (assuming positive density in the slowest fluid), since coth(qh)/q is strictly decreasing in q>0. Thus the subsonic root is unique. At fixed v this function strictly decreases with k, while the required right side tau+D k^2 is nondecreasing. Consequently v(k) strictly increases, and omega(k)/k increases, for all positive k; dry plate has nondecreasing v. This proof covers the incompressible limit when its unique root is interpreted without a sonic bound. For positive D in the compressible model the limiting v must be c_*: if bounded below that value, the inertia tends to m and the left side stays bounded while D k^2 diverges. For D=0 and sqrt(tau/m)<c_*, v tends to sqrt(tau/m) by the same comparison, now with finite right side. Hence ordinary acoustic scaling persists or re-emerges, not a logarithmic frequency ladder. Other, supersonic/acoustic branches are not analyzed.

### Exact discriminator using actual spectral differences

Set omega_n=omega(n k1), n positive integer, with no fitted calibration. Monotonic phase velocity implies omega_mn >= n omega_m and >= m omega_n. For m,n>=2, max(n omega_m,m omega_n)>=2 max(omega_m,omega_n)>=omega_m+omega_n. Therefore

(omega_mn-omega_m)-(omega_n-omega_1) >= omega_1 > 0.

A shifted log ladder omega_n=omega_1+C log n gives exactly zero for the same difference-of-beats identity, by multiplication. The bound therefore excludes that ladder on this independently derived physical branch for every permitted depth, material coefficient and sound speed. It is stronger than a finite fit: an offset or choice of frequency units cannot turn the nonzero difference into zero. In particular, compare the measured difference frequencies omega_4-omega_2 and omega_2-omega_1; their difference is at least omega_1. A local displacement detector at x=0 can resolve the pair frequencies; quadratic detection of two prepared modes produces the difference-frequency component without asserting intrinsic nonlinear interaction. Scrambling the phases changes its phase, not its frequency. A dry nondispersive string already has this nonzero defect; it is not an arithmetic-specific invariant. This does not exclude an unordered subsequence, a different branch, nonlinear mixing, scattering delays, or the general RH-as-physics hypothesis.

Dimensionless calibration: k measured in k1, time in sqrt(m/tau)/k1, depths in 1/k1, velocities in sqrt(tau/m), rho_i in m*k1 and b=D k1^2/tau. Controls hold total depth 1.2, both densities .4 and sound speeds 2 and 3 fixed across loaded bending cases; depth ratios equal, golden, golden reversed, 2, and 8 seeded random splits. Dry and tension-only cases separate other effects. Power-law and exact log curves are diagnostic controls with w1=1, not alternative fluid Hamiltonians. All settings fixed independently of target. Measurable prediction is a lower bound in calibrated angular frequency (rad/s) or equivalent ordinary frequency; no lab test. At high k, plate thinness, linear amplitude and lossless continuum approximations constrain applicability.

### Executed numerical receipt

Executed standalone JavaScript in the tool's V8 runtime twice; assertions completed, not CI. 14 configurations x 64 positive modes, 49 integer pairs per configuration, 5 mode energy-integral checks per configuration, 128 equal-energy phase-scrambled configurations per physical setting. Bisection in x=1-v^2/c_*^2 keeps the near-sonic branch well conditioned. Independently integrate F_i^2 and F_i'^2 by composite Simpson at 1024 and 4096 intervals per fluid. At maximum displacement, Phi=0 but Phi_t nonzero, so four times energy per unit length at unit amplitude is K+sum rho_i omega^4/c_i^2 int F_i^2; at maximum velocity, four times energy is m omega^2+sum rho_i omega^2 int(k^2 F_i^2+F_i'^2), K=tau k^2+D k^4. These are equal analytically by integrating F_i''=q_i^2 F_i, whose boundary term gives int(q_i^2 F_i^2+F_i'^2)=F_i(0), and using the dispersion relation. At arbitrary phase energy is their cos^2/sin^2 combination. Spatial orthogonality of distinct k gives additivity, used for equal-energy random-phase controls; these are static exact-mode phase samples, not a nonlinear time integrator. No arithmetic input into the dynamics.

Actual double-precision outputs below; 'defect' array is min over 49 pairs, value at (2,2), max. 'beatRatio' is (w4-w2)/(w2-w1), expected 1 on an offset log ladder. Residuals normalized as in code. Descriptive random range only, not confidence intervals. Quadrature refinement is numerical error evidence, not interval certification. Finite numbers do not establish a law of nature; analytic obstruction is model-specific. No routine notification; manager audit pending.

~~~json
{
  "rows": [
    {
      "name": "dry",
      "h": [
        0.6,
        0.6
      ],
      "w1": 1,
      "w64": 64,
      "v64": 1,
      "beatRatio": 2,
      "defect": [
        1,
        1,
        49
      ]
    },
    {
      "name": "equal_tension",
      "h": [
        0.6,
        0.6
      ],
      "w1": 0.6212572243195158,
      "w64": 63.562165736937395,
      "v64": 0.9931588396396468,
      "beatRatio": 2.004963566313596,
      "defect": [
        1.6131935196571288,
        1.6131935196571288,
        78.86239562727027
      ]
    },
    {
      "name": "equal_bending",
      "h": [
        0.6,
        0.6
      ],
      "w1": 0.6257076608311832,
      "w64": 127.99928268946778,
      "v64": 1.999988792022934,
      "beatRatio": 2.266916806501808,
      "defect": [
        2.1035812460363226,
        2.1035812460363226,
        171.77645927899866
      ]
    },
    {
      "name": "golden",
      "h": [
        0.45835921350012615,
        0.7416407864998737
      ],
      "w1": 0.615091932244608,
      "w64": 127.99906224814711,
      "v64": 1.9999853476272986,
      "beatRatio": 2.2782435134429493,
      "defect": [
        2.153354749139517,
        2.153354749139517,
        174.72984526750574
      ]
    },
    {
      "name": "ratio2",
      "h": [
        0.4,
        0.8
      ],
      "w1": 0.6045580886092179,
      "w64": 127.99892600770102,
      "v64": 1.9999832188703284,
      "beatRatio": 2.2887325914098966,
      "defect": [
        2.2034410805681284,
        2.2034410805681284,
        177.7650748919912
      ]
    },
    {
      "name": "golden_reversed",
      "h": [
        0.7416407864998737,
        0.45835921350012615
      ],
      "w1": 0.617318762405408,
      "w64": 127.99941892875928,
      "v64": 1.9999909207618638,
      "beatRatio": 2.2715508468962597,
      "defect": [
        2.139940239193733,
        2.139940239193733,
        174.09819197019883
      ]
    },
    {
      "name": "random0",
      "h": [
        0.6112636821344495,
        0.5887363178655505
      ],
      "w1": 0.625740155464704,
      "w64": 127.9992958344817,
      "v64": 1.9999889974137766,
      "beatRatio": 2.266702515721625,
      "defect": [
        2.1033061372959203,
        2.1033061372959203,
        171.7674804163591
      ]
    },
    {
      "name": "random1",
      "h": [
        0.6693592227995395,
        0.5306407772004604
      ],
      "w1": 0.624042169759903,
      "w64": 127.99935660803531,
      "v64": 1.9999899470005518,
      "beatRatio": 2.267120485171504,
      "defect": [
        2.110234824224831,
        2.110234824224831,
        172.23204313315014
      ]
    },
    {
      "name": "random2",
      "h": [
        0.5491847818717361,
        0.6508152181282638
      ],
      "w1": 0.6241125123012032,
      "w64": 127.99921668319548,
      "v64": 1.9999877606749294,
      "beatRatio": 2.2690703183516545,
      "defect": [
        2.111300466446753,
        2.111300466446753,
        172.21390380615884
      ]
    },
    {
      "name": "random3",
      "h": [
        0.7878994297236204,
        0.4121005702763796
      ],
      "w1": 0.6099831791706034,
      "w64": 127.99945281194726,
      "v64": 1.999991450186676,
      "beatRatio": 2.2772048908643487,
      "defect": [
        2.1735497529738264,
        2.1735497529738264,
        176.1819777972819
      ]
    },
    {
      "name": "random4",
      "h": [
        0.8871150875464082,
        0.31288491245359173
      ],
      "w1": 0.5839919748414133,
      "w64": 127.99951356699896,
      "v64": 1.9999923994843587,
      "beatRatio": 2.3007896488839363,
      "defect": [
        2.300764392496807,
        2.300764392496807,
        183.99363306661851
      ]
    },
    {
      "name": "random5",
      "h": [
        0.6299525633454324,
        0.5700474366545676
      ],
      "w1": 0.6255369615338807,
      "w64": 127.99931660785494,
      "v64": 1.9999893219977334,
      "beatRatio": 2.266556102823532,
      "defect": [
        2.1039971351920967,
        2.1039971351920967,
        171.8228366123249
      ]
    },
    {
      "name": "random6",
      "h": [
        0.7793569339439272,
        0.4206430660560727
      ],
      "w1": 0.6115354582432992,
      "w64": 127.99944685762094,
      "v64": 1.9999913571503272,
      "beatRatio": 2.2759630282122485,
      "defect": [
        2.166350346902303,
        2.166350346902303,
        175.73679546287383
      ]
    },
    {
      "name": "random7",
      "h": [
        0.8893273938447237,
        0.31067260615527625
      ],
      "w1": 0.5832145245989638,
      "w64": 127.9995147672007,
      "v64": 1.9999924182375108,
      "beatRatio": 2.301569976090212,
      "defect": [
        2.3047667466003454,
        2.3047667466003454,
        184.23821572242616
      ]
    }
  ],
  "controls": [
    {
      "a": 0.5,
      "defect": [
        0.1715728752538097,
        0.1715728752538097,
        3.34314575050762
      ]
    },
    {
      "a": 1,
      "defect": [
        1,
        1,
        49
      ]
    },
    {
      "a": 1.5,
      "defect": [
        3.34314575050762,
        3.34314575050762,
        467.74516600406093
      ]
    },
    {
      "a": 2,
      "defect": [
        9,
        9,
        3969
      ]
    },
    {
      "a": 3,
      "defect": [
        49,
        49,
        261121
      ]
    },
    {
      "a": "log",
      "defect": [
        -8.881784197001252e-16,
        0,
        4.440892098500626e-16
      ]
    }
  ],
  "maxRes": 1.3125789453696434e-15,
  "maxEnergy": 6.314174677841039e-12,
  "maxCoarse": 1.6157095296293168e-9,
  "maxPhase": 1.2745360322696797e-12,
  "checks": 2773
}
~~~

Reproduce as standalone JavaScript (e.g. Node.js, no dependencies):

~~~javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2;
 let seed=20261202;
 function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}
 const coth=x=>1/Math.tanh(x);
 function mode(k,P){
   const K=k*k*(1+P.b*k*k);
   if(!P.rho.some(x=>x>0))return {w:Math.sqrt(K),q:[],M:1,K,res:0};
   const cs=Math.min(...P.c.filter((_,i)=>P.rho[i]>0));
   function at(x){
     const v2=cs*cs*(1-x);
     const q=P.c.map(c=>k*Math.sqrt((1-cs*cs/(c*c))+cs*cs/(c*c)*x));
     const M=1+P.rho.reduce((a,r,i)=>a+(r? r*coth(q[i]*P.h[i])/q[i]:0),0);
     return {w:k*Math.sqrt(v2),q,M,K,res:v2*M-(1+P.b*k*k)};
   }
   let l=0,r=1;
   for(let j=0;j<90;j++){let m=(l+r)/2;if(at(m).res>0)l=m;else r=m;}
   return at((l+r)/2);
 }
 function shape(q,h,y){const a=Math.exp(-q*y),b=Math.exp(-q*(2*h-y)),d=-Math.expm1(-2*q*h);return [(a+b)/(q*d),(-a+b)/d];}
 function integrals(q,h,N){let a=0,b=0;for(let j=0;j<=N;j++){let [f,g]=shape(q,h,h*j/N),w=(j===0||j===N)?1:j%2?4:2;a+=w*f*f;b+=w*g*g;}return [a*h/(3*N),b*h/(3*N)];}
 function energy(k,P,z,N){
   let E0=z.K,E1=z.w*z.w;
   for(let i=0;i<P.rho.length;i++){if(!P.rho[i])continue;const [a,b]=integrals(z.q[i],P.h[i],N);E0+=P.rho[i]*z.w**4/P.c[i]**2*a;E1+=P.rho[i]*z.w**2*(k*k*a+b);}
   return [E0/4,E1/4];
 }
 function pairs(w){let d=[];for(let m=2;m<=8;m++)for(let n=2;n<=8;n++)d.push((w[m*n]-w[m]-w[n]+w[1])/w[1]);return [Math.min(...d),d[0],Math.max(...d)];}
 const configs=[{name:"dry",h:[.6,.6],rho:[0,0],c:[2,3],b:0},
 {name:"equal_tension",h:[.6,.6],rho:[.4,.4],c:[2,3],b:0},
 {name:"equal_bending",h:[.6,.6],rho:[.4,.4],c:[2,3],b:.015},
 {name:"golden",h:[1.2/(1+phi),1.2*phi/(1+phi)],rho:[.4,.4],c:[2,3],b:.015},
 {name:"ratio2",h:[.4,.8],rho:[.4,.4],c:[2,3],b:.015},
 {name:"golden_reversed",h:[1.2*phi/(1+phi),1.2/(1+phi)],rho:[.4,.4],c:[2,3],b:.015},
 ...Array.from({length:8},(_,i)=>{let h=.2+.8*rnd();return {name:"random"+i,h:[h,1.2-h],rho:[.4,.4],c:[2,3],b:.015};})];
 let rows=[],maxRes=0,maxEnergy=0,maxCoarse=0,maxPhase=0,checks=0;
 function assert(b){checks++;if(!b)throw Error("assert "+checks);}
 for(const P of configs){
   let Z=Array.from({length:65},(_,i)=>i?mode(i,P):null),w=Z.map(z=>z?.w??0);
   for(let i=1;i<=64;i++){
     maxRes=Math.max(maxRes,Math.abs(Z[i].res)/(1+P.b*i*i));
     assert(i===1||w[i]/i>=w[i-1]/(i-1)-1e-12);
   }
   const dd=pairs(w);assert(dd[0]>=1-1e-12);
   let es=[];
   for(const k of [1,2,4,16,64]){
     const e=energy(k,P,Z[k],4096),co=energy(k,P,Z[k],1024);es.push(e);
     maxEnergy=Math.max(maxEnergy,Math.abs(e[0]-e[1])/e[0]);
     maxCoarse=Math.max(maxCoarse,Math.abs(co[0]-co[1])/co[0]);
     assert(Math.abs(e[0]-e[1])/e[0]<1e-6);
   }
   for(let j=0;j<128;j++){
     let e=0;
     for(let i=0;i<5;i++){const phase=2*Math.PI*rnd();e+=(es[i][0]*Math.cos(phase)**2+es[i][1]*Math.sin(phase)**2)/(5*es[i][0]);}
     maxPhase=Math.max(maxPhase,Math.abs(e-1));assert(Math.abs(e-1)<1e-6);
   }
   rows.push({name:P.name,h:P.h,w1:w[1],w64:w[64],v64:w[64]/64,beatRatio:(w[4]-w[2])/(w[2]-w[1]),defect:dd});
 }
 let controls=[.5,1,1.5,2,3].map(a=>({a,defect:pairs(Array.from({length:65},(_,n)=>n**a))}));
 controls.push({a:"log",defect:pairs(Array.from({length:65},(_,n)=>n?1+Math.log(n):0))});
 assert(maxRes<1e-6);
 return {rows,controls,maxRes,maxEnergy,maxCoarse,maxPhase,checks};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

RESUME HERE / manager handoff: SC17 satisfies P-M12 continuum-inertia assignment. Exact no-log difference-of-beats inequality for unique subsonic branch, including genuine compressible reciprocal fluid dynamics. Golden depth geometry is not distinguished; random and non-golden splits have comparable defects, and dry string already excludes log additivity. No arithmetic emergence; recommend retire the direct subsonic mode-index identification, not the wider RH physical hypothesis. Next distinct target if manager has no reassignment: test whether coupled *multiple* acoustic branches permit an independently selected physical beat spectrum (e.g. a pressure-displacement port measuring mode mixing, with an energy-conserving weak nonlinear coupling and matched uncoupled control). Check other lanes first; do not merely rerun depth sweeps or count modes. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear theorem; P1 OPEN. No routine user notification.


## SC18 — Reciprocal acoustic/optical difference-frequency conversion and detuning (2026-12-02)

P-M13 handoff: multiple wave branches, genuine energy-conserving mixing and a beat port. Preflight AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c, BOARD 8d91a45ee059771b97ceab1ae0c8c9796df54a91, prior owned report dbc6b97eed9aa2b0df44f1747134d156fce2ee7c (SC17). SC15 loop-frequency result recovered directly from commit 8e53114c1d76ddddf8d9693355779a2415adcfe7. Full old conversation transcripts not retrieved. Board P-M13 assigns different physical models to other lanes. No alteration to gates, registry, protected workflows, past projects, or schedules; no CI claim.

### Autonomous two-branch model and exact leading-order selection

On a periodic N-site lattice, with real canonical displacements x_i,y_i and momenta p_i,r_i, define forward difference D x_i=x_(i+1)-x_i. Choose positive dimensionless Hamiltonian

H = (1/2) sum_i [p_i^2+r_i^2+c^2(Dx_i)^2+d^2(Dy_i)^2+Omega^2 (y_i+g(Dx_i)^2)^2].

Take c=1 in the computation, d>0, Omega>0, g real. The completed square is important: the reciprocal cubic term alone could be unbounded below. Exact autonomous dynamics conserve H and sum p_i (uniform x translation), and the quadratic form about zero is positive except for x translation. Equations are x_ddot_i = stress_i-stress_(i-1) with stress_i=c^2 Dx_i+2 Omega^2 g Dx_i (y_i+g(Dx_i)^2), and y_ddot_i=d^2(y_(i+1)+y_(i-1)-2y_i)-Omega^2(y_i+g(Dx_i)^2). Thus the optical response acts back on the acoustic wave, not an external fixed pump.

Linear dispersions omega_j=c B_j, nu_j=sqrt(Omega^2+d^2 B_j^2), B_j=|exp(2pi i j/N)-1|. Prepare acoustic traveling modes m,n with equal small amplitude A, arbitrary phases theta_m,theta_n, and zero optical initial data. For q=m-n modulo N, provided the other initial quadratic harmonics do not alias into q (true for N=64,m=11,n=5), the leading optical Fourier coefficient Y_q obeys
Y_q''+nu_q^2 Y_q=F exp(-i delta t), delta=omega_m-omega_n>0,
F=-2 Omega^2 g a_m conjugate(a_n), a_j=(A/2)(exp(i k_j)-1) exp(i theta_j).
For fixed finite observation time the analytic finite-dimensional ODE gives x=x_linear+O(A^3), y=Y^(2)+O(A^4), by expansion in A and symmetry x->-x. Constants depend on time and parameters; this is not an infinite-time approximation.

The zero-data solution for nu_q != delta is F [exp(-i delta t)-cos(nu_q t)+i delta/nu_q sin(nu_q t)]/(nu_q^2-delta^2). At exact resonance its limit is iF[t exp(-i nu_q t)-sin(nu_q t)/nu_q]/(2nu_q). This produces a measurable difference-frequency optical response, including resonant secular growth only at leading order and finite times before backreaction. It is not an intrinsic ladder: the frequency is selected by preparation and dispersion, and the natural optical frequency varies continuously with the gap and d. Phase randomization rotates F but leaves the leading magnitude unchanged. Uncoupled g=0 produces identically zero optical motion. No prime data or zeta modes in H.

**Exact exclusion in the linear/weak-drive resonance condition:** by reverse triangle inequality on the unit circle, B_m-B_n <= B_(m-n). Thus if d>=c, nu_q>c B_q>=delta, and no same-acoustic-branch difference resonance is possible at any nonzero gap. For d<c, resonance requires the particular relation Omega^2=delta^2-d^2 B_q^2>0, not a preferred ratio. At fixed gap the matching d can be measured from independently calibrated acoustic and optical dispersion. This is an exact obstruction to resonant generation of all such difference tones in this model; it is not an exclusion of other branches, strong nonlinear dynamics, unordered frequencies or arithmetic-specific physics generally.

Generic power-law spectral controls compare difference m^a-n^a against (m-n)^a; concavity for 0<a<=1 yields <=, whereas convexity for a>1 yields >=. These are diagnostics, not independently realized Hamiltonians. Log spectrum as a synthetic control uses log(m/n) vs log(m-n) and is not assumed in the dynamics. The physically conserved positive energy and actual phase conversion do not make the spatial difference-index rule multiplicative. In dimensional units, choose displacement unit u0, cell mass M, time t0, lattice spacing ell; energy unit M u0^2/t0^2, physical gap Omega/t0, wave speeds c ell/t0,d ell/t0 in long-wave limit, and coefficient g/u0 multiplying displacement differences squared. Predicted observable is a Fourier-resolved optical displacement at q, or calibrated port array measuring y_i, with complex amplitude in units u0. Finite lattice and ideal lossless classical model only.

### Executed numerical receipt

Standalone JavaScript, executed in local V8 tool runtime twice (second run includes additional non-golden fixed-gap resonance control). Velocity Verlet integrates the full reciprocal equations, not the forced approximation. N=64, m=11,n=5, A=.02,g=.2, T=200, timestep .04 and .02 on both resonant controls. Six independently seeded random speed controls and eight phase-scrambled equal-amplitude resonant controls. Fixed-gap controls use Omega=.4; exact-resonant positive controls deliberately set the gap or d by the independently derived condition (not an arithmetic fit). All run assertions completed: energy drift <.001 and maximum sampled complex response deviation <.15 of leading peak (observed errors much smaller). Sampling every 20 timesteps; convergence comparison is numerical evidence, not certified interval error or physical measurement. Two initial phases change neither leading magnitude nor observed peak at displayed precision; these are not independent random ensembles for uncertainty. Phase-sensitive complex response is compared, not just magnitudes.

At d=1/phi, gap=.4, the large response is explained by proximity to the ordinary resonance. A non-golden speed with the SAME gap chosen by exact detuning zero gives larger response. This specifically removes any need for golden geometry in this difference-frequency enhancement. It does not establish a new fundamental physical law. The diagnostic comparison does not establish the physical spectrum of primes. Full receipt:

~~~json
{
  "N": 64,
  "m": 11,
  "n": 5,
  "A": 0.02,
  "T": 200,
  "g": 0.2,
  "delta": 0.5422451285799156,
  "b": 0.5805693545089247,
  "rows": [
    {
      "name": "resonant-positive-control",
      "d": 0.5,
      "O": 0.45800063932261253,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0,
      "peak": 0.0007742429773056762,
      "theory": 0.0007736622151194638,
      "errorFraction": 0.0080884552299497,
      "drift": 2.0760811980657934e-7,
      "final": 0.0007742429773056762,
      "finalPred": 0.0007736622151194638
    },
    {
      "name": "resonant-refined",
      "d": 0.5,
      "O": 0.45800063932261253,
      "G": 0.2,
      "dt": 0.02,
      "detuning": 0,
      "peak": 0.000774125609561242,
      "theory": 0.0007736622151194638,
      "errorFraction": 0.0024701186431994753,
      "drift": 3.8374003974439574e-8,
      "final": 0.000774125609561242,
      "finalPred": 0.0007736622151194638
    },
    {
      "name": "uncoupled",
      "d": 0.5,
      "O": 0.45800063932261253,
      "G": 0,
      "dt": 0.04,
      "detuning": 0,
      "peak": 0,
      "theory": 0,
      "errorFraction": 0,
      "drift": 7.385715106167368e-8,
      "final": 0,
      "finalPred": 0
    },
    {
      "name": "slow",
      "d": 0.5,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": -0.04801320544187365,
      "peak": 0.00013444756971992642,
      "theory": 0.0001345752513524789,
      "errorFraction": 0.0077792219939465225,
      "drift": 7.628028342310245e-8,
      "final": 0.0001340382196999376,
      "finalPred": 0.00013421247657350815
    },
    {
      "name": "equal",
      "d": 1,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0.16278024358402965,
      "peak": 0.00003146425378282569,
      "theory": 0.0000314466093530485,
      "errorFraction": 0.007768345155209797,
      "drift": 7.300849436120416e-8,
      "final": 0.000017700779653755042,
      "finalPred": 0.00001780402417660592
    },
    {
      "name": "golden-fast",
      "d": 1.618033988749895,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0.47875270014366567,
      "peak": 0.000008542858819089528,
      "theory": 0.000008539109803363456,
      "errorFraction": 0.01218385790660833,
      "drift": 7.317538841533633e-8,
      "final": 0.0000058240353321356704,
      "finalPred": 0.000005839551334555513
    },
    {
      "name": "golden-slow",
      "d": 0.6180339887498948,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": -0.004894442410761091,
      "peak": 0.0005674705652021999,
      "theory": 0.0005676693639559575,
      "errorFraction": 0.007882993656734649,
      "drift": 1.4372420298336408e-7,
      "final": 0.0005674705652021999,
      "finalPred": 0.0005676693639559575
    },
    {
      "name": "non-golden",
      "d": 0.7,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0.02798270303084127,
      "peak": 0.00020569632794579317,
      "theory": 0.000205293604193983,
      "errorFraction": 0.006668577475419318,
      "drift": 8.282106800372446e-8,
      "final": 0.0000715551375707173,
      "finalPred": 0.00007039784904219154
    },
    {
      "name": "random0",
      "d": 0.9683034834684805,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0.14770567045013838,
      "peak": 0.00003514935969785113,
      "theory": 0.0000351350937272908,
      "errorFraction": 0.008436186825306238,
      "drift": 7.305134808177627e-8,
      "final": 0.000027763673939139502,
      "finalPred": 0.00002764519890258567
    },
    {
      "name": "random1",
      "d": 1.0627087370492518,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0.19305041705911197,
      "peak": 0.000025831817486458254,
      "theory": 0.00002581248433800666,
      "errorFraction": 0.00826513637314522,
      "drift": 7.246152455842036e-8,
      "final": 0.000012386411677895625,
      "finalPred": 0.000012466886921010019
    },
    {
      "name": "random2",
      "d": 0.867425270541571,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0.100882769442734,
      "peak": 0.00005348741961554614,
      "theory": 0.00005345774572704486,
      "errorFraction": 0.0066789142774543436,
      "drift": 7.3569586866995e-8,
      "final": 0.00003326092235956633,
      "finalPred": 0.00003344255837084893
    },
    {
      "name": "random3",
      "d": 1.2553365733008832,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0.2891175687731451,
      "peak": 0.00001605262838980523,
      "theory": 0.0000160493364617923,
      "errorFraction": 0.009286317822107962,
      "drift": 7.278088354212287e-8,
      "final": 0.000009971077452043851,
      "finalPred": 0.000010011726291449435
    },
    {
      "name": "random4",
      "d": 1.4165620172629134,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0.3722833365598772,
      "peak": 0.000011789855512811106,
      "theory": 0.000011787951927045918,
      "errorFraction": 0.011169389775836647,
      "drift": 7.30602311982409e-8,
      "final": 0.000006132280927136725,
      "finalPred": 0.000006120286770478515
    },
    {
      "name": "random5",
      "d": 0.9986729154363274,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0.16214592240423842,
      "peak": 0.000031452219628894454,
      "theory": 0.000031437330904111516,
      "errorFraction": 0.007824597422894868,
      "drift": 7.279541414106916e-8,
      "final": 0.00001624517852114237,
      "finalPred": 0.000016349514862431906
    },
    {
      "name": "phase0",
      "d": 0.5,
      "O": 0.45800063932261253,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0,
      "peak": 0.0007742429773056759,
      "theory": 0.0007736622151194635,
      "errorFraction": 0.008088455229947366,
      "drift": 2.0760811603182106e-7,
      "final": 0.0007742429773056759,
      "finalPred": 0.0007736622151194635
    },
    {
      "name": "phase1",
      "d": 0.5,
      "O": 0.45800063932261253,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0,
      "peak": 0.0007742429773056763,
      "theory": 0.0007736622151194642,
      "errorFraction": 0.00808845522994717,
      "drift": 2.0760811869635631e-7,
      "final": 0.0007742429773056763,
      "finalPred": 0.0007736622151194642
    },
    {
      "name": "phase2",
      "d": 0.5,
      "O": 0.45800063932261253,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0,
      "peak": 0.0007742429773056761,
      "theory": 0.000773662215119464,
      "errorFraction": 0.008088455229948546,
      "drift": 2.0760811691999947e-7,
      "final": 0.0007742429773056761,
      "finalPred": 0.000773662215119464
    },
    {
      "name": "phase3",
      "d": 0.5,
      "O": 0.45800063932261253,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0,
      "peak": 0.0007742429773056763,
      "theory": 0.0007736622151194635,
      "errorFraction": 0.00808845522994801,
      "drift": 2.076081180302225e-7,
      "final": 0.0007742429773056763,
      "finalPred": 0.0007736622151194635
    },
    {
      "name": "phase4",
      "d": 0.5,
      "O": 0.45800063932261253,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0,
      "peak": 0.0007742429773056742,
      "theory": 0.0007736622151194643,
      "errorFraction": 0.00808845522994967,
      "drift": 2.0760811625386566e-7,
      "final": 0.0007742429773056742,
      "finalPred": 0.0007736622151194643
    },
    {
      "name": "phase5",
      "d": 0.5,
      "O": 0.45800063932261253,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0,
      "peak": 0.000774242977305677,
      "theory": 0.000773662215119464,
      "errorFraction": 0.008088455229948402,
      "drift": 2.0760811714204408e-7,
      "final": 0.000774242977305677,
      "finalPred": 0.000773662215119464
    },
    {
      "name": "phase6",
      "d": 0.5,
      "O": 0.45800063932261253,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0,
      "peak": 0.0007742429773056769,
      "theory": 0.0007736622151194646,
      "errorFraction": 0.008088455229946123,
      "drift": 2.0760811714204408e-7,
      "final": 0.0007742429773056769,
      "finalPred": 0.0007736622151194646
    },
    {
      "name": "phase7",
      "d": 0.5,
      "O": 0.45800063932261253,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0,
      "peak": 0.0007742429773056754,
      "theory": 0.0007736622151194649,
      "errorFraction": 0.008088455229947448,
      "drift": 2.076081178081779e-7,
      "final": 0.0007742429773056754,
      "finalPred": 0.0007736622151194649
    },
    {
      "name": "non-golden-resonant-fixed-gap",
      "d": 0.630589222297095,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.04,
      "detuning": 0,
      "peak": 0.0005904308588072755,
      "theory": 0.000590118460908389,
      "errorFraction": 0.007854301021570666,
      "drift": 1.5048858537092258e-7,
      "final": 0.0005904308588072755,
      "finalPred": 0.000590118460908389
    },
    {
      "name": "non-golden-resonant-fixed-gap-refined",
      "d": 0.630589222297095,
      "O": 0.4,
      "G": 0.2,
      "dt": 0.02,
      "detuning": 0,
      "peak": 0.0005903415156463418,
      "theory": 0.000590118460908389,
      "errorFraction": 0.0022128391447667132,
      "drift": 2.4090254457931337e-8,
      "final": 0.0005903415156463418,
      "finalPred": 0.000590118460908389
    }
  ],
  "powerControls": [
    {
      "a": 0.5,
      "difference": 1.08055681285561,
      "atDifferenceIndex": 2.449489742783178,
      "ratio": 0.4411354715973832
    },
    {
      "a": 1,
      "difference": 6,
      "atDifferenceIndex": 6,
      "ratio": 1
    },
    {
      "a": 1.5,
      "difference": 25.30253280641045,
      "atDifferenceIndex": 14.696938456699069,
      "ratio": 1.7216192937704793
    },
    {
      "a": 2,
      "difference": 96,
      "atDifferenceIndex": 36,
      "ratio": 2.6666666666666665
    },
    {
      "a": "log",
      "difference": 0.7884573603642703,
      "atDifferenceIndex": 1.791759469228055,
      "ratio": 0.44004643140184546
    }
  ]
}
~~~

Standalone reproduction:

~~~javascript
function experiment(){
 const N=64,m=11,n=5,q=m-n,A=.02,T=200,g=.2,phi=(1+Math.sqrt(5))/2;
 const k=j=>2*Math.PI*j/N,w=j=>2*Math.abs(Math.sin(k(j)/2)),delta=w(m)-w(n),b=w(q);
 const gap=d=>Math.sqrt(delta*delta-d*d*b*b);
 let seed=20261202;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const co=Float64Array.from({length:N},(_,i)=>Math.cos(k(q)*i)),si=Float64Array.from({length:N},(_,i)=>-Math.sin(k(q)*i));
 function run(name,d,O,G,dt,phase=[0,0]){
  let x=new Float64Array(N),y=new Float64Array(N),p=new Float64Array(N),r=new Float64Array(N),a=new Float64Array(N),z=new Float64Array(N),s=new Float64Array(N);
  for(let i=0;i<N;i++){let u=k(m)*i+phase[0],v=k(n)*i+phase[1];x[i]=A*(Math.cos(u)+Math.cos(v));p[i]=A*(w(m)*Math.sin(u)+w(n)*Math.sin(v));}
  const O2=O*O,d2=d*d,nu=Math.sqrt(O2+d2*b*b);
  function force(){for(let i=0;i<N;i++){let j=(i+1)%N,l=(i+N-1)%N,dx=x[j]-x[i],Y=y[i]+G*dx*dx;s[i]=dx+2*O2*G*dx*Y;z[i]=d2*(y[j]+y[l]-2*y[i])-O2*Y;}for(let i=0;i<N;i++)a[i]=s[i]-s[(i+N-1)%N];}
  function energy(){let E=0;for(let i=0;i<N;i++){let j=(i+1)%N,dx=x[j]-x[i],dy=y[j]-y[i],Y=y[i]+G*dx*dx;E+=.5*(p[i]**2+r[i]**2+dx*dx+d2*dy*dy+O2*Y*Y);}return E;}
  function project(v){let R=0,I=0;for(let i=0;i<N;i++){R+=v[i]*co[i];I+=v[i]*si[i];}return [R/N,I/N];}
  let F=project(Float64Array.from(x,(v,i)=>-O2*G*(x[(i+1)%N]-v)**2));
  function pred(t){let R,I;if(Math.abs(nu-delta)<1e-10){R=t*Math.sin(nu*t)/(2*nu);I=(t*Math.cos(nu*t)-Math.sin(nu*t)/nu)/(2*nu);}else{R=(Math.cos(delta*t)-Math.cos(nu*t))/(nu*nu-delta*delta);I=(-Math.sin(delta*t)+delta/nu*Math.sin(nu*t))/(nu*nu-delta*delta);}return [F[0]*R-F[1]*I,F[0]*I+F[1]*R];}
  let E0=energy(),drift=0,peak=0,theory=0,err=0,final=0,finalPred=0;
  force();let steps=Math.round(T/dt);for(let j=1;j<=steps;j++){for(let i=0;i<N;i++){p[i]+=.5*dt*a[i];r[i]+=.5*dt*z[i];x[i]+=dt*p[i];y[i]+=dt*r[i];}force();for(let i=0;i<N;i++){p[i]+=.5*dt*a[i];r[i]+=.5*dt*z[i];}if(j%20===0||j===steps){let t=j*dt,u=project(y),v=pred(t);final=Math.hypot(...u);finalPred=Math.hypot(...v);peak=Math.max(peak,final);theory=Math.max(theory,finalPred);err=Math.max(err,Math.hypot(u[0]-v[0],u[1]-v[1]));drift=Math.max(drift,Math.abs(energy()/E0-1));}}
  if(drift>0.001||err>0.15*Math.max(theory,1e-12))throw Error(JSON.stringify({name,drift,err,theory}));
  return {name,d,O,G,dt,detuning:nu-delta,peak,theory,errorFraction:theory?err/theory:0,drift,final,finalPred};
 }
 let rows=[run("resonant-positive-control",.5,gap(.5),g,.04),run("resonant-refined",.5,gap(.5),g,.02),run("uncoupled",.5,gap(.5),0,.04),run("slow",.5,.4,g,.04),run("equal",1,.4,g,.04),run("golden-fast",phi,.4,g,.04),run("golden-slow",1/phi,.4,g,.04),run("non-golden",.7,.4,g,.04),...Array.from({length:6},(_,i)=>run("random"+i,.3+1.3*rnd(),.4,g,.04)),...Array.from({length:8},(_,i)=>run("phase"+i,.5,gap(.5),g,.04,[2*Math.PI*rnd(),2*Math.PI*rnd()]))];
 rows.push(run("non-golden-resonant-fixed-gap",Math.sqrt(delta*delta-.4*.4)/b,.4,g,.04));
 rows.push(run("non-golden-resonant-fixed-gap-refined",Math.sqrt(delta*delta-.4*.4)/b,.4,g,.02));
 const powerControls=[.5,1,1.5,2].map(a=>({a,difference:m**a-n**a,atDifferenceIndex:q**a,ratio:(m**a-n**a)/q**a}));
 powerControls.push({a:"log",difference:Math.log(m/n),atDifferenceIndex:Math.log(q),ratio:Math.log(m/n)/Math.log(q)});
 return {N,m,n,A,T,g,delta,b,rows,powerControls};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

RESUME HERE / manager handoff: audit the reciprocal force signs, triangle inequality and secular limit. SC18 fulfills the actual multiple-branch mixing and optical beat-port experiment; response determined by detuning and drive, not arithmetic. Test only a genuinely new physical selection mechanism on next cycle (e.g. autonomous broadband branch mixing with no two-mode preparation and independently fixed invariants); avoid depth sweeps, tuned resonance ladders, or redoing SC14-17. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped leading-order selection and conservation identities, numerical receipt local only, P1 OPEN. No user notification warranted.
