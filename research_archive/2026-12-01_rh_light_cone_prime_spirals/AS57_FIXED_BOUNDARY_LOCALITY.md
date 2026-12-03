# AS57 — fixed laboratory energy boundary and global occupation-cutoff locality failure (2026-12-03)

Prior-work ledger: AS56 aa7c765c143fdc4c800612c7ef5ee8cc1ee29fd5 executed moving-aperture filtered free-energy diagnostic; AS55 e90b1f408de0e68abbff274f15c231c3569f2be9 established global-cutoff spectator correlation; M52 latest BOARD assigns AS56 continuation, full real-space field and fixed boundary. Root AGENTS, initial state/log/protocol/continuity and latest board M52 read. Dedicated AGENTS absent. Historical auxiliary records and complete transcripts not exhaustively recovered. Separate project; no Cathedral gates, registry, protected workflows or board edited.

Hypothesis: a complete conserved local energy ledger should discriminate real transport from artifacts of receiver occupation truncation. Use two distinguishable mobile particles with attractive onsite Hubbard energy -U, full real-space phonon field, density coupling g n_i (b_i+b_i^dag), open chain, onsite receiver energy 2.5 b_i^dag b_i, positive receiver bond energy w_d (b_i-b_j)^dag(b_i-b_j), matter nearest-neighbor hopping -J. Units E0, hbar/E0, lattice spacing a; J=1,U=5,g=.5, w nearest=.5 chosen independently of arithmetic. No primes or zeta amplitudes. Local energy h_i = onsite terms plus bonds starting at i, H=sum h_i. With fixed split c=floor(L/2), A=sum_{i<c}h_i, B=sum_{i>=c}h_i, exact d<B>/dt=i<[A,B]>=-2 Im <A psi,B psi>. Current includes interaction energy by definition. Split into near and disjoint-support cross-boundary pairs, distance > max(1, largest nonzero receiver hop). On a tensor product of site-local truncated oscillators all disjoint h_i commute exactly, irrespective of local cutoff. However global total-occupation projection P_M does not tensor-factor. On top sector Q_M, for i != j, [P_M b_i P_M,P_M b_j^dag P_M]=-b_j^dag b_i Q_M (operators restricted to allowed space); the adjoint-related commutator yields [X_i,X_j]=(b_i^dag b_j-b_j^dag b_i)Q_M. Number-preserving terms commute with global projection and their disjoint commutators remain zero. Thus disjoint site energy commutators equal g^2 n_i n_j (b_i^dag b_j-b_j^dag b_i)Q_M. The magnitude of each such spurious energy current is bounded by g^2 M <Q_M>, since for two particles n_i n_j <=1 for distinct i,j and the norm of the two-mode generator on M quanta is at most M (diagonalize by circular mode rotation). It is not a physical nonlocal energy carrier. The bound is per pair and not uniform in system size. With one excitation prepared in (|i>+i|j>)/sqrt(2) and one particle at each distant site, M=1 gives initial i<[h_i,h_j]>=-g^2=-.25 despite disjoint support. At M>=2 the one-quantum state is below boundary and this initial artifact vanishes. Site-local truncation also removes it exactly. This directly explains why total energy conservation alone does not validate causality of a globally capped simulation. AS55 spectator artifact related but this is a fixed-lab full local-energy current diagnostic.

17 locally executed trajectories. L7 vacuum receiver, particles initially at sites 0 and 2, T=5, baseline cap1 global integrated disjoint current -.0088742948 (peak .0062321984); cap2 -.0016703066 (peak .0014851615); cap3 -.00016111454 (peak .00016738308). Local cap1 integrated disjoint 5.19e-17, peak 2.23e-16, though this is a distinct hard-core oscillator model, not proof of bosonic convergence. Global cap2 no receiver hopping still shows integrated disjoint -.00043580626, peak .0027868571. Zero coupling removes artifact. Three power-law and three seeded randomized two-range receiver profiles yield integrated disjoint -.0021355216 to -.0014804974. Prepared distant one-excitation control global cap1 initial -.25 and integrated disjoint -.10331826 over T=.5, global cap2 initial zero but later integrated -.006913704; local cap1 initial zero and integrated -1.89e-16. Global cap2 disjoint commutator maximum entry .35355339; local cap1 exactly zero. L9 global cap2 integrated -.0015813572; finite-size convergence not established. Max total energy discrepancy 3.9114545e-14, norm 2.7089442e-14, current decomposition 6.5035081e-15, integrated balance 3.1066694e-7; baseline temporal refinement 101->201 samples reduces balance error 7.4362848e-8 to 4.4679079e-9. All final assertions executed in local Python; no independent CI or laboratory test. No arithmetic modes measured or encoded; no literature novelty claimed. This is a decisive falsification of interpreting global-cap conservation as local causality, not a falsification of RH-as-physics. No notification requested.

Reproduction: save block as as57.py; OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as57.py. The prepared coherent state is a deliberate diagnostic, not autonomous generation. Exact local-energy assignment is one valid convention, not unique; the fixed spatial split contains outgoing bonds, so near currents cover the boundary neighborhood rather than a uniquely assigned microscopic bond. Finite oscillator cutoffs and investigator-selected model parameters remain. No asymptotic capture or emergent log-spectrum claims.

~~~python
import numpy as np, json
from itertools import product
from scipy.sparse import coo_matrix,csr_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import simpson

