# PCE23 — Matched-resistance circulation leakage and loss of the collective rotation threshold (2026-12-02)

Preflight: AGENTS.md 8db0201d, continuity 61459cfd, manager BOARD.md ed4c34b16d98c2e50bcc54c711fec58005004f99 (P-M24), own PCE20–22 read; PCE22 blob c62a5e6c337ddb01f2a516f31e1ab265fa287c77. This extends PCE22's circulation residual, not its radial transport experiment, and follows P-M24's fixed-excess-density inertia selection task. PCE21 event statistics not repeated. Earlier receipts not independently rerun; complete historical discussions and unrelated Cathedral state not recovered or relied upon. No old project, physical gate, protected workflow, registry, schedule or other specialist file edited.

## Exact model and conserved signed energy

Ring of n sites, edge i oriented i->i+1 modulo n; B incidence (+ at i, - at i+1). Positive hopping w, reciprocal autonomous phase rotor theta_i, inertia I_i>0, momentum P_i. Use PCE22 Hamiltonian H=-2w sum Re(a_i* exp(i theta_i) a_(i+1))+sum P_i²/(2I_i), i adot=partial H/partial a*, theta_dot=P/I, Pdot=-2w Im(a_i* exp(i theta_i) a_(i+1)). Energy unit J0, time hbar/J0, reduced inertia and wave action; angle dimensionless. Write g_i=1/I_i, D=diag(I), rho=|a|², N=sum rho. Exact conserved local Q=rho-BP. Shifted E=H+2wN=sum w|a_i-exp(i theta_i)a_(i+1)|²+K, K=sum g_i P_i²/2. Define weighted mean c=sum g_i P_i/sum g_i, v=P-c1. Then Bv=rho-Q and sum g_i v_i=0, so v is precisely the unique minimum-inertial-energy solution to Bv=rho-Q. K=K_c+K_g with K_c=c² sum g_i/2, K_g=sum g_i v_i²/2. This is PCE22's exact resistance decomposition on a one-cycle graph. c has angular momentum units in the chosen normalization; K_c is actual instantaneous circulation kinetic energy, not a separately conserved quantity.

Preparation a_i=sqrt(rho0) real, theta_i=0, P_i=P0>0 common. Thus Q_i=rho0, K_g(0)=0, E/n=epsilon=P0² mean(g)/2. Fix mean(g)=1/I0 and choose same P0 across profiles. For even n divisible by four impose each half sum g_i=n/(2I0), so the resistance distance of opposite vertices 0 and n/2 is n/(4I0), the parallel combination of two identical series resistances with conductance I_i. This matches one specified two-terminal resistance and total inverse inertia, NOT the full resistance metric. Initially the total flux derivative sum theta_dot=n P0/I0, equal across all profiles. Nothing arithmetic is encoded.

## Exact onset and symmetry selection

For a_i nonzero define alpha_i=theta_i+arg(a_(i+1))-arg(a_i). At initial state all arg derivatives are 2w, hence alpha_dot_i(0)=g_i P0. Since Pdot_i(0)=0, differentiation gives
 Pddot_i(0)=-2w rho0 P0 g_i;
 rho_i(t)-rho0=-w rho0 P0 (g_i-g_(i-1)) t²+O(t³);
 K_g(t)/n=(w² rho0² P0²/(2n)) sum_i g_i (g_i-g_bar_w)² t⁴+O(t⁵),
 g_bar_w=sum g_i²/sum g_i.
Smooth finite-dimensional ODE justifies Taylor series; coefficient of K_g strictly positive for every nonconstant inertia profile with w,rho0,P0 positive. Thus *every* nonuniform ring in this preparation immediately converts some pure circulation kinetic energy into gradient kinetic energy and develops nonuniform wave density, despite unchanged initial charge and matched global flux and resistance. It is not an irreversible energy loss. If g constant the symmetry subspace is exact: rho=rho0, theta=alpha common, P common; the common wave phase evolves at 2w cos(theta). Reduced pendulum obeys I0 theta_ddot=-2w rho0 sin(theta); conserved per-edge epsilon=I0 theta_dot²/2+2w rho0(1-cos theta). The collective libration/rotation threshold is epsilon=4w rho0, independent of n; below it the unwrapped common angle is bounded by 2 asin sqrt(epsilon/(4w rho0)). Above it the exact rotation period is 4 sqrt(I0/(2epsilon)) times the complete elliptic integral K(4w rho0/epsilon) in parameter convention. At equality the separatrix approaches pi asymptotically. This is a special uniform invariant subspace, not a global topological bound in the full system. Flux observable F(t)=sum theta_i(t), unwrapped by integrating sum g_i P_i starting at zero; under local gauge shifts modulo 2pi its loop phase exp(iF) is unchanged. F/n is a measured accumulated phase per edge, not an individual link angle for a nonuniform profile; nonzero finite-window drift is not a proof of persistent rotation. No claim that a logarithmic or arithmetic spectrum follows.

