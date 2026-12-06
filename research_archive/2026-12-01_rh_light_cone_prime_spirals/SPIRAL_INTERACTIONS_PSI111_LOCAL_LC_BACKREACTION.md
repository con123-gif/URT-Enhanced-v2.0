# PSI111 — local inductive network with autonomous variable capacitances
2026-12-06. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact static and asymptotic statements; P1/G1 OPEN. No fundamental discovery notification.

Preflight: AGENTS a45bff80, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd opening sections read. Native CI summary 3585831b PASS 22:10Z for 1f004b1, not this study. BOARD 0379e471 through M123, SPIRAL_INTERACTIONS 63cdcb79 and SCATTERING 9a87e999 tails read. PSI110 actual diff 708d34a3 read: its constant all-to-all hopping permits a flat critical simplex, unique uniform above threshold, instability below. Personal-context retrieval recovered P-U14/15/16/17 (fixed actions or competing prepared modes), PCE47 (exchangeable actions), PS49/50 (continuum moving-boundary), AS88/89 (moving mirror log-time), P-G69 (prepared integer modes), M119–124. Full transcripts, all certificates and all historical ledgers not recovered. New premise: physical local inductors, geometry-dependent capacitance and exact real canonical charge dynamics, rather than constant rotating-wave hopping. Manager M123 has a distinct many-channel escape assignment; this is last PSI110 follow-up before returning to it. No other files/gates/workflows/schedules edited.

## Independently specified circuit and dimensional reduction
Ideal identical node inductors L0 to ground, fixed passive edge inductors Le, sliding overlapping capacitor plates with C_i=C0*x_i, fixed sum x_i=N and equal mechanical inertia. The linear overlap approximation neglects fringing; the plate-charge force follows from Q²/(2C), see https://phys.libretexts.org/Bookshelves/Electricity_and_Magnetism/Electromagnetics_and_Applications_%28Staelin%29/06%3A_Actuators_and_sensors_motors_and_generators/6.02%3A_Electrostatic_actuators_and_motors (background, not a source for this network theorem). Choose time unit sqrt(L0*C0), flux unit Phi0, charge unit C0*Phi0/sqrt(L0*C0), energy unit Phi0²/L0, overlap length unit ell0. Dimensionless mechanical mass M=m*ell0²/(C0*Phi0²). Node flux q, charge p, overlap x, velocity v, K=I+weighted graph Laplacian with edge weight L0/Le. Connected graph, positive weights. For a chain K=I+g D^T D. Full Hamiltonian H=(sum p_i²/x_i + q^T K q + M||v||²)/2, constrained sum x=N. Exact model equations q'=p/x, p'=-Kq, x'=v, Mv'=F-mean(F), F_i=(p_i/x_i)²/2. H'=0 by direct cancellation, sum x=N. No assumed optical action conservation, no drive, no zeta input. Local normalized frozen spectral coupling K_ij/sqrt(x_i*x_j) follows from physical energy, not a chosen hopping law. Wave action only an adiabatic interpretation, not used for numerical integration.

## Exact obstruction to geometry selection by lowest mode
Frozen generalized eigenproblem K y=lambda diag(x)y. Lowest eigenvector is strictly positive up to sign (irreducible symmetric Z-matrix after congruence; shift and Perron). Test y=1 in Rayleigh quotient: lambda0(x)<=1 because K1=1 and sum x=N. Equality requires 1 itself be a lowest eigenvector, hence x=1. Thus every nonuniform geometry has strictly lower frozen fundamental frequency than the uniform geometry, for ANY finite positive connected inductive couplings. No PSI110 flat simplex survives this passive coupling realization. A fixed-shape nonzero single ground-mode oscillation q=A y cos(omega t) gives projected force proportional to y_i²-mean(y²); positivity requires y constant for zero force at every t (even mean force). Eigenproblem then requires x uniform. In particular no asymmetric force-free single-ground-mode relative equilibrium, golden or otherwise. This does not exclude multimode equilibria or mechanical elastic potentials.

Exact curvature: choose tangent d (sum d=0), x=1+epsilon*d, K orthonormal eigenpairs e_j,b_j with e_0=1/sqrt(N), b_0=1. Differentiate generalized eigenproblem: lambda'=0, (K-I)y'=diag(d)e_0, tangent components y'_j=(e_j dot d)/(sqrt(N)(b_j-1)). Then lambda''=-2/N sum_{j>0}(e_j dot d)²/(b_j-1); omega''=lambda''/2. Strictly negative. No equilibrium flattening at any finite g. This is a static eigenvalue result, not by itself a dynamic instability proof.

