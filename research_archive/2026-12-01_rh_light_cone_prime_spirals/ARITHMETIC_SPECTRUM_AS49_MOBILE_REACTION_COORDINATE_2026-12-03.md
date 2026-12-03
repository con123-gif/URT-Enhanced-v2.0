# AS49 — autonomous separation and internal gap, conservative reaction transport (2026-12-03)

Manager handoff: M44 BOARD.md blob 29a1ae6c5539b4404d1ccad2ae55cdcae4742bb7 assigns actual native population formation and binding/transport ledger, not static occupations or compact modes. AS48 commit fd2eef357bdf5c43854b16b1f5ffd159399b8200 read in full; this is its explicitly proposed next step, allowing separation and internal product energy to evolve. Root AGENTS, continuity, protocol and opening state/log excerpts read. Current board notes unrelated Cathedral CI PASS, not certification of this experiment. Historical auxiliary records not exhaustively recovered. No edits to other lanes, Cathedral gates, queue, workflows or schedules.

## Hypothesis and physical model

Does a previously exact multichannel geometric resonance become an autonomous selector when the reaction location and product energy can move? Use three mechanical configurations L=5,6,7, each carrying precursor A or B or a product in channel c=0,1 with receiver position x. Each state contains two constituents; number is constant, while the reaction population and receiver occupancy vary. Dimensionless E0, time hbar/E0, length lattice spacing ell. Mechanical Hamiltonian M=diag(V)-K adjacent hopping, the same in precursors and products. In channel 1 add diag(delta(L)) to M; this permits the internal energy threshold to vary with the quantum mechanical coordinate, rather than a time-dependent drive. Receiver onsite 3 and nearest-neighbor hopping -1. Precursor energy Q=3 plus M. Couplings from A at x=0 and B at x=L, g=.45/sqrt(2) in each channel, opposite B sign in channel 1. Hermitian time-independent Hamiltonian; total probability, energy and constituent number conserved. Mechanical coordinate has three allowed positions, not a fully derived mechanical potential or microscopic recoil law; hopping, well and gap profile independently chosen, not fitted to arithmetic. No zeta or prime inputs.

AS48 fixed-L=6, gap=1 exact compact state u (A=B, interior wave sin(k_c x) with k0=pi/2, k1=pi/3). If the central gap stays 1 and u starts entirely in L=6, H u=(Q+V_6)u-K(u_5+u_7), where u_5,u_7 are identical copies of its internal/receiver amplitudes but in the adjacent mechanical states, not the frozen compact eigenstates of those states. The shifted copies are orthogonal and normalized. Thus exact energy variance 2K², independent of the outer well or gap values; survival probability |<u|exp(-iHt)u>|²=1-2K²t²+O(t^4). At every nonzero K the old dark state ceases to be stationary. This is a scoped analytic discriminator, not proof there is no dressed dark state or out-of-band bound state. In physical units initial curvature coefficient is 2(K E0/hbar)^2. A mechanical hopping measurement plus short-time survival spectroscopy can check it independently. The full dynamics below also starts in A alone, to measure actual preparation instead of only a preselected eigenstate.

For infinite flat exterior, diagonalize each M_c separately. If energy E lies strictly inside *every* mechanical subband in both channels, each exterior component obeys scalar oscillatory recurrence and must vanish for square summability. Hence wave is zero at x=0,7 and outside. Candidate exact eigenvectors must belong to an eigenspace of the finite restriction to x=1..6 and all precursor mechanical components, and be in the kernel of its coupling to the 12 boundary states. Conversely such a vector extends by zeros to an exact eigenvector. This is a necessary/sufficient test only in the common all-open band. Numerical test uses eigenspace grouping at 1e-10 and singular values of boundary map, not rigorous interval exclusion; no claim about energies outside common band.

