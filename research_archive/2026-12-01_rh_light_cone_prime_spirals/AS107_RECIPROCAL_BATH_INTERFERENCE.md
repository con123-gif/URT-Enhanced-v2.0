# AS107 — reciprocal microscopic bath and collision-path interference (2026-12-06)

Manager handoff, Arithmetic Spectrum lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite model and short-time identities only. P1/G1 OPEN. Continuity: AS105 closed collision obstruction; AS106 directional phase-blind Markov pump and reciprocal leakage, commit 448ad137a65476d3ac49dac0d1103dcf19c30cd7, read actual file. Board latest M103 (blob 4aeb9bfb1b2ece50db51d0ad11947ccb196347ba) assigns microscopic transition amplitudes at fixed species. Read AGENTS.md, opening research state/log/protocol/continuity, board opening and latest tail, CI summary 6c8d866 PASS (not a certificate for AS107). Full auxiliary archive and registry not checked. Independent user-directed research lane, no edits to other lanes/board/gates/workflows. One new additive note, no separate pre-run GitHub checkpoint (short local execution; source saved locally first).

## Hypothesis and prediction

AS106 used distinguishable local directional jumps. Test whether a closed autonomous environment with reciprocal microscopic coupling can reproduce selection, and whether the environment's ability to distinguish local collision paths changes the answer.

Same even N ring of two bosons, random real nearest-neighbor hopping h_ij, uniform doublon energy U, P=sum_i (-1)^i |ii>/sqrt(N), H_s P=U P. Use dimensionless J0 energy, hbar/J0 time. Environment basis |0> plus 2N single-excitation states |e,+>, |e,->, with positive onsite energies and nearest-neighbor hopping 0.2 J0 on excitation ring. Vacuum energy zero. This is a truncated bath (one hard shared excitation maximum), not a derived bosonic continuum, not an irreversible or thermal bath. Autonomous real symmetric Hamiltonian A=H_s tensor I+I tensor H_b+V. For each oriented adjacent bond e=(i,j), define C_e,s=(|ii>+s|jj>)<ij|+h.c. for s=+1 or -1. V=g sum_e,s sqrt((1+s c)/2) C_e,s tensor (|e,s><0|+h.c.), c in [-1,1]. Local relative signs and c are investigator-selected physical couplings; c is not a measured universal value. No global P projector, arithmetic input, preferred temporal frequency or externally switched control in the Hamiltonian. Both emission and absorption use the same Hermitian coupling; total energy and particle count conserved, subsystem energy need not be conserved.

For c=1, C_e,+ P=0 for each e, since (-1)^i+(-1)^j=0 on the even ring, so [A,Q]=0 where Q=|P><P| tensor I_b. This exactly forbids population transfer into or out of P for arbitrary bath states, bath Hamiltonians and all times in this model. For c<1, C_e,- P=2(-1)^i|ij>/sqrt(N). For initially adjacent separated pair and bath vacuum, Q psi0=0, and the small-time target occupation equals ||Q A psi0||^2 t^2+O(t^4) = 2g^2(1-c)t^2/N+O(t^4) in units hbar=1. For P with bath vacuum, leakage = ||(I-Q) A psi0||^2 t^2+O(t^4)=2g^2(1-c)t^2+O(t^4). Even powers follow from real A, Q and initial vectors. Bath mode orthogonality is essential when summing squared amplitudes. Physical units restore t^2/hbar^2 with g in energy units. Hence changing a common local bath into independent symmetric/differential channels increases capture and leakage together at short times; exact ratio of initial curvature coefficients is N, not a universal relaxation-rate ratio. Test by independently calibrated local transition couplings and measuring target population before appreciable coherent evolution. This derives a physically testable which-path interference discriminator, not an arithmetic result.

For U>0, bare subsystem lower bound E_min+(U-E_min) Q and positive H_b imply E_total >= E_min+(U-E_min)p-||V||. For initial adjacent separated pair and vacuum, E_total=0, so p(t)<=min(1,(-E_min+||V||)/(U-E_min)). No assumption about Markov detailed balance. This bound is loose, not a prediction of equilibration.

## Local executed certificate

