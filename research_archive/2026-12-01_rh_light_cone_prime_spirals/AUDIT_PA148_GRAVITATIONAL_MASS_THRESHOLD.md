# PA148 — independent audit of gravitational log chirps; mass-ratio focus/node threshold (2026-12-07)

Manager handoff. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped mathematical model. P1/G1 OPEN. Read AGENTS.md, continuity 61459cfd, BOARD d120d99b8af6be85faec5245f4cd531d9707d14b (M148), AUDIT e667c91f, LOG_TIME, PRIME_GEOMETRY, MANUSCRIPT 5c6c3a6b, I146 6c7ef119 and current conversation. Targeted search for unequal/central masses and mass ratio found historical contact geometry, not this gravitational mass threshold. Full history, auxiliary notes, old Cathedral state/log and CI not exhaustively retrieved. No literature novelty claim. No changes to manager board, other specialists, protected workflows, gates or schedule. Manager's next planned longitudinal/positive-energy crossover remains distinct.

## Audit M148

ACCEPT the symmetric mass metric, shape potential, energy elimination, and stable focus for equal masses at exact zero energy. Pair distances are 2a and sqrt(a²+9b²); R²=2a²+6b². U(0)=5/sqrt(2), U''(0)=-7/sqrt(2). Kinematic u=dtheta/dlog R and conservation give the stated autonomous equation; the dimensionless eigenvalues are -1/4 +/- i sqrt(255)/20. The nonzero asymptotic oscillation coefficient follows by rescaled variation of constants: write remainder B(y)y, B=O(|y|), then the rescaled coefficient is integrable because the linear eigenvalues have equal real part, and the limiting fundamental matrix is invertible. Conversion to physical time uses Rdot~sqrt(2U(0)/R), not an assumption of a log-time physical clock. Full-shape unstable longitudinal direction checked: normalized collinear x=(-1,0,1)/sqrt(2), tangent (1,-2,1)/sqrt(6), ambient Hessian quadratic form sum_{i<j} 2 (delta x_i-delta x_j)^2/r_ij^3=12sqrt(2); spherical Hessian adds U(0), yielding 29/10. This establishes linear instability only. At positive E, bounded u and compact collision-free angular interval imply eventual positive damping bounded away from zero and forcing O(exp(-pz)); scalar differential inequality yields integrable u. No global escape inference. M148's own numerical receipts are author-only; direct independent Cartesian replay below instead.

## New scoped discriminator: changing just the central mass suppresses winding

Two equal outer masses m, central mass M*m, all positive, M dimensionless; set G=m=R_initial=1 in Newtonian units. Reflection-symmetric positions (-a,b),(0,-2b/M),(a,b) and similarly symmetric velocities have zero COM and angular momentum, and reflection is invariant under the physical force. Write c=1+2/M, R²=2a²+2c b², theta=atan2(sqrt(c)b,a). The mass-weighted kinetic energy is (Rdot²+R² thetadot²)/2. For attractive pair potentials -g_p m_i m_j/r^p with g_p normalized in its own dimensional units and 0<p<2, the shape potential is

U_p(theta)=2^(-p/2) cos(theta)^(-p)+2M*2^(p/2)(cos²(theta)+c sin²(theta))^(-p/2).

This follows from pair distances 2a and sqrt(a²+c²b²). At theta=0:
U_p(0)=2^(-p/2)+2M*2^(p/2);
U_p''(0)=p[2^(-p/2)-4*2^(p/2)].

