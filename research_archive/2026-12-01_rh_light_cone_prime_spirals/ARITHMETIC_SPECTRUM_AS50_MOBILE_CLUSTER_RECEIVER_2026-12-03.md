# AS50 — autonomous mobile cluster formation with a local quantum receiver (2026-12-03)

Manager M45 BOARD.md blob a088d721c39111b6366867c563628f835d7b2157 (latest handoff: actual cluster formation and binding/transport ledger, not static clusters). AS49 commit 1d518b7c6215b0fc4754cd93963a024a65e04873 read in full: fixed two-constituent moving geometry destroys its prepared resonance; this run implements its next step. Root AGENTS, state/log/protocol/continuity excerpts and summary fetched; historical auxiliary records not exhaustively recovered. Separate Cathedral summary at 15:28:27 UTC reports FAIL, not an AS50 certificate. No changes to other lanes, queue, protected workflows or schedules.

## Hypothesis and model
Does autonomous formation plus reversible binding-energy emission select discrete cluster sizes independent of arithmetic inputs? Four conserved constituents on an open L-site chain. A cluster of n constituents occupies n contiguous sites with a distinct internal label; neighboring clusters can merge or split reversibly, emitting or absorbing one bosonic receiver quantum on the joining bond. Clusters translate by one site if excluded-volume constraints permit, amplitude -J/n. Receiver has onsite energies omega_b and nearest-neighbor hopping -W. Binding energy of a cluster is -B(n). Merge matrix element g sqrt(p_b+1), reverse its Hermitian conjugate. All channels are specified independently of primes, zeta and RH. E0, hbar/E0, lattice spacing set dimensions. Effective model rather than microscopic derivation; number of emitted quanta per merger is prescribed. The invariant Q=N_receiver+#clusters=4 restricts the basis, along with four conserved constituents. The full energy is the sum of binding, onsite receiver, matter translation, conversion and receiver hopping energies. Receiver number current is not an energy current: uniform onsite receiver energy times that current transports only its onsite energy component; full receiver energy includes hopping. No claim of a spatially resolved total energy flux.

## Exact scoped result
For real positive J,g and nonnegative W, conjugating by (-1)^(N_receiver) changes the positive merge/split elements to negative, leaving negative hopping elements unchanged. Thus all nonzero off-diagonal elements have the same sign. For a target at graph distance d from the initial state, the first nonzero transition coefficient of exp(-iHt) is (-i)^d (H^d)_{target,initial}/d!; every shortest-path contribution has the same sign in the conjugated basis. Diagonal energy terms cannot enter at this order. No reachable target is exactly forbidden by interference at all times; the coefficient is strictly nonzero independently of binding detunings. This does NOT exclude long-time suppression or other Hamiltonians with fluxes or sign frustration.

Initial monomers at sites 0,2,4,6. To reach a tetramer needs at least three merges (net change of cluster number) and three translations (initial occupied span seven sites, final span four; each translation can decrease the span by at most one, merges and receiver hopping leave span unchanged). Explicit path: move 0 to 1, merge with 2, translate dimer to 2..3, merge with 4, translate trimer to 3..5, merge with 6. Therefore graph distance 6. P_4(t)=C t^12+O(t^14), since real H yields even probability. The computed coefficient for J=.18,g=.35 is C=1.35751688e-11, identical across the diagonal and receiver-hopping controls, and positive by the preceding path argument. Physical time enters as (E0 t/hbar)^12. Composite size four is dynamically allowed, not merely a prepared static level. Zero mobility or zero conversion forbids ANY assembly for this initial condition. A time-resolved cluster detector plus bond-resolved receiver occupation measurements can test both the early exponent and the exact integrated number balance. This is a model-specific no-go for exact prime-only accessibility, not a law of nature or proof of RH.

## Executed receipt
Local container Python with NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Final run 15 physical configurations + one denser time-grid repeat (16 trajectories); preliminary 15 trajectories before local receiver diagnostics were added (not counted in final receipt). L=7,8,9; 1249,2485,4458 basis states. Three nonlinear generic power-law binding controls, six random binding/onsite receiver controls, zero matter mobility, zero conversion, zero receiver transport. All start as four separated monomers with vacuum receiver. Evolve to dimensionless time 18. Cluster fraction is fraction of constituents belonging to size n, not cluster count. For size 4 it equals the tetramer probability.

