# SC140 — finite receiver bandwidth at the two-dimensional mass threshold
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated perturbative model only. P1/G1 OPEN. Manager handoff: receiver-integrated growth survives finite momentum resolution; hollowing a single input momentum does not eliminate it throughout a receiver bin. This is conventional threshold phase-space geometry, not an arithmetic spectrum.

## Continuity and scope
Read AGENTS (a45bff80), state (91e1c96f), log (4fccb595), protocol (ca67d897), continuity (61459cfd), native summary (e90c6585; run 47857757096 PASS for native checks, not SC140), SPIRAL_COMPUTATION (b5cf0ec0), BOARD (48863250, M141 primitive return/dwell distinct), SC139 exact commit ccfec1887c0051b4a6afadfdb01273a818172957 patch. SC137–139 are prior reported calculations, not independently rerun. SC139 fixed q=0, whereas this cycle tests nonzero output momentum and finite detector bandwidth. Full historical transcripts and all auxiliary archives not recovered. No general novelty claim. User redirection leaves native gates, queue, registry, protected workflows, manager board and other lanes unchanged.

## Derivation
Same positive Hamiltonian and independent wave dynamics as SC139: light dispersion omega(k)=sqrt(1+|k|²), heavy Omega(q)=sqrt(4+|q|²), common wave speed and light rest frequency used as units. The positive-frequency light packet has compact C² amplitude a(k)=A(|k|²) supported in |k|<=1; the real field is obtained by adding the conjugate. The heavy field is initially zero. Work at leading order in the reciprocal quadratic coupling, not a uniform-in-time nonlinear solution. Up to constant Fourier and coupling factors define the measured heavy rotating source quadrature
J(q,t)=integral_R² a(k)a(q-k) (1-exp(-it x))/(i x) d²k,
x=omega(k)+omega(q-k)-Omega(q).
It is proportional to a demodulated heavy velocity/field combination, not unweighted total physical energy. Strict convexity gives x>=0, equality uniquely at k=q/2 for every q, not only at q=0. Other sign branches remain separated from resonance on the compact input/output domain: |omega(k)-omega(q-k)|<=|q|<Omega(q), and sum branch of opposite sign is also off resonance. Their quadratures stay bounded.

