# T1 / R1-CONTACT-CURV — Exact path-average contact certificate and finite-coupling Gauss recoil

Run 2026-12-12T093128Z UTC. Candidate mathematics and model calculations for manager/M1 and Exact Certification; not a physical gate closure, not a notification candidate. No experimental inputs, fitted gains, temperature, Delta, target coupling, RH files or schedule edits.

## Provenance and scope

Manager handoff 20261212T091142Z REPORT blob 92c7ba20de3a05a41f5ad850d0fc8664c4af080e (R1-CONTACT-CURV: owner T1, checker M1; independent support, full Gram, dynamic gauge); prior R1 081327Z 35c445a5a3ca237c16adcbd67a58a52895ae22a7. Current original STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, PROGRAMME fdc9292ae1d6697ffff10ac0149c028e0335814f and ARF registry f777a4c9a7efccf274a2d9a72175c7632774f8fd consulted. Prior own 083435Z report blob 026e17d7bb3c54eb8342ca4bae0f02dc4637dab2, commit a9b19e75550cea6c378c1eee741166e90ea50aee; matched latest private checkpoint by Library title search. V1 090956Z 88c744a71b09881f26410da389858adb2a00536c (exact moment Gram, diamond/character support); J1 085711Z 3c6010d8e2b843b74da5b0736f575f986bcf3466 (rank-safe gauge Hamiltonian, positive externally chosen rotor inertia); S1 090858Z be1bbfb206a398f2881f60209c18414a2248fa53 (Gauss cycle). Read 9 Dec manager contact all-N kernel and N>=94 sufficient second-order local bound, report blob 880c6d6fda1a4e1dcb99804b9e0ee0f628b68c69, commit 577caf647ecdea5653b38cff5634710ed1ff1f21. Previously inspected seven Dec8 private packages and Dec9 excitation/clocks report and replay, retained local inputs unchanged; this calculation reuses the public native action and latest handoffs rather than republishing private sources.

Original native source path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Replay executes geometry prefix only excluding Delta/eta assignments. Full joint 190 cochains 50 vertices, 90 edges, 50 faces; 360 actual incidence links, 180 oriented diamonds, four explicit star joins between solid roots, cycle rank175, root 0. The native 24-clock and 64 histories are not replaced: this ticket strips the clock and equalizes channel gains as in prior local contact, selects only active 4+4 projected history modes and fixed stiffness-2 quintet. The local U(1) completion, star joins/root, independent uniform shortest-path averaging, bosonic quantization, identification of static stiffness with Hamiltonian, and unit electric kinetic coefficient are explicit conditional extensions, not uniquely derived native laws. No substitute for the native v61 charge/curvature or the all-five interconfiguration dynamics; the band is defined on the common full geometry, not a new disconnected physical lattice.

## 1. Pair map and independent proof of generic lifting

Construct exact dodeca vertex adjacency Laplacian from native signed incidence, nullspace at stiffness 2 over Q. Five rows [1,2,3,9,13] have determinant 1 in returned rational basis; full native vertex stiffness residual 1.03e-15. As in manager's geometric argument the quintet is orthogonal to constants/dipoles so native bridge annihilates it. Whiten the five columns for numerical spectra. Construct both hidden quartet projections rationally: P_h=I-C(C^TC)^(-1)C^T, P3=P_h(5I-L_f)/2, P5=P_h(L_f-3I)/2. Check exact idempotence and trace4. Use original vertex portal X=C Plinear and reconstruct X independently from normalized Platonic vertex alphabets (1,phi,phi^-1 etc.), degree1 + traceless degree2 moments, inverse square root of the exact V1 8x8 moment Gram (three 2x2 blocks and two scalar blocks). Interval computations of every coefficient P_s(X_i X_j), for all 210 dodeca site pairs and both s, exclude zero in at least one component; conservative displayed lower magnitudes >0.000142806 and >0.01056989 respectively. Exact V1 moment Gram is a premise of the interval coefficient enclosure; direct 50-digit interval moment sums cross-check it, not a new symbolic proof of that Gram.

At each vertex choose independently one of its shortest root paths. In reference-tree gauge, q_i is the conjugate path phase relative to the reference (unit phase). Original shortest path counts on the five independent rows are 5,5,21,21,21. Distinct simple paths give distinct signed incidence path vectors: the difference is a nonzero cycle; vanishing cotree entries would leave a cycle supported by a tree, impossible. Therefore outside a finite union of proper character-equality subtori, at least three q_i values are distinct at each selected row. This argument is independent of sampled phases.

For symmetric pair tensor b, A(q)b=P_h sum_ij q_i q_j X_i X_j b(W_i,W_j), with normalization equivalently implemented by Fpair and isometric Bpair. If the full independent path ensemble Gram E[A†A] has a null vector, each path choice gives zero. Fix unchosen endpoint phases; multivariate tensor-product interpolation at three distinct nodes per each chosen endpoint forces each degree2 coefficient involving two chosen endpoints to vanish. The diagonal/off-diagonal projected X products are nonzero, so b vanishes on all ten off-diagonals and five diagonals of a basis. Thus b=0. Positive weights for both hidden quartets do not change this kernel. This reproduces and strengthens the manager theorem on the same prescribed independent measure; does not cover the common-parent correlated law.

Static eliminated-history operator V(A)=G(A)/4−Abar(A)† H_h^(-1) Abar(A)/2, G=E A†A, H_h=18 P3+16 P5. Jensen gives V>=7G/32. At generic phases V>0. In the all-N pair lift, V_N>=binom(N,2)lambda_min(V(A)) pointwise on pure N matter boson sector for N>=2. If a gauge-entangled L² wavefunction were annihilated by this multiplication form, it would vanish almost everywhere by positivity. In particular the original flat-polarization dark state cannot remain an exact zero-contact kernel even when entangled with compact rotors in this measure. This is a statement about contact, not the full relative ground energy/eigenvectors for arbitrary additional terms. At flat gauge original connected-contact theorem remains: two-pair rank8 nullity7, N>=4 nullity2, both circular states; earlier N>=94 sufficient literal-order second-order bound not invalidated because it has a different scope.

## 2. Exact Haar contraction and quantitative rational certificate

Enumerate actual shortest paths and express relative holonomies as integer vectors in 175 cotree characters. For sites i<=j, q_i q_j exponent distribution is the convolution of the two path-count histograms for i!=j and twice the exponent of the SAME path if i=j. There are 24,109 distinct monomial-character counts summed over 210 pairs. For G_{ab}, first cancel shared endpoints between monomials a,b before averaging; the remaining independent signed powers have two character histograms D,E, denominators d,e. Their Haar overlap is exactly sum_x D[x]E[x]/(de). For Abar†Abar use independent histograms even for shared endpoints; these are different observables. Code computes every entry. Numerical eigenvalues: full G integrated Haar min 0.01631532688759, coherent mean Gram min 0.00048235871960. Integrated V min/max 0.00405425845855 / 0.01041719540110; compression onto former seven-dimensional flat dark min/max 0.00414673776375 / 0.00691875976080. Exact full average at diagnostic fixed curved phase amplitudes .01,.1,1 (seed for replay only, not fitting): min 3.5786e-7,3.5751e-5,.00225610; flat numerical zero.

Independent quantitative certificate: use unnormalized rational W columns, symmetric pair coordinates R_{ij,kl}=W_ik W_jl+1_(k!=l)W_il W_jk (k<=l); physical inner metric R^T diag(1+1_(i!=j)) R. Use raw F columns (1+1_(i!=j)) P_s(X_i X_j) (40 components). Round interval-enclosed F to dyadic denominator D=2^40; verify all residual intervals contained in [-1,1] after scaling. Floor every exact Haar count quotient at same denominator. If f=max |Fhat| and eps=1/D, each site-block Gram entry error <=40(2 f eps+eps²+f² eps); spectral norm <=210 times this, exact rational error 153061344566417797506793125/83076749736557242056487941267521536 (~1.84241e-9). Form rational approximate R^T(Hhat o Fhat^T Fhat)R less physical metric/100 and error*R^T R. All 15 exact rational LDL pivots strictly positive. Hence integrated G>0.01 I in physical Sym² metric, and integrated V>7/3200 I. This is a certified conservative mathematical bound with V1 exact moment Gram premise, not a physical coupling or a pointwise uniform gap (flat points exist). The two integral measures are retained separately. It establishes a meaningful contact candidate which acts on all former flat dark tensors, not an empirical alpha or hidden bias.

## 3. Finite coupling with explicitly quantized charge strings and recoil

Actual selected 4-cycle from full incidence graph, first shortest cotree cycle used by endpoint paths under a fixed ordering, axis index 59, link (68,94), flux vector C in small signed link list [(126,-1),(128,1),(192,-1),(196,1)], ||C||²=4, div C=0. Reference strings F_i satisfy div F_i=e_i−e_root; charge-2 background at root for N=2. Matter pair electric field F_i+F_j+m C; hidden history charge2 at root gives m C. E=||field||²/2 in chosen model units (not an electric coefficient inferred from physical coupling). Compress exact diagonal site-flux energies to reference-dressed quintet; do NOT replace by m² alone. Integrate all other cycle angles against their constant Fourier vacuum, a Galerkin subspace, not freezing their link angles. Fourier coefficients of potential from the same full 175-cycle uniform path measure: group histograms on other-coordinate keys, subtract selected exponents. All surviving contact/source harmonics |k|<=2. Native twisted incidence stiffness and path-averaged bridge projected to quintet give one-body K1, also Fourier harmonics; positive by original squares and bridge average. The included finite-coupling block per m is

    [ dGamma(K1)+G/4, −Abar†/sqrt(2) ; −Abar/sqrt(2), H_h ] + electric kinetic.

This is an explicit charge-conserving stiffness-as-Hamiltonian hypothesis chosen to reproduce the static Schur form at zero electric recoil. It is not the literal or normal-ordered RWA oscillator Hamiltonian from 9 Dec and makes no claim about their one-particle self-energy ordering at N>=94. With finite H_h and electric kinetic, dynamically evolving hidden states instead of minimizing them includes virtual recoil. At central m=0 compare S0=B† diag(18,16)^(-1)B to Sg=B† diag(18+2m²,16+2m²)^(-1)B; S0−Sg>=0 by operator order. Central projected Sg trace separated by P3/P5 is 0.001022350462 / 0.000310408303, full 0.001332758765; eig range 3.98827e-9 to 0.000584492095. This is polarization-dependent static (energy argument 0) self-energy of specified block; for general E use actual Schur (H_hidden−E)^(-1) only off its spectrum. The full finite block diagonalization includes energy dependence. No desired ratio included.