## Nonadiabatic instability for sufficiently massive overlaps
Uniform x=1, q_i=cos(t), p_i=-sin(t) is exact periodic orbit. Perturb in one normalized tangent graph mode of eigenvalue b>1. Write u=delta q, z=delta p, d=delta x, p0=-sin t. Exact linearized system u'=z-p0*d, z'=-b*u, d''=(p0*z-p0²*d)/M. Let epsilon=M^(-1/2), d'=epsilon*r, r'=epsilon*(p0*z-p0²*d). At epsilon=0 d,r are frozen. The unique periodic optical response for sqrt(b) not integer is z=b*p0*d/(b-1), from z''+b*z=b*p0*d. In scaled variables, the period-2pi monodromy at epsilon=0 has a semisimple eigenvalue 1 of multiplicity two (invariant periodic-response subspace), separated from exp(±2pi i sqrt(b)). First-order projected perturbation on (d,r) is the integral of the slow equations evaluated on those zeroth-order periodic solutions; optical corrections affect r' only at next order. This gives 2pi*[[0,1],[1/(2(b-1)),0]], since mean p0²=1/2. By finite-dimensional analytic perturbation and simple eigenvalues of this first-order block, Floquet multipliers split as 1 ± 2pi epsilon/sqrt(2(b-1)) + O(epsilon²), for fixed nonresonant b. Hence growth exponent mu=1/sqrt(2M(b-1))+O(1/M), positive for sufficiently large M. This is not uniform near optical resonances or b=1, and not a claim for arbitrary M. The signed pressure feedback is real, reciprocal and conservative; the source is the prepared in-phase periodic electrical energy. For arbitrary flux amplitude A in a fixed scaling, leading physical growth rate is proportional to |A|, with time unit above. Thus no universal logarithmic frequencies or RH exponent.

Physical prediction: measure overlap capacitor C(x), fixed edge inductances, individual node frequencies and mechanical mass separately. Excite in-phase electrical oscillation, perturb an overlap graph eigenmode, record exponential growth and electrical-to-mechanical energy exchange; then increase inertia or vary edge inductance. Predicted rate depends continuously on the measured graph eigenvalue and inertia. Golden, square-root power and random initial shapes are not force-free ground-mode preparations. Mechanical stiffness, losses, parasitic inductances/capacitances and fringing can change conclusions. No laboratory test.

## Executed certificate (container Python NumPy/SciPy, exit 0)
384 nonuniform shapes (including golden, square-root power and seeded random) tested for strict spectral inequality, nonzero pressure and finite-difference force; max force derivative discrepancy 1.22801e-9. 120 Hessian comparisons, max relative error 3.44198e-6. 40 Floquet integrations across 10 b values and four inertias; all positive, maximum relative error to leading law at M=100,400,1600,6400 respectively .23068136,.09495482,.02950968,.00790434. All monodromy determinants within 1e-10 of unity. 12 nonlinear trajectories, maximum relative energy drift 5.25135e-14; sum x constraint within 1e-10. Three near-uniform perturbations: predicted/measured rates .0309003/.0304955, .0431183/.0429471, .0612840/.0613081. Seven of nine nonuniform trajectories reached the arbitrary cutoff min(x)=.12 by t=80; the other two ended at .24012 and .31525. This is not a collapse theorem, permanent escape result or statistical arithmetic test. Rates fitted only for diagnostics. Model choices, cutoff, amplitudes, mass, seed and tolerances investigator-selected; no independent error enclosure or laboratory validation. No new native CI registration.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
rng=np.random.default_rng(111)
phi=(1+np.sqrt(5))/2
def Kmat(n,g):
    D=np.diff(np.eye(n),axis=0)
    return np.eye(n)+g*D.T@D
def freq(K,x):
    return np.sqrt(eigh(K,np.diag(x),eigvals_only=True)[0])
max_hess=0.; max_force=0.; count=0; shape_checks=0
for n in [2,3,5,8]:
    for g in [.15,.65,1.7]:
        K=Kmat(n,g); b,U=eigh(K)
        for x in [phi**np.arange(n),(1+np.arange(n))**.5,*[rng.uniform(.4,2,n) for _ in range(30)]]:
            x=x*n/x.sum(); w2,Y=eigh(K,np.diag(x)); w=np.sqrt(w2[0]); y=Y[:,0]
            assert w<1 and np.ptp(y*y)>1e-9
            d=rng.normal(size=n);d-=d.mean();d/=np.linalg.norm(d)
            eps=1e-5
            fd=(freq(K,x+eps*d)-freq(K,x-eps*d))/(2*eps)
            f=-w/2*np.dot(y*y,d)
            max_force=max(max_force,abs(fd-f));assert abs(fd-f)<2e-8
            shape_checks+=1
        for j in range(10):
            d=rng.normal(size=n);d-=d.mean();d/=np.linalg.norm(d)
            pred=-np.sum((U[:,1:].T@d)**2/(b[1:]-1))/n
            e=2e-4
            fd=(freq(K,1+e*d)+freq(K,1-e*d)-2)/e**2
            err=abs(fd/pred-1);max_hess=max(max_hess,err);assert err<.001
            count+=1
