# Entropy Dynamics 20261209T183945Z — T1 charged spatial finite-step circular preference, exact loop event, waiting-time law

Conditional constructive mathematical results for the reduced spatial transfer. No physical gate closure; independent V1 and manager replay requested. RH paused.

## Source and scope

Manager 181751Z REPORT blob 76becf5adf48eeb9f25c97cca2bc205cee425472 (latest manager handoff, positive full-active local neutral gap, charged spatial extension & waiting law delegated); 135223Z all-N weak contact kernel proof blob 880c6d6fda1a4e1dcb99804b9e0ee0f628b68c69 commit 577caf647ecdea5653b38cff5634710ed1ff1f21; assignment 133500Z blob 684fe61c3156e679f01bcf4f026477f2d08875a2. STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, registry f777a4c9a7efccf274a2d9a72175c7632774f8fd and PROGRAMME fdc9292ae1d6697ffff10ac0149c028e0335814f relevant openings consulted. Previous own private checkpoint recovered by title search and public 173821Z REPORT read (blob 0e22a36b3ec5b9bece8f82c10500426791ee678a, commit d08b8daeed85e327e94ab0c01bba45ab883828f6). Seven Dec8 original packages and Dec9 excitation/clock baseline were recovered and inspected in earlier runs, still local, not reread all this run. Latest V1 180520Z blob 8b022c717cd540af9b22ee40418c716b1f02f6d7 rigorous H2 uniform survival in dense canonical RWA graph is a distinct Hamiltonian; J1 180240Z blob 2ff6f8ce4dfa28ffe4ff15ccad25ffa4db68b53c all-clock hidden-coordinate dominance is a different 28-active-mode coordinate trace; do not equate any of these with occupation counts below. Native tensor source exact Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, geometry prefix excluding Delta/eta. No measured numbers, frozen targets or fitted gains.

This run tests finite-g same/opposite circular trial states and gauge recoil on the previous two-site spatial model, with total matter charge 4 and fixed compensating charge −2 at each site. Neither density nor background is physically selected. Conditional unit step and unit rotor inertia, r=pi/e, R=r²; onsite K_v=2I five-mode band, hidden mu=(18x4,16x4), charges 1,2; h_a=z^T T_a z, matched Vsite=|z|²+sum mu |y|²/2−g Re(y*h)+g²|h|²/4, g=1 stripped equal unit point; L=R/2 sum directed links |x_next−e^(i q A)x_src|². K=G^(1/2) exp(−sum Vsite−L) G^(1/2). G independent normalized Gaussian matter convolution variance 1/R and rotor Fourier heat e^(−(E0²+E1²)/2). Gauge constraint E0−E1=q0−2, E1−E0=q1−2. Real static background implemented as character shift; conjugate/reflection combined antiunitary below preserves signed charges. Gauge-fix A0=0,A1=Phi. This is same conditional spatial action as previous neutral T1, not full native active transfer or canonical unit-mass Hamiltonian. Prior all-N local contact kernel (N>=4 two circular same-mode condensates) and N>=94 sufficient canonical literal occupation are inputs, not finite-g claims. Independent finite-step second-order sufficient N>=115 (V1 171252Z), distinct. Inherited exact lemmas used: both unit opposite circular w have T_a(w,w)=0 for every a (all-N theorem); M=sum T_a^2<I/7 (V1 150723Z and 171252Z). Native numeric frame independently reproduced same-source norms <2.36e−16 and M diagonal [0.1374677996 twice,0.1273944006 thrice]; exact claims rely on inherited proof.

## 1. Full finite coupling circular transfer diagonal preference: exact, no approximation in g

Use comparator reference C=G^(1/2) exp(−sum(|z|²+sum(mu−2)|y|²/2)) G^(1/2). Square completion and link positivity give 0<K<=C on all Fock states, with Gauss projection. Reference eigenbasis u_i=G^(1/2) M_c f_i/sqrt(t_i), and widths b_c(k)=sqrt(k(R+k/4)), spacing e(k)=acosh(1+k/(2R)). Both links diagonal terms are now in actual multiplication only; comparator vacuum scalar t_c includes two sites. For fixed holonomy Phi, complex conditional Gaussian precision of each vertex/hidden mode B_q=[[B,−conj(c)], [−c,B]], c=R(1+exp(−i q Phi))/2, B=b_c+R (vertex), B=b_c+R+1 (hidden). D(Phi)=product b_c²/(B²−|c|²) across 13 modes. Hidden integration is exact for coordinates with no hidden trial occupations: completing linear term yields exp(−X), X=g² sum |h|²/4−g² h† B_hidden^−1 h/4, 0<=X<=sum |h|²/4 for |g|<=1. The two circular trial states considered have two positive circular bosons on each site, no hidden or negative particles, E0=E1=0. Call same chirality ++ and opposite +−. They are orthonormal comparator-coordinate oscillator eigenstates, with identical reference weight exp(−4v), v=e(2).

Let B_v=sqrt(2R+1)+R, a=R²/B_v², t=cos²(Phi/2), x=a t. Vertex local physical Gaussian variance s=1/[B_v(1−x)], normalized oscillator-coordinate variance s_n=b_c(2)s. Cross-site same-species normalized covariance magnitude sqrt(x); distinct species independent (unitary polarization change). Conditional free diagonal integrand for opposite trial is exp(−4v) D s_n^4; for same trial multiply by P(x)=1+4x+x². Wick identity for proper correlated Gaussian with local variance s:
 E |z0|^(2m)|z1|^(2n)=m!n! s^(m+n) sum_{l=0}^{min(m,n)} binom(m,l) binom(n,l) x^l.
This gives P for m=n=2 and local weighted selected-species moment E|z_selected|²/s=alpha(x)=3(1+6x+3x²)/P. All unselected vertex modes at a site independent with free marginal. Because pure circular self-source T(w,w)=0, the extra trial quartic moment contains only cross terms for selected species. Wick and M bound imply, after both sites /4,
 E_same[X|Phi] <= s² [tr M+2(alpha−1) <w,M w>] <= s²[5+2(alpha−1)]/7.
Consequently P E X <= (9+48x+21x²)/(7 B_v²(1−x)²). The full interacting same trial diagonal is >= integral of free same trial times (1−E_same X) (e^-X>=1−X); opposite interacting diagonal <= its free one (X>=0). Thus ratio of same diagonal to opposite FREE diagonal is >=1+E[4x+x²−(9+48x+21x²)/(7B_v²(1−x)²)], with E over opposite free diagonal angular weight D s_n^4. Hidden determinant factors are symmetric under t->1−t since cos² Phi=(2t−1)². Vertex factors increasing t. Arcsine law for t symmetric, so E t>=1/2 by pairing t and 1−t.

Exact rational certificate: 133/100<R<134/100; 81/25<B_v<163/50; 4/25<a<9/50. For x in [0,9/50], f(x)=(9+48x+21x²)/(7(81/25)²(1−x)²) convex (nonnegative power series), hence bounded by endpoint chord intercept 625/5103 and slope 35500000/25734429<4. Dropping x² and using E x >=2/25 gives exact lower margin 56078557/643360725>8/100. Therefore at every |g|<=1:
  **K_same diagonal > (699439282/643360725) K_opposite,free diagonal >= (699439282/643360725) K_opposite,interacting diagonal.**
Ratio >1.08716503. The energy-like negative log of the diagonal differs by at least log(1.08716503) (not true eigenenergy). This is a finite-coupling polarization preference in the spatial transfer even when isolated local contact is dark. Mechanism is bosonic cross-site coherence; onsite recoil/quartic loss bounded by actual native T. Not a fitted parameter, not a proof of charged ground chirality or an independently identified physical action. Ordinary free spatial hopping already distinguishes these particular localized Fock trials through exchange correlations; do not attribute entire effect to nonlinear contact.

Symmetry: real C3 rotates two diagonal quadrupoles by ±120° and cyclically permutes transverse triplet, with corresponding native hidden action (previous exact A4 covariance). Uniform background and polarization-independent G,L commute with C3, matched onsite T equivariant at equal unit gain (independent g_a may break C3; diagonal inequality still valid because |g_a|<=1). Combined antiunitary J f(x,A)=overline(f(conj x,−A)) preserves signed matter charge and E, commutes with real action and real C3. Thus each exact full charged sector with C3 character omega and omega² has identical spectrum, including all virtual recoil, and no symmetric term splits conjugate same-circular handedness pair. Their total charge4 C3 characters are omega or omega²; opposite trial has trivial character. This protects any nontrivial-sector eigenspace against single-handed splitting, but does not show it lies below trivial-sector ground or that there are exactly two lowest states. Could have other degeneracies. Native symmetries must be maintained for assertion.

## 2. Exact charged loop event in full infinite occupation space

Take same-circular trial as above with uniform flux ell=0 or ell=1. Nonzero offdiagonal is controlled by first Fourier coefficient of same-trial interacting integrand. The free angular weight is proportional to D_hidden(t) f(t), f(t)=(1−a t)^−9 P(a t); hidden determinant even and increasing in u=|2t−1|. For t>=1/2, derivative log f >=9a, so paired weight imbalance (f(t)−f(1−t))/(f(t)+f(1−t)) >= tanh(9a u/2). The sum f(t)+f(1−t) increases with u by convexity of f. Under symmetric arcsine angular law, weighted E u²>=1/2 since this paired weight and hidden factor increase with u. Tanh concavity gives tanh(9a u/2)>=u tanh(9a/2), hence free Fourier ratio c1_free/c0_free >= tanh(9a/2)/2 >3/10 (rational Taylor lower exp(9*4/25)>4). At x<=9/50, alpha<=4, so E_same X<=11/[7(81/25)²(1−9/50)²]. |cos Phi|<=1 and 1−exp(−X)<=X now give c1_interacting/c0_free>59734861/772032870=.07737346857. Event matrix element normalized by comparator vacuum equals e^(−1/2) exp(−4v) times same angular coefficient (if angular c0 excludes reference factor), hence strictly positive even at g=1 and without truncating full Fock space. For total charge4 absolute lower: vertex b_c/B>1/2, hidden b_c>8 and b_c/B>3/4; D> (1/2)^10 (3/4)^16, s_n^4>(1/2)^4, exp(−4v)>3^−8 (v<2,e<3), sqrt rotor factor>1/2. Executed exact rational bound normalized |K_01|>3.60705e−12. Comparator squared trace upper (unprojected) <=(4/3)^20 (16/15)^32 9 using e(2)>1, e(14)>2 and rotor Gaussian sum<3; inherited exact spacing bounds from 173821Z. Hence reversible endpoint joint law event probability >10^−30 (stronger rational approx 1.1625e−27) for same full charge4 Gauss sector, not just chosen compression. Very conservative absolute bound. Unlike numerical QMC artifacts, strict event existence certified. No arrow of physical time follows from positive reversible activity.

## 3. Explicit full m=0 and selected m=1 spatial matrix with truncation error

All signed-charge4 positive configurations across 26 complex oscillators (two sites), plus selected m=1 recoil states: every circular-doublet positive parent config, adding one positive and one negative vertex quantum of same oscillator at either site; this is only a selected subset, not complete m=1. Full m=0 includes hidden positive single/pairs and all five vertex polarizations. Gauss flux cut F=1,2. Helicity rotate native vertex and hidden tensors via C3 eigenspaces; all configurations in fixed C3 character j use exact covariance; QMC sample 53 variables incl angle, correlated vertex and hidden coordinates normalized as in previous model, conditional hidden mean integrated by importance shift. Hermite factor for n+,n− in one mode:
 sum_{k=0}^{min(n+,n−)} (-1)^k k! binom(n+,k) binom(n−,k) u^(n+−k) ubar^(n−−k)/sqrt(n+!n−!).
Gram K samples PSD, complex entries retained, not forced real in helicity basis. F1 j0/j1 m0 dims 1189/1175, with selected recoil j0 1379 and j1 similarly; F2 m0 2351/2325.

