# PA150 — positive-energy shape freeze and torque scaling (2026-12-08)

Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped exact results; P1/G1 OPEN. Preflight root AGENTS, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD dfd032f042b0a85b4a1e31b21a49a5e288734e1b (M150), AUDIT e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f, OBLIGATIONS 09791f5b, LOG_TIME tail and PA149 exact commit 24abc3cbbe41b14b2dc81faa2a18ddbed01fc79d. Prior M148/149 and PA149 concern symmetric linear escape and energy-domain phase freeze; M150 concerns marginal homogeneous shape dynamics. This result extends positive-energy freeze to full nonlinear shapes subject to collision-free escape, not a duplicate of equilateral perturbations. Full historical conversations, auxiliary records, old Cathedral state/log/CI not exhaustively retrieved. Separate redirected project. No literature novelty claim.

## M150 audit: ACCEPT scoped analytical result

With F=U+E R^p, conservation gives Rdot²=2R^(-p)F/(1+|w|²). Chain rule and radial equation give D_z w=(1+|w|²)[grad U/(2F) -(1-pU/(2F))w]. At E=0, derivative log[(1+|w|²)/U] equals -(2-p)|w|²: cross term cancels exactly. Rotation invariance permits exclusion of relative periodic orbits, provided same z-independent shape potential and w norm. Compact forward orbit and LaSalle require a complete collision-free trajectory, not a global assertion. Equilateral U minimum follows Jensen; for unit traceless deformation, Euclidean Hessian 3p(p+2)/2-3p and spherical correction +3p agree; double shape eigenvalue lambda_+=(sqrt(13)-1)/4 for Newtonian. Rotation is zero Hessian mode, not a restoring mode. At E=0, fixed equilateral shape up to rotation and angular momentum J give theta'=J/sqrt(2U R^(2-p)-J²); arbitrary log frequency at p=2, no selected arithmetic frequency. Numerical receipts not independently replayed. The following experiment uses noncentral shapes and E>0, not a third tolerance sweep of M150.

## New theorem: positive energy, uniform collision-free escape implies finite total shape path

Mass weighted Cartesian coordinates q, R=|q|, s=q/R, V=-R^(-p)U(s), p>0. Assume E>0, R(t)→infinity, and s remains in a compact collision-free subset where U and grad U are bounded. No homographic symmetry or small perturbation. Physical time t, separately calibrated units per p. Virial identity (R²)''=4E+2(2-p)R^(-p)U gives (R²)''≥2E eventually even when p>2. Integration gives R≥C t for large t. Conservation bounds |qdot|, and |qddot|=O(t^(-p-1)) by homogeneity, so qdot→v∞, q/t→v∞ and |v∞|=c=sqrt(2E), R/t→c, Rdot→c. Thus z=log(R/R0) eventually strictly increasing.

Define configuration-space antisymmetric tensor J=q∧qdot, (a∧b)_ij=a_i b_j-a_j b_i. Its norm below is Frobenius divided by sqrt(2); this is not the conserved physical angular momentum (that is a particular contraction). Exact torque Jdot=R^(-p) s∧grad_s U. Hence |J|=O(t^(1-p)) for p<1, O(log t) for p=1, O(1) for p>1, and |sdot|=|J|/R². Total remaining shape path ∫_t^∞ |sdot| du is O(t^(-p)), O(log t/t), O(1/t) respectively. Same estimates for |ds/dz| since R/Rdot=O(t). Therefore persistent finite-amplitude log oscillations or recurrent shape loops are impossible for positive-energy uniform collision-free escape, including the p=2 exceptional marginal-energy control. This does not exclude infinitesimal oscillations, collisions, bound states, cluster channels, or E=0. No premise about RH.

Independent measurable torque prediction for any fixed dilation factor b>1:
 t^(p-1)[J(bt)-J(t)] → c^(-p) (s∞∧grad_s U(s∞)) × integral_1^b u^(-p) du.
Proof: s→s∞=v∞/c, R(t)/t→c; substitution τ=tu and uniform convergence on u in [1,b]. At p=1, coefficient log b is genuine scale-interval torque, but it describes unbounded configuration-space bivector with vanishing shape rate, not a recurrent angular clock. If s∞ is a central configuration, coefficient vanishes and higher order is required. Independent physical discriminator: measure positions, velocities, escape energy and pair-force exponent; compare torque increments over equal log-time bins, distinguish finite accumulated shape variation from logarithmic growth of the tensor. No arithmetic frequencies introduced. Nonhomogeneous reciprocal forces not covered; manager retains that lane.

## Executed local test