N=2 truncation |m|<=4,8,12: first two Ritz energies 13.39060570207 and 13.53471406881 stable to displayed precision. Exterior exact site kinetic floor 40,136,296, coupling norm (numeric) .0618894. For block A finite compression, coupling B, exterior D>=e_ext from nonnegative potential and exact kinetic floor, min-max/Schur bound lambda_j^R−||B||²/(e_ext−lambda_max^R) <= lambda_j <= lambda_j^R for reported j below e_ext. At R=12 lower-error estimate 1.36e-5; exterior kinetic floor is exact but norms and eigenspectra are floating computations rather than interval-certified. No controlled truncation of other 174 directions or full matter band. Coherent unitary trajectories from flat dark, flat bright and curved Haar min initial states preserve norm and energy, yet produce different history populations, cycle-index entropy, matter/retained-cycle entanglement. At t=4, P3/P5 masses for flat dark .000189837/.000116303, flat bright .000377515/.000840868, curved min .000126305/.000535268. Global von Neumann entropy remains zero; neither cycle-index entropy (not entire electric field entropy) nor entanglement is irreversible production.

## 4. Tractable finite occupation N=4 and term ablation

Use n_p+2 n_h=4 with n_p=4,2,0 and n_h=0,1,2 respectively; 70+120+36=226 internal states per m. For normalized mode pair annihilators B_a=a_i a_j/sqrt(1+delta_ij), lift G/4 by sum B_a†G_ab B_b/4 and conversion by sum -b_s† Abar_sa B_a/sqrt(2)+h.c. The Fock normalization test gives sum B_a† B_a=n_p(n_p−1)/2. Hidden oscillator dGamma(H_h). In the common Gauss model use electric field sum_i F_i n_i +m C; its square lifts exactly via one-body |F_i|²/2+m F_i·C and two-body F_i·F_j (including i=j on unordered pair diagonal). Code compresses each term to W and uses all three charge sectors; compensating root charge −4 and hidden charges at root. It does not hold n_p fixed while converting pairs. Completing hidden square proves potential nonnegative at all A by Jensen, plus K1>=0. This allows exterior E floor before site-to-band compression.

Isolated flat H−2N is sum of shifted hidden squares with positive d_s−4 (14,12) and pair gram coefficients 1/4−1/[2(d_s−4)]>0. Thus exact lower energy 2N attained only iff all native flat A0 B annihilate matter tensor and hidden occupation is zero (square then b_s annihilator). For N>=4 the proved original kernel therefore gives exactly two ground states in this particular finite-coupling *flat* extension, including N>=94; higher-N literal ordering theorem is not imported to this Hamiltonian. N=4 directly reproduces energies 8,8,8.000482346878... . Curvature/route averaging and strings change comparison dramatically. Full one-axis R=12 dimension5650 eigen first four 29.38934207640443, 29.38997113624275, 29.39025943617972, 29.39044932107095. Lowest two gap .00062905984; site-before-compression exterior minimum =274 over all 0/2/4-site charge distributions, induced row/column norm estimate .23875388577, block lower-error ~.00023317529, smaller than observed first gap. Numerical convergence from R2,R4,R12, residuals and bound formula support a nondegenerate lowest eigenvalue in this one-axis model only. Full rigorous interval eigenspectrum/norm recheck requested; the reported numerical norm upper is not outward-rounded. Ground hidden occupation probabilities (n_h=0,1,2) ~.000177400,.999482350,.000340250. Large charge-string cost favors converting into rooted histories in this model, distinct from dilute N2 ground. Not a physical abundance.

Ablation R2 with same background: drop both contact and conversion, ground ~29.3843793478 at least fourfold numerically; keep ensemble contact but omit conversion, low near 29.3913758455 repeated (degenerate eigsh may not enumerate entire multiplicity); restore conversion, clear split. Drop stiffness only, ground ~21.0046493982 and different spectrum. Hence phase-dependent virtual conversion/self-energy can split a remaining hidden polarization multiplet; these levels are not adiabatically tracked descendants of the two original *pure matter* flat dark states. Distinct mechanism beyond a fixed-curvature contact proof. Before any physical claim need restore native kinetic, gauge inertia and all clocks, and track all modes/occupations along a defined interpolation.

## 5. Clock using the same N=2 compact Hamiltonian

Define explicit rank-one projective readout basis = retained cycle index and whitened mode/history coordinates (not proven physical instrument); U(tau)=exp(-i tau H). Real symmetric H => U symmetric, P_ji=|U_ji|² doubly stochastic, uniform invariant and reversible exactly at all tau. Stationary event activity A_tau=(1−Tr P/d)/tau, entropy production sum_ij pi_iP_ji log(pi_iP_ji/(pi_jP_ij))=0 by symmetry. At R4 d=207 and tau .125,.5,1,2, activity .13085953,.39829282,.41587167,.24251635 per model time. Stationary reversible directed pair→P3 versus pair→P5 event ratio 3.65461668,2.99654763,1.69065261,.95494266 respectively; reverse *within each channel* exactly equals forward, not a nonequilibrium bias; frequency of events and mean entropy production do not determine each other. No uniqueness/physical ergodicity claim about rank-one instrument. From former dark preparation after 32 repeated measurements, entropy gain .247856,.680294,.842998,.957436 nats; disturbance differs from closed unitary evolution, not autonomous bath. On eigenstate ground with one coarse sector measurement then second, marginal is disturbed: L1 changes 8.91e-5 to .00134; apparent P3 vs P5 and directional asymmetries depend on tau. Do not treat resulting transient joint record as stationary flux or thermal entropy. Same state and Hamiltonian provide event count, reduced entropy, and energy balance; physical second, area scaling and KMS state remain open. No observational claim. New gap T1-CLOCK-INSTR owner T1/checker V1, input native clock/physical instrument; next test independently derive measurement via native 24-clock unitary plus actual histories, compute stationary event joint law with conservation; closure rate and entropy per physically calibrated tick in one shared state; then area scaling not assumed.

## 6. Handoff and next reproducible repair

R1-CONTACT-CURV owner T1 checker M1/V1: (1) verify exact rational Haar bound and independent support in separate implementation; (2) use exact Fourier sparse hopping graph on all 175 cycles, expand retained subspace by orbit of nonzero source and stiffness harmonics, use exact exterior kinetic lower via Gram of fundamental cycles after physical charge strings, Schur norm bound, retain full matter band and history dimensions; (3) replace stiffness-as-H and chosen rotor inertia by derived oscillator canonical kinetic and actual polarization self-energies with native temporal holonomy; compare N4 branch and prove finite coupling all-N limit or state scope. Closure needs controlled full Hamiltonian energy / dark-space comparison without chosen gauge coefficient or path law. R1-PATH-MOMENTS owner J1 checker V1; compare correlated parent tree moments, independent law and coherent mean on same certificate, no path choice from observed targets. T2 remains rotated behind manager's explicit contact pickup; background cosmology/dark sector not touched this run, prior look-elsewhere and P/8 distinctions retained. No alpha, Delta, matter mass, horizon coefficient or physical population identified. Manager should independently reproduce before any external notification.

Research execution: start 09:31:28 UTC; geometry/census, interval and exact Fourier proof, five executable constructions and actual calculations through 09:41:07; proof/assembly continued thereafter. Wall chronology covers >=10 minutes including derivation/review; active CPU and human-equivalent active duration not independently metered; computation completion alone was ~579 s, mark honestly as short of 600s if using that proxy. No idle padding. No user-directed update.

## Reproduction instructions

Use Python 3 (numpy, scipy, sympy, mpmath). Save each code block below to its named file. Download pinned public NOV7 source above as nov7.py; replay checks SHA256. From directory containing scripts and source run, in this order:

    OPENBLAS_NUM_THREADS=1 python -u entropy_contact_routes.py nov7.py
    OPENBLAS_NUM_THREADS=1 python -u entropy_contact_haar_certificate.py nov7.py
    OPENBLAS_NUM_THREADS=1 python -u entropy_contact_gauge_recoil.py nov7.py
    OPENBLAS_NUM_THREADS=1 python -u entropy_contact_n4.py nov7.py
    OPENBLAS_NUM_THREADS=1 python -u entropy_contact_clock.py nov7.py

The original helper is included for self-contained reproduction of the shared incidence prefix. Outputs are captured below; software rounding and degeneracy may vary; rational LDL certificate exact conditional on source moment formula. 


### entropy_full190_gauge.py