New rigorous *occupation plus flux truncation* spectral error formula, even though bound too weak for actual gap: choose P containing complete positive m=0 configs in fixed charge/character and both |E|<=F; reference comparator diagonal in this basis with all e_hidden>=2v (e(14)>2v follows 3R>2 from comparing coshes). Omitted negative charge weight >=1 costs at least (4+2)v, or outside flux bound costs >=4v+(F+1)^2/2. Therefore ||QCQ||/t_c<=tau=exp(−min(6v,4v+(F+1)^2/2)). K/t_c positive compact and <=C/t_c. Decompose K=K^(1/2) P K^(1/2)+K^(1/2) Q K^(1/2); nonzero eigenvalues first summand equal those of PKP, second norm <=tau t_c. Minmax/Weyl yields each retained eigenvalue λ_j(PKP)<=λ_j(full)<=λ_j(PKP)+tau t_c. Applies also when selected recoil added. Exact formula is rigorous but quadrature Ritz values not certified. At F1 tau=.001318146, F2 .000961233, while sampled λ_top~1.6e−6, so not adequate; no charge-four ground order certified. This is a usable rigorous refinement strategy: include all comparator states with energy below cutoff E*, error <=exp(−E*). Stronger spatial comparator or low-rank resolvent residual needed for tractability.

QMC initial g=0 hopping-off control with equal per-site charge has spurious flux activity .09-.10 and top E~5.62-5.87; exact flux activity must be zero, so high-degree direct QMC fails accuracy. Do NOT treat apparent ground chirality, hidden count or small gaps as resolved. g=1 F1 m0 approximate E_top j0=13.3173,13.3098 scrambles, j1=13.3021,13.2553. With selected recoil j0=13.3168,13.2621; F2 j0=13.2639,13.2633, j1=13.2531,13.2024; spread comparable to supposed splitting. Apparent j1 preference not reliable. Virtual recoil can change sampled weights, cannot infer actual size. All executed assertions passed but no certified finite-g Ritz values. The proof in sections 1–2 is independent of these estimates.

Deterministic alternative g=0: analytically integrate all Gaussian monomial moments, block by conserved species total (76/75 blocks); 64 and 128 holonomy samples reproduce all Ritz eigenvalues to <1e−18 absolute (analytic Gaussian moments exact, Fourier quadrature floating). For complete m0 F1 hopping-off diagonal E_top=6.3712315011 both j=0,1; hopping-on=13.6149226818 identical top for both sectors. Control no hopping should have no flux changes. Formula for moment E conj(u0)^a conj(u1)^b u0^c u1^d divided by sqrt(a!b!c!d!): if a+b=c+d, sum over n= max(0,c−b)..min(a,c) of sqrt(a!b!c!d!) s_n^(b−c+2n) C10^(a−n) conj(C10)^(c−n)/(n!(a−n)!(c−n)!(b−c+n)!), otherwise zero; multiply determinant weight, phase Fourier, free energy factors. Exact g=0 control proves direct full QMC cannot resolve degeneracy. For g=1 independent deterministic one-dimensional conditional Jensen with exact Gaussian hidden integration and weighted quartic moment (floating diagnostic): same diagonal lower 4.720552651e−7, opposite free upper 3.759265566e−7; free same 5.593493031e−7. Same lower minus opposite upper 9.61287e−8 consistently 128,512,2048 points. Exact cruder certificate above sufficient without floating acceptance.

## 4. Operational waiting law from same charge4 state, no assumed exponential waiting

Given any declared basis of K, stationary two-slice endpoint joint J_ij=|K_ij|²/Tr K², pi_i=sum_j J_ij, R_ij=J_ij/pi_i. Reversible R: pi R=pi, stationary entropy production zero, but loop theorem gives positive events. As before this is a constructed measured Markov extension, not necessarily native Lorentzian dynamics. Define event if E links change; killed no-event matrix Q_ij=R_ij 1(no flux change). For initial p, P(no event in n steps)=p Q^n 1. Stationary S_n=pi Q^n 1; activity A=1−S_1. Post-event (Palm) distribution q=(pi−pi Q)/A, and exact Palm survival T_n=q Q^n1=(S_n−S_{n+1})/A. Thus mean Palm wait=sum_n>=0 T_n=(1−S_infinity)/A; equals 1/A only if stationary no permanently inactive component. Do not assume this from connectivity of QMC artifacts. Reversibility makes Q selfadjoint in pi: S_2=||Q1||_pi² >=S_1², equality iff one-step event chance constant on stationary support. This is an exact explanation for non-geometric waiting, no waiting law or external clock inserted. For arbitrary p, single-step entropy production KL(p_i R_ij || p'_j R_ji)=D(p||pi)−D(p'||pi), same proof as neutral prior. Finite QMC chains have all nonzero rows, cannot infer exact full irreducibility.

Alternate restricted clock calculation: same circular state with loop flux range F=1,2,4, opposite two circular trial states in trivial C3 sector (mixing allowed). Integrate hidden Gaussian exactly before 21D Sobol over vertex+holonomy, 2^15 two scrambles, not full ground or full matter basis. Same circular conjugate sector exactly isospectral, opposite pair antiunitarily symmetrized. F4 g=1 same trial seed 271828: zero-flux diagonal 4.67386e−7, activity .20204678, entropy rate .56181188, electric-center entropy .79291213, S_2=.64924930 vs geometric .63672934, Palm mean 4.94935, stationary residual mean 6.11097. Other scramble activity .20659667, S2 .64230488 vs .62948884; no error certificate. Opposite trial g=1 F4 seed271828 activity .14780245, entropy rate .45750446, electric center entropy .76101863, S2 .73416921 vs geometric .72624066, Palm mean 6.76579, stationary residual mean 8.54686. Other scramble .14860973. This is an interesting conditional waiting-law contrast; no native preparation selected. Exact identities numerically checked at n=0..127, inverse fundamental matrix (finite numerical Q spectral radius<1), and two initial states (max-stationary-mass point and uniform). In g=0 opposite block actual species conservation can leave independent components; tiny sample cross-sector elements spuriously mix, so do not claim unique physical relaxation. See full outputs. Entropy production remains zero at stationarity despite reversible event counts. Clock time unit and measuring environment not derived. Electric center entropy at fixed spatial boundary calculated from same rho=K²/Tr K², previous independent-cell additivity scope only; no horizon area identification. This run prioritizes manager charged/waiting handoff; T2 rotate next same-measure scale action with E2 (previous 173821Z T2 conditional PV positive and scale law, not actual cosmology).

## 5. Manager register and next
T1-QO-C3 (owner Entropy Dynamics, checker V1/Manager): independently replay rational finite-g polarization preference and charge4 loop lower; check inherited exact all-N dark source/M inequality and C3 antiunitary on spatial Gauss with fixed background. Closure of mathematical subproblem = proof of strict same vs opposite localized diagonal and event in full infinite Fock space; not ground-state eigenvalue or physical identification. T1-QO-charged spectra: use deterministic conditional hidden Gaussian integration, block resolvent with spatial free bound, symmetry-resolved true spectral intervals j0 vs j1 with tail < splitting; certify true ground multiplicity, distinction between spatial exchange and native self-energy. Inputs full active reduction justification, exact spatial gauge action, charge scale/clock inertia; physical gate needs these, and physical observable. T1 clock instrument: derive actual dynamical readout and waiting from primitive chronology; compare conditional Palm vs stationary waiting, no entropy clock identification by definition. T2 oldest independent ready scale action with E2, compare actual stress observables, no 9/13 identification. No real measured data used this run. No original source, RH archive, schedule or protected workflow edits. No notification candidate.

## 6. Reproduction

Extract native source `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py`. Save the seven source blocks below as indicated, run in same directory with numpy/scipy and standard Python: `OPENBLAS_NUM_THREADS=1 python -u entropy_charged_spatial_step.py nov7.py`, `OPENBLAS_NUM_THREADS=1 python -u entropy_charged_spatial_wick.py nov7.py`, `python entropy_charged_chirality_certificate.py`, `OPENBLAS_NUM_THREADS=1 python -u entropy_charged_circular_clock.py nov7.py`. First Wick attempt failed from nested __file__.replace recursion; fixed dependency loader to Path.with_name, rerun successful, no formula change. Main full QMC executed original equivalent loader with direct invocation; final code changes only loader. Source block dependencies are minimal prefixes of previous local scripts. Independent certificate of inherited tensor M<I/7: V1 171252Z REPORT and replay cert.py; all-number kernel proof Manager 135223Z report/replay. All four final calculations exited 0 and reached stated assertions. Floating diagnostic output may last-bit vary; exact rational inequalities deterministic. No external CI or independent new result validation yet.