On the expanding exact E=0 surface the physical equations give, with z=log R and u=theta',
theta'=u, u'=(1+u²)[U_p'/(2U_p)-(1-p/2)u].
Its linearization is theta''+d theta'+k theta=0, where
d=1-p/2, k=p(4-2^(-p))/(2(2M+2^(-p))).
Both positive for this range. Hence the origin is locally exponentially attracting in the symmetric shape plane. The focus/node discriminant is k-d²/4. Newtonian p=1 yields k=7/[2(1+4M)], d=1/2; the exact threshold is M=55/4. For 0<M<55/4 the nonzero small shape perturbations wind indefinitely as exp(-z/4) cos(omega z+phase), omega=sqrt(7/[2(1+4M)]-1/16). Physical log-time slope is 2omega/3. Thus changing only mass ratio tunes this slope continuously and switches off the infinite chirp above threshold despite conserving energy exactly. The time ratio between late adjacent zero crossings tends to exp(3pi/(2omega)) in the focus regime; it diverges as the threshold is approached. Not a stationary spectrum. At M=55/4 the repeated eigenvalue yields theta=e^(-z/4)(A+Bz+o(1)), not a zero-frequency periodic orbit. For nonzero small preparation (A,B) != (0,0). Justification: the Jordan exponential adds at most quadratic polynomial factors to the integrable rescaled nonlinear coefficient; the remainder of its limit is exponentially small times a polynomial, hence after multiplication by the Jordan factor is o(1). At M>55/4 eventual nonoscillation follows without assuming a generic eigenmode projection: express the exact scalar equation theta''+d(1+u²)theta'+k_eff(z)theta=0 with k_eff=-(1+u²)U_p'(theta)/(2 U_p(theta)theta) smoothly extended at zero. Remove the first derivative by a positive integrating factor; transformed equation v''+Q(z)v=0 with Q tending to k-d²/4<0, since u,u'->0. Two zeros in an interval where Q<0 contradict integration of v v''=-Q v² (boundary terms zero). Thus no infinite zeros for a nontrivial trajectory. All statements are local in small symmetric preparations; not unrestricted three-body stability. A finite isolated crossing in a node is allowed. No prime or zeta input, no golden adjustment, no mass selection, no measured values input. For non-Newtonian p the discriminant varies with both p and M, so not a universal critical mass. This rules out treating this family's log chirp as a universal arithmetic frequency generator; no broad RH falsification.

## Executed certificate

Local container Python NumPy/SciPy DOP853, /tmp/pa148.py exit 0. 13 profiles each at rtol 2e-11 and 2e-13: seven Newtonian masses incl exact threshold, four seeded random mass/initial shape controls and two inverse-power controls. Direct Cartesian pair forces in physical time, no enforced energy or shape ODE; reconstruction of z and u only for diagnostic. Initial E=0 deliberately prepared with radial velocity from potential, matched small angles for deterministic mass sweep, no fitted parameter. At z approximately 12 (8 for inverse-power controls) fine measured focus slopes for M=1,4,9,13: .798435685,.378658492,.179149515,.0594787849, vs .798435971,.378658623,.179149643,.0594788689. Zero crossings 3,1,0,0 over finite window, so do NOT claim direct observation of infinite winding near threshold. Critical and M=14,20 deterministic trajectories no crossing; two random node preparations had one crossing. Fine p=.5,1.5 slopes .404316288,1.07068961 vs .404316824,1.0706902. All final assertions passed: max fine relative energy residual normalized by instantaneous potential 2.43548177e-8, symmetry residual zero at sampled times, normalized linear diagnostic discrepancy 2.43933623e-6. Coarse residual <2e-6. Initial run stopped at M=13.75 due to rounded t_eval endpoint marginally exceeding t_span; fixed endpoint exactly, no tolerance relaxed. One seed, selected dimensionless mass ratios and force exponents, finite window, exact symmetry preparation (roundoff happened to preserve symmetry), no interval bounds, independent integrator or lab/CI. Numerical comparisons check linear regime, analytical argument establishes asymptotic classification. Potential physical test: vary central-to-outer mass ratio with measured symmetric near-parabolic escape, count signed bending zeros and measure physical-time ratio, calibrate masses and energy independently. Compare zero-E tolerance and off-symmetry tests from manager's separate next lane. Arbitrarily large scale and exact marginal energy are experimentally difficult; no observation claimed.

Replay (executed script, formatting preserved):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
rng=np.random.default_rng(148)

def run(M,th0,u0,tol,p=1.):
    m=np.array([1.,M,1.]); c=1+2/M
    a=np.cos(th0)/np.sqrt(2); b=np.sin(th0)/np.sqrt(2*c)
    da=-np.sin(th0)/np.sqrt(2); db=np.cos(th0)/np.sqrt(2*c)
    q=np.array([[-a,b],[0,-2*b/M],[a,b]])
    tangent=np.array([[-da,db],[0,-2*db/M],[da,db]])
    def potential(q):
        return sum(m[i]*m[j]/np.linalg.norm(q[i]-q[j])**p for i in range(3) for j in range(i))
    U0=potential(q); v0=np.sqrt(2*U0/(1+u0*u0)); v=v0*(q+u0*tangent)
    def rhs(t,y):
        q,v=y.reshape(2,3,2); f=np.zeros_like(q)
        for i in range(3):
            for j in range(i):
                d=q[j]-q[i]; F=p*m[i]*m[j]*d/np.linalg.norm(d)**(p+2)
                f[i]+=F;f[j]-=F
        return np.r_[v.ravel(),(f/m[:,None]).ravel()]
    Uc=2**(-p/2)+2*M*2**(p/2); zmax=12. if p==1 else 8.; d0=1-p/2; tmax=np.expm1((1+p/2)*zmax)/((1+p/2)*np.sqrt(2*Uc)); ts=np.expm1(np.linspace(0,np.log1p(tmax),801)); ts[-1]=tmax
    sol=solve_ivp(rhs,[0,tmax],np.r_[q.ravel(),v.ravel()],t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853'); assert sol.success
    Q,V=sol.y.T.reshape(-1,2,3,2).transpose(1,0,2,3)
    R=np.sqrt(np.sum(m[None,:,None]*Q*Q,axis=(1,2))); z=np.log(R)
    a=(Q[:,2,0]-Q[:,0,0])/2; b=(Q[:,0,1]+Q[:,2,1])/2
    da=(V[:,2,0]-V[:,0,0])/2; db=(V[:,0,1]+V[:,2,1])/2
    th=np.arctan2(np.sqrt(c)*b,a); udot=np.sqrt(c)*(a*db-b*da)/(a*a+c*b*b)
    vr=np.sum(m[None,:,None]*Q*V,axis=(1,2))/R; u=udot*R/vr
    K=np.sum(m[None,:,None]*V*V,axis=(1,2))/2
    P=sum(m[i]*m[j]/np.linalg.norm(Q[:,i]-Q[:,j],axis=1)**p for i in range(3) for j in range(i))
    energy=np.max(abs(K-P)/P)
    sym=max(np.max(abs(Q[:,1,0])/R),np.max(abs(Q[:,0,0]+Q[:,2,0])/R),np.max(abs(Q[:,0,1]-Q[:,2,1])/R))
    k=p*(4-2**(-p))/(2*(2*M+2**(-p))); A=np.array([[0,1],[-k,-d0]])
    linear=np.array([expm(A*x)@np.array([th0,u0]) for x in z]); nonlinear=np.c_[th,u]; err=np.max(abs(nonlinear-linear))/np.hypot(th0,u0)
    assert energy<2e-6 and sym<1e-7 and err<5e-5
    crossings=np.sum(th[1:]*th[:-1]<0)
    if k>d0*d0/4:
        omega=np.sqrt(k-d0*d0/4); phase=np.unwrap(np.angle(th-1j*(u+d0*th/2)/omega)); slope=(phase[-1]-phase[0])/(z[-1]-z[0]); assert abs(slope-omega)<3e-5
    else: omega=0.; slope=0.
    print(f'p={p:g} M={M:.9g} tol={tol:g} k={k:.9g} omega={omega:.9g} slope={slope:.9g} crossings={crossings} z={z[-1]:.8g} relE={energy:.3g} sym={sym:.3g} linear_err={err:.3g}',flush=True)
    return np.array([th[-1],u[-1],slope,energy,sym,err,crossings])
profiles=[(M,1e-3,0) for M in [1,4,9,13,13.75,14,20]]
profiles += [(M,*rng.uniform(-.001,.001,2)) for M in rng.uniform(.5,25,4)]
rows=[]
for p in profiles:
    a=run(*p,2e-11);b=run(*p,2e-13); assert np.max(abs(a[:3]-b[:3]))<1e-6 and a[-1]==b[-1];rows.append(b)
for p in [.5,1.5]:
    a=run(1,.001,0,2e-11,p);b=run(1,.001,0,2e-13,p);assert np.max(abs(a[:3]-b[:3]))<1e-6 and a[-1]==b[-1];rows.append(b)
print('max fine relE, symmetry, linear err:',np.max(np.array(rows)[:,3:6],axis=0))
~~~

I146: independently checked the analytic gap and arcsine response as in M148: the on-shell condition follows the sine gap, countability in finite N follows one positive frequency per triple, tangency coefficient follows integration by parts of 4 sin²(y/2)y^(-5/2), yielding (4/3)sqrt(2pi) and thus 4/(3sqrt(pi D)). Order of limits and fixed-time weak coupling crucial. No independent replay of its numerical receipts.

RESUME HERE: manager may integrate PA148 as an independent Cartesian check and material-dependence discriminator, not a fundamental law. Next audit independently assess the manager's symmetry/energy crossover (when published), especially dependence on preparation and finite-time energy error. Avoid repeating the mass sweep. No substantial new fundamental discovery or broad decisive falsification; no routine notification.
