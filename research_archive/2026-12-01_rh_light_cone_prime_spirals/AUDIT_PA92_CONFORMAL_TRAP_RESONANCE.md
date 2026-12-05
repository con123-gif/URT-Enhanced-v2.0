# PA92 — autonomous commensurate axial modes protected from parametric transfer
2026-12-05 | Independent audit | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped classical dynamics); P1/G1 OPEN.

## Preflight and scope
Read root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897 and continuity 61459cfd; dedicated BOARD blob 0c85c53e96fe573f581e904f12aa8ef59c90c560 (M92), MANUSCRIPT f9312155, AUDIT e667c91f, prior PA91 commit b16a6454a16a1f3210ecc6af7e1313787806837f (separate owned note). Board search for Ermakov/scale/shape-energy precedents identified M76's untrapped inverse-square conformal dynamics; this result is the trapped extension and exact commensurate Floquet cancellation, not a rediscovery of free expansion. No claim of literature novelty (the scaling symmetry is standard conformal mechanics). Historical transcripts and all auxiliary records not exhaustively recovered; no old project changes. No independent CI/lab replay.

## M92 independent analytic audit
Accept scoped weak-amplitude tongue. Let q=p+2, lc=3/(1+2^(-p-1)), Omega=sqrt(q)+O(eps²). With axial u''=-u+u^(-p-1), u=1+eps cos(Omega t)+O(eps²) over one cycle: the second-order forcing has only constant and second harmonic, hence no O(eps) frequency shift. For transverse b''+[Omega²/4+f(t)]b=0, f=delta+lc q eps cos(Omega t)+O(eps²), put a=Omega/2, rotating fundamental matrix columns (cos at,-a sin at), (sin at,a cos at). The exact rotating perturbation is f/a times [[sin cos,sin²],[-cos²,-cos sin]]. Averaging over P=2pi/Omega gives off-diagonal (delta-lc q eps/2)/Omega and -(delta+lc q eps/2)/Omega, diagonal O(eps²). Duhamel remainder O(eps²) at fixed scaled d=2delta/(lc q eps). Rotating monodromy = -M, determinant 1 exactly. For real 2x2 N=-M the discriminant (N11-N22)^2+4N12 N21 has leading term 4 P²[(lc q eps/2)²-delta²]/Omega². Thus stable side |d|>1 has strictly negative discriminant for sufficiently small eps; unimodularity puts both eigenvalues on unit circle. Unstable side gives the stated positive exponent, away from edge. Accept no claim at |d|=1, no conclusion about finite-amplitude capture, and the reported numerical sweep not independently duplicated.

## New physical discriminator: a commensurate mode with exactly zero parametric growth
Use a regular finite repulsive many-body trap with equal masses, common axial harmonic frequency w0, and pair potential sum Cij |xi-xj|^(-p), Cij>0. Positions are collinear, all transverse coordinates fixed zero (an invariant subspace of the planar trap). For p=2 dimensionless time w0 t and length (C0/(m w0²))^(1/4), energy m w0² L². For other powers use their corresponding natural length exponent 1/(p+2); compare nondimensional systems. No primes, zeta, fitting, or prescribed modulation of the physical equations.

Write x''+x=-grad U_p(x). Introduce an arbitrary positive auxiliary scale u with u''+u=u^(-3), u(0)=A>0,u'(0)=0; exact u²=A² cos²t+A^(-2) sin²t, period pi. Define theta'=u^(-2), theta(0)=0 and x=u y(theta). Direct differentiation cancels the mixed derivative, x''+x=u^(-3)(y_theta_theta+y). Homogeneity of the force gives
    y_theta_theta+y=-u^(2-p) grad U_p(y).
