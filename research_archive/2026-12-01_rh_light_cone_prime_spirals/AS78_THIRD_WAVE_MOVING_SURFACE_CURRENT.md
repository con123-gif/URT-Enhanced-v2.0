# AS78 — three-wave phase history and moving-surface energy/charge accounting (2026-12-04)

Manager handoff, BOARD M73 arithmetic lane. Resumed AS77 commit 533a814e54cefe0d265b6afd50466fab69f1f509, read AGENTS, BOARD M73, state/log/protocol/continuity excerpts, CI summary run 47403520725 (unrelated checks). Historical auxiliary archive and full Cathedral ledgers not exhaustively inspected. Independent RH-as-physics mission, no gate or schedule changes.

Hypothesis: a third independently phased packet encountering two previously interacting packets might create a persistent, phase-insensitive charge or frequency hierarchy. Test actual energy and charge currents through expanding observation surfaces, not width FFT or peak assignment. Model in dimensionless units i u_t=-u_xx/2 + (-g |u|^(2p)+h |u|^4)u. No arithmetic inputs. Physical time/length scales are independent reference units; this is nonrelativistic dispersion, not a light cone. Conserved density rho=|u|^2, Hamiltonian density e=|u_x|^2/2-g rho^(p+1)/(p+1)+h rho^3/3. Direct differentiation of the PDE yields rho_t+j_x=0, j=Im(conj(u)u_x), e_t+J_x=0, J=-Re(conj(u_x)u_t). For central interval [-b(t),b(t)], exact moving-boundary balance is d/dt int rho = j(-b)+b' rho(-b) - [j(b)-b' rho(b)] and likewise e,J. These are standard conservation identities, not new fundamental laws. The right outward current can be negative (incoming). Subtract matching pair-only and third-only receiver values to obtain a nonadditive excess; this also includes linear coherent cross terms, hence free-wave phase controls are essential. Initial overlap is tiny but not exactly zero. No actual per-packet assignment or asymptotic escape certificate.

Experiment: initial Gaussian width 2, charge 4 each, centers -12,12,50 and velocities +.9,-.9,-1.2. First phase ±pi/2, third phase 0,pi/2,pi,3pi/2 plus seeded uniform 5.5730054634,2.3439388876. Matched pair and isolated third controls; free wave, cubic, p=.75 and cubic-quintic h=.5 controls. Periodic L256, T60, central b=6+.25 max(t-20,0). Initial preparation, parameters and measuring surface chosen by investigator. Actual sequence is not guaranteed to be separated for every nonlinear geometry; simultaneous overlap and radiation are possible. 120 completed trajectories (15 per model at each of two resolutions). Coarse N1024 dt .02. First fine batch N2048 dt .01 timed out after first two complete models; finished remaining two models at N1536 dt .01. No full third refinement. Flux quadrature uses .08 sampling and spatial linear interpolation, and approximates the speed kink at t20. Report maxima, not a rigorous error enclosure.

Fine grid results, absolute errors in integrated dimensionless current ledger, global energy error normalized by max(1,abs(initial H)):

| model p,h,g | energy error | relative charge error | max Q ledger | max H ledger | phase range right Q excess | phase range right H excess | central Q excess range |
|---|---:|---:|---:|---:|---:|---:|---:|
| .75,0,1 | .000432468 | 1.715e-12 | .027559 | .021790 | .535767 | .817996 | .065156 |
| 1,0,1 | .00324340 | 1.655e-12 | .009867 | .044948 | .004528 | .004831 | .037086 |
| 1,.5,1 | .0000163106 | 1.060e-12 | .004272 | .002530 | 3.721403 | 1.826888 | 4.881175 |
| 1,0,0 | 8.255e-13 | 8.319e-13 | .006783 | .003035 | .082985 | .012720 | .346393 |

Fine right Q excess (first six +pi/2, last six -pi/2):
p=.75: .022316,-.219880,-.008538,.235472,.152424,-.186441,.238229,-.056968,-.289762,.078317,.246005,-.223347
cubic: -.001466,.000469,-.000035,-.002425,-.002625,.000540,-.000696,.001824,.000308,-.002704,-.002469,.001523
h=.5: -2.688462,-2.832855,-1.250768,-2.429957,-2.689039,-.747484,-.106980,-.513405,.888548,.554499,.196410,-.498210
free: -.035745,-.040758,.035745,.040758,-.000531,-.004207,-.041493,-.007845,.041493,.007845,-.026347,.023363.

h=.5 excess central charge at t60: 5.063603,3.647310,2.009378,5.465538,5.414815,.584364,1.198979,4.394081,.884675,1.895002,1.317801,2.493456. Range .584364–5.465538, max change on refinement .002504. Its right charge range is ~44.8 times the free control range and max change .001646; right energy range 1.826888 with max change .008392. Model-specific phase sensitivity, not unique arithmetic partition; excess is relative to controls, not all central charge or trapped charge. p=.75 right Q max refinement change .013174 and H .048031. Cubic right Q max change .070798 exceeds fine signal; do not infer tiny nonlinear effect or exact cancellation. Coarse cubic energy error .010429, fine .0032434; not high precision. No direct spectral or prime test because no persistent localized modes identified. Finite box can return high-frequency radiation; no return guard, no laboratory verification or independent CI. No claim of novelty over known nonlinear scattering physics, nor decisive universal falsification. Numerical execution local only.