### entropy_charged_spatial_step.py
```python
"""Charge-four, two-site, finite-step spatial Gauss transfer.
Reference comparator eigenbasis, explicit signed recoil and C3 sectors.
Run: OPENBLAS_NUM_THREADS=1 python -u entropy_charged_spatial_step.py nov7.py
"""
from pathlib import Path
exec(Path(__file__).with_name("entropy_spatial_step_clock.py").read_text().split("def profiles():")[0])
from collections import Counter
from scipy.special import factorial
from scipy.linalg import eigvalsh
def entropy(p):
    p=np.asarray(p);p=p[p>0];return float(-p@np.log(p))

# C3 real orthogonal rotation. Hidden representation induced from tensors.
Gv=np.eye(5);Gv[:2,:2]=[[-.5,-np.sqrt(3)/2],[np.sqrt(3)/2,-.5]]
Gv[2:,2:]=[[0,1,0],[0,0,1],[1,0,0]]
Gh=np.zeros((8,8))
for sl in (slice(0,4),slice(4,8)):
    a=T[sl].reshape(4,-1)
    aa=np.einsum("aij,ik,jl->akl",T[sl],Gv,Gv).reshape(4,-1)
    Gh[sl,sl]=aa@np.linalg.pinv(a)
    assert np.linalg.norm(aa-Gh[sl,sl]@a)<1e-10
assert np.linalg.norm(Gh.T@Gh-np.eye(8))<1e-10
assert np.linalg.norm(Gh@Gh@Gh-np.eye(8))<1e-10
# Orthogonal complex basis: preserve vertex diagonal doublet separately.
def helicity(G):
    vals,V=np.linalg.eig(G);j=np.rint(np.angle(vals)*3/(2*np.pi)).astype(int)%3
    out=[];lab=[]
    for m in range(3):
        W=V[:,j==m]
        if W.size:
            U,_=np.linalg.qr(W);out.append(U);lab.extend([m]*W.shape[1])
    U=np.column_stack(out);lab=np.array(lab)
    assert np.linalg.norm(G@U-U*np.exp(2j*np.pi*lab/3))<1e-10
    return U,lab
from scipy.linalg import block_diag
pieces=[helicity(Gv[:2,:2]),helicity(Gv[2:,2:]),helicity(Gh[:4,:4]),helicity(Gh[4:,4:])]
W=block_diag(*(x[0] for x in pieces));lab=np.concatenate([x[1] for x in pieces])
assert np.linalg.norm(W.conj().T@W-np.eye(13))<1e-10
assert set(lab[:2])=={1,2}
print("C3 helicities",lab.tolist(),"circular self-source norms",
      [np.linalg.norm(np.einsum("aij,i,j->a",T,W[:5,i],W[:5,i])) for i in (0,1)],flush=True)

# Comparator basis k_c: onsite hidden softened by 2, no spatial gradient.
kc=np.r_[np.repeat(2.,5),mu-2]
bc0=np.sqrt(kc*(rr+kc/4));ec=np.arccosh(1+kc/(2*rr))
vstep=ec[0];assert min(ec[5:])>2*vstep
print("comparator spacings",ec[[0,5,9]].tolist(),"N4 negative-charge tail",np.exp(-6*vstep),flush=True)

@lru_cache(None)
def across(n):
    return [a+b for j in range(n+1) for a in configs(j) for b in configs(n-j)]
q2=np.tile(qmode,2);l2=np.tile(lab,2);e2=np.tile(ec,2)

def build(j,F,recoil,full=True):
    z=(0,)*26
    pp=across(4)
    if not full:
        # Smaller hierarchy: all positive modes at equal site charge 2.
        pp=[p for p in pp if np.dot(p[:13],qmode)==2]
    states={(p,z) for p in pp}
    if recoil:
        # All circular-doublet parent occupations, both spatial sites;
        # add one + and one - vertex quantum (same mode, zero recoil charge).
        # Exact C3-invariant selected subset; not complete m=1.
        for p in across(4):
            if any(p[i] for i in range(26) if i%13 not in (0,1)):continue
            for i in [t for t in range(26) if t%13<5]:
                a=list(p);a[i]+=1;b0=list(z);b0[i]=1
                states.add((tuple(a),tuple(b0)))
    states=sorted((p,m) for p,m in states if np.dot(np.array(p)-m,l2)%3==j)
    st=[]
    for idx,(p,m) in enumerate(states):
        q=np.dot(np.array(p)-m,q2);assert q==4
        q0=np.dot(np.array(p[:13])-m[:13],qmode)-2
        for f in range(-F,F+1):
            f0=f+q0
            if abs(f0)>F:continue
            E=np.dot(np.array(p)+m,e2)+(f0*f0+f*f)/2
            st.append((idx,f0,f,E))
    return states,np.array(st)

def samples(pow,seed,g,spatial):
    raw=qmc.Sobol(53,scramble=True,seed=seed).random_base2(pow)
    phi=2*np.pi*raw[:,0];a=ndtri(np.clip(raw[:,1:],1e-15,1-1e-15))
    x=((a[:,:26]+1j*a[:,26:])/np.sqrt(2)).reshape(-1,2,13)
    bc=bc0+spatial*rr+np.r_[np.zeros(5),np.ones(8)]
    c=spatial*rr/2*(1+np.exp(-1j*phi[:,None]*qmode))
    det=bc**2-abs(c)**2
    x[:,0,:]*=np.sqrt(bc/det)
    x[:,1,:]=x[:,1,:]/np.sqrt(bc)+c*x[:,0,:]/bc
    hv=g*np.einsum("aij,nsi,nsj->nsa",T,x[:,:,:5],x[:,:,:5])
    m0=(bc[5:]*hv[:,0,:]+c[:,5:].conj()*hv[:,1,:])/(2*det[:,5:])
    m1=(c[:,5:]*hv[:,0,:]+bc[5:]*hv[:,1,:])/(2*det[:,5:])
    ex=-np.sum(abs(hv)**2,axis=(1,2))/4+np.real(np.sum(hv[:,0,:].conj()*m0+hv[:,1,:].conj()*m1,axis=1))/2
    assert ex.max()<1e-10
    x[:,0,5:]+=m0;x[:,1,5:]+=m1
    w=np.exp(ex+np.sum(np.log(bc0**2/det),axis=1))
    return (x@W.conj()*np.sqrt(bc0)).reshape(-1,26),phi,w

def mat(j,F,recoil,pow,seed,g=1,spatial=1,full=True):
    states,st=build(j,F,recoil,full)
    u,phi,w=samples(pow,seed,g,spatial)
    A=[];cache={}
    for p,m in states:
        f=np.ones(len(u),complex)
        for i,(n,k) in enumerate(zip(p,m)):
            if not n+k:continue
            key=i,n,k
            if key not in cache:
                cache[key]=sum((-1)**s*math.factorial(s)*math.comb(n,s)*math.comb(k,s)*u[:,i]**(n-s)*u[:,i].conj()**(k-s) for s in range(min(n,k)+1))/np.sqrt(math.factorial(n)*math.factorial(k))
            f*=cache[key]
        A.append(f)
    X=np.column_stack(A)[:,st[:,0].astype(int)]
    X*=np.exp(1j*phi[:,None]*st[:,2])*np.exp(-st[:,3]/2)*np.sqrt(w[:,None]/len(w))
    K=X.conj().T@X
    assert np.max(abs(K-K.conj().T))<1e-11
    return K,states,st

def summarize(K,states,st,j,F,recoil,full):
    d,U=eigh(K);assert d.min()>-1e-11
    p=np.array([states[int(i)][0] for i in st[:,0]]);m=np.array([states[int(i)][1] for i in st[:,0]])
    # Ground eigenvector content, signed local recoil, hidden population.
    top=abs(U[:,-1])**2
    circ=np.zeros(len(st),bool);pure=np.zeros(len(st),bool);same=np.zeros(len(st),bool)
    for k,(a,b0) in enumerate(zip(p,m)):
        if b0.sum():continue
        if a[0]+a[1]==2 and a[13]+a[14]==2:
            pure[k]=True
            if max(a[0],a[1])==max(a[13],a[14])==2:
                circ[k]=True;same[k]=a[0]==a[13]
    pp=p+m;h3=pp[:,5:9].sum(1)+pp[:,18:22].sum(1)
    h5=pp[:,9:13].sum(1)+pp[:,22:26].sum(1)
    joint=abs(K)**2;Z=joint.sum();joint/=Z;pi=joint.sum(1)
    flux=st[:,1:3];event=np.any(flux[:,None,:]!=flux[None,:,:],axis=2)
    # Markov first-event waiting time: killed no-event transition matrix.
    tr=joint/pi[:,None];Q=tr*(~event);activity=joint[event].sum()
    assert np.max(abs(pi@tr-pi))<1e-11
    survival=[float(pi@np.linalg.matrix_power(Q,t)@np.ones(len(pi))) for t in (1,2,4,8,16,32)]
    # E[N] under stationarity Palm start after event: 1/activity (Kac).
    palm=(joint*event).sum(0)/activity
    palm_tail=[float(palm@np.linalg.matrix_power(Q,t)@np.ones(len(pi))) for t in (1,2,4,8,16,32)]
    assert abs(survival[0]-(1-activity))<1e-10
    print("sector,F,recoil,full,dim",j,F,recoil,full,len(st),"Z",Z,"E top",(-np.log(d[-5:][::-1])).tolist(),
          "ground pure/dark/same chirality",float(top@pure),float(top@circ),float(top@same),
          "ground hidden3,5,recoil",[float(top@h3),float(top@h5),float(top@(m.sum(1)>0))],
          "activity",activity,"stationary waiting survival",survival,"Palm survival",palm_tail,
          "mean Palm wait",1/activity,"record entropy",sum(pi[i]*entropy(tr[i]) for i in range(len(pi))),flush=True)
    # Certified operator tail: full=m0 all positive configurations in sector.
    # Reference comparator diagonal; omitted m>=1 or a flux outside [-F,F].
    # all positive vertices and hidden charge weights satisfy ec>=q*vstep.
    if full:
        tau=np.exp(-min(6*vstep,4*vstep+(F+1)**2/2))
        print("conditional exact complement norm formula",tau,"Ritz top numerical",d[-1],"upper formula",d[-1]+tau,flush=True)
    # Exact conditional density diagonal transfer alphabet; no unit time.
    return d[-1],activity

print("native charged spatial comparison; no adjustable inputs",flush=True)
for j,F,recoil,full,pow,g,sp in [
    (0,1,False,False,12,0,0),(1,1,False,False,12,0,0),
    (0,1,False,True,13,1,1),(1,1,False,True,13,1,1),
    (0,1,True,True,13,1,1),(1,1,True,True,13,1,1),
    (0,2,False,True,13,1,1),(1,2,False,True,13,1,1)]:
    out=[]
    for seed in (271828,161803):
        K,states,st=mat(j,F,recoil,pow,seed,g,sp,full)
        out.append(summarize(K,states,st,j,F,recoil,full))
    print("scramble gap on top eigenvalue,activity",np.abs(np.subtract(*out)).tolist(),flush=True)
print("ALL REACHED ASSERTIONS PASSED; numerical charged spatial compression, not a physical closure.")
```

### entropy_charged_spatial_wick.py
```python
"""Deterministic Gaussian free blocks and finite-g circular trial bounds.
Same comparator basis, spatial Gauss, no QMC; numerical 1D trapezoid only.
"""
exec(open(__file__.replace("entropy_charged_spatial_wick.py","entropy_charged_spatial_step.py")).read().split('print("native charged spatial comparison')[0])
from math import factorial as fac

def gaussian(phi,sp=1):
    bc=bc0+sp*rr+np.r_[np.zeros(5),np.ones(8)]
    c=sp*rr/2*(1+np.exp(-1j*phi[:,None]*qmode))
    de=bc**2-abs(c)**2
    s=bc0*bc/de
    cov=bc0*c/de
    D=np.prod(bc0**2/de,axis=1)
    return s,cov,D,bc

def wick(a,b,c,d,s,cv):
    assert a+b==c+d
    out=np.zeros(len(s),complex)
    for n in range(max(0,c-b),min(a,c)+1):
        out+=s**(b-c+2*n)*cv**(a-n)*cv.conj()**(c-n)/(fac(n)*fac(a-n)*fac(c-n)*fac(b-c+n))
    return out*np.sqrt(fac(a)*fac(b)*fac(c)*fac(d))

def free_blocks(j,F,Nphi,sp):
    states,st=build(j,F,False,True)
    p=np.array([states[int(i)][0] for i in st[:,0]])
    N=p[:,:13]+p[:,13:]
    groups={}
    for i,n in enumerate(N):groups.setdefault(tuple(n),[]).append(i)
    phi=2*np.pi*np.arange(Nphi)/Nphi;s,cv,D,bc=gaussian(phi,sp)
    values=[];best=None
    for n,ids in groups.items():
        vals=np.zeros((len(ids),len(ids)),complex)
        active=np.flatnonzero(n)
        for ii,i in enumerate(ids):
            for jj,k in enumerate(ids[:ii+1]):
                f=D.astype(complex)
                for a in active:
                    f*=wick(p[i,a],p[i,13+a],p[k,a],p[k,13+a],s[:,a],cv[:,a])
                f*=np.exp(1j*(st[k,2]-st[i,2])*phi)
                vals[ii,jj]=np.mean(f)*np.exp(-(st[i,3]+st[k,3])/2)
                vals[jj,ii]=vals[ii,jj].conj()
        z,U=eigh(vals);assert z.min()>-1e-12
        values.extend(z.tolist())
        if best is None or z[-1]>best[0]:
            best=(z[-1],n)
    values=np.array(sorted(values))
    print("free exact-Wick control j,F,angles,spatial",j,F,Nphi,sp,"dim",len(st),"blocks",len(groups),
          "largest E",(-np.log(values[-5:][::-1])).tolist(),"top species counts",best[1],flush=True)
    return values

# Free diagonal for a state with two circular quanta per site, zero electric
# flux. The interacting hidden vacuum integration yields weight exp(-X).
# Jensen per holonomy yields a computable rigorous-form diagonal lower,
# once the 1D integration and input constants are certified.
Th=np.einsum("aij,ik,jl->akl",T,W[:5,:5],W[:5,:5])
def two_moment(m,n,s,rho2):
    return fac(m)*fac(n)*s**(m+n)*sum(math.comb(m,k)*math.comb(n,k)*rho2**k for k in range(min(m,n)+1))
def trial(i,j,Nphi):
    phi=2*np.pi*np.arange(Nphi)/Nphi;s,cv,D,bc=gaussian(phi)
    V=s[:,0]/bc0[0];rho2=abs(cv[:,0]/s[:,0])**2
    B0=np.zeros(5,int);B1=np.zeros(5,int);B0[i]=2;B1[j]=2
    # Normalized weight for trial monomials, in comparator oscillator coordinates.
    moment=np.ones(len(phi))
    for k in range(5):
        moment*=two_moment(B0[k],B1[k],s[:,0],rho2)
    moment/=4
    # Weighted local moments for X <= sum |h|²/4. Since each circular
    # species is invariant under simultaneous phase rotation, only identical
    # unordered mode pairs survive h†h. All matrices computed from native T.
    EX=np.zeros(len(phi))
    for site in (0,1):
        E1=[];E2=[]
        for k in range(5):
            a,b0=B0[k],B1[k];den=two_moment(a,b0,V,rho2)
            E1.append(two_moment(a+(site==0),b0+(site==1),V,rho2)/den)
            E2.append(two_moment(a+2*(site==0),b0+2*(site==1),V,rho2)/den)
        for k in range(5):
            EX+=np.sum(abs(Th[:,k,k])**2)*E2[k]/4
            for l in range(k):
                EX+=np.sum(abs(Th[:,k,l])**2)*E1[k]*E1[l]
    common=D*moment*np.exp(-4*vstep)
    lo=np.mean(common*np.exp(-EX));hi=np.mean(common)
    # Sharp alternative upper bound by Jensen is not available; comparison
    # uses same-sector lower against opposite-sector free diagonal upper.
    print("circular trial j0,j1",i,j,"angles",Nphi,"finite-g diagonal Jensen lower,free upper",lo,hi,
          "mean weighted X upper",np.mean(common*EX)/hi,flush=True)
    return lo,hi

for j in (0,1):
    for sp in (0,1):
        x=free_blocks(j,1,64,sp)
        y=free_blocks(j,1,128,sp)
        print("free deterministic refinement max",np.max(abs(x-y)),flush=True)
for n in (128,512,2048):
    sam=trial(0,0,n);opp=trial(0,1,n)
    print("same lower minus opposite upper",sam[0]-opp[1],"free same/opposite",sam[1]/opp[1],flush=True)
print("ALL REACHED ASSERTIONS PASSED. Deterministic 1D floating quadrature, conditional bounds.")
```

