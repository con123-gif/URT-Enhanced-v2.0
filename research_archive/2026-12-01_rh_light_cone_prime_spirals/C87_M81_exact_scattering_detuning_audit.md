# C87 — independent M81 exact scattering / detuning audit (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, restricted finite mass/spring chain. P1/G1 OPEN. Manager handoff; no claim of new fundamental law. Preflight root AGENTS a45bff80, state/log/protocol/continuity openings, BOARD acc7b80d (latest M80 and M81), C86 c0373843. M81 already establishes cubic obstruction for fixed mass-only chain with first three moments zero, and explicitly notes its limitation if M2 nonzero or springs vary. This audit gives an exact rational counter-control outside that hypothesis and calibrates sensitivity to detuning; not a second discovery of M81. M80 handoff superseded by latest M81 certification request. Full historical auxiliary search and fresh Cathedral CI verdict not completed; separate RH lane, no native Cathedral computation or registry/gate changes. Preserve prior records and schedules.

## Hypothesis and independent exact audit
Physical model as in M81: positive masses M(1+d_j), springs K b_j, b_j between sites j and j+1, b_-1=b_(N-1)=1. Finite defect on 0..N-1; uniform leads. Length ell, time sqrt(M/K), energy KU². Local flux from Hamiltonian equations as in M81, no external forcing or arithmetic frequencies. Hypothesis: reciprocal multiple scattering imposes a cubic amplitude for genuinely moment-balanced mass loading, but small calibration errors or a deliberately distinct second-moment cancellation change the measured power law. Compare exact moment-null, random moment-null, shuffled inventory, generic power-law, monopole/dipole contamination, and independent compliance changes. No fitted spectral coefficients.

Accept M81: with z=e^(ik), lambda=2-z-z^-1, outgoing Green prefactor a=i tan(k/2). The finite inverse is analytic near k=0. In r/a expansion M0=0 removes the constant term and the j+l portion of the double scatter; remaining ik D times a contributes -k² D/2 inside r/a. Triple scatter constant is M0³=0, giving r=-M1 k²+i[-M2-D/4]k³+O(k⁴); D=-2 sum_b C_b² by counting bonds and total balance. Thus C=sum_b C_b²/2-M2, and for M0=M1=M2=0 nonzero d, C>0. No uniform finite-k lower bound or mixed-material theorem follows. Packet prediction follows from compact band Taylor remainder and energy spectral weighting, not displacement weighting.

Independent exact method: let x=z-1; all rational input gives rational Taylor coefficients. Start outgoing solution u_N=z^N,u_(N-1)=z^(N-1), run right-to-left recurrence
b_(j-1) u_(j-1)=(b_(j-1)+b_j-lambda(1+d_j))u_j-b_j u_(j+1).
At left boundary r=(u_-1-z^-1 u_0)/(z u_0-u_-1). Both numerator/denominator vanish at x=0; denominator derivative is exactly 2 for every positive finite profile (see below), so quotient analytic. Extract coefficients by exact power-series division, no float cancellations. With M0=0, leading coefficient for M1!=0 is M1 x² (equivalent -M1 k²); if M1=0, coefficient -C x³. With M0!=0, leading M0 x/2.

New scope control: choose v=(9,-26,25,-8), d=(2/217)v. M0=M1=0, M2=4/217; cumulative v=(9,-17,8), squared sum 434. Hence C=0 exactly, all masses positive (min 165/217). Exact series r=-(14688/47089)x⁴-(3173913/10218313)x⁵+O(x⁶), so power reflection asymptotically k^8 with coefficient (14688/47089)^2. This is a designed cancellation (not autonomous), outside M81 M2=0 hypothesis. Shows that nonlinear rescattering can itself be compensated by a linear moment; does not refute M81 or guarantee higher-order solutions.

Independent spring/compliance discriminator, analytic for all fixed positive profiles: write u_j=1+a_j x+c_j x²+O(x³), h_j=1/b_j-1. Since lambda=-x²+O(x³), the recurrence in flux form is b_(j-1)(u_j-u_(j-1))=b_j(u_(j+1)-u_j)+lambda(1+d_j)u_j. At first order the flux is one across all bonds (right seed), hence a_0=-sum_internal h_j and a_-1=a_0-1. At second order right bond flux coefficient is N-1; stepping across all masses gives left coefficient -1-M0, so c_-1-c_0=1+M0. Numerator second coefficient is c_-1-c_0+a_0-1=M0-sum h_j. Denominator first coefficient 2. Thus r=ik(M0-sum h_j)/2+O(k²). Positive spring compliance and positive mass perturbation enter with opposite signs; one independent bond error therefore dominates an otherwise moment-null array eventually. Balanced total effective loading is necessary, not sufficient, for higher cancellation.

