# T1 / R1-CONTACT-CURV — Relative full-rotor finite-energy bound, multi-cycle recoil, native Gaussian-clock ordering and reflected entropy law

Run 2026-12-12T103800Z UTC. Internal conditional mathematical results for R1, M1, V1 and J1; independent review pending. Not physical Gate A–F closure. No fitted inputs, Delta, desired coupling, assumed physical temperature, RH work or schedule changes.

## Provenance and next-ticket selection

Latest manager REPORT 20261212T101546Z blob 2549895015e51d2d8d172c70da74b26edf77fd65 and CROSSWALK (same run), assignment T1/M1,V1: finite-energy Schur with actual full charge-string kinetic, ground projection vs true contact-free ground, normal/literal quantization and clock state. Read latest own 093128Z full report (public commit a95da3e026558caa549814c14326273138a58ab8, blob 9b1a07ef27053a2ed2c70c5a03bfe9af2ccf5f80, private title search and local copy). J1 100315Z REPORT 269be738b7835ac435f836fad7f7938df0586c7 (exact common-parent moment and conditioned generic lifting); M1/M2 102306Z REPORT a156a4b78eed838f1a77c686fcb66e609b66ab3d (independent integrated bound and phase flux discriminator). R1 common-parent integrated G3>1/100, G5>1/1000, total>3/200 and bridge-relative static-Schur lower bound remain distinct. This run works the independent endpoint route prior; not a comparison selecting either prior from data. Latest Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, docs/RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, PROGRAMME fdc9292ae1d6697ffff10ac0149c028e0335814f, registry f777a4c9a7efccf274a2d9a72175c7632774f8fd relevant openings consulted. Previously read the 9 Dec all-number kernel/N>=94 theorem at manager commit 577caf647ecdea5653b38cff5634710ed1ff1f21 and allocation (684fe61c3156e679f01bcf4f026477f2d08875a2), all seven Dec8 private packages and Dec9 excitation/clocks report/replay retained unchanged; this is continuation using those verified lemmas, not full archival CI.

Pinned original NOV7 public source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd; helper checks hash and executes geometry prefix, excluding Delta/eta. Actual all-five 190 cochains, 50 vertex source X=C Plinear and original H64 rank-four projections P3, P5 at hidden stiffnesses 18,16. Use native signed incidence 360 links plus prior explicit four root star joins (364 edges, 175 independent compact cycles); root0, fixed reference-dressed dodeca quintet W from rational eigenvalue2 of native vertex Laplacian, equal stripped gains, uniform independent endpoint shortest paths. Local U(1) completion, compact Haar, choice of reference chart/quintet at curvature, bosonic truncation, normal mode transfer, and unit electric kinetic are declared model hypotheses; native H64/24, v61 charge and continuum not replaced or solved. No observed quantities used. New derivations are conditional consequences of explicitly named model; do not identify any output with a physical mass, time, temperature, abundance or gravity coefficient.

## 1. Quantitative strict positive contact shift relative to the actual contact-free ground, full 175-rotor model N=2

Prior integrated-contact bound merely exceeded bridge-only energy or a free neutral rotor. Here compare the two actual ground energies of the *same charged compact spatial model* with all gauge directions, without a cutoff. Define matter Hilbert L²(T^175,H_p=Sym² C^5) and active rooted hidden L²(T^175,C^8); in reference tree Fourier chart m∈Z^175. Construct integer fundamental cycles C_j with identity on cotree links, div0; strings F_i native signed path root→site have div=e_i−e_root, no cotree entries. Matter electric field F_i+F_j+Σm_k C_k and hidden field Σm_k C_k, unit electric energy ||field||²/2. Actual potential H_p includes projected native twisted incidence-square stiffness and path-averaged bridge, both PSD. Full coupled Hamiltonian block (G=E_routes A†A; Abar=E_routes A, H_h=18P3+16P5):

    H = [ H_p + G/4, −Abar†/sqrt(2);
          −Abar/sqrt(2), D ],    D=H_h+K_hidden.

H_free=diag(H_p,D). This is prior T1 stiffness-as-H finite coupling, not canonical oscillator and no time unit claimed. All multiplication potentials bounded for fixed band/internal dimension. K>=|m|²/2 in both sectors, compact resolvent (finite internal dimensions and finite number of rotors), H_p>=K. D>=16. Kinetic retains every physical string and all cross terms of cycle Gram; use cotree inequality only for a lower estimate, never replace kinetic in calculation.

**Certified trial upper for actual E_f=inf spec H_p.** In constant Fourier sector the native incidence coefficients are integers (only zero character paths survive); dodeca bridge block exact (1+v_i·v_j)/5 where v_i raw dodeca points length sqrt3, each block has L5 diagonal 4, dipole Gram normalized. Multiply off-diagonal bridge by exact path-count collision ratio, diagonal by1. Integer rational tensor B in unwhitened Wrat basis from rounded Ritz vector (written out in stdout; not a fitted physical constant), site tensor S=Wrat B Wrat^T. Exact norm 1099508190544. Matter potential numerator 2 sum (S S^T)_ij K0_ij; electric numerator sum S_ij² ||F_i+F_j||²/2. Outward interval using exact algebraic point and rational path inputs yields E_trial∈[13.3845702774995567564654685259591677183794586142278,13.3845702774995567564654685259591677183794586142309] (full endpoints stdout). Hence E_f<13.5<16 and E_free=E_f. No approximate eigenvalue used as lower bound.

**Explicit measure-dependent contact bound.** Prior interpolation basis rows I=(1,2,3,9,13), rational determinant1, path counts 5,5,21,21,21. Pick 3 lexicographically first distinct relative path characters at each row; all 15 pairwise character differences nonzero. Separate coordinate choices may share characters, no independence assumed for Haar bad sets (union bound). Set r=1/2048, good set where all 15 selected complex phase separations >=r. P5 projected portal monomials X_i X_j on these 15 site pairs have one component of magnitude >1/100 by direct interval sign tests (premise V1 exact global moment Gram); this verifies the bound without relying on floating min. In normalized W, certify sigma_min(W_I)^2 >1/64 by exact rational LDL of Wrat_I^T Wrat_I−(Wrat^T Wrat)/64. Pivots 61/16,6479/3904,1305/1672,259/640,8149/37296 all positive. Thus any symmetric pair tensor b has at least one entry of W_I b W_I^T of modulus >= ||b||_F/(64·5), and one selected coefficient in the vector polynomial A(q)b has norm >= ||b||_F/(64·500) (offdiagonal factor2 only helps).

Exploit **total degree two** instead of a full five-variable Vandermonde product. Holding all other endpoint phases fixed, extract q_i² coefficient at three chosen values by leading-coefficient interpolation with sum of reciprocal denominators <=3/r², or q_i q_j coefficient by the four-point mixed difference with denominator >=r² and coefficient sum4. At least one value has norm >= (r²/4)||b||/(64·500). Since at most two endpoint choices were fixed, independent route probability >=1/21²=1/441 for that tuple, uniformly for any other fixed choices. Integrate other draws. Therefore on good set G>=g_* I with exact g_*=1/127109595882904879104000000. This improves the initial full tensor-product attempt (~1e-95 ground bound; superseded, not used). No numerical singular-value threshold in certificate.

**Prevent kinetic-energy concentration on bad set for all entangled states.** For normalized p(A) in matter form domain with <H_p>≤14, each single-coordinate derivative L² norm ≤sqrt28<6 via physical cotree electric kinetic; normalized Haar. Each bad event is |exp(i k·A)−1|<r for nonzero integer k. Pick a coordinate with k_j≠0: for every other angle its fibre measure fraction <=r/2 (since 2 arcsin(r/2)/pi<=r/2) regardless of integer multiplicity. On a 1D fibre, continuous H¹ representative obeys sup||p||² ≤ fibre mean ||p||²+4pi sqrt(mean||p||² mean||∂p||²) by fundamental theorem and Cauchy-Schwarz. Integrate other coords, obtain probability per event <=(r/2)(1+4pi sqrt28)<97 r/2. Union bound mass bad <=1455/4096<1/2. Thus <G>≥g_*/2 for every such state, including gauge-entangled p; no frozen background or product ansatz.

**Finite-energy Schur, relative lower theorem.** At E<=13.75, D−E≥16−13.75=9/4. Jensen multiplication Abar†Abar≤G and resolvent operator order imply

    H_p + G/4 − (1/2) Abar†(D−E)^(-1) Abar − E
       >= H_p−E + G/36.

Choose delta=g_*/72=1/9151890903569151295488000000 ≈1.09267036784e−28, and E=E_f+delta<13.75. For normalized p with <H_p>≤14, RHS expectation >=delta−delta=0; else >14−E>0. Completing square in hidden variable, exact Schur lower bound H>= (E_f+delta)I. Strict positive lower bound **above true contact-free ground**, no truncation and no restriction on gauge entanglement. Tiny conservative mathematical constant; it is not an estimate of observed splitting or actual shift magnitude. Proof uses fixed unit electric coefficient and specified independent route measure/stiffness Hamiltonian, so it does not close native physical confinement or alpha. The flat zero-contact all-N circular theorem remains valid for its flat normal-ordered model; this bound N2 only, not N>=94 actual finite coupling. Common-parent can use J1 conditioned 243 tuple proof with smaller probability, but not assumed identical.

## 2. All elementary-cycle Galerkin finite-energy recoil comparison

All active dodeca paths cover 59 cotree axes, the other 116 cycles decouple for this projected band/rooted histories *without additional curvature potential*. Include vacuum plus all ±60 oriented native dodeca diamond cycles (121 indices), then ± all 59 active fundamental cycles (199 union), then 32 largest contact-free vacuum residual shifts divided by 1+|local electric-block ground−vacuum energy| with their negatives (239 union). Selection uses geometry and free residual only, not desired result. Full 175 physical flux chart; each Galerkin index represents exact physical link field including strings. Reference integer characters packed in base16 over 59 active axes; digits bounded by4 in needed differences, so exact injective. Build stiffness Fourier coefficients on full chart (32,003 dictionary shifts before dropping zero), mean source 15,878 shifts; 28,015 required differences among 239 indices. Full independent path average: for each pair of unordered site pairs, cancel shared endpoint exponents, then convolve exact integer histograms (same endpoint repeated twice uses same path). Keep counts for needed differences before dividing by count products. 11,155 shifts of compressed Gram retained, checks Hermitian and zero Fourier equals prior exact-count Haar Gram. This is not sampling or a low-order phase expansion. All coefficient contractions real numerical, not full interval.

| retained basis | dim | free Ritz ground | contact only | full finite coupling | difference full-free |
|---|---:|---:|---:|---:|---:|
| vacuum |23|13.3845702770|13.3915690271|13.3907998872|0.0062296102|
| diamonds |2783|13.3533608995|13.3604416538|13.3596655319|0.0063046324|
| plus fundamentals |4577|13.2127684310|13.2196991908|13.2189478222|0.0061793912|
| plus residual |5497|13.0952717016|13.1022727864|13.1015118465|0.0062401449|

Within last Galerkin matrix actual free ground projection u: raw contact 0.0070074272, zero-energy virtual recoil sums P3/P5 .0001228911/.0000676077, finite-energy recoil at E_free .0004248058/.0003379291, net .0062446923. Compute B†(D−E)^−1B on same full kinetic matrix, not history population or static inverse only. Full ground hidden P3/P5 masses .00008129138/.00010771435, eigen residual ~3e-14, Schur expectation residual ~5e-15. Absolute energies still drift downward with basis, **no certified truncation error on 0.00624** or full ground population. The theorem in §1 supplies an independent lower bound on sign for infinite model, not extrapolation of a Ritz difference. Previous N4 one-axis rigorously formulable exterior estimate remains scoped, not imported to full chart.

Same H and ground state: closed von Neumann entropy zero, coarse Born sector entropy .00193863 nats. Two projective readouts separated tau .125,.5,1,2 give activity per model unit .0004110722,.0009885720,.0005290367,.0001736497; first readout injects expectation energy .0015231013, marginal entropy increase .000471145,.004193585,.004407914,.002955124. These are actual computed joint probabilities and energy balance, not stationary autonomous flux: first readout changes state and provides energy. No clock calibration. Need native instrument rather than assuming readout.

## 3. Alternative native Gaussian-clock quantization and derived ordering terms

