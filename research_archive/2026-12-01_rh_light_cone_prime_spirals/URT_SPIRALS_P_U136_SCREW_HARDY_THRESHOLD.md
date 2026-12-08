# P-U136 — logarithmic screw texture shifts the physical stability threshold
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for specified model. P1/G1 open. Retire U135 material-specific nodal branch (no arithmetic payoff). Prior ledger: U135 c97fae83985d79bf12ad2ab571324f019adad833 verified archive read; SC25 already treated variable radial inverse-square contrast, PSI20 fixed angular channels, U39 reciprocal hedgehog, C68 dimension-dependent Hardy coefficient. Search results from default-branch index (not exhaustive). New specific test is angular texture rotating with log radius, not rediscovery of the 1/4 Hardy constant or a novelty claim about screw symmetry. Root AGENTS, leading state/log/protocol/continuity and BOARD read. Latest unrelated CI summary PASS run 47974038946 on 34d9c86 predates this experiment. Full queue/ledger/history/peer retrieval incomplete; no gates, schedules, board or existing files changed.

## Physical hypothesis
A logarithmic screw texture might protect the 3D inverse-square stability threshold or select golden pitch. Test a scalar wave in a fixed spherical shell, with a prescribed static restoring coefficient (not self-generated). Let r=a R, time measured in a/c, x=log R in (0,L), unit direction n, azimuth theta. Wave equation psi_tt=Delta_R psi + [g-V(x,n)] psi/R^2, Dirichlet at R=1,exp L. Here g,A,k are dimensionless; c is local characteristic speed, not the speed in x. Energy E=1/2 integral [psi_t^2+|grad psi|^2+(V-g)|psi|^2/R^2] d^3R conserved by boundary flux cancellation. Negative energy spatial mode yields exponential wave growth; for a quantum Hamiltonian with same spatial operator it is a bound state, not temporal growth. Active negative restoring coefficient is not automatically a passive material.

Set psi=R^(-1/2) f(x,n). Integrating the cross term by parts gives spatial form Q=int [|f_x|^2+|grad_S f|^2+(1/4-g+V)|f|^2] dx dOmega. Physical norm is int exp(2x)|f|^2 dx dOmega, so the zero crossing (not the nonzero frequency spectrum) is gcrit=1/4+lambda_min(-d_x^2+L_ang^2+V). This is an exact sign correspondence on finite shells. Use V=A sin(colatitude) cos(theta-k x), A=.6. For a golden spiral defined as radius growing by phi per quarter turn, k=pi/(2 log phi)=3.2642513026364965; pitch is an imposed control, not an inferred constant.

On the infinite log cylinder rotate theta -> theta-kx. Fourier in x gives fiber energy |i q f-k partial_theta f|^2+|grad_S f|^2+V0|f|^2. Taking modulus bounds the first two terms below by k^2|partial_theta |f||^2+|grad_S |f||^2 (direct polar decomposition, extended by approximation); thus the band bottom is at q=0. Exact g_infty=1/4+lambda_min(L_ang^2+k^2 L_z^2+A n_x). Min-max makes this nondecreasing in |k|. Strict for A nonzero: ground state cannot be independent of theta (the n_x term would violate the eigen-equation), so comparison of two k values via the larger-k ground state is strict. At k finite, constant trial f has Rayleigh value zero and is not an eigenfunction for A nonzero, so lambda_min<0. No distinguished finite golden maximum or protected 1/4 threshold in this class. For finite L, extend f by zero for lower bound; trial sin(pi x/L) times the real co-rotating angular ground state gives upper bound g_infty+pi^2/L^2. The cross term in the trial vanishes by angular integration. Perturbation of constant angular state: n_x couples only to l=1, |m|=1, squared total coupling 1/3, gap 2+k^2. Hence g_infty=1/4-A^2/[3(2+k^2)]+O(A^4) (A->-A rotational symmetry). No prime/zeta inputs; no fitted coefficient.

