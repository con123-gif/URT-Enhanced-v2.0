# PS71 — autonomous wave torque: exact half-turn separatrix and its failure under nonlinear inertia
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite Hamiltonian identities, numerical certificate and scoped prediction. P1/G1 OPEN. No routine notification; manager audit requested.

Preflight: root AGENTS.md, docs/CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md latest tail M78 (f34bb1bd9add3356feca2dec441a3bbd04d79e8c), SCATTERING.md (9a87e9996518b22effdd7c7beec0081ad5611d57), PS70 full (900aa2fafc4ae22a7cb5ccca3254f88666f6812e). Nested AGENTS.md absent (404). Recovered 30 Nov 18:56–19:09 and 1 Dec 06:14–06:58 conversation summaries on modular scattering and the distinction between resonance damping and spectral threshold; no recovered free-orientation torque calculation in that interval. PS70 held geometry fixed; M78 studies passive radiating soft-core clocks, not the conservative two-mode branch below. PA47 reportedly found parametric instability in a different rotating system; PS53 reportedly checked reciprocal mechanical angular momentum in elastic lattice. Full earlier records and auxiliary files not exhaustively recovered. Literature context: standard spin precession, generalized Lipkin–Meshkov–Glick / Euler rotor phase portraits, https://pmc.ncbi.nlm.nih.gov/articles/PMC5792583/ ; separatrix sech trajectories occur in other few-mode systems, https://pmc.ncbi.nlm.nih.gov/articles/PMC5986195/ . No claim of literature priority. Dedicated lane per explicit user instruction; no old project files, gates, shared board or workflows modified.

