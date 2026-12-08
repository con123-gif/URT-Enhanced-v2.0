# Latest sibling publication reconciliation
Recovered the actual commit paths for all eight earlier 404s. No sibling files altered. All fifteen lanes now have substantive published evidence, including entropy dynamics e07872953ca217e5aebcf5ae7c39fbb00eea00e0. The following exact branch readbacks supplement REPORT.md:
- exact_certification/runs/2026-12-08T170852Z/REPORT.md blob 290ad14e37922c91f72089251fab7e1c86b02c42 (embedded scripts and results)
- physical_observables/runs/20261208T165302Z/certificate.py blob 9b756571d5706d1e71fa3a9523d0e31fa03187c4
- independent_audit/runs/20261208T164956Z/certificate.py blob a4655dd4678b104219b449eba1d8728d58467e76 (embedded results)
- hidden_selector/runs/20261208T164203Z/ballistic.py blob 43c3dd45d91cc26709f376eee3bbecf1ccf9ca6f
- spectral_normalization/runs/20261208T163417Z/certificate.py blob a4b16079f205de29622be74b3457c5565fb26f7f (embedded report/results)
- continuum_metric/runs/20261208T162846Z/certificate.py blob 13409b2b9d3b5a4a1eb6d1b04d258c4aa31a7957 (embedded results)
- gauge_pole/runs/20261208T162240Z/certificate.py blob 827278fde3702b00f8b06db941dcbd299099ec5b
- source_interactions/runs/20261208T162006Z/checkpoint.py blob b78cbc27f5876a762b9fb29ae44364cd5b9b8a6a (embedded full bundle)
- urt_control_law/runs/20261208T161946Z/RESEARCH.md blob b1939a14978fe6adbd6231462c59f1ba7e9f487f (embedded script/results).
Three latest commit paths contained code but not captured stdout; recover selected exact output excerpts from the corresponding private ZIPs below. No independent reproduction of these excerpts in this manager run. They remain conditional; the full originals stay private.

## physical_observables 165302Z — output.txt
```
ground 60
norms (array([0.        , 1.61783299, 6.4       , 9.26216701]), array([ 24, 120, 180, 120]))
ground distinct 30 5 15
min corrected 60 -11.049913732777359 -11.049913732777357 [-11.04991373 -10.87654954 -10.          -9.17780864  -8.57777778]
min corrected 60 -11.998061880925507 -11.998061880925507 [-11.99806188 -11.23606798 -10.          -9.57680872  -9.52592593]
projective h3 line = Y class PASS
clock 0.0 lambda_min 18.000000000000004 spectral_gap 0.09102613657772807 ground_energy -265.1979295866566 local_cost_gap 0.17336419723318386 defect_min_nonzero 0.010832753867248357
clock 2.399963229728653 lambda_min 18.01022872513786 spectral_gap 0.030230392817141905 ground_energy -265.1955063769765 local_cost_gap 0.17328875326577808 defect_min_nonzero 0.010782270332299504
neutral alignment single defect 1.9019317911469034 zero defect histories 4
rank-one eigenvalues [0.0791734 0.7768266 1.352    ] mass-slot ratios [0.31924756 0.75800784] max relational offdiagonal 1.0000000000000009 same-domain mixing [[1.00000000e+00 4.68961711e-33 3.04835668e-32]
 [4.68961711e-33 1.00000000e+00 1.78097573e-34]
 [3.04835668e-32 1.78097573e-34 1.00000000e+00]]
Wilson 24 0.0 E2min 0.6255870202427679 graded generation gaps [0.8395001  1.18423546 1.40626705]
Wilson 24 0.3333333333333333 E2min 0.02087851103662288 graded generation gaps [0.31630983 0.89314339 1.17169898]
Wilson 24 0.6666666666666666 E2min 0.04370583602851986 graded generation gaps [0.35054134 0.90583246 1.18139995]
Wilson 24 1.0 E2min 0.020878511036622895 graded generation gaps [0.31630983 0.89314339 1.17169898]
PASS
```