## Numerical experiment
47 finite-shell eigenvalue calculations (44 factorial runs plus 3 refinements); 12 separate angular perturbation comparisons. NumPy/SciPy container, OPENBLAS_NUM_THREADS=1 python u136.py. First attempt failed because SciPy removed sph_harm; corrected to sph_harm_y; final run completed. Real spherical harmonics with Gauss-Legendre integration, centered second differences in x. Worst final absolute residual 1.01e-11. Controls: A=0; fixed orientation; generic k=1.5,5; golden single; two co-rotating textures with pi/2 offset and two counter-rotating textures (equal RMS A/sqrt2 in angular dipole amplitude up to finite interval edge); power chirp with same total nominal rotation; random +/-k reversals (3 seeds). All amplitudes externally specified, no nonlinear interaction. Finite shell thresholds at L=32,h=.05,lmax=4:
none .2596382662
static .2008975421
k1.5 .2313957806
gold .2501173589
k5 .2551664358
co .2548770479
counter .2548744958
power .2493711774
random17 .2413530284
random18 .2460396021
random19 .2419040562
At L=16,h=.05,lmax=4 in same order:
.2885528325,.2298121085,.2599415257,.2789605035,.2840634934,.2837558700,.2837533302,.2786206411,.2730295951,.2763311362,.2724102727.
Infinite-cylinder angular estimates (lmax4) static .1912592759, k1.5 .2218925465, gold .2405208324, k5 .2455555172, co .2452596666. Golden finite result at L32 h=.05 lmax3 .2501173589222909, h=.025 lmax4 .25013068243857495; at L64 h=.05 lmax4 .2429066437560451. Finite sign at g=.25 numerically reverses on increasing L; L64 negative sign also follows from variational trial using finite angular basis and analytic radial envelope, whereas L32 positive sign is only numerical (not certified lower bound). At A=.1 weak-amplitude relative errors for k=0,1.5,gold,5 respectively .000610284,.000126993,.000008783,.000000242. At A=.2: .00243127,.000507546,.000035131,.000000965. At A=.6: .02098793,.00452769,.000316199,.000008628. Golden pitch is a smooth intermediate point, not selected; random and chirped controls can cross .25 earlier. Co/counter thresholds differ ~2.55e-6 at L32, but not a universal equality. Finite shell radii exp(32) and exp(64) are huge ratios; no realistic material or observable growth rate demonstrated. Physical time eigenfrequencies require weighted eigenproblem, not unweighted log eigenvalues. No spectral counting claim or RH result.

Manager: angular pitch can shift the critical coupling continuously in an externally imposed inverse-square model. This is a scoped falsification of geometry-independent 1/4 protection and golden extremum, not a new fundamental law; prior C68/SC25 already reject universal threshold in other models. Do not notify user for routine negative result. Next meaningful test should derive the texture dynamically (positive conserved energy), not simply vary externally chosen pitches again. No independent CI or lab validation. Code below executed locally; no changes to shared registry because independent RH lane and prior instructions preserve Cathedral gates.

## Reproduction
Python with NumPy and SciPy supporting sph_harm_y; save below as u136.py.
~~~python
import numpy as np
from scipy.special import sph_harm_y
from scipy.sparse import diags, eye, kron, csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigvalsh
from numpy.polynomial.legendre import leggauss

def angular(lmax):
    z,w=leggauss(2*lmax+6); ph=np.arange(4*lmax+12)*2*np.pi/(4*lmax+12)
    Z,P=np.meshgrid(z,ph,indexing='ij'); th=np.arccos(Z); W=np.broadcast_to(w[:,None]*2*np.pi/len(ph),Z.shape).ravel()
    ys=[]; ll=[]; mm=[]
    for l in range(lmax+1):
        for m in range(-l,l+1):
            y=sph_harm_y(l,abs(m),th,P)
            ys.append((y.real if m>=0 else y.imag).ravel()*(np.sqrt(2) if m else 1));ll.append(l*(l+1));mm.append(m*m)
    Y=np.array(ys).T
    assert np.max(abs(Y.T@(W[:,None]*Y)-np.eye(len(ll))))<1e-12
    X=Y.T@((W*(np.sqrt(1-Z*Z)*np.cos(P)).ravel())[:,None]*Y)
    Ymat=Y.T@((W*(np.sqrt(1-Z*Z)*np.sin(P)).ravel())[:,None]*Y)
    X[abs(X)<1e-13]=0;Ymat[abs(Ymat)<1e-13]=0
    return np.array(ll),np.array(mm),csr_matrix(X),csr_matrix(Ymat)