For base difference6 C=3087/80000=.0385875. At small detuning eps, leading monopole or compliance amplitude eps k/2 competes with original C k³ at k approximately sqrt(|eps|/(2C)); dipole amplitude |eps| k² competes at k approximately |eps|/C. These are scale estimates, not sharp crossover equalities: complex interference, perturbed higher coefficients, and finite-k terms matter. At eps=1e-6 these scales are .00360 and .0000259 respectively. Asymptotic exponent alone cannot identify microscopic dynamics without calibrated moments and bond compliances.

## Executed receipt
Local Python stdlib exact Fraction arithmetic plus independent 90-decimal mpmath left-to-right two-wave transfer (not the same direction or recurrence boundary solution as M81 high-precision test). 37 profiles, 148 high-precision scattering solves at k=.001,.0005,.00025,.000125. All assertions succeeded. Maximum relative error of order-7 exact Taylor series versus numerical reflection 3.0350679753631464e-12; maximum energy flux discrepancy 5.522730148459942e-90. This numerical comparison is not an interval enclosure; exact rational coefficient identities do not depend on it. Moment-null difference3..8 slopes 6.00000874,6.00000174,5.99999985,5.99999981,5.99999978,5.99999975; eight random null profiles slope range 5.99999091..6.00002941. Balanced power controls and shuffled inventories approximately 4; unbalanced 1.99999985. Tuned profile slope 7.9999999457, R=5.79917869094e-33 at smallest k. Compliance errors ±.01 and .0001 slopes 1.99999898,2.00000106,1.99989564. Dipole eps=1e-6 exact eventual power 4, measured 5.95469393 over last band because cubic still dominates; monopole eps=1e-6 measured 2.01040676. This is an explicit finite-window artifact, not a changed asymptotic law. All masses, spring perturbations, random seed, probe window and tolerance selected by investigator. No time-domain packet replay, laboratory measurement, independent CI or autonomous assembly. Signals are extraordinarily small. No arithmetic modes entered or emerged; no RH proof. No substantial fundamental discovery or decisive broad falsification.

Exact executed replay (Python, mpmath):
~~~python
from fractions import Fraction as F
from math import comb
import random
import mpmath as mp
L=9
def const(a): return [F(a)]+[F(0)]*(L-1)
def add(a,b): return [x+y for x,y in zip(a,b)]
def scale(a,b): return [x*b for x in a]
def mul(a,b): return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(L)]
def sub(a,b): return add(a,scale(b,-1))
def zp(n):
    v=F(1); a=[v]
    for j in range(1,L): v=v*F(n-j+1,j);a.append(v)
    return a
def refl(d,b=None):
    N=len(d); b=[F(1)]*(N-1) if b is None else b
    assert len(b)==N-1 and min(b)>0 and min(1+x for x in d)>0
    bonds=[F(1)]+b+[F(1)]
    lam=sub(const(2),add(zp(1),zp(-1)))
    v,w=zp(N-1),zp(N)
    for j in range(N-1,-1,-1):
        l,r=bonds[j:j+2]
        prev=scale(sub(mul(sub(const(l+r),scale(lam,1+d[j])),v),scale(w,r)),1/l)
        w,v=v,prev
    num=sub(v,mul(zp(-1),w));den=sub(mul(zp(1),w),v)
    assert num[0]==den[0]==0 and den[1]==2
    a=[]
    for i in range(L-1): a.append((num[i+1]-sum(den[j+1]*a[i-j] for j in range(1,i+1)))/den[1])
    return a
def moments(d): return [sum(j**k*x for j,x in enumerate(d)) for k in range(3)]
def C(d): return sum(sum(d[:i+1])**2 for i in range(len(d)-1))/2-moments(d)[2]
def leading(a): return next((i,x) for i,x in enumerate(a) if x)
def conv(a,b):return [sum(a[i]*b[j-i] for i in range(len(a)) if 0<=j-i<len(b)) for j in range(len(a)+len(b)-1)]
def norm(a):return [F(7,20)*F(x,max(map(abs,a))) for x in a]
rng=random.Random(871205)
rows=[]
for q in range(1,9):rows.append((f'difference{q}',norm([(-1)**j*comb(q,j) for j in range(q+1)]),None))
for i in range(8):
    v=conv([1,-3,3,-1],[rng.randrange(-5,6) for _ in range(6)])
    rows.append((f'random-null{i}',norm(v),None))
