# C1 — Nonflat compact vacua, full transverse census, and all-harmonic Haar bound
12 December 2026. Candidate for manager and Exact Certification, not promotion of Gates C/D. RH untouched; schedules unchanged; no measured inputs or target coupling. Inherited diagnostic mass amplitude e/256 and v61 r,M remain unselected physical normalizations. No Delta in executed determinant.

## Provenance and reproduction
Read original STATE, relevant docs/RESEARCH_STATE, PROGRAMME, A–F registry and allocation (combined retrieval truncated); previous C1 112401Z report blob 082c8bef2b8b2f3219c96eb69d63a777827fe454, manager 121450Z blob 6edd9779000800756143cba9113fa66b1ef1d36a, B1 121227Z blob 4a032deabceab5c150c8af85c7fc7d0baefb46f5 and J1/S1 latest reports. Materialized all seven Dec8 and two Dec9 packages; read Dec8 report openings, especially native charge/exchange and native Q161 source, Dec9 replay README; not exhaustive archival replay or new lab analysis. Rebuilt original Q101/Q124/Q125 mass operators from their source files with exact native current checks, 888 masses including 196 zero, raw squared moment 108799.20496127613 (exact 67584+18432 sqrt5). r=.355508034923519,M=.790940592107124. Source paths in load.py and original source SHA256:
v61 e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75
Q101 cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831
Q124 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
Q125 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943
Q161 fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366.
Decode REPLAY.tgz.b64; original code archive SHA256 4cd00c94e6509edf1b4cba8f69e6a5cefc708ce80c7263d0ef926f0b831ee3b7. Code commit 4d8549841abacfe98e5fda17c3c7407712aeab08; text readback matched submitted base64, blob 66fbaa0add8c5b333dd93403d9bcd39734e2e2d6. Run tar xzf replay.tgz, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python load.py ROOT (ROOT contains original research_archive), then python uniform.py 3 4 5 > uniform.log, python spectrum.py, python refine.py 4, python actual528.py, python continuation.py, python direct.py, python bound.py. Refine 5 exceeded tool runtime after first completed n5 candidate; full private outputs preserved. Random seeds are numerical search seeds, not model parameters.

## 1. Nonlinear curvature search
Actual 11 links per site, D spatial axes and eight temporal corner directions. For uniform A, p on AP temporal grid, u_j=p.D_j+q A_j, t=sum_temporal exp(iu_j)/8, s=1-M+r sum_spatial(1-cos u_i)-Re t, z=s²+sum sin² u_i+Im(t)². Full compact uniform action S=-2 sum_{p,m,q} c_q log(z+m²), c=(6,18,18) for q=(1,2/3,1/3). No curvature expansion. Analytic derivatives dz/dA_i=2q sin u_i (r s+cos u_i); dz/dA_j=2q(s Im t_j+Im t Re t_j). Gradient finite difference relative errors <3e-9; full 888 vs compressed action density mismatch <3e-11. Independently calculate Fourier Hessian by Clifford trace as previous C1; k=0 vs gradient FD relative 7.960860777635711e-11. Reality pairs k and -k; all 10V+1 quotient eigenvalues counted. No restriction to seven curvature directions in optimization, and full nonuniform fluctuations retained in transverse census. Nontrivial minimal-charge triangular holonomy exp(i(A_j-A_3-D_j,spatial.A_spatial)/3) excludes gauge equivalence to flat.

