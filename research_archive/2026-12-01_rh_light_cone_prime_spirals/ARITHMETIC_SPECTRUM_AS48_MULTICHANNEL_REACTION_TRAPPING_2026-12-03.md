# AS48 — two product channels, parity and multichannel trapping (2026-12-03)

Manager handoff: M43 BOARD.md (blob 2ab28b6e, commit d0ba6c3d) assigns actual reaction populations and binding ledger, not winding. AS47 commit 8af7df6 read in full. Root AGENTS, continuity, protocol and opening state/log excerpts read. AS46 prior recoil band and AS47 fixed single channel are antecedents; AS48 changes the shared-product assumption to two orthogonal internal product states with different transition thresholds and relative coupling signs. Historical auxiliary records and conversations not exhaustively recovered. M43 reports separate Cathedral CI failure; this RH-specific task makes no changes to Cathedral gates, workflows, or queue. No new CI verification. Related established physics: Sánchez-Burillo, González-Tudela and Gonzalez-Ballestero, Theory of waveguide QED with moving emitters, Phys Rev A 102 013726 (2020), https://doi.org/10.1103/PhysRevA.102.013726 (abstract checked). Our two-channel model is a simplified internal-product analogue, not a derivation of actual motional recoil.

## Physical hypothesis and exact scoped discriminator

Can independent reaction channels with distinct energy costs and local wave propagation select arithmetic separations more robustly than AS47? Use two precursor states A,B at integer lattice separation L>=2; each contains two constituents. Product channel c=0,1 has the same conserved constituent number but mutually orthogonal internal product states, each accompanied by a single mobile receiver excitation. Channel energy includes product reference and receiver dispersion. No external time-dependent drives. Dimensionless energy E0, time hbar/E0, position lattice spacing ell. Each infinite channel has uniform onsite D0=3, D1=3+delta, hopping -J=-1; optional interior onsite profiles. Both precursor energies Q=3. Couplings A->site 0 and B->site L: g_A=(g cos(theta),g sin(theta)), g_B=(g cos(theta),sigma g sin(theta)), g=.45, sigma=+/-1. The signs model opposite or equal internal transition parity, not fitted arithmetic. Both channels open at Q for |delta|<2. The fixed separation, gap, sign and amplitudes are investigator-selected, not derived material constants. No zeta or prime frequencies supplied. The state evolves under a Hermitian time-independent Hamiltonian. Norm and total energy conserved; total constituent number is 2 in all basis states. Receiver occupation equals product probability; energy balance is Q P_prec + channel onsite/hopping + coupling energy, rather than assuming equal binding quanta.

For nonzero couplings in both channels and eigenenergy E strictly within both exterior bands, square summability forces each exterior wave to vanish (oscillatory recurrence), including its endpoint amplitudes at sites 0,L. A nontrivial solution then has A,B nonzero (a vanishing precursor forces the corresponding endpoint-adjacent amplitudes to vanish, then the entire solution by recurrence). Precursor equations force E=Q. On the interior j=1,...,L-1 each channel must have Q as its Dirichlet eigenvalue. Its unique normalized eigenvector u_c obeys endpoint cancellation, giving B/A=(g_Ac/g_Bc) u_c(L-1)/u_c(1). These ratios must coincide. Conversely these conditions construct an exact compact eigenstate by choosing A=1, the common B/A and interior amplitude g_Ac u_c(j)/u_c(1), and normalizing. This necessary and sufficient condition excludes all square-summable eigenstates inside the common open band unless the simultaneous conditions hold; it makes no claim about energies in only one open channel or outside both bands. J=1 here; for general J the interior amplitude includes 1/J.

For flat channels the eigenvalues are D_c-2cos(m_c pi/L), m_c=1,...,L-1; ratios become (g_Ac/g_Bc)(-1)^(m_c+1). For sigma=-1 the two mode integers must have opposite parity. For Q=3 and delta=1, independently imposed thresholds select k0=pi/2 and k1=pi/3: L=6n, m0=3n, m1=2n, and opposite parity iff n is odd. Hence **L=6 modulo 12**, rather than primes. For sigma=+1 the allowed L are multiples of 12. At delta=0 the same mode integer is forced in both channels, so with opposite signs and nonzero couplings no common-band eigenstate exists at all. For theta=0 the second channel is decoupled and AS47 even-separation result returns. Neither parity nor fixed gap is dynamically generated. Even when both wavelengths are commensurate, the internal transition parity decides whether trapping is possible. General material perturbations alter eigenvalues and boundary ratios independently, destroying the exact simultaneous condition generically. Finite-time trapping-like populations can nevertheless survive detuning.