Let q lie along first axis, w=sqrt(1+q²/4), and parameterize relative momentum r=k-q/2 by r_parallel=gamma R cos(theta), r_perp=R sin(theta), gamma=sqrt(1+q²/[4(1+R²)]). This is the Lorentz boost of equal-mass opposite COM momenta at fixed total spatial momentum q. Directly omega(k)=sqrt(w²+R²)+q R cos(theta)/(2sqrt(1+R²)), and the opposite sign gives omega(q-k); squaring checks the dispersion and both energies positive. Consequently x=2(sqrt(w²+R²)-w), R²=w x+x²/4. The map covers the relative plane once up to polar degeneracy: R and gamma R both strictly increase from zero to infinity (differentiate squared gamma R). Its Jacobian is R(gamma+R gamma' cos²(theta)), with R gamma'=-q²R²/[4 gamma(1+R²)²]. Thus
J(q,t)=integral_0^1 G(q,x)(1-exp(-it x))/(i x) dx,
G(q,x)=integral_0^(2pi) ((w+x/2)/2)(gamma+R gamma' cos²(theta)) a(q/2+r)a(q/2-r) dtheta.
The upper bound 1 is sufficient since supported energies sum to <=2sqrt(2), so x<=2sqrt(2)-2<1. At zero detuning G(q,0)=pi w² a(q/2)². On |q|<=1.5 the C² product is even in r, so G(q,x)-G(q,0)=O(x) uniformly. Subtract the constant, divide by x, and bound the resulting integral uniformly in q,t; at fixed q its oscillatory part vanishes by Riemann–Lebesgue. The constant part gives -i log(t)+O(1) as in SC139. Hence uniformly in q, J(q,t)=-i pi w² a(q/2)² log(t)+O(1). Also [J(q,lambda t)-J(q,t)]/log(lambda) -> -i pi w² a(q/2)² pointwise for fixed lambda>1, and is uniformly bounded by the preceding remainder bound.

Define an incoherent disk receiver of radius Q (0<Q<=1.5), normalized measure d²q/(pi Q²). It records the mean squared complex quadrature, or the mean squared complex difference for two equally separated logarithmic times after per-mode demodulation. By bounded convergence both the log²(t)-normalized squared quadrature and the squared log-time difference divided by log²(lambda) have the SAME limit
B(Q)=(2 pi²/Q²) integral_0^Q q (1+q²/4)² |A(q²/4)|^4 dq.
In particular this coefficient is independent of smooth radial phase scrambling but not the magnitude profile, and positive whenever the receiver overlaps the nonzero A(q²/4). Hollowing only the origin by A(s)=s(1-s)^3 suppresses the exact q=0 growth but leaves B(Q)>0 for every Q>0. For small Q, B(Q)~pi² Q^8/1280 (since average q^8 over the disk is Q^8/5). A hole of finite radius r0 eliminates this coefficient only for Q<=2r0. A coherent voltage average across q is a different observable and may cancel phases; no claim for a spatial point detector or for a phase-uncompensated time difference. The finite-bin result has physical units after restoring q=(c/omega0) q_phys, t=omega0 t_phys and calibrating Fourier, coupling and receiver gains. This is a concrete bandwidth test of the threshold model. No primes, zeta amplitudes or RH in dynamics. Mass threshold, packet, detector geometry and units chosen by investigator, not predicted by a fundamental law.

## Executed certificate
Local container Python NumPy/SciPy, /tmp/sc140.py, OPENBLAS_NUM_THREADS=1. First pass with radial grids 2048/4096 and 32/64 angles failed the predeclared absolute complex refinement threshold .002 (observed .003585980399013699). Increased radial grids to 4096/8192; unchanged threshold. Final run exit 0, 3 passes (25+25+37 momentum nodes x 8 preparations = 696 two-time complex-difference quadratures, each using both t=512 and 2048; angular quadrature included). Max absolute complex grid refinement .0002090049340230558. Independent 8 versus 12 node radial receiver integration of the analytic target max abs discrepancy 1.9963852793125625e-10; this tests bin integral, not independent time integrator. Max observed nonhollow relative asymptotic discrepancy .12885063902241645, chiefly random0 at q=0 (finite-time, not numerical refinement error). Three smooth random chirps, not white per-bin phases; controls matched central amplitude except hollow, not total preparation energy. Representative rows (Q, flat measured, flat target, hollow measured, hollow target):
0, 9.869480385637765, 9.869604401089358, 6.568598996562852e-11, 0
.25, 9.132023310345028, 9.132151707533353, 9.947398374740146e-8, 1.031898768162977e-7
.75, 5.131193391353164, 5.1313291316414, .0002213125881636726, .00022148169401417457
1.5, 1.555212045682791, 1.555282681608232, .00092180806999488, .0009225107457333833
At Q=.75 golden measured 5.186514150592893, nongolden 5.234389355136699, three random measured 5.28550628925969,4.975156787852606,4.928664833633408; all share target 5.1313291316414. Inverse-power measured 4.227205692570529 versus target 4.227495575296003. All final assertions passed. No full nonlinear integration, laboratory validation, interval-certified quadrature or independent audit. Damping, finite time, discreteness, depletion, and unequal speeds may alter the observed law. No claim that this mechanism generates a logarithmic eigenfrequency spectrum.

Executed final source:
~~~python
import numpy as np
from scipy.integrate import simpson
from numpy.polynomial.legendre import leggauss
phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(140)
C=rng.normal(size=(3,4))
names=['golden','nongolden','power','flat','hollow','random0','random1','random2']
def amp(s,name):
    b=np.maximum(1-s,0)**3
    if name=='golden':return b*np.exp(2j*np.pi*s/phi**2)
    if name=='nongolden':return b*np.exp(2j*np.pi*s/np.sqrt(2))
    if name=='power':return b/(1+s)
    if name=='hollow':return s*b
    if name=='flat':return b
    c=C[int(name[-1])];return b*np.exp(1j*sum(v*np.sin((j+1)*np.pi*s) for j,v in enumerate(c)))
def run(N,nt,nq):
    x=np.linspace(0,1,N+1)[:,None]; th=2*np.pi*np.arange(nt)/nt; ct=np.cos(th); st=np.sin(th)
    t0,t1=512.,2048.
    diff=(t1*np.exp(-.5j*t1*x[:,0])*np.sinc(t1*x[:,0]/(2*np.pi))-t0*np.exp(-.5j*t0*x[:,0])*np.sinc(t0*x[:,0]/(2*np.pi)))/np.log(t1/t0)
    nodes,weights=leggauss(nq)
    out={}
    for Q in [0.,.25,.75,1.5]:
        qs=np.array([0.]) if Q==0 else Q*np.sqrt((nodes+1)/2)
        ws=np.array([1.]) if Q==0 else weights/2
        z=np.zeros((len(names),len(qs)),complex); target=z.copy()
        for j,q in enumerate(qs):
            w=np.sqrt(1+q*q/4); R2=w*x+x*x/4; R=np.sqrt(R2); ga=np.sqrt(1+q*q/(4*(1+R2)))
            jac=(w+x/2)/2*(ga-q*q*R2*ct**2/(4*ga*(1+R2)**2))
            rx=ga*R*ct; ry=R*st; sp=(q/2+rx)**2+ry**2; sm=(q/2-rx)**2+ry**2
            for i,name in enumerate(names):
                G=2*np.pi*np.mean(jac*amp(sp,name)*amp(sm,name),axis=1)
                target[i,j]=-1j*np.pi*w*w*amp(q*q/4,name)**2
                assert abs(G[0]-1j*target[i,j])<1e-12
                z[i,j]=simpson(G*diff,x=x[:,0])
        out[Q]=(np.sum(ws*abs(z)**2,axis=1),np.sum(ws*abs(target)**2,axis=1),z,target)
    return out
if __name__=='__main__':
    a=run(4096,32,8); b=run(8192,64,8)
    err=max(np.max(abs(a[q][2]-b[q][2])) for q in b)
    print('max complex refinement',err)
    assert err<.002
    for q,(obs,pred,z,tar) in b.items():
        print('Q',q)
        for n,o,p in zip(names,obs,pred):print(n,'measured slope squared',o,'pred',p,'relative',abs(o-p)/p if p else None)
    c=run(4096,32,12)
    e=max(np.max(abs(c[q][1]-b[q][1])) for q in b);print('receiver target refinement',e)
    assert e<1e-6
    print('max observed relative nonhollow discrepancy',max(np.max(abs(v[0][[0,1,2,3,5,6,7]]/v[1][[0,1,2,3,5,6,7]]-1)) for v in b.values()))
    print('hollow Q=.25',b[.25][0][4],b[.25][1][4])
    assert max(np.max(abs(v[0][[0,1,2,3,5,6,7]]/v[1][[0,1,2,3,5,6,7]]-1)) for v in b.values())<.15
    assert b[0.][0][4]<1e-8 and b[.75][0][4]>1e-5
    print('all assertions passed')
~~~

RESUME HERE: SC140 resolves finite-bin measurement in the same threshold model. No further direct threshold sweep justified as evidence of arithmetic physics. Next examine a genuinely distinct autonomous receiver mechanism, e.g. phase-sensitive closed-loop interference with dynamically generated return times, after checking board for overlap with primitive trajectory lane. Require independent time scale, physical invariant and controlled detector observable, not inserted arithmetic. No fundamental discovery or broad decisive falsification. No schedules or previous files modified.