### entropy_charged_chirality_certificate.py
```python
"""Exact rational finite-g same/opposite circular trial comparison.
Inherits native all-number circular h_a(w,w)=0 and M=sum T_a²<I/7.
No fitted coefficient. Proof in report."""
from fractions import Fraction as F
from math import factorial,exp

def atan_bounds(x,n):
    s=sum((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n))
    t=s+(-1)**n*x**(2*n+1)/F(2*n+1)
    return min(s,t),max(s,t)
a,b=atan_bounds(F(1,5),12);c,d=atan_bounds(F(1,239),5)
pl,pu=16*a-4*d,16*b-4*c
el=sum(F(1,factorial(j)) for j in range(16));eu=el+F(17,16*factorial(16))
Rl,Ru=F(133,100),F(134,100)
assert Rl<(pl/eu)**2<(pu/el)**2<Ru
# Comparator vertex width sqrt(2R+1); actual conditional Gaussian
# precision B=sqrt(2R+1)+R.
bl,bu=F(191,100),F(192,100)
assert bl**2<2*Rl+1<2*Ru+1<bu**2
Bl,Bu=bl+Rl,bu+Ru
xmin,xmax=F(4,25),F(9,50)
assert xmin<Rl**2/Bu**2<Ru**2/Bl**2<xmax
# The ratio same/opposite free diagonals at a fixed holonomy is
# P(x)=1+4x+x². Same-trial quartic mean X satisfies
# P E[X] <= (9+48x+21x²)/(7 B²(1-x)²).
# This convex function is bounded above by the endpoint chord.
def f(x):return (9+48*x+21*x*x)/(7*Bl**2*(1-x)**2)
intercept=f(F(0));slope=(f(xmax)-intercept)/xmax
assert slope<4
# Opposite free trial weight proportional to D(phi)*s_norm(phi)^4;
# hidden determinant factors symmetric under t -> 1-t, vertex factors
# increasing t=cos²(phi/2). Hence E t>=1/2, E x>=xmin/2.
margin=(4-slope)*xmin/2-intercept
assert margin>F(2,25)
print("R bounds",Rl,Ru,"B bounds",Bl,Bu,"xmax interval",xmin,xmax)
print("convex chord intercept",intercept,float(intercept),"slope",slope,float(slope))
print("same-circular exact ratio over opposite free upper >",1+margin,float(1+margin))
print("strict relative lower excess",margin,float(margin),"exceeds 8 percent")
# Charged same-circular loop event between global flux ell=0 and ell=1.
# Free angular weight f(t)=(1-a*t)^-9 P(a*t), P=1+4x+x²,
# multiplied by hidden determinant symmetric about t=1/2.
# Pairing t and 1-t gives conditional imbalance >=tanh(9*a*u/2)
# for u=|2t-1|. f is convex and increasing; symmetric hidden factor
# increases with u, so weighted E[u²]>=1/2. tanh concavity implies
# c1free/c0free >= (1/2)*tanh(9*a/2)>3/10.
assert sum((9*xmin)**j/F(factorial(j)) for j in range(6))>4
# alpha=3*(1+6x+3x²)/(1+4x+x²) <=4 on [0,xmax].
assert 2*xmax+5*xmax*xmax<1
EXmax=F(11)/(7*Bl**2*(1-xmax)**2)
loopmargin=F(3,10)-EXmax
assert loopmargin>F(7,100)
print("charged c1(g)/c0(free) strict lower",loopmargin,float(loopmargin))
# Unscaled lower for c0(free), in comparator vacuum normalization.
# b0_h>8, B_h/b0_h<1+(R+1)/8<4/3, vertex b0/B>1/2.
# D >=(1/2)^10*(3/4)^16; normalized vertex variance >=1/2.
# v<2 (1+1/Rlo<cosh 2, cosh 2>3); e<3.
assert 14*(Rl+F(14,4))>64 and 1+(Ru+1)/8<F(4,3)
assert bl/Bu>F(1,2) and 1+1/Rl<3 and eu<3
c0lo=F(1,2)**14*F(3,4)**16*F(1,3)**8
# rotor offdiagonal sqrt multiplier e^-1/2 >1/2.
amp=loopmargin*c0lo/2
Z2up=F(4,3)**20*F(16,15)**32*9
# Previous rational clock certificate proves v>1, e_hidden>2.
fraction=2*amp*amp/Z2up
assert fraction>F(1,10**30)
print("charged normalized loop amplitude lower",float(amp),
      "full charge-four event fraction lower",float(fraction))
print("ALL EXACT RATIONAL ASSERTIONS PASSED.")
```

### entropy_charged_circular_clock.py
```python
"""Small circular-trial spatial clock, hidden Gaussian integrated exactly.
Not the full spatial ground state. Reversible endpoint process, waiting law."""
from pathlib import Path
exec(Path(__file__).with_name("entropy_charged_spatial_step.py").read_text().split('print("native charged spatial comparison')[0])

def reduced(pow,seed,g,F,opposite):
    a=qmc.Sobol(21,scramble=True,seed=seed).random_base2(pow)
    phi=2*np.pi*a[:,0];w0=ndtri(np.clip(a[:,1:],1e-15,1-1e-15))
    z=((w0[:,:10]+1j*w0[:,10:])/np.sqrt(2)).reshape(-1,2,5)
    B=bc0+rr+np.r_[np.zeros(5),np.ones(8)]
    c=rr/2*(1+np.exp(-1j*phi[:,None]*qmode))
    det=B**2-abs(c)**2
    z[:,0,:]*=np.sqrt(B[:5]/det[:,:5])
    z[:,1,:]=z[:,1,:]/np.sqrt(B[:5])+c[:,:5]*z[:,0,:]/B[:5]
    hv=g*np.einsum("aij,nsi,nsj->nsa",T,z,z)
    m0=(B[5:]*hv[:,0,:]+c[:,5:].conj()*hv[:,1,:])/(2*det[:,5:])
    m1=(c[:,5:]*hv[:,0,:]+B[5:]*hv[:,1,:])/(2*det[:,5:])
    X=np.sum(abs(hv)**2,axis=(1,2))/4-np.real(np.sum(hv[:,0,:].conj()*m0+hv[:,1,:].conj()*m1,axis=1))/2
    assert X.min()>-1e-10
    weight=np.exp(-X+np.sum(np.log(bc0**2/det),axis=1))
    # Helicity polarizations; exact source quartic after hidden integration.
    u=z@W[:5,:5].conj()*np.sqrt(bc0[:5])
    pol=[(0,1),(1,0)] if opposite else [(0,0)]
    flux=np.tile(np.arange(-F,F+1),len(pol))
    out=[]
    for i,j in pol:
        a=u[:,0,i]**2*u[:,1,j]**2/2
        out.extend([a*np.exp(1j*f*phi)*np.exp(-2*vstep-f*f/2)*np.sqrt(weight/len(phi)) for f in range(-F,F+1)])
    A=np.column_stack(out);K=A.conj().T@A
    # Symmetrize opposite sector by exact antiunitary map swapping pol labels
    # and keeping flux, and separate same-circular conjugate sector identical.
    if opposite:
        ix=np.r_[np.arange(F*2+1,2*(F*2+1)),np.arange(F*2+1)]
        K=(K+K[np.ix_(ix,ix)].conj())/2
    return K,flux

def wait(K,f):
    J=abs(K)**2;J/=J.sum();pi=J.sum(1);P=J/pi[:,None]
    event=f[:,None]!=f[None,:];Q=P*(~event);a=J[event].sum()
    ppost=(J*event).sum(0)/a
    H=lambda p:entropy(p)
    v=np.ones(len(pi));S=[];T=[]
    for n in range(129):
        S.append(pi@v);T.append(ppost@v);v=Q@v
    S=np.array(S);T=np.array(T)
    assert np.max(abs((S[:-1]-S[1:])/a-T[:-1]))<1e-11
    assert abs(S[2]-S[1]**2-pi@((Q@np.ones(len(pi))-S[1])**2))<1e-11
    # Exact finite-chain fundamental matrix if no closed inactive component.
    assert max(abs(np.linalg.eigvals(Q)))<1
    mean=np.linalg.solve(np.eye(len(pi))-Q,np.ones(len(pi)))
    assert abs(ppost@mean-1/a)<1e-8
    p0=np.eye(1,len(pi),np.argmax(pi)).ravel();p1=np.ones(len(pi))/len(pi)
    D=lambda p:sum(p[p>0]*np.log(p[p>0]/pi[p>0]))
    dec=[]
    for p in (p0,p1):
        pnext=p@P;joint=p[:,None]*P;rev=pnext[None,:]*P.T;nz=joint>0
        sig=np.sum(joint[nz]*np.log(joint[nz]/rev[nz]))
        assert abs(sig-D(p)+D(pnext))<1e-12
        dec.append([D(p),D(pnext),D(p@np.linalg.matrix_power(P,128))])
    center=np.bincount((f-f.min()).astype(int),weights=pi)
    print("activity",a,"record entropy rate",sum(pi[i]*H(P[i]) for i in range(len(pi))),
          "electric center S",H(center),"stationary wait",S[[1,2,4,8,16,32]].tolist(),
          "geometric control S2",(1-a)**2,"Palm mean",ppost@mean,"stationary residual mean",pi@mean,
          "KL starts",dec,"stationary EP",0.,flush=True)
    return a
for F in (1,2,4):
    for g in (0,1):
        for opp in (False,True):
            for seed in (271828,161803):
                K,f=reduced(15,seed,g,F,opp)
                e=eigvalsh(K)
                print("F,g,opposite,seed",F,g,opp,seed,"top energy",float(-np.log(e[-1])),
                      "zero flux diagonal",float(K[F,F].real),flush=True)
                wait(K,f)
print("ALL REACHED ASSERTIONS PASSED. Conditional restricted clock, no physical duration.")
```

