# C1 — integer-certified compact Wilson polynomial and global spatial-loop concentration

12 December 2026. Conditional Q161 factorized determinant only, candidate for V1/R1 review. No RH work, target coupling, measured input, Delta in evaluated action, fitted parameter, or schedule change. Inherited mass amplitude 1/256 and native v61 rational r,M are not physically selected. J1/R1 scalar screw trace and finite portal are distinct models.

## Source and continuity
Read original STATE, RESEARCH_STATE, PROGRAMME, A–F registry (combined retrieval truncated), Dec9 OPEN_PROBLEMS; R1 191251Z REPORT/CROSSWALK; C1 192253Z REPORT and replay. All seven Dec8 and two Dec9 private packages materialized, principal report openings and native Q161/Wilson source read; not exhaustive historical replay. Rebuilt all 888 Q125/Q161 masses before original k_KMS assignment; original imports print historical rails, not used in action. Exact mean mbar=4(16896+4608 sqrt(5))/(256²×888), cap .011. Native source hashes Q161 fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366; Q125 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943. Previous curved reference upper action -4809010.597463374736 and 481-coordinate Haar partition lower cost C=3379.621218438788 reproduced. Previous public replay at ../20261212T192253Z/REPLAY.tar.xz.b64, commit a1aa05dc7cc7d9d13aa5cd8a121c1696924aee6c, includes c1_bounds.py (SHA256 f010d4c2239a1a285795c823a5ecfbd1ef85f53592037542ae3a658519126f22). No private source bytes published.

## Integer-certified Wilson polynomial
For a=1/2,b=64, rho=(sqrt(b+mbar)-sqrt(a+mbar))/(sqrt(b+mbar)+sqrt(a+mbar)), c=2log((sqrt(b+mbar)+sqrt(a+mbar))/2), tail=2rho^(K+1)/((K+1)(1-rho)), define L=-rho(2Y-(a+b)I)/(b-a), S0=I,S1=L, S_n=2LS_(n-1)-rho²S_(n-2). Prior polynomial majorant: Tr log(Y+mbar) <= N(c+tail)-2sum Tr(S_n)/n. On 0<=Y<=b, with T=(a+b)/(b-a), rho*(T+sqrt(T²-1))<1 because mbar>0. Spectral theorem and cos/sinh formulas give ||S_n||<=1 and impulse response ||rho^k U_k(L/rho)||<=k+1. No spectral gap needed. Jensen over all masses gives Gamma >= -444 sum_j c_j Tr P_K(Y_j), c=(18,18,6), q=j/3. For each all-link |delta A|<=1/1024, ||delta X|| <= (3(1+r)+2)/1024 <7/1024=e; Y=(1+e)X²+(e+e²)I dominates Xnew². Rational bound 6+6r-M implies Y<64. Log monotonicity justifies Y; gauge saturation preserves action.

Fixed-point S=2^40: construct X from interval exact phases k*pi/12 and Gaussian-integer gamma matrices; certify each component error <=1/S. Hermitian exact; max row sum gives ex=2*max_nonzero_row/S. For base B=2^20 limbs, ab/S=ah bh+(ah bl+al bh)/B+al bl/B²; split cross into quotient/remainder and round final numerator. Every int64 dot intermediate bounded by 2*N*maxlimb(A)*maxlimb(B)<2^62, carries checked, scalar products use Python integers. Matrix rounding Frobenius norm <=E=2N/S. X² error ey=(16+ex)ex+E, plus region scalar rounding; L error el<=ey+67/S+2E. Under ||computed S||<=2, local residual eps<=4el+3E+2/S. Impulse yields error e_n<=n*el+n(n-1)eps/2, assert at K<1, closes induction. Trace radius <=2N sum e_n/n. All scalar transcendental constants enclosed with mpmath iv 35 digits. Matrix arithmetic exact integer, no eigensystem rounding assumed. Interval scalar library remains independent replay dependency.

Executed all 528 links, all three charges, K16. Trace radius .000320490449667475, X error 7.09405867382884e-11, Y error 2.254779474247308e-9, L error 3.014207550227703e-9. All independent float recurrences fall inside intervals. Entire all-link cubes, including gauge orbits, have compact probability bounded by exp(-2805625), exp(-1163374), exp(-80152) at zero, seeded random, and perturbed-curved centers respectively. Exact interval outputs below. Initial K32 rebuilt native masses and completed curved center; sandbox command cap interrupted subsequent samples. K16 completed all three full-link regions. Near-minimum truncation error remains, no global minimization.

## Global full quotient restriction, no region grid
For Ns=2,Nt=6, 72 disjoint spatial parallel edge pairs have gauge invariant theta=(A_xy+A_yx)/3. X_xy=g5[(gamma-r)e^(ij A_xy/3)+(-gamma-r)e^(-ij A_yx/3)]/2 gives X_xy X_xy†=[(1+r²)/2-(1-r²)cos(j theta)/2]I. Temporal forward/back neighbors distinct, contribute I/8 per site. Therefore Tr(X_j²)/N=B-(2h/V)sum cos(j theta), B=(3r+1-M)^2+1/8+3(1+r²)/2, h=(1-r²)/2. Jensen over spatial spectrum and masses gives Gamma >= -444 N sum c_j log(mbar+Tr X_j²/N). Log tangent at curved means B,B+3h,B. Set v2=18/(B+3h+mbar), v3=6/(B+mbar), v1=3v3. With x=cos theta, cos3theta=4x³-3x, cos2theta=2x²-1, linear x cancels. Thus Gamma>=G0+coef P, P=sum x²(2v2+4v3x), G0=-444N[24log(B+mbar)+18log(B+3h+mbar)], coef=444N*2h/V. v2=3.7862989088888565,v3=1.7423819853250595, 2v2-4v3>0 certified. P>=76 implies Gamma-Gamma_ref-C>=1512.37781590617, full compact probability <=exp(-1512). All 72 theta independently uniform under product Haar because pair links disjoint; gauge quotient pushforward unchanged. Chernoff bound Haar(P<76) <=exp(s76)(E exp(-s p))^72. Interval quadrature over 4096 equal angular intervals at s=1/2 certifies log volume <=-17.01836. Thus conditional compact Gibbs mass concentrates in normalized Haar volume <=exp(-17). Both curved and flat reference P=0; temporal loops unrestricted. Matrix trace verified four full backgrounds to 9e-16. Initial threshold 38 failed (factor-of-two mental estimate); reran at 76. No physical coupling selected.

