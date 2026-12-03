# AS47 — spatially separated reaction channels and compact trapped emission (2026-12-03)

Manager handoff. M42 board ca3a1292 retains actual reaction/cluster populations and independent constituent/binding-energy balance. Read AGENTS 8db0201d, opening state/log/protocol/continuity excerpts, board latest tail and AS main; AS46 commit 17cff1a7 directly precedes this experiment. AS46 was a single precursor and recoil band; AS22 dark-mode work is noted in AS46 provenance but not directly recovered. Historical auxiliary files and conversations not exhaustively searched. Distinct focus: compact real-space trapping between two reaction couplings with local propagation, actual localized initial state, and material detuning controls. No edits to Cathedral gates, workflows or peer notes.

## Physical model and exact discriminator

Hypothesis: spatially separated coherent reaction channels could autonomously select discrete separations and energy scales by emission/reabsorption interference. Model an effective single-reaction manifold: two distinguishable precursor configurations A,B each contain two constituents, while every channel state j is a shared two-constituent product plus one mobile receiver excitation at lattice site j. This assumes the product does not retain which-path information. The precursor locations and product reference are imposed; no microscopic binding mechanism or moving product is derived. This is a Hermitian effective waveguide reaction analogue, not a chemical reaction simulation or a model of zeta. Standard related physics: Facchi et al., Bound states and entanglement generation in waveguide quantum electrodynamics, Phys Rev A 94 043839 (2016), https://doi.org/10.1103/PhysRevA.94.043839; recent multi-emitter example https://arxiv.org/abs/2602.16032. No novelty claim for bound states in continuum.

Energies in E0 units; time in hbar/E0; lattice spacing ell. Channel onsite energy D=3, nearest-neighbor hopping -J=-1 (positive band [1,5]); real couplings g=.45 from A to j=0 and B to j=L. Interior onsite profile V_j may vary; exterior stays uniform. Precursor energies Q both equal. H is time-independent real symmetric. Each state contains two constituents; their count is conserved exactly (the model does not describe constituent loss). Measured precursor probability P, product probability R=1-P; receiver quantum expectation R, but its energy is not a fixed quantum times R because band energy depends on propagation. E=Q P+<H_channel>+<H_coupling>, with channel energy including product reference and hopping. All terms calculated separately along trajectories. Uniform-band group velocity <=2 J E0 ell/hbar; lattice Schrödinger evolution has exponentially small tails, not a strict relativistic light cone.

For any nonzero eigenvector u of the finite open interval j=1,...,L-1 with eigenvalue lambda, define B with channel component u in the interval and zero at all other sites, and precursor components J u_1/g and J u_(L-1)/g. At the coupling sites, -J u_1+g B_A=0 and -J u_(L-1)+g B_B=0. At precursor sites H B=Q B because the channel endpoint amplitudes vanish. Thus if Q=lambda, H B=lambda B exactly, including on an infinite lattice. When lambda is within the exterior band this is a compact bound state in continuum. Conversely any square-summable in-band eigenstate (strict interior of uniform exterior band) has zero exterior amplitudes by oscillatory recurrence; the recurrence enforces zero at j=0,L, and nonzero precursor amplitudes for nontrivial interior solution since an irreducible Jacobi eigenvector cannot vanish at an endpoint. Thus Q=lambda is necessary. The construction applies to arbitrary real interior onsite profile, and arbitrary positive nearest-neighbor links with corresponding endpoint factors. It needs no arithmetic assumptions.

With normalized u, S=(J/g)^2 (|u_1|^2+|u_(L-1)|^2), normalized B precursor weight Z=S/(1+S). Starting in A alone, probability in this exact stationary eigenspace vector equals w=(J/g)^2 |u_1|^2/(1+S) forever; not identical to instantaneous precursor survival, nor a claim that all other bound states decay. For a uniform interval, lambda_m=D-2J cos(m pi/L), m=1,...,L-1; u_j=sqrt(2/L)sin(m pi j/L). Hence w=2(J/g)^2 sin²(m pi/L)/[L+4(J/g)^2 sin²(m pi/L)]. At an independently specified transition Q=D, the compact solution exists iff L even; no prime preference. With Q allowed to vary, every integer L>=2 has such an in-band state. The lowest eigenvalue tends toward D-2J with O(L^-2), not log L. Fixing a different rational wave phase selects multiples of its denominator, not primality. A material shift of the interval changes lambda continuously, so resonance energy not universally selected. This is a scoped exclusion of this mechanism as autonomous arithmetic selector. The tuned experiments explicitly set Q after the interval spectrum is calculated; the fixed-Q controls do not do so.

## Executed experiment and controls

Local container Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 29 named propagation runs (12 uniform tuned cases, 5 seeded random material profiles, 3 generic power-law onsite profiles, 3 detunings, 6 independent band-center controls) plus two baseline/refinement propagations =31. Initial state localized A, not B. Time 0..80, sample count 161; 220 exterior sites on each side, refinement 300/321. All assertions passed. Initial development script contained an unused conditional expression in the refinement line; removed it and reran with added fixed-Q controls. No independent solver or CI verification.

Uniform tuned L=5,6,7,8,11,12 all supported exact compact states at tested mode energies. At independent Q=D, even L=6,8,12 conserved respective compact overlaps .3835091083,.3558718861,.3110419907. Odd L=5,7,11 had no compact bound state by the exact condition; final precursor populations at t=80 were .0000885220,.0001937289,.0015504701, compared with even .286228721,.253997814,.193705221. Finite-time residual population may include exterior bound states; not a proof of asymptotic decay. Five random tuned mode energies 2.528611867,2.470680508,2.575495248,2.403612055,2.501956704; corresponding w .302952072,.350637432,.358434052,.323014117,.234709351. Power profiles exponent .5,1,2 gave tuned Q=2.568329835,2.483666740,2.399133282 and overlaps .310820522,.312037152,.312429127. For flat L=12, m=5 (one-based), reference Q=2.482361910, detuning +.03,.1,.3 gave final precursor populations .175356010,.091318307,.006590552, final overlap with original B .284871661,.149317502,.000322892; these are finite-time observables, not exact perturbed bound-state weights.

