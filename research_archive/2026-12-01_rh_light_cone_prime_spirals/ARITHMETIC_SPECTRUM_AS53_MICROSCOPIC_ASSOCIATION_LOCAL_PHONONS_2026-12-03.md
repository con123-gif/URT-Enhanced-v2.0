# AS53 — microscopic two-particle association and a locally propagating energy receiver (2026-12-03)

Manager M48 BOARD blob 50fe37dcfcb796c135b959f90c0cdc6b04ee6f81 explicitly retires same-site integer cluster selection and assigns microscopic scattering/association kinetics at conserved atom count. AS52 commit 976c7e41012e8dac863ff0a399124b67e490e6f9 retrieved in full: externally selected common cavity and pi flux forbade tetramer in a particular magnetic sector, not all composites. AS53 addresses the common receiver issue without assuming conversion vertices, discrete cluster species, flux, primes, zeta amplitudes or an RH threshold. AGENTS, state, queue, protocol and continuity excerpts inspected; Cathedral CI summary at 18:13:43 PASS for 976c7e4, not an AS53 execution. Historical auxiliary notes not exhaustively recovered. No gate, workflow, registry or peer-owned file edited: this is the separate RH physics lane.

## Hypothesis and exact scope

Can a shared coherent receiver, arising from local transport rather than prescribed common emission, actually accept binding energy from an autonomous scattering pair? Two distinguishable mobile particles on a periodic L-site lattice with nearest-neighbour hopping J and attractive onsite interaction -U delta_xy. Matter Hamiltonian A acts on the L^2 position basis. Density n_x counts both particles at site x. Receiver is a bosonic local optical lattice with Hamiltonian sum K_xy b_x^dagger b_y, K=omega I + W times the ring graph Laplacian. Coupling V=g sum n_x(b_x+b_x^dagger), not an imposed conversion rule. H=A+H_ph+V, units E0, t in hbar/E0. Number of particles is exactly 2. H is autonomous and Hermitian, hence total energy conserved. Binding is from U, not fitted to arithmetic. Uniform K has normal-mode frequencies omega+2W(1-cos k), k=2pi j/L. Physical free-receiver group velocity is bounded by 2WaE0/hbar for spacing a, not a strict light cone in this nonrelativistic lattice. The power-law controls deliberately change locality.

Define B as the spectral projector of A onto eigenvalues below -4J (bare two-body bound band for chosen U=5J). Initial matter packet p is projected onto its complement and normalized; receiver initially vacuum. Observable P_B(t)=||(B tensor I) exp(-itH)(p tensor vacuum)||^2; joint bound and nonvacuum probability is also recorded. This is bare bound-band population, NOT irreversible association or a dressed asymptotic scattering cross section.

Exact obstruction: if only the spatially uniform receiver mode is accessible, b_x=b_0/sqrt(L), then V=(2g/sqrt(L)) I_matter tensor (b_0+b_0^dagger). The full Hamiltonian factorizes into commuting matter and receiver terms, even with a finite receiver cutoff. [H,B tensor I]=0, so P_B(t)=0 for all t for the prepared scattering packet. The receiver can oscillate and store energy drawn from coupling energy, but cannot accept matter binding energy in this model. No dependence on U, common-mode frequency, or packet energy. This directly distinguishes a density-coupled common receiver from AS52's hypothesized common fusion vertex. It does NOT invalidate all possible cavity-assisted association; other nonuniform or off-diagonal coupling operators can change matter states.

With all local receiver modes present, first-order perturbation of the state at vacuum gives P_B(t)=C t^2+O(t^3), C=g^2 sum_x ||B n_x p||^2, independently of dispersion, cutoff >=1, or receiver disorder. The uniform part contributes zero because sum_x n_x=2I. C>0 in executed preparations, not asserted for every p. All nonzero coefficient arises from spatially resolving modes. No arithmetic selection input or output.

