# I129 — fixed physical detuning and directly filtered work (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result; independent manager audit pending. P1/G1 OPEN. Preflight root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 174778472e289b41d20dbe7913deee937de863c4 (M130 accepts I128), manuscript 3315f7ff, obligations 3c88d0de, I128 4409ced4. Root CI not freshly fetched this run; no CI claim. Prior I124 derivative moments, I127 grazing windows, I128 near-resonant spectral escape distinct. Full historical conversations/auxiliary records not exhaustively recovered. No priority claim.

## Physical mechanism and falsifiable control

Two unit spins a=(x,y,z), b=(u,v,w), autonomous h=-x-omega*u+e*z*w, omega>0 fixed independently of e>0, gradient cross spin convention, dimensionless clock tau=E0*t/S. Both norms and h conserved; invariant normalized product area, not a fixed energy shell. Bare receiver energy -E0*omega*u, physical power (E0²/S)*e*omega*z*v. Let Q=P/e in dimensionless units, Q=omega*z*v. For every e its stationary variance is omega²/9 and mean zero. At e=0 actual work is identically zero; Q0 is the continuous limit of normalized work, not actual uncoupled work. Free rotations give C0(tau)=omega² cos(tau)cos(omega*tau)/9. Thus on physical dimensionless angular frequency the normalized work spectral measure converges weakly to equal total weights omega²/18 at the two absolute frequencies |omega-1| and omega+1 (split equally among signs for a nonzero frequency). Proof: smooth compact flow converges uniformly on fixed finite times; product area invariant, total mass fixed, continuous limiting covariance; characteristic-function continuity. At omega=1 the difference-frequency pair collapses to a zero atom, not a nonzero arithmetic line.

A directly measurable filter: boxcar average of actual work over physical duration T*S/E0, normalized by exact total instantaneous mean-square work. For fixed T, e->0 yields
F0(T) = [sinc²((omega-1)T/2)+sinc²((omega+1)T/2)]/2,
where sinc(x)=sin(x)/x and sinc(0)=1. By the spectral formula for stationary mean square or direct integration of C0. Ordered limit T->infinity AFTER e->0 gives 1/2 at omega=1 and 0 at any fixed omega !=1. No interchange of limits, no assertion of exact spectral atoms for nonzero coupling. Indeed for fixed e the long boxcar work is bounded by the receiver energy range divided by T. This separates prepared resonance from generic detuning and supplies a direct filter rather than derivative-only spectral moments.

Pointwise nonresonant bound on actual energy redistribution: define A=(z+i*y)*exp(-i*tau), B=(w+i*v)*exp(-i*omega*tau). From full equations A'=i*e*w*x*exp(-i*tau), B'=i*e*z*u*exp(-i*omega*tau), so |A|,|B|<=1 and |A'|,|B'|<=e. Also u'=-e*z*v=-e/2*Im[A B exp(i(1+omega)tau)+conj(A) B exp(i(omega-1)tau)]. Integration by parts for each nonzero phase frequency bounds its integral by (2+2e*tau)/|frequency|. Thus for omega !=1,
|u(tau)-u(0)| <= e*(1+e*tau)*(1/(omega+1)+1/|omega-1|).
Uniform in all initial orientations and all tau>=0. In particular on any fixed slow-time interval 0<=e*tau<=L, change is O(e) for fixed mismatch. In contrast I128 establishes a nonconstant limiting averaged receiver observable under the prepared resonance scaling. This bound is not uniform as omega approaches 1 and does not control arbitrarily long times; no proof of autonomous selection or arithmetic spectral hierarchy. Units: angular frequencies E0/S times dimensionless values, receiver energy transfer E0*omega times coordinate change. Independent experimental calibration of two uncoupled rates, coupling and action/energy scales; measure receiver work with a calibrated power sensor and receiver energy independently, compare boxcar windows and slow-time excursions at fixed mismatch and prepared resonance. Damping, imperfect stationarity, finite bandwidth/coherence, calibration uncertainty, sample dependence limit a lab test. Conventional weak-coupling mixing, no new fundamental law.

## Executed numerical receipt

Container Python/NumPy /tmp/i129.py. Full autonomous Cartesian RK4, 24 completed ensembles: 23 tensor quadrature ensembles of 1600 starts each and one independent seeded 4096 random orientations. 12 fixed-window runs, two refinements, nine slow-window runs, one random orientation check. Uniform ratio omega=2, inverse-index detuning omega=1+2^-1.5, seed-129 random omega=1.4921581859414916, and resonance omega=1. Not random networks; no fitted arithmetic constants. Fixed windows T=8,32,128; e=.02,.005,.00125; directly integrated normalized instantaneous work samples by trapezoid, not inferred from endpoints. At e=.00125 and T=128 measured fractions resonant .4995893309, uniform .000105023609, inverse-power .000345465542, random .0000120007336, corresponding limiting predictions .5000158659,.000105034891,.000345420062,.0000120032747. Max sampled absolute h error 1.167224598e-9, squared norm error 1.110943572e-6; filter refinement differences 2.390166e-6 and 2.371734e-6. Independent random orientation check T=8,32,128 fractions .114062385,.008462145,.000011740182 versus .110997375,.008272893,.000012003275. Slow-time horizon 2/e, e=.04,.02,.01: sampled peak RMS receiver displacement inverse-power .052916895,.026933245,.013469386; random .038251887,.019296999,.009743507; resonance .441034109,.441033902,.441032832. All pointwise sampled analytic bound assertions passed. Initial run FAILED an unjustified terminal-displacement monotonic-ratio assertion (random endpoints .010070268,.010016259,.008444022); oscillatory endpoint phases need not scale monotonically. Retained failure and changed discriminator to sampled peak RMS and proved pointwise bound, no relaxation of conservation. Second invocation tool returned timeout, but subsequent file inspection found complete output including final "all assertions passed" and all 24 rows (plus summary); exit status was not observed, so no clean process-exit claim. No independent solver/CI/lab. Peak is sampled not true continuous supremum; tensor quadrature exactly integrates single-spin degree<=2 monomials but not arbitrary nonlinear flow; finite observation, one random ratio, selected couplings, shared tensor preparations, one random orientation check. No direct measurement of physical work with an independent sensor; computation uses governing observable. No substantial new discovery or broad RH falsification.