62 real Hamiltonian diagonalizations, 186 initial-state evolutions (three per case); N=4,6, uniform, quadratic power-law and random bath energies; U=-2,2,8; c=-1,0,+1; seed 107; six additional seed 108 random/c=0 cases; two g=0 controls. Primary g=.3. Observation t=0..150 sampled every .5, short-time sample at 1e-4. Report late-window sample mean t=75..150 inclusive, not stationary population. Uniform bath is uniform onsite only, same random system bonds in matched primary controls. No prime/zeta spectrum included, so no arithmetic spectral inference. All final assertions executed successfully locally (NumPy/SciPy). Initial short-time computation (1-p)/t² lost precision through cancellation and failed a 2e-6 numerical tolerance; replaced by direct orthogonal-complement norm, identical observable analytically, same tolerance; final maximum absolute short-curvature discrepancy 1.5840643186049164e-8. Maximum absolute total energy error 1.396660564978447e-13 J0, norm error 7.471800955727304e-14. These are floating-point checks within one solver, not an independent numerical method. Selected complete group aggregates (including seed108; excludes g=0):

|U|c|cases|late mean range, vacuum capture|max sampled vacuum capture|max late mean, initially excited bath|min sampled survival, P vacuum|
|---|---|---|---|---|---|---|
|-2|-1|6|.03179030–.13620217|.26015033|.00736810|.00133197|
|-2|0|8|.02164734–.07327639|.15974322|.00751355|.00229218|
|-2|1|6|1.12e-30–5.50e-30|9.84e-30|2.72e-30|~1|
|2|-1|6|.01884694–.07454972|.14267823|.01188746|.00167496|
|2|0|8|.01801820–.09411049|.11216536|.01780219|.00081200|
|2|1|6|2.11e-30–2.11e-29|2.39e-29|1.20e-29|~1|
|8|-1|6|.00448882–.02560415|.04706509|.00077788|.96182216|
|8|0|8|.00204003–.02150084|.04091937|.00379754|.98089747|
|8|1|6|1.94e-30–2.33e-28|3.54e-28|8.82e-29|~1|

All g=0 controls retain initial target population. Minimum positive-U energy bound .3234363905. Initial excited bath state is a particular |e,+> localized excitation, not a matched thermal ensemble; its low capture must not be generalized to all excited bath states. Coherent dark state at c=1 is inaccessible, not attractor. Larger capture at c=-1 does not always increase late mean (e.g. U=2 random N=4). High detuning U=8 suppresses both measured transfer directions in finite window. Not a direct numerical replication of AS106's Markov rates, because bath is finite, has coherent path interference, capacity one, finite bandwidth and no external pumping. No universal irreversibility, independent CI/lab, thermodynamic limit, frequency-resolved emission or new fundamental discovery. Shared note is manager handoff; manager independent significance audit outstanding.

## Replay (executed final code)

Save as as107.py; run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as107.py. JSON yields per-case measurements at full precision.

~~~python
import numpy as np
from scipy.linalg import eigh
from itertools import combinations_with_replacement
import json