Actual 6x2x2x2, 528 links, 47 gauge redundancies, 481 quotient eigenvalues. 16 starts, full uniform relaxation and Newton refinement. Table columns trial, total action difference to specified flat toron D(-pi/4,3pi/4,3pi/4,3pi/4), smallest quotient eigenvalue, negative count, static charge-one coefficient (k=(3,1,1,0) grid indices; not physical pole):
0 0 -0.032268834937116964 1 NA
1 10648.092750009382 .04838710626474207 0 .002008926791542555
2 6180.82045819005 .004108029232264346 0 .001948245635065628
3 -3718.5205777846277 .0732842433659599 0 .0019514525491958947
4 20583.39000942232 .32551057838206293 0 .0019763667618377147
5 -2.0616742987185717 .03215115652457712 0 .001933245441884399
6 65768.2440457663 .08317507470946298 0 .0016285406157663896
7 79008.05519072386 .16090925675534062 0 .002025528797561616
8 18610.54787351028 .17405018153219132 0 .001952792428837049
9 12263.448082070332 .19544236326588005 0 .001962509399329017
10 -1706.8882540692575 .15211230508080575 0 .0019672673129160242
11 25774.168775805272 .06997404134149354 0 .002025574986807063
12 -3718.5205777846277 .07328424336709463 0 .0019514525491958964
13 80975.20981342765 .22249008515824897 0 .0019854831158658643
14 14309.077120696194 .11762609849661132 0 .0019785719294421163
15 -1043.5942853428423 .00013228843249556726 0 .00203275441591466
Trial 3 is to numerical precision A=(3pi/4)(1,1,1,-1,-2,-2,-1,-2,-1,-1,-2); gradient density 6.584320086087105e-13, max curvature departure sqrt2, Ward residual 1.662137763634919e-16. Charge-one static spatial eigenvalues .0006719524045753028,.0008629281989552811; electric-spatial offdiag norm 5.214202014637604e-08. Trial12 may be symmetry related; no distinct orbit count claimed. Trial15 gradient 2.28e-8, not equally refined. These are local numerical candidates, not interval proof, not global vacuum or proof lower than all prior torons.

At matched Nt=2n, n=3,4, 12 curved candidates all stable under every transverse mode; each higher action than previous flat toron. Full Newton outputs: n trial deltaS min eigenvalue axis static charge coefficient:
3 4 74805.71790575719 .20095785253808437 .0018809090957529928
3 5 144160.83661830696 .12428340376272015 .002114574092327248
3 7 69968.21604594227 .18984245308385106 .0019322545731048479
3 8 142764.61488091713 .6156543548130672 .002221320694621859
3 9 228947.31382384515 .15166164781497565 .0024500509929311753
3 11 180441.26383327745 .9533961756203673 .002916235958537023
4 4 737576.4189538732 .1885029133794102 .0022436047597044935
4 7 584913.2051547095 .019316883438234643 .0019444878796778052
4 8 391705.02811769396 .03680575922392057 .00192178924207442
4 9 623053.1249992922 .005319930839044287 .002064277940457631
4 10 484798.7791676447 .01250757230175051 .001999336083057912
4 11 630435.7477210388 .04825322767505977 .0021175651599794278
n5 trial4 after Newton has one negative uniform eigenvalue -.003601642399122333, deltaS 1542308.2510941823, full 12501 quotient modes. No positive declaration for remaining n5 candidates (timeout). The static source is conserved by complementary two-step temporal path exactly at 2k0=sum ki; quotient inverse with both spatial transverse probes, multiply by sum_i 4sin²(ki/2). No analytic continuation or normalized physical pole. 
Continue original 528 curved angle pattern, adding only harmonic shift with changing n, then unconstrained relaxation: n2 deltaS=-2559.484035648871 min 6.709461121344361 all-link stable; n3 deltaS=129768.32675936166 min -31.460518352156512 seven negative; n4 deltaS=515194.68734712154 min .045676296484131296 all-link stable; n5 relaxes to flat; n6–8 remains saddle with negative k0 minima -130.42527134900698,-154.12402048149698,-169.4296084786425. Thus the small-cell nonflat candidate is not a robust unique continuum branch.