For flat matched cases, the normalized initial-A overlap weight in the exact compact state is w=1/[2+(L/2) sum_c g_Ac^2/sin^2(k_c)] for the active channels, using sum_{j=1}^{L-1} sin²(k_c j)=L/2. This is a stationary-state overlap, not instantaneous precursor probability or reaction yield.

## Executed experiment

Local container NumPy/SciPy with OPENBLAS_NUM_THREADS=1, 31 named trajectories plus one larger-domain/denser-time-grid refinement (32 total). Each starts in A alone, 0<=t<=80, not in a prepared dark state. Six randomized onsite profiles, three generic power-law profiles, four detunings, four coupling angles and parity/degeneracy controls. Output columns exist flag (at Q, floating diagnostic), exact constructed overlap w, eigen-residual, final precursor occupancy, final local channel occupancy, final product-channel-1 occupancy, norm drift, energy drift, independent energy ledger error, edge probability, overlap drift, two gaps and two endpoint ratios. All executed assertions passed.

Fixed Q=3, delta=1, theta=pi/4, sigma=-1: L=5,6,7,8,11,12,18,24 final precursor populations .0002518561,.269296135,.0008418826,.021455809,.0000282720,.0000554509,.114519526,.0000289055. Only L=6,18 have exact compact states; initial overlaps .369173973,.242350803. L=12 has both Dirichlet modes at Q but endpoint ratios -1 and +1, so no compact state. Equal-sign control L=6,12,18: only L=12 compact with w=.292611558; final precursor populations .0000340180,.169454983,.0000378874. Degenerate opposite-sign channels at equal coupling yield .0000240630 for all three L at t=80. At L=6, delta=0, angles 0,.1,.3,.6 give precursor populations .286228721,.224068114,.030585480,.00000556082. For any nonzero coupling into both degenerate channels there is no exact common-band trapped state, despite potentially slow escape.

At L=6, delta=.8,.95,1.05,1.2 final precursor probabilities .093301954,.254531506,.247512634,.072481347. All four lose exact compact condition. Six random profiles: final precursors .269509494,.164984442,.249415193,.210811515,.252508233,.272508623; none meets exact compact condition by numerical test. Power profiles exponent .5,1,2: .243566252,.276221869,.255462092, none exactly compact. Finite-time precursor populations alone can thus produce false positives, even higher than the matched baseline. No asymptotic survival inferred from finite time. Uniform common-band no-go is analytical; random-profile exclusions are finite floating-point diagnostics, not interval proofs.

Max norm drift 3.15303339e-14; energy drift 9.45910017e-14; independent component ledger error 1.33226763e-15; sampled edge occupancy 8.32954426e-40; compact overlap drift 7.43849426e-15; max compact residual among listed cases 5.07e-16. Refinement first six entries max difference 4.60742555e-15, same solver not independent CI. Executed code below.

