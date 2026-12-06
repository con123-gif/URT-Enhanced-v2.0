# I110 — reciprocal oscillator bath and near-separatrix population
2026-12-06. WORK IN PROGRESS / NOT VERIFIED. P1/G1 OPEN. M110 BOARD blob 165ff21357c404eb56dbc4b1633c35d94ac0f846 accepts scoped I108/I109 (blobs 3c5f831438f7ec99456c9b3884604cf6f835bce1 and f5c6793133f707f11151528b8c95165c2d0c74fc); manuscript 0ce22bd0fd0fe7ce1bc80ce7d6e351170afeeed6; I107 still pending. AGENTS/state/log/protocol/continuity inspected; historical records and CI incomplete. M110 specifically assigns coupled near-barrier population, distinct from manager homogeneous ring spectral similarity. No old physical gate changes.

Dimensionless autonomous H=p²/2+1-cos q+sum_j [P_j²+omega_j²(Q_j-a_j sin q)²]/2, q angular, m harmonic bath modes, omega_j>0. Reference energy U and time sqrt(I/U), mass-normalized bath coordinates. Reciprocal local energy exchange E'=p cos q sum_j omega_j² a_j(Q_j-a_j sin q). Integrate bath microcanonical delta(H-H0) at fixed (q,p), translating Q and rescaling omega; bath phase density proportional to (H0-E)^(m-1) on E<H0, independent of a and omega. Thus below-barrier local energy density proportional to P(E)(H0-E)^(m-1), P=4K(E/2), with same normalization including rotating states if H0>2. At H0=2, probability of 2-epsilon<E<2 scales as epsilon^m log(1/epsilon); at fixed H0>2 scales as epsilon log(1/epsilon). No singular log-uniform energy distance in invariant ensemble; this is not a claim about all invariant measures, mixing, trajectory time averages or the coupled spectral measure. Uncoupled local frequency proxy is not coupled temporal frequency. Test exact microcanonical prediction by phase volume quadrature and evolving stationary samples and nonstationary fixed-E preparations, flat, power and random bath frequency controls. Measure population and actual energy exchanges, numerical conservation and timestep refinement. No primes or zeta inputs.
RESUME HERE: execute local certificate, archive code and results, integrate only audited I108/I109 into manuscript.

## Executed certificate (local Python NumPy/SciPy)
Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact invariant measure; manager audit pending. Bath shell volume at available energy A is (2pi)^m A^(m-1)/((m-1)! product omega_j), by translation Q->Q-a sin q at fixed q and ordinary Euclidean spherical integration. The local phase density at energy e is period P(e)=4K(e/2) below 2; above 2 it is the sum of both rotation periods 8K(2/e)/sqrt(2e). Normalize over 0<e<H0. Liouville invariance follows from the Hamiltonian flow and conservation of H. With delta=2-e, P(2-delta)=2 log(32/delta)+o(1). At H0=2, probability of the interval (2-eps,2) is asymptotic to (2/(m Z)) eps^m log(1/eps); at H0>2, asymptotic to 2(H0-2)^(m-1) eps log(1/eps)/Z. Here Z is the full energy density normalization. In particular no log-uniform distance distribution appears in this invariant ensemble even with energy exchange. Coupling is not small in the calculation. This is a consequence of phase volume, not a universal law or a claim about mixing. Physical discriminator: prepare independent microcanonical samples with fixed total energy, vary bath count and independently calibrated frequencies, measure fraction of instantaneous local energies within calibrated distance of uncoupled barrier; frequency profile should not affect ensemble expectation for this shifted harmonic bath. Actual coupled recurrence/spectral lines remain unmeasured.

24 ensemble integrations (4096 independent initial points each, shared seeds across controls), two timestep refinements; H0=2,3; m=2,4; flat, sqrt-index and seeded random frequency controls; initial stationary microcanonical and nonstationary local E=1. Fixed total energy and equal frequency-independent marginal for stationary preparations. RMS local energy change at t=16 across stationary runs 0.330175 to 0.946641, demonstrating actual energy exchange. Nonstationary controls start with no near-barrier mass; some develop it but final fraction differs by frequency profile; no convergence or ergodicity claim. Theory probabilities for eps=.2,.05,.01,.001:
- H0=2,m=2: .0158461955,.00122724167,.0000603017825,7.64593376e-7
- H0=2,m=4: .000161306668,7.86820676e-7,1.55651990e-9,1.98590503e-13
- H0=3,m=2: .07617838,.02179908,.00519527,.00064839
- H0=3,m=4: .02252929,.00561594,.0012894,.00015956
At H0=3,m=4, final eps=.2 populations for flat/power/random stationary: .02148438,.02026367,.02392578; nonstationary: .01611328,.03027344,.03076172. Max sampled individual relative energy discrepancy .000544120084; refinement max population difference .00048828125, RMS energy exchange difference 9.03235e-5. All preset assertions passed. At stationary snapshots the five-binomial-standard-error plus 3/N check is a loose diagnostic, not a simultaneous calibrated hypothesis test; times are correlated. Rare tails at H0=2,m=4 not resolved by trajectories, only quadrature/analytic formula. No independent quadrature refinement, lab or CI replay. Total energy values, couplings, bath count, times and phase preparations investigator-selected, no fitting to arithmetic. Local energy proxy does not define coupled frequency. No fundamental discovery or decisive broad falsification.