For p=2 this is EXACTLY the original autonomous system; both H(x,x') and H(y,y_theta) are conserved separately, with y=x/u and y_theta=u x'-u' x. The physical experiment is a paired preparation: start the second system at (Ax0,v0/A) versus (x0,v0), evolve both without time-dependent drive, and predict the entire trajectory after independently computed u and theta. Theta(t+pi)=theta(t)+pi, since int_0^pi dt/(A² cos²t+A^-2 sin²t)=pi. Therefore theta-t is bounded and periodic; this clock cannot acquire asymptotic log-time. This does not prohibit some other observable from producing a logarithmic spectrum. For p!=2 and nonconstant u, the exact transformed force changes; the same trajectory-collapse law cannot hold for nonzero force. Random positive pair couplings do not break the p=2 symmetry.

Specialize to three equal-coupling particles as in M91/M92. At axial equilibrium (-a0,0,a0), the axial Hessian has COM eigenvalue 1, breathing eigenvalue q=4, and even shape eigenvalue 1+(p+1)lc=9 (pair Laplacian with edge weights p(p+1)/a0^(p+2) and outer-pair weight 2^(-p-2) times this). Along the exact breathing orbit the last axial variation z obeys
    z''+[1+8/u^4]z=0.
The same change z=u v(theta) yields v_theta_theta+9v=0. After physical pump period pi, theta advances pi, so the v and v_theta state map is -I. The periodic invertible conversion (z,z')=(u v,u' v+v_theta/u) then gives monodromy EXACTLY -I for every finite A>0. Both multipliers -1, no Jordan growth, no parametric instability whatsoever in this sector. The native shape/pump frequency ratio at equilibrium is 3/2, i.e. precisely the third parametric resonance condition 2 omega_shape=3 omega_pump. Exact commensurability and autonomous periodic modulation do not suffice for energy transfer. This is a symmetry protection, not an assertion of stability in the transverse zigzag sector of M92. At A=1 the stationary orbit is the continuous limiting control. For p=2 anisotropic transverse motions do not obey the same transform unless trap frequencies coincide; no full planar stability claim.

Experimental discriminator: calibrate trap frequency and repulsion exponent independently; prepare a collinear equilibrium breathing launch and a small independent axial even seed, measure stroboscopic signed displacement and velocity over complete breathing periods. Predicted alternating sign without exponential growth, all A>0 in ideal linear seed response. Separately prepare scaled arbitrary trajectories and check mapped position and velocity, compare against other measured force powers/random pair strengths. Need finite seed, actual inverse-square law over sampled range, trap harmonicity, alignment, damping, finite precision and transverse confinement; these effects can break exact symmetry. No inference from finite data to a fundamental RH law.

## Executed certificate
Local NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1 python /tmp/pa92.py, exit 0. 60 paired cases from four independently randomized 3/4-particle configurations, three scale factors, five powers (2, .5, 1, 3, seeded random .6–1.7); 132 full trajectories counting 12 refinements, plus six independent variational monodromy integrations for A=.55,.8,1,1.2,1.7,2.5. All programmed assertions passed. Maximum physical energy relative drift 1.1393419541150251e-10; p=2 mapped trajectory discrepancy 1.9080964586137839e-10; refinement discrepancy 2.187017789090362e-10; non-p=2 mapped discrepancy range .7433719310476473–4.966330094966244 (absolute max component in normalized phase space over each run); monodromy maximum entrywise |M+I| 2.6001423236721166e-12; determinant discrepancy 1.3844481117075702e-13. These are numerical consistency checks, not interval bounds. Random couplings/initial data, not arbitrary random interaction laws. No CI claim.

Exact replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(921205)
T=np.linspace(0,4*np.pi,401)
def force(x,p,k):
    i,j=np.triu_indices(len(x),1); d=x[i]-x[j]
    mag=p*k*d/abs(d)**(p+2)
    f=np.zeros_like(x); np.add.at(f,i,mag); np.add.at(f,j,-mag)
    return f
def energy(z,p,k):
    n=z.shape[0]//2; x=z[:n]; v=z[n:]; i,j=np.triu_indices(n,1)
    return .5*np.sum(x*x+v*v,axis=0)+np.sum(k[:,None]/abs(x[i]-x[j])**p,axis=0)
def run(z,p,k,t,rtol):
    n=len(z)//2
    def rhs(t,z):return np.r_[z[n:],-z[:n]+force(z[:n],p,k)]
    sol=solve_ivp(rhs,[0,t[-1]],z,t_eval=t,rtol=rtol,atol=rtol/100,method='DOP853',max_step=.08)
    assert sol.success
    return sol.y
maxe=0.; maxmatch=0.; maxref=0.; controls=[]; cases=0
for trial in range(4):
    n=3+trial%2; x=np.arange(n,dtype=float)+rng.uniform(-.12,.12,n);x-=x.mean()
    v=rng.uniform(-.3,.3,n);v-=v.mean(); k=rng.uniform(.6,1.4,n*(n-1)//2)
    for a in [.8,1.35,1.8]:
        u=np.sqrt(a*a*np.cos(T)**2+a**-2*np.sin(T)**2)
        ud=(a**-2-a*a)*np.sin(T)*np.cos(T)/u
        tau=np.unwrap(np.arctan2(np.sin(T)/a,a*np.cos(T)))
        assert max(abs(tau[::100]-T[::100]))<1e-12
        for p in [2.,.5,1.,3.,float(rng.uniform(.6,1.7))]:
            z=np.r_[a*x,v/a]; zref=np.r_[x,v]
            y=run(zref,p,k,tau,2e-11); X=run(z,p,k,T,2e-11)
            Y=np.vstack([X[:n]/u,u*X[n:]-ud*X[:n]])
            err=np.max(np.abs(Y-y));E=energy(X,p,k);maxe=max(maxe,max(abs(E/E[0]-1)))
            cases+=1
            if p==2:
                fine=run(z,p,k,T,2e-13);maxref=max(maxref,np.max(abs(fine-X)))
                maxmatch=max(maxmatch,err);assert err<2e-8
                EY=energy(Y,p,k);assert max(abs(EY/EY[0]-1))<2e-8
            else:controls.append(err);assert err>1e-4
maxmono=0.; maxdet=0.; pump=[]
for a in [.55,.8,1.,1.2,1.7,2.5]:
    def rhs(t,z):
        u2=a*a*np.cos(t)**2+a**-2*np.sin(t)**2
        A=np.array([[0.,1.],[-1-8/u2**2,0.]])
        return (A@z.reshape(2,2)).ravel()
    sol=solve_ivp(rhs,[0,np.pi],np.eye(2).ravel(),rtol=2e-12,atol=2e-14,method='DOP853',max_step=.025)
    M=sol.y[:,-1].reshape(2,2);maxmono=max(maxmono,np.max(abs(M+np.eye(2))));maxdet=max(maxdet,abs(np.linalg.det(M)-1));pump.append((a,M.tolist()))
    assert np.max(abs(M+np.eye(2)))<2e-8
print('paired cases',cases,'full trajectories',2*cases+12,'max energy drift',maxe,'max matched trajectory discrepancy',maxmatch,'max refinement',maxref,'control discrepancy range',min(controls),max(controls),'monodromy cases',len(pump),'max M+I',maxmono,'max det',maxdet)
assert maxe<2e-8 and maxref<2e-8
~~~

RESUME HERE / manager handoff: accept M92 weak tongue; distinguish commensurability from transfer and check symmetry-protected couplings before promoting autonomous ratio locking. Next investigate a reciprocal dynamical detuning variable with independently calibrated inertia and coupling; measure phase capture versus symmetry-decoupled control. Do not duplicate M92 or infer zeta from exact rational commensurability. This known class of symmetry is a scoped counterexample only, no substantial fundamental discovery or broad falsification. No user notification. Previous research/gates/workflows/schedules untouched.