## Executed physical-model comparison

Local Python/NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, exit 0. n=16,32; w=rho0=I0=1; epsilon=.25,1,3.8,4.2. Uniform, alternating g=.4,1.6, ordinary half-ring power g proportional to k^.7, three seeded independently shuffled permutations of that power profile in each half. 48 primary integrations over t in [0,16] with dt=.04, rtol=2e-10. Uniform cases independently compared to pendulum ODE (8 extra reference integrations). Four pairs at n=16 epsilon=1 and four at n=32 epsilon=3.8 compared dt=.04 and .02, rtol=2e-10 and 2e-12 (16 full ring runs and 4 uniform pendulum reference integrations). Four additional early-time integrations check analytic t² and t⁴ coefficients. Every full ring run checks E,N,Q, resistance decomposition and reconstructs v directly from density recurrence. Maximum primary invariant error 6.36e-9, maximum early t² coefficient absolute discrepancy 1.52e-5, t⁴ discrepancy 4.11e-6 at t=.002. Max sampled metric difference across epsilon=1 refinement pairs .000397; at epsilon=3.8 .002507 (includes quadrature/sample changes, not rigorous solver error). No prime, golden or zeta inputs, no physical apparatus or CI run.

Representative primary rows n=32; columns epsilon, profile, max RMS density deviation, max K_g/n, mean K_c/n, max |F/n|, F(16)/(16n). Random rows mean of three seeds.
    .25 uniform       0        0        .12576   .50536  -.00864
    .25 alternating   .25280   .00511   .10590   .48308   .01220
    .25 power         .46781   .12152   .03316   .47437  -.00050
    .25 random        .39862   .11049   .04156   .48288   .00125
    1   uniform       0        0        .47116  1.04720   .05201
    1   alternating   .69752   .03892   .35030  1.00596   .04459
    1   power         .79127   .47899   .16351  1.00148   .00549
    1   random        .71397   .29990   .21756  1.01709   .00912
    3.8 uniform       0        0       1.20435  2.69056  -.07305
    3.8 alternating   .99957   .07993  1.24394 22.09358  1.38085
    3.8 power        1.45213  1.99330   .82670 17.99411  1.12463
    3.8 random       1.25345  1.38530   .91471 20.19891  1.26242
    4.2 uniform       0        0       1.49228 24.60159  1.53760
    4.2 alternating   .99988   .07998  2.65220 36.55871  2.28492
    4.2 power        1.28040  1.51102  1.84632 30.18041  1.88628
    4.2 random       1.03261   .52009  1.92619 31.16092  1.94756
At epsilon=3.8 all nonuniform profile classes show finite-window winding beyond the uniform threshold bound; specifically the seed-0 random refinement gives F(16)/(16n)=1.47046274 at both resolutions. This is a concrete numerical counterexample to extension of the uniform collective libration bound to all profiles with the same initial energy density and opposite-terminal resistance. It is not an assertion of asymptotic rotation or a violation of conserved energy. It shows that even matched inertial capacity and initial global flux do not protect a collective critical threshold. No implication for RH or for every possible physical model.

## Executable reproduction

~~~python
import numpy as np
from scipy.integrate import solve_ivp

def profile(n,kind,seed=0):
    h=n//2; k=np.arange(1,h+1,dtype=float)
    if kind=='uniform': g=np.ones(n)
    elif kind=='alternating': g=np.tile([.4,1.6],h)
    elif kind=='power': g=np.tile(k**.7/np.mean(k**.7),2)
    elif kind=='random':
        r=np.random.default_rng(seed); b=k**.7/np.mean(k**.7);g=np.r_[r.permutation(b),r.permutation(b)]
    assert abs(g[:h].sum()-h)<1e-12 and abs(g[h:].sum()-h)<1e-12
    return g

