# PCE32 — autonomous elastic hopping: exact nonlinear localization and energy barrier
2026-12-03. Cone Energy lane; P1/G1 OPEN. Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 096a9973 (P-M33), CONE_ENERGY 66f5f61a, PCE31 commit 2fedb5c044c782cdac261de8b6499ce262698903 (exact patch read). Board full-text search for clique, adaptive hopping, bond relaxation, self-trapping, Peierls: AS26/27/28 already treated Peierls feedback for a filled electron band in a ring with bare hopping and fixed total extension. Reviewed AS28: projector dynamics and translation selection. This is instead a single coherent wave, independent zero-rest hopping elastic bonds, no baseline hopping, global nonlinear energy bound and all-time localization observable. PCE31 retired independently weighted clamped bipartite spectra; do not repeat. Original raw historical conversations and all separate peer notes not exhaustively recovered; no claim of literature novelty. Prior records and protected workflows unchanged. Manager owns BOARD, this is a separate lane note.

## Physical model derived without arithmetic inputs
Let a_i be classical coherent complex amplitudes, action N=sum |a_i|² in a fixed action unit. Each edge e=ij has displacement x_e, conjugate momentum p_e, positive spring constant k_e, inertia I_e and hopping coefficient g_e. Assume zero bare hopping and zero elastic rest displacement; no external pump, no prescribed modulation or relaxation. In units with action scale chosen so i adot=partial H/partial a*, time measured in action-unit / energy-unit, x in a chosen displacement unit:
H = sum_e [p_e²/(2I_e)+k_e x_e²/2-2g_e x_e Re(a_i* a_j)].
The classical Hamilton equations give i adot_i=-sum_j g_ij x_ij a_j, xdot_e=p_e/I_e, pdot_e=2g_e Re(a_i* a_j)-k_e x_e. Hermiticity gives exact conservation of N; canonical dynamics gives exact conservation of H (spring work and wave work cancel). Here g has units energy/displacement per normalized occupation, k energy/displacement², I energy*time²/displacement². Let w_e=g_e²/k_e, measured in energy per squared normalized occupation. This physical coefficient is not the instantaneous hopping. Complete the square:
H = sum_e [p_e²/(2I_e) + k_e/2 (x_e-2g_e Re(a_i* a_j)/k_e)² + 2w_e Im(a_i* a_j)²] - 2 sum_e w_e n_i n_j,
n_i=|a_i|².
Exact signed energy identity, no adiabatic approximation. At fixed N, H bounded below; adding the appropriate constant gives nonnegative excess energy. The bound also bounds mechanical variables, hence finite smooth solutions extend globally. The phase-square term penalizes relative phases not real modulo pi; a global common phase can always achieve equality for the static minimization. Does not imply relaxation under conservative evolution.

## Exact topology selection and counterexample to universal half
For uniform w, minimize over all x,p and phases at fixed occupation. The result is H_min=-w N²(1-1/omega), omega the maximum clique size of the fixed simple graph. Proof: maximize sum_edges n_i n_j on simplex. Choose a maximizer of smallest support. If two occupied sites nonadjacent, the objective is affine when transferring occupation between them at fixed sum; move all occupation to an endpoint without lowering the value, contradicting minimal support. Therefore support is a clique. On clique size k, sum=(N²-sum n_i²)/2 <= N²(1-1/k)/2; maximum achieved on a maximum clique with uniform occupation. This is the known Motzkin–Straus theorem (1965), here used in a physical square completion, not a novel graph theorem; see https://doi.org/10.1137/21M1419775 and https://arxiv.org/abs/2305.08519. Ground state need not have unique clique support; e.g. uniform star can distribute occupation among leaves. The exact chemical phase rate for equal-amplitude clique equilibrium, from i adot=mu a, is mu=-2w N(1-1/k); it is a phase rate relative to a calibrated external reference, not an excitation frequency or gauge-invariant absolute energy. Uniform graph triangles change energy coefficient from 1/2 to 2/3, larger cliques to 3/4 etc. Thus one-half in triangle-free graphs is an interaction-topology ceiling, not RH or a universal critical exponent. No log ladder generated.