```python
#!/usr/bin/env python3
"""Native full 190 incidence graph, compact Gauss routing, and clock discriminators.
Requires pinned original NOV7 source argv[1]; execute its geometry prefix only.
The alternative Hamiltonian interpretations D, D^2, K are declared, not native time.
"""
import sys,hashlib
from pathlib import Path
from collections import deque,defaultdict,Counter
from fractions import Fraction as Fr
from itertools import product
from math import sqrt
import numpy as np
from scipy.linalg import eigh
from scipy.stats import qmc
path=Path(sys.argv[1]);raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd"
s={};exec("\n".join(l for l in raw.decode().split("# Original six-bit")[0].splitlines()
                   if not l.startswith(("Delta=","eta="))),s)
g=s["geom"];D0=s["D"].astype(int);C=s["Cbridge"];n=190
deg=np.zeros(n,int);solid=np.zeros(n,int);roots=[]
blocks=[]
for j,(name,h) in enumerate(g.items()):
    o=h["offset"];v,e,f=h["V"],h["E"],h["F"];roots.append(o)
    deg[o+v:o+v+e]=1;deg[o+v+e:o+v+e+f]=2
    solid[o:o+v+e+f]=j
    blocks.append((o,v,e,f))
assert np.bincount(deg).tolist()==[50,90,50]
links=[(i,j) for i in range(n) for j in range(i+1,n) if D0[i,j]]
assert len(links)==360
# Four explicit tree joins, carry gauge paths but no incidence spring.
links += [(roots[0],i) for i in roots[1:]]
assert len(links)==364
lookup={e:i for i,e in enumerate(links)}
div=np.zeros((n,len(links)),int)
for l,(i,j) in enumerate(links):
    div[i,l]=1;div[j,l]=-1
def route(i,j): # source j -> destination i; phase lambda_i-lambda_j
    l=lookup[tuple(sorted((i,j)))]
    return (l+1) if i<j else -(l+1)
def vector(path):
    z=np.zeros(len(links),int)
    for tok in path:z[abs(tok)-1]+=1 if tok>0 else -1
    return z
def token_key(path):
    c=Counter()
    for tok in path:c[abs(tok)-1]+=1 if tok>0 else -1
    return tuple(sorted((k,v) for k,v in c.items() if v))
def path_div(key):
    a=np.zeros(n,int)
    for l,v in key:a+=v*div[:,l]
    return a
F=[];fsol=[];corner=[]
for j,(o,nv,ne,nf) in enumerate(blocks):
    for a in range(o,o+nv):
        for b in range(o+nv+ne,o+nv+ne+nf):
            mids=np.flatnonzero(D0[a,:]*D0[:,b])
            if not len(mids):continue
            assert len(mids)==2
            i,k=mids
            assert D0[a,i]*D0[i,b]==-D0[a,k]*D0[k,b]
            key=[route(a,i),route(i,b),-route(a,k),-route(k,b)]
            f0=vector(key);assert not np.any(div@f0) and f0@f0==4
            F.append(f0);fsol.append(j);corner.append((a,b))
F=np.array(F);fsol=np.array(fsol)
assert F.shape==(180,364) and np.bincount(fsol).tolist()==[12,24,24,60,60]
assert np.all(np.count_nonzero(F,axis=0)[:360]==2)
# Consistently orient each diamond surface; each graph incidence edge
# receives two opposite diamond incidences. Tree joins no flux.
sg=np.zeros(180,int)
for j in range(5):
    st=int(np.flatnonzero(fsol==j)[0]);sg[st]=1;q=[st]
    for a in q:
        for l in np.flatnonzero(F[a]):
            b=next(b for b in np.flatnonzero(F[:,l]) if b!=a)
            v=-sg[a]*F[a,l]*F[b,l]
            if not sg[b]:sg[b]=v;q.append(b)
            else:assert sg[b]==v
assert np.all(sg)
F=F*sg[:,None];assert np.all(F.sum(0)==0)
Ld=F@F.T
assert np.all(np.diag(Ld)==4) and np.all(Ld.sum(0)==0) and np.max(Ld-np.diag(np.diag(Ld)))<=0
assert np.count_nonzero(Ld<0)==720
print("native 190,364 links,180 oriented diamonds, cycle rank175, per solid",np.bincount(fsol).tolist(),
      "dual graph degree-four; all exact corner cancellation at flat")
for j in range(5):
    a=np.flatnonzero(fsol==j);w=np.linalg.eigvalsh(Ld[np.ix_(a,a)])
    assert sum(abs(w)<1e-9)==1
    print("diamond dual per solid",j,"size",len(a),"spectral gap",w[1],"max",w[-1])
assert int(np.trace(D0@D0))==720 and int(np.trace(np.linalg.matrix_power(D0,4)))==3456
print("Haar trace D^4",3456+4*2*180,"flat",3456)

# Two declared spanning-tree routes for original bridge C.
adj=[[] for _ in range(n)]
for i,j in links:adj[i].append(j);adj[j].append(i)
def tree(reverse):
    parent={0:None};q=[0]
    for i in q:
        for j in sorted(adj[i],reverse=reverse):
            if j not in parent:parent[j]=i;q.append(j)
    assert len(parent)==n
    rootkey={}
    rootkey[0]=()
    for i in q[1:]:
        j=parent[i];rootkey[i]=rootkey[j]+(route(i,j),)
    return rootkey
trees=[tree(False),tree(True)]
def Kpaths(tr):
    rows=[defaultdict(float) for _ in range(n)]
    for src in range(n):
        for mid in np.flatnonzero(D0[:,src]):
            if deg[src]==1 and deg[mid]!=2:continue
            for dst in np.flatnonzero(D0[:,mid]):
                if deg[dst]!=deg[src]:continue
                key=token_key((route(mid,src),route(dst,mid)))
                rows[src][(dst,key)]+=int(D0[dst,mid]*D0[mid,src])
        for dst in np.flatnonzero(abs(C[:,src])>1e-13):
            assert deg[dst]==deg[src]
            key=token_key(tuple(-x for x in tr[src])+tr[dst])
            rows[src][(dst,key)]+=C[dst,src]
    W=np.zeros((n,n));flat=np.zeros((n,n))
    for src,rr in enumerate(rows):
        for (dst,key),c in rr.items():
            a=path_div(key);b=np.eye(n,dtype=int)[:,dst]-np.eye(n,dtype=int)[:,src]
            assert np.array_equal(a,b)
            assert abs(c-rows[dst][(src,tuple((l,-v) for l,v in key))])<1e-12
            W[dst,src]+=c*c;flat[dst,src]+=c
    # Actual native geom_energy includes B1B1^T, B2B2^T, B2^TB2 only.
    K0=C.copy()
    for o,v,e,f in blocks:
        b1=D0[o:o+v,o+v:o+v+e];b2=D0[o+v:o+v+e,o+v+e:o+v+e+f]
        K0[o:o+v,o:o+v]+=b1@b1.T
        K0[o+v:o+v+e,o+v:o+v+e]+=b2@b2.T
        K0[o+v+e:o+v+e+f,o+v+e:o+v+e+f]+=b2.T@b2
    assert np.max(abs(flat-K0))<1e-12
    return rows,W,flat
K1,W1,K0=Kpaths(trees[0]);K2,W2,_=Kpaths(trees[1])
def coefficients(W,label):
    area0=deg[:,None]!=deg[None,:];sol=solid[:,None]!=solid[None,:]
    np.fill_diagonal(W,0.)
    print("uniform initial leading tick coefficients",label,"all cell changes",W.sum()/n,
          "degree changes",np.sum(W*area0)/n,"solid changes",np.sum(W*sol)/n,
          "by initial degree",[W[:,deg==j].sum()/sum(deg==j) for j in range(3)])
coefficients(D0.astype(float)**2,"D")
coefficients(K0**2,"native K flat")
coefficients(W1.copy(),"native K rotor tree F")
coefficients(W2.copy(),"native K rotor tree R")
print("route leading coefficient differences max",np.max(abs(W1-W2)),"F-R L1",np.sum(abs(W1-W2)))

# Operator evaluation from the exact path routes, gauge-fixed by each tree.
def matrix_from(rows,A):
    K=np.zeros((n,n),complex)
    for src,rr in enumerate(rows):
        for (dst,key),w in rr.items():
            K[dst,src]+=w*np.exp(1j*sum(v*A[l] for l,v in key))
    assert np.max(abs(K-K.conj().T))<1e-11
    return K
def Dmat(A):
    Z=np.zeros((n,n),complex)
    for l,(i,j) in enumerate(links[:360]):
        Z[i,j]=D0[i,j]*np.exp(1j*A[l]);Z[j,i]=Z[i,j].conjugate()
    return Z
def moment(D,A):
    f=F@A
    actual=float(np.trace(np.linalg.matrix_power(D,4)).real)
    ref=3456+4*np.sum(2-2*np.cos(f))
    assert abs(actual-ref)<1e-8
    z=D@D
    w=np.sum(abs(z[np.ix_(deg==2,deg==0)])**2)
    assert abs(w-np.sum(2-2*np.cos(f)))<1e-9
    return w

# Compare three operator clocks on same geometry; random-phase Haar
# integral of reduced probabilities, fixed deterministic Sobol nodes
# for numerical estimate (not a fit or rigorous interval).
def propagator(H,t):
    w,Q=eigh(H)
    return (Q*np.exp(-1j*t*w))@Q.conj().T
def measure(U):
    P=abs(U)**2
    i0=deg==0;i2=deg==2
    p=float(P[np.ix_(i2,i0)].sum()/50)
    d=float(P[deg[:,None]!=deg[None,:]].sum()/n)
    z=float(P[solid[:,None]!=solid[None,:]].sum()/n)
    # Edge/charge readout entropy of a uniform basis preparation,
    # conditional on initial site, not von Neumann total-state entropy.
    h=-float(np.sum(P*np.log(np.maximum(P,1e-300)))/n)
    return np.array([p,d,z,h])
ts=(1/32,1/16,1/8,.25)
phases=qmc.Sobol(d=364,scramble=True,seed=20261212).random_base2(6)*2*np.pi
acc=np.zeros((4,4,4));acc2=np.zeros_like(acc)
for A0 in [np.zeros(364),phases[0]]:
    D=Dmat(A0);w=moment(D,A0)
    for t in ts[:2]:
        p=measure(propagator(D,t))[0]
        print("single connection vertex->face D",t,p,"normalized quartic",p/t**4,"exact leading",w/200)
        if w==0:assert p<1e-25
    print("native K exact positive gauge sample min",np.linalg.eigvalsh(matrix_from(K1,A0)).min())
for i,A0 in enumerate(phases):
    D=Dmat(A0);moment(D,A0)
    Hs=[D,D@D,matrix_from(K1,A0),matrix_from(K2,A0)]
    for j,H in enumerate(Hs):
        w,Q=eigh(H)
        for k,t in enumerate(ts):
            val=measure((Q*np.exp(-1j*t*w))@Q.conj().T)
            acc[j,k]+=val/len(phases);acc2[j,k]+=val*val/len(phases)
    if i in (15,31,63):print("Haar quadrature prefix",i+1,"D t1/8",acc[0,2]*len(phases)/(i+1),flush=True)
for j,label in enumerate(("D","D²","K treeF","K treeR")):
    for k,t in enumerate(ts):
        print("Haar diagnostic",label,t,"v->face,dimension-change,solid-change,static-A conditional H",acc[j,k].tolist(),
              "sample scatter",np.sqrt(np.maximum(acc2[j,k]-acc[j,k]**2,0)).tolist())
assert np.max(abs(acc[2:,:,:2]))<1e-22
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_contact_routes.py

```python
#!/usr/bin/env python3
"""R1-CONTACT-CURV exact path-count projection and pair Gram.
Native NOV7 geometry; fixed isolated dodeca quintet, equal stripped gains.
Independent endpoint shortest paths, reference tree gauge. No target fit.
"""
from pathlib import Path
exec(Path(__file__).with_name("entropy_full190_gauge.py").read_text().split("# Two declared spanning-tree")[0])
from itertools import combinations_with_replacement,product
from collections import Counter,defaultdict
from math import sqrt
import sympy as sy
import mpmath as mp
import numpy as np
from scipy.linalg import eigh

ico=g["icosahedron"];Cico=np.zeros((20,12),int)
for i,f in enumerate(ico["faces"]):Cico[i,f]=1
Cs=sy.Matrix(Cico);Lf=3*sy.eye(20)-sy.Matrix((Cico@Cico.T==2).astype(int))
Ph=sy.eye(20)-Cs*(Cs.T*Cs).inv()*Cs.T
P3=Ph*(5*sy.eye(20)-Lf)/2;P5=Ph*(Lf-3*sy.eye(20))/2
assert P3*P3==P3 and P5*P5==P5 and sy.trace(P3)==sy.trace(P5)==4
P3n=np.array(P3,float);P5n=np.array(P5,float)
U=np.column_stack([eigh(P)[1][:,-4:] for P in (P3n,P5n)])
X=Cico@s["Plinear"]
dod=g["dodecahedron"];o=dod["offset"];vo=dod["v_offset"];nv=dod["V"];ne=dod["E"]
assert nv==20
B=D0[o:o+nv,o+nv:o+nv+ne]
L=sy.Matrix(B@B.T);Wrat=sy.Matrix.hstack(*(L-2*sy.eye(20)).nullspace())
assert Wrat.shape==(20,5)
chosen=[1,2,3,9,13];assert abs(Wrat[chosen,:].det())==1
W0=np.array(Wrat,float);w,Q=eigh(W0.T@W0);W=W0@(Q/np.sqrt(w))@Q.T
assert np.linalg.norm(W.T@W-np.eye(5))<1e-12
W50=np.zeros((50,5));W50[vo:vo+20]=W
allverts=[i for i in range(n) if deg[i]==0]
Kvertex=s["Cbridge"][np.ix_(allverts,allverts)].copy()
for a,v,ee,f in blocks:
    ix0=[allverts.index(i) for i in range(a,a+v)]
    BB=D0[a:a+v,a+v:a+v+ee];Kvertex[np.ix_(ix0,ix0)]+=BB@BB.T