### entropy_spatial_step_clock.py
```python
"""Conditional two-link finite-step Gauss transfer and reversible event clock.
Run OPENBLAS_NUM_THREADS=1 python -u entropy_spatial_step_clock.py nov7.py.
Native tensors only; no target-based input. Numerical QMC, not a certificate.
"""
import math,sys,itertools
from pathlib import Path
import numpy as np
from scipy.stats import qmc
from scipy.special import ndtri
from scipy.linalg import eigh
exec(Path(__file__).with_name("entropy_contact_finite_parity.py").read_text().split("def matrices(")[0])
r=float(r);rr=r*r
mu=np.repeat([18.,16.],4);k=np.r_[np.repeat(2.,5),mu]
# Diagonal part of both links is included in oscillator reference.
ks=k+2*rr
b=np.sqrt(ks*(rr+ks/4));eps=np.arccosh(1+ks/(2*rr))
qmode=np.r_[np.ones(5,int),np.full(8,2,int)]
print("reference vertex/hidden widths",b[[0,5,9]],"steps",eps[[0,5,9]],flush=True)

# Profiles are labelled (+ polynomial,- polynomial); each is a single
# normalized complex Hermite basis feature, or an orthonormal pair profile.
# Neutral states; plus/minus pair profiles supported on disjoint matter modes.
```

### entropy_contact_finite_parity.py
```python
"""Native full-coordinate isolated site in parity-adapted Fock basis.
Includes exterior coupling to rigorously bounded tail. Conditional canonical model.
OPENBLAS_NUM_THREADS=1 python -u entropy_contact_finite_parity.py nov7.py
"""
import sys,itertools,math
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,LinearOperator,expm_multiply
exec(Path(__file__).with_name('entropy_nonrwa_density.py').read_text().split('@lru_cache(None)')[0])
omega0=np.sqrt(2.);Om=np.sqrt(np.repeat([18.,16.],4))
qframe=U.T@V
T0=np.einsum('aij,iu,jv->auv',T,qframe,qframe)
chi=np.array([0,0,1,2,3]);pairs=np.bitwise_xor.outer(chi,chi)
new=[]
for s0 in range(2):
 basis=[]
 for h in range(4):
  z,sv,_=np.linalg.svd(T0[4*s0:4*s0+4][:,pairs==h],full_matrices=False)
  assert sv[0]>1e-4 and max(sv[1:],default=0)<1e-12
  basis.append(z[:,0])
 Q=np.array(basis);assert np.linalg.norm(Q@Q.T-np.eye(4))<1e-11
 new.extend(np.einsum('ab,bij->aij',Q,T0[4*s0:4*s0+4]))
T=np.array(new);chars=np.r_[chi,np.tile(np.arange(4),2)]
assert max(abs(T[a][pairs!=chars[5+a]]).max() for a in range(8))<1e-12
T[abs(T)<1e-13]=0 # exact parity zeros numerically identified; report error
M=np.einsum('aij,ajk->ik',T,T);assert np.max(abs(M-np.diag(np.diag(M))))<1e-12
print('parity adapted T nnz',np.count_nonzero(T),'M',np.diag(M).tolist(),flush=True)
weights=(1,)*5+(2,)*8;freq=np.r_[np.repeat(omega0,5),Om]
omega2=np.tile(freq,2);signed=np.r_[weights,-np.array(weights)]
chars2=np.tile(chars,2)
@lru_cache(None)
def configs(q,j=0):
 if j==13:return ((),) if q==0 else ()
 return tuple((k,)+v for k in range(q//weights[j]+1) for v in configs(q-k*weights[j],j+1))
@lru_cache(None)
def par(a):
 h=0
 for i,j in enumerate(a):
  if j%2:h^=int(chars[i])
 return h
def X(i,dag=False):return [(i,1 if dag else -1),(13+i,-1 if dag else 1)]
def termset(normal):
 terms={}
 def add(c,factors):
  for ops in itertools.product(*factors):
   # sort normal ordered monomials within each creation/destruction block
   if normal:ops=tuple(sorted(ops,key=lambda p:(-p[1],p[0])))
   assert sum(signed[i]*z for i,z in ops)==0
   p=0
   for i,z in ops:p^=int(chars2[i])
   assert p==0
   terms[ops]=terms.get(ops,0.)+c
 for a in range(8):
  ij=np.argwhere(T[a]!=0)
  for i,j in ij:
   c=-T[a,i,j]/(2*omega0*np.sqrt(Om[a]))
   add(c,[X(5+a,True),X(i),X(j)]);add(c,[X(i,True),X(j,True),X(5+a)])
  for i,j in ij:
   for k,l in ij:
    add(T[a,i,j]*T[a,k,l]/(4*omega0**2),[X(i,True),X(j,True),X(k),X(l)])
 return {k:v for k,v in terms.items() if abs(v)>1e-15}
# Efficient alternative: construct normal-order polynomial, then add exact
# Wick correction D = X† M X/omega² - Tr(M)/(2omega²).
base=termset(True)
wick={}
for i in range(5):
 for op in itertools.product(X(i,True),X(i)):
  wick[op]=wick.get(op,0.)+M[i,i]/omega0**2
const=-np.trace(M)/(2*omega0**2)
```

### entropy_nonrwa_density.py
```python
"""Conditional NOV7 charge-background Galerkin calculation, full coordinate
pair creation retained. No experimental input or frozen rails.
OPENBLAS_NUM_THREADS=1 python -u entropy_nonrwa_density.py nov7.py
"""
import sys,hashlib,itertools,math
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
assert 'Delta' not in s and 'eta' not in s
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
w,U=eigh((s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)])
U=U[:,abs(w-2)<1e-9];assert U.shape[1]==5
R=s['C']@s['Plinear']@U
P=np.column_stack([eigh(s['P'+str(k)])[1][:,-4:] for k in (3,5)])
T=np.einsum('fa,fi,fj->aij',P,R,R);r=s['r'];r2=r*r
g=s['geom']['dodecahedron'];V=np.zeros((50,5));V[g['v_offset']:g['v_offset']+g['V']]=s['whiten'](s['harmonic_moments'](g['points'])[:,3:])
assert np.linalg.norm(U@U.T@V-V)<1e-10
omega=np.sqrt(np.array([2.,18.,16.])+2*r2)
```