## 2. Actual nonuniform determinant and Ward contact
Independent 192x192 Hermitian matrix H_q(A), all 528 arbitrary link variables, v61 hoppings, AP temporal sign. S=-1/2 sum c Tr log(H_q²+m²) equals uniform expression within 1.862645149230957e-09 at trial3. Under A->A+lambda_x-lambda_y, H_q transforms by diagonal Uq=exp(iq lambda). At random nonuniform perturbation of curved vacuum similarity residuals (4.475753386326724e-15,4.51761440173991e-15,3.4203801919840113e-15), action difference -9.313225746154785e-10. For gauge direction, H'=iq[L,H], H''=-q²[L,[L,H]], K=H²+m². Ward1 = -c/2 Tr K^-1 K'; Ward2 = -c/2 Tr K^-1 K'' +c/2 Tr K^-1 K' K^-1 K'. Since K transforms by similarity, first and second vanish exactly, and mixed gauge-transverse derivatives vanish where smooth. Executed separate contacts and relaxation:
q1 first -1.2934470075083554e-12, contact -144451.39608716377, relax 144451.39608716386, sum 8.731149137020111e-11.
q2/3 first -2.0679657114183726e-12, contact -46386.67081814239, relax 46386.67081814254, sum 1.5279510989785194e-10.
q1/3 first -7.857316586113275e-13, contact -38875.37684509797, relax 38875.37684509798, sum 7.275957614183426e-12.
Direct real Fourier finite difference versus full Hessian predicted 375829.66281960474: h=.001 gives 375829.57930862904; h=.0005 gives 375829.63705062866. Both orders for determinant, not complete joined physical matter action. Do not identify J1 rotor inertia with this determinant.

## 3. Exact all-four harmonic flat-toron Haar result
For flat A=D a, z(p)=B²+sum sin² p_i+|t|²-2 B Re(e^{ip0} t), B=1-M+2r sum u_i, u_i=sin²(p_i/2), |t|²=prod(1-u_i). Previous bound z>=1/16 using middle interval [1/16,15/16] and endpoint cases; z<16 by (1/4+6*3/8+1)²+3<16. These inequalities are exact for inherited r,M ranges, executed rationally. For any m²>=0, map z+m² in [a,b]=[1/16+m²,16+m²] to x in [-1,1]. The log Chebyshev expansion log(z+m²)=constant+2 sum_{j>=1} (-1)^(j+1) rho^j T_j(x)/j, rho=(sqrt b-sqrt a)/(sqrt b+sqrt a)<=15/17, follows factoring a cosine polynomial. z has trigonometric degree <=2 per coordinate, so T_j has support <=2j. Shifted AP/periodic grid average is shift-independent for 2j<n; hence for J=ceil(n/2) any two flat harmonic torons differ in total action by at most
 E_n=8*(2n^4)*42*888*(15/17)^J/[J(1-15/17)] ->0.
Factor 8 includes difference of two averages and -2 prefactor. Entire conditional harmonic torus (four compact angles, periods 6pi/L_mu) Haar density approaches uniform in L-infinity relative to Haar; any patch of Haar mass p lies between p exp(-E_n) and min(1,p exp(E_n)). Every nontrivial character tends to zero. This extends previous common-temporal conditional result to all four flat toron coordinates, not the full nonuniform compact field. Exact rational bound float display: n32 44870250903.525314;64 48453581936.20867;128 7062698719.334317;256 18757298.029620435;512 16.537866756591995;768 6.151379038846416e-06;1024 1.606970561784464e-12. Coarse asymptotic bound not useful at simulated small volumes. No inference that uniform flat configurations themselves have positive Haar weight in full field measure.

## 4. Register
C1-CURVED owner C1, checker V1: independently reproduce trial3, direct 192-matrix derivative and all-mode spectrum, compare prior 528 candidates and enumerate gauge/rotation equivalences. Next: solve actual nonuniform compact minima and compute connected Wilson expectation with controlled region weights. Closure criterion stable vacuum phase at increasing matched volumes, rather than finite-cell basin. C1-HARMONIC owner C1/N1, checker V1: replay Chebyshev proof; extend to fluctuating curvature or derive a global spectral gap/patch-weight bound; evaluate dynamical transverse connected response only after native common source/clock established. B1 84/90 enlarged carrier and J1 zero-coordinate constraints remain separate conditional constructions; no equating masses, physical charge or clocks. No experimental comparison before identification; no manager-validated breakthrough. Executed substantive work from 12:24:17 to last calculation 12:32:30, about 8m13 wall including retrieval/coding, active seconds unmetered and 600s active not verified; packaging/publication extended wall; no idle padding. Initial unsupported streaming calls and three-component k typo corrected, n5 census timeout retained. Full logs and spectra in private checkpoint. No physical gate promotion.