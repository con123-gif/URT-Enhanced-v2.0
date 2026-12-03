# AS58 — tensor-local receiver convergence and binding-specific transport control (2026-12-03)

Continuity: AS57 0012d4e682fb1e98105c75f60d4ac4f43cadeead read in full; AS55/56/57 history establishes spectator, moving-boundary and global occupation artifacts. Root AGENTS and continuity read, manager BOARD latest M53 assigns AS56 fixed lab local continuity/collision. No Cathedral gates, registry, protected workflows or shared board changed. This independent project supersedes old proof work. Historical auxiliary archives not exhaustively recovered; no literature novelty claim.

Physical hypothesis: after removing global cutoff artifacts, association might cause real outgoing receiver energy which can be distinguished from ordinary dressing. Test with fully local truncated oscillators (not global cap), two distinguishable mobile particles on an open chain, attraction U, density coupling g, positive receiver energy onsite 2.5 and bond energies w_r (b_i-b_j)^dag(b_i-b_j). Units E0, hbar/E0, lattice spacing a. J=1, U=5, g=.5 and w1=.5 chosen without arithmetic. Initial material state is adjacent left-site pair projected orthogonal to the isolated L-dimensional lowest bare matter eigenband; gap positive for attractive cases. Receiver vacuum and fixed Hamiltonian from t=0. This is a prepared bare state, not dressed incoming scattering state; its projection gives nonlocal matter tails. U=0 control uses unprojected adjacent pair, so initial matter energies and states differ. It is a valid counterexample to sufficiency of flux as evidence for binding, not a matched rate subtraction.

Exact receiver continuity: H=A+B+C (matter, receiver, interaction). Let R denote receiver energy terms assigned to right half by onsite/outgoing-bond convention. [A,R]=0. Then d<R>/dt = i<[B,R]> + i<[C,R]> = J + S, with J genuine receiver-mediated energy exchange between chosen receiver energy regions, S local material-to-receiver source over the support of R. Both in E0²/hbar. When all w=0, [B,R]=0 identically; local source may remain. This is a free receiver-energy ledger, not the full total-energy current (AS57 addresses full ledger). The energy partition is not unique; bonds beginning on left are assigned left even if they cross the cut. Total Hamiltonian autonomous and conserved. The bare matter band occupation is not asymptotic binding, and the receiver vacuum with coupling already present permits dressing energy. Thus even genuine nonzero receiver current does not by itself identify binding-energy radiation.

17 actual local Python propagations, max dimension 26244, T=4. Selected results (L, local cap, peak bare band probability, final receiver energy, integrated receiver transport J, integrated source S, peak expected count of top-level sites):
5,1: .028108877, .728280535, .138347683, .372154602, .26259123
5,2: .028684163, .804376093, .162054287, .392894177, .017619690
5,3: .028695143, .813779636, .165986681, .394689627, .001277415
4,2: .032635138, .843755049, .056993149, .461406670, .017725073
4,3: .032375519, .860170711, .057058604, .471720491, .001534869
4,4: .032453904, .863959020, .057552927, .473858488, .000156134
6,2: .022432334, .795648100, .175490499, .246222256, .017614276
5,2,g=0: <1e-16, 0,0,0,0
5,2,U=0: band diagnostic not applicable, .820840701, .226244683, .393089871, .023459497
5,2,w=0: .024514727, 1.467938160, -5.67e-18, .723295652, .041850157
5,2,161 times: .028684163, .804376093, .162054340, .392894240, .017632874
3 power-law profiles (exponents .5,2,4): J=.105786605,.137592602,.155411488; peak band .029366536,.029109336,.028699075.
3 seeded random profiles: J=.086371861,.086591844,.089487965; peak band .028351951,.028551798,.028865867.

At L5 cap2->3 peak bare bound probability changes by .00001098, receiver energy by 1.17%, transport by 2.43% (relative to cap2). L4 cap3->4 transport changes by .87%. L4->6 peak band varies substantially: no infinite-size convergence. Attraction-free control transports 39.6% more receiver energy than L5 cap2 attractive baseline, despite no isolated attractive bound band. Zero-propagation control receives even more right-hand energy despite exactly zero receiver current. For L5 cap3 final material energy change -.333070472 and interaction change -.480709164 sum to negative receiver change -.813779636. This shows why free field energy alone cannot be assigned solely to binding. Maximum norm discrepancy 1.52e-13; total energy discrepancy 9.56e-14; integrated right receiver ledger discrepancy 1.36e-6 (U=0). Baseline temporal refinement 81->161 reduces ledger error 1.23e-7 to 7.63e-9. All in-code assertions actually executed. SciPy emitted a future dtype warning for the top-sector count diagnostic, not a failed assertion. No independent CI or lab test. No arithmetic spectrum measured or encoded. No notification.

Reproduce: save code as as58.py; OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as58.py. The script prints all 17 complete result rows.
~~~python
import json
import numpy as np
from scipy.sparse import eye,diags,kron,csr_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh
from scipy.integrate import simpson