### Full QMC stdout
```text
parity adapted T nnz 44 M [0.13746779958527935, 0.13746779958527916, 0.12739440061214757, 0.12739440061214738, 0.12739440061214807]
reference vertex/hidden widths [ 3.41981754 11.59472874 10.58748846] steps [1.66939889 2.85753932 2.76731585]
C3 helicities [1, 2, 0, 1, 2, 0, 0, 1, 2, 0, 0, 1, 2] circular self-source norms [np.float64(2.3592239273284576e-16), np.float64(2.3592239273284576e-16)]
comparator spacings [1.1578822873269692, 2.632376432256414, 2.5177537448834113] N4 negative-charge tail 0.0009612329986971292
native charged spatial comparison; no adjustable inputs
sector,F,recoil,full,dim 0 1 False False 537 Z 0.0005130782299213709 E top [5.869067050348146, 5.881693774161825, 5.905467251732324, 5.9136429464270135, 5.934238523601658] ground pure/dark/same chirality 0.016247687004946297 0.015221208049397769 0.0 ground hidden3,5,recoil [0.05917190409623086, 0.04678252478115605, 0.0] activity 0.09280032297797997 stationary waiting survival [0.9071996770220198, 0.8282020904578364, 0.7013917873112712, 0.5270833441843626, 0.32686437733367785, 0.13800027212774724] Palm survival [0.8512641338859176, 0.7316404615232756, 0.5559986346607432, 0.35568169992031123, 0.19076088487787166, 0.07684138613588357] mean Palm wait 10.775824565150318 record entropy 1.2772592109669905
sector,F,recoil,full,dim 0 1 False False 537 Z 0.000523660412220539 E top [5.738398278124716, 5.783748909181569, 5.850177862945627, 5.867613783742079, 5.879928321714264] ground pure/dark/same chirality 0.08228977435870206 0.06606887091308597 0.0 ground hidden3,5,recoil [0.040080378601474856, 0.04666394048496629, 0.0] activity 0.09892310093100647 stationary waiting survival [0.9010768990689938, 0.8176349263081404, 0.6852004146452855, 0.5061058157737061, 0.30432525330014115, 0.12049286690255555] Palm survival [0.8435034079557329, 0.7191392669667623, 0.5393809912691107, 0.33922504826969896, 0.17790344432848396, 0.06766357776534286] mean Palm wait 10.10886224338485 record entropy 1.332804625660547
scramble gap on top eigenvalue,activity [0.00039441340434567514, 0.006122777953026501]
sector,F,recoil,full,dim 1 1 False False 525 Z 0.0005086091954120972 E top [5.835675304835262, 5.860861290807927, 5.893135825310539, 5.910615119626086, 5.940411023690818] ground pure/dark/same chirality 0.06130014992624006 0.009035381240925604 0.009035381240925604 ground hidden3,5,recoil [0.042105037911126686, 0.04934109754346843, 0.0] activity 0.09356929299865073 stationary waiting survival [0.9064307070013494, 0.8268553673488885, 0.6992601407624763, 0.5241444042761721, 0.3234590752232397, 0.13520734922596428] Palm survival [0.8504428867877428, 0.7303472029745657, 0.5543275501215786, 0.3540083595924547, 0.1892304441082923, 0.0755300925615169] mean Palm wait 10.687266815347424 record entropy 1.2756434425477758
sector,F,recoil,full,dim 1 1 False False 525 Z 0.0005235766024434653 E top [5.620192359949737, 5.696380860243532, 5.84515228816447, 5.859667039979926, 5.878478588985782] ground pure/dark/same chirality 0.0257579379243173 0.000578550679236542 0.000578550679236542 ground hidden3,5,recoil [0.037358747826570685, 0.03386032429774083, 0.0] activity 0.10194449004709569 stationary waiting survival [0.8980555099529042, 0.8125715309032682, 0.6777807838356367, 0.49695587121032364, 0.2949214683813638, 0.11374960869218058] Palm survival [0.8385345692557262, 0.7114975423819652, 0.5299966089661723, 0.33083917260903223, 0.1717617424619939, 0.06369485764559411] mean Palm wait 9.80925991721599 record entropy 1.3621213309885427
scramble gap on top eigenvalue,activity [0.000702494215507948, 0.008375197048444957]
sector,F,recoil,full,dim 0 1 False True 1189 Z 1.4735013049405554e-10 E top [13.31731417188754, 13.367593545802428, 13.400221896375077, 13.439811268181558, 13.466083758368029] ground pure/dark/same chirality 0.0005629585735588894 0.00032474765210853277 0.0 ground hidden3,5,recoil [0.10477880715347063, 0.1211998650802997, 0.0] activity 0.38074988933608417 stationary waiting survival [0.6192501106639159, 0.40693120792801296, 0.2032093721202964, 0.07626467866455515, 0.024015939185939653, 0.004883341650418029] Palm survival [0.5576335244801375, 0.32974646740796737, 0.13368094417387294, 0.03404178196862931, 0.006671441776418919, 0.001152143658822199] mean Palm wait 2.626396035843125 record entropy 2.3291711089050855
conditional exact complement norm formula 0.0013181459022318916 Ritz top numerical 1.6457502941134646e-06 upper formula 0.001319791652526005
sector,F,recoil,full,dim 0 1 False True 1189 Z 1.4573498346548062e-10 E top [13.309845075017378, 13.335460808624722, 13.385854242277395, 13.432552688341016, 13.455402958830955] ground pure/dark/same chirality 0.09347144124618365 0.050312015644450606 0.0 ground hidden3,5,recoil [0.07811173105510794, 0.11295703256238854, 0.0] activity 0.37725506019918387 stationary waiting survival [0.622744939800816, 0.4112298955054849, 0.2068739898203434, 0.07824948426093412, 0.02481346930777664, 0.0051372960936953895] Palm survival [0.5606685412878362, 0.3332462948262112, 0.13626509384862243, 0.035054238611767694, 0.0069063877403673255, 0.0012067488883454472] mean Palm wait 2.6507265388886183 record entropy 2.3296128643448184
conditional exact complement norm formula 0.0013181459022318916 Ritz top numerical 1.6580885830619361e-06 upper formula 0.0013198039908149536
scramble gap on top eigenvalue,activity [1.2338288948471549e-08, 0.0034948291369003015]
sector,F,recoil,full,dim 1 1 False True 1175 Z 1.4586314640518173e-10 E top [13.30213120726164, 13.372063356922169, 13.385796489897592, 13.397048339012432, 13.442858492489366] ground pure/dark/same chirality 0.006195354559502503 0.001013836935983281 0.001013836935983281 ground hidden3,5,recoil [0.08799429927705363, 0.09238799911634242, 0.0] activity 0.3920291060042885 stationary waiting survival [0.6079708939957116, 0.39254634608263655, 0.18975387880822833, 0.06757422319841538, 0.020268889836174125, 0.0040862159961182086] Palm survival [0.549511616902033, 0.3204216537775552, 0.1265715525205468, 0.030724065408917187, 0.005574324651771414, 0.0009343837862149383] mean Palm wait 2.550831008932946 record entropy 2.352581480582364
conditional exact complement norm formula 0.0013181459022318916 Ritz top numerical 1.6709283174579122e-06 upper formula 0.0013198168305493495
sector,F,recoil,full,dim 1 1 False True 1175 Z 1.4474032418729526e-10 E top [13.255285099362414, 13.346493316374355, 13.402287625116674, 13.424173009846966, 13.458711027393269] ground pure/dark/same chirality 0.014661155986860276 0.013247113241195 0.013247113241195 ground hidden3,5,recoil [0.04192309928891736, 0.09263093012652987, 0.0] activity 0.38853861731422523 stationary waiting survival [0.6114613826857748, 0.39670992970216334, 0.19313120807811474, 0.06925120611602918, 0.02082216926621513, 0.004212789231438149] Palm survival [0.552715852205584, 0.3239855820194064, 0.12907558203378644, 0.03165587398569599, 0.005773724950988972, 0.0009687210313179236] mean Palm wait 2.5737467408323633 record entropy 2.3660706179357534
conditional exact complement norm formula 0.0013181459022318916 Ritz top numerical 1.7510672489684026e-06 upper formula 0.00131989696948086
scramble gap on top eigenvalue,activity [8.013893151049041e-08, 0.0034904886900632426]
sector,F,recoil,full,dim 0 1 True True 1379 Z 1.4842912675499925e-10 E top [13.316812065331238, 13.355945363903228, 13.393820796199618, 13.435889379509284, 13.460683210043813] ground pure/dark/same chirality 0.0011657587636771513 0.0004907352571806174 0.0 ground hidden3,5,recoil [0.10471491029911138, 0.12046928435220126, 0.0006013544239124921] activity 0.3825635652756326 stationary waiting survival [0.6174364347243674, 0.4048631371952984, 0.20156765727332535, 0.07541650574242852, 0.023682531162656294, 0.0047874954285241] Palm survival [0.5556548422898361, 0.3277513893896064, 0.13238403191166795, 0.03357774660262343, 0.0065656320316361556, 0.0011286329546007616] mean Palm wait 2.6139446898962047 record entropy 2.3620418121314173
conditional exact complement norm formula 0.0013181459022318916 Ritz top numerical 1.6465768436167736e-06 upper formula 0.0013197924790755084
sector,F,recoil,full,dim 0 1 True True 1379 Z 1.4734859028956066e-10 E top [13.262094587787624, 13.313467058819766, 13.377133618607473, 13.426594680097136, 13.449333158923713] ground pure/dark/same chirality 0.13395092406351494 0.07032027373832944 0.0 ground hidden3,5,recoil [0.07304395743360413, 0.11335555347040949, 0.05680328637197178] activity 0.38094514196837115 stationary waiting survival [0.6190548580316289, 0.4073794331166469, 0.2040929069561177, 0.07694319416067764, 0.024347158896939763, 0.005011246355265345] Palm survival [0.5556585492106286, 0.32871112496843774, 0.13363242602120337, 0.034197521120209934, 0.006727053093990651, 0.0011707379426951646] mean Palm wait 2.6250498820720685 record entropy 2.382341728837499
conditional exact complement norm formula 0.0013181459022318916 Ritz top numerical 1.739183882546255e-06 upper formula 0.0013198850861144379
scramble gap on top eigenvalue,activity [9.260703892948132e-08, 0.001618423307261474]
sector,F,recoil,full,dim 1 1 True True 1425 Z 1.4755050317797495e-10 E top [13.299874724776549, 13.359064969040295, 13.375687606833663, 13.39114974802654, 13.435813574770195] ground pure/dark/same chirality 0.010488407455212234 0.0018182523871521682 0.0018182523871521682 ground hidden3,5,recoil [0.08765514634342722, 0.09186941524511313, 0.0026831637031681063] activity 0.39496816652249656 stationary waiting survival [0.6050318334775034, 0.3892813646627088, 0.187286897977119, 0.06639468269984082, 0.019839847439128123, 0.003967475011088465] Palm survival [0.546247741215129, 0.31718625496842484, 0.12454835306698185, 0.030050248248101926, 0.005435419296435177, 0.0009054917758504809] mean Palm wait 2.5318496141208437 record entropy 2.4012008260283126
conditional exact complement norm formula 0.0013181459022318916 Ritz top numerical 1.6747029950854438e-06 upper formula 0.001319820605226977
sector,F,recoil,full,dim 1 1 True True 1425 Z 1.4689783005688705e-10 E top [13.233299460162806, 13.312076590338217, 13.380465231847824, 13.40770238500504, 13.44381637739164] ground pure/dark/same chirality 0.013930020307536265 0.013135413573091666 0.013135413573091666 ground hidden3,5,recoil [0.04106568506162565, 0.09092194552402738, 0.023169223004027233] activity 0.3933163476467291 stationary waiting survival [0.606683652353271, 0.3917465740772018, 0.189609660001205, 0.06766832503623599, 0.020288647804428173, 0.004073251997550898] Palm survival [0.5464737979035706, 0.3183326707324922, 0.12581687036980396, 0.030630854927838947, 0.005573939506515633, 0.0009305263453799962] mean Palm wait 2.542482675798121 record entropy 2.434489966880632
conditional exact complement norm formula 0.0013181459022318916 Ritz top numerical 1.7899919055466617e-06 upper formula 0.0013199358941374383
scramble gap on top eigenvalue,activity [1.152889104612179e-07, 0.0016518188757674301]
sector,F,recoil,full,dim 0 2 False True 2351 Z 1.606959539080374e-10 E top [13.263882965059798, 13.324941630958946, 13.357779552149436, 13.397231980034826, 13.426535540981543] ground pure/dark/same chirality 0.0005010613555939633 0.00028924434016660037 0.0 ground hidden3,5,recoil [0.11070898708346161, 0.12506373552686958, 0.0] activity 0.4198115543073172 stationary waiting survival [0.5801884456926828, 0.3662735606202529, 0.17393698107309866, 0.061921795949609004, 0.01830251114119954, 0.003221100161244891] Palm survival [0.5095497798420203, 0.2861387937779448, 0.1090882864808078, 0.026141667651452306, 0.004928274295441398, 0.0007560783400805752] mean Palm wait 2.3820211467261427 record entropy 2.6491782158537283
conditional exact complement norm formula 0.0009612329986971292 Ritz top numerical 1.7360763451714188e-06 upper formula 0.0009629690750423006
sector,F,recoil,full,dim 0 2 False True 2351 Z 1.588350877161794e-10 E top [13.263317116285817, 13.291052265312334, 13.340740841562491, 13.39431429017116, 13.416069801793947] ground pure/dark/same chirality 0.08883074730131035 0.04798002582247089 0.0 ground hidden3,5,recoil [0.07941498152222631, 0.11486653284520987, 0.0] activity 0.41615717244274764 stationary waiting survival [0.5838428275572523, 0.3704902398015894, 0.17728379606571654, 0.06364200984655363, 0.018971800952162353, 0.003412827373859928] Palm survival [0.5126731001735038, 0.28945115664168136, 0.11130010161269613, 0.026938677219533497, 0.005109801254694467, 0.0007963913121495672] mean Palm wait 2.4029382796173575 record entropy 2.6491469501133063
conditional exact complement norm formula 0.0009612329986971292 Ritz top numerical 1.73705897982796e-06 upper formula 0.0009629700576769572
scramble gap on top eigenvalue,activity [9.82634656541139e-10, 0.003654381864569567]
sector,F,recoil,full,dim 1 2 False True 2325 Z 1.591556897148234e-10 E top [13.2531273388503, 13.32933087059993, 13.344766986813879, 13.353483666667303, 13.4039687417526] ground pure/dark/same chirality 0.0058928669217390975 0.0010570624345081956 0.0010570624345081956 ground hidden3,5,recoil [0.09141269735792326, 0.09868567242103282, 0.0] activity 0.430900450490291 stationary waiting survival [0.5690995495097092, 0.3527786801715064, 0.16205455840231944, 0.05476296447021634, 0.015481949142287996, 0.0027161969344959296] Palm survival [0.5020205225872162, 0.2778622992847464, 0.1031271912671477, 0.023526435798424963, 0.004119506705538143, 0.0006183862647500315] mean Palm wait 2.3207216396784247 record entropy 2.671143340489489
conditional exact complement norm formula 0.0009612329986971292 Ritz top numerical 1.75484971208949e-06 upper formula 0.0009629878484092187
sector,F,recoil,full,dim 1 2 False True 2325 Z 1.5798289344798136e-10 E top [13.202365290471167, 13.301531247680188, 13.359214678082111, 13.383396228230799, 13.416192846353864] ground pure/dark/same chirality 0.013483862296129355 0.012289387670391737 0.012289387670391737 ground hidden3,5,recoil [0.04327097703258723, 0.09655574410476513, 0.0] activity 0.4277733601199457 stationary waiting survival [0.5722266398800543, 0.3564050405494246, 0.16487023337658754, 0.056106685262924345, 0.01591227471675722, 0.0028061314798048425] Palm survival [0.5045232346168411, 0.28062822312415797, 0.10499626362781796, 0.024188439516080178, 0.004258697267588318, 0.0006410361788329768] mean Palm wait 2.3376864789326866 record entropy 2.687839025039039
conditional exact complement norm formula 0.0009612329986971292 Ritz top numerical 1.8462291608101105e-06 upper formula 0.0009630792278579394
scramble gap on top eigenvalue,activity [9.137944872062056e-08, 0.003127090370345309]
ALL REACHED ASSERTIONS PASSED; numerical charged spatial compression, not a physical closure.
```