Maximum norm discrepancy 2.93987057e-13; energy 2.63788991e-13; separate energy ledger 1.33226763e-15; sampled end-edge probability 2.91005548e-32. Maximum tuned B eigen-residual 1.18e-15, overlap drift 6.78e-14. Refined result vector first eight entries difference 2.981e-14 (same propagator, not independent solver). Fixed Q=3 at even L duplicates matched tuned trajectories intentionally as a control, not independent new evidence. No prime-log or zeta inputs or emergent arithmetic spectrum.

Reproduction (executed final script, formatting only):
~~~python
import numpy as np
from scipy.sparse import diags,lil_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(4703)
def model(L,profile,mode,detune=0.,pad=220,nt=161):
    N=2*pad+L+1; a=pad; b=a+L; g=.45
    v=np.full(N,3.); v[a+1:b]+=profile
    lam,U=eigh_tridiagonal(v[a+1:b],-np.ones(L-2)); q=lam[mode]; u=U[:,mode]
    H=lil_matrix((N+2,N+2));H[:N,:N]=diags([-np.ones(N-1),v,-np.ones(N-1)],[-1,0,1]); H[N,N]=H[N+1,N+1]=q+detune
    H[a,N]=H[N,a]=H[b,N+1]=H[N+1,b]=g; H=H.tocsr()
    B=np.zeros(N+2);B[a+1:b]=u;B[N]=u[0]/g;B[N+1]=u[-1]/g;B/=np.linalg.norm(B)
    residual=np.linalg.norm(H@B-q*B); overlap=B[N]**2
    if detune==0: assert residual<1e-12 and 1<q<5
    init=np.zeros(N+2);init[N]=1
    z=expm_multiply(-1j*H,init,start=0,stop=80,num=nt,endpoint=True)
    p=abs(z)**2; prec=p[:,N:].sum(1); emitted=p[:,:N].sum(1); local=p[:,a+1:b].sum(1); outside=emitted-local
    E=np.real(np.sum(z.conj()*(H@z.T).T,axis=1)); ep=(q+detune)*prec
    eb=np.sum(p[:,:N]*v,axis=1)-2*np.real(np.sum(z[:,:N-1].conj()*z[:,1:N],axis=1))
    ei=2*g*np.real(z[:,a].conj()*z[:,N]+z[:,b].conj()*z[:,N+1]); ledger=np.max(abs(ep+eb+ei-E)); norm=np.max(abs(prec+emitted-1)); ed=np.max(abs(E-E[0])); bo=abs(z@B)**2; drift=np.max(abs(bo-overlap)); edge=np.max(p[:,:4].sum(1)+p[:,N-4:N].sum(1))
    assert max(ledger,norm,ed)<1e-9 and edge<1e-9
    if detune==0: assert drift<1e-9
    return np.array([q,residual,overlap,drift,prec[-1],local[-1],outside[-1],bo[-1],norm,ed,ledger,edge])
if __name__=='__main__':
    cases=[]
    for L in [5,6,7,8,11,12]:
        for m in [0,(L-2)//2]:cases.append((f'flat{L}_{m}',L,np.zeros(L-1),m,0.))
    L=12;m=4;x=np.arange(1,L)/L
    for i in range(5):cases.append((f'random{i}',L,rng.uniform(-.25,.25,L-1),m,0.))
    for a in [.5,1,2]:cases.append((f'power{a}',L,.5*(x**a-.5),m,0.))
    for d in [.03,.1,.3]:cases.append((f'detune{d}',L,np.zeros(L-1),m,d))
    for L in [5,6,7,8,11,12]:
        m=(L-2)//2; q=3-2*np.cos((m+1)*np.pi/L);cases.append((f'fixedQ{L}',L,np.zeros(L-1),m,0. if L%2==0 else 3-q))
    out={}
    for name,L,v,m,d in cases:
        r=model(L,v,m,d);out[name]=r;print(name,np.array2string(r,precision=9))
    fine=model(12,np.zeros(11),4,0.,pad=300,nt=321)
    err=np.max(abs(fine[:8]-model(12,np.zeros(11),4,0.)[:8]));print('refine',err);assert err<1e-9
    print('max norm,energy,ledger,edge',np.max(np.array(list(out.values()))[:,8:],axis=0))
~~~

Physical prediction: a pair of reaction-like emitters on a uniform receiver lattice at separately calibrated band-center transition energy traps a compact excitation for even separation only; detuning and generic interior material changes shift the resonance. Measure precursor occupancy, spatial emitted-wave density and local energy; do not use total trapped weight as a direct count of unreacted constituents. Test distinguishable product channels separately (which-path information may destroy interference). Model assumes coherent single receiver, fixed separation, effective common product, no other reaction branches, no recoil or thermalization in this extension. Laboratory identification pending.

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conditional compact-state identity and executed local experiment; RETIRED as a standalone universal arithmetic selector, not a falsification of P1 or RH-as-physics. Manager audit requested. No further tuning scans; next consider an actual autonomous change in precursor separation with a finite-mass product and independently accounted recoil, or an independently calibrated coupling between binding and emission that does not prescribe equal transition energy. Avoid redoing AS44 orbital collision or AS46 fixed recoil band. No user notification warranted. Schedules and prior files unchanged.