assert np.linalg.norm(Kvertex@W50-2*W50)<1e-11
print("exact dodeca eigen2 basis determinant",Wrat[chosen,:].det(),"full native residual",np.linalg.norm(Kvertex@W50-2*W50))

# Independent interval reconstruction of X coefficient support.
# Source point alphabets exact integer, phi, inverse phi; q4+q3 moments.
iv=mp.iv;iv.dps=50
phi=(1+iv.sqrt(5))/2
z=iv.mpf(0);one=iv.mpf(1)
def alph(name):
    if name=="tetrahedron":return [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    if name=="cube":return list(product((-1,1),repeat=3))
    if name=="octahedron":return [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    if name=="dodecahedron":
        return list(product((-1,1),repeat=3))+[(0,a/phi,b*phi) for a,b in product((-1,1),repeat=2)]+[(a/phi,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b/phi) for a,b in product((-1,1),repeat=2)]
    return [(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)]
def mom(v):
    xyz=[iv.mpf(x) for x in v];d=iv.sqrt(sum(x*x for x in xyz));x,y,q=[a/d for a in xyz]
    return [x,y,q,(x*x-y*y)/iv.sqrt(2),(x*x+y*y-2*q*q)/iv.sqrt(6),iv.sqrt(2)*x*y,iv.sqrt(2)*x*q,iv.sqrt(2)*y*q]
vv=[];ii=[]
for name in g:
    aa=alph(name);rows=[mom(v) for v in aa];vv.extend(rows)
    if name=="icosahedron":ii=rows
def gram(rows):
    return [[sum(r[i]*r[j] for r in rows) for j in range(8)] for i in range(8)]
G=gram(vv)
gd=[iv.mpf(50)/3]*3+[iv.mpf(94)/15]*2+[iv.mpf(104)/15]*3
cross=4*iv.sqrt(6)/9
pairs0=[(0,7),(1,6),(2,5)]
for i in range(8):
    for j in range(8):
        v=gd[i] if i==j else cross if (i,j) in pairs0 or (j,i) in pairs0 else z
        diff=G[i][j]-v
        assert float(diff.a)<1e-40 and float(diff.b)>-1e-40
R=[[z for j in range(8)] for i in range(8)]
for i in (3,4):R[i][i]=1/iv.sqrt(gd[i])
for i,j in pairs0:
    a,b=gd[i],gd[j];c=cross;t=iv.sqrt(a*b-c*c);f=iv.sqrt(a+b+2*t)
    den=(a+t)*(b+t)-c*c
    R[i][i]=f*(b+t)/den;R[j][j]=f*(a+t)/den;R[i][j]=R[j][i]=-f*c/den
Eg=[[sum(v[k]*R[k][j] for k in range(8)) for j in range(8)] for v in vv]
Ic=[[v[i]/iv.sqrt(4 if i<3 else iv.mpf(8)/5) for i in range(8)] for v in ii]
Xi=[[sum(Cico[a,b].item()*sum(Ic[b][k]*Eg[i][k] for k in range(8)) for b in range(12)) for i in range(vo,vo+20)] for a in range(20)]
def ivq(v):return iv.mpf(int(v.p))/int(v.q)
mn=[]
for P in (P3,P5):
    pp=[[ivq(P[i,j]) for j in range(20)] for i in range(20)]
    low=[]
    for a,b in combinations_with_replacement(range(20),2):
        v=[sum(pp[i][j]*Xi[j][a]*Xi[j][b] for j in range(20)) for i in range(20)]
        def lb(x):
            lo,hi=float(x.a),float(x.b)
            return min(abs(lo),abs(hi)) if lo*hi>0 else 0.
        q=max(map(lb,v));assert q>1e-6;low.append(q)
    mn.append(min(low))
print("interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower",mn)

# Exact shortest path enumeration in reference-tree gauge. Each
# covariant vertex coordinate uses the same reference transport; path
# ratios reduce to integer cotree phase vectors. No gauge-dependent band.
adj=[[] for _ in range(n)]
for a,b in links:adj[a].append(b);adj[b].append(a)
dist={0:0};paths={0:[()]};ref={0:()};q=[0]
for i in q:
    for j in sorted(adj[i]):
        if j not in dist:
            dist[j]=dist[i]+1;q.append(j);paths[j]=[];ref[j]=ref[i]+(route(j,i),)
        if dist[j]==dist[i]+1:paths[j].extend(p+(route(j,i),) for p in paths[i])
assert len(dist)==n
treelinks=set(abs(p[-1])-1 for i,p in ref.items() if i)
cotree=sorted(set(range(len(links)))-treelinks);ct={l:k for k,l in enumerate(cotree)}
assert len(cotree)==175
def key(path):
    z=[0]*len(cotree)
    for tok in path:
        l=abs(tok)-1
        if l in ct:z[ct[l]]-=1 if tok>0 else -1
    return bytes(v+128 for v in z)
zkey=bytes([128]*175)
def plus(a,b):return bytes(x+y-128 for x,y in zip(a,b))
def minus(a,b):return bytes(x-y+128 for x,y in zip(a,b))
def scale(a,k):return bytes(128+k*(x-128) for x in a)
Pth=[Counter(key(p) for p in paths[o+i]) for i in range(20)]
counts=[sum(x.values()) for x in Pth]
print("dodeca shortest path counts",counts,"selected",[(i,counts[i]) for i in chosen])
assert all(counts[i]>=3 for i in chosen)
# Pair embedding, map whose evaluation on u⊗u equals native h(u).
sites=list(combinations_with_replacement(range(20),2));modes=list(combinations_with_replacement(range(5),2))
Bpair=np.zeros((210,15));Fpair=np.zeros((8,210))
for a,(i,j) in enumerate(sites):
    Fpair[:,a]=sqrt(2 if i!=j else 1)*(U.T@(X[:,vo+i]*X[:,vo+j]))
    for b,(k,l) in enumerate(modes):
        Bpair[a,b]=(W[i,k]*W[j,l]+W[i,l]*W[j,k])/sqrt((1+(i==j))*(1+(k==l)))
assert np.linalg.norm(Bpair.T@Bpair-np.eye(15))<1e-12
maps=np.einsum("ai,ib->iab",Fpair,Bpair)
A0=maps.sum(0)
assert np.linalg.matrix_rank(A0,tol=1e-10)==8
e0,V0=eigh(A0.T@A0);dark=V0[:,:7];bright=V0[:,-1]
print("flat contact singular values squared",e0.tolist(),"nullity7")

def conv(D,E):
    a=Counter()
    for x,c in D.items():
        for y,d in E.items():a[plus(x,y)]+=c*d
    return a
Dpair=[Counter({scale(k,2):v for k,v in Pth[i].items()}) if i==j else conv(Pth[i],Pth[j]) for i,j in sites]
den=np.array([counts[i]*(counts[j] if i!=j else 1) for i,j in sites],np.int64)
assert all(sum(D.values())==d for D,d in zip(Dpair,den))
print("monomial phase distributions",len(Dpair),"unique count sum",sum(map(len,Dpair)),"max",max(map(len,Dpair)))

# Exact Haar mean of ensemble Gram at a given Fourier difference. Shared
# endpoints cancel their powers FIRST (same random path at endpoint).
def reduced(a,b):
    d=Counter(sites[b]);d.subtract(sites[a])
    pos=[];neg=[]
    for i,k in d.items():
        if k>0:pos.append((i,k))
        if k<0:neg.append((i,-k))
    def side(v):
        if not v:return {zkey:1},1
        if len(v)==1:
            i,k=v[0];return {scale(x,k):c for x,c in Pth[i].items()},counts[i]
        (i,k),(j,l)=v;assert k==l==1
        idx=siteidx[tuple(sorted((i,j)))];return Dpair[idx],int(den[idx])
    return side(neg),side(pos)
siteidx={s:i for i,s in enumerate(sites)}
def dotcount(D,E):
    if len(D)>len(E):D,E=E,D
    return sum(c*E.get(k,0) for k,c in D.items())
Haar=np.empty((210,210));MeanHaar=np.empty_like(Haar)
for a in range(210):
    for b in range(a,210):
        (D,da),(E,db)=reduced(a,b)
        v=dotcount(D,E)/(da*db)
        w=dotcount(Dpair[a],Dpair[b])/(int(den[a])*int(den[b]))
        Haar[a,b]=Haar[b,a]=v;MeanHaar[a,b]=MeanHaar[b,a]=w
assert np.max(abs(np.diag(Haar)-1))==0
assert np.min(np.linalg.eigvalsh(Haar-MeanHaar))>-1e-10
def gram(H,weight):
    Fw=Fpair.T@(weight[:,None]*Fpair)
    return Bpair.T@(H*Fw)@Bpair
Gh=gram(Haar,np.ones(8));Gbar=gram(MeanHaar,np.ones(8))
G_eff=Gh/4-gram(MeanHaar,np.repeat([1/36,1/32],4))
assert np.linalg.eigvalsh(G_eff).min()>0
print("exact-count Haar ensemble Gram eig",eigh(Gh,eigvals_only=True).tolist())
print("coherent mean Haar Gram eig",eigh(Gbar,eigvals_only=True).tolist())
print("Haar minimized-history contact eig",eigh(G_eff,eigvals_only=True).tolist(),
      "former flat dark compressed eig",eigh(dark.T@G_eff@dark,eigvals_only=True).tolist())

# Exact full fixed-connection independent path average (all endpoint
# moments): evaluate q^k for every distinct path; compare coherent mean.
def evalkey(k,A):return np.exp(1j*np.dot(np.frombuffer(k,dtype=np.uint8).astype(int)-128,A))
def matrix_fixed(A):
    Uq=[{k:sum(c*evalkey(scale(x,k),A) for x,c in z.items())/counts[i]
          for k in (-2,-1,0,1,2)} for i,z in enumerate(Pth)]
    m=np.array([Uq[i][2] if i==j else Uq[i][1]*Uq[j][1] for i,j in sites])
    H=np.ones((210,210),complex)
    for i in range(210):
        for j in range(i+1,210):
            cp=Counter(sites[j]);cp.subtract(sites[i]);z=1.
            for a,k in cp.items():z*=Uq[a][k]
            H[i,j]=z;H[j,i]=z.conjugate()
    Aba=np.einsum("i,iab->ab",m,maps)
    return gram(H,np.ones(8))/4-Aba.conj().T@(np.repeat([1/36,1/32],4)[:,None]*Aba),Aba
rng=np.random.default_rng(20261212)
aa=rng.uniform(-1,1,175)
for v in (0.,.01,.1,1.):
    X0,Aba=matrix_fixed(v*aa);ev=eigh(X0,eigvals_only=True)
    print("fixed curved average",v,"min/max",ev[0],ev[-1],"former dark",eigh(dark.T@X0@dark,eigvals_only=True).tolist())
    if v>0:assert ev[0]>0
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_contact_haar_certificate.py

```python
#!/usr/bin/env python3
"""Rational certificate on path-ensemble integrated Gram, with outward intervals for source coefficients."""
from pathlib import Path
exec(Path(__file__).with_name('entropy_contact_routes.py').read_text().split('# Exact full fixed-connection')[0])
from fractions import Fraction as Fr
DD=2**40
Fi=np.empty((40,210),dtype=object)
for k,P in enumerate((P3,P5)):
    pp=[[ivq(P[i,j]) for j in range(20)] for i in range(20)]
    for a,(i,j) in enumerate(sites):
        for b in range(20):
            v=(1+(i!=j))*sum(pp[b][l]*Xi[l][i]*Xi[l][j] for l in range(20))
            q=int(round(float(v.mid)*DD))
            residual=v*DD-q
            assert residual.a>=-1 and residual.b<=1
            Fi[20*k+b,a]=q
Hq=np.empty((210,210),dtype=object)
for a in range(210):
    for b in range(a,210):
        (D,da),(E,db)=reduced(a,b)
        Hq[a,b]=Hq[b,a]=(dotcount(D,E)*DD)//(da*db)
Ri=np.empty((210,15),dtype=object)
for a,(i,j) in enumerate(sites):
    for b,(k,l) in enumerate(modes):
        v=Wrat[i,k]*Wrat[j,l]+(Wrat[i,l]*Wrat[j,k] if k!=l else 0)
        assert v.q==1
        Ri[a,b]=int(v)
metric=Ri.T@(np.array([1+(i!=j) for i,j in sites],dtype=object)[:,None]*Ri)
plain=Ri.T@Ri
approx=Ri.T@((Fi.T@Fi)*Hq)@Ri
# Uniform bound per entry of the site Gram. Each F entry error <= 1/DD,
# and Haar moment rounding error <= 1/DD; 40 face-projected entries.
fm=Fr(max(abs(v) for v in Fi.flat),DD);eps=Fr(1,DD)
entry=40*(2*fm*eps+eps**2+fm**2*eps)
error=210*entry
threshold=Fr(1,100)
margin=sy.Matrix(approx)/DD**3-sy.Rational(threshold.numerator,threshold.denominator)*sy.Matrix(metric)-sy.Rational(error.numerator,error.denominator)*sy.Matrix(plain)
# Sylvester criterion with exact rational arithmetic.
ld,dd=margin.LDLdecomposition(hermitian=False)
assert all(dd[i,i]>0 for i in range(15))
print('dyadic source certificate denominator',DD,'max rounded absolute F',fm,'site norm error upper',error,float(error))
print('exact rational LDL pivots evaluated for display', [float(dd[i,i]) for i in range(15)])
print('CERTIFIED integrated ensemble Gram > (1/100) I in physical Sym^2 metric')
print('via Jensen and Hhidden >=16: G_eff > (7/3200) I')
```

### entropy_contact_gauge_recoil.py

```python
#!/usr/bin/env python3
"""Exact path-frequency compression on an explicit physical Gauss rotor cycle.
Finite-coupling pair/history block reproduces native static Schur form;
unit electric kinetic and stiffness-as-Hamiltonian are declared hypotheses.
"""
from pathlib import Path
exec(Path(__file__).with_name("entropy_contact_routes.py").read_text().split("# Exact full fixed-connection")[0])
from scipy.linalg import eigh
from scipy.sparse.linalg import expm_multiply
from scipy.sparse import block_diag,csr_matrix
from math import sqrt
import numpy as np

treeflux=[vector(ref[i]) for i in range(n)]
axes=[]
for k,l in enumerate(cotree):
    a,b=links[l];c=np.zeros(len(links),int);c[l]=1;c-=treeflux[a]-treeflux[b]
    assert not np.any(div@c)
    use=sum(sum(v for x,v in P.items() if x[k]!=128) for P in Pth)
    if use:axes.append((int(c@c),k,c,use))
axes.sort(key=lambda a:(a[0],a[1]))
Lcy,axis,Cy,use=axes[0]
assert Lcy>=4
print("chosen first shortest used cotree cycle",axis,"original link",links[cotree[axis]],
      "length²",Lcy,"path occurrences",use,"physical flux",[(l,int(c)) for l,c in enumerate(Cy) if c])

# Exact group by all OTHER Fourier coordinates: integration over them is
# a Galerkin restriction to their vacuum Fourier modes, not setting A=0.
def group(D):
    d=defaultdict(Counter)
    for x,c in D.items():d[x[:axis]+x[axis+1:]][x[axis]-128]+=c
    return d
single={(i,k):(group({scale(x,k):v for x,v in Pth[i].items()}),counts[i])
        for i in range(20) for k in (1,2)}
gp=[group(D) for D in Dpair];gz=group({zkey:1})
def red(a,b):
    cp=Counter(sites[b]);cp.subtract(sites[a])
    neg=[(i,-k) for i,k in cp.items() if k<0];pos=[(i,k) for i,k in cp.items() if k>0]
    def side(v):
        if not v:return gz,1
        if len(v)==1:return single[v[0]]
        ix=siteidx[tuple(sorted(i for i,k in v))];return gp[ix],int(den[ix])
    return side(neg),side(pos)
def diffs(D,E):
    out=Counter()
    # D=negative exponent side; E=positive.
    for k in D.keys()&E.keys():
        for a,x in D[k].items():
            for b,y in E[k].items():out[b-a]+=x*y
    return out
ks=list(range(-4,5));Hc={k:np.zeros((210,210)) for k in ks}
for a in range(210):
    for b in range(210):
        (D,da),(E,db)=red(a,b)
        for k,c in diffs(D,E).items():Hc[k][a,b]=c/(da*db)
assert np.max(abs(Hc[0]-Haar))<1e-15
for k in ks:assert np.max(abs(Hc[k]-Hc[-k].T))<1e-15
Ac={k:np.zeros((8,15)) for k in ks}
for a,D in enumerate(Dpair):
    for k in ks:
        key0=bytearray(zkey);key0[axis]+=k
        Ac[k]+=D.get(bytes(key0),0)/den[a]*maps[a]
Ct={k:gram(Hc[k],np.ones(8))/4 for k in ks}
print("contact and source Fourier norms by k",[(k,np.linalg.norm(Ct[k]),np.linalg.norm(Ac[k])) for k in ks])

# Actual native one-body vertex stiffness projected to reference-dressed
# dodeca quintet, with independent-path averaged Cbridge as manager.
# Only Fourier modes along selected cycle survive other-vacuum projection.
K1={k:np.zeros((20,20)) for k in ks}
for i in range(20):
    for j in range(20):
        for mid in np.flatnonzero(D0[:,o+j]):
            if not D0[o+i,mid]:continue
            x=scale(key((route(mid,o+j),route(o+i,mid))),-1)
            if x[:axis]+x[axis+1:]==zkey[:axis]+zkey[axis+1:]:
                k=x[axis]-128;K1[k][i,j]+=D0[o+i,mid]*D0[mid,o+j]
        # Bridge C_ij * q_i^* q_j with SAME path for identical endpoint.
        b=C[o+i,o+j]
        if i==j:K1[0][i,j]+=b
        elif abs(b)>1e-14:
            D,da=single[(i,1)];E,db=single[(j,1)]
            for k,c in diffs(D,E).items():K1[k][i,j]+=b*c/(da*db)
for k in ks:assert np.max(abs(K1[k]-K1[-k].T))<1e-12
def pairlift(L):
    H=np.zeros((15,15))
    for j,(a,b) in enumerate(modes):
        occ=np.bincount((a,b),minlength=5)
        for u in range(5):
            for v in range(5):
                if not occ[v]:continue
                x=occ.copy();x[v]-=1;y=sqrt(occ[v]*(x[u]+1));x[u]+=1
                i=modes.index(tuple(np.repeat(np.arange(5),x)))
                H[i,j]+=L[u,v]*y
    return H
Pkin={k:pairlift(W.T@K1[k]@W) for k in ks}
print("projected one-body stiffness Haar pair eigen",eigh(Pkin[0],eigvals_only=True).tolist(),
      "nonzero Fourier norms",[(k,np.linalg.norm(Pkin[k])) for k in ks if k])

# Pair electric flux strings from charge2 background root. Full local
# gauge E kinetic compressed in actual dressed site-pair representation.
# Hidden history has charge2 at root, no string.
Fs=np.array([treeflux[o+i]+treeflux[o+j] for i,j in sites])
assert all(np.all(div@f==np.eye(n,dtype=int)[:,o+i]+np.eye(n,dtype=int)[:,o+j]-2*np.eye(n,dtype=int)[:,0])
           for (i,j),f in zip(sites,Fs))
def Epair(m):
    a=Fs+m*Cy;return np.sum(a*a,axis=1)/2
def blockE(m):
    E0=Bpair.T@(Epair(m)[:,None]*Bpair)
    return np.block([[E0,np.zeros((15,8))],[np.zeros((8,15)),np.eye(8)*(Lcy*m*m/2)]])
print("pair string electric diagonal range at m0",Epair(0).min(),Epair(0).max(),
      "mode eig",eigh(blockE(0)[:15,:15],eigvals_only=True).tolist())

# Full finite pair/history potential: [Kpair+E Gram/4, -meanA^*/sqrt2;
# -meanA/sqrt2, Hbits]. Schur at zero electric reproduces history-
# minimized static contact; dynamic recoil instead actual flux denominators.
mu=np.repeat([18.,16.],4)
def pot(k,kin=True,couple=True):
    H=np.zeros((23,23));H[:15,:15]=Ct[k]+(Pkin[k] if kin else 0)
    if k==0:H[15:,15:]=np.diag(mu)
    if couple:H[15:,:15]=-Ac[k]/sqrt(2);H[:15,15:]=-Ac[-k].T/sqrt(2)
    return H
def mk(M,kin=True,couple=True):
    mm=list(range(-M,M+1));H=np.zeros((23*len(mm),23*len(mm)))
    for i,m in enumerate(mm):
        for j,q in enumerate(mm):
            if m-q in ks:H[23*i:23*i+23,23*j:23*j+23]=pot(m-q,kin,couple)
        H[23*i:23*i+23,23*i:23*i+23]+=blockE(m)
    assert np.max(abs(H-H.T))<1e-11
    return H
def extlower(M):
    # For outside |m|>M, parabola per physical charge pair. If minimum
    # beyond boundary include its nearest integer as well.
    vals=[]
    for f in Fs:
        center=-float(f@Cy)/Lcy
        for m in (M+1,-M-1,int(round(center))):
            if abs(m)>M:vals.append(np.sum((f+m*Cy)**2)/2)
    return min(vals+[Lcy*(M+1)**2/2])
for M in (4,8,12):
    H=mk(M);ev,U0=eigh(H,subset_by_index=(0,7))
    He=mk(M+4);i0=4*23;i1=i0+len(H)
    cross=He[i0:i1,:].copy();cross[:,i0:i1]=0
    bn=np.linalg.norm(cross,2)
    ex=extlower(M)
    # Potential PSD pointwise by completed hidden square and native K.
    # Exterior block >= ex in the one-cycle Galerkin model.
    er=bn*bn/(ex-ev[-1]) if ex>ev[-1] else float("inf")
    print("one-axis R",M,"eigen first8",ev.tolist(),"external E lower",ex,
          "coupling norm",bn,"spectral lower err bound",er)
    if M==12:
        Hlast=H;Ulast=U0;elast=ev

# Actual polarization-dependent virtual self-energy with gauge recoil.
# Compare Schur at zero in common pair+hidden finite block.
M=12;bd=np.array([23*i+j for i in range(2*M+1) for j in range(15)])
hd=np.array([23*i+j for i in range(2*M+1) for j in range(15,23)])
A=Hlast[np.ix_(hd,bd)];D=Hlast[np.ix_(hd,hd)]
assert np.max(abs(D-np.diag(np.diag(D))))<1e-12
Ediag=np.diag(D)
Sg=A.T@(A/Ediag[:,None]);Sflat=A.T@(A/np.tile(mu,2*M+1)[:,None])
mid=slice(15*M,15*M+15)
print("static vs recoil self-energy at central flux eig",eigh(Sflat[mid,mid],eigvals_only=True).tolist(),
      eigh(Sg[mid,mid],eigvals_only=True).tolist())
assert np.linalg.eigvalsh(Sflat-Sg).min()>-1e-10
for sector in (0,1):
    ids=np.array([i for i in range(len(hd)) if (i%8)//4==sector])
    print("sector recoil trace",sector,float(np.trace(Sg[mid,mid])),float(np.sum(abs(A[ids,mid])**2/Ediag[ids,None])))

# Coherent quantum evolution for distinct flat dark/bright preparations,
# no projected gauge reset after transition. State starts central cycle.
def entropy(p):
    p=p[p>1e-15];return float(-p@np.log(p))
def measure(z):
    p=abs(z.reshape(-1,23))**2
    ps=p.sum(0);pg=p.sum(1)
    eh=float(np.vdot(z,Hlast@z).real)
    return [ps[:15].sum(),ps[15:19].sum(),ps[19:].sum(),entropy(pg),entropy(np.linalg.eigvalsh(z.reshape(-1,23).conj().T@z.reshape(-1,23))),eh]
for name,u0 in [("flat dark",dark[:,0]),("flat bright",bright),
                ("curved Haar minimum",eigh(G_eff)[1][:,0])]:
    z=np.zeros(len(Hlast),complex);z[23*M:23*M+15]=u0
    e0=float(np.vdot(z,Hlast@z).real)
    for t in (1/8,.5,1.,2.,4.):
        v=expm_multiply(-1j*t*csr_matrix(Hlast),z)
        assert abs(np.linalg.norm(v)-1)<1e-10
        a=measure(v);assert abs(a[-1]-e0)<1e-8
        print("dynamics",name,t,"pair,P3,P5,flux H,entanglement,energy",a)
print("ALL REACHED ASSERTIONS PASSED; exact path Fourier counts, conditional one-cycle Galerkin")
```

### entropy_contact_n4.py

```python
#!/usr/bin/env python3
"""N=4 charge-conserving finite-coupling extension of the same declared spatial model."""
from pathlib import Path
exec(Path(__file__).with_name('entropy_contact_gauge_recoil.py').read_text().split('for M in (4,8,12):')[0])
from scipy.sparse import bmat,csr_matrix
from scipy.sparse.linalg import eigsh

def occ(n,d):
    return [tuple(np.bincount(x,minlength=d)) for x in combinations_with_replacement(range(d),n)]
states=[(p,h) for nh in (0,1,2) for p in occ(4-2*nh,5) for h in occ(nh,8)]
ids={p:i for i,p in enumerate(states)};dim=len(states);assert dim==226
Z=np.zeros(8,dtype=int)
def annih(p,i,j=None):
    a=list(p);c=sqrt(a[i]);a[i]-=1
    if not c:return None,0
    if j is not None:
        c*=sqrt(a[j]/(1+(i==j)));a[j]-=1
    return tuple(a),c
def create(p,i,j=None):
    a=list(p);c=sqrt(a[i]+1);a[i]+=1
    if j is not None:
        c*=sqrt((a[j]+1)/(1+(i==j)));a[j]+=1
    return tuple(a),c

Lops=np.zeros((5,5,dim,dim));Qops=np.zeros((15,15,dim,dim));Tops=np.zeros((8,15,dim,dim))
for col,(p,h) in enumerate(states):
    for v in range(5):
        q,c=annih(p,v)
        if not c:continue
        for u in range(5):
            x,d=create(q,u);Lops[u,v,ids[x,h],col]+=c*d
    for b,(i,j) in enumerate(modes):
        q,c=annih(p,i,j)
        if not c:continue
        for a,(u,v) in enumerate(modes):
            x,d=create(q,u,v);Qops[a,b,ids[x,h],col]+=c*d
        for a in range(8):
            y,d=create(h,a);Tops[a,b,ids[q,y],col]+=c*d
def liftL(L):return np.einsum('ab,abij->ij',L,Lops)
def liftQ(Q):return np.einsum('ab,abij->ij',Q,Qops)
def liftA(A):return np.einsum('ab,abij->ij',A,Tops)
Hh=np.diag([np.dot(mu,h) for p,h in states]);
assert np.max(abs(liftQ(np.eye(15))-np.diag([sum(p)*(sum(p)-1)/2 for p,h in states])))<1e-10
Fv=np.array([treeflux[o+i] for i in range(20)])
E2=Bpair.T@(np.array([Fv[i]@Fv[j] for i,j in sites])[:,None]*Bpair)
def Elift(m):
    D=np.sum(Fv*Fv,axis=1)/2+m*(Fv@Cy)
    return liftL(W.T@(D[:,None]*W))+liftQ(E2)+np.eye(dim)*Lcy*m*m/2
assert np.linalg.eigvalsh(Elift(0)).min()>-1e-9
def pot4(k,contact=True,source=True,stiff=True):
    v=liftQ(Ct[k]) if contact else np.zeros((dim,dim))
    if source:v-=(liftA(Ac[k])+liftA(Ac[-k]).T)/sqrt(2)
    if stiff:v+=liftL(W.T@K1[k]@W)
    if k==0:v+=Hh
    return v

def make4(M,**opts):
    P={k:pot4(k,**opts) for k in ks};out=[]
    for m in range(-M,M+1):
        row=[]
        for q in range(-M,M+1):
            z=P.get(m-q)
            if m==q:z=z+Elift(m)
            row.append(csr_matrix(z) if z is not None and np.any(z) else None)
        out.append(row)
    H=bmat(out,format='csr');assert np.max(abs((H-H.T).data),initial=0)<1e-10
    return H
def low(H):
    # Fixed seed for replay only; eigenvalue not chosen by seed.
    w,v=eigsh(H,k=6,which='SA',tol=2e-11,v0=np.random.default_rng(17).normal(size=H.shape[0]));return w,v
def site_exterior_floor(M):
    # Exact physical site-flux spectra BEFORE compression to W. Hidden
    # occupancies at the root carry no string, but do carry cycle energy.
    lo=10**10
    for npart in (0,2,4):
        for idx in combinations_with_replacement(range(20),npart):
            f=np.sum(Fv[list(idx)],axis=0,dtype=int) if idx else np.zeros(len(links),int)
            center=-int(f@Cy)/Lcy
            for m in (M+1,-M-1,int(round(center))):
                if abs(m)>M:lo=min(lo,int(np.sum((f+m*Cy)**2))/2)
    return lo
for M in (0,2,4,12):
    H=make4(M);w,v=low(H)
    print('N4 flux R',M,'dimension',H.shape[0],'eig',w.tolist(),'residuals',np.linalg.norm(H@v-v*w,axis=0).tolist())
    if M in (4,12):
        p=abs(v[:,0].reshape(-1,dim))**2
        print('N4 ground probability by hidden occupation',[p[:,[i for i,(a,b) in enumerate(states) if sum(b)==k]].sum() for k in (0,1,2)])
        He=make4(M+2);start=2*dim;stop=start+H.shape[0]
        B=He[start:stop,:][:,np.r_[0:start,stop:He.shape[0]]]
        bf=np.sqrt(np.sum(B.data**2));ba=abs(B)
        bn=min(bf,np.sqrt(np.asarray(ba.sum(0)).max()*np.asarray(ba.sum(1)).max()));ex=site_exterior_floor(M)
        print('N4 exact site exterior E floor',ex,'Frobenius cross-bound diagnostic',bf,'induced cross-bound diagnostic',bn,'lower eigenvalue error',bn*bn/(ex-w[-1]) if ex>w[-1] else 'needs larger M')
for name,opts in [('no contact or conversion',dict(contact=False,source=False)),('contact no conversion',dict(source=False)),('no stiffness',dict(stiff=False))]:
    H=make4(2,**opts);w,v=low(H);print('N4 ablation',name,w.tolist())
# Flat gauge: only native flat stiffness 2 per p particle and contact;
# no electric string term because this is the isolated comparison.
Hflat=liftL(2*np.eye(5))+liftQ(A0.T@A0/4)+Hh-(liftA(A0)+liftA(A0).T)/sqrt(2)
e=eigh(Hflat,eigvals_only=True);print('N4 isolated flat finite coupling first eight',e[:8].tolist())
assert abs(e[0]-8)<1e-10 and abs(e[1]-8)<1e-10 and e[2]>8
print('N4 FLAT TWO DARK STATES RECOVERED; CURVED COMPARISON IS CONDITIONAL')
```

### entropy_contact_clock.py

```python
#!/usr/bin/env python3
"""Operational finite instrument on the shared N=2 one-cycle Hamiltonian; instrument is an extension."""
from pathlib import Path
exec(Path(__file__).with_name('entropy_contact_gauge_recoil.py').read_text().split('for M in (4,8,12):')[0])
from scipy.linalg import eigh
M=4;H=mk(M);w,V=eigh(H);d=len(H)
group=np.tile(np.repeat([0,1,2],[15,4,4]),2*M+1)
pinit=np.zeros(d);pinit[23*M:23*M+15]=abs(dark[:,0])**2
def entropy(p):
    p=p[p>0];return float(-p@np.log(p))
for tau in (0.125,0.5,1.,2.):
    U=(V*np.exp(-1j*tau*w))@V.T
    P=abs(U)**2;assert np.max(abs(P-P.T))<1e-12 and np.max(abs(P.sum(0)-1))<1e-12
    # Complete rank-one readout each step; uniform invariant regardless
    # of initial preparation, detailed balance (H real symmetric).
    J=np.array([[P[np.ix_(group==j,group==i)].sum()/d for j in range(3)] for i in range(3)])
    act=(1-np.trace(P)/d)/tau
    print('rank-one clock tau',tau,'activity per model unit',act,'sector joint matrix',J.tolist(),
          'P3/P5 reversible directed pair-event ratio',J[0,1]/J[0,2], 'entropy production exactly 0')
    p=pinit.copy();s0=entropy(p)
    for _ in range(32):p=P@p
    print('32 readout steps sector mass',[p[group==i].sum() for i in range(3)],'entropy increase',entropy(p)-s0)
    # Different instrument: one coarse sector readout on an eigenstate,
    # then a second readout. No reset or assertion of stationarity of the record.
    g=V[:,0];Jg=np.array([[np.sum(abs((U@(g*(group==i)))[group==j])**2) for j in range(3)] for i in range(3)])
    born=np.array([np.sum(abs(g[group==i])**2) for i in range(3)])
    assert np.max(abs(Jg.sum(1)-born))<1e-12
    print('ground two-sector-readout joint',Jg.tolist(),'activity',(1-np.trace(Jg))/tau,
          'initial projective entropy',entropy(born),'marginal disturbance',np.linalg.norm(Jg.sum(0)-born,1))
print('CLOCK CHECK PASSED; no physical time, horizon or bath identification')
```

### Executed stdout: Route calculation

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
fixed curved average 0.0 min/max -1.3609581425764806e-17 0.0371550282548616 former dark [-8.918221393589946e-18, -3.889999836945549e-18, -1.6476125719967853e-18, -5.682458098509908e-19, 1.7167031526246571e-18, 3.3765478597638072e-18, 6.266239164702928e-18]
fixed curved average 0.01 min/max 3.5786120734149265e-07 0.037153336219216085 former dark [3.994279747790078e-07, 4.943687220067447e-07, 7.719700676107395e-07, 9.163389812155498e-07, 1.121032003157292e-06, 1.4088129066100414e-06, 1.7227337606879548e-06]
fixed curved average 0.1 min/max 3.5751141673588094e-05 0.036986994248310284 former dark [3.972960552841755e-05, 4.9129922734046374e-05, 7.675880159101324e-05, 9.112060692454676e-05, 0.0001114410122477929, 0.00013978252964173273, 0.00017094362680252862]
fixed curved average 1.0 min/max 0.002256101276825721 0.02785374866729111 former dark [0.002509052375663777, 0.002793779159992183, 0.0046679367228524326, 0.005272475001741569, 0.006126551378695158, 0.007100466402786516, 0.00854825997010342]
ALL REACHED ASSERTIONS PASSED

```

### Executed stdout: Dyadic certificate

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
dyadic source certificate denominator 1099511627776 max rounded absolute F 125425610549/1099511627776 site norm error upper 153061344566417797506793125/83076749736557242056487941267521536 1.8424089176789786e-09
exact rational LDL pivots evaluated for display [1.6892014179266894, 1.754723615957637, 2.139096729248264, 1.528488918475366, 1.655192367881278, 0.25567919621703566, 0.7807176808833849, 0.6266040309448832, 0.6458287014859975, 0.24480399240891706, 0.7390084133236298, 0.7417510139299484, 0.182911036844622, 0.6272227793481712, 0.15489028181867132]
CERTIFIED integrated ensemble Gram > (1/100) I in physical Sym^2 metric
via Jensen and Hhidden >=16: G_eff > (7/3200) I

```

### Executed stdout: Finite coupling and recoil N=2

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
chosen first shortest used cotree cycle 59 original link (68, 94) length² 4 path occurrences 6 physical flux [(126, -1), (128, 1), (192, -1), (196, 1)]
contact and source Fourier norms by k [(-4, np.float64(0.0), np.float64(0.0)), (-3, np.float64(0.0), np.float64(0.0)), (-2, np.float64(0.000162963683961455), np.float64(0.009079934307448969)), (-1, np.float64(0.0007173702234994176), np.float64(0.0215086319698959)), (0, np.float64(0.02586345789054996), np.float64(0.215093933276842)), (1, np.float64(0.0007173702234994175), np.float64(0.0)), (2, np.float64(0.00016296368396145496), np.float64(0.0)), (3, np.float64(0.0), np.float64(0.0)), (4, np.float64(0.0), np.float64(0.0))]
projected one-body stiffness Haar pair eigen [5.918887611481889, 6.113448953934758, 6.308010296387629, 6.413398183481699, 6.548316730426828, 6.607959525934567, 6.742878072879696, 6.907908755481511, 7.0428273024266375, 7.125143424183906, 7.177745849371765, 7.319704766636774, 7.619653996183713, 7.754572543128841, 8.331399236885924] nonzero Fourier norms [(-4, np.float64(0.0)), (-3, np.float64(0.0)), (-2, np.float64(0.0)), (-1, np.float64(0.10767338031484387)), (1, np.float64(0.10767338031484387)), (2, np.float64(0.0)), (3, np.float64(0.0)), (4, np.float64(0.0))]
pair string electric diagonal range at m0 2.0 18.0 mode eig [6.900845176822117, 6.977938420030927, 7.225774283576047, 7.288556671312048, 7.30375583998501, 7.435526117498145, 7.457048940537296, 7.5237308987773615, 7.607074924822195, 7.858847218732541, 7.8962725302770425, 7.946242270356997, 8.328954625194037, 8.473067920467832, 8.679141939388156]
one-axis R 4 eigen first8 [13.390605702068598, 13.534714068812523, 13.668459777735318, 13.874083110400854, 14.00913204662374, 14.206267932416054, 14.355881589692501, 14.429477647351852] external E lower 40.0 coupling norm 0.061889396024388844 spectral lower err bound 0.0001497934726338104
one-axis R 8 eigen first8 [13.39060570206858, 13.534714068812518, 13.668459777735299, 13.874083110400871, 14.009132046623748, 14.206267932416068, 14.355881589692515, 14.429477647351867] external E lower 136.0 coupling norm 0.061889396024388844 spectral lower err bound 3.15067934737734e-05
one-axis R 12 eigen first8 [13.39060570206862, 13.534714068812542, 13.668459777735281, 13.874083110400871, 14.009132046623767, 14.206267932416067, 14.355881589692478, 14.429477647351858] external E lower 296.0 coupling norm 0.061889396024388844 spectral lower err bound 1.3603332153734645e-05
static vs recoil self-energy at central flux eig [4.70426704962742e-09, 7.396578652383837e-09, 3.412323616267278e-08, 6.386450913772581e-08, 1.3001359629809523e-07, 8.815987351450473e-07, 2.290696558006245e-06, 3.897632252551321e-06, 9.103118109386447e-06, 1.1127296991885927e-05, 1.3849080179005927e-05, 8.773660398423031e-05, 0.0003093652204561179, 0.0003117822510142944, 0.0005845489117123467] [3.988270437940488e-09, 6.354411045387121e-09, 2.7436981191643365e-08, 5.6084363501672456e-08, 1.2606808707355604e-07, 7.484476285734544e-07, 1.895007571670488e-06, 3.534126706146508e-06, 8.930542440857378e-06, 1.1104879364761917e-05, 1.3327006268750658e-05, 8.766877783277973e-05, 0.0003093524958720784, 0.00031148545458529873, 0.0005844920945048838]
sector recoil trace 0 0.0013327587648890515 0.0010223504619161243
sector recoil trace 1 0.0013327587648890515 0.0003104083029729269
dynamics flat dark 0.125 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9999714700223549), np.float64(2.634473614727873e-05), np.float64(2.1852415095010136e-06), 0.0003481426787268471, 0.000260262163046405, 14.281279163009376]
dynamics flat dark 0.5 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9996696721046093), np.float64(0.00029603205538097867), np.float64(3.4295840012853556e-05), 0.003970168465893668, 0.0029870689577075104, 14.281279163009255]
dynamics flat dark 1.0 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9995546271531033), np.float64(0.0003180763865670551), np.float64(0.00012729646023469394), 0.010766191670219763, 0.008203836230157182, 14.2812791630079]
dynamics flat dark 2.0 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9993781886182236), np.float64(0.00030299896802591964), np.float64(0.00031881241358027075), 0.018828938415223248, 0.01479391935551857, 14.281279163006808]
dynamics flat dark 4.0 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9996938595521566), np.float64(0.00018983705435757033), np.float64(0.00011630339369574494), 0.024336219928672076, 0.022278064014147905, 14.281279163012226]
dynamics flat bright 0.125 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9999420036065652), np.float64(4.0604624762876415e-05), np.float64(1.7391768681811203e-05), 0.00020442875604800625, 0.00019920212620276874, 14.637185664304585]
dynamics flat bright 0.5 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9992581700119222), np.float64(0.0004826811083765546), np.float64(0.0002591488797020642), 0.0023743228944013094, 0.00231725538675288, 14.637185664304452]
dynamics flat bright 1.0 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9984990125891864), np.float64(0.0006725812461538731), np.float64(0.0008284061645929935), 0.006738556184203376, 0.006607863103348894, 14.637185664303471]
dynamics flat bright 2.0 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9983960138539221), np.float64(0.00016792092406380993), np.float64(0.0014360652220549558), 0.013677419060939746, 0.013491804048086618, 14.63718566430504]
dynamics flat bright 4.0 pair,P3,P5,flux H,entanglement,energy [np.float64(0.998781617122915), np.float64(0.0003775149365003421), np.float64(0.0008408679407414298), 0.018336129312861382, 0.01741139068327671, 14.637185664306735]
dynamics curved Haar minimum 0.125 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9999992241663943), np.float64(6.988123196501192e-07), np.float64(7.702127670127576e-08), 0.00047598929346882803, 0.0004753335749724822, 14.763600733889977]
dynamics curved Haar minimum 0.5 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9999831172688907), np.float64(1.2728357776029673e-05), np.float64(4.154373303450914e-06), 0.00540655654255622, 0.005384257564863648, 14.763600733889678]
dynamics curved Haar minimum 1.0 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9999074580502223), np.float64(4.873675447446621e-05), np.float64(4.380519523360015e-05), 0.014702224863592017, 0.014491195097587615, 14.763600733889074]
dynamics curved Haar minimum 2.0 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9997086133250996), np.float64(4.0176731053088375e-05), np.float64(0.0002512099440100746), 0.025390511787999684, 0.024386604784331765, 14.763600733892577]
dynamics curved Haar minimum 4.0 pair,P3,P5,flux H,entanglement,energy [np.float64(0.9993384269949425), np.float64(0.00012630487925787995), np.float64(0.0005352681261366052), 0.03290579403014543, 0.03139794560678632, 14.763600733895114]
ALL REACHED ASSERTIONS PASSED; exact path Fourier counts, conditional one-cycle Galerkin