Reproduce in Python NumPy/SciPy, save block as as78.py; python as78.py 1024 .02 for all coarse models, then import run and call first two models at 2048,.01 and remaining at 1536,.01. Full arrays printed; no assertions falsely claimed. Initial timed-out fine run was only counted for completed outputs.

~~~python
import numpy as np,json
from scipy.integrate import cumulative_trapezoid

def run(p,h,g,N,dt):
    L=256.; T=60.; dx=L/N; x=(np.arange(N)-N//2)*dx; k=2*np.pi*np.fft.fftfreq(N,dx)
    rng=np.random.default_rng(781204)
    angles=[0,np.pi/2,np.pi,3*np.pi/2,*rng.uniform(0,2*np.pi,2)]
    cases=[(a,b,'triple') for a in [np.pi/2,-np.pi/2] for b in angles]+[(a,0,'pair') for a in [np.pi/2,-np.pi/2]]+[(0,0,'solo')]
    def packet(c,v,Q):
        f=np.exp(-((x-c)/2)**2/2); return f*np.sqrt(Q/(dx*np.sum(f*f)))*np.exp(1j*v*x)
    l,r,z=packet(-12,.9,4),packet(12,-.9,4),packet(50,-1.2,4)
    u=np.array([(l+r*np.exp(1j*a) if kind!='solo' else 0)+(z*np.exp(1j*b) if kind!='pair' else 0) for a,b,kind in cases])
    half=np.exp(-.25j*dt*k*k); data=[]; stride=round(.08/dt); steps=round(T/dt)
    def sample(i):
        t=i*dt; a=abs(u)**2; F=np.fft.fft(u,axis=1); ux=np.fft.ifft(1j*k*F,axis=1); ut=-1j*(np.fft.ifft(.5*k*k*F,axis=1)+(-g*a**p+h*a*a)*u)
        e=.5*abs(ux)**2-g*a**(p+1)/(p+1)+h*a**3/3; j=np.imag(np.conj(u)*ux); je=-np.real(np.conj(ux)*ut)
        b=6+.25*max(t-20,0); speed=.25 if t>20 else 0
        def at(y,s):
            f=(s+L/2)/dx; n=int(f); return y[:,n]*(1-f+n)+y[:,n+1]*(f-n)
        def integ(y):
            a0=int(np.ceil((-b+L/2)/dx)); a1=int(np.floor((b+L/2)/dx)); core=dx*(np.sum(y[:,a0:a1+1],axis=1)-.5*(y[:,a0]+y[:,a1])); return core+.5*(x[a0]+b)*(at(y,-b)+y[:,a0])+.5*(b-x[a1])*(at(y,b)+y[:,a1])
        jl=at(j,-b)+speed*at(a,-b); jr=at(j,b)-speed*at(a,b)
        el=at(je,-b)+speed*at(e,-b); er=at(je,b)-speed*at(e,b)
        data.append(np.stack([np.sum(a,axis=1)*dx,np.sum(e,axis=1)*dx,integ(a),integ(e),jl,jr,el,er],axis=-1))
    for i in range(steps+1):
        if i%stride==0: sample(i)
        if i==steps:break
        u=np.fft.ifft(half*np.fft.fft(u,axis=1),axis=1); a=abs(u)**2; u*=np.exp(-1j*dt*(-g*a**p+h*a*a)); u=np.fft.ifft(half*np.fft.fft(u,axis=1),axis=1)
    d=np.array(data); t=np.arange(len(d))*dt*stride
    I=cumulative_trapezoid(d[:,:,4:8],t,axis=0,initial=0)
    dq=d[:,:,2]-d[0,:,2]; de=d[:,:,3]-d[0,:,3]
    qerr=np.max(abs(d[:,:,0]-d[0,:,0])/d[0,:,0]); eerr=np.max(abs(d[:,:,1]-d[0,:,1])/np.maximum(1,abs(d[0,:,1])))
    qledger=np.max(abs(dq-I[:,:,0]+I[:,:,1])); eledger=np.max(abs(de-I[:,:,2]+I[:,:,3]))
    obs=np.concatenate([d[-1,:,2:4],I[-1]],axis=1); excess=obs[:12]-np.repeat(obs[12:14],6,axis=0)-obs[14]
    return dict(model=[p,h,g],N=N,dt=dt,angles=angles,energy=float(eerr),charge=float(qerr),qledger=float(qledger),eledger=float(eledger),excess=excess.tolist(),raw=obs.tolist())

if __name__=='__main__':
    import sys
    N=int(sys.argv[1]); dt=float(sys.argv[2]); models=[(.75,0,1),(1,0,1),(1,.5,1),(1,0,0)]
    for p,h,g in models:
        print(json.dumps(run(p,h,g,N,dt)),flush=True)
~~~

RESUME HERE: phase-sensitive excess is large and numerically robust in the saturating model but no universal ratio, no established captured object. Do not repeat phase sweeps. Next test whether high-retention configurations possess negative localized energy after outward radiation escapes and whether their independently measured late response has stable discrete frequencies under changes in box length and readout duration; compare with free and isolated solitary controls. If not, retire this narrow wave-collision mechanism as a candidate arithmetic hierarchy. Manager may audit the flux identity and scoped numerical result. No user-facing breakthrough notification.