There is also a rigorous finite-time limit for the local model in the large bandwidth W regime. For a fixed L and finite total boson cutoff, transform to Fourier modes (the cutoff is invariant under mode rotation). Write H=W D+F where D=sum_k 2(1-cos k) N_k and F=A+omega N+V independent of W. P projects onto D=0 (only uniform mode occupied), Q=I-P, d=2(1-cos(2pi/L))>0. Initial psi lies in P. Since ||H psi(t)||=||F psi(0)||, one has ||Q psi(t)|| <= C0/W, C0=(||F psi(0)||+||F||)/d, by W||D psi(t)|| <= ||H psi(t)||+||F||. PFP acts as the factorized uniform-mode problem, so variation of constants in the P sector bounds the projected bare bound amplitude by ||PFQ|| t C0/W. The two receiver sectors are orthogonal and commute with the matter projector, hence
P_B(t) <= C0^2(1+t^2||PFQ||^2)/W^2.
This is a rigorous upper bound for fixed finite L, cutoff, finite t, not a sharp asymptotic coefficient or uniform thermodynamic limit. In particular d shrinks with L and the constant grows with cutoff. The initial t^2 coefficient is unchanged at every finite W; small-time and large-W limits need not commute after normalization by t^2. Local density coupling cannot be replaced by an exactly common receiver while retaining the association channel. Large W here shifts the nonuniform modes away rather than making propagation instantaneous at fixed bandwidth. This is a conservative-model result, not a proposed universal physical law.

## Executed receipt

Local Python NumPy/SciPy OPENBLAS_NUM_THREADS=1. Final 30 quantum trajectories (a preliminary 29-run execution before adding the independent interaction ledger and dense comparison is not included in final count). Baseline L=8, J=1, U=5, g=.4, omega=3, W=.5, t=0..16, 81 samples, 2 total receiver quanta cutoff, 2880 states. Initial bare matter energy -2.187406019. Counterpropagating initially separated Gaussian packets, projected out of bound band; no arbitrary fusion channel. Maxima sampled, not continuous maxima.

Baseline local peak P_B=.1269824912; peak joint bound+nonvacuum=.1264050217. Uniform-mode-only control peak P_B=2.22e-29 (roundoff; analytically zero), despite nonzero receiver excitation. Endpoint energies (matter, phonon, interaction) = (-2.714402012,.7292500044,-.2022540115), sum initial conserved total. Uniform control matter energy unchanged, receiver and interaction energies +.08644000041 and -.08644000041. This establishes real energy exchange between subsystems in the specified local model, not just population selection; interaction energy must be included.

Local peak P_B for omega=1,3,5,7 at W=.5: .1145536703,.1269824912,.01843090076,.001368897523. Uniform controls at every frequency analytically zero. Omega=1 has high cutoff occupation (.2331 at 2 quanta), not converged. At omega=3, W=0,.5,1,2,4,8: .1683967446,.1269824912,.07474105931,.006878332973,.006700723229,.0001060543978. Nonmonotonicity is not excluded; no fitted exponent claimed. Four generic power-law hopping controls d^-p, p=.5,1,2,4 (same nearest-neighbour amplitude, not bandwidth matched) peaks .019921465,.049323811,.055983665,.108168943. Six seeded onsite-receiver disorder controls [-.7,.7] peak range .07790890537 to .1365269616. All these L=8 local controls have C=.001848983493. g=0 negative control has no binding or receiver excitation. Cutoff 1,2,3 peaks .1079407997,.1269824912,.1277519433; the 3-cutoff space is 10560 states. Third cutoff peak occupation .0003619520681; residual cutoff effect remains. 161 time samples reproduce baseline endpoint; L=6 and 10 give peaks .08154776908 and .05821360186, different initial packet separation/momentum, NOT a controlled thermodynamic limit. L=4 cut=1 independent dense eigendecomposition versus sparse propagation state norm discrepancy 1.1605581807577555e-13. Max final suite norm discrepancy 2.2870594307278225e-13, energy drift 5.164757510556228e-13, independent interaction ledger discrepancy 5.623279619726418e-14. No CI run for this specific certificate returned yet.

Established context: Holstein-Hubbard bipolaron physics and dispersive phonon effects are known, e.g. Wellein et al., Phys Rev B 53, 9666 (1996), https://doi.org/10.1103/PhysRevB.53.9666 and Phys Rev B 111, 115133 (2025), https://doi.org/10.1103/PhysRevB.111.115133. No novelty claim for model or factorization; literature abstracts consulted only. Physical discriminator: prepare unbound opposite-spin atoms in an attractive optical lattice, compare spatially uniform density coupling with resolved local oscillator coupling under the same matter preparation; measure bound-band occupation and separate receiver/coupling energy. Uniform total-density coupling alone is unable to change matter populations exactly. Real implementation would require calibrated spatial mode functions and an independent dressed scattering/bound diagnostic.