```

### Executed stdout: N=4 final run

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
chosen first shortest used cotree cycle 59 original link (68, 94) length² 4 path occurrences 6 physical flux [(126, -1), (128, 1), (192, -1), (196, 1)]
contact and source Fourier norms by k [(-4, np.float64(0.0), np.float64(0.0)), (-3, np.float64(0.0), np.float64(0.0)), (-2, np.float64(0.000162963683961455), np.float64(0.009079934307448969)), (-1, np.float64(0.0007173702234994176), np.float64(0.0215086319698959)), (0, np.float64(0.02586345789054996), np.float64(0.215093933276842)), (1, np.float64(0.0007173702234994175), np.float64(0.0)), (2, np.float64(0.00016296368396145496), np.float64(0.0)), (3, np.float64(0.0), np.float64(0.0)), (4, np.float64(0.0), np.float64(0.0))]
projected one-body stiffness Haar pair eigen [5.918887611481889, 6.113448953934758, 6.308010296387629, 6.413398183481699, 6.548316730426828, 6.607959525934567, 6.742878072879696, 6.907908755481511, 7.0428273024266375, 7.125143424183906, 7.177745849371765, 7.319704766636774, 7.619653996183713, 7.754572543128841, 8.331399236885924] nonzero Fourier norms [(-4, np.float64(0.0)), (-3, np.float64(0.0)), (-2, np.float64(0.0)), (-1, np.float64(0.10767338031484387)), (1, np.float64(0.10767338031484387)), (2, np.float64(0.0)), (3, np.float64(0.0)), (4, np.float64(0.0))]
pair string electric diagonal range at m0 2.0 18.0 mode eig [6.900845176822117, 6.977938420030927, 7.225774283576047, 7.288556671312048, 7.30375583998501, 7.435526117498145, 7.457048940537296, 7.5237308987773615, 7.607074924822195, 7.858847218732541, 7.8962725302770425, 7.946242270356997, 8.328954625194037, 8.473067920467832, 8.679141939388156]
N4 flux R 0 dimension 226 eig [29.389539209365694, 29.39016967588524, 29.390454956912848, 29.390648497796978, 29.53502447087105, 29.535439284147415] residuals [1.197709213142808e-13, 1.0357363209697617e-13, 9.412893682189753e-14, 1.0459008322636685e-13, 1.4109030819455149e-11, 1.9774555347206021e-10]
N4 flux R 2 dimension 1130 eig [29.389342076405597, 29.389971136257355, 29.390259436181292, 29.390449321072612, 29.53363767538858, 29.534048427183652] residuals [7.66142102247696e-14, 5.5463252794153284e-14, 7.779886719228408e-14, 7.44664129303575e-14, 2.2089980131598818e-12, 4.864796689379897e-10]
N4 flux R 4 dimension 2034 eig [29.389342076404944, 29.38997113624292, 29.390259436179857, 29.390449321070914, 29.533637674940326, 29.534048427039057] residuals [2.113425765328199e-13, 1.0606847009716157e-13, 1.1455377616177712e-13, 1.17742558677516e-13, 4.835708098587402e-10, 3.020057611257817e-10]
N4 ground probability by hidden occupation [np.float64(0.00017739981073725369), np.float64(0.9994823504818813), np.float64(0.0003402497073882021)]
N4 exact site exterior E floor 40.0 Frobenius cross-bound diagnostic 0.7021601143063493 induced cross-bound diagnostic 0.23875388576993992 lower eigenvalue error 0.005446558544902436
N4 flux R 12 dimension 5650 eig [29.389342076404432, 29.389971136242753, 29.39025943617972, 29.39044932107095, 29.533637674940323, 29.53404842703885] residuals [3.5430865924733213e-13, 2.76616356775679e-13, 3.09789064836717e-13, 2.792601166170483e-13, 1.0630098283395469e-10, 5.328841626657009e-10]
N4 ground probability by hidden occupation [np.float64(0.0001773998107380205), np.float64(0.9994823504818562), np.float64(0.0003402497073863765)]
N4 exact site exterior E floor 274.0 Frobenius cross-bound diagnostic 0.7021601143063493 induced cross-bound diagnostic 0.23875388576993992 lower eigenvalue error 0.00023317528516126623
N4 ablation no contact or conversion [29.384379347803154, 29.384379347803204, 29.384379347803243, 29.38437934780332, 29.528579479281543, 29.528579479281714]
N4 ablation contact no conversion [29.39137584550845, 29.391375845508538, 29.391375845508648, 29.535404177908855, 29.53540417790893, 29.53540417790897]
N4 ablation no stiffness [21.004649398203806, 21.16189209380473, 21.326986026433772, 21.392914555232647, 21.44902347105578, 21.52519335526908]
N4 isolated flat finite coupling first eight [8.0, 8.0, 8.000482346878231, 8.000482346878233, 8.000482346878236, 8.000535915945992, 8.000535915945996, 8.000889476451412]
N4 FLAT TWO DARK STATES RECOVERED; CURVED COMPARISON IS CONDITIONAL

```