The original NOV7 temporal action contains r²/2 per squared nearest-neighbor time difference on 24 slices, r=pi/e, with local quadratic stiffness lambda/2. Under explicitly assumed real-coordinate positive Euclidean transfer with Lebesgue measure and split onsite potential, no clock twist within fixed sector, kernel on one real mode is sqrt(r²/2pi) exp[-r²(x'−x)²/2−lambda(x'²+x²)/4]. Match the exact Mehler kernel of exp[-epsilon(a†a+1/2)]: epsilon=acosh(1+lambda/(2r²)), inverse ground width Omega=sqrt(lambda r²+lambda²/4); Omega/sinh epsilon=r² and Omega coth epsilon=r²+lambda/2. From native lambda_p=2, lambda_h=18,16:

    epsilon_p=1.1578822873269692, epsilon_3=2.735090250017087, epsilon_5=2.632376432256414
    Omega_p=1.916092746739963, Omega_3=10.249034233867377, Omega_5=9.239658614520126
    pair detunings .419325675363149 and .316611857602476.

These are dimensionless *transfer* gaps, not stiffness values 2,18,16 nor real-time frequencies. Classical source energy and covariant clock remain unchanged before extension; scalar potential full native entropic term contains frozen KMS bias and is not inserted. Here project only equal stripped portal and active 8 hidden, not full native H64. No Lorentzian identification or specific beta derived.

For charged complex z=x+iy with common real oscillator width, z=(a+b†)/sqrt(Omega). Take positive charged quanta b†, antiparticle a vacuum. The commuting configuration multiplication z†²z², projected to a-vacuum, acts as b²(b†)², **literal anti-normal order on the reduced particle sector**, not arbitrarily chosen normal order. Source conversion −Re(y† h) projects to −sum A_sa b_s† B_a/(sqrt(2) Omega_p sqrt(Omega_h,s))+h.c. with normalized pair annihilators B_ij=a_i a_j/sqrt(1+delta_ij) (rename particle b to matter ladder a for this expression). In real reference Fourier vacuum G symmetric, direct projected portal = (1/(2 Omega_p²)) sum G_ab B_b B_a†. For general phases transpose consistently with charge convention. Projection to no antiparticles and truncating excited band is a declared restriction, not proof that true evolution stays there. Native Euclidean potential is a commuting multiplication, no freedom of operator order before projection; the positive transfer prior and projection remain unselected by URT.

Normal, anti, and Weyl option of the reduced particle symbol related by [B_b,B_a†]=one-body contraction plus vacuum delta_ab. Formula for one-body contraction from indices (i,j),(k,l): sum over 4 contractions with one index equal; unmated creation/annihilation index supplies a†a; divide sqrt((1+delta_ij)(1+delta_kl)). For G=I, M=6I, vacuum tr=15. Exact Fock action verified independently by creating pair first then annihilating, vs normal + dGamma(M)+tr G. Reduced Weyl gives one-half M and one-quarter trace (not a different Weyl ordering of original commuting coordinate multiplication). Actual flat M/(2Ω_p²) eigenvalues .0346990261 (3), .0374427663 (2), vacuum .0894913055. Haar zero-Fourier eigenvalues .0186683329,.0189162413,.0219596978,.0220190277,.0232794976, vacuum .0524213986. Vacuum term can itself depend on full phases: subtracting it is a physical change to gauge potential unless constant, so separate diagnostic. No N>=94 literal-order theorem transplanted to other quantization.

Within N fixed charge sector n_p+2 n_h=N=2 or4, compute both additive H0+V and explicitly projected symmetric transfer T=e^{-V/2}e^{-H0}e^{-V/2}. Important: exponentiation after projection is not exact projection of full nonlinear transfer. The flat Gaussian H0 from Mehler; curved Haar block includes actual projected onsite curvature difference in same oscillator basis and same unit electric charge-string Hamiltonian as extra term, not derived electric inertia. Chain log derivative at s=0 for T(s) with V scaled by s is V_ij times ((E_i−E_j)/2)coth((E_i−E_j)/2), in H0 eigenbasis, not additive V. Derive from matrix log divided difference applied to T'=−{V,T0}/2. Finite-difference checks: initial N4 full matrix log t=1e-6 assertion failed due extreme conditioning; reran symmetric differences in principal low-energy block (gap<8, 132 dims for curved N4), max error <2.3e−9 (full derivative formula algebraic, check scoped). Full transfer ground/top six computed from largest eigenvalues, not tiny eigenvalues. All final tests pass.

N4 flat normal transfer lowest two both 4.6315291493 (third 4.6317630); literal coordinate transfer lowest two 4.8617968568, third 4.8620084027 and hidden-count masses 0.9987405165,.0012574343,.00000204927, vs normal hidden essentially zero. Thus degeneracy not lifted at flat in these tractable spectra, but actual pure matter dark-state characterization changes in literal transfer. Haar charge-string N4 ground two hidden occupations ~.99998416 under literal; N2 ~.99999208 one history. These differ from stiffness-H results §2, showing quantization selection essential. No masses/P5 physical abundance inferred.

## 4. Original 24-slice count as conditional trace state and a constructive reversible entropy law

For the chosen positive finite transfer and trivial/global-fixed-charge clock twist only, define rho=T^24/Tr T^24 from the periodic Euclidean trace (not an assumed physical temperature, not native golden-holonomy Boltzmann identification). Effective H=−log T; formal KMS length24, no physical seconds or beta. Hidden coarse readout groups (n_h3,n_h5), X=P5 charge fraction 2 n_h5/N. Same state yields entropy S=−Tr rho log rho, BKM covariance chi=sum_ij L(p_i,p_j)|<i|X−<X>|j>|² with log mean L; numerical derivative of normalized trace under H+hX equals −24 chi, independently checked. No fitted Delta.

| model coordinate/literal | N | S nats | P5 charge fraction | chi_BKM | variance | half-clock coarse event activity per Euclidean slice |
|---|---:|---:|---:|---:|---:|---:|
| flat |2|2.7046645711|.00976611846|.00386194455|.00967074139|.00131943140|
| Haar+strings zero Fourier |2|1.6611279275|.9215984938|.07224902771|.07225471006|1.22592951e-6|
| flat |4|4.2083616019|.02700110237|.00516232382|.01291496064|.00695239883|
| Haar+strings zero Fourier |4|2.7610864483|.93414535497|.03175237862|.03175525870|2.39273871e-6|

Key constructive two-copy law from *same transfer* independent of entrywise positivity: at exact half of native 24-slice circle,
    J_ij=Tr(P_j T^12 P_i T^12)/Tr T^24=||P_i T^12 P_j||_HS²/Tr T^24.