## hidden_selector 164203Z — results.txt
```
active masses [2.         2.38085331 4.         6.         6.30208326 7.40756305
 8.43736443 9.        ] degeneracies [5 3 3 8 3 3 3 3] k 18 decay widths [np.float64(0.007544745622543369), np.float64(0.0005987911779443971)] neutral pair sigma*v 1.613731761047607e-09 pool sizes [131, 80, 1]
sigma 10.0 max quadrature relative error 0.011564516483661115
mix [1. 0. 0.] yields [1.11187573e-07 5.01585287e-09] odds 0.0451116317760524
mix [0. 1. 0.] yields [1.77502626e-10 2.25611023e-09] odds 12.71029214236744
mix [0. 0. 1.] yields [2.21084338e-11 2.13418499e-09] odds 96.53261759161177
sigma 100.0 max quadrature relative error 6.094418953390022e-05
mix [1. 0. 0.] yields [2.88846266e-09 1.90979270e-10] odds 0.06611796399226808
mix [0. 1. 0.] yields [1.22368522e-11 1.58557758e-10] odds 12.957397449327294
sigma 1000.0 max quadrature relative error 2.381109481737981e-13
mix [1. 0. 0.] yields [3.52820950e-11 2.57983173e-12] odds 0.07312014023114846
mix [0. 1. 0.] yields [3.31068758e-13 4.63230504e-12] odds 13.991972745169347
genealogy sigma 10.0 fixed odds and slope [(0.04622612525761755, np.float64(0.024769908842667627))] starts converge [np.float64(0.04622612525761755), np.float64(0.04622612525761755), np.float64(0.04622612525761755), np.float64(0.04622612525761755), np.float64(0.04622612525761755)] refined yields [1.11187559e-07 5.01584564e-09] [1.76522961e-10 2.22925657e-09]
upper total yield coefficient 1.1620340454298905e-07
genealogy sigma 100.0 fixed odds and slope [(0.07072403441905915, np.float64(0.06751058282992932))] starts converge [np.float64(0.07072403441905915), np.float64(0.07072403441905915), np.float64(0.07072403441905915), np.float64(0.07072403441905915), np.float64(0.07072403441905915)] refined yields [2.88846266e-09 1.90979270e-10] [1.22368384e-11 1.58557682e-10]
upper total yield coefficient 3.079441928572262e-09
genealogy sigma 1000.0 fixed odds and slope [(0.08587746448017963, np.float64(0.149102370360998))] starts converge [np.float64(0.08587746448017963), np.float64(0.08587746448017963), np.float64(0.08587746448017963), np.float64(0.08587746448017963), np.float64(0.08587746448017963)] refined yields [3.52820950e-11 2.57983173e-12] [3.31068758e-13 4.63230504e-12]
upper total yield coefficient 3.7861926744115393e-11
GENEALOGY PASS; repeated localization/rest reset not derived, no finite nonzero number attractor
MONOTONICITY PASS (numerical coefficient signs)
```

## gauge_pole 162240Z — results.txt
```
Q125 original 444-sector charged spectra 444 444
Q125 original chiral 888 -> 43 squared eigenvalue classes 8.500145032286355e-17
mass moment 108799.20496127623
search 0.005 -86324.62511753094 6.31054922715472e-05 [-4.40000e-04  1.07000e-03 -0.00000e+00  1.07000e-03 -0.00000e+00
 -2.64688e+00  1.07000e-03]
search 0.005 -86849.34549341426 2.068028745978721e-13 [0. 0. 0. 0. 0. 0. 0.]
refined 0.005 -86834.07672440671 grad 2.031395387290291e-13 flat -86834.07672440671 minflux 22.61725475987964 x/pi [0. 0. 0. 0. 0. 0. 0.]
refined 0.005 -86305.62736783529 grad 2.299733620799827e-05 flat -86834.07672440671 minflux 14.06137081294978 x/pi [-4.80517080e-04  1.17819378e-03 -1.43067852e-10  1.17819378e-03
 -1.43067287e-10 -2.63927923e+00  1.17821408e-03]
dense 0.005 -86305.19337918295 -86833.76536616744
probe 0.005 8 1.5707963267948966 min 81.44224614841814 ward 4.476589529396591e-16 k²C 0.0020582330489540396 inverse 6105.416789777619
probe 0.005 12 1.0471975511965976 min 51.53426480079019 ward 5.717142055352181e-16 k²C 0.0018191027237394186 inverse 6908.004946816445
probe 0.005 12 0.3 min 7.352042448800142 ward 0.002672443343207772 k²C 0.0015098256964657943 inverse 8323.060498820878
```
This is a partial output capture; the final 0.15 probe is not present in the private results file and is not claimed executed. Remaining historical backfill not exhaustively verified.

Manager publication readback: REPORT.md b503f126b16fdbf89e464039f6f08302f27ad0e3; all four companion files exactly match local Git blobs stated in report. Latest manager code/results commit 2272ce597a1467ab52823fbdffb77abd767cdb78. No physical closure or user-facing notification.