### Executed stdout: Clock/entropy shared model

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
chosen first shortest used cotree cycle 59 original link (68, 94) length² 4 path occurrences 6 physical flux [(126, -1), (128, 1), (192, -1), (196, 1)]
contact and source Fourier norms by k [(-4, np.float64(0.0), np.float64(0.0)), (-3, np.float64(0.0), np.float64(0.0)), (-2, np.float64(0.000162963683961455), np.float64(0.009079934307448969)), (-1, np.float64(0.0007173702234994176), np.float64(0.0215086319698959)), (0, np.float64(0.02586345789054996), np.float64(0.215093933276842)), (1, np.float64(0.0007173702234994175), np.float64(0.0)), (2, np.float64(0.00016296368396145496), np.float64(0.0)), (3, np.float64(0.0), np.float64(0.0)), (4, np.float64(0.0), np.float64(0.0))]
projected one-body stiffness Haar pair eigen [5.918887611481889, 6.113448953934758, 6.308010296387629, 6.413398183481699, 6.548316730426828, 6.607959525934567, 6.742878072879696, 6.907908755481511, 7.0428273024266375, 7.125143424183906, 7.177745849371765, 7.319704766636774, 7.619653996183713, 7.754572543128841, 8.331399236885924] nonzero Fourier norms [(-4, np.float64(0.0)), (-3, np.float64(0.0)), (-2, np.float64(0.0)), (-1, np.float64(0.10767338031484387)), (1, np.float64(0.10767338031484387)), (2, np.float64(0.0)), (3, np.float64(0.0)), (4, np.float64(0.0))]
pair string electric diagonal range at m0 2.0 18.0 mode eig [6.900845176822117, 6.977938420030927, 7.225774283576047, 7.288556671312048, 7.30375583998501, 7.435526117498145, 7.457048940537296, 7.5237308987773615, 7.607074924822195, 7.858847218732541, 7.8962725302770425, 7.946242270356997, 8.328954625194037, 8.473067920467832, 8.679141939388156]
rank-one clock tau 0.125 activity per model unit 0.13085953332415645 sector joint matrix [[0.6521583414555014, 1.2226180814882133e-05, 3.3454071615130777e-06], [1.2226180814882135e-05, 0.17390081724098472, 5.646139221638953e-11], [3.3454071615130777e-06, 5.64613922163895e-11, 0.17390969801463854]] P3/P5 reversible directed pair-event ratio 3.6546166803063858 entropy production exactly 0
32 readout steps sector mass [np.float64(0.9995374623606115), np.float64(0.00035753320825845545), np.float64(0.00010500443137647774)] entropy increase 0.2478561116372271
ground two-sector-readout joint [[0.9997351733186282, 3.159281385892704e-05, 1.2950282847789428e-05], [9.086903872088123e-09, 9.771586691350036e-05, 4.448909949723842e-14], [2.696429043741065e-09, 4.234693035294392e-14, 0.00012255593433220253]] activity 0.00035643904100890467 initial projective entropy 0.002226464285221806 marginal disturbance 8.906262674725413e-05
rank-one clock tau 0.5 activity per model unit 0.3982928185571366 sector joint matrix [[0.6519837431375158, 0.00014258636042213096, 4.758354553979333e-05], [0.00014258636042213096, 0.17377044532422134, 1.1793617471860953e-08], [4.758354553979333e-05, 1.1793617471860953e-08, 0.1738654481391042]] P3/P5 reversible directed pair-event ratio 2.99654762596218 entropy production exactly 0
32 readout steps sector mass [np.float64(0.9917831050091689), np.float64(0.006110782765021308), np.float64(0.0021061122260233643)] entropy increase 0.6802937811381806
ground two-sector-readout joint [[0.9992725886025232, 0.00032629674019938806, 0.00018083107261160776], [1.0671302489495781e-07, 9.761823123116056e-05, 9.605805969350632e-12], [3.908601860834701e-08, 9.012641349874064e-12, 0.00012251953577234345]] activity 0.00101454726094663 initial projective entropy 0.002226464285221806 marginal disturbance 0.0010139640275353583
rank-one clock tau 1.0 activity per model unit 0.4158716696983181 sector joint matrix [[0.6517970819005829, 0.00023677919342877945, 0.0001400519494660529], [0.00023677919342877945, 0.1736761596788231, 1.0460600904510985e-07], [0.00014005194946605293, 1.0460600904510982e-07, 0.17377288692278633]] P3/P5 reversible directed pair-event ratio 1.6906526066327423 entropy production exactly 0
32 readout steps sector mass [np.float64(0.9839035128460596), np.float64(0.009212247437005484), np.float64(0.006884239717110409)] entropy increase 0.8429984123124128
ground two-sector-readout joint [[0.9991093453353546, 0.0002147095658823074, 0.00045566151409815635], [1.467372713265569e-07, 9.75781281109693e-05, 8.847956565359382e-11], [1.1419098023721336e-07, 7.918585697546996e-11, 0.0001224443606374989]] activity 0.0006706321758970235 initial projective entropy 0.002226464285221806 marginal disturbance 0.0013402203034573652
rank-one clock tau 2.0 activity per model unit 0.242516347560022 sector joint matrix [[0.6516611282014974, 0.00025048311170197, 0.00026230173027837477], [0.00025048311170197, 0.17366233640843873, 2.2395812022411797e-07], [0.00026230173027837477, 2.2395812022411797e-07, 0.17365051778986282]] P3/P5 reversible directed pair-event ratio 0.9549426587317517 entropy production exactly 0
32 readout steps sector mass [np.float64(0.9834671848031359), np.float64(0.005108457123116117), np.float64(0.011424358073900178)] entropy increase 0.9574361023915268
ground two-sector-readout joint [[0.9992669150925194, 0.0003866331961234732, 0.00012616812669237826], [7.858682933887699e-08, 9.764621781278293e-05, 1.4921973964171084e-10], [1.5228727254491623e-07, 1.1255920172762437e-10, 0.0001224062309718465]] activity 0.00025651622934796947 initial projective entropy 0.002226464285221806 marginal disturbance 0.0010251408974271917
CLOCK CHECK PASSED; no physical time, horizon or bath identification

```