L=7,8,9 linear binding peak fractions for n=2,3,4 respectively:
7: .40794221,.24623819,.12121722
8: .39157083,.23600450,.06237514
9: .38873022,.18440836,.05461217
At L=8 final fractions n=1..4: .39227261,.30934775,.23600450,.06237514; mean emitted count 1.43516625. Binding energy -1.72219951, onsite receiver energy +1.72219951, other energy expectations zero in this sampled matched linear case (not asserted universal). Power exponents .5,1.5,2 give peak tetramer .09309029,.01562635,.000233006; random controls peak .05859358 to .10124485. Zero receiver hopping reduces final mean emitted count to 1.11802847 and peak tetramer to .03684555, but does not forbid the composite. Max instantaneous receiver number current across any internal cut .05797312 at L=8 linear; zero in no-transport control. Max across random controls .08579678. Define F_b=<n_b>; its derivative from Hamiltonian equals local conversion source plus divergence of number current from receiver hopping (the other terms commute with n_b). Numerically check independent rate calculations at all sampled times; cut flux is negative cumulative transport derivative, not an independent energy flux measurement. Max errors: norm 3.77475828e-15, total energy drift 1.10606959e-15, energy component sum vs total 1.21999080e-14, merger/receiver count 6.66133815e-16, local receiver rate balance 6.93889390e-17, total transport number conservation 7.63278329e-17. Time-grid refinement endpoint difference 2.22044605e-16; same solver, not independent propagation certification. No CI/lab validation.

Limitations: cluster labels and a single-quantum merge rule were investigator-selected; no derived microscopic binding law, hard rods in 1D, finite closed receiver and at most four constituents, no strict relativistic causality, no thermodynamic or asymptotic prime statistic, no zeta frequency match, no independently calibrated material. No claimed arithmetic or logarithmic spectrum. The earliest accessibility theorem only covers same-sign hopping. Next distinct test: introduce independently physical exchange phase or magnetic flux on a mobile multi-cluster graph, and derive whether interference can remove composite channels without eliminating prime channels, including a gauge-invariant cycle measurement and unfrustrated/random controls; compare previous AS43 caging to avoid repeating static cages. Manager audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for same-sign model theorem and local certificate; retire as universal arithmetic selector, not broader RH hypothesis. No substantial discovery or decisive broad falsification; no user notification.

## Reproduction (final executed code)
Run with OPENBLAS_NUM_THREADS=1 python as50.py. Output columns: dimension; 4 peak fractions; 4 final fractions; mean receiver count; 5 energy terms; max current; minimum order; coefficient; 6 error measures.

~~~python
import numpy as np
from itertools import combinations,product
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from functools import lru_cache
from math import sqrt
rng=np.random.default_rng(501203)
# Open chain: cluster intervals (start,length); occupancy of four constituents.
@lru_cache(None)
def matter(L):
    ans=[]
    for sites in combinations(range(L),4):
        for mask in range(8):
            c=[(sites[0],1)];valid=True
            for j in range(1,4):
                if (mask>>(j-1))&1:
                    if sites[j]!=sites[j-1]+1:valid=False;break
                    a,n=c[-1];c[-1]=(a,n+1)
                else:c.append((sites[j],1))
            if valid:ans.append(tuple(c))
    return tuple(ans)
@lru_cache(None)
def phonons(L,n):
    if L==1:return ((n,),)
    return tuple((k,)+x for k in range(n+1) for x in phonons(L-1,n-k))