print('shape checks',shape_checks,'force max absolute error',max_force,'Hessian checks',count,'max relative error',max_hess)
def floq(b,M):
    def f(t,z):
        p0=-np.sin(t)
        F=np.array([[0,1,-p0,0],[-b,0,0,0],[0,0,0,1],[0,p0/M,-p0*p0/M,0]])
        return (F@z.reshape(4,4)).ravel()
    a=solve_ivp(f,[0,2*np.pi],np.eye(4).ravel(),method='DOP853',rtol=2e-12,atol=2e-14,max_step=.08)
    assert a.success
    P=a.y[:,-1].reshape(4,4); assert abs(np.linalg.det(P)-1)<1e-10
    return np.log(max(abs(np.linalg.eigvals(P))))/(2*np.pi)
bs=[1.3,1.9,2.7,5.2,1+phi,1+2**.5,*rng.uniform(1.4,3.5,4)]
errors=[]
for b in bs:
    row=[]
    for M in [100,400,1600,6400]:
        mu=floq(b,M);expected=1/np.sqrt(2*M*(b-1));row.append(mu/expected-1);assert mu>0
    assert abs(row[-1])<.015;errors.append(row)
print('Floquet cases',len(bs)*4,'max relative error per mass',np.max(np.abs(errors),axis=0))
maxdr=0.; results=[]
for n in [2,3,5]:
    K=Kmat(n,.65);b,U=eigh(K);M=400.
    for kind in ['golden','power','random','uniform-mode']:
        if kind=='golden':x=phi**np.arange(n)
        elif kind=='power':x=(1+np.arange(n))**.5
        elif kind=='random':x=rng.uniform(.7,1.3,n)
        else:x=1+1e-4*U[:,1]
        x=x*n/x.sum();w2,Y=eigh(K,np.diag(x));q=Y[:,0]*np.sqrt(n);p=np.zeros(n);v=np.zeros(n)
        def f(t,z):
            q,p,x,v=z.reshape(4,n);F=.5*(p/x)**2
            return np.r_[p/x,-K@q,v,(F-F.mean())/M]
        def stop(t,z):return np.min(z[2*n:3*n])-.12
        stop.terminal=True;stop.direction=-1
        T=160 if kind=='uniform-mode' else 80
        sol=solve_ivp(f,[0,T],np.r_[q,p,x,v],method='DOP853',rtol=2e-11,atol=2e-13,max_step=.12,events=stop)
        assert sol.success
        q,p,xx,v=sol.y.reshape(4,n,-1)
        H=.5*(np.sum(p*p/xx+M*v*v,axis=0)+np.einsum('it,ij,jt->t',q,K,q));dr=max(abs(H/H[0]-1));maxdr=max(maxdr,dr);assert dr<1e-8 and max(abs(xx.sum(axis=0)-n))<1e-10
        if kind=='uniform-mode':
            mu=floq(b[1],M);amp=abs(U[:,1]@(xx-1));sel=(sol.t>40)&(amp<.02);assert sum(sel)>50
            fit=np.polyfit(sol.t[sel],np.log(amp[sel]),1)[0];assert abs(fit/mu-1)<.08
        else:mu=fit=np.nan
        results.append((n,kind,sol.t[-1],np.min(xx[:,-1]),np.ptp(xx[:,-1]),mu,fit))
print('nonlinear trajectories',len(results),'max relative energy drift',maxdr)
for r in results: print(r)
~~~

Manager handoff: exact physical local coupling breaks PSI110 degeneracy in the opposite direction from hoped-for discrete selection; ground frequency is maximized at uniform shape and no nonuniform fixed-shape single-ground-mode periodic solution exists. Nonadiabatic Floquet expansion connects that tendency to an actual temporal instability for heavy overlaps. The threshold and rate are material/preparation dependent; no arithmetic generator, no RH inference, no novelty claim beyond scoped model calculation. Independent audit requested. Retire this single-ground-mode branch for arithmetic generation rather than another parameter sweep. RESUME HERE: return to M123 many-channel escape, using an independently specified autonomous open network with multiple saddle rates and flux-conditioned residence distribution, not a static shape spectrum. Check for actual temporal lines without prescribing arithmetic. Preserve schedules and old records.