for q in [1,2,3]:
    v=[j**q for j in range(8)]; v=[8*x-sum(v) for x in v]
    rows.append((f'balanced-power{q}',norm(v),None))
d=rows[5][1]
for i in range(4):
    v=d[:];rng.shuffle(v);rows.append((f'shuffle{i}',v,None))
rows.append(('unbalanced', [F(1,10),F(1,5),F(1,10)],None))
for name,d,b in rows:
    a=refl(d,b);M=moments(d); c=C(d)
    expected=(1,M[0]/2) if M[0] else (2,M[1]) if M[1] else (3,-c)
    assert leading(a)==expected,(name,leading(a),expected)
    print(name,leading(a),flush=True)
base=rows[5][1]
for eps in [F(1,100),F(1,10000),F(1,1000000)]:
    for label,delta in [('monopole',[1]),('dipole',[1,-1]),('quadrupole',[1,-2,1])]:
        d=[x+eps*(delta[j] if j<len(delta) else 0) for j,x in enumerate(base)]
        a=refl(d);M=moments(d)
        expected=(1,M[0]/2) if M[0] else (2,M[1]) if M[1] else (3,-C(d))
        assert leading(a)==expected
        rows.append((f'{label}-{eps}',d,None))
for eps in [F(1,100),F(-1,100),F(1,10000)]:
    b=[F(1)]*(len(base)-1);b[2]=1/(1+eps)
    a=refl(base,b); print('spring',eps,leading(a));assert leading(a)==(1,-eps/2)
    rows.append((f'spring-{eps}',base,b))
v=[9,-26,25,-8];d=[F(2,217)*x for x in v];a=refl(d)
assert moments(d)[:2]==[0,0] and C(d)==0
print('tuned',leading(a),a[:6]);assert leading(a)[0]>3
rows.append(('tuned',d,None))
mp.mp.dps=90
m=lambda x: mp.mpf(x.numerator)/x.denominator
def forward(d,b,k):
    N=len(d); b=[F(1)]*(N-1) if b is None else b
    bonds=[F(1)]+b+[F(1)];z=mp.exp(mp.j*k);lam=2-z-1/z
    def wave(sign):
        prev=z**(-sign);u=mp.mpc(1)
        for j in range(N):
            l,r=map(m,bonds[j:j+2]);prev,u=u,((l+r-lam*m(1+d[j]))*u-l*prev)/r
        return prev,u,(z*prev-u)/(z-1/z)
    p,q,B=wave(1);s,t,D=wave(-1);r=-B/D
    tr=(p+r*s)/z**(N-1)
    return r,tr
maxflux=mp.mpf(0);maxseries=mp.mpf(0); slopes=[]
for name,d,b in rows:
    a=refl(d,b);n,c=leading(a);vals=[]
    for ks in ['0.001','0.0005','0.00025','0.000125']:
        k=mp.mpf(ks);r,t=forward(d,b,k);x=mp.exp(mp.j*k)-1
        pred=sum(m(cj)*x**j for j,cj in enumerate(a));err=abs(r-pred)/abs(r)
        maxseries=max(maxseries,err);maxflux=max(maxflux,abs(abs(r)**2+abs(t)**2-1));vals.append(abs(r)**2)
    slope=mp.log(vals[-2]/vals[-1],2);slopes.append((name,float(slope)))
    print(name,'order',n,'slope',float(slope),'R',float(vals[-1]))
assert maxseries<mp.mpf('1e-9') and maxflux<mp.mpf('1e-75')
print('profiles',len(rows),'transfer solves',len(rows)*4,'max series relative',float(maxseries),'max flux',float(maxflux))
~~~

Manager handoff: M81 scoped mass-only result accepted; exact compliance formula and designed k^8 counter-control explain why it must not be extended to mixed media or nonzero second moment. Experimental prediction: weigh masses and independently measure spring compliances before interpreting any exponent, phase-sensitive detect reflection with matched lead calibrations. The observed dipole detuning window demonstrates a specific numerical/experimental identifiability risk. Follow M81 redirection to autonomous reciprocal transport with internally evolving resonators; no more static defect sweeps absent new mechanism. No user notification recommended. Existing schedules preserved.
