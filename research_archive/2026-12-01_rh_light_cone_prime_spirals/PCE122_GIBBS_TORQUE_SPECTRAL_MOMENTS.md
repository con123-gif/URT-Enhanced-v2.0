# PCE122 — stationary torque spectral moments and local inertia intervention
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic identities and executed sandbox certificate; P1/G1 OPEN. Manager audit requested. Resume PCE121_WINDING_ORBIT_TRANSVERSE_STABILITY.md (fd7e2cd0f2c4d4f00fe7fc06677abec41bb44405); abandon prepared matched-period orbit. PCE119 (e7026470c0487cd5d48335f3728c3c57ce4ed526) gives finite-energy signed-current suppression, but not a size-independent canonical moment bound or a test of spectral shape at fixed equilibrium. PCE117 (36571922f18e1186af9fdf2a55774f20027cffd2) is linear normal-mode residue sensitivity, not this finite-temperature nonlinear invariant ensemble. Root AGENTS a45bff80, state and log opening, protocol, continuity 61459cfd, BOARD 33edf684 (tail M127 and search excerpts), CONE_ENERGY 66f5f61a and named PCE notes inspected. Directory AGENTS absent. CI summary d68c6824 reports PASS at earlier 968cc34, run 47728729714, not this experiment. Historical and auxiliary records incompletely reconciled. No literature priority claim. No old files, native gates, protected workflows or schedules changed.

## Exact nonlinear stationary discriminator
Use PCE119 Hamiltonian on a finite simple graph with all edges mobile, positive g_e and I_e, complex wave amplitudes with norm N, oriented phase rotors (theta_e,P_e):
H=-2 sum_e Re(b_e)+sum_e P_e²/(2 I_e), b_e=g_e a_u* exp(i theta_e) a_v.
a'=i A(theta)a; theta'=P/I; P'=J=-2 Im b; local charges Q=|a|²+B P with B(source)=-1,B(destination)=+1 conserved. Same nondimensional action and energy units as PCE119. In particular physical rates scale as reference energy/reference action. The conditional canonical probability at fixed norm N, beta>0, has density proportional to exp(-beta H) times uniform sphere measure for a, uniform angle measure and Lebesgue momenta. Liouville invariance and norm/energy conservation make this a stationary ensemble, not a claim of ergodicity, laboratory equilibration or stationarity of individual prepared runs. Norm sphere measure is the restriction via delta(norm²-N) of phase-space volume up to a constant. The Gibbs mixture includes varying conserved charges Q; no fixed-Q canonical measure or result asserted.