def solve(L,h,lmax,k,kind,seed=17):
    ll,mm,X,Y=angular(lmax);n=round(L/h)-1;h=L/(n+1);t=np.arange(1,n+1)*h
    A=.6; rng=np.random.default_rng(seed)
    if kind=='none': a=b=np.zeros(n)
    elif kind=='single': a=A*np.cos(k*t);b=A*np.sin(k*t)
    elif kind=='co': a=A*(np.cos(k*t)+np.cos(k*t+np.pi/2))/2;b=A*(np.sin(k*t)+np.sin(k*t+np.pi/2))/2
    elif kind=='counter': a=A*np.cos(k*t);b=np.zeros(n)
    elif kind=='power':
        q=k*L*(t/L)**1.5;a=A*np.cos(q);b=A*np.sin(q)
    elif kind=='random':
        knots=np.linspace(0,L,round(k*L/np.pi)+2); q=np.interp(t,knots,np.r_[0,np.cumsum(rng.choice([-1,1],len(knots)-1)*k*np.diff(knots))]);a=A*np.cos(q);b=A*np.sin(q)
    else: raise ValueError(kind)
    D=diags([-np.ones(n-1),2*np.ones(n),-np.ones(n-1)],[-1,0,1])/h**2
    B=kron(D,eye(len(ll)))+kron(eye(n),diags(ll))+kron(diags(a),X)+kron(diags(b),Y)
    E,v=eigsh(B.tocsc(),k=2,sigma=-1,which='LM',tol=1e-10,v0=np.random.default_rng(123).normal(size=B.shape[0]));idx=np.argmin(E);e=E[idx];r=np.linalg.norm(B@v[:,idx]-e*v[:,idx]);assert r<1e-7
    exact=np.nan
    if kind=='none': exact=.25+(np.pi/L)**2
    if kind in ['single','co']:
        amp=A if kind=='single' else A/np.sqrt(2)
        exact=.25+eigvalsh(np.diag(ll+k*k*mm)+amp*X.toarray())[0]
        assert exact-2*h*h<.25+e<exact+(np.pi/L)**2+2*h*h
    return .25+e,exact,r

if __name__=='__main__':
    phi=(1+np.sqrt(5))/2;gold=np.pi/(2*np.log(phi))
    print('gold pitch',gold)
    for L,h,l in [(16,.1,3),(16,.05,4),(32,.1,3),(32,.05,4)]:
        for k,kind,seed in [(0,'none',17),(0,'single',17),(1.5,'single',17),(gold,'single',17),(5,'single',17),(gold,'co',17),(gold,'counter',17),(gold,'power',17),(gold,'random',17),(gold,'random',18),(gold,'random',19)]:
            e,ex,r=solve(L,h,l,k,kind,seed); print(f'{L},{h},{l},{k:.9f},{kind},{seed},{e:.10f},{ex:.10f},{r:.2e}',flush=True)
    for L,h,l in [(32,.05,3),(32,.025,4),(64,.05,4)]:
        e,ex,r=solve(L,h,l,gold,'single');print('refine',L,h,l,e,ex,r)
    ll,mm,X,Y=angular(6)
    for a in [.1,.2,.6]:
        for k in [0,1.5,gold,5]:
            shift=eigvalsh(np.diag(ll+k*k*mm)+a*X.toarray())[0]; pred=-a*a/(3*(2+k*k)); print('weak',a,k,shift,pred,abs(shift/pred-1))
~~~
