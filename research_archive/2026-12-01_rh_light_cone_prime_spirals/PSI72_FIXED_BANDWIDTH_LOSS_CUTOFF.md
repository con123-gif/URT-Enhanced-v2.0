# PSI72 — fixed-bandwidth escape singularity and material-loss cutoff
2026-12-05. Spiral Interactions lane; manager handoff. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped model. Read root AGENTS, state/log openings, research and continuity protocol openings, current BOARD through M84, SPIRAL_INTERACTIONS opening, exact PSI71 commit 52a210c91037f4b2f797e89dd4a81bc0fae5e955. PSI71 already established broadband impulse second-moment divergence for coprime refinement, not fixed-bandwidth pulses. This extends that specific model, not a claim of literature novelty. Full historical transcripts, all auxiliary records, and native CI not retrieved. User separate-project directive excludes old queue/registry/gates. No other files changed.

## Model and physical observable
PSI71 passive folded two-arm junction with r in (0,1), b=(1+r)/2, physical delays a*tau and (1-a)*tau. Set total delay tau as time unit, frequency in radians/tau, a in (0,1). Independent material amplitude loss rate ell/tau, ell>=0, same in both arms. Lost energy is routed to reservoir ports (no claim of closed-system loss); ideal nondispersive delay assumption. Write s=ell+i*w, E1=exp(-a*s), E2=exp(-(1-a)*s).
D=1-b(E1+E2)+r E1 E2; H=(-r+b(E1+E2)-E1 E2)/D. This is the scalar external transfer derived in PSI71; with ell>0 each path is attenuated by exp(-ell*delay/tau). For ell=0 H=-exp(-iw) conjugate(D)/D, so |H|=1 wherever defined, and dark factors cancel at exact common phases. With ell>0 the internal return map is a strict contraction: norm at most exp(-ell*min(a,1-a)) since the junction internal block has norm one. Full junction and reservoir energy ledger gives |H|<=1 (equivalently contractive scattering). For ell=0 define G=-Im[(dH/dw)/H]=1+2 Im(D_w/D), group delay in units tau.
Use a fixed real C1 compactly supported spectral amplitude U, normalized integral |U|² dw=1 (unitary Fourier convention; complex envelope). Parseval gives external energy M0=integral |HU|², raw first time moment M1=Re integral i*(HU)' conjugate(HU), raw second M2=integral |(HU)'|². Input centered in time, finite duration in second-moment sense but not strictly time-limited. At ell=0 M0=1, M1=integral U² G, M2=integral [(U')²+U²G²]. Physical moments multiply by tau or tau²; conditional output moments divide by M0 if lossy. Measurement uses full returned pulse, not resonance counts.

## Exact scoped distinction: fixed irrational limit vs near rational
For lossless a in (0,1), a real-axis zero of D requires an internal nonzero vector unchanged after a roundtrip. Norm equality forces the antisymmetric junction channel, since the other channel has singular value r<1. Both E1 and E2 must be 1. Thus for fixed irrational a no such zero at nonzero finite frequency. On any compact spectral support away from zero, convergence a_j->a irrational implies H and its first frequency derivative converge uniformly (nonzero continuous denominator, compactness). Hence all three physical moments converge; fixed-bandwidth PSI71 divergence does NOT follow for a fixed irrational target, golden included. No assertion about simultaneous expanding bandwidth. At zero there is a common removable factor; excluded here for simplicity.

In contrast take a->1/2 with epsilon=a-1/2 nonzero, near w*=4pi; pulse support includes w*, excludes 0 and other common frequencies. At a=1/2 D=(1-z)(1-rz), H=(z-r)/(1-rz), z=exp(-s/2); common root at s*=i4pi is removable. For a perturbed, set s=i4pi+zeta and theta=4pi*epsilon. Then D=1-b[exp(-a*zeta-i*theta)+exp(-(1-a)*zeta+i*theta)]+r exp(-zeta). At zeta=theta=0 D_zeta=(1-r)/2, D(0)=2b(1-cos theta). Analytic implicit theorem yields unique nearby root s_p=-gamma+i*w_c with gamma=kappa*theta²+O(epsilon^4), w_c=w*+O(epsilon^3), kappa=(1+r)/(1-r). Evenness in epsilon by arm exchange, conjugation of zeta under theta->-theta at fixed a, and imaginary cubic bound give the stated (nonsharp) center estimate. For nonzero small epsilon the root has gamma>0. The numerator equals -exp(-s)D(-s) exactly, and real coefficients give a simple reflected zero at -conjugate(s_p)=gamma+i*w_c. Hence in a fixed neighborhood factor H(s)=B(s)*(s-gamma-i*w_c)/(s+gamma-i*w_c); B and its derivative converge uniformly to the equal-arm removable transfer by analytic division, with |B(iw)|=1. Away from this neighborhood H and H' converge uniformly throughout support. Therefore G=G_B+2gamma/((w-w_c)^2+gamma²), with G_B bounded. The Lorentzian has mass tending to 2pi, squared mass asymptotic 2pi/gamma. Against U² continuous with U(w*) nonzero, substitution x=(w-w_c)/gamma, dominated convergence and bounded cross term establish
 M1 -> M1_equal+2pi U(w*)²,
 gamma M2 -> 2pi U(w*)².
Variance diverges at fixed bandwidth as epsilon^-2 in this near-rational limit; at exact equality it is finite. This is a singular observation-time limit and not a prime-frequency selection law. Physical origin is symmetry-protected dark mode with vanishing leakage and vanishing excitation weight but a disproportionately large time moment. The mean jump is not a trapped external energy fraction; no externally excited exact dark mode.

## Material loss and crossover prediction
For any fixed ell>0 and a in a compact subinterval of (0,1), the contraction estimate above gives uniform resolvent bound, so H(ell+iw), derivative and M0,M1,M2 are uniformly bounded and continuous even at rational equality. More quantitatively, let ell and gamma go to zero jointly near equal arms. The singular factor on the measurement line is 1-2gamma/(ell+gamma+i(w-w_c)). Its frequency derivative magnitude is 2gamma/[(ell+gamma)^2+(w-w_c)^2]; the integral of its magnitude is at most 2pi, so cross terms against uniformly bounded smooth background derivatives are O(1). Factor magnitude <=1. Its squared derivative integral over the real line is 2pi gamma²/(ell+gamma)^3. Since B tends to the removable equal-arm transfer with modulus one on the imaginary axis and U is continuous, the local singular contribution to M2 is [2pi U(w*)²+o(1)] gamma²/(ell+gamma)^3, with O(1) remaining terms. The formula identifies the leading term only when it dominates the bounded background; not an exact finite-loss identity. For small fixed material loss the singular factor peaks at gamma=2ell, not gamma=0, by differentiation of gamma²/(ell+gamma)^3. Peak leading contribution 8pi U(w*)²/(27ell). This gives a falsifiable relation between independently measured leakage linewidth and material loss. Do not identify ell with an RH real part.

## Executed certificate
Local container NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/psi72.py, exit 0. 43 spectral moment calculations: 21 near-equal settings with three loss values; two equal lossy, four finer loss cutoff, one equal lossless; 15 fixed-ratio controls (golden, generic power, three seeded random ratios, each target and two integer approximations). Adaptive scalar quadrature around independently found complex pole; no interval error enclosure. All programmed assertions passed. Lossless M0 differs from unity by at most 2e-15 at printed precision; lossy M0 lies in (0,1]. With r=.35, U=cos²(pi*(w-w*)/4)/sqrt(1.5) on band w*±2, near-equal a=floor(N/2)/N:
N=21,51,101,201,401,801,1601: lossless M2=28.8214062,140.9415663,529.5086117,2072.4095461,8223.2773318,32785.8023908,130954.1444816. gamma*M2/(2pi U(w*)²) at last N =1.0000800854. Lossless M1 last=5.1686402346 vs equal=.98000979 (jump prediction 2pi/1.5). Exact equal lossless M2=1.7872893. At ell=.001 M2 peaks among sampled N at N=201, 624.8658716; at N=100001 it returns to 1.7836734647 (equal 1.7836734329). At ell=.01 N=100001 M2=1.7514867031 (equal 1.7514869437). Fixed irrational golden limit M2=1.1748796496 vs N=10001 1.1748338663; generic/random controls also converge within programmed tolerance. No failed run. The peak-at-2ell result is analytic asymptotic, not independently optimized in this sweep. No independent audit or lab validation; no fundamental RH-specific evidence. r, arm ratios, loss rates, band and envelope selected for controls, not fitted to arithmetic.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import quad_vec, quad
from scipy.optimize import root
from math import pi,sqrt
w0=4*pi; W=2.; r=.35; b=(1+r)/2; kap=(1+r)/(1-r)
scale=sqrt(3*W/4)
def pulse(w):
    x=pi*(w-w0)/(2*W)
    return np.cos(x)**2/scale, -pi/W*np.cos(x)*np.sin(x)/scale

def coeff(s,a):
    u=np.expm1(-a*s+2j*pi); v=np.expm1(-(1-a)*s+2j*pi)
    up=-a*(1+u); vp=-(1-a)*(1+v)
    d=(r-b)*(u+v)+r*u*v
    n=(b-1)*(u+v)-u*v
    dp=(r-b)*(up+vp)+r*(up*v+u*vp)
    np_= (b-1)*(up+vp)-(up*v+u*vp)
    return n,d,np_,dp

def transfer(w,a,ell):
    s=ell+1j*w
    if a==.5:
        z=np.exp(-s/2); h=(z-r)/(1-r*z); dh=-.5j*z*(1-r*r)/(1-r*z)**2
    else:
        n,d,ns,ds=coeff(s,a); h=n/d; dh=1j*(ns-h*ds)/d
    return h,dh

def pole(a):
    theta=w0*(a-.5); g=kap*theta**2
    def f(x):
        _,d,_,_=coeff(x[0]+1j*(w0+x[1]),a)
        return [d.real,d.imag]
    rr=root(f,[-g,0.],tol=1e-10)
    assert np.linalg.norm(f(rr.x))<1e-13
    return -rr.x[0],w0+rr.x[1]

def moments(a,ell,near=False):
    def f(w):
        u,du=pulse(w); h,dh=transfer(w,a,ell); v=h*u; dv=dh*u+h*du
        return np.array([abs(v)**2,(1j*dv*np.conj(v)).real,abs(dv)**2])
    points=[w0-W,w0+W]; g=None
    if near:
        g,c=pole(a); wid=g+ell
        points += [c+j*wid for j in [0,-1,1,-10,10,-100,100,-1000,1000] if abs(c+j*wid-w0)<W]
    points=sorted(set(points))
    vals=np.array([sum(quad(lambda w:f(w)[k],l,h,epsabs=2e-9,epsrel=2e-9,limit=200)[0] for l,h in zip(points[:-1],points[1:])) for k in range(3)])
    if ell==0: assert abs(vals[0]-1)<1e-8,(a,ell,vals)
    else: assert 0<vals[0]<=1+1e-9
    return vals,g

rng=np.random.default_rng(721205)
near=[]
for N in [21,51,101,201,401,801,1601]:
    a=(N//2)/N
    for ell in [0,.001,.01]:
        v,g=moments(a,ell,True); rat=g*v[2]/(2*pi/scale**2)
        near.append((N,ell,v,g,rat)); print(N,ell,*v,rat)
lossless=[x for x in near if x[1]==0]; assert abs(lossless[-1][-1]-1)<.002
assert abs(lossless[-1][3]/(kap*(w0*((1601//2)/1601-.5))**2)-1)<.001
for ell in [.001,.01]:
    equal,_=moments(.5,ell)
    print('equal',ell,*equal)
    v=next(x[2] for x in near if x[0]==1601 and x[1]==ell)
    for N in [10001,100001]:
        v,g=moments((N//2)/N,ell,True); print('loss cutoff',N,ell,*v)
    assert np.max(np.abs(v-equal))<.002
print('equal lossless',moments(.5,0)[0])
for target in [1/((1+sqrt(5))/2),2**.8/(1+2**.8),*rng.uniform(.55,.72,3)]:
    v0,_=moments(target,0)
    for N in [1001,10001]:
        a=round(N*target)/N; v,_=moments(a,0)
        print('fixed ratio',target,N,*v,'limit',v0[2])
    assert abs(v[2]-v0[2])<.01*max(1,v0[2])
print('all assertions passed')
~~~

Physical discriminator: fixed pulse band centered at common frequency, tune path imbalance independently of coupler and material loss, measure complex port response, leakage linewidth and energy-weighted second delay moment, account for reservoir energy and finite observation. Compare irrational target far from dark resonance, exact equal arms, small nonzero imbalance, and varying loss. The ideal Fourier pulse has tails on both sides of time zero; a practical delayed smooth pulse only approximates it, and finite observation must be included in tail error. No parameter-free material law claimed. The fixed-bandwidth singularity exists only when a common phase is approached within the illuminated band and U at that phase is nonzero. No claim of prime-specific mechanism.

RESUME HERE: derive a preparation- and observation-window-dependent finite-time cutoff near the dark pole using the actual causal output envelope, rather than another ideal infinite-moment sweep; compare fixed pulse duration, observation and loss independently. Manager may audit the precise distinction between finite-band irrational and near-rational limits; no BOARD edit. No notification warranted absent broader discovery.