~~~python
import numpy as np
from scipy.sparse import diags,lil_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(4803)
def run(L,delta,theta,sign=-1,profiles=None,pad=230,nt=161):
    N=2*pad+L+1; a=pad;b=a+L;Q=3.;g=.45
    vs=np.array([np.full(N,3.),np.full(N,3.+delta)])
    if profiles is not None: vs[:,a+1:b]+=profiles
    ga=g*np.array([np.cos(theta),np.sin(theta)]);gb=ga*np.array([1,sign])
    H=lil_matrix((2*N+2,2*N+2));A=2*N;B=A+1
    H[A,A]=H[B,B]=Q
    gaps=[];ratios=[];modes=[]
    for c in range(2):
        off=c*N;H[off:off+N,off:off+N]=diags([-np.ones(N-1),vs[c],-np.ones(N-1)],[-1,0,1]);H[off+a,A]=H[A,off+a]=ga[c];H[off+b,B]=H[B,off+b]=gb[c]
        vals,U=eigh_tridiagonal(vs[c,a+1:b],-np.ones(L-2));m=np.argmin(abs(vals-Q));u=U[:,m];gaps.append(abs(vals[m]-Q));ratios.append(ga[c]*u[-1]/(gb[c]*u[0]) if abs(gb[c])>1e-12 else 0);modes.append(u)
    H=H.tocsr(); compact=np.zeros(2*N+2);compact[A]=1;compact[B]=ratios[0]
    active=np.flatnonzero(abs(ga)>1e-12)
    exists=all(gaps[c]<1e-11 and abs(ratios[c]-ratios[0])<1e-10 for c in active)
    w=0.;res=0.
    if exists:
        for c in active: compact[c*N+a+1:c*N+b]=ga[c]*modes[c]/modes[c][0]
        compact/=np.linalg.norm(compact);w=compact[A]**2;res=np.linalg.norm(H@compact-Q*compact);assert res<1e-11
    init=np.zeros(2*N+2);init[A]=1
    z=expm_multiply(-1j*H,init,start=0,stop=80,num=nt,endpoint=True);p=abs(z)**2;prec=p[:,A:].sum(1)
    bands=p[:,:A].reshape(nt,2,N);zz=z[:,:A].reshape(nt,2,N)
    emitted=bands.sum((1,2));local=bands[:,:,a+1:b].sum((1,2));edge=np.max(bands[:,:,:4].sum((1,2))+bands[:,:,-4:].sum((1,2)))
    E=np.real(np.sum(z.conj()*(H@z.T).T,axis=1));eb=(bands*vs).sum((1,2))-2*np.real((zz[:,:,:-1].conj()*zz[:,:,1:]).sum((1,2)))
    ei=2*np.real((zz[:,:,a].conj()*ga*z[:,A,None]+zz[:,:,b].conj()*gb*z[:,B,None]).sum(1))
    ledger=np.max(abs(Q*prec+eb+ei-E));norm=np.max(abs(prec+emitted-1));ed=np.max(abs(E-E[0]));drift=np.max(abs(abs(z@compact)**2-w)) if exists else 0.
    assert max(ledger,norm,ed,drift)<1e-9 and edge<1e-9
    return np.array([exists,w,res,prec[-1],local[-1],bands[-1,1].sum(),norm,ed,ledger,edge,drift,*gaps,*ratios])
if __name__=='__main__':
    cases=[]
    for L in [5,6,7,8,11,12,18,24]:cases.append((f'flat{L}',L,1.,np.pi/4,-1,None))
    for L in [6,12,18]:cases.append((f'same{L}',L,1.,np.pi/4,1,None));cases.append((f'degenerate{L}',L,0.,np.pi/4,-1,None))
    for th in [0.,.1,.3,.6]:cases.append((f'angle{th}',6,0.,th,-1,None))
    for d in [.8,.95,1.05,1.2]:cases.append((f'detune{d}',6,d,np.pi/4,-1,None))
    for k in range(6):cases.append((f'random{k}',6,1.,np.pi/4,-1,rng.uniform(-.15,.15,(2,5))))
    for r in [.5,1.,2.]:cases.append((f'power{r}',6,1.,np.pi/4,-1,np.vstack([.3*((np.arange(1,6)/6)**r-.5)]*2)))
    out={}
    for name,*args in cases:
        y=run(*args);out[name]=y;print(name,np.array2string(y,precision=8))
    base=out['flat6'];fine=run(6,1.,np.pi/4,pad=300,nt=321);print('refinement',np.max(abs(base[:6]-fine[:6])));assert np.max(abs(base[:6]-fine[:6]))<1e-9
    assert [k for k in out if k.startswith('flat') and out[k][0]]==['flat6','flat18']
    assert [k for k in out if k.startswith('same') and out[k][0]]==['same12']
    assert not any(out[k][0] for k in out if k.startswith(('degenerate','random','power','detune')))
    print('max norm energy ledger edge drift',np.max(np.array(list(out.values()))[:,6:11],axis=0))
~~~

Physical prediction: independently calibrate both receiver dispersions, precursor transition energy and relative product-channel parity; jointly measure product-branch populations and spatial wave trapping, distinguishing stationary spectral weight from metastable population. With the specified band offsets changing parity alone moves the exact allowed separation class from 6 mod 12 to 0 mod 12. A second open, degenerate, opposite-parity channel destroys the compact stationary state even at arbitrarily weak nonzero coupling; finite-time residuals can conceal this. No autonomous arithmetic spectrum; no proof of RH. Model assumes immobile precursor locations, two orthogonal stable internal products and independent receiver propagation, single reaction manifold, effective prescribed parity and energy gaps. No true product motion, microscopic binding, relativistic causality, or laboratory validation. Group speed <=2 E0 ell/hbar, lattice tails not strictly causal. No new fundamental law or novelty priority claim.

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional compact-state discriminator and local experiment; RETIRED as standalone arithmetic selection. Manager audit requested, no routine user notification warranted. Next distinct step: let reaction separation and internal product gap evolve through a conservative mechanical degree of freedom with its own energy ledger, rather than further fixed-gap scans; do not count post-selected resonances as arithmetic emergence. Prior files and schedules preserved.
