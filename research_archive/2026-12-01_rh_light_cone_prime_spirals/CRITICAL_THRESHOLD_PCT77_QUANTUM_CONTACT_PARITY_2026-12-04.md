# PCT77 — dynamic quantum contact and parity-dependent stability
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped spectral result and executed finite simulations); P1/G1 OPEN. Manager M77 handoff. No notification.

Preflight: PCT76 commit 01b3be185dc7d5121e9812d9ab1e188caac4a954, AGENTS, state/log/protocol/continuity heads, BOARD M77, CRITICAL_THRESHOLD head, ARITHMETIC_SPECTRUM, ZERO_EXCLUSION and SPIRAL_INTERACTIONS latest main tails consulted. Latest orchestrator PASS 47444636615 (not this work). P-Z9/10 already tested mechanically free classical contacts with separate parity waveguide sectors and BIC destabilization. Here distinct quantum oscillator parity is part of the conserved charge, and opens a finite excitation gap for the entire allowed continuum, not a tuned interference zero. PCT76 studied fixed vertex and calibrated edge; this is dynamical contact with an open interval of bare parent detunings. Auxiliary archives not exhaustively retrieved; no novelty claim. Symmetry-protected BIC mechanism is established physics (https://doi.org/10.1103/PhysRevB.103.155112, https://arxiv.org/abs/2104.09603). No Cathedral gates/workflows/board/schedules edited.

Hypothesis: a reciprocal fluctuating contact could create a protected threshold even when the parent energy lies inside the daughter band, without prescribed arithmetic frequencies. Model reduced conserved charge sector as in PCT76 (one parent or pair of daughters); relative motion L>=0 on integer lattice, parent |A>, local daughter |0>. C=|A><0|+|0><A|, R=+1 on parent, -1 on daughter. Independent contact oscillator a, number n, energy quantum Omega>0. H=Omega n+E P_A+L+g(a+a†)C+b C. Units hopping energy J, time hbar/J, physical displacement x=x_zpf(a+a†); g is contact derivative times zero-point length. Harmonic contact evolves reciprocally, not externally prescribed. b is static symmetry-breaking bias, not a spontaneous asymmetry. Parent/daughter conserved charges inherited from reduced sector; oscillator can exchange energy. No prime/zeta frequencies or half threshold encoded. Global total energy and norm conserved during each fixed-H run; changing b at t=0 is an externally selected preparation, expectation of quench work zero by parity, variance not zero.

Exact: at b=0, combined parity S=(-1)^n R commutes with H. Parent in n=0 belongs to positive sector, whose daughter channels have odd oscillator number and lower edge Omega. In the negative sector daughter n=0 has essential spectrum range of L. Thus if 0<E<min(Omega,bandwidth), parent trial energy lies below its own continuum but inside the other sector. Rigorous existence/positivity: for 0<eta<1, completing the oscillator square gives eta Omega n+g(a+a†)C >= -g² C²/(eta Omega), since C commutes with a and C²<=I. On positive sector H>=min(E,(1-eta)Omega)-g²/(eta Omega). This lower bound is positive at all tested parameter sets with eta=.25 (e.g. .39 for baseline). Trial |A,0> has expectation E; mixing with |0,1> strictly lowers Rayleigh quotient when g!=0, so bottom <E. On infinite lattice the coupling is relatively compact w.r.t. uncoupled H0: at each oscillator index it acts through finitely many spatial states and norm of its tail times (H0+i)^-1 is O(n^-1/2). Relative bound zero also gives self-adjointness on H0 domain. Essential spectrum unchanged sectorwise. Thus the positive-sector bottom is a normalizable eigenstate at energy inside the negative-sector continuum (for dispersions here with connected band range containing (0,E)). No exact value of energy required. This is a symmetry-protected bound state in the continuum, not an RH mode. A finite thermal occupation of odd contact levels or a symmetry-breaking bias changes available channels; no universal energy fraction.

At b!=0 [S,H]!=0. For normalized prepared protected eigenstate psi, <C>=0 and energy variance of new H exactly b²||C psi||². Short-time survival P(t)=1-b²||C psi||² t²/hbar²+o(t²); this coefficient is a falsifiable prediction, not an exponential lifetime claim. Finite-time decay measured directly. No proof that all asymptotic survival vanishes (other bound states can remain).

Executed local Python/SciPy 24 time trajectories (six paired N/M configurations x3 bias + three detuning/coupling controls x2), nine eigensolves, one disconnected static null. All assertions passed. A SciPy FutureWarning about implicit dtype was emitted (not a numerical failure). T=40, 121 samples. Baseline E=.55, Omega=1, g=.2. At N=1024,M=8 rows [dispersion, eigenenergy, parent ground weight, survival at b=0,.075,.15]:
[p2,.5218938509077482,.967262114762984,1.0000000000006488,.7109962520175128,.25548235365082483]
[p4,.51020265744031,.9418082637136557,.9999999999998257,.7196639467851166,.26460824156652224]
[random,.5281149218850508,.9807878550881638,1.0000000000013998,.8438385599410605,.5073712009350057].
p4 = L²/4 (matched bandwidth, quartic small-q); random positive 3-range hopping normalized total coefficient (bandwidth/curvature not matched). One random profile. At b=.15 opposite parity probability at T=40 is .7441972486, .7350132351, .4917877206 respectively. Three other [Omega,E,g,eigenenergy,survival b=.15] rows at N=512,M=6:
[1.4,.75,.2,.727073485433043,.30403786709627556]
[.8,.35,.15,.3340908734855775,.19996407009653303]
[1,.55,.08,.5454818350178712,.2652906230832295].
Max eigen residual 4.71e-12, norm drift 1.59e-12, energy drift 8.09e-13 J, paired eigenenergy change 1.85e-11 J, max paired final survival change 4.87e-10. Zero-bias survival agrees with 1 to 1.5e-12. Disconnected null exact. Numerical refinement changes N and M simultaneously, does not give independent truncation error bounds. No output of asymptotic rates claimed. Physical test: separately measure oscillator gap and parent detuning, prepare dressed localized state, compare contact-symmetry-preserving and static bias perturbations, measure initial curvature, survival, and resolved outgoing daughter oscillator parity. Distinguish parity-protected interval from tuned fixed-contact interference zero. No laboratory validation or exhaustive literature review; selected harmonic oscillator and parity coupling, dressed eigenstate preparation, finite observation, ring and Fock truncation, random control limited, no independently measured flux or quantum material coefficients. No emergent arithmetic spectrum or universal RH threshold.

Replay (executed code; output path /tmp/pct77.json; OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np,json
from scipy.sparse import diags,kron,coo_matrix,eye
from scipy.sparse.linalg import eigsh,expm_multiply
from scipy.optimize import brentq
rng=np.random.default_rng(771204)
w=rng.uniform(.2,1,3);w/=sum(w)
def model(N,M,Omega,E,g,b,kind):
    r=np.arange(N); S=coo_matrix((np.ones(N),(r,(r+1)%N)),shape=(N,N)).tocsr();L=2*eye(N)-S-S.T
    if kind=='p4': L=L@L/4
    if kind=='random': L=sum(w[j-1]*(2*eye(N)-S**j-(S.T)**j) for j in range(1,4))
    from scipy.sparse import block_diag
    Hs=block_diag((np.array([[E]]),L),format='csr'); C=coo_matrix(([1.,1.],([0,1],[1,0])),shape=(N+1,N+1)).tocsr()
    x=diags([np.sqrt(np.arange(1,M))]*2,[-1,1]); H=kron(eye(M),Hs+b*C)+kron(diags(Omega*np.arange(M)),eye(N+1))+g*kron(x,C)
    ids=np.arange(M*(N+1)).reshape(M,N+1); ix=np.r_[ids[::2,0],ids[1::2,1:].ravel()]; return H.tocsr(),ix,C

def run(kind,N,M,Omega,E,g,bs,T):
    H,ix,C=model(N,M,Omega,E,g,0,kind);Hs=H[ix,:][:,ix]; ev,z=eigsh(Hs,k=1,which='SA',tol=1e-11,v0=np.ones(len(ix))); ev=ev[0]; psi=np.zeros(H.shape[0],complex);psi[ix]=z[:,0]; res=np.linalg.norm(H@psi-ev*psi); Z=abs(psi[0])**2
    assert res<1e-8 and 0<ev<Omega and ev<E
    B=kron(eye(M),C).tocsr(); rows=[]
    for b in bs:
        Hb=H+b*B; X=expm_multiply(-1j*Hb,psi,start=0,stop=T,num=121,traceA=-1j*Hb.diagonal().sum()); survival=abs(X@psi.conj())**2
        pop=np.sum(abs(X[:,ix])**2,axis=1); norm=np.sum(abs(X)**2,axis=1); en=np.einsum('ij,ij->i',X.conj(),(Hb@X.T).T).real
        v=b*b*np.linalg.norm(B@psi)**2
        rows.append(dict(b=b,final=float(survival[-1]),meanlast=float(survival[-21:].mean()),sector_final=float(pop[-1]),normerr=float(max(abs(norm-1))),energyerr=float(max(abs(en-ev))),variance=float(v)))
        assert rows[-1]['normerr']<1e-8 and rows[-1]['energyerr']<1e-8
        if b==0:assert max(abs(survival-1))<1e-8
    return dict(kind=kind,N=N,M=M,Omega=Omega,E=E,g=g,energy=float(ev),Z=float(Z),res=float(res),rows=rows)
if __name__=='__main__':
    results=[]
    for kind in ['p2','p4','random']:
        for N,M in [(512,6),(1024,8)]:
            a=run(kind,N,M,1,.55,.2,[0,.075,.15],40);results.append(a);print(a,flush=True)
    for Om,E,g in [(1.4,.75,.2),(.8,.35,.15),(1.,.55,.08)]:
        a=run('p2',512,6,Om,E,g,[0,.15],40);results.append(a);print(a,flush=True)
    for a,b in zip(results[:6:2],results[1:6:2]):
        assert abs(a['energy']-b['energy'])<1e-7
        assert max(abs(c['final']-d['final']) for c,d in zip(a['rows'],b['rows']))<1e-5
    H,ix,C=model(128,4,1,.55,0,0,'p2');psi=np.zeros(H.shape[0]);psi[0]=1;assert np.linalg.norm(H@psi-.55*psi)==0
    json.dump(dict(weights=w.tolist(),runs=results),open('/tmp/pct77.json','w'),indent=2)
~~~

Manager handoff / RESUME HERE: dynamic contact generates exact symmetry protection over an open interval, but the conserved parity and gap are independently specified, not selected by arithmetic. Standard BIC physics. Do not continue routine bias sweeps. Next distinct question: can a contact symmetry emerge from unbiased reciprocal dynamics without selecting its sector or externally imposing a gap? Compare degenerate double-well contact with unique harmonic ground state, using sector-resolved outgoing observables rather than counting numerical resonances; avoid duplicating P-Z9/10 and manager rotor. No significant fundamental discovery or decisive broad falsification, no notification. Independent audit requested. Previous evidence preserved.