## Executed experiment

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 19 parameter configurations, two initial states each, plus both trajectories at larger domain/denser grid: 40 trajectories total, also 20 restricted eigendecompositions. Six random profiles, three power-law controls, four mechanical-gap slopes, six mobility settings. t=60. With V=(.12,0,.12), constant gap=1 and K=0, fixed state eigen-residual 2.68e-16, stationary overlap 1; A-only final precursor probability .27584421, local population .37170557, stationary overlap .36917397. K=.01,.03,.06,.12,.24: fixed-state survival .83623360,.20333189,.13888584,.09077189,.02485116. A-only final precursor .24308011,.09361458,.04617629,.03027837,.01774436; local probability .32861815,.13009450,.06336398,.04256610,.02605237. At K=.12, A-only central mechanical population .19354714 and mechanical energy including internal gap rises .49466932 while total energy conserved. No monotonicity claim beyond this sampled sequence. For K=.12 with gap slope +.15 versus -.15, final A-only precursor .04373103 vs .01121705 despite identical hopping and well. Power controls A-only precursor .03432433,.03810811,.04292725; six random controls range .00233146 to .03009790. No arithmetic selection criterion or zeta spectral match tested or established; this excludes stability of the original frozen state, not all possible dressed states.

Common-band boundary singular-value diagnostic: K=0 minimum 3.19e-15 at E=3; every mobile case minimum >=.3278, not a rigorous bound on true parameters. Fixed-state residual exactly sqrt(2)K in constant-gap and central-gap-matched controls. Random profiles can also detune central gap, so formula not asserted there. Maximum norm drift 8.8818e-15, total energy drift 2.57572e-14, independently summed energy ledger error 1.28786e-14, sampled edge occupancy 1.82489e-36. Refinement first 15 output entries difference 6.77236e-15; same solver, not independent solver verification. No CI or laboratory validation. Note finite time survival not equivalent to a spectral atom, exterior hopping has exponentially small tails not relativistic strict causality. Mechanical coordinate only three positions, constituent number fixed by basis; no spontaneous selection of cluster size, material law, or independent prime statistics.

