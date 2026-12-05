# P-U72 — reciprocal conversion and radial counterflow
2026-12-05. P1/G1 OPEN. Independent physics lane. Resume U71 b05138090248140fd7394202953905622357a01f (scalar stationary continuity obstruction), U70 instability growth-clock controls, U69 conventional finite wavelength. Read root AGENTS, research state excerpt, research protocol, continuity protocol and board tail M81 (manager requests screened reciprocal nonlocal index and relative rotation). Full Cathedral queue/log/CI and peer auxiliary records not refreshed; this is a separate user-directed lane, not a native Cathedral gate. No protected files, previous records or schedules changed. Single append-only checkpoint.

Physical hypothesis: internal reciprocal exchange can sustain opposing radial currents without net mass flux and may spontaneously select a paired logarithmic phase pitch. Test it before adding prime or zeta terms. Model two conservative coupled scalar GP components with the same fixed angular winding m=1, radial annulus 0.5<r<8, Dirichlet walls, real nonnegative conversion J(r), density-only intra/cross interactions. Dimensionless units hbar=M=1, length r measured in a fixed reference unit, time in M Lref²/hbar; no arithmetic inputs except diagnostic after evolution. With u=sqrt(r) psi and constant common angular harmonic e^(i m theta), the Hamiltonian contains -1/2 d²/dr²+(m²-1/4)/(2r²), real trap, local energies (g/2)(|u1|^4+|u2|^4)/r+gc |u1u2|²/r, exchange -2J Re(conj(u1)u2). Suppress common angular normalization by using a normalized angular mode; g,gc are effective coefficients. Conserved total norm integral sum|u|² dr and energy. Radial currents j_a=Im(conj(u_a) u_a'), n1_t+j1'= -2J Im(conj(u1)u2), n2_t+j2'= +2J Im(conj(u1)u2). In a stationary closed annulus j1+j2=0, but j1 individually need not vanish. Discrete certificate audits semidiscrete identity with link j=Im(conj(u_i)u_(i+1))/h, not independent finite-difference time derivatives.

Exact scoped obstruction: in the common-m radial energy minimization at fixed total norm, replace each u by |u|. Radial derivative energy cannot increase (|d|u|/dr|<=|u'|); angular, potential and density terms unchanged; exchange energy cannot increase since Re(conj(u1)u2)<=|u1||u2|. On a connected interval with both amplitudes nonzero and J positive, equality requires constant radial phases and aligned relative phase. Thus an energy-minimizing radial state cannot have nonzero opposing radial log pitches in this unfrustrated real coupling model, even for other density-only interactions, including nonlocal density energies. The same argument holds for the discrete nearest-neighbour kinetic. This is a standard variational phase-energy argument, not a new fundamental law. Excited, transient, frustrated, driven, gauge-biased or nonaxisymmetric states are not excluded. Additionally stationary constant physical densities rho_a=|psi_a|² with opposite phases ±a log(r/r0)+constant would have constant radial flux r rho_a phase'_a and hence zero exchange source on an open annulus. For J>0 and a!=0 their varying relative phase makes that impossible. Variable densities can permit source-driven flux profiles; no universal pitch follows. Experimental discriminator: prepare two internal states in an annular condensate; independently calibrate J and interaction strengths, measure component-resolved radial current, density change and relative phase via interference. Opposite radial currents alone are insufficient evidence; in equilibrium with unfrustrated conversion a persistent spiral would require another mechanism.

## Executed controls
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 20 accepted runs: 18 common-grid control trajectories (three seeds, six conversion profiles) and two refinements. Real-time symmetric split, exact discrete kinetic and on-site reciprocal rotation, local nonlinear phase. Time 0..24, sampling every .25. Zero conversion still retains density cross interaction. J means 0,.2,.4,.8 plus positive inverse-radius and randomized positive smooth profiles normalized to mean .4. Fixed common initial radial envelope and independent random smooth cosine phase coefficients with 1/k amplitudes (no log pitch). Initial phases shared across control kinds and grids in final run; random kernel has separate RNG. In first exploratory run the random profile consumed the phase RNG, and grid refinement changed the initial field. Corrected both before final 20 runs, not counted as evidence; no acceptance tolerances relaxed.

Counterflow cancellation C=1-sum_links|j1+j2|/sum_links(|j1|+|j2|) measures opposite local currents, not absolute current strength or steady flow. Pitch fit on fixed r=2..6 with each |u|² minimum >=5% of its own mean; fit unwrapped phase to a log r+b independently for each component. Candidate requires both |a| within 10% of pi/(2 log phi)=3.2642513026364965, opposite signs and each residual mean square <.05 rad². This is external quarter-turn golden pitch for |m|=1, not a dynamic parameter. Synthetic phase slopes +/-gold recovered to printed precision, MSE 1.08e-30; +/-1.3 and 0 also recovered and outside target. Synthetic tests exercise fitting only, not physical system. No comparison against all possible log slopes or generic radial fit residuals; no statistical significance inferred from dependent time samples.

Receipts: kind seed N dt max relative energy error, time mean C, max C, max |fitted slope|, eligible snapshot count, golden hits. Rounded.
~~~text
zero 17 96 .01 .000007953 .084103216 .291038752 1.829864932 78 0
weak 17 96 .01 .000013704 .088254145 .330888295 1.449704040 80 0
constant 17 96 .01 .000060172 .084544563 .323351551 1.449704040 84 0
strong 17 96 .01 .000010320 .063252374 .216386133 1.449704040 81 0
power 17 96 .01 .000011267 .110755971 .400787253 1.530242471 76 0
random 17 96 .01 .000025557 .124881275 .341666441 1.775840333 55 0
zero 23 96 .01 .000004213 .196476166 .560200003 1.532903056 76 0
weak 23 96 .01 .000006787 .218514715 .580450722 2.317192048 77 0
constant 23 96 .01 .000020110 .193810426 .493580107 1.532903056 83 0
strong 23 96 .01 .000008873 .167834971 .510079909 1.532903056 83 0
power 23 96 .01 .000006581 .191113650 .489728636 2.606475791 76 0
random 23 96 .01 .000011444 .173556594 .544972690 3.079730929 73 0
zero 31 96 .01 .000005446 .184037491 .422853620 1.661135091 68 0
weak 31 96 .01 .000007294 .213477264 .567098057 2.674628232 72 0
constant 31 96 .01 .000015163 .163000381 .464554525 2.063511161 73 0
strong 31 96 .01 .000015299 .148612286 .393081162 1.980281903 72 0
power 31 96 .01 .000008236 .238676222 .547480414 2.154858458 73 0
random 31 96 .01 .000013215 .205084013 .634508360 5.520379732 65 0
constant 17 96 .005 .000015029 .084544692 .323350703 1.449704040 84 0
constant 17 192 .005 .000020187 .084316563 .346547029 1.466439499 80 0
~~~
Three-seed mean C zero=.1548722911 weak=.1734153747 constant=.1471184566 strong=.1265665438 power=.1801819475 random=.1678406271. All 1509 eligible snapshots across 20 runs have zero paired golden hits (including refinements, not independent trials). Max energy error 6.017203210273544e-5, norm 2.9274360713316128e-12, semidiscrete continuity residual 1.0414238915679164e-13. Halving dt gives approximately fourfold energy-error reduction and nearly identical mean C in baseline seed17; doubling N gives mean C .08431656 vs .08454469 (0.27% relative), but peak and eligibility count change. One seed only refinement; not convergence proof. No parameter fitting to arithmetic.

Limitations: imposed shared angular winding and radial symmetry, annular boundaries, chosen trap/interaction coefficients and initial random phase amplitude, finite duration, three seeds, energies unmatched because coupling profiles differ, no absolute-current threshold for C, eligibility selection, no spontaneous 2D winding or spectral frequency measurement, instantaneous Schrödinger dynamics not a relativistic causal model. Density interaction is local here to isolate reciprocal internal conversion; not a screened dynamical mediator. No direct RH or golden tunnel geometry, no laboratory evidence, no proof or substantial fundamental discovery. Independence audit pending.

## Reproduction
Save the following as pu72.py and run OPENBLAS_NUM_THREADS=1 python pu72.py. Script prints full trajectory-level numerical receipts, including sample exchange and cancellation values.
~~~python
import numpy as np
from scipy.fft import dst,idst
from scipy.ndimage import gaussian_filter1d
from scipy.linalg import eigh
phi=(1+5**.5)/2; gold=np.pi/(2*np.log(phi))
# Dimensionless radial annulus, fixed common winding m=1, reflecting flux at Dirichlet walls.
def run(n,dt,kind,seed):
    L=7.5; h=L/(n+1); r=.5+h*np.arange(1,n+1); m=1
    # u=sqrt(r)*psi, discrete conservative nearest-neighbour radial kinetic
    ek=(1-np.cos(np.pi*np.arange(1,n+1)/(n+1)))/h**2
    v=(m*m-.25)/(2*r*r)+.04*(r-4)**2
    V=np.stack([v+.025*(r-4),v-.025*(r-4)])
    rng=np.random.default_rng(seed); krng=np.random.default_rng(seed+1000); J=np.full(n,.4)
    x=(r-.5)/L; modes=np.arange(1,9)[:,None]; basis=np.cos(np.pi*modes*x)
    if kind=='zero': J*=0
    if kind=='weak': J*=.5
    if kind=='power': J=(r/4)**(-1); J*=.4/J.mean()
    if kind=='random': J=np.exp(.55*(krng.normal(size=8)/np.arange(1,9))@basis); J*=.4/J.mean()
    if kind=='strong': J*=2
    g=1.2; gc=.65
    # no pitch in input; smooth independently generated random phases
    c=rng.normal(size=(2,8))/np.arange(1,9); c*=.6/np.sqrt(.5*np.sum(c*c,axis=1,keepdims=True)); ph=c@basis
    env=np.exp(-.5*((r-4)/1.5)**2)*np.sin(np.pi*(r-.5)/L)
    u=env[None,:]*np.exp(1j*ph); u/=np.sqrt(h*np.sum(abs(u)**2))
    def H(u):
        z=abs(u)**2
        return h*(np.sum(ek*abs(dst(u,type=1,norm='ortho'))**2)+np.sum(V*z)+np.sum((g/2)*(z[0]**2+z[1]**2)/r+gc*z[0]*z[1]/r)-2*np.sum(J*np.real(u[0].conj()*u[1])))
    def flow(u):
        j=np.imag(u[:,:-1].conj()*u[:,1:])/h
        source=-2*J*np.imag(u[0].conj()*u[1]); return j,source
    def rhs(u):
        z=abs(u)**2
        lap=dst(ek*dst(u,type=1,norm='ortho'),type=1,norm='ortho')
        return -1j*(lap+(V+(g*z+gc*z[::-1])/r)*u-J*u[::-1])
    def audit(u):
        j,s=flow(u); dj=np.diff(np.pad(j,((0,0),(1,1))),axis=1)/h
        dr=2*np.real(u.conj()*rhs(u))
        return np.max(abs(dr+dj-np.stack([s,-s])))
    # Rabi half step, local nonlinear half step, kinetic full, reverse order.
    co=np.cos(J*dt/2); si=1j*np.sin(J*dt/2); prop=np.exp(-1j*dt*ek)
    def rb(u):return co*u+si*u[::-1]
    def loc(u):
        z=abs(u)**2;return u*np.exp(-.5j*dt*(V+(g*z+gc*z[::-1])/r))
    def measure(u):
        j,s=flow(u); z=abs(u)**2
        # fixed annulus r 2..6; require no deep hole; slope fits each component independently.
        take=(r>=2)&(r<=6); x=np.log(r[take]); A=np.stack([x,np.ones_like(x)],1)
        if np.any(np.min(z[:,take],axis=1)<.05*np.mean(z[:,take],axis=1)): return None
        phase=np.unwrap(np.angle(u[:,take]),axis=1); fits=np.linalg.lstsq(A,phase.T,rcond=None)[0]; slopes=fits[0]; mse=np.mean((phase.T-A@fits)**2,axis=0)
        # simultaneous equal and opposite gold pitch, and both phases log-linear
        hit=bool(np.all(abs(abs(slopes)/gold-1)<.1) and slopes.prod()<0 and max(mse)<.05)
        return slopes.tolist(),mse.tolist(),hit
    e0=H(u); err=normerr=balance=0.; hits=eligible=0; candidates=[]; samples=[]; cs=[]
    for it in range(round(24/dt)+1):
        if it%round(.25/dt)==0:
            err=max(err,abs(H(u)-e0)/abs(e0)); normerr=max(normerr,abs(h*np.sum(abs(u)**2)-1));balance=max(balance,audit(u))
            j,s=flow(u); den=np.sum(abs(j)); counter=1-np.sum(abs(j.sum(axis=0)))/max(den,1e-30);cs.append(counter)
            q=measure(u)
            if q is not None:
                eligible+=1;hits+=q[2]; candidates.append(q)
            if it%round(4/dt)==0:samples.append([round(it*dt,5),float(counter),float(np.max(abs(s)))])
        if it==round(24/dt):break
        u=rb(loc(idst(prop*dst(loc(rb(u)),type=1,norm='ortho'),type=1,norm='ortho')))
    assert err<.001 and normerr<1e-10 and balance<1e-8,(kind,n,dt,err,normerr,balance)
    return dict(kind=kind,seed=seed,n=n,dt=dt,energy_error=err,norm_error=normerr,continuity_error=balance,eligible=eligible,hits=hits,mean_counter=float(np.mean(cs)),max_counter=float(max(cs)),max_abs_slope=float(max([max(abs(np.array(q[0]))) for q in candidates],default=0)),samples=samples)
if __name__=='__main__':
 import json
 # measurement positive and non-golden controls on exact annular phase (same fitting algebra).
 r=np.linspace(2,6,70); A=np.stack([np.log(r),np.ones_like(r)],1)
 for b in [gold,1.3,0.]:
    phase=np.unwrap(np.angle(np.exp(1j*np.stack([b*np.log(r),-b*np.log(r)]))),axis=1)
    fit=np.linalg.lstsq(A,phase.T,rcond=None)[0]; print('synthetic',b,fit[0],np.mean((phase.T-A@fit)**2),flush=True)
 for seed in [17,23,31]:
    for kind in ['zero','weak','constant','strong','power','random']:
        print(json.dumps(run(96,.01,kind,seed)),flush=True)
 for n,dt in [(96,.005),(192,.005)]:print(json.dumps(run(n,dt,'constant',17)),flush=True)
~~~

Manager handoff: radial counterflow is permitted dynamically by internal conversion but conventional unfrustrated conversion does not require it; stronger conversion did not enhance average counterflow in these runs and no matched golden pitch emerged. Analytic energy-minimizer obstruction does not constrain general excited states. Do not promote this to exclusion of all spiral dynamics or RH-as-physics. Next: test genuine phase frustration with multiple reciprocal components and independently varying geometry, explicitly distinguish imposed gauge holonomy from spontaneously selected winding; derive phase-mode dispersion before computing frequency hierarchies. P1/G1 OPEN. No user notification warranted.
