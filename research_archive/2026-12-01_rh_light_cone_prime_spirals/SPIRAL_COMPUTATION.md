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