Nonnegative, symmetric, total1, marginals pi_i=Tr(P_i rho). Defines reversible two-copy event with nonzero off-diagonal probability (reflection positivity). It is a Euclidean joint probability, not proof of a real-time sequential measurement/instrument. Other separations 1 and6 have negative fine joint entries in examples; negative sign triangles in number-basis T cannot be removed by diagonal rephasing. Do not interpret arbitrary positive operator as classical path law. Still explicit **alternative** finite autonomous Markov map M_ji=J_ij/pi_i built by iterating the two-copy conditional law. This iteration is extra model assumption; no gain or temperature inserted. Detailed balance, stationary pi, activity (1−Tr J)/12 and stationary mean entropy production exactly0. All computed coarse J positive numerically; convergence eigenvalues shown. From any initial p, p'=Mp, forward F_ij=p_i M_ji, reversed B_ij=p'_j M_ij. Detailed balance yields exact D(F||B)=D(p||pi)−D(p'||pi)>=0. Tested from all-pair and all-P5 for 1,8,64 steps, verifies entropy balance. Flat N2 second eigen .54704765, flat N4 .44736657, strong relaxation; Haar+strings N2 second .99998232 and N4 .99998244, slow equilibration. Example N4 Haar all-pair start KL 22.94438 drops to .25023846 in first step then .24975463 at64; all-P5 starts .13396549, remains .13280178 after64. Quantitative finite map and stationary bias are model-specific predictions, not physical selection. Activity nonzero even at zero mean entropy production; do not equate horizon area/time to entropy production. No area coefficient without common metric, physical clock and boundary state. The half-circle law illustrates a positive transfer route with explicit measure, not a derivation of actual irreversible event clock.

## 5. Handoff and closure tests

R1-CONTACT-CURV T1/M1,V1: independent check §1 relative comparison and exact certificate, in particular coefficient extraction, reference cotree electric lower and fibre bound. Next use J1 common-parent conditional event to derive analogous relative energy comparison with same physical strings; derive tight infinite-lattice energy enclosures or actual low-energy exterior bound for adaptive multi-cycle subspaces (current 0.00624 is not certified), N4 many-cycle extension and follow original two flat dark eigenvectors across an explicitly stated interpolation. Restore all positive H64 modes, actual 24-clock, nontrivial holonomy and anti-particle/other-mode virtual corrections before claiming physical ordering. Verify Gaussian transfer is derived from microscopic evolution (not assumed positive Euclidean transfer); derive compact electric kinetic from same path measure and actual v61 charge. New T1-TRANSFER-REFLECTION owner T1/J1, checker V1/H1: derive native normalized kernel and gauge holonomy with physical instrument; compare actual sequential event law with Euclidean reflected joint and real-time readout; closure normalized stationary probabilities, reversible/irreversible activity and entropy in common state, units fixed without external gain, plus area scaling from common coframe L2. No physical clock or KMS beta yet.

T2-REDSHIFT stays behind manager's explicit contact pickup; rotate to oldest ready background evolution when shared normalized stress arrives, retain original 9/13 look-elsewhere classification; no observational comparison until independent curve and units. All five solids remain unified geometry; no change to core hypotheses or selection of 24/600-cell replacement. No physical closure notification.

## Reproduction

Python 3 NumPy, SciPy, SymPy, mpmath. Save each named code block below, obtain pinned NOV7 public source as nov7.py (helper verifies hash), run:

    OPENBLAS_NUM_THREADS=1 python -u entropy_contact_finite_energy_bound.py nov7.py
    OPENBLAS_NUM_THREADS=1 python -u entropy_contact_full_cycle_galerkin.py nov7.py
    OPENBLAS_NUM_THREADS=1 python -u entropy_contact_transfer_ordering.py nov7.py

All final logs appended; numerical results may differ in last digits, degenerate eigenvectors and wall durations. First two intermediate failed/improved hypotheses recorded above, no fabricated pass. The private checkpoint includes the same scripts and full stdout. Reference geometry and route helpers reused unchanged; no original source modifications.

Run chronology: start 10:38:00 UTC, final ordering/BKM/map test collected 10:48:01, corrected full multi-cycle calculation verified completed by 10:50:27; proof, coding and other calculations throughout, no idle padding. Calculation wall proxy at least 601s (actual active duration not independently metered; no claim of exact active-minute percentage). Publication below after final replay. 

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

### entropy_contact_finite_energy_bound.py

```python
#!/usr/bin/env python3
"""Relative interacting/contact-free ground bound on all 175 rotors.
Uses prior independent endpoint path measure, fixed reference-dressed band,
stiffness Hamiltonian, and unit electric kinetic (explicit hypotheses).
"""
from pathlib import Path
exec(Path(__file__).with_name('entropy_contact_routes.py').read_text().split('# Exact full fixed-connection')[0])
from fractions import Fraction as Fr
from itertools import combinations
import numpy as np
from scipy.linalg import eigh

# Integer full Gauss chart, with physical link fields rather than a
# diagonal approximation in cotree coordinates.
treeflux=[vector(ref[i]) for i in range(n)]
cycles=[]
for l in cotree:
    a,b=links[l];c=np.zeros(len(links),int);c[l]=1;c-=treeflux[a]-treeflux[b]
    cycles.append(c)
cycles=np.array(cycles)
assert np.array_equal(cycles[:,cotree],np.eye(175,dtype=int)) and not np.any(div@cycles.T)
Fv=np.array([treeflux[o+i] for i in range(20)])
Fs=np.array([Fv[i]+Fv[j] for i,j in sites])
assert not np.any(Fs[:,cotree])
print('actual cotree rank',len(cotree),'active path axes',sum(any(x[k]!=128 for d in Pth for x in d) for k in range(175)))
print('physical cycle length histogram',dict(Counter(np.sum(cycles*cycles,axis=1))))

# Exact Haar vacuum one-particle vertex stiffness. Incidence piece has
# integer coefficient; dodeca Cbridge= (1+raw_i.dot(raw_j))/5 exactly.
K0i=[[iv.mpf(0) for j in range(20)] for i in range(20)]
K0n=np.zeros((20,20))
raw_d=alph('dodecahedron')
for i in range(20):
    for j in range(20):
        lap=0
        for mid in np.flatnonzero(D0[:,o+j]):
            if D0[o+i,mid] and key((route(mid,o+j),route(o+i,mid)))==zkey:
                lap+=int(D0[o+i,mid]*D0[mid,o+j])
        prob=Fr(1) if i==j else Fr(dotcount(Pth[i],Pth[j]),counts[i]*counts[j])
        c=(iv.mpf(1)+sum(iv.mpf(a)*iv.mpf(b) for a,b in zip(raw_d[i],raw_d[j])))/5
        K0i[i][j]=lap+c*iv.mpf(prob.numerator)/prob.denominator
        K0n[i,j]=lap+float(c.mid)*float(prob)
        assert abs(float(K0i[i][j].mid)-K0n[i,j])<1e-13
assert np.max(abs(K0n-K0n.T))<1e-12
def unpair(v):
    b=np.zeros((5,5))
    for z,(i,j) in zip(v,modes):b[i,j]=b[j,i]=z/sqrt(1+(i!=j))
    return b
def pairmat(L):
    bs=np.array([unpair(v) for v in np.eye(15)])
    return 2*np.einsum('aij,ik,bkj->ab',bs,L,bs)
E0=Bpair.T@(np.sum(Fs*Fs,axis=1)[:,None]*Bpair)/2
H0=pairmat(W.T@K0n@W)+E0
ee,V=eigh(H0)
print('free full-Haar zero-mode Ritz eigenvalues',ee.tolist())

# Convert a numerical minimizer to a rational test vector before
# certifying its energy by interval sums; no numerical eigenvalue used
# as a lower bound or as a value of a physical constant.
b=unpair(V[:,0]);T=np.linalg.solve(W0.T@W0,W0.T@W)
b0=T@b@T.T;Dnr=2**20
Bi=np.round(b0*Dnr).astype(np.int64)
assert np.array_equal(Bi,Bi.T)
S=np.array(Wrat,dtype=np.int64)@Bi@np.array(Wrat,dtype=np.int64).T
norm=int(sum(int(a)**2 for a in S.flat))
ss=S@S.T
ek_num=sum(int(S[i,j])**2*int((Fv[i]+Fv[j])@(Fv[i]+Fv[j])) for i in range(20) for j in range(20))
ritz=(2*sum(int(ss[i,j])*K0i[i][j] for i in range(20) for j in range(20))+iv.mpf(ek_num)/2)/norm
print('rational trial integer tensor coordinates',Bi.tolist(),'norm',norm,'energy interval',ritz)
assert ritz.b < iv.mpf(27)/2

# Every phase pair used by independent interpolation is a nontrivial
# character after reference gauge fixing; selected 3 paths fixed by
# lexicographic ordering, no sampled target or angle selection.
for i in chosen:
    ss0=sorted(Pth[i])[:3];assert len(ss0)==3
    for p,q in combinations(ss0,2):assert p!=q
    print('basis row',i,'path count',counts[i],'three relative character supports',[[k for k,v in enumerate(x) if v!=128] for x in ss0])
detgram=int((Wrat.T*Wrat).det());pmin=Fr(1,np.prod([counts[i] for i in chosen],dtype=np.int64).item())
# Outward interval checks rather than relying on the prior displayed
# floating lower magnitude.
pp=[[ivq(P5[i,j]) for j in range(20)] for i in range(20)]
qmin=iv.mpf(1)/100
for i,j in combinations_with_replacement(chosen,2):
    proj=[sum(pp[a][l]*Xi[l][i]*Xi[l][j] for l in range(20)) for a in range(20)]
    assert any(v.a>qmin.b or v.b<(-qmin).a for v in proj)
assert detgram>0
print('det exact mode Gram',detgram,'minimum conditional sample probability',pmin)

# Strengthen full tensor-product interpolation using total degree TWO.
# Certify a rational lower on sigma_min(Wchosen)^2 by exact LDL in
# the unwhitened metric. At least one coefficient >= s2/500 ||b||_F.
minsv2=float(np.linalg.svd(W[chosen],compute_uv=False)[-1]**2)
s2=Fr(1,2**int(np.ceil(-np.log2(minsv2))+1))
Qcert=Wrat[chosen,:].T*Wrat[chosen,:]-sy.Rational(s2.numerator,s2.denominator)*(Wrat.T*Wrat)
_,diagcert=Qcert.LDLdecomposition(hermitian=False);assert all(diagcert[i,i]>0 for i in range(5))
# For diag q_i² use 3-point leading-coefficient interpolation (sum
# of reciprocal denominators <=3/r²). For offdiag q_i q_j use the
# mixed difference at two points per endpoint (<=4/r²). Hold every
# other endpoint fixed; these coefficients don't depend on them.
# Sample probability for at most two selected independent endpoints
# is >=1/(max count)^2. This gives r^4 rather than r^20 or r^40.
r=Fr(1,2048);p2=Fr(1,max(counts[i] for i in chosen)**2)
goodG=p2*(s2/500)**2*(r*r/4)**2
print('exact selected-row singular-square lower',s2,'LDL pivots',[str(diagcert[i,i]) for i in range(5)],'pair sampling floor',p2)
# 1D Sobolev concentration: each bad character set has normalized Haar
# fraction <=r/2 on a coordinate fibre. For kinetic<=14, derivative
# norm <=sqrt(28)<6 and 1+4*pi*6 <97. Union of 15 events.
bad=15*r*97/2
assert bad<Fr(1,2)
# Target energy E<=13.75, hidden diagonal block >=16. True Schur
# coefficient >=1/4 - 1/(2*(16-13.75))=1/36.
schur=Fr(1,36);gap=schur*goodG/2
assert gap<Fr(1,4)
print('bad mass bound exact',bad,'good Gram lower exact fraction',goodG)
print('full infinite rotor strict ground shift lower bound',gap,'decimal',float(gap))
print('relative bound holds against actual contact-free ground, not bridge-only baseline; no truncation or fitted constant')
```

### entropy_contact_full_cycle_galerkin.py

```python
#!/usr/bin/env python3
"""All physical dodeca diamond cycles + fundamental cycles, full Fourier coefficients.
Finite Galerkin, not a truncation-certified approximation to all 175 rotors.
"""
from pathlib import Path
exec(Path(__file__).with_name('entropy_contact_finite_energy_bound.py').read_text())
from scipy.sparse import coo_matrix,bmat,csr_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply
from scipy.optimize import brentq
from math import log
import time

# All terms supported in the same dodeca component. Encode balanced
# multi-indices in base16, exact for |digits|<=4 in these convolutions.
act=[k for k in range(175) if solid[links[cotree[k]][0]]==list(g).index('dodecahedron')]
assert len(act)==59
pos={j:i for i,j in enumerate(act)}
def pack(k):
    assert all(v==128 for i,v in enumerate(k) if i not in pos)
    return sum((k[i]-128)<<(4*j) for j,i in enumerate(act))
def packm(m):return sum(int(x)<<(4*j) for j,x in enumerate(m))
def unpack(k):
    m=[]
    for _ in act:
        d=((k+8)%16)-8;m.append(d);k=(k-d)//16
    assert k==0
    return np.array(m,dtype=int)
P=[{pack(k):c for k,c in p.items()} for p in Pth]
DP=[{pack(k):c for k,c in p.items()} for p in Dpair]

# Full dodeca primitive diamond boundary set, then all reference
# fundamental cycles. These are geometry-selected finite orbit shells.
S1={0};S2={0}
for f in F:
    if np.any(f[cotree]):
        a=f[np.array(cotree)[act]]
        if np.any(a):
            assert np.array_equal(a@cycles[act],f)
            S1.update([packm(a),packm(-a)])
S2=S1|{e*(1<<(4*j)) for j in range(59) for e in (-1,1)}
print('diamond Fourier indices',len(S1),'plus fundamental indices',len(S2))

# Actual native stiffness Fourier coefficients before full rotor compression.
Kf=defaultdict(lambda:np.zeros((20,20)))
for i in range(20):
    for j in range(20):
        for mid in np.flatnonzero(D0[:,o+j]):
            if D0[o+i,mid]:
                k=-pack(key((route(mid,o+j),route(o+i,mid))))
                Kf[k][i,j]+=D0[o+i,mid]*D0[mid,o+j]
        if i==j:Kf[0][i,j]+=C[o+i,o+j]
        else:
            cc=C[o+i,o+j]/(counts[i]*counts[j])
            for a,x in P[i].items():
                for b,y in P[j].items():Kf[b-a][i,j]+=cc*x*y
for k,L in Kf.items():assert np.max(abs(L-Kf[-k].T))<1e-12
assert np.max(abs(Kf[0]-K0n))<1e-12
Kf={k:pairmat(W.T@L@W) for k,L in Kf.items()}
Af=defaultdict(lambda:np.zeros((8,15)))
for a,p in enumerate(DP):
    for k,c in p.items():Af[k]+=maps[a]*(c/den[a])
print('full distinct stiffness/mean-source shifts',len(Kf),len(Af))

def ek(k):
    m=unpack(k);fl=m@cycles[act];H=np.zeros((23,23));e=np.sum((Fs+fl)**2,axis=1)/2
    H[:15,:15]=Bpair.T@(e[:,None]*Bpair);H[15:,15:]=np.diag(np.repeat([18.,16.],4)+sum(fl*fl)/2)
    return H
def make_basis(ss):return [0]+sorted(ss-{0},key=lambda k:(int(unpack(k)@cycles[act]@(unpack(k)@cycles[act])),k))
def assemble(ss,contact=None,conversion=True):
    mm=make_basis(ss);nb=len(mm);ii=[];jj=[];vv=[];zL=np.zeros((15,15));zA=np.zeros((8,15))
    for i,m in enumerate(mm):
        for j,q in enumerate(mm):
            k=m-q
            if i!=j and k not in Kf and (contact is None or k not in contact) and (not conversion or (k not in Af and -k not in Af)):continue
            H=np.zeros((23,23));H[:15,:15]=Kf.get(k,zL)
            if contact is not None:H[:15,:15]+=contact.get(k,zL)/4
            if contact is not None and conversion:H[15:,:15]=-Af.get(k,zA)/sqrt(2);H[:15,15:]=-Af.get(-k,zA).T/sqrt(2)
            if i==j:H+=ek(m)
            a,b=np.where(abs(H)>1e-16);ii.extend((23*i+a).tolist());jj.extend((23*j+b).tolist());vv.extend(H[a,b].tolist())
    H=coo_matrix((vv,(ii,jj)),shape=(23*nb,23*nb)).tocsr();assert np.max(abs((H-H.T).data),initial=0)<1e-10
    return H,mm
def solve(H,k=4):
    a,b=eigsh(H,k=k,which='SA',tol=1e-10,v0=np.random.default_rng(19).normal(size=H.shape[0]));return a,b

# Strengthen the geometry shell by the largest free-vacuum residual
# shifts relative to the exact diagonal electric cost. No desired answer.
e_v,u_v=ee[0],V[:,0]
scores=[]
for k,L in Kf.items():
    if k not in S2:
        ev=np.linalg.eigvalsh(ek(k)[:15,:15]+Kf[0])[0]
        score=np.linalg.norm(L@u_v)/(1+abs(ev-e_v));scores.append((score,k))
S3=S2|{q for _,k in sorted(scores,reverse=True)[:32] for q in (k,-k)}
print('augmented first residual indices',len(S3))
for name,ss in [('vacuum',{0}),('diamonds',S1),('fundamentals',S2),('residual',S3)]:
    H,mm=assemble(ss,conversion=False);eg,vg=solve(H)
    print('contact-free Ritz',name,H.shape[0],eg.tolist(),'residuals',np.linalg.norm(H@vg-vg*eg,axis=0).tolist(),flush=True)

# Exact full path-average quartic Fourier coefficients needed by S3.
# No sampling. Compute integer histograms pair-by-pair, keeping only
# differences m-q in the nested finite Galerkin sets. Pair endpoint
# cancellation first; integer arithmetic until final normalization.
wanted={m-q for m in S3 for q in S3};print('needed Fourier differences',len(wanted),flush=True)
single={(i,a):({a*k:v for k,v in P[i].items()},counts[i]) for i in range(20) for a in (1,2)}
def red(a,b):
    d=Counter(sites[b]);d.subtract(sites[a]);neg=[(i,-k) for i,k in d.items() if k<0];posi=[(i,k) for i,k in d.items() if k>0]
    def side(v):
        if not v:return {0:1},1
        if len(v)==1:return single[v[0]]
        ix=siteidx[tuple(sorted(i for i,k in v))];return DP[ix],int(den[ix])
    return side(neg),side(posi)
fw=Fpair.T@Fpair
entries=defaultdict(list);t0=time.monotonic()
for a in range(210):
    entries[0].append((a,a,float(fw[a,a])))
    for b in range(a+1,210):
        (D,da),(E,db)=red(a,b);c=Counter()
        for x,u in D.items():
            for y,v in E.items():
                k=y-x
                if k in wanted:c[k]+=u*v
        sc=fw[a,b]/(da*db)
        for k,v in c.items():
            entries[k].append((a,b,v*sc));entries[-k].append((b,a,v*sc))
    if a%50==0:print('quartic progress',a,'seconds',time.monotonic()-t0,flush=True)
GF={}
for k,ent in entries.items():
    i,j,v=zip(*ent);M=coo_matrix((v,(i,j)),shape=(210,210)).tocsr();GF[k]=Bpair.T@(M@Bpair)
assert np.max(abs(GF[0]-Gh))<1e-12
for k in GF:assert np.max(abs(GF[k]-GF[-k].T))<1e-12
print('nonzero Gram shifts retained',len(GF),'exact-count elapsed',time.monotonic()-t0,flush=True)

for name,ss in [('vacuum',{0}),('diamonds',S1),('fundamentals',S2),('residual',S3)]:
    H0f,mm=assemble(ss,conversion=False);Hc,_=assemble(ss,GF,conversion=False);H,_=assemble(ss,GF)
    Efree,vfree=solve(H0f);EC,vc=solve(Hc);EF,vf=solve(H)
    print('comparison',name,'Ritz free/contact-only/full',Efree.tolist(),EC.tolist(),EF.tolist(),'relative full-free',EF[0]-Efree[0],flush=True)
    # True energy-dependent virtual recoil in same projected space.
    bd=np.array([23*i+j for i in range(len(mm)) for j in range(15)])
    hd=np.array([23*i+j for i in range(len(mm)) for j in range(15,23)])
    HH=H[hd,:][:,hd];D=HH.diagonal();assert np.max(abs((HH-diags(D)).data),initial=0)<1e-12
    B=H[hd,:][:,bd];u=vfree[bd,0];u/=np.linalg.norm(u)
    z=B@u;G=(Hc[bd,:][:,bd]-H0f[bd,:][:,bd]);direct=float(u@(G@u));
    self0=abs(z)**2/D;selfE=abs(z)**2/(D-Efree[0]);
    sp=np.tile(np.repeat([0,1],4),len(mm))
    print('free-ground projection contact',direct,'zero-E recoil channel sums',[self0[sp==i].sum() for i in (0,1)],'finite-E recoil channel sums',[selfE[sp==i].sum() for i in (0,1)],'finite-E net',direct-selfE.sum(),flush=True)
    us=vf[bd,0];hs=vf[hd,0];check=us@(H[bd,:][:,bd]@us)-EF[0]*(us@us)-np.sum(abs(B@us)**2/(D-EF[0]))
    print('Schur residual expectation',check,'history mass by channel',[float(np.sum(abs(hs[sp==i])**2)) for i in (0,1)],'full eigen residual',np.linalg.norm(H@vf[:,0]-EF[0]*vf[:,0]),flush=True)
    assert abs(check)<1e-8
    if name=='residual':
        Hlast=H;gstate=vf[:,0];eg=EF[0];mm_last=mm

# Coarse Born two-time record on computed ground. No stationary/reset
# interpretation; same H and state also give coherent energy/entropy.
def ent(p):return -sum(x*log(x) for x in p if x>1e-16)
group=np.tile(np.repeat([0,1,2],[15,4,4]),len(mm_last));born=np.array([np.sum(abs(gstate[group==i])**2) for i in range(3)])
print('ground coarse sector probabilities',born.tolist(),'sector entropy nats',ent(born),'global von Neumann entropy 0',flush=True)
for tau in (.125,.5,1.,2.):
    J=np.zeros((3,3));e_after=0
    for i in range(3):
        x=gstate*(group==i);e_after+=float(x@(Hlast@x))
        y=expm_multiply(-1j*tau*Hlast,x)
        for j in range(3):J[i,j]=np.sum(abs(y[group==j])**2)
    assert np.max(abs(J.sum(1)-born))<1e-9
    print('two-time coarse tau',tau,'joint',J.tolist(),'events per model time',(1-np.trace(J))/tau,'readout energy injection',e_after-eg,'marginal entropy change',ent(J.sum(0))-ent(born),flush=True)
print('FULL CYCLE GALERKIN CHECKS PASSED (finite variational candidate; no physical clock calibration)')
```

### entropy_contact_transfer_ordering.py

```python
#!/usr/bin/env python3
"""Native discrete Gaussian transfer + canonical coordinate-projection ordering.
Fixed band and active history, a declared positive transfer and Fock projection;
not native Lorentzian time or a derivation of compact gauge inertia.
"""
from pathlib import Path
exec(Path(__file__).with_name('entropy_contact_finite_energy_bound.py').read_text())
from scipy.linalg import eigh
from math import acosh,cosh,sinh,pi,e

# Exact Mehler matching of exp[-r²(x'-x)²/2-lambda(x²+x'²)/4]
# to oscillator transfer exp[-epsilon (a†a+1/2)] with scale Omega.
r0=s['r'];lam=np.array([2.,18.,16.]);eps=np.arccosh(1+lam/(2*r0*r0));Om=np.sqrt(lam*r0*r0+lam*lam/4)
assert np.max(abs(Om/np.sinh(eps)-r0*r0))<1e-12
assert np.max(abs(Om/np.tanh(eps)-(r0*r0+lam/2)))<1e-12
print('native Gaussian action r',r0,'Mehler gaps',eps.tolist(),'oscillator inverse widths',Om.tolist(),'pair detunings',(eps[1:]-2*eps[0]).tolist())

# The real 2-coordinate configuration operator is z=(a+b†)/sqrt(Omega).
# On the b-particle, a-vacuum sector, P z†² z² P is exactly anti-order
# of b pair operators (charge basis convention). Confirm at simple modes.
def occ(n,d):return [tuple(np.bincount(x,minlength=d)) for x in combinations_with_replacement(range(d),n)]
def annih(p,i,j=None):
    a=list(p);c=sqrt(a[i]);a[i]-=1
    if not c:return None,0
    if j is not None:c*=sqrt(a[j]/(1+(i==j)));a[j]-=1
    return tuple(a),c
def create(p,i,j=None):
    a=list(p);c=sqrt(a[i]+1);a[i]+=1
    if j is not None:c*=sqrt((a[j]+1)/(1+(i==j)));a[j]+=1
    return tuple(a),c
def contraction(G):
    M=np.zeros((5,5))
    for a,(i,j) in enumerate(modes):
        for b,(k,l) in enumerate(modes):
            f=G[a,b]/sqrt((1+(i==j))*(1+(k==l)))
            for u,v in ((i,j),(j,i)):
                for x,y in ((k,l),(l,k)):
                    if u==x:M[y,v]+=f
    assert np.max(abs(M-M.T))<1e-12
    return M,np.trace(G)
assert np.max(abs(contraction(np.eye(15))[0]-6*np.eye(5)))<1e-12

def calc(N,model,G,A):
    st=[(p,h) for nh in range(N//2+1) for p in occ(N-2*nh,5) for h in occ(nh,8)]
    ids={p:i for i,p in enumerate(st)};d=len(st);ep=np.repeat(eps[1:],4);oh=np.repeat(Om[1:],4)
    Lops=np.zeros((5,5,d,d));Qops=np.zeros((15,15,d,d));Tops=np.zeros((8,15,d,d));anti=np.zeros((d,d))
    for col,(p,h) in enumerate(st):
        for v in range(5):
            q,c=annih(p,v)
            if c:
                for u in range(5):
                    x,b=create(q,u);Lops[u,v,ids[x,h],col]+=c*b
        for aa,(i,j) in enumerate(modes):
            q,c=annih(p,i,j)
            if c:
                for bb,(u,v) in enumerate(modes):
                    x,b=create(q,u,v);Qops[bb,aa,ids[x,h],col]+=c*b
                for a in range(8):
                    y,b=create(h,a);Tops[a,aa,ids[q,y],col]+=c*b
            # literal B_b B_a†; independently check full commutator
            q,c=create(p,i,j)
            for bb,(u,v) in enumerate(modes):
                x,b=annih(q,u,v)
                if b:anti[ids[x,h],col]+=G[aa,bb]*c*b
    def liftL(L):return np.einsum('ab,abij->ij',L,Lops)
    def liftQ(Q):return np.einsum('ab,abij->ij',Q,Qops)
    def liftA(A):return np.einsum('ab,abij->ij',A,Tops)
    M,tr=contraction(G);normal=liftQ(G)
    assert np.max(abs(anti-normal-liftL(M)-tr*np.eye(d)))<1e-11
    # Coordinate operator after projection: factor sqrt(2) B†/Omega
    # for z⊗z; source from -Re y†A(z⊗z). Classical pointwise potential
    # contains no adjustable ordering convention prior to projection.
    base=normal/(2*Om[0]**2);selfL=liftL(M)/(2*Om[0]**2);vac=tr/(2*Om[0]**2)
    src=liftA(A/(sqrt(2)*Om[0]*np.sqrt(oh)[:,None]));src=-(src+src.T)
    E0d=np.array([eps[0]*sum(p)+np.dot(ep,h) for p,h in st]);E0mat=np.diag(E0d)
    extra=np.zeros_like(src)
    if model=='Haar+charge strings':
        L=W.T@K0n@W-2*np.eye(5)
        extra+=liftL(L)/(2*Om[0]) + np.trace(L)/(2*Om[0])*np.eye(d)
        E2=Bpair.T@(np.array([Fv[i]@Fv[j] for i,j in sites])[:,None]*Bpair)
        # separate added electric Hamiltonian in same chosen reference
        # flux zero-mode; not derived from the Gaussian clock.
        E0mat+=liftL(W.T@(np.sum(Fv*Fv,axis=1)[:,None]*W))/2+liftQ(E2)
    e0,U0=eigh(E0mat);T0=(U0*np.exp(-(e0-e0[0])))@U0.T
    print('ordering tests N',N,model,'dim',d,'onebody contraction eig',eigh(M/(2*Om[0]**2),eigvals_only=True).tolist(),'vac',vac,'free first',e0[:6].tolist())
    for name,alpha,beta in [('normal',0,0),('Weyl',.5,.25),('coordinate/literal',1,1),('literal-vacuum-subtracted',1,0)]:
        Vp=base+alpha*selfL+beta*vac*np.eye(d)+src+extra
        ea=eigh(E0mat+Vp,eigvals_only=True)
        v,Q=eigh(Vp);Sx=(Q*np.exp(-v/2))@Q.T
        T=Sx@T0@Sx;ts,Ux=eigh(T);assert ts.min()>0
        Et=e0[0]-np.log(ts[::-1]);gs=Ux[:,-1]
        hmass=[sum(abs(gs[k])**2 for k,(p,h) in enumerate(st) if sum(h)==nh) for nh in range(N//2+1)]
        # Exact derivative of -log[T(s)] at zero, divided differences of 
        # exp; this is not the simple additive V unless [H0,V]=0.
        de=e0[:,None]-e0[None,:];F=np.ones_like(de);mask=abs(de)>1e-10;z=de[mask]/2;F[mask]=z/np.tanh(z)
        dH=F*(U0.T@Vp@U0);dh=eigh(dH,eigvals_only=True)
        print(' ',name,'additive',ea[:6].tolist(),'sandwich transfer',Et[:6].tolist(),'ground h counts',hmass,'log derivative norm diff',np.linalg.norm(dH-U0.T@Vp@U0),flush=True)
        # Test the derivative formula on a low-energy principal block.
        # The full N4 string transfer has extreme condition number:
        # finite differencing its full matrix log at 1e-6 is unreliable.
        # A symmetric difference in the conditioned block tests the
        # exact divided-difference identity without that numerical issue.
        k=int(np.sum(e0-e0[0]<8));Vsmall=(U0.T@Vp@U0)[:k,:k];vs,Qs=eigh(Vsmall);Tsmall=np.diag(np.exp(-(e0[:k]-e0[0])))
        def hlog(t):
            S=(Qs*np.exp(-t*vs/2))@Qs.T;tv,tU=eigh(S@Tsmall@S)
            return (tU*(-np.log(tv)))@tU.T
        t=1e-4;err=np.max(abs((hlog(t)-hlog(-t))/(2*t)-dH[:k,:k]))
        print('   conditioned derivative finite-difference block',k,'maxerr',err,flush=True)
        assert err<1e-6
        if name=='coordinate/literal':
            # If (and only if) the native 24-slice periodic action is
            # interpreted as the chosen positive projected transfer, its
            # normalized trace state is rho=T^24/Tr T^24. No inserted beta.
            L=24*(np.log(ts)-np.log(ts[-1]));p=np.exp(L);p/=p.sum()
            L-=np.log(np.exp(L).sum());Stherm=-float(p@L)
            counts_h=np.array([(sum(h[:4]),sum(h[4:])) for pp,h in st]);groups=sorted(set(map(tuple,counts_h)));ix=[np.all(counts_h==g,axis=1) for g in groups]
            rho=(Ux*p)@Ux.T;born=np.array([np.trace(rho[np.ix_(i,i)]) for i in ix]);assert abs(born.sum()-1)<1e-10
            Xq=2*counts_h[:,1]/N;Xbar=float(np.diag(rho)@Xq);DX=Ux.T@(Xq[:,None]*Ux)-Xbar*np.eye(d)
            dp=p[:,None]-p[None,:];dl=L[:,None]-L[None,:];logmean=(p[:,None]+p[None,:])/2;mask=abs(dl)>1e-10;logmean[mask]=dp[mask]/dl[mask]
            bkm=float(np.sum(logmean*abs(DX)**2));var=float(np.diag(rho)@(Xq-Xbar)**2);assert bkm<=var+1e-10
            Heff=(Ux*(-np.log(ts)))@Ux.T
            def response(h):
                ev,R=eigh(Heff+h*np.diag(Xq));wp=np.exp(-24*(ev-ev[0]));wp/=wp.sum();return float(wp@(abs(R)**2).T@Xq)
            t=1e-5;fd=(response(t)-response(-t))/(2*t);assert abs(fd+24*bkm)<1e-7
            print('   24-trace state S,n_h3/n_h5 probabilities,P5 charge fraction,BKM,variance,response slope',Stherm,list(zip(groups,born.tolist())),Xbar,bkm,var,fd,flush=True)
            for tau in (1,6,12):
                A0t=(Ux*np.exp(tau*L/24))@Ux.T;B0t=(Ux*np.exp((24-tau)*L/24))@Ux.T
                Jfine=A0t*B0t.T;J=np.array([[Jfine[np.ix_(i,j)].sum() for j in ix] for i in ix]);assert np.max(abs(J.sum(0)-born))<1e-9
                if tau==12:assert Jfine.min()>=0 and np.max(abs(J-J.T))<1e-10
                print('   Euclidean separation',tau,'coarse joint',J.tolist(),'min fine joint',Jfine.min(),'negative fine entries',int(np.sum(Jfine < -1e-14)),'half-clock activity per slice' if tau==12 else 'formal offdiag per slice',(1-np.trace(J))/tau,flush=True)
                if tau==12:
                    # Explicit alternative finite Markov model: iterate
                    # the two-copy conditional law, NOT a proof that
                    # the Euclidean path or native time is Markov.
                    pi0=J.sum(1);M=J.T/pi0[None,:];assert np.max(abs(M@pi0-pi0))<1e-12
                    sym=J/np.sqrt(pi0[:,None]*pi0[None,:]);eigen=eigh(sym,eigvals_only=True)
                    print('   half-clock conditional chain eigenvalues',eigen.tolist(),'stationary entropy production exactly zero',flush=True)
                    def KL(a,b):
                        m=a>0;return float(a[m]@np.log(a[m]/b[m]))
                    for init in (0,groups.index((0,N//2))):
                        pp=np.eye(len(groups))[:,init];d0=KL(pp,pi0)
                        for kstep in range(1,65):
                            pn=M@pp;Fwd=pp[:,None]*M.T;Rev=pn[:,None]*M.T;Rev=Rev.T
                            sig=KL(Fwd.flatten(),Rev.flatten());assert abs(sig-KL(pp,pi0)+KL(pn,pi0))<1e-8
                            pp=pn
                            if kstep in (1,8,64):print('   half-clock chain initial',groups[init],'steps',kstep,'population',pp.tolist(),'KL remaining',KL(pp,pi0),'last sigma',sig,'start KL',d0,flush=True)
            # T itself is a positive operator, not generally a positive
            # number-basis kernel. A negative triangle survives any
            # diagonal sign rephasing; it rules out a naive path law.
            sign=np.sign(T)*(abs(T)>1e-10);badtriangle=None
            for i in range(d):
                for j in np.flatnonzero(sign[i]):
                    if i==j:continue
                    k0=np.flatnonzero(sign[i,j]*sign[j,:]*sign[:,i]<0)
                    if len(k0):badtriangle=(i,int(j),int(k0[0]));break
                if badtriangle is not None:break
            print('   transfer signed triangle witness (or None)',badtriangle,flush=True)
for N in (2,4):
    calc(N,'flat',A0.T@A0,A0)
    Az=np.einsum('i,iab->ab',np.array([D.get(zkey,0)/d for D,d in zip(Dpair,den)]),maps)
    calc(N,'Haar+charge strings',Gh,Az)
print('MEHLER/ORDERING TESTS PASSED; native transfer measure and physical Hamiltonian selection still open')
```

### Executed stdout: Final relative ground bound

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
actual cotree rank 175 active path axes 59
physical cycle length histogram {np.int64(6): 34, np.int64(4): 74, np.int64(8): 34, np.int64(10): 16, np.int64(12): 15, np.int64(14): 2}
free full-Haar zero-mode Ritz eigenvalues [13.384570277003276, 13.529956345234586, 13.662825225608549, 13.869462793087758, 14.005092609598965, 14.200966609259636, 14.351682980296912, 14.424891351271185, 14.572056924724878, 14.89425046850295, 15.118994095268018, 15.17975039874876, 15.40626936607905, 15.651779749367362, 16.582083832551987]
rational trial integer tensor coordinates [[177385, -75710, -159138, 31732, -45945], [-75710, 22507, 76532, -15465, 19211], [-159138, 76532, 74608, 6218, 70254], [31732, -15465, 6218, -15305, -23581], [-45945, 19211, 70254, -23581, -3274]] norm 1099508190544 energy interval [13.38457027749955675646546852595916771837945861422780885, 13.38457027749955675646546852595916771837945861423086649]
basis row 1 path count 5 three relative character supports [[58], [58, 90], [93]]
basis row 2 path count 5 three relative character supports [[59], [59, 91], [59, 81]]
basis row 3 path count 21 three relative character supports [[60], [60, 90], [61, 99]]
basis row 9 path count 21 three relative character supports [[69, 93, 94], [69], [69, 94]]
basis row 13 path count 21 three relative character supports [[59], [59, 91], [59, 81]]
det exact mode Gram 5184 minimum conditional sample probability 1/231525
exact selected-row singular-square lower 1/64 LDL pivots ['61/16', '6479/3904', '1305/1672', '259/640', '8149/37296'] pair sampling floor 1/441
bad mass bound exact 1455/4096 good Gram lower exact fraction 1/127109595882904879104000000
full infinite rotor strict ground shift lower bound 1/9151890903569151295488000000 decimal 1.0926703678362353e-28
relative bound holds against actual contact-free ground, not bridge-only baseline; no truncation or fitted constant

```

### Executed stdout: Final multi-cycle Galerkin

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
actual cotree rank 175 active path axes 59
physical cycle length histogram {np.int64(6): 34, np.int64(4): 74, np.int64(8): 34, np.int64(10): 16, np.int64(12): 15, np.int64(14): 2}
free full-Haar zero-mode Ritz eigenvalues [13.384570277003276, 13.529956345234586, 13.662825225608549, 13.869462793087758, 14.005092609598965, 14.200966609259636, 14.351682980296912, 14.424891351271185, 14.572056924724878, 14.89425046850295, 15.118994095268018, 15.17975039874876, 15.40626936607905, 15.651779749367362, 16.582083832551987]
rational trial integer tensor coordinates [[177385, -75710, -159138, 31732, -45945], [-75710, 22507, 76532, -15465, 19211], [-159138, 76532, 74608, 6218, 70254], [31732, -15465, 6218, -15305, -23581], [-45945, 19211, 70254, -23581, -3274]] norm 1099508190544 energy interval [13.38457027749955675646546852595916771837945861422780885, 13.38457027749955675646546852595916771837945861423086649]
basis row 1 path count 5 three relative character supports [[58], [58, 90], [93]]
basis row 2 path count 5 three relative character supports [[59], [59, 91], [59, 81]]
basis row 3 path count 21 three relative character supports [[60], [60, 90], [61, 99]]
basis row 9 path count 21 three relative character supports [[69, 93, 94], [69], [69, 94]]
basis row 13 path count 21 three relative character supports [[59], [59, 91], [59, 81]]
det exact mode Gram 5184 minimum conditional sample probability 1/231525
exact selected-row singular-square lower 1/64 LDL pivots ['61/16', '6479/3904', '1305/1672', '259/640', '8149/37296'] pair sampling floor 1/441
bad mass bound exact 1455/4096 good Gram lower exact fraction 1/127109595882904879104000000
full infinite rotor strict ground shift lower bound 1/9151890903569151295488000000 decimal 1.0926703678362353e-28
relative bound holds against actual contact-free ground, not bridge-only baseline; no truncation or fitted constant
diamond Fourier indices 121 plus fundamental indices 199
full distinct stiffness/mean-source shifts 32003 15878
augmented first residual indices 239
contact-free Ritz vacuum 23 [13.384570277003279, 13.529956345234588, 13.662825225608557, 13.869462793087767] residuals [4.896974274009978e-15, 4.0731415296990956e-15, 7.607145884003155e-15, 3.856065815054778e-15]
contact-free Ritz diamonds 2783 [13.353360899462457, 13.439269024420252, 13.509917375453716, 13.6481635851901] residuals [1.6057112124689092e-14, 3.056813800731159e-14, 1.598861355528699e-14, 1.5098773192766148e-11]
contact-free Ritz fundamentals 4577 [13.21276843099488, 13.358535831790027, 13.437836057829038, 13.491606242351436] residuals [5.482783951067888e-14, 6.429717560389139e-14, 4.798054037882461e-12, 3.3361031895275117e-10]
contact-free Ritz residual 5497 [13.095271701626814, 13.228472418551922, 13.329455304204004, 13.424244442487078] residuals [2.6829791573472088e-14, 4.127047566076597e-14, 3.1994615691453153e-12, 9.248042252620292e-11]
needed Fourier differences 28015
quartic progress 0 seconds 0.012022080998576712
quartic progress 50 seconds 6.017983384997933
quartic progress 100 seconds 18.633210158997827
quartic progress 150 seconds 24.98593430300025
quartic progress 200 seconds 25.34945609999704
nonzero Gram shifts retained 11155 exact-count elapsed 28.651451030997123
comparison vacuum Ritz free/contact-only/full [13.384570277003279, 13.529956345234588, 13.662825225608557, 13.869462793087767] [13.391569027084437, 13.536790491152447, 13.669547759670932, 13.874948590246213] [13.390799887197067, 13.536099487442995, 13.669136885022839, 13.874693116485926] relative full-free 0.006229610193788204
free-ground projection contact 0.007004482027521204 zero-E recoil channel sums [np.float64(0.00011555287417243308), np.float64(5.228902668496247e-05)] finite-E recoil channel sums [np.float64(0.0004506518049100134), np.float64(0.00031988029332357954)] finite-E net 0.006233949929287611
Schur residual expectation -8.6239609203842e-15 history mass by channel [9.765681391274306e-05, 0.00012249679149673706] full eigen residual 9.740657228803941e-15
comparison diamonds Ritz free/contact-only/full [13.353360899462457, 13.439269024420252, 13.509917375453716, 13.6481635851901] [13.360441653796757, 13.445880151179898, 13.516424290375424, 13.655076273720267] [13.359665531874352, 13.445434206127699, 13.515822797475758, 13.654528693647537] relative full-free 0.006304632411895383
free-ground projection contact 0.007087106262995456 zero-E recoil channel sums [np.float64(0.000111351694746904), np.float64(6.644715341714926e-05)] finite-E recoil channel sums [np.float64(0.00040991478714672057), np.float64(0.0003677910495666196)] finite-E net 0.006309400426282116
Schur residual expectation -1.943107133528521e-15 history mass by channel [8.341779777030746e-05, 0.0001293413742749731] full eigen residual 3.004125161705092e-14
comparison fundamentals Ritz free/contact-only/full [13.21276843099488, 13.358535831790027, 13.437836057829038, 13.491606242351436] [13.219699190785056, 13.365399945682464, 13.444237312117403, 13.498394058873695] [13.218947822237546, 13.364739899915367, 13.443909636047838, 13.497911384391564] relative full-free 0.006179391242666199
free-ground projection contact 0.00693674432972152 zero-E recoil channel sums [np.float64(0.00011521554917799777), np.float64(6.268022968997737e-05)] finite-E recoil channel sums [np.float64(0.0004174322994327909), np.float64(0.0003355170191838081)] finite-E net 0.0061837950111049205
Schur residual expectation 2.9102479974507656e-14 history mass by channel [8.381021005896648e-05, 0.00011381817100073716] full eigen residual 4.470475230803023e-14
comparison residual Ritz free/contact-only/full [13.095271701626814, 13.228472418551922, 13.329455304204004, 13.424244442487078] [13.102272786365639, 13.235601745296947, 13.33608713398678, 13.430756808968663] [13.101511846527373, 13.234850303809012, 13.335699195242583, 13.430391897095273] relative full-free 0.00624014490055913
free-ground projection contact 0.0070074272156596135 zero-E recoil channel sums [np.float64(0.00012289112264811573), np.float64(6.760768375934974e-05)] finite-E recoil channel sums [np.float64(0.0004248058176702349), np.float64(0.0003379291165545992)] finite-E net 0.00624469228143478
Schur residual expectation 5.215337710307022e-15 history mass by channel [8.129138356679553e-05, 0.00010771435223489856] full eigen residual 2.814351815454227e-14
ground coarse sector probabilities [0.9998109942641975, 8.129138356679553e-05, 0.00010771435223489856] sector entropy nats 0.0019386283902094027 global von Neumann entropy 0
two-time coarse tau 0.125 joint [[0.9997596243452931, 3.417004335716312e-05, 1.7199875548373825e-05], [1.0206562758436463e-08, 8.128117694069473e-05, 6.334234560648584e-14], [3.904395878449774e-09, 7.215638757058134e-14, 0.0001077104477668637]] events per model time 0.000411072239994148 readout energy injection 0.0015231013160708073 marginal entropy change 0.0004711448146985243
two-time coarse tau 0.5 joint [[0.9993168797432579, 0.0002861707292784711, 0.00020794379166535733], [1.1887005099982022e-07, 8.117250085940995e-05, 1.2656385722502044e-11], [5.257341132239182e-08, 1.3821653783406373e-11, 0.00010766176500192248]] events per model time 0.0009885719817617211 readout energy injection 0.0015231013160708073 marginal entropy change 0.004193585404653696
two-time coarse tau 1.0 joint [[0.9992823061580709, 0.00013144267209306112, 0.00039724543403428134], [2.0941031746267277e-07, 8.108187396273843e-05, 9.928659440484187e-11], [1.389969003759144e-07, 9.328642114106693e-11, 0.0001075752620481015]] events per model time 0.0005290367059183065 readout energy injection 0.0015231013160708073 marginal entropy change 0.00440791389932088
two-time coarse tau 2.0 joint [[0.9994642037468474, 0.00029433686690491317, 5.245365044788427e-05], [2.8557470100548405e-07, 8.10056259964477e-05, 1.8286934238828618e-10], [2.2294482241651212e-07, 1.0089292388677359e-10, 0.0001074913065195581]] events per model time 0.00017364966031829798 readout energy injection 0.0015231013160708073 marginal entropy change 0.002955124314028168
FULL CYCLE GALERKIN CHECKS PASSED (finite variational candidate; no physical clock calibration)

```

### Executed stdout: Final transfer ordering, clock and entropy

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
actual cotree rank 175 active path axes 59
physical cycle length histogram {np.int64(6): 34, np.int64(4): 74, np.int64(8): 34, np.int64(10): 16, np.int64(12): 15, np.int64(14): 2}
free full-Haar zero-mode Ritz eigenvalues [13.384570277003276, 13.529956345234586, 13.662825225608549, 13.869462793087758, 14.005092609598965, 14.200966609259636, 14.351682980296912, 14.424891351271185, 14.572056924724878, 14.89425046850295, 15.118994095268018, 15.17975039874876, 15.40626936607905, 15.651779749367362, 16.582083832551987]
rational trial integer tensor coordinates [[177385, -75710, -159138, 31732, -45945], [-75710, 22507, 76532, -15465, 19211], [-159138, 76532, 74608, 6218, 70254], [31732, -15465, 6218, -15305, -23581], [-45945, 19211, 70254, -23581, -3274]] norm 1099508190544 energy interval [13.38457027749955675646546852595916771837945861422780885, 13.38457027749955675646546852595916771837945861423086649]
basis row 1 path count 5 three relative character supports [[58], [58, 90], [93]]
basis row 2 path count 5 three relative character supports [[59], [59, 91], [59, 81]]
basis row 3 path count 21 three relative character supports [[60], [60, 90], [61, 99]]
basis row 9 path count 21 three relative character supports [[69, 93, 94], [69], [69, 94]]
basis row 13 path count 21 three relative character supports [[59], [59, 91], [59, 81]]
det exact mode Gram 5184 minimum conditional sample probability 1/231525
exact selected-row singular-square lower 1/64 LDL pivots ['61/16', '6479/3904', '1305/1672', '259/640', '8149/37296'] pair sampling floor 1/441
bad mass bound exact 1455/4096 good Gram lower exact fraction 1/127109595882904879104000000
full infinite rotor strict ground shift lower bound 1/9151890903569151295488000000 decimal 1.0926703678362353e-28
relative bound holds against actual contact-free ground, not bridge-only baseline; no truncation or fitted constant
native Gaussian action r 1.1557273497909217 Mehler gaps [1.1578822873269692, 2.735090250017087, 2.632376432256414] oscillator inverse widths [1.9160927467399629, 10.249034233867377, 9.239658614520126] pair detunings [0.4193256753631487, 0.3166118576024757]
ordering tests N 2 flat dim 23 onebody contraction eig [0.034699026135442554, 0.0346990261354426, 0.034699026135442665, 0.03744276630425575, 0.03744276630425589] vac 0.08949130550741974 free first [2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384]
  normal additive [2.3157645746539344, 2.315764574653937, 2.3157645746539384, 2.3157645746539384, 2.315764574653939, 2.3157645746539397] sandwich transfer [2.3157645746539366, 2.315764574653938, 2.315764574653938, 2.315764574653939, 2.3157645746539393, 2.3157645746539397] ground h counts [np.float64(1.0000000000000004), np.float64(6.602688137881434e-28)] log derivative norm diff 0.001172397559891306
   conditioned derivative finite-difference block 23 maxerr 2.8375597594280067e-11
  Weyl additive [2.3728364271662357, 2.3728364271662366, 2.3733104481169986, 2.373310448116999, 2.3733104481170013, 2.373898180742731] sandwich transfer [2.372836427166235, 2.3728364271662357, 2.373309978761438, 2.3733099787614425, 2.3733099787614442, 2.3738967338658785] ground h counts [np.float64(0.9999999999999999), np.float64(3.1649121581848076e-27)] log derivative norm diff 0.001172397559891306
   conditioned derivative finite-difference block 23 maxerr 5.834858984865576e-11
  coordinate/literal additive [2.474653932432243, 2.474653932432244, 2.4754683308208016, 2.475468330820803, 2.475468330820804, 2.476358260308262] sandwich transfer [2.474653932432244, 2.4746539324322443, 2.4754672169098755, 2.4754672169098773, 2.475467216909878, 2.476354694118513] ground h counts [np.float64(1.0000000000000002), np.float64(8.34782581620178e-28)] log derivative norm diff 0.001172397559891306
   conditioned derivative finite-difference block 23 maxerr 2.3327601614703417e-11
   24-trace state S,n_h3/n_h5 probabilities,P5 charge fraction,BKM,variance,response slope 2.7046645710997987 [((np.int64(0), np.int64(0)), 0.9901070060799018), ((np.int64(0), np.int64(1)), 0.009766118455253955), ((np.int64(1), np.int64(0)), 0.0001268754648440959)] 0.009766118455253957 0.003861944552032072 0.009670741385571903 -0.09268666960942847
   Euclidean separation 1 coarse joint [[0.9881992071101006, 0.0018904267552269248, 1.7372214574229023e-05], [0.0018904267552269252, 0.007875678974417908, 1.2725609120956036e-08], [1.7372214574229023e-05, 1.2725609120956059e-08, 0.000109490524660746]] min fine joint -2.059068539449483e-08 negative fine entries 20 formal offdiag per slice 0.003815623390820866
   Euclidean separation 6 coarse joint [[0.9833973926762842, 0.006657987245427191, 5.162615819014982e-05], [0.006657987245427192, 0.0031079553865705385, 1.758232562232455e-07], [5.162615819014982e-05, 1.758232562232455e-07, 7.507348339772283e-05]] min fine joint -5.854382421504496e-10 negative fine entries 2 formal offdiag per slice 0.0022365964089579213
   Euclidean separation 12 coarse joint [[0.9821906769518289, 0.00785912712803652, 5.720200003620663e-05], [0.00785912712803652, 0.0019067320522852633, 2.5927493216654903e-07], [5.720200003620663e-05, 2.5927493216654903e-07, 6.94141898757227e-05]] min fine joint 3.1211751313295327e-31 negative fine entries 0 half-clock activity per slice 0.0013194314005008367
   half-clock conditional chain eigenvalues [0.18730133084785341, 0.5470476488387085, 1.0] stationary entropy production exactly zero
   half-clock chain initial (np.int64(0), np.int64(0)) steps 1 population [0.9920045721528468, 0.007937654293703975, 5.777355344922227e-05] KL remaining 0.00020844828288528724 last sigma 0.00973380646219396 start KL 0.009942254745079182
   half-clock chain initial (np.int64(0), np.int64(0)) steps 8 population [0.9901080151199105, 0.009766120220502467, 0.00012586465958677596] KL remaining 4.037746792714366e-09 last sigma 9.4848464928024e-09 start KL 0.009942254745079182
   half-clock chain initial (np.int64(0), np.int64(0)) steps 64 population [0.9901070060799004, 0.009766118455253936, 0.0001268754648440957] KL remaining -1.223427927007952e-15 last sigma 6.350697749480556e-21 start KL 0.009942254745079182
   half-clock chain initial (np.int64(0), np.int64(1)) steps 1 population [0.804733954850659, 0.19523949673777352, 2.654841156744981e-05] KL remaining 0.4179384898746749 last sigma 4.210897694189317 start KL 4.628836184063991
   half-clock chain initial (np.int64(0), np.int64(1)) steps 8 population [0.990107185044035, 0.009767646325295714, 0.0001251686306691873] KL remaining 1.1652233023932276e-08 last sigma 3.0355488610747064e-08 start KL 4.628836184063991
   half-clock chain initial (np.int64(0), np.int64(1)) steps 64 population [0.9901070060799005, 0.009766118455253938, 0.00012687546484409573] KL remaining -1.1113072815821795e-15 last sigma 5.363322955409747e-39 start KL 4.628836184063991
   transfer signed triangle witness (or None) (0, 1, 2)
  literal-vacuum-subtracted additive [2.3851626269248247, 2.3851626269248247, 2.3859770253133825, 2.3859770253133843, 2.3859770253133847, 2.386866954800843] sandwich transfer [2.385162626924823, 2.385162626924824, 2.3859759114024555, 2.3859759114024572, 2.385975911402458, 2.3868633886110935] ground h counts [np.float64(1.0000000000000004), np.float64(4.282259755424841e-28)] log derivative norm diff 0.001172397559891306
   conditioned derivative finite-difference block 23 maxerr 1.915134717478395e-11
ordering tests N 2 Haar+charge strings dim 23 onebody contraction eig [0.018668332881111176, 0.018916241250219554, 0.021959697772725315, 0.022019027741273574, 0.023279497557518274] vac 0.05242139860142394 free first [2.632376432256414, 2.632376432256414, 2.632376432256414, 2.632376432256414, 2.735090250017087, 2.735090250017087]
  normal additive [4.543023274733395, 4.543023802391041, 4.543023874935265, 4.543026922213219, 4.645711542025729, 4.645727864828125] sandwich transfer [4.543010855387857, 4.543013024143604, 4.543013381883844, 4.54302202188492, 4.6456481105024885, 4.645698362990701] ground h counts [np.float64(8.084498028525449e-06), np.float64(0.9999919155019711)] log derivative norm diff 0.09056413923232709
   conditioned derivative finite-difference block 20 maxerr 9.826160579651244e-10
  Weyl additive [4.55612864129614, 4.556129168078571, 4.556129240222092, 4.55613227825138, 4.658816985702777, 4.658833259956653] sandwich transfer [4.556116325029317, 4.556118479443761, 4.556118833537089, 4.556127418141637, 4.658754096246773, 4.658804004670764] ground h counts [np.float64(8.000107577945986e-06), np.float64(0.999991999892422)] log derivative norm diff 0.09055255637558238
   conditioned derivative finite-difference block 20 maxerr 1.6190866425347394e-09
  coordinate/literal additive [4.595444707063127, 4.595445232971761, 4.59544530471804, 4.595448333554665, 4.69813312812017, 4.698149354113421] sandwich transfer [4.595432492733902, 4.595434632960646, 4.595434983453771, 4.595443513223186, 4.69807077456829, 4.698120342644619] ground h counts [np.float64(7.916767961587902e-06), np.float64(0.9999920832320387)] log derivative norm diff 0.09054167951268241
   conditioned derivative finite-difference block 20 maxerr 1.3073412075126356e-09
   24-trace state S,n_h3/n_h5 probabilities,P5 charge fraction,BKM,variance,response slope 1.6611279274998074 [((np.int64(0), np.int64(0)), 7.3302591956195625e-06), ((np.int64(0), np.int64(1)), 0.9215984937558916), ((np.int64(1), np.int64(0)), 0.07839417598491298)] 0.9215984937558916 0.07224902771011196 0.0722547100627636 -1.733976674683779
   Euclidean separation 1 coarse joint [[3.740172891248186e-09, 5.724367843868499e-06, 1.6021511788598183e-06], [5.7243678438685e-06, 0.9215927667096366, 2.678411214901702e-09], [1.602151178859818e-06, 2.6784112149016997e-09, 0.07839257115532289]] min fine joint -1.131969192745899e-11 negative fine entries 78 formal offdiag per slice 1.4658394867694824e-05
   Euclidean separation 6 coarse joint [[1.6248434732714647e-10, 5.727856662564911e-06, 1.6022400487073272e-06], [5.727856662564912e-06, 0.9215927467306528, 1.9168576444783477e-08], [1.602240048707327e-06, 1.916857644478347e-08, 0.07839255457628784]] min fine joint -1.569370404074277e-14 negative fine entries 4 formal offdiag per slice 2.4497550958346714e-06
   Euclidean separation 12 coarse joint [[1.498882899546565e-10, 5.728144693655769e-06, 1.601964613673841e-06], [5.728144693655771e-06, 0.9215927401434336, 2.546776444565189e-08], [1.6019646136738411e-06, 2.5467764445651884e-08, 0.07839254855253486]] min fine joint 6.028157095691481e-18 negative fine entries 0 half-clock activity per slice 1.2259295119332325e-06
   half-clock conditional chain eigenvalues [1.1124836595397193e-05, 0.9999823203599655, 0.9999999999999994] stationary entropy production exactly zero
   half-clock chain initial (np.int64(0), np.int64(0)) steps 1 population [2.0447884031744353e-05, 0.7814382194123243, 0.21854133270364395] KL remaining 0.09515848203030886 last sigma 11.728341199730224 start KL 11.823499681760534
   half-clock chain initial (np.int64(0), np.int64(0)) steps 8 population [9.322904533065846e-06, 0.7814642567405529, 0.2185264203549135] KL remaining 0.09513128893713615 last sigma 2.948536298415771e-06 start KL 11.823499681760534
   half-clock chain initial (np.int64(0), np.int64(0)) steps 64 population [9.320932653807202e-06, 0.781602930587922, 0.21838774847941994] KL remaining 0.09496631139326109 last sigma 2.943608165574122e-06 start KL 11.823499681760534
   half-clock chain initial (np.int64(0), np.int64(1)) steps 1 population [6.215444938837988e-06, 0.9999937569207229, 2.7634338183280125e-08] KL remaining 0.0816374346607667 last sigma 8.188760536866337e-06 start KL 0.0816456234213035
   half-clock chain initial (np.int64(0), np.int64(1)) steps 8 population [6.215652035926331e-06, 0.9999840553810309, 9.728966932609777e-06] KL remaining 0.08153984571699162 last sigma 1.2681619845789606e-05 start KL 0.0816456234213035
   half-clock chain initial (np.int64(0), np.int64(1)) steps 64 population [6.216755027361051e-06, 0.9999064867037312, 8.7296541235957e-05] KL remaining 0.0809498218336966 last sigma 9.53855811951491e-06 start KL 0.0816456234213035
   transfer signed triangle witness (or None) (0, 1, 4)
  literal-vacuum-subtracted additive [4.543023308461709, 4.543023834370342, 4.543023906116618, 4.543026934953243, 4.645711729518747, 4.645727955512003] sandwich transfer [4.5430110941324475, 4.5430132343592176, 4.543013584852353, 4.5430221146217775, 4.645649375966861, 4.64569894404322] ground h counts [np.float64(7.916767960715492e-06), np.float64(0.9999920832320391)] log derivative norm diff 0.0905416795126824
   conditioned derivative finite-difference block 20 maxerr 1.415529915504976e-09
ordering tests N 4 flat dim 226 onebody contraction eig [0.034699026135442554, 0.0346990261354426, 0.034699026135442665, 0.03744276630425575, 0.03744276630425589] vac 0.08949130550741974 free first [4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877]
  normal additive [4.631529149307878, 4.631529149307878, 4.631764067571631, 4.631764067571634, 4.631764067571635, 4.631790144943134] sandwich transfer [4.631529149307875, 4.63152914930788, 4.631763026505599, 4.631763026505607, 4.631763026505613, 4.6317889883249155] ground h counts [np.float64(0.9999999999999999), np.float64(1.7946513645269758e-26), np.float64(1.4774649413932478e-29)] log derivative norm diff 0.007131415947919894
   conditioned derivative finite-difference block 226 maxerr 3.010435234429565e-10
  Weyl additive [4.724536869462632, 4.724536869462633, 4.72464390632009, 4.7246439063200905, 4.724643906320091, 4.725008931829437] sandwich transfer [4.724534932355042, 4.724534932355045, 4.724642028487239, 4.724642028487298, 4.724642028487352, 4.7250065055843935] ground h counts [np.float64(0.9995477276130009), np.float64(0.00045193162162764615), np.float64(3.4076537232289197e-07)] log derivative norm diff 0.007131415947919894
   conditioned derivative finite-difference block 226 maxerr 1.491093221117623e-10
  coordinate/literal additive [4.861800437328397, 4.861800437328398, 4.8620120274298495, 4.862012027429851, 4.862012027429852, 4.862634685505224] sandwich transfer [4.861796856788452, 4.861796856788453, 4.862008402742788, 4.862008402742791, 4.862008402742793, 4.862630203113385] ground h counts [np.float64(0.9987405164517135), np.float64(0.0012574342782405443), np.float64(2.049270045173943e-06)] log derivative norm diff 0.007131415947919894
   conditioned derivative finite-difference block 226 maxerr 2.747125123661166e-10
   24-trace state S,n_h3/n_h5 probabilities,P5 charge fraction,BKM,variance,response slope 4.208361601947253 [((np.int64(0), np.int64(0)), 0.9456508244406915), ((np.int64(0), np.int64(1)), 0.0534223730054805), ((np.int64(0), np.int64(2)), 0.0002869379684200137), ((np.int64(1), np.int64(0)), 0.0006338637345707093), ((np.int64(1), np.int64(1)), 5.955791018931757e-06), ((np.int64(2), np.int64(0)), 4.505981797751732e-08)] 0.027001102366669732 0.005162323822035246 0.012914960638529495 -0.123895771821092
   Euclidean separation 1 coarse joint [[0.9355415295495256, 0.009995541066520508, 1.010391048941023e-05, 0.00010346914566046909, 1.7967696150058564e-07, 1.0915342410925167e-09], [0.009995541066520508, 0.043336058479563434, 8.933023391120552e-05, 6.731907746069507e-07, 7.700296784736023e-07, 5.0322728172304374e-12], [1.0103910489410233e-05, 8.933023391120551e-05, 0.0001875027889276708, 4.263514475973251e-10, 6.087375601462967e-10, 2.7193952486593696e-15], [0.00010346914566046909, 6.731907746069508e-07, 4.263514475973246e-10, 0.0005287389852911984, 9.705993686030713e-07, 1.1387124384405122e-08], [1.7967696150058564e-07, 7.700296784736023e-07, 6.087375601462983e-10, 9.705993686030713e-07, 4.034867543867669e-06, 8.728926687444218e-12], [1.0915342410925171e-09, 5.032272817230392e-12, 2.7193952486602287e-15, 1.1387124384405122e-08, 8.728926687444196e-12, 3.2567395433119504e-08]] min fine joint -7.638961709739281e-07 negative fine entries 4536 formal offdiag per slice 0.020402102761752805
   Euclidean separation 6 coarse joint [[0.9103184448750077, 0.034898375999155476, 0.00012657651512575695, 0.0003055227526818494, 1.894597467034172e-06, 9.701253972005465e-09], [0.034898375999155476, 0.018382576240783217, 0.00013168758812575167, 8.78204747896692e-06, 9.508967798866919e-07, 2.33157203905109e-10], [0.00012657651512575695, 0.00013168758812575167, 2.8646879622520984e-05, 2.347315447457389e-08, 3.5118218313034498e-09, 5.696782489685434e-13], [0.0003055227526818494, 8.782047478966918e-06, 2.347315447457389e-08, 0.00031738930211082464, 2.1254648093515123e-06, 2.06943352424595e-08], [1.894597467034172e-06, 9.508967798866919e-07, 3.5118218313034506e-09, 2.1254648093515123e-06, 9.81248635751147e-07, 7.150507693053869e-11], [9.701253972005465e-09, 2.33157203905109e-10, 5.696782489685435e-13, 2.0694335242459496e-08, 7.150507693053871e-11, 1.4358996803967748e-08]] min fine joint -7.502627103394756e-07 negative fine entries 2526 formal offdiag per slice 0.0118253245158072
   Euclidean separation 12 coarse joint [[0.904052000658762, 0.04108197457007263, 0.0001768544730195338, 0.0003375024749100189, 2.4803498573366745e-06, 1.191407028766599e-08], [0.04108197457007262, 0.012227140832561958, 9.988597464966307e-05, 1.2683108669572702e-05, 6.881157645189771e-07, 4.03762164369921e-10], [0.00017685447301953378, 9.988597464966307e-05, 1.0150852547934663e-05, 4.3333675897437974e-08, 3.3332168506738557e-09, 1.3101340461867716e-12], [0.0003375024749100189, 1.2683108669572702e-05, 4.333367589743798e-08, 0.00028136997650747694, 2.244406420839479e-06, 2.043438690408394e-08], [2.4803498573366745e-06, 6.881157645189772e-07, 3.3332168506738557e-09, 2.244406420839479e-06, 5.394927836610113e-07, 9.297572494285312e-11], [1.191407028766599e-08, 4.0376216436992106e-10, 1.3101340461867716e-12, 2.043438690408394e-08, 9.297572494285313e-11, 1.2213312762408442e-08]] min fine joint 1.3417336734527957e-38 negative fine entries 0 half-clock activity per slice 0.006952398831127009
   half-clock conditional chain eigenvalues [0.03185125307152812, 0.08683484495837752, 0.18877301053141157, 0.27096412984974344, 0.4473665666367333, 1.0] stationary entropy production exactly zero
   half-clock chain initial (np.int64(0), np.int64(0)) steps 1 population [0.9560103764446739, 0.04344306958582804, 0.00018701879007416395, 0.00035689967817628226, 2.622902442668186e-06, 1.2598804949715561e-08] KL remaining 0.0011457888008630077 last sigma 0.054736096622845766 start KL 0.05588188542370866
   half-clock chain initial (np.int64(0), np.int64(0)) steps 8 population [0.9456518143344473, 0.05342237347702739, 0.0002869376575069257, 0.0006328835866187324, 5.946062758594583e-06, 4.488164114264065e-08] KL remaining 7.670163684458294e-10 last sigma 3.0695864991622803e-09 start KL 0.05588188542370866
   half-clock chain initial (np.int64(0), np.int64(0)) steps 64 population [0.9456508244406949, 0.053422373005480674, 0.0002869379684200146, 0.0006338637345707117, 5.955791018931778e-06, 4.505981797751747e-08] KL remaining 3.330808487441441e-15 last sigma -1.0512033061615349e-16 start KL 0.05588188542370866
   half-clock chain initial (np.int64(0), np.int64(2)) steps 1 population [0.6163508928196564, 0.3481099946433444, 0.035376470405185496, 0.00015102105913709918, 1.1616506762865082e-05, 4.56591385727324e-09] KL remaining 0.5587378199544378 last sigma 7.59750668352074 start KL 8.156244503475177
   half-clock chain initial (np.int64(0), np.int64(2)) steps 8 population [0.9456497997759548, 0.05342561308483893, 0.00028697275040147786, 0.0006316356843576371, 5.93404292830379e-06, 4.466151911076912e-08] KL remaining 4.062866835752036e-09 last sigma 1.8428366211711186e-08 start KL 8.156244503475177
   half-clock chain initial (np.int64(0), np.int64(2)) steps 64 population [0.9456508244406954, 0.0534223730054807, 0.0002869379684200147, 0.000633863734570712, 5.95579101893178e-06, 4.50598179775175e-08] KL remaining 3.774897707296795e-15 last sigma -1.1097322119060753e-16 start KL 8.156244503475177
   transfer signed triangle witness (or None) (0, 1, 2)
  literal-vacuum-subtracted additive [4.772309131820975, 4.772309131820977, 4.772520721922433, 4.772520721922434, 4.772520721922434, 4.773143379997802] sandwich transfer [4.77230555128103, 4.772305551281032, 4.772517097235367, 4.7725170972353705, 4.7725170972353705, 4.773138897605968] ground h counts [np.float64(0.9987405164517136), np.float64(0.0012574342782412523), np.float64(2.0492700451756506e-06)] log derivative norm diff 0.007131415947919894
   conditioned derivative finite-difference block 226 maxerr 1.76720277300646e-10
ordering tests N 4 Haar+charge strings dim 226 onebody contraction eig [0.018668332881111176, 0.018916241250219554, 0.021959697772725315, 0.022019027741273574, 0.023279497557518274] vac 0.05242139860142394 free first [5.264752864512828, 5.264752864512828, 5.264752864512828, 5.264752864512828, 5.264752864512828, 5.264752864512828]
  normal additive [7.175393767323102, 7.17539429497783, 7.175394367522381, 7.17539482263731, 7.175394895182567, 7.175394967725719] sandwich transfer [7.175368928497184, 7.175371097173866, 7.1753714549427485, 7.175373266006824, 7.175373623773223, 7.175373981491704] ground h counts [np.float64(1.090069563278348e-10), np.float64(1.6168936862429223e-05), np.float64(0.9999838309541306)] log derivative norm diff 1.2661929453920033
   conditioned derivative finite-difference block 132 maxerr 1.5269083983304732e-09
  Weyl additive [7.188499150798247, 7.188499677577791, 7.188499749721617, 7.188500204362021, 7.188500276506577, 7.188500348649021] sandwich transfer [7.188474518132029, 7.188476672468649, 7.188477026590057, 7.188478826959015, 7.188479181078053, 7.188479535149966] ground h counts [np.float64(1.0673830112865125e-10), np.float64(1.6000157518016235e-05), np.float64(0.9999839997357441)] log derivative norm diff 1.266084766775642
   conditioned derivative finite-difference block 132 maxerr 1.7448171796274892e-09
  coordinate/literal additive [7.2278152333811345, 7.227815759286906, 7.227815831033499, 7.227816285197344, 7.227816356944641, 7.227816428689864] sandwich transfer [7.227790804592209, 7.227792944742447, 7.227793295263154, 7.227795085043888, 7.227795435562318, 7.227795786034423] ground h counts [np.float64(1.0452137355884431e-10), np.float64(1.583347979926288e-05), np.float64(0.9999841664156799)] log derivative norm diff 1.26598477553727
   conditioned derivative finite-difference block 132 maxerr 2.1873489686186076e-09
   24-trace state S,n_h3/n_h5 probabilities,P5 charge fraction,BKM,variance,response slope 2.761086448281842 [((np.int64(0), np.int64(0)), 1.0848819835569606e-10), ((np.int64(0), np.int64(1)), 1.3305563327640175e-05), ((np.int64(0), np.int64(2)), 0.874620250845754), ((np.int64(1), np.int64(0)), 9.986872644285701e-07), ((np.int64(1), np.int64(1)), 0.11903690267963604), ((np.int64(2), np.int64(0)), 0.00632854211552954)] 0.9341453549672359 0.03175237861533918 0.031755258699631736 -0.7620570881883281
   Euclidean separation 1 coarse joint [[6.952150379876473e-18, 8.678548130160792e-14, 6.571182185547276e-11, 2.497601763100392e-14, 3.673145255625807e-11, 5.933155492882332e-12], [8.67854813016079e-14, 6.842975075119979e-09, 1.0865185240997207e-05, 1.5133583052151183e-11, 2.433519878512509e-06, 1.2686802606817977e-14], [6.571182185547276e-11, 1.0865185240997209e-05, 0.8746093805109248, 4.360974870574947e-14, 5.083832712023168e-09, 1.1213359397748789e-17], [2.497601763100392e-14, 1.513358305215119e-11, 4.360974870574947e-14, 5.201193864804214e-10, 7.394535983503858e-07, 2.5869834452288554e-07], [3.673145255625807e-11, 2.433519878512509e-06, 5.083832712023165e-09, 7.394535983503858e-07, 0.11903372415310126, 4.324937878437962e-10], [5.933155492882332e-12, 1.2686802606817979e-14, 1.1213359397748902e-17, 2.586983445228855e-07, 4.324937878437963e-10, 0.006328282978745377]] min fine joint -7.39330944259731e-12 negative fine entries 568 formal offdiag per slice 2.8604994134151518e-05
   Euclidean separation 6 coarse joint [[1.2595185198339323e-19, 3.794239573374325e-15, 6.579308727743505e-11, 1.1846034513960713e-15, 3.675636842071759e-11, 5.933763688566899e-12], [3.794239573374325e-15, 3.593879108537499e-10, 1.0871807116134777e-05, 1.5128211360854212e-11, 2.433381620502834e-06, 7.108610799911569e-14], [6.579308727743505e-11, 1.0871807116134775e-05, 0.8746093425889602, 2.4755841878465647e-13, 3.638363636420952e-08, 4.80691113667286e-16], [1.1846034513960713e-15, 1.5128211360854212e-11, 2.475584187846565e-13, 3.073348794594759e-11, 7.399285153140235e-07, 2.5871263867221785e-07], [3.675636842071759e-11, 2.433381620502834e-06, 3.638363636420952e-08, 7.399285153140235e-07, 0.11903368985382032, 3.095287259664082e-09], [5.933763688566899e-12, 7.108610799911568e-14, 4.806911136672859e-16, 2.5871263867221785e-07, 3.095287259664082e-09, 0.00632828030159828]] min fine joint -1.5994661475216293e-13 negative fine entries 10 formal offdiag per slice 4.781144249954572e-06
   Euclidean separation 12 coarse joint [[1.0693979790052051e-19, 3.4971926363050898e-15, 6.579988306374963e-11, 1.0916717334284869e-15, 3.6751991480093445e-11, 5.931734840543557e-12], [3.4971926363050905e-15, 3.3548651159074293e-10, 1.0872353744395467e-05, 1.5125826459105507e-11, 2.4328588740372658e-06, 9.3372197034201e-14], [6.579988306374963e-11, 1.0872353744395467e-05, 0.8746093300858268, 3.254570605384088e-13, 4.8340056481512356e-08, 8.227872569747302e-16], [1.0916717334284869e-15, 1.5125826459105507e-11, 3.254570605384088e-13, 2.869753264360615e-11, 7.399749739873817e-07, 2.586681405333536e-07], [3.675199148009344e-11, 2.4328588740372658e-06, 4.834005648151236e-08, 7.399749739873817e-07, 0.11903367735651443, 4.112465168647139e-09], [5.931734840543557e-12, 9.3372197034201e-14, 8.227872569747302e-16, 2.5866814053335357e-07, 4.112465168647139e-09, 0.0063282793288979115]] min fine joint 3.4588087432086995e-32 negative fine entries 0 half-clock activity per slice 2.3927387147367383e-06
   half-clock conditional chain eigenvalues [2.941248642044668e-10, 1.1319206353287511e-05, 1.3542252620794583e-05, 0.999965545100069, 0.9999824379097358, 1.0000000000000004] stationary entropy production exactly zero
   half-clock chain initial (np.int64(0), np.int64(0)) steps 1 population [9.857274756273583e-10, 3.2235696502572345e-05, 0.6065165065052885, 1.0062585147273474e-05, 0.3387648798406263, 0.054676314386707774] KL remaining 0.25023845646332565 last sigma 22.694141263315935 start KL 22.94437971977926
   half-clock chain initial (np.int64(0), np.int64(0)) steps 8 population [2.014725289429459e-10, 1.446389224394386e-05, 0.6065617108306789, 4.3405291841174625e-06, 0.3387496280964309, 0.05466985644999022] KL remaining 0.2501713408991079 last sigma 7.44732430868628e-06 start KL 22.94437971977926
   half-clock chain initial (np.int64(0), np.int64(0)) steps 64 population [2.0137534202455066e-10, 1.4463225006368115e-05, 0.606807048633608, 4.336804328505103e-06, 0.3385677622356946, 0.054606388899990706] KL remaining 0.2497546293273256 last sigma 7.435446949361053e-06 start KL 22.94437971977926
   half-clock chain initial (np.int64(0), np.int64(2)) steps 1 population [7.523251719831717e-11, 1.2430942153331063e-05, 0.9999875137124754, 3.7211242276141374e-13, 5.5269765860975373e-08, 9.407365724485556e-16] KL remaining 0.13394967568134156 last sigma 1.5810181443377402e-05 start KL 0.13396548586278503
   half-clock chain initial (np.int64(0), np.int64(2)) steps 8 population [7.523812435847005e-11, 1.2431213352105155e-05, 0.9999712164824082, 1.0168902500717295e-10, 1.635201680411815e-05, 1.1050950477491103e-10] KL remaining 0.13378658302444021 last sigma 2.1188822423595407e-05 start KL 0.13396548586278503
   half-clock chain initial (np.int64(0), np.int64(2)) steps 64 population [7.526855614438237e-11, 1.2432256499204244e-05, 0.9998409193475513, 9.119472216193552e-10, 0.00014663966733423887, 7.741409544555506e-09] KL remaining 0.1328017807487882 last sigma 1.5910210647949857e-05 start KL 0.13396548586278503
   transfer signed triangle witness (or None) (0, 1, 70)
  literal-vacuum-subtracted additive [7.175393834779729, 7.1753943606855, 7.1753944324320855, 7.175394886595924, 7.175394958343227, 7.17539503008844] sandwich transfer [7.17536940599075, 7.175371546141049, 7.175371896661755, 7.1753736864424456, 7.175374036960882, 7.175374387432992] ground h counts [np.float64(1.0452137371001647e-10), np.float64(1.5833479800885297e-05), np.float64(0.9999841664156772)] log derivative norm diff 1.26598477553727
   conditioned derivative finite-difference block 132 maxerr 2.263404574875949e-09
MEHLER/ORDERING TESTS PASSED; native transfer measure and physical Hamiltonian selection still open

```
