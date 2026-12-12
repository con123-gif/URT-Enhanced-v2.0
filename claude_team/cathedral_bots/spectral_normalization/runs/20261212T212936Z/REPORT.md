# N1/N2 — connected response on nondegenerate cells and exact Gaussian-transport estimator
12 December 2026, 212936Z. Conditional mathematical/numerical candidate for R1 and Independent Audit. No promotion of physical gates, measured inputs, fitted parameters, target insertion or RH changes.

## Provenance and boundary
Read both state ledgers, PROGRAMME and A–F registry (combined retrieval partly truncated), Dec9 allocation, R1 210959Z REPORT/OUTPUTS_AND_PICKUP, N1 202911Z REPORT/TENT_CHECK, N1 193342Z REPORT, 175331Z scripts, C1 201758Z and B1 211423Z REPORT. Materialized all nine specified Dec8/9 packages; inspected principal reports, NOV7 original geometry/source and excitation pages 1–2/replay README; not exhaustive replay. Pinned original NOV7: research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, verified local SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Execute only source prefix through Hbits, with Delta and eta assignments stripped. v61 periodic directions (three spatial positive axes and eight future sign-cube links) from original Newton_Cathedral_Full_v61.py blob 7d34dc24a88d2d809e2bab85c1a8073bf61ff94c, finite Wilson geometry. Here choose regular integer-coordinate periodic seam, not previous degenerate screw seam. Explicit inherited scalar model: q=1,2, edge weights 3/4 and 1/8, equal gains one, literal contact 1/4, linear -Re(y†h), no state-feedback/KMS term. These are conditional premises, not uniquely selected by native geometry. This is fixed flat-background matter measure on nondegenerate cells, not a global compact Gibbs integral, not normal-ordered quantum Hamiltonian and not C1's Q161 determinant. R1 normal-order dark-ray instability is a different operator; literal scalar portal below is nonnegative after history completion. B1 charge cover q=3Q_EM and fixed-transport centralizer do not select scalar unit charge physically.

## 1. New exact low-variance identity
K_v is actual five-solid vertex/curl stiffness plus bridge (not D²+Cbridge uncorrected). Resolve each eigenband by source-image SVD; 28 source-active ordinary columns, ranks 5,3,3,5,3,3,3,3 at masses 2, 2.3808533056,4,6,6.3020832621,7.4075630518,8.4373644255,9. All other 162 ordinary coordinates, including 47 nulls, and remaining 56 histories, including two nulls, retain their determinant factors. Only cancel identical factors in the ratio C(A)=Z_g(A)/Z_0(A). Thus C is regular at joint flat root even though absolute Z is not. Use actual unweighted geometry source h=(C Iico Eglobal^T z_vertex)^2 projected to native P3/P5 and U_h, history active masses18,16. Integrate history coordinates exactly: W(A,z)=h†h/4-h†G_h(A)h/2, G_h=(m_h+L_2(A))^-1. W>=7||h||²/32. C(A)=E_u exp(-W(A,R(A)u)), u independent standard complex Gaussians (each real and imaginary variance 1). All active and spectator Gaussian determinant factors cancel in this ratio, not in full response.