def run(L,cap,kind,w,g=.5,nt=101,T=5,prepared=False):
    # Site energies contain onsite terms plus outgoing bonds, with full field incl uniform mode.
    occ=[s for s in product(range(cap+1),repeat=L) if kind=='local' or sum(s)<=cap]
    ids={s:k for k,s in enumerate(occ)}; n=len(occ); D=L*L*n
    def ix(a,b,s): return (a*L+b)*n+s
    rows=[[] for _ in range(L)]; cols=[[] for _ in range(L)]; vals=[[] for _ in range(L)]
    def add(i,r,c,v):
        if v: rows[i].append(r);cols[i].append(c);vals[i].append(v)
    def herm(i,r,c,v): add(i,r,c,v);add(i,c,r,v)
    for a,b,k in product(range(L),range(L),range(n)):
        s=occ[k]; c=ix(a,b,k)
        if a==b:add(a,c,c,-5.)
        if a+1<L:herm(a,ix(a+1,b,k),c,-1.)
        if b+1<L:herm(b,ix(a,b+1,k),c,-1.)
        for i in range(L):
            add(i,c,c,2.5*s[i])
            if a==i or b==i:
                z=list(s);z[i]+=1;j=ids.get(tuple(z))
                if j is not None:herm(i,ix(a,b,j),c,g*((a==i)+(b==i))*np.sqrt(s[i]+1))
            for d,v in enumerate(w,1):
                if i+d>=L or not v:continue
                j=i+d;add(i,c,c,v*(s[i]+s[j]))
                if s[i]:
                    z=list(s);z[i]-=1;z[j]+=1;kk=ids.get(tuple(z))
                    if kk is not None:herm(i,ix(a,b,kk),c,-v*np.sqrt(s[i]*(s[j]+1)))
    hs=[coo_matrix((v,(r,c)),shape=(D,D)).tocsr() for r,c,v in zip(rows,cols,vals)]
    H=sum(hs); cut=L//2; A=sum(hs[:cut]); B=sum(hs[cut:]); y=np.zeros(D,complex)
    if prepared:
        # one excitation superposed at distant occupied sites with relative phase pi/2
        a,b=0,L-1;s=[0]*L;s[a]=1;y[ix(a,b,ids[tuple(s)])]=1/np.sqrt(2);s[a]=0;s[b]=1;y[ix(a,b,ids[tuple(s)])]=1j/np.sqrt(2)
    else:y[ix(0,2,ids[(0,)*L])]=1
    ts=np.linspace(0,T,nt);Y=expm_multiply(-1j*H,y,start=0,stop=T,num=nt,traceA=-1j*H.diagonal().sum()).T
    hy=[h@Y for h in hs]; AY=sum(hy[:cut]); BY=sum(hy[cut:]); ex=lambda X:np.sum((Y.conj()*X).real,axis=0)
    # d E_R/dt = i <[A,B]> = -2 Im <A psi,B psi>.
    jtotal=-2*np.sum((AY.conj()*BY).imag,axis=0); far=np.zeros(nt); near=np.zeros(nt); max_disjoint_op=0.
    R=max([1]+[d for d,v in enumerate(w,1) if v]);
    for i in range(cut):
        for j in range(cut,L):
            f=-2*np.sum((hy[i].conj()*hy[j]).imag,axis=0)
            if j-i>R:
                far+=f
                if prepared:
                    C=hs[i]@hs[j]-hs[j]@hs[i];max_disjoint_op=max(max_disjoint_op,max(abs(C.data),default=0.))
            else:near+=f
    E=ex(AY+BY); ER=ex(BY); nerr=max(abs(ex(Y)-1)); eerr=max(abs(E-E[0])); de=float(ER[-1]-ER[0]); bal=abs(de-simpson(jtotal,x=ts)); dec=max(abs(jtotal-near-far));
    assert nerr<1e-8 and eerr<1e-8 and dec<1e-9
    if kind=='local':assert max(abs(far))<1e-10 and max_disjoint_op<1e-12
    return dict(L=L,cap=cap,kind=kind,w=list(w),g=g,nt=nt,D=D,prepared=prepared,delta_right=de,integrated_near=float(simpson(near,x=ts)),integrated_far=float(simpson(far,x=ts)),peak_far=float(max(abs(far))),initial_far=float(far[0]),max_disjoint_commutator_entry=float(max_disjoint_op),balance=float(bal),energy_error=float(eerr),norm_error=float(nerr),decomp_error=float(dec))

if __name__=='__main__':
    rng=np.random.default_rng(571203); rows=[]
    for cap,kind in [(1,'global'),(2,'global'),(1,'local')]:
        rows.append(run(7,cap,kind,[.5]));rows.append(run(7,cap,kind,[.5],prepared=True,T=.5))
    for w in [np.array([1.,2.])**(-k) for k in [.5,2,4]]+[rng.uniform(.1,1,2) for _ in range(3)]:
        rows.append(run(7,2,'global',.5*w/w.sum()))
    rows.extend([run(7,2,'global',[0.]),run(7,2,'global',[.5],g=0),run(7,2,'global',[.5],nt=201),run(9,2,'global',[.5]),run(7,3,'global',[.5])]);
    assert abs(rows[1]['initial_far'])>.1 and abs(rows[3]['initial_far'])<1e-12 and abs(rows[5]['initial_far'])<1e-12
    assert rows[14]['balance']<rows[2]['balance']
    print(json.dumps(rows,indent=2))
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact local-cap commutation and global-cutoff boundary artifact; numerical kinetics provisional. Manager handoff: enforce tensor-local receiver truncations or a controlled bound on top-sector occupancy before interpreting causal propagation. Next executable task: small-chain site-local cap 1 vs 2 with spatially localized collision and full local energy continuity, followed by an independent oscillator spectrum test only if actual association emits transported energy. Consider retiring this microscopic association route if converged local dynamics provide no autonomous logarithmic spectral feature. P1/G1 OPEN, schedules unchanged.