Replay (Python 3):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import ellipk
N=4096; T=16.; seed=110
def density(e,h,m):
    p=4*ellipk(e/2) if e<2 else 8*ellipk(2/e)/np.sqrt(2*e)
    return p*(h-e)**(m-1)
def probs(h,m):
    z=quad(density,0,2,args=(h,m),epsabs=1e-11)[0]
    if h>2:z+=quad(density,2,h,args=(h,m),epsabs=1e-11)[0]
    return np.array([quad(density,2-eps,2,args=(h,m),epsabs=1e-13,epsrel=1e-9)[0]/z for eps in [.2,.05,.01,.001]])
def setup(h,m,stationary):
    rng=np.random.default_rng(seed+m)
    if stationary:
        qs=[];ps=[]; count=0
        while count<N:
            q=rng.uniform(-np.pi,np.pi,4*N);p=rng.uniform(-np.sqrt(2*h),np.sqrt(2*h),4*N)
            e=p*p/2+1-np.cos(q); ok=rng.random(4*N)<np.maximum(0,1-e/h)**(m-1)
            qs.extend(q[ok]);ps.extend(p[ok]);count+=sum(ok)
        q=np.array(qs[:N]);p=np.array(ps[:N])
    else:
        q=rng.uniform(-np.pi/2,np.pi/2,N);p=np.sqrt(2*np.maximum(0,np.cos(q)))*rng.choice([-1,1],N)
    e=p*p/2+1-np.cos(q)
    z=rng.normal(size=(N,2*m));z*=np.sqrt(2*(h-e)/np.sum(z*z,axis=1))[:,None]
    return q,p,z[:,:m],z[:,m:]
def run(h,m,kind,stationary,dt):
    q,p,z,P=setup(h,m,stationary); i=np.arange(1,m+1)
    w={'flat':np.ones(m),'power':i**.5,'random':np.random.default_rng(110).uniform(.7,1.8,m)}[kind]
    a=np.ones(m)/np.sqrt(m); Q=z/w+a*np.sin(q[:,None]); E0=p*p/2+1-np.cos(q)
    def force(q,Q):
        b=(Q-a*np.sin(q[:,None]))*w*w
        return -np.sin(q)+np.cos(q)*np.sum(a*b,axis=1),-b
    def energies():
        e=p*p/2+1-np.cos(q); H=e+np.sum(P*P+w*w*(Q-a*np.sin(q[:,None]))**2,axis=1)/2
        return e,H
    f,F=force(q,Q); maxerr=0; pops=[]; exch=[]
    for j in range(round(T/dt)+1):
        if j%round(2/dt)==0:
            e,H=energies(); maxerr=max(maxerr,np.max(abs(H/h-1))); pops.append([np.mean((e>2-eps)&(e<2)) for eps in [.2,.05]])
            exch.append(np.sqrt(np.mean((e-E0)**2)))
        if j==round(T/dt):break
        p+=dt*f/2;P+=dt*F/2;q+=dt*p;Q+=dt*P;f,F=force(q,Q);p+=dt*f/2;P+=dt*F/2
    return np.array(pops),np.array(exch),maxerr
if __name__=='__main__':
    out={}
    for h,m in [(2.,2),(2.,4),(3.,2),(3.,4)]:
        pr=probs(h,m); print('theory',h,m,pr,flush=True)
        for kind in ['flat','power','random']:
            for st in [True,False]:
                pop,ex,err=run(h,m,kind,st,.02);out[h,m,kind,st]=(pop,ex,err)
                if st:
                    sig=np.sqrt(pr[:2]*(1-pr[:2])/N);assert np.all(abs(pop-pr[:2])<5*sig+3/N)
                assert err<.003
                print('dyn',h,m,kind,st,'pop0',pop[0],'pop8',pop[4],'pop16',pop[-1],'exchange16',ex[-1],'err',err,flush=True)
    for st in [True,False]:
        p,e,err=run(3.,4,'power',st,.01); a,b,_=out[3.,4,'power',st]
        print('ref',st,'pop maxdiff',np.max(abs(p-a)),'exchange maxdiff',np.max(abs(e-b)),'energy',err,flush=True)
        assert np.max(abs(p-a))<.01 and np.max(abs(e-b))<.015 and err<.003
    print('ALL CHECKS PASSED')
~~~

RESUME HERE: independently audit phase-volume measure, including both rotation directions and critical endpoint exponent. Next distinct obligation: first-passage/residence time for actual coupled saddle crossing vs instantaneous local energy proxy; compare stationary flux and nonstationary trajectories, no repeated equilibrium sweeps. P1/G1 OPEN. No notification.