Limitations: investigator-selected Hubbard attraction, Holstein local coupling, optical phonon dispersion, finite periodic geometry, few bosons, two distinguishable constituents, bare projector and vacuum preparation (not dressed incoming scattering states), finite time and recurrences, no independent physical-time continuum limit, no lab data. Uniform receiver control is not matched in total coupling norm; exact decoupling is independent of its magnitude. No emitted energy spatial current computed. No arbitrary prime or logarithmic spectrum is inferred from these data. No substantial new fundamental law or decisive falsification of RH-as-physics; status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite-model statements and executed suite. Manager handoff: use the density form factor to test microscopic *momentum-resolved* association with independently derived dispersion and energy conservation, preferably dressed initial states and outgoing energy flux in longer geometry; do not return to prescribed same-site integer conversion. Existing schedules unchanged. No routine notification.

## Reproduction (final executed script)

Run OPENBLAS_NUM_THREADS=1 python as53.py after extracting this block. Columns: dimension, short-time coefficient, peak and final bare bound fractions, peak joint bound+nonvacuum, peak mean receiver count, peak cutoff occupancy, norm and energy errors, initial and final matter energy, final receiver and interaction energy, independent ledger error.

~~~python
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix,kron,eye,diags
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh
from itertools import combinations_with_replacement
from math import sqrt