For each ordinary mass, A_0=m+L_1(0), choose R0 R0†=A_0^-1 (eigenbasis implementation). Given delta A=A(ε)-A_0 and C=R0† delta A R0, exact transport R(ε)=R0(I+C)^-1/2 has R R†=A(ε)^-1. It need not be the symmetric site-space root. Let B=R0† A' R0, D=R0† A'' R0. Matrix binomial power series near zero gives R'=-R0 B/2 and R''=R0(-D/2+3 B²/4), valid even for degeneracies, no commutation of derivatives assumed. History derivatives G'=-G A' G and G''=2G A' G A' G-G A'' G. h'=2 P(f f'), h''=2P((f')²+f f'') with f linear in z; componentwise products. Hence
 W' = Re(h†h')/2 - Re(h'†Gh) - h†G'h/2,
 W'' = Re(h'†h'+h†h'')/2 - Re(h''†Gh+h'†Gh'+2h'†G'h+h†G''h/2).
All expectations below over exact normalized e^-W flat interacting active measure, never spectral reweighting:
 P(v) = -d² log C(εv)/dε² = E W'' - Var W'.
Justification: finite positive mass gaps, W>=0 and smooth R/G with bounded derivatives locally, each derivative polynomial in u, Gaussian domination. Conjugation makes E W'=0 at flat for real probe. This estimator integrates conditional vertex/history fluctuations in a different order from the direct contact minus current covariance expression, substantially reducing cancellations. For a pure gradient A=B_inc^T chi choose R=diag(e^{i chi})R0 and rotate history by charge two: pointwise W unchanged, exact zero gradient derivative and no Monte Carlo Ward noise in this transport gauge. Original source relation is essential: h transforms with double phase. For an arbitrary real v project out any gradient before evaluating if desired (not applied in recorded direct gradient probes).

Direct formula independently used: J_e=q w_e Im(sum z_head* z_tail), contact d_e=q²w_e Re(sum z_head* z_tail). For sampled active ordinary field and conditional history mean mu=G_h h, joint J is ordinary plus mean-history J; include conditional Gaussian linear covariance mu† J_2(v) G_h J_2(v) mu and centered history quadratic covariance. The latter and spectator contributions cancel exactly against free model. Thus P=delta E D - delta E J² - E linear-history covariance. Mean J zero by conjugation, not fitted. Independent third estimator: symmetric-root transport finite differences -2 log E[(e^{W0-W(+eps)}+e^{W0-W(-eps)})/2]/eps², eps=.025. Different parametrization but identical ratio, expected O(eps²) error, not a certified enclosure.

## 2. Executed nondegenerate results
Periodic V32=(Nt4,Ns2^3), V48=(Nt6,Ns2^3), V108=(Nt4,Ns3^3). 352,528,1188 links respectively. Each square probe is an integer charge-one closed current (four edges), nonzero Fourier probes are real unit-norm divergence-free y/x etc spatial link sources, NOT integer compact Wilson insertions for arbitrary real source amplitude. Two temporal momenta at V108: pi/2 and pi; spatial 2pi/3. Every probe B_inc v=0 checked except deliberate gradient. V48 spatial length2 has an exact alias: opposite spatial link endpoints coincide; for the chosen plane waves v is identical on opposite edges, J cancels identically (since antisymmetric), so no paramagnetic covariance at these modes, not general screening. V108 removes alias. All 190 and 64 internal coordinates included in ratio via exact cancellation; numerical 28 rank remains to be independently certified.

Four block elliptical-slice updates per sweep of Gaussian whitened coordinates, 500 burn, take every second sweep; analytic transport and symmetric-root FD each fifth retained sample. 20 batch SE, not mixing or error certificates. Main final V48 12000 sweeps seed121258, V108 2400 seed121257. Alternative direct V108 4000 seed121256, V32 12000 seed121254, initial V32 1000 seed121251. First concurrent 40k jobs interrupted by actual per-command cap before arrays saved; logs retained privately. Raw samples privately saved. V48 radial E||u||²+4EW=2687.89862347±1.38266883 vs2688; W21.71837099±.04883684. V108 6043.66722761±6.30140235 vs6048; W45.31944958±.30113504. Alternative V108 radial 6050.05481287±5.49265112, W45.53429493±.17243145. No experiment.

Exact transport pointwise central-difference verification eps .01,.005,.0025; V108 first derivative residuals 5.19643111547563e-7,1.2991255261135537e-7,3.247724834204435e-8; second 5.8359657865159065e-6,1.4740860402318035e-6,3.622287673143987e-7. V48 first 8.831859301949851e-7,2.2079578745892725e-7,5.519811854814982e-8; second 1.2082132782274824e-6,2.9800803371879403e-7,7.773978563316297e-8. Pointwise exact gradient covariance check V108 L residual0,h3.835520288070694e-15,W0; V48 L0,h1.790180836524724e-15,W3.552713678800501e-15. Numerical verification of algebra.

Main transport outputs: columns E W', E W'', E(W')², P; P batch SE and symmetric-root FD P±SE:
```
V48
square       -.00234792 -.21527871 .00686476 -.22214347  .00669450  -.22196540044078025 .0063412304198600345
spatial_k1    0         -.07809421 0         -.07809421  .00047103  -.07809380952984155 .000471028925841917
temporal_k1   0         -.07792552 0         -.07792552  .00052776  -.07792066870171616 .0005216678601814717
temporal_k3   0         -.07809421 0         -.07809421  .00047103  -.07809380952984155 .000471028925841917
gradient     -.000949767 .003194549 .003276870 -.00008232056 .00017269 -.0000800308623578438 .00012891806308331413
V108
square       -.00089627 -.04761654 .00716759 -.05478413  .00642522  -.05443289334361337 .006188258892058009
spatial_k1   -.00055927 -.01548868 .00113662 -.01662530  .00049023  -.016587057151487547 .0004787201939278794
temporal_k1  -.00241309 -.01456765 .00143428 -.01600193  .00065565  -.015992183276767113 .0006405621843879599
temporal_k2   .00262045 -.01477991 .00133746 -.01611737  .00039546  -.016114996409147493 .00039481119835963694
gradient      .00058703 .00106942 .00127756 -.00020813 .00014972 -.000130194609420553 .00011442924947023735
```
Transport covariance lowers V108 curvature coefficient by ~8–13% relative to transported contact for these probes; does not imply universal sign in native physical gauge theory. Estimator contact vs covariance are transport-coordinate dependent; total P is invariant. Actual direct contact/current decomposition V108 final (square, spatial, temporal1, temporal2): delta D=(-.15411995,-.03581171,-.03581171,-.03581171); delta joint J²=(-.05922621,-.01893898,-.01192691,-.02342968); history linear=(.00240091,.00054000,.00054351,.00054320); P=(-.09729466,-.01741273,-.02442831,-.01292523), SE(.02297568,.00547561,.00687004,.00800522). Square estimates differ ~1.8 nominal SE (direct averages translated squares while transport uses representative), not a convergence proof. Alternative independent V108 chain P=(-.02674609,-.01059419,-.00743328,-.02045811), SE(.01547193,.00409975,.00457794,.00773730), FD=(-.05402529,-.01683150,-.01706776,-.01650661), SE(.00471423,.00057788,.00062254,.00051656). The direct square disagreement and chain-to-chain discrepancy flagged, not erased; transported/FD estimates agree much better. V48 direct square -.24249193±.00832573 and plane -.078128375±.00147581; V32 direct square -.239488349±.01001188 and plane -.081848001±.00225345, FD -.240696679±.00475374 and -.080732216±.00072618. None certifies finite-gauge-width correction.

## 3. N2 all positive-band normalization, two scales
Independent exact Gaussian matrix trace D=Tr(G A''), P=Tr(G A' G A'), times actual band multiplicities. Ordinary 47 nulls, history two nulls; 143+62 positive bands. At V108, free massive D,P,K for ordinary and history, representative probe:
```
ordinary:
square 7.206762295556212 5.804879911583575 1.4018823839726364
spatial_k1 1.801690573889037 1.2602332209738216 .5414573529152154
temporal_k1 1.801690573889035 1.2839105843919454 .5177799894970896
temporal_k2 1.8016905738890363 1.2807566553995082 .5209339184895281
gradient .543886190939299 .5438861909393 -9.992007221626409e-16
history:
square 2.647518755438212 2.490230069324425 .157288686113787
spatial_k1 .6618796888595386 .5798017602286211 .08207792863091756
temporal_k1 .6618796888595376 .5822251329726642 .07965455588687342
temporal_k2 .6618796888595385 .5819896829534978 .07989000590604067
gradient .19273722827207068 .19273722827207124 -5.551115123125783e-16
V48 ordinary square 14.854870953450245 5.759312338361632 9.095558615088613
V48 ordinary plane 3.713717738362539 0 3.713717738362539
V48 history square 5.208957300096246 2.4871501656584796 2.721807134437767
V48 history plane 1.302239325024055 0 1.302239325024055
```
V108 normalized plane positive-band interacting K at dimensionless k_t=pi/2: .5974345453839630-.01600193=.5814326154; k_t=pi: .6008239243955688-.01611737=.5847065544; statistical SE from portal only .00065565/.00039546; finite volume, no physical momentum calibration. This is a fixed-background massive determinant response, NOT full gauge coupling or RG beta. At joint flat root the 49 null factors det L1^-47 det L2^-2 are singular, cannot just delete them. Their integrated leading shape measure and toron contribution were calculated in preceding N1 screw-cell reports; must now integrate on SAME nondegenerate periodic geometry and match C1/B1. No independent physical clock, physical charge or weak/strong embedding and thresholds. Graph identity 15Tr L_dodeca^+=137, frozen polynomial137.035999178194985 and posted Pure137.035999768189996 remain distinct scoped quantities, not fit targets. No data used.

## 4. Reproduction, receipts and next
CODE.tar.xz.b64 commit 39b21712118350b9e1265059eb6d0387e71766e5, blob 91f6a6f01c5f898151ac60d9d3c27da976e95136; connector exact readback and local git hash-object agree. Decode base64, tar xJf, SHA256 37dae2d45e8221f392aa10e4375d69e32023bad994f5891f3b21869d184e5e95. Pin NOV7 as nov7.py above, Python NumPy/SciPy. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1:
```
python connected_v32.py nov7.py 4 2 1000 121251
python connected_v32.py nov7.py 4 2 12000 121254
python connected_fd.py nov7.py 4 3 4000 121256
python connected.py nov7.py 4 3 2400 121257
python connected.py nov7.py 6 2 12000 121258
python massive.py nov7.py 4 3 1 121257
python massive.py nov7.py 6 2 1 121258
```
Initial two 40000 sweep calls interrupted; no complete result claimed. All public source bytes authored in this run, private source not republished. Private unique checkpoint includes code, raw samples, complete logs, failed logs, proof and receipt. Pickup 21:29:36 UTC, last new numerical execution 21:38:23 (~527s wall proxy incl retrieval/coding); publication afterwards. Actual active seconds and constructive fraction unmetered; ten active minutes not certified, no idle padding.

Register N1-TRANSPORT-POLARIZATION owner N1 checker D2 (coordination C1/J1): independently reproduce derivative identity and nonalias V108, construct full translation-invariant transverse P on nondegenerate periodic geometry, use projected gradient-free transport and matrix-free sampling to integrate the singular compact gauge measure with all null factors and root patches. Compute leading shape coefficient and certified finite-width bounds using same lattice. Need C1 stable physical background and B1 unit charge, J1 selected clock/ordering. Closure: charge-one conserved transverse pole and residue with physical scale, controlled truncation and independent replay. N2-SCHEME N1/B1/D2: extend to larger volumes at independently normalized physical momentum and match weak/strong thresholds; no massive-only response identified with coupling. RH preserved; no physical breakthrough or manager validation.