## Stronger result: all-time nonlinear localization at a uniquely strongest elastic bond
For triangle-free graph with >=2 edges let e*=(u,v) have unique largest w*=w_e*, second largest w2, d=w*-w2>0. Unweighted clique bound gives sum_e n_i n_j <=N²/4. Then
sum_e w_e n_i n_j <= w2 N²/4+d n_u n_v.
The exact minimum H_min=-w* N²/2 is attained at n_u=n_v=N/2, all others zero, relative phase 0 or pi, relaxed x, zero p. Equality of above bound requires n_u n_v=N²/4, so all minimizing occupations are exactly those of the strongest edge. The two relative signs give opposite x; no claim unique phase. This statement holds on any triangle-free graph, not just bipartite. Let f=1-(n_u+n_v)/N be the outside occupation fraction and E=H-H_min. Then n_u n_v <=N²(1-f)²/4 and
E >= (d N²/2)(2f-f²).
Consequently for every time and every initial state with E<d N²/2,
f(t) <= 1-sqrt(1-2E/(d N²)).
Exact nonlinear all-time confinement at fixed finite energy excess, independent of mechanical inertias or system size; phase and kinetic energy cannot pay the leakage barrier. This is Lyapunov confinement of occupation, not asymptotic convergence, and does not imply a uniform bound as d approaches zero. In particular, autonomous elastic hopping in this regime selects one strongest material bond, not many independent universal frequencies. This does not exclude other regimes, bare hopping, elastic cross-couplings, geometric evolution, finite-temperature open systems or continuum physics. The triangle control invalidates the triangle-free energy ceiling, not energy conservation.

Physical prediction: implement coherently coupled resonators whose intersite couplings change linearly with independently moving elastic bond coordinates near zero resting coupling. Calibrate g,k and effective mass, prepare localized near-ground state on uniquely strongest g²/k edge of a triangle-free network, independently measure total action and full energy excess (including spring and mechanical kinetic energies). Measure occupation on all other sites over time under independently varied inertias; the above bound holds even without slow mechanical approximation. Tune the second strongest bond toward equality to weaken the predicted constraint. Add a triangle with equal calibrated coefficients as topology control: its prepared three-site coherent stationary state has relaxed energy -2w N²/3 rather than -w N²/2. Phase rate requires phase reference. Real implementations may have bare hopping, elastic constraints, loss, drive, nonlinear spring response or imperfect coupling; any such deviations require rederivation. Model not laboratory tested. This is a controlled structural mechanism and negative arithmetic-specific result, not a fundamental law or decisive falsification of broader hypothesis.

## Executed local certificate and failures
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce32.py, final exit 0. Four 12-site triangle-free networks: path, ring, randomized bipartite, randomized bipartite with ordinary power-law strength profile. 24 DOP853 trajectories, 401 samples each over reduced time 0..40, three inertias .25,1,4 and two perturbation magnitudes .015,.035. All final energy, norm, signed square-completion and leakage-bound assertions passed. Maximum sampled energy drift 4.19564272e-10, norm drift 4.32135439e-10, energy identity discrepancy 1.22124533e-15. Maximum observed outside fraction / exact bound .26795584489055096. Five clique controls k=2..6 checked exact stationary energies and phase rate, respectively (-.5,-1),(-2/3,-4/3),(-.75,-1.5),(-.8,-1.6),(-5/6,-5/3) for w=N=1. No independent material or zeta target inputs. Finite trajectories started near known equilibrium, not an experiment in spontaneous ground-state formation.

48 SLSQP heuristic runs (12 per topology), using feasible normalized candidate objectives, not global convergence certificates. Initial assertion requiring solver success failed at the first path nonconvergence; after removing that assumption, the first power-law nonconverged candidate violated the raw bound by 1.99e-8 due to simplex sum 1.0000000198576608. Corrected by projecting each returned nonnegative candidate onto the simplex via normalization before comparing bound. Final run reports eight positive-directional-derivative warnings (2 path,1 ring,2 random,3 power); retain these as nonconverged outcomes, no optimizer success claim for them. Feasible candidate minimum/maximum/count within 1e-8 of ground energy:
path -0.5,-.2849479722270872,5;
ring -0.5,-.27423926964291623,2;
random -0.5,-.33880922169100136,8;
power -0.5,-.4999999999937223,12.
Analytic minimization and confinement do not rely on SLSQP. No time-discretization enclosure or resolution sweep, no CI verdict, no empirical validation. Investigator chose graph, profiles, initial perturbations and tolerances for discrimination without fitting.

Final executed code:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from itertools import combinations
rng=np.random.default_rng(20261203)