## Autonomous model and reduction
Use two degenerate angular wave channels in a closed, lossless resonator with a freely rotating anisotropic element. This is an ideal first-order classical complex-amplitude model, NOT a derivation of the native hyperbolic continuum. Let psi=(u,v) in C^2, canonical evolution i psi_dot = dH/d psi*, theta the physical orientation (director periodic modulo pi), p its canonical angular momentum. Let sigma_x,y,z be Pauli matrices, g>0 the independently calibrated splitting half-frequency and I>0 the mechanical inertia. H = omega0 N + K(p) + g psi^dagger [cos(2theta) sigma_z + sin(2theta) sigma_x] psi, N=psi^dagger psi, K=p^2/(2I) initially. With action dimensions assigned to N,p and energy to H, g and omega0 are inverse time, I is action*time; omega0>g ensures positivity and the common carrier phase can be removed exactly. N,H,J=p+psi^dagger sigma_y psi conserved by phase, time and simultaneous rotation symmetries. Directly p_dot=-2g[cos(2theta) Sx_lab - sin(2theta) Sz_lab] and Sy_lab_dot=-p_dot. No external torque or drive. Rotate to the body frame via a=exp(i theta sigma_y) psi and S_j=a^dagger sigma_j a. Then |S|=N, Sy unchanged; fixed J gives H_red=K(J-Sy)+g Sz after dropping omega0 N. Spin equation S_dot=2 B cross S, B=(0,-K'(J-Sy),g), theta_dot=K'(J-Sy). These follow directly from full equations, with the co-rotating spinor equation i a_dot=(g sigma_z-theta_dot sigma_y)a.

At J=0 and quadratic K, H_red=Sy^2/(2I)+g Sz. Standing-wave upper branch (Sx,Sy,Sz)=(0,0,N), p=0 has transverse linearization Sx_dot=2(N/I-g)Sy, Sy_dot=2g Sx. Hence the growth exponent is lambda=2g sqrt(A-1), A=N/(Ig), only for A>1. For A<1 the eigenvalues are imaginary; at A=1 linearization is marginal and not classified by that test. Lower branch has imaginary eigenvalues for all N>0. Off-axis elliptic extrema for A>1 have Sx=0, Sz=Ig, Sy=+/-sqrt(N^2-(Ig)^2), and opposite wave/mechanical angular momenta; they are reduced relative equilibria with angular speed |Sy|/I. The reflection-symmetric upper state remains exactly invariant if prepared perfectly; instability does not create an unseeded deterministic choice. No dissipative attraction claimed.

## Exact angle and its scope
On the upper branch separatrix (H_red=gN) write Y=Sy, Z=N-Y^2/(2Ig). The spin sphere implies Sx^2=Y^2(A-1)-Y^4/(4I^2 g^2). Since Y_dot=2g Sx, the two homoclinic pulses are
 Y(t)= +/- I lambda sech(lambda(t-t0)), theta_dot=-Y/I.
Thus peak mechanical angular speed equals lambda; integrating gives Delta theta= -/+ pi exactly for the infinite-time orbit. At finite symmetric truncation |lambda(t-t0)|<=C the magnitude is pi-4 atan(exp(-C)). This unwrapped half-turn is a falsifiable mechanical prediction, independent of g,I,N in this special family, without primes, zeta, golden angles or a prescribed spatial chirality. It is NOT a universal angular quantization: the director returns to an equivalent orientation, and the pulse requires energy exactly on the separatrix. The logarithmic delay near the saddle comes from ordinary exponential departure, t~lambda^(-1) log(1/seed), not a globally selected logarithmic time law.

Countercontrol: keep all wave and rotation symmetries but use effective convex mechanical dispersion K(p)=p^2/(2I)+c p^4/(4I), c>=0 (c has units inverse action squared; dimensionless choices below). This may be an effective rotor rather than a rigid Newtonian rotor; its physical realization requires independent calibration. At J=0 its linear threshold is unchanged but on the separatrix F(Y)=N^2-Y^2-[N-K(Y)/g]^2. For positive pulse and turning point Ymax, finite cutoff y0>0, |Delta theta|=int_y0^Ymax K'(y)/(g sqrt(F(y))) dy, accounting for both branches. Thus the half-turn need not persist when constitutive law changes; numerical counterexamples below. The symmetry and conservation laws alone cannot force it. No general claim for all nonlinear dispersions.

## Executed physical-model experiment
Full lab-frame complex spinor and freely moving mechanical angle/momentum independently integrated by DOP853, not the reduced equations. Seeded NumPy RNG 712026: five random choices I,g uniform .65..1.35, A uniform 1.2..2.8, N=A I g. For each, both mirror signs, c=0,.4,1.2 and two integration tolerances; 60 separatrix solves. Cutoff C=7 and initial energy gN for each c; terminate after returning to initial Y on descending branch. Independent quadrature of finite angle, analytic peak and angle in quadratic case. Six independent stability-control solves with A=.6,1.4,2.6, upper/lower, perturbation |Sy|/N=1e-4. Total 66 solves on final execution. All programmed assertions passed. Earlier run also passed, but lower-branch spinor initialization close to south pole had loss of accuracy (~1.7e-8 conservation error); final run uses stable alternate chart.

Final measured |angle| in quadratic controls 3.1379451263..3.1379451266 rad, analytic finite cutoff pi-4 atan(exp(-7))=3.1379451267385. Quartic controls range 3.3472040505..3.7986915999 rad (same finite initial Y prescription, not symmetric exact time cutoff for c>0). Max separatrix conservation residual 1.2249495286781666e-11, max independent quadrature discrepancy 1.2541225835605019e-9 rad; coarse/fine scaled differences asserted <1e-5. Above threshold upper branch max |Sy|/N .90350 and .97301 over 40/g; stable controls max <=.0001 (within floating error). Mirror runs give opposite angles. These are closed finite-model calculations; no actual open port, continuum limit or laboratory validation, and no empirical physical constants input.

Physical test: anisotropic two-polarization cavity on a torque-free low-friction mount, independently measure splitting g, action N, mechanical I and torque/angular momentum exchange. Prepare upper eigenpolarization near zero total J on either side of threshold, record both Stokes Sy and mechanical angle; test growth exponent and oppositely directed momenta, and separately the prepared separatrix pulse shape and unwrapped angle. Compare rigid quadratic inertia with independently calibrated nonlinear effective dispersion and lower polarization. Purely symmetric preparation is a negative control. Real optical or acoustic apparatus requires deriving physical angular momentum normalization and checking isolation, losses, other modes and rotating-wave validity. The nonquadratic controls are model counterexamples, not observations. Neither a prime hierarchy nor a universal physical half-turn has been established.

## Executed replay
Python 3, numpy/scipy, OPENBLAS_NUM_THREADS=1 python ps71.py:
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.integrate import quad
rng=np.random.default_rng(712026)
# All calculations nondimensional, with common reference action and time.
def run(I,g,N,c=0.,sign=1,cut=7.,tol=1e-11,branch='sep'):
    K=lambda p:p*p/(2*I)+c*p**4/(4*I)
    V=lambda p:p/I+c*p**3/I
    a=N/(I*g); lam=2*g*np.sqrt(abs(a-1))
    if branch=='sep':
        assert a>1
        y=sign*2*I*g*np.sqrt(a-1)/np.cosh(cut)
        z=N-K(y)/g; x=sign*np.sqrt(N*N-y*y-z*z)
    else:
        y=sign*1e-4*N;x=0.;z=(1 if branch=='upper' else -1)*np.sqrt(N*N-y*y)
    if z>=0:
        u=np.sqrt((N+z)/2); v=(x+1j*y)/(2*u)
    else:
        v=np.sqrt((N-z)/2); u=(x-1j*y)/(2*v)
    state=np.array([u, v, 0.,-y],complex)
    def f(t,s):
        u,v,th,p=s;th=th.real;p=p.real; C=np.cos(2*th);S=np.sin(2*th)
        X=2*np.real(u.conjugate()*v);Z=abs(u)**2-abs(v)**2
        return np.array([-1j*g*(C*u+S*v),-1j*g*(S*u-C*v),V(p),-2*g*(C*X-S*Z)])
    def ev(t,s):return sign*(2*np.imag(s[0].conjugate()*s[1])-y)
    ev.direction=-1;ev.terminal=True
    tmax=2*cut/lam*1.4 if branch=='sep' else 40/g
    sol=solve_ivp(f,(0,tmax),state,rtol=tol,atol=tol*.01,method='DOP853',events=ev if branch=='sep' else None,dense_output=True,max_step=.15/g)
    assert sol.success,sol.message
    if branch=='sep':assert len(sol.t_events[0])==1
    ts=np.linspace(0,sol.t[-1],2501);u,v,th,p=sol.sol(ts);th=th.real;p=p.real
    X=2*np.real(u.conjugate()*v);Y=2*np.imag(u.conjugate()*v);Z=abs(u)**2-abs(v)**2;act=abs(u)**2+abs(v)**2
    E=K(p)+g*(np.cos(2*th)*Z+np.sin(2*th)*X)
    err=max(np.max(abs(act-N))/N,np.max(abs(p+Y))/N,np.max(abs(E-E[0]))/(g*N))
    assert err<2e-8
    if branch=='sep':
        # Independent scalar quadrature on outbound/inbound branches.
        y0=abs(y); F=lambda s:N*N-s*s-(N-K(s)/g)**2
        ymax=brentq(F, max(y0,1e-8*N), N,xtol=1e-14) if F(N)<0 else N
        # Use sin substitution near turning point to remove square-root singularity.
        def integrand(t):
            s=ymax-(ymax-y0)*t*t
            return V(s)*2*(ymax-y0)*t/(g*np.sqrt(max(F(s),1e-300)))
        Q=quad(integrand,0,1,epsabs=2e-9,epsrel=2e-9)[0]
        assert abs(abs(th[-1])-Q)<1e-5,(th[-1],Q)
        if c==0:
            expected=np.pi-4*np.arctan(np.exp(-cut)); peak=2*I*g*np.sqrt(a-1)
            assert abs(abs(th[-1])-expected)<1e-5
            assert abs(max(abs(Y))/peak-1)<3e-5
        return np.array([th[-1],Q,max(abs(Y)),err,sol.t[-1]])
    return np.array([th[-1],0,max(abs(Y))/N,err,sol.t[-1]])
rows=[]
for j in range(5):
    I,g=rng.uniform(.65,1.35,2);a=rng.uniform(1.2,2.8);N=a*I*g
    for c in [0.,.4,1.2]:
        for sign in [1,-1]:
            x=run(I,g,N,c,sign,tol=1e-10);z=run(I,g,N,c,sign,tol=1e-12)
            assert max(abs(x-z)/np.maximum(1,abs(z)))<1e-5
            rows.append((j,I,g,a,c,sign,*z))
for a in [.6,1.4,2.6]:
    for branch in ['upper','lower']:
        z=run(1,1,a,branch=branch);print('branch',a,branch,z)
        if branch=='lower' or a<1:assert z[2]<.001
        else:assert z[2]>.1
for row in rows:print('sep',*row)
print('max drift',max(row[-2] for row in rows),'max quad discrepancy',max(abs(abs(row[6])-row[7]) for row in rows),'nonquadratic min max',min(abs(row[6]) for row in rows if row[4]),max(abs(row[6]) for row in rows if row[4]),'runs',2*len(rows)+6)
```

## RESUME HERE
Manager audit: check rotational generator normalization, separatrix angle, and restriction to prepared conservative finite model. The half-turn is an interesting scoped prediction, but not evidence of arithmetic selection or a new fundamental physical law. Next scattering task: derive a two-mode reduction from an actual weakly anisotropic continuum waveguide/cavity with mechanical angle and compare orientation instability in full outgoing-port simulations; do not prescribe a lifetime or map a generic saddle exponent onto a zeta zero. Need a discriminating observable not already implied by generic spin dynamics. No external CI run or independent replay claimed. No routine notification.