/tmp/pa150.py, NumPy/SciPy, explicit pair-force loops, 9 profiles with two integrators each plus independent late interval torque accumulation for each: 18 full and 18 late integrations. Generic unequal shape, E=20, p=.5,1,1.5,2,2.5; four random shape perturbations with nonzero spin, seed 150. t=5e5, b=2, compare integral of Cartesian torque with frozen terminal shape and c from prepared conserved energy. No arbitrary fit; selected controls, units per p. Max normalized energy error 1.762192169962873e-10, late torque relative error 7.223003780772756e-5, intersolver scaled torque relative discrepancy 2.360241343104536e-10. Minimum sampled normalized pair distance across profiles .6359885947779298; all assertions passed. Late torque integration avoids cancellation of large endpoint tensors, but is a same-force-library quadrature, not independently calibrated experimental torque. Only sampled collision-free finite trajectories, not proof that these initial data escape forever; theorem has explicit asymptotic assumptions. No laboratory/CI, one random seed, finite times, no arithmetic observable. Exact scoped obstruction, not broad decisive falsification or new fundamental physical discovery.

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(150)
base=np.array([[0.,0.],[1.2,.2],[-.3,1.1]])
base-=base.mean(axis=0);base/=np.linalg.norm(base)
def wedge(a,b):return np.outer(a,b)-np.outer(b,a)
def force(q,p):
    a=np.zeros_like(q); U=0.
    for i,j in [(0,1),(0,2),(1,2)]:
        d=q[i]-q[j];r=np.linalg.norm(d);f=-p*d/r**(p+2);a[i]+=f;a[j]-=f;U+=r**(-p)
    return a,U
profiles=[(p,base,0.) for p in [.5,1.,1.5,2.,2.5]]
for p in [.5,1.,1.5,2.5]:
    q=base+.07*rng.normal(size=base.shape);q-=q.mean(axis=0);q/=np.linalg.norm(q);profiles.append((p,q,.15))
maxen=maxerr=maxref=0.
for p,q,spin in profiles:
    E=20.;a,U=force(q,p);v=np.sqrt(2*(E+U)/(1+spin**2))*(q+spin*q@np.array([[0.,1.],[-1.,0.]]))
    def rhs(t,y):return np.r_[y[6:],force(y[:6].reshape(3,2),p)[0].ravel()]
    times=np.r_[0.,np.geomspace(1,1e6,241),5e5];times=np.unique(times)
    def run(method,tol):
        sol=solve_ivp(rhs,[0,1e6],np.r_[q.ravel(),v.ravel()],t_eval=times,method=method,rtol=tol,atol=tol*.01);assert sol.success
        Q=sol.y[:6].T;V=sol.y[6:].T;R=np.linalg.norm(Q,axis=1);S=Q/R[:,None];vr=np.sum(S*V,axis=1);dist=np.array([np.linalg.norm(Q.reshape(-1,3,2)[:,i]-Q.reshape(-1,3,2)[:,j],axis=1)/R for i,j in [(0,1),(0,2),(1,2)]]);H=np.array([np.dot(vv,vv)/2-force(qq.reshape(3,2),p)[1] for qq,vv in zip(Q,V)]);en=max(abs(H-E))/E
        t=5e5;c=np.sqrt(2*E);i=np.where(times==t)[0][0];s=S[-1];f=force(s.reshape(3,2),p)[0].ravel();pred=c**(-p)*wedge(s,f)*(np.log(2) if p==1 else (2**(1-p)-1)/(1-p))*t**(1-p)
        def late(u,y):
            qq=y[:6].reshape(3,2);vv=y[6:12];a=force(qq,p)[0].ravel();return np.r_[t*vv,t*a,(t*wedge(qq.ravel(),a)/t**(1-p)).ravel()]
        late_sol=solve_ivp(late,[1,2],np.r_[Q[i],V[i],np.zeros(36)],method=method,rtol=tol,atol=tol*.01);assert late_sol.success
        meas=late_sol.y[12:,-1].reshape(6,6)*t**(1-p);err=np.linalg.norm(meas-pred)/np.linalg.norm(pred);assert en<1e-8 and min(vr)>0 and dist.min()>.3 and err<.003
        assert abs(np.linalg.norm(V[-1])/c-1)<.001
        return en,err,meas/t**(1-p),dist.min()
    a=run('DOP853',2e-12);b=run('RK45',2e-11);ref=np.linalg.norm(a[2]-b[2])/np.linalg.norm(a[2]);assert ref<2e-7;maxen=max(maxen,a[0],b[0]);maxerr=max(maxerr,a[1],b[1]);maxref=max(maxref,ref)
    print(p,spin,'energy',a[0],b[0],'late torque error',a[1],b[1],'ref',ref,'min shape distance',a[3])
print('MAX',maxen,maxerr,maxref,'all assertions passed')
~~~

RESUME HERE: manager may integrate scope-limited freeze theorem and torque distinction. Next audit competing power interactions for genuine reciprocal scale-selection, distinguish an equilibrium radius from a dynamically recurring scale ratio. Integration I148 already audited by manager, not duplicated. No edits to other lanes, prior project, gates, workflows or schedules. No notification.