def graph(kind,n=12):
    if kind=='path': edges=[(j,j+1) for j in range(n-1)]
    elif kind=='ring': edges=[(j,(j+1)%n) for j in range(n)]
    else:
        edges=[(i,j) for i in range(n//2) for j in range(n//2,n) if rng.random()<.4]
        edges+= [(i,i+n//2) for i in range(n//2)] + [(i,(i+1)%(n//2)+n//2) for i in range(n//2)]
        edges=sorted(set(edges))
    u,v=np.array(edges).T
    return u,v

def energy(a,x,p,u,v,g,I):
    return -2*np.sum(g*x*np.real(a[u].conj()*a[v]),axis=0)+.5*np.sum(x*x+p*p/I,axis=0)

def run(u,v,w,I,eps,n=12):
    m=len(w);g=np.sqrt(w);j=np.argmax(w);d=w[j]-np.partition(w,-2)[-2]
    a=np.zeros(n,complex);a[[u[j],v[j]]]=1/np.sqrt(2)
    a+=eps*(rng.normal(size=n)+1j*rng.normal(size=n))/np.sqrt(2*n);a/=np.linalg.norm(a)
    x=2*g*np.real(a[u].conj()*a[v])+eps*rng.normal(size=m)/np.sqrt(m)
    p=eps*rng.normal(size=m)/np.sqrt(m)
    def rhs(t,y):
        a=y[:n]+1j*y[n:2*n];x=y[2*n:2*n+m];p=y[2*n+m:]
        z=np.zeros(n,complex);np.add.at(z,u,g*x*a[v]);np.add.at(z,v,g*x*a[u]);z*=1j
        return np.r_[z.real,z.imag,p/I,2*g*np.real(a[u].conj()*a[v])-x]
    y=np.r_[a.real,a.imag,x,p];h0=energy(a,x,p,u,v,g,I);delta=h0+w[j]/2
    assert 0<2*delta/d<1
    bound=1-np.sqrt(1-2*delta/d)
    sol=solve_ivp(rhs,(0,40),y,method='DOP853',rtol=2e-10,atol=2e-12,t_eval=np.linspace(0,40,401))
    assert sol.success
    a=sol.y[:n]+1j*sol.y[n:2*n];x=sol.y[2*n:2*n+m];p=sol.y[2*n+m:];rho=abs(a)**2
    H=energy(a,x,p,u,v,g[:,None],I);N=np.sum(rho,axis=0)
    outside=np.sum(rho[(np.arange(n)!=u[j]) & (np.arange(n)!=v[j])],axis=0)
    re=np.real(a[u].conj()*a[v]);im=np.imag(a[u].conj()*a[v]);
    rec=.5*np.sum((x-2*g[:,None]*re)**2+p*p/I,axis=0)+2*np.sum(w[:,None]*im**2,axis=0)-2*np.sum(w[:,None]*rho[u]*rho[v],axis=0)
    err=max(abs(H-h0));ne=max(abs(N-1));iden=max(abs(H-rec));assert err<2e-8 and ne<2e-8 and iden<2e-12
    assert max(outside)<=bound+2e-8
    return delta,bound,max(outside),err,ne,iden

stats=[];opts=[]
for kind in ('path','ring','random','power'):
    u,v=graph(kind if kind!='power' else 'random')
    if kind=='power': w=(1+np.arange(len(u)))**(-.75);w=w[rng.permutation(len(w))]
    else: w=rng.uniform(.2,.75,len(u));w[rng.integers(len(w))]=1
    n=12;j=np.argmax(w)
    def obj(z): return -2*np.dot(w,z[u]*z[v])
    def jac(z):
        q=np.zeros(n);np.add.at(q,u,-2*w*z[v]);np.add.at(q,v,-2*w*z[u]);return q
    vals=[]
    for i in range(12):
        z=rng.dirichlet(np.ones(n));r=minimize(obj,z,jac=jac,bounds=[(0,1)]*n,constraints={'type':'eq','fun':lambda z:z.sum()-1,'jac':lambda z:np.ones(n)},method='SLSQP',options={'ftol':1e-12,'maxiter':300})
        z=np.maximum(r.x,0);z/=z.sum();val=obj(z);assert val>=-w[j]/2-1e-9
        if not r.success: print("optimizer warning",kind,r.message,r.fun,r.x.sum())
        vals.append(val)
    opts.append((kind,min(vals),max(vals),sum(abs(np.array(vals)+w[j]/2)<1e-8)))
    for I in (.25,1.,4.):
        for eps in (.015,.035):
            result=run(u,v,w,I,eps);stats.append(result);print(kind,I,eps,*result)
for k in (2,3,4,5,6):
    u,v=np.array(list(combinations(range(k),2))).T;a=np.ones(k)/np.sqrt(k);w=np.ones(len(u));g=np.ones(len(u));x=2*a[u]*a[v];p=np.zeros(len(u));H=energy(a,x,p,u,v,g,1)
    z=np.zeros(k);np.add.at(z,u,-x*a[v]);np.add.at(z,v,-x*a[u]);mu=-2*(1-1/k)
    assert abs(H+(1-1/k))<1e-12 and np.max(abs(z-mu*a))<1e-12
    print('clique',k,H,mu)
a=np.array(stats);print('max energy,norm,identity errors',a[:,3:].max(axis=0),'max fraction/bound',max(a[:,2]/a[:,1]));print('optimization results',opts)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact square-completion and confinement theorem. Retire near-ground strongest-bond localization as generator of autonomous arithmetic hierarchy in this model. Independent manager audit requested, particularly bound d and phase-energy signs; manager can fetch this note by name. RESUME HERE: if board assigns another concrete model, pursue it; otherwise examine competition when independently calibrated nonzero bare hopping prevents exact localization, derive rigorous finite leakage barrier with perturbation norm rather than another near-ground trajectory sweep. Do not claim a universal RH law. No discovery notification warranted. Previous research and schedules unchanged.