## Exact numerical outputs
All interval endpoints below are copied from actual output (not statistical error bars).
```
K32 curved:
native masses 888 zeros numerical 196 mean interval [0.001869531665170963797426891998120125496333, 0.001869531665170963797426891998120125499272]
curved 1 trace [228.3238516611268118479523653583633868637, 228.3258160998334522345569836119487795052]
curved 2 trace [297.8015591083112691421757189385043003368, 297.8035235470179095287803371920896962524]
curved 3 trace [228.3238516611268118479523653583633868637, 228.3258160998334522345569836119487795052]
curved action bound [-4813085.656547592399965451672208107058206, -4813049.023694590970036048751015246611534]
direct central action -4809012.525532333
K16 region:
zero 1,2,3 trace [107.2497808548662917129538325971654361893, 107.2504218357656266630179269244991882026]
zero action bound [-2000005.866393357406011958301288060864736, -1999993.913381546607863163070271941051495]
zero margin 2805625.10985157854204786701245958133335
random 1 trace [190.7815656102304028013563385727844055529, 190.782206591129737751420432900118158818]
random 2 trace [200.4331501750679920565679215307251323138, 200.4337911559673270066320158580588851938]
random 3 trace [193.5648834241330695403188725219724280381, 193.5655244050324044903829668493061811106]
random action bound [-3642256.811009806067108735394161902604883, -3642244.857997995268959940163145782769554]
random margin 1163374.165235129880951089919585739594781
perturbed 1 trace [231.1052656046662819388066704781438911905, 231.1059065855656168888707648054776444557]
perturbed 2 trace [287.4570469317633761727635369042844203641, 287.45768791266271112282763123161817517]
perturbed 3 trace [218.1367788852862346803978514904012310025, 218.1374198661855696304619458177349842676]
perturbed action bound [-4725478.333753359154965044204786915795192, -4725466.380741548356816248973770795937775]
perturbed margin 80152.64249157679309478110896072640506394
Pair restriction:
G0 [-4922035.526701289687573657108772276309572, -4922035.526701289687573657108772276271707]
coef [1551.538529898156759197825486190863999241, 1551.538529898156759197825486190864002323]
threshold for exp(-100) [75.08969207745109437007457536432223595852, 75.0896920774510943700745753643226185445]
P>=76 exponent [1512.377815906174185202941925871551347596, 1512.377815906174185202941925872144580241]
s=1/2 integral [0.4644437644127132339662921198099908325722, 0.465732458381497230000493287505926692725] log Haar upper -17.01836320288727397502411662758834950442
s=1 integral [0.3284397425816830549110669208316063342455, 0.32996374755306200948921024173247724806] log Haar upper -3.831619024833767495584924847023379909949
s=2 integral [0.2000843956341390116281695327858231227445, 0.2015489460526294805731583903501390010325] log Haar upper 36.67594265769636272198423443837660468874
curved P 2.044273978327673e-30 trace error 8.881784197001252e-16 tangent -4922035.526701289 Jensen -4809013.121434437
flat P 2.044273978327673e-30 trace error 8.881784197001252e-16 tangent -4922035.526701289 Jensen -4805219.012323141
random P 322.65784329227256 trace error 4.440892098500626e-16 tangent -4421419.450859487 Jensen -3477182.853023486
zero P 1047.0330546536125 trace error 0.0 tangent -3297523.400329247 Jensen -1856825.3439889727
```

## Reproduce
Extract c1_bounds.py from preceding replay, then run with Python NumPy/SciPy/mpmath:
```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u fixedpoint.py ROOT
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u region.py zero random perturbed
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u pair_bound.py
```
ROOT is original charged_native source tree. Three executed scripts independently read back and blob-hash matched local files. fixedpoint.py 175d68cc0d67c0ca62ba6c70022af8bd2090d895, region.py 2bbb47523be2629409ed262763002473fef97a1f, pair_bound.py 89aa909cdc29212fcdeae5ce0b8422c508cfc0d5. Private unique checkpoint includes original logs (including incomplete K32 and failed threshold), hashes and proof notes. Last executed calculation at 20:24:30, ~392s wall including retrieval and coding; publication later. Actual active time/constructive share not independently metered; ten active minutes not certified. No idle padding.

## Manager register
C1-WILSON-MAJORANT owner C1, checker V1: independently certify integer recurrence, scalar intervals, and all-link region bound; adapt to branch subdivision on retained P<76 and improve near-minimum degree/tail. C1-PATCH-COMPACT C1/N1, V1: cover remaining flat torons and nonuniform basins; use analytic AP temporal product for uniform flat torons and spatial interval cover. Required closure remains connected transverse conserved Wilson correlator and increasing volume, full compact measure, source and clock independently selected by B1/J1. Neither Gaussian residue nor scalar sector comparison identified with compact determinant. No manager-validated physical breakthrough.