def run(L=5,cap=2,U=5.,g=.5,w=(.5,),nt=81,T=4.):
    d=cap+1; I=eye(d,format='csr'); M=eye(L,format='csr'); F=eye(d**L,format='csr'); Im=eye(L*L,format='csr')
    b=diags(np.sqrt(np.arange(1,d)),1,shape=(d,d),format='csr')
    def op(i,o):
        A=csr_matrix([[1.]])
        for j in range(L):A=kron(A,o if i==j else I,format='csr')
        return A
    bs=[op(i,b) for i in range(L)]; ns=[a.T@a for a in bs]
    hop=diags([-np.ones(L-1),-np.ones(L-1)],[-1,1],format='csr')
    Hm=kron(hop,M)+kron(M,hop)-U*diags(np.eye(L).ravel())
    ev,V=eigh(Hm.toarray()); P=V[:,:L]@V[:,:L].T if U else np.zeros((L*L,L*L))
    gap=float(ev[L]-ev[L-1]); assert not U or gap>0
    bare=np.zeros(L*L); bare[1]=1.; p=bare-P@bare; p/=np.linalg.norm(p)
    y=np.kron(p,np.eye(1,d**L,0).ravel()).astype(complex)
    h=[2.5*n for n in ns]
    for i in range(L):
        for r,wr in enumerate(w,1):
            if i+r<L and wr:
                a=bs[i]-bs[i+r]; h[i]=h[i]+wr*(a.T@a)
    hr=sum(h[L//2:]); hl=sum(h[:L//2]); hf=hl+hr
    C=csr_matrix((len(y),len(y)))
    for i,a in enumerate(bs):
        q=diags((np.eye(L)[i,:,None]+np.eye(L)[i,None,:]).ravel())
        C=C+g*kron(q,a+a.T,format='csr')
    A=kron(Hm,F,format='csr'); B=kron(Im,hf,format='csr'); R=kron(Im,hr,format='csr'); Q=kron(csr_matrix(P),F,format='csr'); H=A+B+C
    ts=np.linspace(0,T,nt); Y=expm_multiply(-1j*H,y,start=0,stop=T,num=nt,traceA=-1j*H.diagonal().sum()).T
    ex=lambda X:np.sum((Y.conj()*X).real,axis=0)
    AY,BY,CY,RY=A@Y,B@Y,C@Y,R@Y
    em,ef,ec,er=map(ex,[AY,BY,CY,RY]); et=em+ef+ec
    j=-2*np.sum((BY.conj()*RY).imag,axis=0); src=-2*np.sum((CY.conj()*RY).imag,axis=0)
    capP=ex(kron(Im,sum(op(i,diags([0]*cap+[1],format='csr')) for i in range(L)),format='csr')@Y)
    prob=ex(Q@Y); err=max(abs(et-et[0])); norm=max(abs(ex(Y)-1)); bal=abs(er[-1]-er[0]-simpson(j+src,x=ts))
    assert err<1e-8 and norm<1e-8 and bal<.002
    if not any(w):assert max(abs(j))<1e-10
    if not g:assert max(abs(prob))<1e-9 and max(abs(ef))<1e-9
    return dict(L=L,cap=cap,U=U,g=g,w=list(w),nt=nt,dim=len(y),gap=gap,peak_bound=float(max(prob)),final_bound=float(prob[-1]),final_matter=float(em[-1]-em[0]),final_receiver=float(ef[-1]),final_interaction=float(ec[-1]),right_receiver=float(er[-1]),right_transport=float(simpson(j,x=ts)),right_source=float(simpson(src,x=ts)),peak_cutoff_sites=float(max(capP)),energy_err=float(err),norm_err=float(norm),balance=float(bal),peak_current=float(max(abs(j))))

if __name__=='__main__':
    rng=np.random.default_rng(581203); rows=[]
    configs=[dict(cap=c) for c in [1,2,3]]+[dict(L=4,cap=c) for c in [2,3,4]]+[dict(L=6,cap=2),dict(g=0),dict(U=0),dict(w=(0.,)),dict(nt=161)]
    configs += [dict(w=tuple(.5*v/v.sum())) for v in [np.arange(1,3.)**(-k) for k in [.5,2.,4.]]+[rng.uniform(.1,1,2) for _ in range(3)]]
    for cfg in configs:
        r=run(**cfg); rows.append(r); print(json.dumps(r),flush=True)
~~~

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite receiver continuity and no-propagation counterexample; kinetic results provisional. No evidence of autonomous logarithmic spectrum. Recommend retire this specific density-coupled finite collision as an arithmetic selector, not a universal no-go. If continuing microscopic association for independent physical reasons, use asymptotically dressed incoming packets and outgoing conditional energy correlations, not another bare vacuum quench. For arithmetic spectrum lane, next candidate should be independently generated scale-dependent wave propagation or autonomous mechanical multiplicative scaling with independently calibrated dispersion, compare equally plausible additive and power-law controls; no prescribed log spectrum, primes or zeta modes. P1/G1 OPEN; schedules unchanged.