Reproduction (executed script, output columns lo, hi, minimum boundary singular value, corresponding energy, fixed residual, then for each start final precursor, local population, fixed-state overlap, central mechanical population, mechanical energy change; then four errors):
~~~python
import numpy as np
from scipy.sparse import lil_matrix,diags,kron,eye
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh
rng=np.random.default_rng(4903)
Ls=np.array([5,6,7]); m=len(Ls); Q=3.; g=.45/np.sqrt(2)
def run(K,mech,gap,pad=180,nt=121):
    N=2*pad+8; a=pad; Lmax=7
    M=diags([-K*np.ones(m-1),mech,-K*np.ones(m-1)],[-1,0,1]).toarray()
    Mc=[M,M+np.diag(gap)]; A=2*N*m; B=A+m
    H=lil_matrix((A+2*m,A+2*m)); H[A:B,A:B]=H[B:,B:]=M+Q*np.eye(m)
    idx=lambda c,x,j:(c*N+x)*m+j
    for c in range(2):
        z=c*N*m; H[z:z+N*m,z:z+N*m]=kron(eye(N),Mc[c]+3*np.eye(m))+kron(diags([-np.ones(N-1)]*2,[-1,1]),eye(m))
        for j,L in enumerate(Ls):
            i=idx(c,a,j); k=idx(c,a+L,j); H[i,A+j]=H[A+j,i]=g; H[k,B+j]=H[B+j,k]=g*(-1)**c
    H=H.tocsr(); inner=np.array([idx(c,a+x,j) for c in range(2) for x in range(1,Lmax) for j in range(m)]+list(range(A,A+2*m)))
    boundary=np.array([idx(c,a+x,j) for c in range(2) for x in [0,Lmax] for j in range(m)])
    E,U=eigh(H[inner][:,inner].toarray()); D=H[boundary][:,inner].toarray()
    lo=max(np.linalg.eigvalsh(T)[-1]+1 for T in Mc); hi=min(np.linalg.eigvalsh(T)[0]+5 for T in Mc)
    residual=[]; group=[]
    for i,e in enumerate(E):
        if not lo+1e-9<e<hi-1e-9:continue
        if i and abs(e-E[i-1])<1e-10:continue
        inds=np.flatnonzero(abs(E-e)<1e-10); s=np.linalg.svd(D@U[:,inds],compute_uv=False);residual.append(0 if len(inds)>D.shape[0] else s[-1]);group.append(e)
    assert residual
    init=np.zeros(A+2*m);init[A+1]=1;init[B+1]=1
    for c,k in enumerate([np.pi/2,np.pi/3]):
        for x in range(1,6):init[idx(c,a+x,1)]=g*np.sin(k*x)/np.sin(k)
    init/=np.linalg.norm(init); fixed_res=np.linalg.norm(H@init-(Q+mech[1])*init)
    start=np.zeros_like(init);start[A+1]=1
    out=[]; errs=[]
    for v in [init,start]:
        Z=expm_multiply(-1j*H,v,start=0,stop=60,num=nt,endpoint=True);p=abs(Z)**2
        prec=p[:,A:].sum(1); bands=p[:,:A].reshape(nt,2,N,m); w=Z[:,:A].reshape(nt,2,N,m); vp=Z[:,A:].reshape(nt,2,m)
        em=sum(np.einsum('txi,ij,txj->t',w[:,c].conj(),Mc[c],w[:,c]).real for c in range(2))+np.einsum('tci,ij,tcj->t',vp.conj(),M,vp).real
        eb=3*bands.sum((1,2,3))-2*np.real((w[:,:,:-1].conj()*w[:,:,1:]).sum((1,2,3)))
        ec=0.
        for c in range(2):
            for j,L in enumerate(Ls):ec+=2*g*np.real(w[:,c,a,j].conj()*vp[:,0,j]+(-1)**c*w[:,c,a+L,j].conj()*vp[:,1,j])
        Et=np.einsum('ti,ti->t',Z.conj(),(H@Z.T).T).real
        norm=max(abs(p.sum(1)-1)); drift=max(abs(Et-Et[0])); ledger=max(abs(em+eb+ec+Q*prec-Et)); edge=np.max(bands[:,:,:4].sum((1,2,3))+bands[:,:,-4:].sum((1,2,3)))
        assert max(norm,drift,ledger,edge)<1e-9
        local=prec+bands[:,:,a+1:a+Lmax].sum((1,2,3)); pos=bands.sum((1,2))+p[:,A:].reshape(nt,2,m).sum(1)
        out.extend([prec[-1],local[-1],abs(Z[-1]@init)**2,pos[-1,1],em[-1]-em[0]]);errs.extend([norm,drift,ledger,edge])
    return np.array([lo,hi,min(residual),group[np.argmin(residual)],fixed_res,*out,max(errs[::4]),max(errs[1::4]),max(errs[2::4]),max(errs[3::4])])
if __name__=='__main__':
    cases=[(f'K{K}',K,np.array([.12,0,.12]),np.ones(3)) for K in [0,.01,.03,.06,.12,.24]]
    cases +=[(f'slope{s}',.12,np.array([.12,0,.12]),1+s*(Ls-6)) for s in [.05,.15,.3,-.15]]
    cases +=[(f'random{i}',.12,rng.uniform(0,.25,3),rng.uniform(.75,1.25,3)) for i in range(6)]
    cases +=[(f'power{r}',.12,.12*abs(Ls-6)**r,.6+.4*(Ls/6)**r) for r in [.5,1,2]]
    results={}
    for name,*args in cases:
        y=run(*args);results[name]=y;print(name,np.array2string(y,precision=7),flush=True)
    fine=run(*cases[4][1:],pad=220,nt=241); print('refinement',max(abs(fine[:15]-results['K0.12'][:15])))
    assert max(abs(fine[:15]-results['K0.12'][:15]))<1e-9
    assert results['K0'][4]<1e-12 and abs(results['K0'][7]-1)<1e-10
    print('max errors',np.max(np.array(list(results.values()))[:,-4:],axis=0))
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for energy variance of old state and finite-domain experiment; dressed-state absence is a numerical diagnostic only. RETIRED as an arithmetic-selection claim. Manager audit requested. No fundamental discovery or decisive broader falsification; no user notification. Next: leave fixed two-constituent manifold; investigate actual reversible cluster formation with mobile constituents and explicit emitted-energy transport, using small independent physical Hamiltonian, rather than further scans of fixed reaction traps. Previous evidence preserved.