def run(n,kind,eps,seed=0,T=16,dt=.04,rtol=2e-10):
    g=profile(n,kind,seed); p0=np.sqrt(2*eps); x=np.r_[np.ones(n,complex),np.zeros(n),np.full(n,p0)]
    def rhs(t,x):
        a=x[:n]; th=x[n:2*n].real;p=x[2*n:].real
        b=np.exp(1j*th); j=-2*np.imag(a.conj()*b*np.roll(a,-1));z=b*np.roll(a,-1)+np.roll(b.conj()*a,1)
        return np.r_[1j*z,g*p,j]
    tt=np.linspace(0,T,round(T/dt)+1);s=solve_ivp(rhs,(0,T),x,t_eval=tt,method='DOP853',rtol=rtol,atol=rtol*.01);assert s.success
    a=s.y[:n];th=s.y[n:2*n].real;p=s.y[2*n:].real;rho=abs(a)**2;G=g[:,None];co=a.conj()*np.exp(1j*th)*np.roll(a,-1,axis=0)
    K=np.sum(G*p*p,axis=0)/2;E=K+np.sum(abs(a-np.exp(1j*th)*np.roll(a,-1,axis=0))**2,axis=0)
    q=rho-p+np.roll(p,1,axis=0);c=(G*p).sum(axis=0)/g.sum();Kc=g.sum()*c*c/2;Kg=np.sum(G*(p-c)**2,axis=0)/2
    err=max(np.max(abs(q-1)),np.max(abs(E/n-eps)),np.max(abs(K-Kc-Kg))/n,np.max(abs(rho.sum(axis=0)/n-1)));assert err<3e-7,err
    v=np.cumsum(rho-1,axis=0);v-=np.sum(G*v,axis=0)/g.sum();assert np.max(abs(v-(p-c)))<3e-7
    if kind=='uniform':
        assert np.max(abs(rho-1))<1e-8 and np.max(Kg)/n<1e-16
        r=solve_ivp(lambda t,y:[y[1],-2*np.sin(y[0])],(0,T),[0,p0],t_eval=tt,rtol=1e-12,atol=1e-14,method='DOP853');assert np.max(abs(th-r.y[0]))<3e-7
    return np.array([np.max(np.sqrt(np.mean((rho-1)**2,axis=0))),np.max(Kg)/n,np.mean(Kc)/n,np.max(abs(th.mean(axis=0))),th.mean(axis=0)[-1]/T,err])

def early(n,kind,eps,seed=0):
    g=profile(n,kind,seed);p0=np.sqrt(2*eps); x=np.r_[np.ones(n,complex),np.zeros(n),np.full(n,p0)]
    def rhs(t,x):
        a=x[:n]; b=np.exp(1j*x[n:2*n].real);p=x[2*n:].real
        return np.r_[1j*(b*np.roll(a,-1)+np.roll(b.conj()*a,1)),g*p,-2*np.imag(a.conj()*b*np.roll(a,-1))]
    t=.002;s=solve_ivp(rhs,(0,t),x,t_eval=[t],rtol=1e-13,atol=1e-15,method='DOP853');assert s.success
    rho=abs(s.y[:n,-1])**2;p=s.y[2*n:,-1].real;c=np.dot(g,p)/g.sum()
    pred=-p0*(g-np.roll(g,1));predk=p0*p0/2*np.sum(g*(g-np.dot(g,g)/g.sum())**2)/n
    e1=np.max(abs((rho-1)/t**2-pred));e2=abs(np.dot(g,(p-c)**2)/2/n/t**4-predk);assert e1<1e-4 and e2<1e-4,(e1,e2)
    return e1,e2

if __name__=='__main__':
    for n in [16,32]:
      for eps in [.25,1.,3.8,4.2]:
       for kind in ['uniform','alternating','power','random']:
        ss=range(3) if kind=='random' else [0];a=np.array([run(n,kind,eps,s) for s in ss]);print(n,eps,kind,np.round(a.mean(axis=0),8),'maxerr',a[:,-1].max())
    for n,eps in [(16,1.),(32,3.8)]:
     for kind in ['uniform','alternating','power','random']:
      a=run(n,kind,eps);b=run(n,kind,eps,dt=.02,rtol=2e-12);print('refine',kind,a,b,np.max(abs(a[:5]-b[:5])))
    for kind in ['uniform','alternating','power','random']:
     print('early',kind,early(32,kind,1.))
~~~

## Manager handoff / falsifiable physical prediction

Independently calibrate inertia and reciprocal hopping in a closed wave/phase-rotor ring, measure local wave action and link momentum; initialize uniform wave, common nonzero momentum and zero link angles, no external drive. Equal opposite-terminal inertial resistance and equal initial energy density predict identical initial circulation rate but not identical later density. Test the signed quadratic density coefficient and quartic gradient-energy coefficient under shuffled and graded inertia at the same half-ring inverse sums. Resolve the loop phase by recording its time derivative, not by treating wrapped angle as unwrapped. The uniform rotation threshold is a conditional symmetry result; the heterogeneous finite-time measurements refute its extension to resistance-matched profiles. Assumes ideal reciprocal isolated finite model and exact preparation; friction, pinning, phase-unwrapping errors, amplitude zeros and imperfect calibration matter. No laboratory confirmation, no literature priority, no evidence of prime statistics. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the Taylor laws, resistance matching and uniform pendulum reduction; finite model counterexample locally executed, independent manager audit pending. P1 OPEN. No routine user notification.

RESUME: do not repeat uniform/graded circulation sweeps. The residual energy does not protect a scale. Next distinct target is a genuinely symmetry-constrained multiloop circulation network where conserved independent flux combinations, if any, survive heterogeneous positive inertia and local charge dynamics. Derive the invariant algebra before further simulation; if no nontrivial protection, retire this rotor family as an arithmetic selector, not as an exact physical transport model. Preserve previous results.