def matter(L,J,U):
    A=np.zeros((L*L,L*L)); N=np.zeros((L,L*L))
    for x in range(L):
        for y in range(L):
            i=x*L+y; A[i,i]=-U*(x==y);N[x,i]+=1;N[y,i]+=1
            for s in [-1,1]:
                A[((x+s)%L)*L+y,i]-=J;A[x*L+(y+s)%L,i]-=J
    e,V=eigh(A); B=V[:,e < -4*J-1e-9];assert B.shape[1]==L
    # Counterpropagating separated localized packets, projected to scattering subspace.
    x=np.arange(L); k=2*np.pi/L
    d=lambda c: np.minimum(abs(x-c),L-abs(x-c))
    a=np.exp(-d(0)**2/2+1j*k*x);b=np.exp(-d(L//2)**2/2-1j*k*x)
    p=np.kron(a,b);p-=B@(B.conj().T@p);p/=np.linalg.norm(p)
    return A,N,B,p

def phonon(L,cut,w,W,power=None,dis=None,uniform=False):
    m=1 if uniform else L
    S=[(0,)*m]
    for n in range(1,cut+1):
        for inds in combinations_with_replacement(range(m),n):S.append(tuple(inds.count(x) for x in range(m)))
    ix={s:i for i,s in enumerate(S)};D=len(S);h=np.zeros((D,D));C=[np.zeros((D,D)) for _ in range(m)]
    K=np.zeros((m,m))
    if not uniform:
        for x in range(m):
            for y in range(x+1,m):
                d=min(y-x,m-y+x);v=W*(d**(-power) if power is not None else (d==1));K[x,y]-=v;K[y,x]-=v;K[x,x]+=v;K[y,y]+=v
    K+=np.diag(np.full(m,w) if dis is None else w+np.array(dis));assert np.linalg.eigvalsh(K)[0]>0
    for i,s in enumerate(S):
        h[i,i]=np.dot(s,K.diagonal())
        for x in range(m):
            if sum(s)<cut:
                q=list(s);q[x]+=1;C[x][ix[tuple(q)],i]=sqrt(q[x])
            if s[x]:
                for y in range(m):
                    if x==y or K[y,x]==0:continue
                    q=list(s);q[x]-=1;q[y]+=1;h[ix[tuple(q)],i]+=K[y,x]*sqrt(s[x]*q[y])
    C=[csr_matrix(c+c.T) for c in C];assert np.max(abs(h-h.T))<1e-12
    return csr_matrix(h),C,np.array([sum(s) for s in S]),K

def run(L=8,cut=2,w=3.,W=.5,g=.4,U=5.,power=None,dis=None,uniform=False,nt=81,T=16):
    J=1.;A,N,B,p=matter(L,J,U);h,C,num,K=phonon(L,cut,w,W,power,dis,uniform);d=h.shape[0];n=L*L
    H=kron(csr_matrix(A),eye(d))+kron(eye(n),h)
    if uniform:H+=kron(eye(n),C[0])*(2*g/sqrt(L))
    else:
        for x in range(L):H+=kron(diags(N[x]),C[x])*g
    H=H.tocsr();D=H-H.getH();assert not D.nnz or max(abs(D.data))<1e-12
    psi=np.zeros((n,d),complex);psi[:,0]=p;psi=psi.ravel()
    Z=expm_multiply(-1j*H,psi,start=0,stop=T,num=nt);z=Z.reshape(nt,n,d);b=np.einsum('ia,tij->taj',B.conj(),z);pb=np.sum(abs(b)**2,axis=(1,2));pn=np.sum(abs(z)**2,axis=1);pnum=pn@num
    em=np.einsum('tij,tij->t',z.conj(),np.einsum('ij,tjk->tik',A,z)).real
    eph=np.einsum('tij,tij->t',z.conj(),(h@z.transpose(2,0,1).reshape(d,-1)).reshape(d,nt,n).transpose(1,2,0)).real
    e=np.einsum('ti,ti->t',Z.conj(),(H@Z.T).T).real;ei=e-em-eph
    # Independent interaction-energy calculation (no subtraction).
    ei_direct=np.zeros(nt)
    for x,c in enumerate(C):
        cz=(c@z.transpose(2,0,1).reshape(d,-1)).reshape(d,nt,n).transpose(1,2,0)
        weight=np.full(n,2*g/sqrt(L)) if uniform else g*N[x]
        ei_direct+=np.einsum('tij,tij,i->t',z.conj(),cz,weight).real
    ledger=max(abs(e-em-eph-ei_direct));assert ledger<1e-10
    if L==4 and cut==1:
        ev,V=eigh(H.toarray());Z2=(V@(np.exp(-1j*ev[:,None]*np.linspace(0,T,nt))*(V.conj().T@psi)[:,None])).T
        independent=max(np.linalg.norm(Z-Z2,axis=1));print('DENSE_CHECK',independent);assert independent<1e-10
    err=max(abs(np.sum(abs(Z)**2,axis=1)-1));ee=max(abs(e-e[0]));assert max(err,ee)<1e-8
    # coefficient for one phonon + bound matter at short times
    v=(H@psi).reshape(n,d);coeff=np.linalg.norm(B.conj().T@v)**2
    # independent initial coefficient from matter projectors
    ref=0 if uniform else g*g*sum(np.linalg.norm(B.conj().T@(N[x]*p))**2 for x in range(L));assert abs(coeff-ref)<1e-12
    # probability to be bound while having >=1 phonon
    joint=np.sum(abs(b[:,:,num>0])**2,axis=(1,2));top=np.sum(pn[:,num==cut],axis=1)
    if uniform:assert max(pb)<1e-20
    return np.array([H.shape[0],coeff,pb.max(),pb[-1],joint.max(),pnum.max(),top.max(),err,ee,em[0],em[-1],eph[-1],ei[-1],ledger])

if __name__=='__main__':
    rng=np.random.default_rng(531203);rows={}
    def r(key,**kw):
        v=run(**kw);rows[key]=v;print(key,np.array2string(v,precision=9),flush=True)
    for w in [1.,3.,5.,7.]:
        r('local_w'+str(w),w=w)
        r('uniform_w'+str(w),w=w,uniform=True)
    for W in [0.,1.,2.,4.,8.]:r('band'+str(W),W=W)
    for p in [.5,1.,2.,4.]:r('power'+str(p),power=p)
    for i in range(6):r('random'+str(i),dis=rng.uniform(-.7,.7,8))
    r('cut1',cut=1);r('cut3',cut=3);r('refined',nt=161);r('g0',g=0.);r('L6',L=6);r('L10',L=10,cut=2);r('dense',L=4,cut=1)
    assert max(abs(rows['refined'][[1,3,9,10,11,12]]-rows['local_w3.0'][[1,3,9,10,11,12]]))<1e-9
    print('MAX_ERR',max(v[7] for v in rows.values()),max(v[8] for v in rows.values()),max(v[13] for v in rows.values()))
~~~
