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