@lru_cache(None)
def basis(L):return tuple((c,p) for c in matter(L) for p in phonons(L-1,4-len(c)))
def run(L,B,omega,g=.35,J=.18,T=18.,nt=91,W=.55):
    S=basis(L); index={s:i for i,s in enumerate(S)}; N=len(S)
    rows=[];cols=[];vals=[];classes=[];ledger=np.zeros((2,N));count=np.zeros((4,N));pos=np.zeros((L-1,N))
    def add(i,j,v,k):rows.append(i);cols.append(j);vals.append(v);classes.append(k)
    for i,(c,p) in enumerate(S):
        ledger[:,i]=[-sum(B[n] for a,n in c),np.dot(omega,p)]
        for a,n in c:count[n-1,i]+=n/4
        pos[:,i]=p
        for k in range(2):add(i,i,ledger[k,i],k)
        occupied={x for a,n in c for x in range(a,a+n)}
        for j,(a,n) in enumerate(c):
            own=set(range(a,a+n))
            for d in [-1,1]:
                target=set(range(a+d,a+d+n))
                if min(target)<0 or max(target)>=L or (target-own)&occupied:continue
                cc=tuple(sorted(c[:j]+c[j+1:]+((a+d,n),)))
                add(index[cc,p],i,-J/n,2)
            if j+1<len(c):
                b,m=c[j+1]
                if b==a+n:
                    pp=list(p);pp[b-1]+=1
                    cc=c[:j]+((a,n+m),)+c[j+2:]
                    k=index[cc,tuple(pp)];v=g*sqrt(pp[b-1]);add(k,i,v,3);add(i,k,v,3)
        for b in range(L-1):
            if p[b]==0:continue
            for d in [-1,1]:
                q=b+d
                if not 0<=q<L-1:continue
                pp=list(p);pp[b]-=1;pp[q]+=1
                add(index[c,tuple(pp)],i,-W*sqrt(p[b]*(p[q]+1)),4)
    rows=np.array(rows);cols=np.array(cols);vals=np.array(vals);classes=np.array(classes)
    parts=[]
    for k in range(5):
        m=classes==k;parts.append(coo_matrix((vals[m],(rows[m],cols[m])),shape=(N,N)).tocsr())
    H=sum(parts);D=H-H.T;assert not D.nnz or max(abs(D.data))<1e-13
    assert np.max(abs(count.sum(0)-1))==0
    assert all(sum(p)==4-len(c) for c,p in S)
    c=tuple((a,1) for a in [0,2,4,6]);v=np.zeros(N);v[index[c,(0,)*(L-1)]]=1
    Z=expm_multiply(-1j*H,v,start=0,stop=T,num=nt);P=abs(Z)**2
    C=P@count.T;F=P@pos.T;E=np.array([np.einsum('ti,ti->t',Z.conj(),(h@Z.T).T).real for h in parts]).T
    energy=np.einsum('ti,ti->t',Z.conj(),(H@Z.T).T).real
    mergers=4*(C@np.array([0,1/2,2/3,3/4]))
    err=[max(abs(P.sum(1)-1)),max(abs(energy-energy[0])),max(abs(E.sum(1)-energy)),max(abs(F.sum(1)-mergers))]
    assert max(err)<1e-9
    def rate(h):return (2*np.imag(Z.conj()*(h@Z.T).T))@pos.T
    dF=rate(H);source=rate(parts[3]);transport=rate(parts[4]);cut=-np.cumsum(transport,axis=1)[:,:-1]
    err.append(np.max(abs(dF-source-transport)));err.append(np.max(abs(transport.sum(1))))
    off=H-parts[0]-parts[1];target=count[3]>0;vec=v.copy();order=-1;coef=0.
    for k in range(1,15):
        vec=off@vec/k
        if np.linalg.norm(vec[target])>0:
            order=k;coef=np.dot(vec[target],vec[target]);break
    if J*g>0:assert order>0 and coef>0
    assert max(err)<1e-9
    return np.r_[N,C.max(0),C[-1],F[-1].sum(),E[-1],np.max(abs(cut)),order,coef,err]
if __name__=='__main__':
    n=np.arange(5);cases=[]
    for L in [7,8,9]:cases.append((f'linear{L}',L,1.2*np.maximum(n-1,0),np.full(L-1,1.2),.35,.18))
    for r in [.5,1.5,2.]:cases.append((f'power{r}',8,1.2*np.maximum(n-1,0)**r,np.full(7,1.2),.35,.18))
    for i in range(6):cases.append((f'random{i}',8,np.r_[0,0,np.cumsum(rng.uniform(.6,1.8,3))],rng.uniform(.8,1.6,7),.35,.18))
    cases += [('immobile',8,1.2*np.maximum(n-1,0),np.full(7,1.2),.35,0.),('no_conversion',8,1.2*np.maximum(n-1,0),np.full(7,1.2),0.,.18)]
    R={}
    for name,*args in cases:
        x=run(*args);R[name]=x;print(name,np.array2string(x,precision=8),flush=True)
    x=run(*cases[1][1:],W=0.);print('no photon transport',np.array2string(x,precision=8),flush=True);R['no_photon_transport']=x;assert x[15]==0
    fine=run(*cases[1][1:],nt=181);print('fine endpoint max difference',max(abs(fine[5:15]-R['linear8'][5:15])),flush=True)
    print('max errors',np.max(np.array(list(R.values()))[:,-6:],axis=0))
    assert max(abs(fine[5:15]-R['linear8'][5:15]))<1e-9
~~~