Executed replay (first attempt used terminal rather than peak RMS, omitted pointwise bound and peak tracking, and failed as recorded above):

~~~python
import numpy as np
from numpy.polynomial.legendre import leggauss
z,wt=leggauss(5); ph=2*np.pi*np.arange(8)/8
s=np.stack([np.sqrt(1-z[:,None]**2)*np.cos(ph),np.sqrt(1-z[:,None]**2)*np.sin(ph),np.broadcast_to(z[:,None],(5,8))],-1).reshape(-1,3)
w=np.repeat(wt/16,8)
a0=np.concatenate((np.repeat(s,len(s),axis=0),np.tile(s,(len(s),1))),axis=1);weights=np.repeat(w,len(s))*np.tile(w,len(s))
rng=np.random.default_rng(129); random_omega=rng.uniform(1.3,1.8)
def run(omega,e,dt,a0=a0,weights=weights,slow=False):
    def rhs(a):
        x,y,z,u,v,w=a.T
        return np.array([-e*w*y,z+e*w*x,-y,-e*z*v,omega*w+e*z*u,-omega*v]).T
    def energy(a):
        x,y,z,u,v,w=a.T;return -x-omega*u+e*z*w
    def p(a):return a[:,2]*a[:,4]*omega
    a=a0.copy();E=energy(a);p0=p(a);integ=np.zeros(len(a));M=omega**2/9;err=ne=peak=0.;out=[]
    times=[8,32,128] if not slow else [2/e]
    end=times[-1];steps=round(end/dt);dt=end/steps
    targets={round(t/dt):t for t in times}
    for i in range(1,steps+1):
        k=rhs(a);l=rhs(a+dt*k/2);m=rhs(a+dt*l/2);n=rhs(a+dt*m);a+=dt*(k+2*l+2*m+n)/6
        pn=p(a);integ+=dt*(p0+pn)/2;p0=pn
        if i%100==0 or i in targets:
            err=max(err,np.max(abs(energy(a)-E)));ne=max(ne,np.max(abs((a.reshape(-1,2,3)**2).sum(2)-1)))
            peak=max(peak,np.sqrt(np.dot(weights,(a[:,3]-a0[:,3])**2)))
            if omega!=1: assert np.max(abs(a[:,3]-a0[:,3])) <= e*(1+e*i*dt)*(1/(omega+1)+1/abs(omega-1))+1e-7
        if i in targets:
            T=targets[i];F=np.dot(weights,(integ/T)**2)/M
            pred=.5*(np.sinc((omega-1)*T/(2*np.pi))**2+np.sinc((omega+1)*T/(2*np.pi))**2)
            change=np.sqrt(np.dot(weights,(a[:,3]-a0[:,3])**2));out.append((T,F,pred,change,peak))
    assert err<3e-6 and ne<3e-5
    return np.array(out),err,ne
maxE=maxN=0.;res={}
for name,o in [('resonant',1.),('uniform_ratio',2.),('inverse_power',1+2**(-1.5)),('random',random_omega)]:
    for e in [.02,.005,.00125]:
        a,E,N=run(o,e,.025);res[name,e]=a;maxE=max(maxE,E);maxN=max(maxN,N);print(name,o,e,a.tolist(),'energy',E,'norm',N,flush=True)
    a=res[name,.00125];assert np.max(abs(a[:,1]-a[:,2]))<.015
    if name!='resonant': assert a[-1,1]<.015
    else: assert a[-1,1]>.4
for name,o in [('resonant',1.),('inverse_power',1+2**(-1.5))]:
    a,E,N=run(o,.005,.0125);r=np.max(abs(a[:,1]-res[name,.005][:,1]));assert r<.0002;print('refinement',name,r,E,N,flush=True);maxE=max(maxE,E);maxN=max(maxN,N)
for name,o in [('resonant',1.),('inverse_power',1+2**(-1.5)),('random',random_omega)]:
    changes=[]
    for e in [.04,.02,.01]:
        a,E,N=run(o,e,.025,slow=True);changes.append(a[-1,4]);maxE=max(maxE,E);maxN=max(maxN,N);print('slow',name,o,e,a.tolist(),E,N,flush=True)
    if name=='resonant':assert changes[-1]>.1
    else:assert changes[-1]<.6*changes[0]
b=rng.normal(size=(4096,2,3));b/=np.linalg.norm(b,axis=2,keepdims=True);b=b.reshape(-1,6)
a,E,N=run(random_omega,.00125,.025,b,np.full(len(b),1/len(b)));print('random orientation check',a.tolist(),E,N,flush=True);assert np.max(abs(a[:,1]-a[:,2]))<.02;maxE=max(maxE,E);maxN=max(maxN,N)
print('maxE',maxE,'maxN',maxN,'all assertions passed')
~~~

RESUME HERE: manager independently audit spectral weights and ordered filter, complex integration-by-parts estimate, units, and limits. Retire prepared two-spin resonance as arithmetic generator; next if assigned investigate independently evolving receiver frequencies with positive reciprocal Hamiltonian, not more detuning scans. I107 pending. P1/G1 OPEN. No notification; protected workflows, prior research and schedules unchanged.