### Deterministic Wick stdout
```text
parity adapted T nnz 44 M [0.13746779958527935, 0.13746779958527916, 0.12739440061214757, 0.12739440061214738, 0.12739440061214807]
reference vertex/hidden widths [ 3.41981754 11.59472874 10.58748846] steps [1.66939889 2.85753932 2.76731585]
C3 helicities [1, 2, 0, 1, 2, 0, 0, 1, 2, 0, 0, 1, 2] circular self-source norms [np.float64(2.3592239273284576e-16), np.float64(2.3592239273284576e-16)]
comparator spacings [1.1578822873269692, 2.632376432256414, 2.5177537448834113] N4 negative-charge tail 0.0009612329986971292
free exact-Wick control j,F,angles,spatial 0 1 64 0 dim 1189 blocks 76 largest E [6.37123150111946, 6.37123150111946, 6.37123150111946, 6.37123150111946, 6.37123150111946] top species counts (np.int64(0), np.int64(0), np.int64(0), np.int64(2), np.int64(2), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0))
free exact-Wick control j,F,angles,spatial 0 1 128 0 dim 1189 blocks 76 largest E [6.3712315011194605, 6.3712315011194605, 6.3712315011194605, 6.3712315011194605, 6.3712315011194605] top species counts (np.int64(0), np.int64(0), np.int64(0), np.int64(2), np.int64(2), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0))
free deterministic refinement max 8.673617379884035e-19
free exact-Wick control j,F,angles,spatial 0 1 64 1 dim 1189 blocks 76 largest E [13.614922681784245, 13.614922681784245, 13.614922681784245, 13.614922681784245, 13.614922681784245] top species counts (np.int64(0), np.int64(0), np.int64(0), np.int64(2), np.int64(2), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0))
free exact-Wick control j,F,angles,spatial 0 1 128 1 dim 1189 blocks 76 largest E [13.614922681784245, 13.614922681784245, 13.614922681784245, 13.614922681784245, 13.614922681784247] top species counts (np.int64(0), np.int64(0), np.int64(0), np.int64(2), np.int64(2), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0))
free deterministic refinement max 8.470329472543003e-22
free exact-Wick control j,F,angles,spatial 1 1 64 0 dim 1175 blocks 75 largest E [6.37123150111946, 6.37123150111946, 6.37123150111946, 6.37123150111946, 6.37123150111946] top species counts (np.int64(0), np.int64(0), np.int64(0), np.int64(1), np.int64(3), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0))
free exact-Wick control j,F,angles,spatial 1 1 128 0 dim 1175 blocks 75 largest E [6.3712315011194605, 6.3712315011194605, 6.3712315011194605, 6.3712315011194605, 6.3712315011194605] top species counts (np.int64(0), np.int64(0), np.int64(0), np.int64(1), np.int64(3), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0))
free deterministic refinement max 8.673617379884035e-19
free exact-Wick control j,F,angles,spatial 1 1 64 1 dim 1175 blocks 75 largest E [13.614922681784245, 13.614922681784245, 13.614922681784245, 13.614922681784245, 13.614922681784245] top species counts (np.int64(0), np.int64(0), np.int64(2), np.int64(0), np.int64(2), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0))
free exact-Wick control j,F,angles,spatial 1 1 128 1 dim 1175 blocks 75 largest E [13.614922681784245, 13.614922681784245, 13.614922681784245, 13.614922681784247, 13.614922681784247] top species counts (np.int64(0), np.int64(0), np.int64(2), np.int64(0), np.int64(2), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0))
free deterministic refinement max 8.470329472543003e-22
circular trial j0,j1 0 0 angles 128 finite-g diagonal Jensen lower,free upper 4.7205526512027035e-07 5.593493031150385e-07 mean weighted X upper 0.16994375266797868
circular trial j0,j1 0 1 angles 128 finite-g diagonal Jensen lower,free upper 3.194334510863374e-07 3.7592655655423076e-07 mean weighted X upper 0.16313567769786277
same lower minus opposite upper 9.612870856603959e-08 free same/opposite 1.4879217585532492
circular trial j0,j1 0 0 angles 512 finite-g diagonal Jensen lower,free upper 4.7205526512027035e-07 5.593493031150384e-07 mean weighted X upper 0.1699437526679787
circular trial j0,j1 0 1 angles 512 finite-g diagonal Jensen lower,free upper 3.194334510863374e-07 3.759265565542307e-07 mean weighted X upper 0.1631356776978628
same lower minus opposite upper 9.612870856603964e-08 free same/opposite 1.4879217585532492
circular trial j0,j1 0 0 angles 2048 finite-g diagonal Jensen lower,free upper 4.7205526512027035e-07 5.593493031150384e-07 mean weighted X upper 0.1699437526679787
circular trial j0,j1 0 1 angles 2048 finite-g diagonal Jensen lower,free upper 3.1943345108633735e-07 3.7592655655423076e-07 mean weighted X upper 0.16313567769786277
same lower minus opposite upper 9.612870856603959e-08 free same/opposite 1.487921758553249
ALL REACHED ASSERTIONS PASSED. Deterministic 1D floating quadrature, conditional bounds.
```

### Rational certificate stdout
```text
R bounds 133/100 67/50 B bounds 81/25 163/50 xmax interval 4/25 9/50
convex chord intercept 625/5103 0.12247697432882618 slope 35500000/25734429 1.379474943858284
same-circular exact ratio over opposite free upper > 699439282/643360725 1.087165030162511
strict relative lower excess 56078557/643360725 0.08716503016251109 exceeds 8 percent
charged c1(g)/c0(free) strict lower 59734861/772032870 0.07737346856747175
charged normalized loop amplitude lower 3.6070512072056866e-12 full charge-four event fraction lower 1.1625140607182786e-27
ALL EXACT RATIONAL ASSERTIONS PASSED.
```