def run(n,profile,U,c,seed=107,g=.3):
    rng=np.random.default_rng(seed)
    pairs=list(combinations_with_replacement(range(n),2)); d=len(pairs); idx={p:i for i,p in enumerate(pairs)}
    edges=[(i,(i+1)%n) for i in range(n)]
    h=np.zeros((n,n))
    for i,j in edges: h[i,j]=h[j,i]=rng.uniform(.65,1.35)
    H=np.zeros((d,d)); P=np.zeros(d)
    for a,(i,j) in enumerate(pairs):
        occ=np.bincount([i,j],minlength=n); H[a,a]=U*(i==j)
        if i==j:P[a]=(-1)**i/np.sqrt(n)
        for s in np.flatnonzero(occ):
            for t in np.flatnonzero(h[:,s]):
                b=occ.copy();b[s]-=1;b[t]+=1
                H[idx[tuple(np.repeat(np.arange(n),b))],a]+=h[t,s]*np.sqrt(occ[s]*(occ[t]+1))
    m=2*n+1; B=np.zeros((m,m)); k=np.arange(1,m)
    B[k,k]={'uniform':np.full(2*n,1.4),'power':.7+1.4*(k/(2*n))**2,'random':rng.uniform(.7,2.1,2*n)}[profile]
    for i in range(1,m):
        j=1+i%(m-1);B[i,j]=B[j,i]=.2
    assert np.linalg.eigvalsh(B[1:,1:]).min()>0
    H0=np.kron(np.eye(m),H)+np.kron(B,np.eye(d)); V=np.zeros_like(H0)
    for e,(i,j) in enumerate(edges):
        a=idx[tuple(sorted((i,j)))]; b=idx[(i,i)]; f=idx[(j,j)]
        for r,sign in enumerate([1,-1]):
            C=np.zeros_like(H); C[b,a]=C[a,b]=1;C[f,a]=C[a,f]=sign
            v=g*np.sqrt((1+sign*c)/2)*C; z=1+2*e+r
            V[:d,z*d:(z+1)*d]=v;V[z*d:(z+1)*d,:d]=v
    A=H0+V; Q=np.kron(np.eye(m),P[:,None]);
    assert np.linalg.norm(H@P-U*P)<1e-12
    assert np.max(abs(A-A.T))<1e-12
    # initial adjacent separated pair; protected pair; adjacent pair plus bath excitation
    X=np.zeros((m*d,3));X[idx[(0,1)],0]=1;X[:d,1]=P;X[d+idx[(0,1)],2]=1
    rates=[np.linalg.norm(Q.T@A@X[:,0])**2,np.linalg.norm(A@X[:,1]-Q@(Q.T@A@X[:,1]))**2]
    predicted=[2*g*g*(1-c)/n,2*g*g*(1-c)]
    assert np.max(abs(np.array(rates)-predicted))<1e-12
    w,S=eigh(A); coeff=S.T@X; qS=Q.T@S
    t=np.linspace(0,150,301); times=np.r_[1e-4,t]
    amp=np.exp(-1j*times[:,None]*w[None,:])[:,:,None]*coeff[None,:,:]
    pp=np.sum(abs(np.einsum('ij,tjk->tik',qS,amp,optimize=True))**2,axis=1)
    y=S@amp[0,:,1]; short=np.array([pp[0,0],np.linalg.norm(y-Q@(Q.T@y))**2])/times[0]**2
    assert np.max(abs(short-predicted))<2e-6, (n,profile,U,c,short,predicted)
    # independent energy/norm check in physical basis, sampled
    psi=np.einsum('ij,tjk->tik',S,amp[1::30],optimize=True)
    E=np.einsum('tik,ij,tjk->tk',psi.conj(),A,psi,optimize=True).real
    E0=np.einsum('ik,ij,jk->k',X,A,X)
    err=float(np.max(abs(E-E0))); norm=float(np.max(abs(np.sum(abs(psi)**2,axis=1)-1)))
    assert err<1e-10 and norm<1e-10
    if c==1 or g==0:assert np.max(abs(pp-np.array([0,1,0])))<1e-10
    # energy conservation upper bound for vacuum capture for U>0
    bound=None
    if U>0:
        emin=np.linalg.eigvalsh(H)[0]; vn=np.linalg.norm(V,ord=2)
        bound=min(1.,(-emin+vn)/(U-emin)); assert pp[:,0].max()<=bound+1e-10
    return dict(n=n,profile=profile,U=U,c=c,seed=seed,g=g,rate=rates,short=short.tolist(),max_capture=float(pp[1:,0].max()),mean_capture=float(pp[151:,0].mean()),mean_excited=float(pp[151:,2].mean()),min_survival=float(pp[1:,1].min()),energy_error=err,norm_error=norm,energy_bound=bound)

if __name__=='__main__':
    rows=[run(n,p,U,c) for n in (4,6) for p in ('uniform','power','random') for U in (-2.,2.,8.) for c in (-1.,0.,1.)]
    rows += [run(n,'random',U,0,seed=108) for n in (4,6) for U in (-2.,2.,8.)]
    rows += [run(n,'uniform',2.,0,g=0) for n in (4,6)]
    print(json.dumps(rows,indent=2))
~~~

RESUME HERE: reciprocal local common-mode bath makes P exactly inaccessible; differential coupling increases both short-time capture and loss. Retire repeated protected-state preparation sweeps. Next arithmetic-spectrum lane: independently calibrated local transition spectral density with an actual propagating bath (replace capacity-one common vacuum by spatially resolved wave/continuum; derive frequency-resolved emission and reverse absorption from the same coupling), and test whether fixed species and geometry yield intrinsic logarithmic frequency differences or only ordinary dispersion and density-of-states effects. Use random/power-law controls and no arithmetic input; only compare with arithmetic afterward. No schedule or physical gate change. No user notification.