Momentum variables are independent Gaussians with variance I_e/beta, independent of a,theta. Hence the equilibrium distribution of (a,theta) is independent of all I_e. Define K_e=2 Re b_e and D_e=-2 Im[g_e exp(i theta_e)((a'_u)* a_v+a_u* a'_v)], with a'=i A a independent of P. Exact nonlinear derivative J'_e=D_e-K_e P_e/I_e. Conditional on a, the gauge-invariant bond angle arg b_e has von Mises density proportional to exp(2 beta g_e |a_u a_v| cos alpha_e), independently across edges. These are integration variables, not externally specified oscillator phases or frequencies.

Let S_ef(domega) denote the matrix spectral measure for centered stationary current vector, with covariance convention C_ef(t)=E[J_e(t) J_f(0)]=integral exp(i omega t) S_ef(domega). Smooth flow and finite Gaussian moments give mean-square differentiation (e.g. J,J' and J'' have finite stationary second moments since wave norm bounds the amplitudes and the derivatives are polynomials in momenta with bounded coefficients). Then M0=integral S and M2=integral omega² S are real symmetric covariance matrices of J and J', respectively. Integration by parts in each periodic theta, using derivative of log density beta J_e and derivative_theta_e J_f=-delta_ef K_e, proves E[J_e]=0 and
M0_ef=delta_ef E[K_e]/beta.
Each diagonal is strictly positive because the conditional bond torque has nonzero variance for a_u a_v nonzero almost surely. Momentum independence and centering prove
M2_ef=E[D_e D_f]+delta_ef E[K_e²]/(beta I_e).
Consequently changing ONLY inertia I_e to I'_e at fixed beta,N,g changes exactly one entry of the second moment:
Delta M2_ee=(1/I'_e-1/I_e) E[K_e²]/beta.
All other entries of M2 and all of M0 remain unchanged. E[K_e²]>0. In particular with at least two edges the normalized stationary torque spectral measures cannot all be held fixed by even a single common time dilation after this intervention: unchanged positive second moment at another edge forces dilation factor one, contradicting the changed moment. This is exact for nonlinear dynamics and does not depend on a weak-amplitude expansion, phase locking, stable prepared trajectory or numerical spectral fit. It does not exclude invariant individual spectral lines, invariant ratios in a particular protected subspace, or an arithmetic law in a different observable or model.

Moreover stationarity and J=P' give the stronger size-independent local spectral bound
S_ee([-Omega,Omega]) <= Omega² Var(P_e)=Omega² I_e/beta,
and more generally for a finite real vector c, c^T S([-Omega,Omega]) c <= Omega² sum c_e² I_e/beta. This is uniform over increasing finite graphs at fixed local inertia and temperature for a fixed finite-support c; any weak limit of the corresponding spectral measures satisfies the bound on open intervals by Portmanteau and on closed intervals by taking slightly larger open intervals. No existence or uniqueness of a thermodynamic dynamics asserted. This is a low-frequency upper bound, not a universal exponent equality, and not RH's critical line.

Physical discriminator: prepare equilibrium ensembles at fixed wave action and calibrated temperature, with identical couplings and different inertia at just one rotor. Measure equal-time torque covariance and the curvature of stationary torque covariance (equivalently the mean square instantaneous torque derivative); the intervened edge changes precisely as above, off-diagonal and other-edge second moments do not. Measure independent hopping-energy quadrature K_e for the predicted slope. Calibrate physical momenta and time units without per-edge rescaling. No laboratory data, temperature preparation prescription, fixed-charge implementation, or infinite-system equilibration established. In equilibrium this law is a standard consequence of canonical mechanics, not a fundamental RH discovery.

## Executed receipt
Python NumPy/SciPy local container, OPENBLAS_NUM_THREADS=1, /tmp/pce122.py, exit 0. Five-vertex ring plus two chords; 7 mobile rotors. Norm N=5 and beta=.4. Three positive coupling profiles: uniform, generic inverse-square-root index, and seed-122 random. For each profile sample 160,000 independent accepted (a,theta) configurations using exact-law rejection sampling up to floating point; use common standard normal momentum samples for three inertia profiles (unit, change only first inertia to 4, generic power law). Total 480,000 distinct configuration samples, 9 moment comparisons, 27 full nonlinear trajectories on [0,4] plus 108 short forward/back integrations for two tolerances. No independent samples claimed across paired inertia interventions. Sampled amplitudes squared uniformly on the norm simplex before weighting, i.e. Dirichlet(1,...,1) scaled by N. Integrated angle likelihood weight product I0(c_e), c_e=2 beta g_e sqrt(n_u n_v). For a simple graph log product I0(c)<=sum c²/4<=beta² max(g)² N²/2 by power-series I0(x)<=exp(x²/4) and sum_edges n_u n_v<=N²/2. Rejection envelope valid without a fit; uniform independent wave phases and conditional von Mises alpha yield theta=alpha+phi_u-phi_v. Batch overshoot discarded; printed accepted/sample draw ratios are retained sample counts divided by all proposals, not exact acceptance probabilities.
All programmed assertions passed, largest absolute empirical identity residual in standard-error units 3.318764287374501 (7-SE diagnostic, not simultaneous certified confidence). Maximum absolute finite difference derivative mismatch 5.160398384163045e-7, sampled energy drift 6.696723175991792e-10, sampled local charge drift 1.1921585940655177e-10, max short-integration derivative change across tolerances 0 in floating arithmetic. First-edge M2 before/after inertia quadrupling: uniform 17.18326843/13.56571113; power 13.49597720/9.57577318; random 36.23265363/29.52810699. Predicted shifts from independently measured K² (same equilibrium samples, not independent experiment): -3.68684418,-3.90890168,-6.77988239; paired observed -3.61755730,-3.92020403,-6.70454664. Second-edge M2 exactly identical for paired inertia samples because instantaneous derivatives are identical. Ensemble identities numerically supported by IID configurations, not a long-time trajectory periodogram; spectral measure identities and IR bound are analytic only. No empirical spectral exponent, prime statistic, resonance spacing or zeta comparison claimed. Geometry, beta, inertia, couplings, controls, sample size, seed and tolerances investigator-selected without fitting. No fresh CI, independent audit or lab validation.

## Executed replay
~~~python
import numpy as np
from scipy.special import i0e
from scipy.integrate import solve_ivp
rng=np.random.default_rng(122)
n=5; N=float(n);u=np.array([0,1,2,3,4,0,1]);v=np.array([1,2,3,4,0,2,3]);m=len(u);B=np.zeros((n,m));B[u,np.arange(m)]=-1;B[v,np.arange(m)]=1
beta=.4; M=160000
profiles={'uniform':np.ones(m),'power':(1+np.arange(m))**(-.5),'random':rng.uniform(.6,1.4,m)}
maxstat=maxfd=maxH=maxQ=maxref=0.
def sample(g):
    out=[];accepted=0;draw=0;bound=beta**2*max(g)**2*N*N/2
    while accepted<M:
        x=rng.dirichlet(np.ones(n),size=40000)*N
        c=2*beta*g*np.sqrt(x[:,u]*x[:,v]); logw=np.sum(np.log(i0e(c))+c,axis=1)
        assert max(logw)<=bound+1e-12
        y=x[np.log(rng.random(len(x)))<logw-bound];out.append(y);accepted+=len(y);draw+=len(x)
    x=np.concatenate(out)[:M];phi=rng.uniform(-np.pi,np.pi,x.shape);a=np.sqrt(x)*np.exp(1j*phi)
    alpha=rng.vonmises(0,2*beta*g*np.sqrt(x[:,u]*x[:,v]));th=alpha+phi[:,u]-phi[:,v];return a,th,M/draw

def terms(a,th,g):
    z=g*np.exp(1j*th);bond=a[...,u].conj()*z*a[...,v];da=np.zeros_like(a)
    for e in range(m):
        da[...,u[e]]+=1j*z[...,e]*a[...,v[e]];da[...,v[e]]+=1j*z[...,e].conj()*a[...,u[e]]
    J=-2*bond.imag;K=2*bond.real;D=-2*np.imag(z*(da[...,u].conj()*a[...,v]+a[...,u].conj()*da[...,v]));return da,J,K,D

def check(res,scale):
    global maxstat
    err=abs(res.mean(axis=0));se=res.std(axis=0,ddof=1)/np.sqrt(len(res));z=np.max(err/np.maximum(se,1e-14));maxstat=max(maxstat,z);assert np.all(err<=7*se+1e-11*scale),(z,err,se)

def cov(a):return np.einsum('bi,bj->bij',a,a)
for name,g in profiles.items():
    a,th,accept=sample(g);da,J,K,D=terms(a,th,g);Z=rng.normal(size=(M,m));C0=cov(J);target=np.zeros_like(C0);target[:,np.arange(m),np.arange(m)]=K/beta;check(C0-target,1);check(J,1)
    I0=np.ones(m);I1=I0.copy();I1[0]=4.;I2=(1+np.arange(m))**.6
    base=cov(D);mom=[]
    for I in [I0,I1,I2]:
        P=Z*np.sqrt(I/beta);Jdot=D-K*P/I;C2=cov(Jdot);target=base.copy();target[:,np.arange(m),np.arange(m)]+=K*K/(beta*I);check(C2-target,1);mom.append(C2.mean(0))
        for idx in range(3):
            y=np.r_[a[idx].real,a[idx].imag,th[idx],P[idx]]
            def rhs(t,y):
                a1=y[:n]+1j*y[n:2*n];th1=y[2*n:2*n+m];p1=y[2*n+m:];da1,j,_,_=terms(a1,th1,g);return np.r_[da1.real,da1.imag,p1/I,j]
            def obs(y):
                a1=y[:n]+1j*y[n:2*n];th1=y[2*n:2*n+m];p1=y[2*n+m:];_,j,k,_=terms(a1,th1,g);return j,-sum(k)+sum(p1*p1/(2*I)),abs(a1)**2+B@p1
            h=1e-4
            vals=[]
            for tol in [2e-10,2e-12]:
                ss=[]
                for sgn in [-1,1]:
                    sol=solve_ivp(rhs,(0,sgn*h),y,rtol=tol,atol=tol*.01,method='DOP853');assert sol.success;ss.append(obs(sol.y[:,-1]))
                fd=(ss[1][0]-ss[0][0])/(2*h);err=np.max(abs(fd-Jdot[idx]));maxfd=max(maxfd,err);assert err<1e-5;vals.append(fd)
            maxref=max(maxref,np.max(abs(vals[0]-vals[1])))
            sol=solve_ivp(rhs,(0,4),y,t_eval=np.linspace(0,4,81),rtol=2e-11,atol=2e-13,method='DOP853');assert sol.success
            o=[obs(w) for w in sol.y.T];H=np.array([z[1] for z in o]);Q=np.array([z[2] for z in o]);eh=np.max(abs(H-H[0]));eq=np.max(abs(Q-Q[0]));maxH=max(maxH,eh);maxQ=max(maxQ,eq);assert max(eh,eq)<1e-7
    Jd0=D-K*Z/np.sqrt(beta*I0);Jd1=D-K*Z/np.sqrt(beta*I1);diff=cov(Jd1)-cov(Jd0);pred=np.zeros_like(diff);pred[:,0,0]=K[:,0]**2/beta*(1/I1[0]-1/I0[0]);check(diff-pred,1)
    print(name,'accept',accept,'M0 diag',np.diag(C0.mean(0))[:2],'M2 base/change',np.diag(mom[0])[:2],np.diag(mom[1])[:2],'pred shift',pred[:,0,0].mean(), 'measured shift',diff[:,0,0].mean(),flush=True)
print('max statistical z, FD, H, Q, refinement',maxstat,maxfd,maxH,maxQ,maxref)
~~~
Only comments omitted from executed source.

RESUME HERE: stationary signed-current infrared bound is now uniform in system size for canonical local measurements, and full normalized torque spectral shape fails local inertia invariance. No evidence of independently generated arithmetic frequency hierarchy. Next distinguish the conserved Gauss-charge contribution to the inverse-frequency torque moment from the actual dynamic cycle-sector response, using a genuinely fixed-charge invariant ensemble or projection bound with independent observable and no repeat of M0/M2 sweep. Manager audit requested via this note. No substantial RH-specific physical discovery or decisive broad falsification, no notification warranted.