### Restricted circular clock stdout
```text
parity adapted T nnz 44 M [0.13746779958527935, 0.13746779958527916, 0.12739440061214757, 0.12739440061214738, 0.12739440061214807]
reference vertex/hidden widths [ 3.41981754 11.59472874 10.58748846] steps [1.66939889 2.85753932 2.76731585]
C3 helicities [1, 2, 0, 1, 2, 0, 0, 1, 2, 0, 0, 1, 2] circular self-source norms [np.float64(2.3592239273284576e-16), np.float64(2.3592239273284576e-16)]
comparator spacings [1.1578822873269692, 2.632376432256414, 2.5177537448834113] N4 negative-charge tail 0.0009612329986971292
F,g,opposite,seed 1 0 False 271828 top energy 14.249632297525231 zero flux diagonal 5.374698028203712e-07
activity 0.20539110421775247 record entropy rate 0.5591362547386252 electric center S 0.7763362958871045 stationary wait [0.7946088957822475, 0.6430401769928722, 0.43897662266341575, 0.22488057883009457, 0.06614553648329295, 0.005999653757355811] geometric control S2 0.6314032972562826 Palm mean 4.868760036168927 stationary residual mean 5.936528220936664 KL starts [[np.float64(0.3195592564633735), np.float64(0.05202036913365458), np.float64(1.1960040641535261e-14)], [np.float64(0.3342328357049208), np.float64(0.08441329024976298), np.float64(1.1707628012193732e-14)]] stationary EP 0.0
F,g,opposite,seed 1 0 False 161803 top energy 14.225209649102178 zero flux diagonal 5.479549906948475e-07
activity 0.21157611980166555 record entropy rate 0.568471897002198 electric center S 0.7791352660167672 stationary wait [0.7884238801983344, 0.6336676859601773, 0.427455256945998, 0.21438312234739554, 0.06042113959237936, 0.005020016214033068] geometric control S2 0.6216122148669976 Palm mean 4.726431323806365 stationary residual mean 5.74222749663703 KL starts [[np.float64(0.32187497340025034), np.float64(0.04922414808896545), np.float64(-7.771561172376094e-16)], [np.float64(0.3309218130542717), np.float64(0.07895985853292786), np.float64(-7.771561172376094e-16)]] stationary EP 0.0
F,g,opposite,seed 1 0 True 271828 top energy 14.661031638141955 zero flux diagonal 3.6916591390078387e-07
activity 0.15519938448591658 record entropy rate 0.4672781554435967 electric center S 0.7504231647177727 stationary wait [0.8448006155140836, 0.7213483215780341, 0.5397817614783528, 0.323650139257521, 0.12981913979597068, 0.022449860952049178] geometric control S2 0.7136880799729743 Palm mean 6.4433245229187355 stationary residual mean 8.014058701741721 KL starts [[np.float64(0.9920440100495294), np.float64(0.7678467579267195), np.float64(0.6353247756395176)], [np.float64(0.36537512669835914), np.float64(0.13621502436897143), np.float64(-2.0414277068040576e-15)]] stationary EP 0.0
F,g,opposite,seed 1 0 True 161803 top energy 14.622434685040274 zero flux diagonal 3.76034553866767e-07
activity 0.1546063927539214 record entropy rate 0.4740345040778765 electric center S 0.7508711383913579 stationary wait [0.8453936072460786, 0.7224433345179196, 0.5416162873022776, 0.32612641996891223, 0.13195160224349134, 0.023207010316747097] geometric control S2 0.714690351172537 Palm mean 6.468037848807755 stationary residual mean 8.077427453743283 KL starts [[np.float64(0.992389831680743), np.float64(0.7639004443010193), np.float64(0.3863736686590392)], [np.float64(0.3648290541741918), np.float64(0.1377553574900711), np.float64(4.564356585641747e-15)]] stationary EP 0.0
F,g,opposite,seed 1 1 False 271828 top energy 14.395170051642282 zero flux diagonal 4.6738601673315477e-07
activity 0.19861812296941972 record entropy rate 0.5477074217388538 electric center S 0.7729553986343364 stationary wait [0.8013818770305805, 0.6533239876121154, 0.4516476504691383, 0.2365070175861, 0.07270100116151353, 0.007223182262504156] geometric control S2 0.6422129128330561 Palm mean 5.034787284511624 stationary residual mean 6.156986858663275 KL starts [[np.float64(0.3167847013163266), np.float64(0.05488361736778284), np.float64(4.1284156917487596e-15)], [np.float64(0.33824566363020825), np.float64(0.09040482207363937), np.float64(3.906371086823727e-15)]] stationary EP 0.0
F,g,opposite,seed 1 1 False 161803 top energy 14.380792916528582 zero flux diagonal 4.7241024565818586e-07
activity 0.203174628006652 record entropy rate 0.5544579519563743 electric center S 0.7749323082761759 stationary wait [0.796825371993348, 0.6463319460856655, 0.4428755180283465, 0.22827542569779807, 0.0679806524034181, 0.006328283330390283] geometric control S2 0.6349306734523374 Palm mean 4.9218743984473265 stationary residual mean 6.000507388897179 KL starts [[np.float64(0.31840408142635135), np.float64(0.05264337015679448), np.float64(-6.045677033891495e-15)], [np.float64(0.335897455755464), np.float64(0.08606779040419552), np.float64(-5.7428849272773734e-15)]] stationary EP 0.0
F,g,opposite,seed 1 1 True 271828 top energy 14.81371332108133 zero flux diagonal 3.2002036522008137e-07
activity 0.14527974433750235 record entropy rate 0.4471054934868661 electric center S 0.7452635869120797 stationary wait [0.8547202556624975, 0.7374559207497108, 0.5618889489204759, 0.3473672764022195, 0.14769829981433927, 0.028855006609969085] geometric control S2 0.7305467154397653 Palm mean 6.883272025017337 stationary residual mean 8.597571807588256 KL starts [[np.float64(0.9880884623596359), np.float64(0.7734592729401377), np.float64(0.646185261853468)], [np.float64(0.3716846947718642), np.float64(0.14890994709367728), np.float64(1.073960097729576e-14)]] stationary EP 0.0
F,g,opposite,seed 1 1 True 161803 top energy 14.77385542228751 zero flux diagonal 3.2650009240927106e-07
activity 0.14588620762388949 record entropy rate 0.4551519906944832 electric center S 0.7462213149371674 stationary wait [0.8541137923761105, 0.736577924856798, 0.5609627188080719, 0.3468341447096332, 0.14759164113073653, 0.028852561746126548] geometric control S2 0.7295103703271016 Palm mean 6.854657587495247 stationary residual mean 8.589102932691981 KL starts [[np.float64(0.9888189008719409), np.float64(0.7694743868161563), np.float64(0.4209008916457292)], [np.float64(0.37051069158869077), np.float64(0.1488093712138036), np.float64(1.8554933609671087e-14)]] stationary EP 0.0
F,g,opposite,seed 2 0 False 271828 top energy 14.248441555608748 zero flux diagonal 5.374698028203712e-07
activity 0.20891253001567284 record entropy rate 0.5736068405873845 electric center S 0.7967462654892865 stationary wait [0.7910874699843271, 0.6389016756349721, 0.4353041983109441, 0.22260376152285952, 0.06523089176705381, 0.005862483912577423] geometric control S2 0.6258193851662036 Palm mean 4.786692305746234 stationary residual mean 5.891643658567855 KL starts [[np.float64(0.32394290172256857), np.float64(0.05403443905152168), np.float64(3.2373131821470987e-15)], [np.float64(1.8953558874945722), np.float64(0.35153602792715205), np.float64(3.0761134675862244e-15)]] stationary EP 0.0
F,g,opposite,seed 2 0 False 161803 top energy 14.224108187122336 zero flux diagonal 5.479549906948476e-07
activity 0.21511772289481168 record entropy rate 0.5829077530997689 electric center S 0.799768825768513 stationary wait [0.7848822771051882, 0.629556154598252, 0.4238905329566076, 0.21225630751494864, 0.05961333147091684, 0.004910116686500763] geometric control S2 0.6160401889138256 Palm mean 4.6486174478937725 stationary residual mean 5.700310248197273 KL starts [[np.float64(0.326353220267474), np.float64(0.05132511991961295), np.float64(-1.7177391971810032e-14)], [np.float64(1.8890844722802345), np.float64(0.34808708373676805), np.float64(-1.6844174283995426e-14)]] stationary EP 0.0
F,g,opposite,seed 2 0 True 271828 top energy 14.660261899863967 zero flux diagonal 3.6916591390078387e-07
activity 0.15788049307405894 record entropy rate 0.4782969139721975 electric center S 0.7669040826970678 stationary wait [0.842119506925941, 0.7179194873507647, 0.5363820216539976, 0.321281098526343, 0.12870802455262825, 0.022162422911392123] geometric control S2 0.7091652639451901 Palm mean 6.333904718241012 stationary residual mean 7.965055411088229 KL starts [[np.float64(0.9954549837723412), np.float64(0.769813793073441), np.float64(0.6323324314518142)], [np.float64(2.0178516474083716), np.float64(0.5202663120747207), np.float64(-1.3454629504601583e-14)]] stationary EP 0.0
F,g,opposite,seed 2 0 True 161803 top energy 14.621438953135089 zero flux diagonal 3.7603455386676703e-07
activity 0.15750211443004475 record entropy rate 0.4864335041269766 electric center S 0.7680781518335908 stationary wait [0.8424978855699552, 0.7187258231035191, 0.5378415789009969, 0.3233206924851668, 0.13048638898467804, 0.02279376498628913] geometric control S2 0.7098026871898453 Palm mean 6.349121112555949 stationary residual mean 8.017295961995544 KL starts [[np.float64(0.9958974788267829), np.float64(0.7656784696287713), np.float64(0.3850188588747734)], [np.float64(1.9940202241987146), np.float64(0.4742549469642092), np.float64(2.109789819649594e-15)]] stationary EP 0.0
F,g,opposite,seed 2 1 False 271828 top energy 14.394029292595844 zero flux diagonal 4.6738601673315477e-07
activity 0.2020440759642673 record entropy rate 0.5617913149229588 electric center S 0.7928830543118061 stationary wait [0.7979559240357327, 0.6492519775915535, 0.4479757699177222, 0.23418506973239894, 0.0717368782209108, 0.007065571249699062] geometric control S2 0.63673365670372 Palm mean 4.949415097806957 stationary residual mean 6.110995193805776 KL starts [[np.float64(0.3210404247745578), np.float64(0.05688086821277427), np.float64(6.004416896140216e-15)], [np.float64(1.9092923369271797), np.float64(0.36756450500858506), np.float64(5.39925787846289e-15)]] stationary EP 0.0
F,g,opposite,seed 2 1 False 161803 top energy 14.379760600302234 zero flux diagonal 4.7241024565818586e-07
activity 0.2065940063513105 record entropy rate 0.5683901869786623 electric center S 0.7949540503767798 stationary wait [0.7934059936486895, 0.6423075023881751, 0.43932024088093274, 0.22610816436818656, 0.06712615833168845, 0.006199135154303794] geometric control S2 0.6294930707576643 Palm mean 4.840411479796335 stationary residual mean 5.957649283618839 KL starts [[np.float64(0.32272311683541194), np.float64(0.05473519731836081), np.float64(1.2563220762274762e-14)], [np.float64(1.9067616230058135), np.float64(0.3689663285961154), np.float64(1.2150045016131463e-14)]] stationary EP 0.0
F,g,opposite,seed 2 1 True 271828 top energy 14.813017851869201 zero flux diagonal 3.2002036522008137e-07
activity 0.14780061448616116 record entropy rate 0.45749037358559463 electric center S 0.7609991860120698 stationary wait [0.8521993855138388, 0.7341711908464821, 0.5585437997645974, 0.3449567485278041, 0.14653040639054302, 0.028522491032150484] geometric control S2 0.7262437926701644 Palm mean 6.765871735219552 stationary residual mean 8.54688548863316 KL starts [[np.float64(0.9913092551583809), np.float64(0.7753832517184952), np.float64(0.6432616670129405)], [np.float64(2.043327871309285), np.float64(0.5596622173807018), np.float64(-4.591377567393659e-15)]] stationary EP 0.0
F,g,opposite,seed 2 1 True 161803 top energy 14.77296744380791 zero flux diagonal 3.2650009240927106e-07
activity 0.1486068222994111 record entropy rate 0.4667895058695275 electric center S 0.7626543921560546 stationary wait [0.8513931777005889, 0.7330298028280058, 0.557286303740622, 0.3440403545566835, 0.14609905762950376, 0.02839465683470693] geometric control S2 0.7248703430351064 Palm mean 6.729166161599317 stationary residual mean 8.528026529487398 KL starts [[np.float64(0.9921417649367663), np.float64(0.7712366571896317), np.float64(0.41964527158748655)], [np.float64(2.019405396851598), np.float64(0.5117751168329935), np.float64(9.02103675068952e-15)]] stationary EP 0.0
F,g,opposite,seed 4 0 False 271828 top energy 14.248441255737065 zero flux diagonal 5.374698028203712e-07
activity 0.2089153380720558 record entropy rate 0.5736283239774069 electric center S 0.7967765427715408 stationary wait [0.791084661927944, 0.6388989206047134, 0.4353020774372511, 0.22260268894754648, 0.06523057426897791, 0.005862448525479956] geometric control S2 0.6258149423376497 Palm mean 4.786627967234722 stationary residual mean 5.891621206543556 KL starts [[np.float64(0.3239463958951595), np.float64(0.05403692051179762), np.float64(-8.069661823195874e-15)], [np.float64(7.895746468614494), np.float64(0.745445736307705), np.float64(-7.701927391779206e-15)]] stationary EP 0.0
F,g,opposite,seed 4 0 False 161803 top energy 14.224108176351145 zero flux diagonal 5.479549906948476e-07
activity 0.21512052061880158 record entropy rate 0.5829294484231256 electric center S 0.7997992927568767 stationary wait [0.7848794793811985, 0.6295534453111532, 0.4238884981963418, 0.2122553228991745, 0.05961306140127511, 0.00491009042515562] geometric control S2 0.616035797153701 Palm mean 4.648556990860123 stationary residual mean 5.700289329327264 KL starts [[np.float64(0.326356751998612), np.float64(0.051327699052757525), np.float64(-8.597759251352315e-15)], [np.float64(7.80526137957656), np.float64(0.6075616228140885), np.float64(-8.360106624794214e-15)]] stationary EP 0.0
F,g,opposite,seed 4 0 True 271828 top energy 14.660261477975808 zero flux diagonal 3.6916591390078387e-07
activity 0.15788250172422957 record entropy rate 0.47831247044651237 electric center S 0.7669253086045787 stationary wait [0.8421174982757706, 0.71791734321106, 0.5363800488465227, 0.3212796922221034, 0.12870731810445474, 0.022162236283981167] geometric control S2 0.7091618809022422 Palm mean 6.333824135537709 stationary residual mean 7.965024997240912 KL starts [[np.float64(0.9954571992277653), np.float64(0.7698151206941048), np.float64(0.6323158608210082)], [np.float64(8.116985523372813), np.float64(0.852288721149587), np.float64(-5.801601718665403e-16)]] stationary EP 0.0
F,g,opposite,seed 4 0 True 161803 top energy 14.621437878058444 zero flux diagonal 3.7603455386676703e-07
activity 0.15750540385971246 record entropy rate 0.48646027514309653 electric center S 0.7681096170834597 stationary wait [0.8424945961402875, 0.7187220776174311, 0.5378377056244302, 0.32331737305497427, 0.13048429815303753, 0.022793116080460852] geometric control S2 0.7097971445255862 Palm mean 6.348988514011133 stationary residual mean 8.017219473369297 KL starts [[np.float64(0.9959006157768783), np.float64(0.7656796556138127), np.float64(0.38501617026164225)], [np.float64(7.814286896406364), np.float64(0.6018145051714472), np.float64(-1.9937228608203578e-14)]] stationary EP 0.0
F,g,opposite,seed 4 1 False 271828 top energy 14.394028995569736 zero flux diagonal 4.6738601673315477e-07
activity 0.20204678166916124 record entropy rate 0.5618118815279308 electric center S 0.7929121325810677 stationary wait [0.7979532183308387, 0.6492492963090603, 0.4479736660031966, 0.23418397167873295, 0.07173653721443037, 0.007065529225575169] geometric control S2 0.6367293386445433 Palm mean 4.94934881782693 stationary residual mean 6.110972425539764 KL starts [[np.float64(0.3210437578661265), np.float64(0.0568832377678777), np.float64(-1.543224472616655e-14)], [np.float64(7.94938624390028), np.float64(0.7968421668275599), np.float64(-1.5351419864902416e-14)]] stationary EP 0.0
F,g,opposite,seed 4 1 False 161803 top energy 14.379760591430474 zero flux diagonal 4.7241024565818586e-07
activity 0.20659667368136866 record entropy rate 0.5684108132805116 electric center S 0.7949829689806857 stationary wait [0.7934033263186312, 0.6423048824934692, 0.4393182124439124, 0.22610712303653785, 0.0671258428067523, 0.006199098605633351] geometric control S2 0.6294888382134686 Palm mean 4.840348986171414 stationary residual mean 5.957627567133065 KL starts [[np.float64(0.32272642173985583), np.float64(0.05473755346543772), np.float64(-6.175447020522903e-15)], [np.float64(7.861182897476141), np.float64(0.6471889550383882), np.float64(-6.175737751450399e-15)]] stationary EP 0.0
F,g,opposite,seed 4 1 True 271828 top energy 14.81301747476154 zero flux diagonal 3.2002036522008137e-07
activity 0.14780245010681994 record entropy rate 0.45750446020922686 electric center S 0.761018633282364 stationary wait [0.8521975498931803, 0.7341692114289217, 0.5585419488367086, 0.34495539591213, 0.14652970489959993, 0.028522286610106685] geometric control S2 0.7262406640439392 Palm mean 6.765787707018924 stationary residual mean 8.546855582857576 KL starts [[np.float64(0.9913112724395433), np.float64(0.7753845064970161), np.float64(0.6432448806159418)], [np.float64(8.170254745900024), np.float64(0.8858157749562967), np.float64(1.1685638822729727e-14)]] stationary EP 0.0
F,g,opposite,seed 4 1 True 161803 top energy 14.772966549830244 zero flux diagonal 3.2650009240927106e-07
activity 0.14860972843551662 record entropy rate 0.46681294633022485 electric center S 0.7626824205763425 stationary wait [0.8513902715644832, 0.733026476055713, 0.5572828309301682, 0.34403732850398083, 0.14609708680289213, 0.02839398352368094] geometric control S2 0.7248653945146448 Palm mean 6.7290345694555995 stationary residual mean 8.527954003268029 KL starts [[np.float64(0.9921445485715777), np.float64(0.7712377767059763), np.float64(0.41964267800515187)], [np.float64(7.911649418096451), np.float64(0.6680565537818131), np.float64(-3.2475885545573944e-15)]] stationary EP 0.0
ALL REACHED ASSERTIONS PASSED. Conditional restricted clock, no physical duration.
```
