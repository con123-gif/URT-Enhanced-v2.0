# Recorded execution output — 20261212T173609Z

Actual captured stdout/stderr divided by process and polling boundary. Every final executable completed exit 0. Chain files used internally are reproduced by exact seeded commands in REPLAY.md; these are numerical Monte Carlo diagnostics, not interval-certified results. A preliminary optional numba import was unavailable; C++ executed instead.

## build17

```text
shape N,tau,M,k,t,beta eigenvalues 10 1.0 97 0.75 0.125 [0.013259106722368094, 1.0343646522044248] radius exponent 2 max row count 8
shape N,tau,M,k,t,beta eigenvalues 24 1.0 237 0.75 0.125 [0.012528003214296332, 1.0343646522044232] radius exponent 142 max row count 8

```

## build17b

```text
shape N,tau,M,k,t,beta eigenvalues 10 1.5 97 0.8888888888888888 0.05555555555555555 [0.006560991861689617, 1.006491331655948] radius exponent 2 max row count 8
shape N,tau,M,k,t,beta eigenvalues 24 1.5 237 0.8888888888888888 0.05555555555555555 [0.006515920053188131, 1.00649133165595] radius exponent 142 max row count 8

```

## build17c

```text
shape N,tau,M,k,t,beta eigenvalues 12 1.0 117 0.75 0.125 [0.01317124077566238, 1.0343646522044239] radius exponent 22 max row count 8

```

## diag17

```text
entropy_shape_173609_N10 means [4.99897583e-05 4.94267420e-05 4.88474646e-05] blockSE [1.55683239e-06 1.90347644e-06 1.66506826e-06] pooled 4.9421321651654455e-05 9.89915930643276e-07 Rhat 0.9996209779030409
entropy_shape_173609_N10_tau15 means [1.97030020e-05 2.04969505e-05 2.09705134e-05] blockSE [8.12717286e-07 8.63459351e-07 7.58419405e-07] pooled 2.039015532953965e-05 4.6919214639919645e-07 Rhat 0.9995728217366898
entropy_shape_173609_N24 means [0.02007277 0.02014785 0.0200829  0.02023134] blockSE [1.05521964e-04 1.32053645e-04 9.89657044e-05 9.86633058e-05] pooled 0.020133715758633618 5.4830254304021365e-05 Rhat 0.99974447551032
entropy_shape_173609_N24_tau15 means [0.01192539 0.01203321 0.01204596 0.0120911 ] blockSE [6.72051142e-05 8.80598025e-05 8.02959312e-05 8.73670837e-05] pooled 0.012023916481903705 4.0582862810019176e-05 Rhat 0.9998628180005179

```

## metric17a

```text
incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3
active source/spectator/null dimensions 31 112 62 47 2
shape diagnostics entropy_shape_173609_N10 F2/d2 chains [4.998975830002775e-05, 4.942674204841764e-05, 4.884746460651798e-05] block80 SE [1.5568323865546217e-06, 1.9034764414064202e-06, 1.6650682583178032e-06] split Rhat 0.9996209779030409 ESS block [1697.0911991080598, 1153.0676045286946, 1358.1624152091545] pooled mean 4.9421321651654455e-05 SE 9.89915930643276e-07
shape diagnostics entropy_shape_173609_N10 beta chains [0.0017458070505555507, 0.0017128866054131318, 0.001734898313109316] block80 SE [4.965737561162055e-05, 5.119122944612876e-05, 5.5852564598509445e-05] split Rhat 0.999385880221072 ESS block [1796.111468700793, 1621.2033718209425, 1413.6927462442359] pooled mean 0.0017311973230259995 SE 3.019548512438102e-05
radial virial exact target 3 chains [2.9975842801111297, 2.9429461842465185, 2.9773334850276547] block SE [0.041822836700314524, 0.039424923354132495, 0.054592401443809495]
shape metric fractions k,t 0.2934717994293564 0.7065282005706436 shape only derivatives -13.793174573179751 -33.206825426820245 full free logZ coefficient derivatives k,t -14.918174573179751 -948.4517386825028 active temporal determinant -473.3699132556825 flux metric derivatives k,t -3.933394655807367e-05 3.9333946558073667e-05 sum -6.776263578034403e-21
metric logk finite difference 0.01 log coefficient -14.918154783986692 flux -3.933620082199581e-05 residuals 1.9789193059338572e-05 -2.2542639221365688e-09
metric logk finite difference 0.002 log coefficient -14.918173781952389 flux -3.9334036724856066e-05 residuals 7.912273627397326e-07 -9.016678239280856e-11
shape diagnostics entropy_shape_173609_N24 F2/d2 chains [0.020072769297342686, 0.020147848470852558, 0.0200829034295128, 0.020231341836826428] block80 SE [0.00010552196436665958, 0.00013205364472851995, 9.896570436434625e-05, 9.86633057548881e-05] split Rhat 0.99974447551032 ESS block [2490.437243027259, 1612.2374209349464, 2707.2656160323954, 2921.8329408899963] pooled mean 0.020133715758633618 SE 5.4830254304021365e-05
shape diagnostics entropy_shape_173609_N24 beta chains [1.0935092423925208, 1.0986769101831935, 1.0912170868511868, 1.1029487903861983] block80 SE [0.003892846174384757, 0.004785502630821817, 0.003634513351095034, 0.0041481528568083305] split Rhat 1.0000788236782618 ESS block [2561.6482614173633, 1762.005623738757, 2797.4480046185663, 2404.8646680733505] pooled mean 1.0965880074532748 SE 0.002068697449328921
radial virial exact target 143 chains [142.98706562755305, 143.40548077415707, 142.6486165239952, 143.24041738378654] block SE [0.3135191914816385, 0.2870817765805519, 0.2663188941305375, 0.3439251566715997]
shape metric fractions k,t 0.5121121922155192 0.4878878077844808 shape only derivatives -24.069273034129402 -22.930726965870598 full free logZ coefficient derivatives k,t -25.194273034129402 -2286.906619051005 active temporal determinant -1136.100892085134 flux metric derivatives k,t -0.009172922631985844 0.009172922631985844 sum 0.0
metric logk finite difference 0.01 log coefficient -25.194237837497635 flux -0.009172920031045792 residuals 3.519663176732024e-05 2.600940051875056e-09
metric logk finite difference 0.002 log coefficient -25.19427162628573 flux -0.009172922527889149 residuals 1.4078436727515964e-06 1.0409669480571093e-10
shape diagnostics entropy_shape_173609_N10_tau15 F2/d2 chains [1.9703002003645873e-05, 2.0496950549964605e-05, 2.097051343500847e-05] block80 SE [8.127172862361867e-07, 8.634593508326503e-07, 7.584194052743584e-07] split Rhat 0.9995728217366898 ESS block [1047.221390645826, 1101.913225342035, 1374.0148749641155] pooled mean 2.039015532953965e-05 SE 4.6919214639919645e-07
shape diagnostics entropy_shape_173609_N10_tau15 beta chains [0.0008046731943754397, 0.0008204180222039787, 0.0008527862227576601] block80 SE [2.9295743799902024e-05, 3.0071336423799616e-05, 2.8662748100470648e-05] split Rhat 0.9997583094371649 ESS block [1117.3919607725175, 1105.6522575009253, 1293.2656706463747] pooled mean 0.0008259591464456928 SE 1.6944612410812236e-05
radial virial exact target 3 chains [2.9353721828559705, 2.9564829166938877, 3.020593729188662] block SE [0.053793137495713364, 0.051368193449051046, 0.03687743175955076]
shape metric fractions k,t 0.29112950848061 0.70887049151939 shape only derivatives -13.68308689858867 -33.31691310141133 full free logZ coefficient derivatives k,t -15.016420231922003 -745.6881056828504 active temporal determinant -270.7045259147723 flux metric derivatives k,t -2.2453101797038128e-05 2.245310179703812e-05 sum -6.776263578034403e-21
metric logk finite difference 0.01 log coefficient -15.016417913278968 flux -2.245379079712153e-05 residuals 2.3186430357924337e-06 -6.89000083400307e-10
metric logk finite difference 0.002 log coefficient -15.016420139235116 flux -2.245312935308305e-05 residuals 9.268688749841658e-08 -2.7556044922825203e-11
shape diagnostics entropy_shape_173609_N24_tau15 F2/d2 chains [0.011925392826673317, 0.012033209473028572, 0.012045962998767083, 0.012091100629145849] block80 SE [6.720511420256855e-05, 8.805980248742568e-05, 8.029593116765385e-05, 8.736708367871789e-05] split Rhat 0.9998628180005179 ESS block [2778.5660854698917, 1485.3976884158624, 1922.947970324119, 1709.5091729993799] pooled mean 0.012023916481903705 SE 4.0582862810019176e-05
shape diagnostics entropy_shape_173609_N24_tau15 beta chains [0.6298171134126154, 0.6328500702027365, 0.6334184453990692, 0.632055608985322] block80 SE [0.00264793844045273, 0.0030747574447236013, 0.002619612877909568, 0.0030836837592117684] split Rhat 0.9996175673314859 ESS block [2455.732333280701, 1743.7255027713438, 2522.5251505175243, 1856.2316604221255] pooled mean 0.6320353094999357 SE 0.0014325935502883947
radial virial exact target 143 chains [143.04751193451273, 143.08351597128603, 143.3403844770789, 142.54800653493004] block SE [0.3807312950773554, 0.360645359506161, 0.34951257954783027, 0.2857357249861994]
shape metric fractions k,t 0.6068970384777896 0.3931029615222104 shape only derivatives -28.524160808456113 -18.47583919154389 full free logZ coefficient derivatives k,t -29.857494141789445 -1795.8337281984905 active temporal determinant -649.6912223402799 flux metric derivatives k,t -0.007289929806191171 0.007289929806191171 sum 0.0
metric logk finite difference 0.01 log coefficient -29.85746232735364 flux -0.0072898557507417895 residuals 3.181443580402288e-05 7.405544938127867e-08
metric logk finite difference 0.002 log coefficient -29.857492869183904 flux -0.007289926844144135 residuals 1.2726055409473247e-06 2.962047035599824e-09
metric response and radial virial replay complete

```

## global17a

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102
incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3
active source/spectator/null dimensions 31 112 62 47 2
global mixed toron proposal N,seed,n 10 7221 2048 ESS 1349.9977312785159 log normalization relative soft 0.013964982887339605 logweight min/max -3476.987841632963 0.43078246998652503 outside .05 count 666 outside observed normalized mass 5.647305003002541e-278 max outside individual log weight -630.7488934425548 corner coverage 16 largest nearest-image fraction correction 0.9450872860599215
  component counts/masses [(np.int64(1350), np.float64(0.9999999999999999)), (np.int64(580), np.float64(4.343979453402793e-22)), (np.int64(118), np.float64(0.0))] A var, C1/C0,C2/C0,Ys 0.5319904590837123 0.002590058630505385 7.431490102814841e-06 [0.40201512610201645, 0.4472135954980059]
global mixed toron proposal N,seed,n 10 7222 2048 ESS 1331.9999367329601 log normalization relative soft 0.0005711750276304883 logweight min/max -3486.404312144884 0.430782437536422 outside .05 count 683 outside observed normalized mass 1.8553074524173636e-288 max outside individual log weight -654.901266244233 corner coverage 16 largest nearest-image fraction correction 0.9450908828705977
  component counts/masses [(np.int64(1332), np.float64(1.0)), (np.int64(608), np.float64(1.8900382386183492e-22)), (np.int64(108), np.float64(0.0))] A var, C1/C0,C2/C0,Ys 0.5319904590841006 0.002590058630520796 7.4314901029034545e-06 [0.4020151261020587, 0.4472135954980599]
global mixed toron proposal N,seed,n 24 7221 2048 ESS 1349.9977299705897 log normalization relative soft 0.01392279654943862 logweight min/max -6412.92337870402 0.43076226339554324 outside .05 count 683 outside observed normalized mass 1.420260550827006e-123 max outside individual log weight -275.2285843142793 corner coverage 16 largest nearest-image fraction correction 0.9552411957646137
  component counts/masses [(np.int64(1350), np.float64(0.9999999999999999)), (np.int64(580), np.float64(4.344410445585404e-22)), (np.int64(118), np.float64(0.0))] A var, C1/C0,C2/C0,Ys 0.531988481637568 0.0025899792927009026 7.427591973777329e-06 [0.40201512541352924, 0.44721359463695737]
global mixed toron proposal N,seed,n 24 7222 2048 ESS 1331.9999365197204 log normalization relative soft 0.0005285048228111378 logweight min/max -6382.833993588028 0.4307615168380323 outside .05 count 702 outside observed normalized mass 2.841303828091714e-147 max outside individual log weight -329.9812524475125 corner coverage 16 largest nearest-image fraction correction 0.9551962088972592
  component counts/masses [(np.int64(1332), np.float64(0.9999999999999999)), (np.int64(608), np.float64(1.8899667697421484e-22)), (np.int64(108), np.float64(0.0))] A var, C1/C0,C2/C0,Ys 0.5319884815916229 0.002589979292112284 7.4275919703794734e-06 [0.40201512540513096, 0.44721359462649757]
global finite-d mixture check completed

```

## renyi17a

```text
incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3
active source/spectator/null dimensions 31 112 62 47 2
paired free log-radius corrections N,seed,n 12 4701 512 [-2.67320872974122e-07, -1.0692824080899843e-06, -4.277127266573467e-06, -1.7108486311918862e-05] correction/d² [-3.3978632473841555, -3.3978598033711185, -3.397857923930596, -3.3978534047680484]
paired free log-radius corrections N,seed,n 24 4702 512 [-1.0532140607918895e-05, -4.212852660632358e-05, -0.00016851359308527752, -0.0006740462169026369] correction/d² [-133.8719759881757, -133.87186214591796, -133.87145433564368, -133.86983461406933]
Renyi2 S(2d)-S(d) joint chart, interval marker 0 delta -67.23524652185176 leading exact -67.23527651431469 correction 2.9992462928172955e-05 slope -96.99995673002246
Renyi2 S(2d)-S(d) joint chart, interval marker 1 delta -67.23515654493794 leading exact -67.23527651431469 correction 0.00011996937676198697 slope -96.99982692077509
Renyi2 S(2d)-S(d) joint chart, interval marker 2 delta -67.23479664440896 leading exact -67.23527651431469 correction 0.00047986990572666864 slope -96.99930769406673
paired free log-radius corrections N,seed,n 12 4702 512 [-2.846622382189142e-07, -1.1386478002694464e-06, -4.5545886913946345e-06, -1.8218329813146792e-05] correction/d² [-3.6182859437833566, -3.6182822811454214, -3.6182802873897413, -3.6182753316792464]
paired free log-radius corrections N,seed,n 24 4703 512 [-1.0574567131977423e-05, -4.229823435491683e-05, -0.00016919244724030398, -0.0006767620026617956] correction/d² [-134.41125122399572, -134.41114263244128, -134.41075322157508, -134.4092068133474]
Renyi2 S(2d)-S(d) joint chart, interval marker 0 delta -67.2352464986186 leading exact -67.23527651431469 correction 3.0015696098838344e-05 slope -96.99995669650409
Renyi2 S(2d)-S(d) joint chart, interval marker 1 delta -67.23515645198358 leading exact -67.23527651431469 correction 0.00012006233110313679 slope -96.99982678667031
Renyi2 S(2d)-S(d) joint chart, interval marker 2 delta -67.23479627224151 leading exact -67.23527651431469 correction 0.0004802420731779873 slope -96.9993071571426
flat active HMC N,g2,seed 12 0.0 8423 accept 0.9958333333333333 W mean,blockSE 27.73591289548149 0.6036760574205227 samples 225 W half 28.253768440233273 27.222640143161147
flat active HMC N,g2,seed 12 0.125 8423 accept 0.9958333333333333 W mean,blockSE 22.953929888095242 0.4302404095428275 samples 225 W half 23.332410606126963 22.578798556948755
flat active HMC N,g2,seed 12 0.25 8423 accept 0.995 W mean,blockSE 19.879163865056626 0.32854019501096376 samples 225 W half 20.177176453391144 19.583788556264885
flat active HMC N,g2,seed 12 0.375 8423 accept 0.9941666666666666 W mean,blockSE 17.660204130724164 0.2636884795749815 samples 225 W half 17.917670093714154 17.405016627583645
flat active HMC N,g2,seed 12 0.5 8423 accept 0.9941666666666666 W mean,blockSE 15.98147068836903 0.21567916752058622 samples 225 W half 16.19479221104252 15.770036966781143
flat active HMC N,g2,seed 12 0.625 8423 accept 0.9941666666666666 W mean,blockSE 14.646743232102947 0.18079887356606775 samples 225 W half 14.825640804522164 14.469428824041419
flat active HMC N,g2,seed 12 0.75 8423 accept 0.9941666666666666 W mean,blockSE 13.553441852608914 0.1550410960130542 samples 225 W half 13.704880085017138 13.403343781549438
flat active HMC N,g2,seed 12 0.875 8423 accept 0.995 W mean,blockSE 12.627569255570183 0.13556755798011025 samples 225 W half 12.746809830070301 12.509383907393076

```

## renyi17b

```text
flat active HMC N,g2,seed 12 1.0 8423 accept 0.995 W mean,blockSE 11.847036826039677 0.12134798252870706 samples 225 W half 11.948756904239705 11.746216925522836
interaction log ratio N,seed 12 8411 fine -17.081870356648352 coarse -17.106359497410114 MC SE independent markers 0.10192938433117854 per slab -1.4234891963873626
flat active HMC N,g2,seed 24 0.0 8435 accept 0.9933333333333333 W mean,blockSE 55.4045678273741 0.5866166122742965 samples 225 W half 55.07308759221113 55.73311460912856
flat active HMC N,g2,seed 24 0.125 8435 accept 0.9933333333333333 W mean,blockSE 45.95084870883697 0.4508631052843217 samples 225 W half 45.643342696847824 46.25563342868462
flat active HMC N,g2,seed 24 0.25 8435 accept 0.9933333333333333 W mean,blockSE 39.859321355598915 0.3764382086413541 samples 225 W half 39.58829956069053 40.12794472754352
flat active HMC N,g2,seed 24 0.375 8435 accept 0.9933333333333333 W mean,blockSE 35.4937189536111 0.32833719425602237 samples 225 W half 35.25461665547012 35.73070530221101
flat active HMC N,g2,seed 24 0.5 8435 accept 0.9925 W mean,blockSE 32.1640854888337 0.2940434228831213 samples 225 W half 31.950490206033216 32.375790547892585
flat active HMC N,g2,seed 24 0.625 8435 accept 0.9925 W mean,blockSE 29.515639309088716 0.2686964478983983 samples 225 W half 29.32085493497879 29.708699927675546
flat active HMC N,g2,seed 24 0.75 8435 accept 0.9925 W mean,blockSE 27.345819892268757 0.24875161180148736 samples 225 W half 27.165720461868982 27.524325522399504
flat active HMC N,g2,seed 24 0.875 8435 accept 0.9925 W mean,blockSE 25.527224533785844 0.232606674907714 samples 225 W half 25.35871899467374 25.694238873436777
flat active HMC N,g2,seed 24 1.0 8435 accept 0.9908333333333333 W mean,blockSE 23.977745213311273 0.2197430940238466 samples 225 W half 23.816279902169843 24.13778162789393
interaction log ratio N,seed 24 8411 fine -34.336270522307444 coarse -34.37758741748529 MC SE independent markers 0.12184040505539749 per slab -1.4306779384294768
interaction Renyi2 shift leading small radius 8411 0.1725298090107401 rough MC SE 0.23749417227501762 coarse shift 0.16486842266505874
flat active HMC N,g2,seed 12 0.0 8424 accept 0.9975 W mean,blockSE 27.491055526291426 0.45992859422407595 samples 225 W half 28.39795362048678 26.592183078947357
flat active HMC N,g2,seed 12 0.125 8424 accept 0.9975 W mean,blockSE 22.76552525239396 0.3231534339985569 samples 225 W half 23.341650648547606 22.19449831107353
flat active HMC N,g2,seed 12 0.25 8424 accept 0.9983333333333333 W mean,blockSE 19.725967661070133 0.2587717623079045 samples 225 W half 20.145657490309308 19.309991901116256
flat active HMC N,g2,seed 12 0.375 8424 accept 0.9966666666666667 W mean,blockSE 17.538077696220828 0.2058524555244055 samples 225 W half 17.839905360289443 17.23892107342716
flat active HMC N,g2,seed 12 0.5 8424 accept 0.995 W mean,blockSE 15.882685758316693 0.17267542939270636 samples 225 W half 16.128875646358804 15.638674541850172

```

## renyi17c

```text
flat active HMC N,g2,seed 12 0.625 8424 accept 0.995 W mean,blockSE 14.58057783275962 0.15046741131528935 samples 225 W half 14.775273988398391 14.387604651949507
flat active HMC N,g2,seed 12 0.75 8424 accept 0.995 W mean,blockSE 13.514194979185543 0.1334651096010821 samples 225 W half 13.670363404238083 13.359408575593646
flat active HMC N,g2,seed 12 0.875 8424 accept 0.995 W mean,blockSE 12.620331309710867 0.12014542191732765 samples 225 W half 12.746892704885552 12.494889926882863
flat active HMC N,g2,seed 12 1.0 8424 accept 0.9958333333333333 W mean,blockSE 11.862081642943966 0.1111897430516674 samples 225 W half 11.970269616202017 11.754851085378464
interaction log ratio N,seed 12 8412 fine -16.98403676378005 coarse -17.006596603907624 MC SE independent markers 0.07932361156098983 per slab -1.4153363969816708
flat active HMC N,g2,seed 24 0.0 8436 accept 0.9958333333333333 W mean,blockSE 56.52710934928717 1.1555426464793987 samples 225 W half 56.03658567547877 57.01329210562824
flat active HMC N,g2,seed 24 0.125 8436 accept 0.9958333333333333 W mean,blockSE 46.75104209398798 0.8511507008939204 samples 225 W half 46.44924281383046 47.05017058405561
flat active HMC N,g2,seed 24 0.25 8436 accept 0.9958333333333333 W mean,blockSE 40.51856271865419 0.6779893669629123 samples 225 W half 40.350182739734755 40.685452609264594
flat active HMC N,g2,seed 24 0.375 8436 accept 0.9966666666666667 W mean,blockSE 36.06608163014874 0.5619853099234806 samples 225 W half 35.98969481728641 36.14179245351671
flat active HMC N,g2,seed 24 0.5 8436 accept 0.9966666666666667 W mean,blockSE 32.67623156612557 0.4803137875073291 samples 225 W half 32.66815421728142 32.684237434006505
flat active HMC N,g2,seed 24 0.625 8436 accept 0.9975 W mean,blockSE 29.983109276841905 0.42013576892214366 samples 225 W half 30.026575297055587 29.940027911674363
flat active HMC N,g2,seed 24 0.75 8436 accept 0.9975 W mean,blockSE 27.776207538633525 0.3737736851520054 samples 225 W half 27.857752976753147 27.695383741559215
flat active HMC N,g2,seed 24 0.875 8436 accept 0.9975 W mean,blockSE 25.925155190576504 0.3369288089990008 samples 225 W half 26.03420768974083 25.81706775777647
flat active HMC N,g2,seed 24 1.0 8436 accept 0.9975 W mean,blockSE 24.344408927356376 0.3069775640657441 samples 225 W half 24.47308070791328 24.216875835122988
interaction log ratio N,seed 24 8412 fine -34.904794778737106 coarse -34.95025520317046 MC SE independent markers 0.2126018800794522 per slab -1.454366449114046
interaction Renyi2 shift leading small radius 8412 0.9367212511770049 rough MC SE 0.26527061808205027 coarse shift 0.937061995355208
Renyi radius and literal interaction comparison complete

```

## w17a

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102
incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3
active source/spectator/null dimensions 31 112 62 47 2
free exact W mean used in logZ derivative 10 23.437348458539738 per slab 2.343734845853974 direct quartic 26.111119276192515 virtual response 2.6737708176527746 Gram independent residual 1.7763568394002505e-15
free exact W mean used in logZ derivative 12 28.124721660419784 per slab 2.343726805034982 direct quartic 31.33323504660943 virtual response 3.208513386189651 Gram independent residual 5.329070518200751e-15
free exact W mean used in logZ derivative 24 56.249429375318044 per slab 2.343726223971585 direct quartic 62.66645446983783 virtual response 6.417025094519797 Gram independent residual 3.552713678800501e-15
free exact W mean used in logZ derivative 48 112.49885875063303 per slab 2.3437262239715215 direct quartic 125.33290893967225 virtual response 12.834050189039225 Gram independent residual 3.552713678800501e-15
full free W derivative check complete

```

## jobs17 {"N":10,"seed":6101,"init":0}

```text
seed 6101 sweep 1000 beta 0.00635368 slice trials/move 8.96286 maxerr 4.41591e-14
seed 6101 sweep 2000 beta 0.000196188 slice trials/move 8.98901 maxerr 4.41591e-14

```

## jobs17 {"N":10,"seed":6102,"init":1}

```text
seed 6102 sweep 1000 beta 0.00274086 slice trials/move 8.88829 maxerr 2.95185e-14
seed 6102 sweep 2000 beta 0.000624539 slice trials/move 8.89811 maxerr 3.42747e-14

```

## jobs17 {"N":10,"seed":6103,"init":2}

```text
seed 6103 sweep 1000 beta 0.00409371 slice trials/move 8.96497 maxerr 3.52773e-14

```

## jobs17 {"N":24,"seed":6241,"init":0}

```text
seed 6241 sweep 1000 beta 1.46272 slice trials/move 3.00822 maxerr 1.7697e-13

```

## jobs17 {"N":24,"seed":6242,"init":1}

```text
seed 6242 sweep 1000 beta 1.13135 slice trials/move 3.02556 maxerr 9.54514e-14

```

## jobs17 {"N":24,"seed":6243,"init":2}

```text
seed 6243 sweep 1000 beta 1.19701 slice trials/move 3.01278 maxerr 1.59529e-13

```

## jobs17 {"N":24,"seed":6244,"init":0}

```text
seed 6244 sweep 1000 beta 0.895779 slice trials/move 3.02348 maxerr 1.29952e-13

```

## runs17a {"N":10,"seed":6101,"init":0}

```text
seed 6101 sweep 3000 beta 0.000146007 slice trials/move 8.96238 maxerr 4.41591e-14
seed 6101 sweep 4000 beta 0.00249847 slice trials/move 8.94121 maxerr 4.41591e-14
seed 6101 sweep 5000 beta 5.60163e-05 slice trials/move 8.93869 maxerr 4.41591e-14
seed 6101 sweep 6000 beta 0.000689694 slice trials/move 8.93413 maxerr 4.41591e-14
seed 6101 sweep 7000 beta 0.00132828 slice trials/move 8.9371 maxerr 4.41591e-14
seed 6101 sweep 8000 beta 0.000695378 slice trials/move 8.932 maxerr 4.5304e-14
COMPLETE seed 6101 n 97 sweeps 8000 coordinate moves 904000 trials/move 8.932 radial trials 31466 max recompute 4.5304e-14

```

## runs17a {"N":10,"seed":6102,"init":1}

```text
seed 6102 sweep 3000 beta 0.00170511 slice trials/move 8.89453 maxerr 3.42747e-14
seed 6102 sweep 4000 beta 0.005333 slice trials/move 8.89333 maxerr 3.42747e-14
seed 6102 sweep 5000 beta 0.000951861 slice trials/move 8.8939 maxerr 3.83825e-14
seed 6102 sweep 6000 beta 0.00213052 slice trials/move 8.90406 maxerr 3.83825e-14
seed 6102 sweep 7000 beta 0.00154675 slice trials/move 8.90858 maxerr 3.83825e-14
seed 6102 sweep 8000 beta 0.00154582 slice trials/move 8.91603 maxerr 3.83825e-14
COMPLETE seed 6102 n 97 sweeps 8000 coordinate moves 904000 trials/move 8.91603 radial trials 31527 max recompute 3.83825e-14

```

## runs17a {"N":10,"seed":6103,"init":2}

```text
seed 6103 sweep 2000 beta 0.00213149 slice trials/move 8.96895 maxerr 3.52773e-14
seed 6103 sweep 3000 beta 0.00201772 slice trials/move 8.93885 maxerr 4.11615e-14
seed 6103 sweep 4000 beta 0.000198174 slice trials/move 8.94184 maxerr 5.11605e-14
seed 6103 sweep 5000 beta 0.000109598 slice trials/move 8.9279 maxerr 5.11605e-14
seed 6103 sweep 6000 beta 0.00240551 slice trials/move 8.93312 maxerr 5.11605e-14
seed 6103 sweep 7000 beta 0.00170775 slice trials/move 8.92283 maxerr 5.11605e-14
seed 6103 sweep 8000 beta 0.000186577 slice trials/move 8.91677 maxerr 5.11605e-14
COMPLETE seed 6103 n 97 sweeps 8000 coordinate moves 904000 trials/move 8.91677 radial trials 31353 max recompute 5.11605e-14

```

## runs17a {"N":24,"seed":6241,"init":0}

```text
seed 6241 sweep 2000 beta 0.918459 slice trials/move 3.0085 maxerr 1.7697e-13
seed 6241 sweep 3000 beta 1.14432 slice trials/move 3.00568 maxerr 1.7697e-13
seed 6241 sweep 4000 beta 1.03636 slice trials/move 3.008 maxerr 1.7697e-13
seed 6241 sweep 5000 beta 1.39094 slice trials/move 3.00991 maxerr 1.7697e-13
seed 6241 sweep 6000 beta 0.92081 slice trials/move 3.00888 maxerr 1.7697e-13
seed 6241 sweep 7000 beta 1.21923 slice trials/move 3.00739 maxerr 1.7697e-13
seed 6241 sweep 8000 beta 1.00722 slice trials/move 3.00631 maxerr 2.18089e-13
seed 6241 sweep 9000 beta 0.795615 slice trials/move 3.00674 maxerr 2.18089e-13
seed 6241 sweep 10000 beta 1.17374 slice trials/move 3.00724 maxerr 2.18089e-13
seed 6241 sweep 11000 beta 1.42476 slice trials/move 3.00796 maxerr 2.18089e-13
seed 6241 sweep 12000 beta 0.937153 slice trials/move 3.0093 maxerr 2.18089e-13
seed 6241 sweep 13000 beta 0.877976 slice trials/move 3.00991 maxerr 2.18089e-13
seed 6241 sweep 14000 beta 0.902962 slice trials/move 3.01003 maxerr 2.18089e-13
seed 6241 sweep 15000 beta 1.3586 slice trials/move 3.0108 maxerr 2.18089e-13
seed 6241 sweep 16000 beta 1.20401 slice trials/move 3.01015 maxerr 2.18089e-13
COMPLETE seed 6241 n 237 sweeps 16000 coordinate moves 4048000 trials/move 3.01015 radial trials 59749 max recompute 2.18089e-13

```

## runs17a {"N":24,"seed":6242,"init":1}

```text
seed 6242 sweep 2000 beta 0.956427 slice trials/move 3.02001 maxerr 1.61759e-13
seed 6242 sweep 3000 beta 0.760426 slice trials/move 3.01659 maxerr 1.61759e-13
seed 6242 sweep 4000 beta 1.17659 slice trials/move 3.0112 maxerr 1.61759e-13
seed 6242 sweep 5000 beta 1.35034 slice trials/move 3.01287 maxerr 1.61759e-13
seed 6242 sweep 6000 beta 1.23315 slice trials/move 3.01461 maxerr 1.61759e-13
seed 6242 sweep 7000 beta 0.694205 slice trials/move 3.01476 maxerr 1.61759e-13
seed 6242 sweep 8000 beta 1.19642 slice trials/move 3.0131 maxerr 1.61759e-13
seed 6242 sweep 9000 beta 1.52831 slice trials/move 3.01308 maxerr 1.61759e-13
seed 6242 sweep 10000 beta 0.898207 slice trials/move 3.01425 maxerr 1.61759e-13
seed 6242 sweep 11000 beta 1.03248 slice trials/move 3.01392 maxerr 1.61759e-13
seed 6242 sweep 12000 beta 0.973036 slice trials/move 3.01313 maxerr 1.61759e-13
seed 6242 sweep 13000 beta 0.953724 slice trials/move 3.01277 maxerr 1.61759e-13
seed 6242 sweep 14000 beta 0.778542 slice trials/move 3.01333 maxerr 1.61759e-13
seed 6242 sweep 15000 beta 1.64397 slice trials/move 3.01383 maxerr 1.61759e-13
seed 6242 sweep 16000 beta 1.0001 slice trials/move 3.01367 maxerr 1.86656e-13
COMPLETE seed 6242 n 237 sweeps 16000 coordinate moves 4048000 trials/move 3.01367 radial trials 59853 max recompute 1.86656e-13

```

## runs17a {"N":24,"seed":6243,"init":2}

```text
seed 6243 sweep 2000 beta 1.32668 slice trials/move 3.00744 maxerr 1.59529e-13
seed 6243 sweep 3000 beta 1.1861 slice trials/move 3.00914 maxerr 1.59529e-13
seed 6243 sweep 4000 beta 1.18683 slice trials/move 3.00897 maxerr 1.59529e-13
seed 6243 sweep 5000 beta 0.735044 slice trials/move 3.01067 maxerr 1.59529e-13
seed 6243 sweep 6000 beta 1.38948 slice trials/move 3.01118 maxerr 1.64146e-13
seed 6243 sweep 7000 beta 1.26357 slice trials/move 3.01191 maxerr 1.64146e-13
seed 6243 sweep 8000 beta 0.709147 slice trials/move 3.01018 maxerr 1.64146e-13
seed 6243 sweep 9000 beta 1.41508 slice trials/move 3.01033 maxerr 1.64146e-13
seed 6243 sweep 10000 beta 1.53433 slice trials/move 3.01088 maxerr 1.69753e-13
seed 6243 sweep 11000 beta 1.01895 slice trials/move 3.01187 maxerr 2.07723e-13
seed 6243 sweep 12000 beta 1.17858 slice trials/move 3.01159 maxerr 2.07723e-13
seed 6243 sweep 13000 beta 0.946861 slice trials/move 3.0112 maxerr 2.07723e-13
seed 6243 sweep 14000 beta 0.835015 slice trials/move 3.01212 maxerr 2.07723e-13
seed 6243 sweep 15000 beta 1.21994 slice trials/move 3.01203 maxerr 2.07723e-13
seed 6243 sweep 16000 beta 1.32749 slice trials/move 3.0115 maxerr 2.07723e-13
COMPLETE seed 6243 n 237 sweeps 16000 coordinate moves 4048000 trials/move 3.0115 radial trials 59540 max recompute 2.07723e-13

```

## runs17a {"N":24,"seed":6244,"init":0}

```text
seed 6244 sweep 2000 beta 0.954758 slice trials/move 3.01993 maxerr 2.18896e-13
seed 6244 sweep 3000 beta 1.05424 slice trials/move 3.0157 maxerr 2.18896e-13
seed 6244 sweep 4000 beta 1.08729 slice trials/move 3.01541 maxerr 2.18896e-13
seed 6244 sweep 5000 beta 1.23046 slice trials/move 3.01567 maxerr 2.18896e-13
seed 6244 sweep 6000 beta 1.61582 slice trials/move 3.01703 maxerr 2.18896e-13
seed 6244 sweep 7000 beta 0.727555 slice trials/move 3.01635 maxerr 2.18896e-13
seed 6244 sweep 8000 beta 1.42396 slice trials/move 3.01641 maxerr 2.18896e-13
seed 6244 sweep 9000 beta 1.29318 slice trials/move 3.01532 maxerr 2.18896e-13
seed 6244 sweep 10000 beta 0.869176 slice trials/move 3.01571 maxerr 2.18896e-13
seed 6244 sweep 11000 beta 1.21307 slice trials/move 3.01572 maxerr 2.18896e-13
seed 6244 sweep 12000 beta 1.27266 slice trials/move 3.0154 maxerr 2.18896e-13
seed 6244 sweep 13000 beta 1.64361 slice trials/move 3.01458 maxerr 2.18896e-13
seed 6244 sweep 14000 beta 0.976597 slice trials/move 3.01434 maxerr 2.18896e-13
seed 6244 sweep 15000 beta 0.795664 slice trials/move 3.01328 maxerr 2.18896e-13
seed 6244 sweep 16000 beta 0.784835 slice trials/move 3.01313 maxerr 2.18896e-13
COMPLETE seed 6244 n 237 sweeps 16000 coordinate moves 4048000 trials/move 3.01313 radial trials 59759 max recompute 2.18896e-13

```

## jobs17b {"N":10,"seed":7101,"init":0}

```text
seed 7101 sweep 1000 beta 0.000512358 slice trials/move 9.05855 maxerr 4.40446e-14

```

## jobs17b {"N":10,"seed":7102,"init":1}

```text
seed 7102 sweep 1000 beta 0.00311695 slice trials/move 9.04021 maxerr 5.29715e-14

```

## jobs17b {"N":10,"seed":7103,"init":2}

```text
seed 7103 sweep 1000 beta 0.00137364 slice trials/move 9.01236 maxerr 5.60801e-14

```

## jobs17b {"N":24,"seed":7241,"init":0}

```text
seed 7241 sweep 1000 beta 0.693042 slice trials/move 3.10138 maxerr 3.35731e-13

```

## jobs17b {"N":24,"seed":7242,"init":1}

```text
seed 7242 sweep 1000 beta 0.572002 slice trials/move 3.0903 maxerr 2.38448e-13

```

## jobs17b {"N":24,"seed":7243,"init":2}

```text
seed 7243 sweep 1000 beta 0.59113 slice trials/move 3.09065 maxerr 2.70783e-13

```

## jobs17b {"N":24,"seed":7244,"init":0}

```text
seed 7244 sweep 1000 beta 0.533656 slice trials/move 3.10228 maxerr 2.35423e-13

```

## runs17b {"N":10,"seed":7101,"init":0}

```text
seed 7101 sweep 2000 beta 5.66653e-05 slice trials/move 9.09719 maxerr 4.40446e-14
seed 7101 sweep 3000 beta 0.000397534 slice trials/move 9.11566 maxerr 4.40446e-14
seed 7101 sweep 4000 beta 0.000306515 slice trials/move 9.11462 maxerr 4.40446e-14
seed 7101 sweep 5000 beta 0.000863237 slice trials/move 9.11787 maxerr 4.40446e-14
seed 7101 sweep 6000 beta 0.000203212 slice trials/move 9.10935 maxerr 4.40446e-14
seed 7101 sweep 7000 beta 0.00445753 slice trials/move 9.11216 maxerr 4.40446e-14
seed 7101 sweep 8000 beta 0.000231823 slice trials/move 9.11028 maxerr 4.40446e-14
COMPLETE seed 7101 n 97 sweeps 8000 coordinate moves 904000 trials/move 9.11028 radial trials 31397 max recompute 4.40446e-14

```

## runs17b {"N":10,"seed":7102,"init":1}

```text
seed 7102 sweep 2000 beta 0.000568143 slice trials/move 9.10958 maxerr 5.29715e-14
seed 7102 sweep 3000 beta 0.000583692 slice trials/move 9.11754 maxerr 5.29715e-14
seed 7102 sweep 4000 beta 0.000170506 slice trials/move 9.11602 maxerr 5.29715e-14
seed 7102 sweep 5000 beta 5.89465e-05 slice trials/move 9.10838 maxerr 5.29715e-14
seed 7102 sweep 6000 beta 0.00085428 slice trials/move 9.09523 maxerr 5.29715e-14
seed 7102 sweep 7000 beta 0.00186298 slice trials/move 9.1066 maxerr 5.29715e-14
seed 7102 sweep 8000 beta 9.26328e-06 slice trials/move 9.11618 maxerr 5.29715e-14
COMPLETE seed 7102 n 97 sweeps 8000 coordinate moves 904000 trials/move 9.11618 radial trials 31308 max recompute 5.29715e-14

```

## runs17b {"N":10,"seed":7103,"init":2}

```text
seed 7103 sweep 2000 beta 0.000316748 slice trials/move 9.06333 maxerr 5.79849e-14
seed 7103 sweep 3000 beta 2.2326e-05 slice trials/move 9.0534 maxerr 5.79849e-14
seed 7103 sweep 4000 beta 0.00102527 slice trials/move 9.0504 maxerr 5.79849e-14
seed 7103 sweep 5000 beta 0.00206934 slice trials/move 9.06829 maxerr 5.79849e-14
seed 7103 sweep 6000 beta 2.65295e-05 slice trials/move 9.06763 maxerr 5.79849e-14
seed 7103 sweep 7000 beta 0.000323763 slice trials/move 9.06988 maxerr 5.79849e-14
seed 7103 sweep 8000 beta 0.00143414 slice trials/move 9.06752 maxerr 5.79849e-14
COMPLETE seed 7103 n 97 sweeps 8000 coordinate moves 904000 trials/move 9.06752 radial trials 31829 max recompute 5.79849e-14

```

## runs17b {"N":24,"seed":7241,"init":0}

```text
seed 7241 sweep 2000 beta 0.833066 slice trials/move 3.09919 maxerr 3.35731e-13
seed 7241 sweep 3000 beta 0.713791 slice trials/move 3.10179 maxerr 3.76872e-13
seed 7241 sweep 4000 beta 0.888351 slice trials/move 3.09964 maxerr 3.76872e-13
seed 7241 sweep 5000 beta 0.490138 slice trials/move 3.09773 maxerr 3.76872e-13
seed 7241 sweep 6000 beta 0.549097 slice trials/move 3.09728 maxerr 3.76872e-13
seed 7241 sweep 7000 beta 0.498591 slice trials/move 3.09739 maxerr 3.76872e-13
seed 7241 sweep 8000 beta 0.701071 slice trials/move 3.09663 maxerr 3.76872e-13
seed 7241 sweep 9000 beta 0.640695 slice trials/move 3.09708 maxerr 3.76872e-13
seed 7241 sweep 10000 beta 0.563083 slice trials/move 3.09587 maxerr 3.76872e-13
seed 7241 sweep 11000 beta 0.606967 slice trials/move 3.0958 maxerr 3.76872e-13
seed 7241 sweep 12000 beta 0.493629 slice trials/move 3.09595 maxerr 3.76872e-13
COMPLETE seed 7241 n 237 sweeps 12000 coordinate moves 3036000 trials/move 3.09595 radial trials 44800 max recompute 3.76872e-13

```

## runs17b {"N":24,"seed":7242,"init":1}

```text
seed 7242 sweep 2000 beta 0.494428 slice trials/move 3.09433 maxerr 2.41765e-13
seed 7242 sweep 3000 beta 0.758552 slice trials/move 3.09381 maxerr 2.41765e-13
seed 7242 sweep 4000 beta 0.788488 slice trials/move 3.09287 maxerr 2.41765e-13
seed 7242 sweep 5000 beta 1.0386 slice trials/move 3.09435 maxerr 2.41765e-13
seed 7242 sweep 6000 beta 0.562549 slice trials/move 3.09531 maxerr 2.41765e-13
seed 7242 sweep 7000 beta 0.822895 slice trials/move 3.09469 maxerr 2.73448e-13
seed 7242 sweep 8000 beta 0.749574 slice trials/move 3.09334 maxerr 3.90826e-13
seed 7242 sweep 9000 beta 0.637551 slice trials/move 3.09217 maxerr 3.90826e-13
seed 7242 sweep 10000 beta 0.716721 slice trials/move 3.09269 maxerr 3.90826e-13
seed 7242 sweep 11000 beta 0.591386 slice trials/move 3.09316 maxerr 4.56621e-13
seed 7242 sweep 12000 beta 0.673559 slice trials/move 3.09425 maxerr 4.56621e-13
COMPLETE seed 7242 n 237 sweeps 12000 coordinate moves 3036000 trials/move 3.09425 radial trials 44631 max recompute 4.56621e-13

```

## runs17b {"N":24,"seed":7243,"init":2}

```text
seed 7243 sweep 2000 beta 0.638228 slice trials/move 3.09312 maxerr 3.09308e-13
seed 7243 sweep 3000 beta 0.594938 slice trials/move 3.09351 maxerr 3.09308e-13
seed 7243 sweep 4000 beta 0.79963 slice trials/move 3.09306 maxerr 3.09308e-13
seed 7243 sweep 5000 beta 0.614444 slice trials/move 3.09397 maxerr 3.09308e-13
seed 7243 sweep 6000 beta 0.620563 slice trials/move 3.09335 maxerr 3.09308e-13
seed 7243 sweep 7000 beta 0.576594 slice trials/move 3.09304 maxerr 3.09308e-13
seed 7243 sweep 8000 beta 0.563613 slice trials/move 3.09169 maxerr 3.09308e-13
seed 7243 sweep 9000 beta 0.66111 slice trials/move 3.09137 maxerr 3.09308e-13
seed 7243 sweep 10000 beta 0.727823 slice trials/move 3.09132 maxerr 3.09308e-13
seed 7243 sweep 11000 beta 0.503266 slice trials/move 3.09176 maxerr 3.09308e-13
seed 7243 sweep 12000 beta 0.806009 slice trials/move 3.09145 maxerr 3.09308e-13
COMPLETE seed 7243 n 237 sweeps 12000 coordinate moves 3036000 trials/move 3.09145 radial trials 44812 max recompute 3.09308e-13

```

## runs17b {"N":24,"seed":7244,"init":0}

```text
seed 7244 sweep 2000 beta 0.544238 slice trials/move 3.09543 maxerr 2.35423e-13
seed 7244 sweep 3000 beta 0.602088 slice trials/move 3.09595 maxerr 3.97626e-13
seed 7244 sweep 4000 beta 0.802986 slice trials/move 3.09447 maxerr 3.97626e-13
seed 7244 sweep 5000 beta 0.570447 slice trials/move 3.09314 maxerr 3.97626e-13
seed 7244 sweep 6000 beta 0.6742 slice trials/move 3.09185 maxerr 3.97626e-13
seed 7244 sweep 7000 beta 0.460808 slice trials/move 3.09247 maxerr 3.97626e-13
seed 7244 sweep 8000 beta 0.674376 slice trials/move 3.09298 maxerr 4.78256e-13
seed 7244 sweep 9000 beta 0.498245 slice trials/move 3.09257 maxerr 4.78256e-13
seed 7244 sweep 10000 beta 0.93206 slice trials/move 3.09218 maxerr 4.78256e-13
seed 7244 sweep 11000 beta 0.653642 slice trials/move 3.09295 maxerr 4.78256e-13
seed 7244 sweep 12000 beta 0.456933 slice trials/move 3.09271 maxerr 4.78256e-13
COMPLETE seed 7244 n 237 sweeps 12000 coordinate moves 3036000 trials/move 3.09271 radial trials 44414 max recompute 4.78256e-13

```

## n12jobs {"seed":6121,"init":0}

```text
seed 6121 sweep 1000 beta 0.0599014 slice trials/move 5.03097 maxerr 1.03903e-13
seed 6121 sweep 2000 beta 0.0268375 slice trials/move 5.04785 maxerr 1.63529e-13

```

## n12jobs {"seed":6122,"init":1}

```text
seed 6122 sweep 1000 beta 0.0803486 slice trials/move 5.05383 maxerr 1.31506e-13
seed 6122 sweep 2000 beta 0.0740204 slice trials/move 5.05261 maxerr 1.31506e-13

```

## n12jobs {"seed":6123,"init":2}

```text
seed 6123 sweep 1000 beta 0.0945485 slice trials/move 5.02983 maxerr 9.97535e-14
seed 6123 sweep 2000 beta 0.0876668 slice trials/move 5.03681 maxerr 1.69864e-13

```

## n12runs {"seed":6121,"init":0}

```text
seed 6121 sweep 3000 beta 0.0682769 slice trials/move 5.04591 maxerr 1.63529e-13
seed 6121 sweep 4000 beta 0.0330529 slice trials/move 5.04325 maxerr 2.0095e-13
seed 6121 sweep 5000 beta 0.0956257 slice trials/move 5.04204 maxerr 2.0095e-13
seed 6121 sweep 6000 beta 0.0304162 slice trials/move 5.04132 maxerr 2.0095e-13
seed 6121 sweep 7000 beta 0.102587 slice trials/move 5.03929 maxerr 2.0095e-13
seed 6121 sweep 8000 beta 0.1041 slice trials/move 5.03823 maxerr 2.0095e-13
COMPLETE seed 6121 n 117 sweeps 8000 coordinate moves 1064000 trials/move 5.03823 radial trials 28450 max recompute 2.0095e-13

```

## n12runs {"seed":6122,"init":1}

```text
seed 6122 sweep 3000 beta 0.0362893 slice trials/move 5.05049 maxerr 1.31506e-13
seed 6122 sweep 4000 beta 0.0506477 slice trials/move 5.0454 maxerr 1.85796e-13
seed 6122 sweep 5000 beta 0.0632473 slice trials/move 5.04708 maxerr 1.85796e-13
seed 6122 sweep 6000 beta 0.0731828 slice trials/move 5.0429 maxerr 1.85796e-13
seed 6122 sweep 7000 beta 0.0829357 slice trials/move 5.04266 maxerr 1.85796e-13
seed 6122 sweep 8000 beta 0.0378804 slice trials/move 5.04363 maxerr 1.85796e-13
COMPLETE seed 6122 n 117 sweeps 8000 coordinate moves 1064000 trials/move 5.04363 radial trials 28504 max recompute 1.85796e-13

```

## n12runs {"seed":6123,"init":2}

```text
seed 6123 sweep 3000 beta 0.0556607 slice trials/move 5.02767 maxerr 1.69864e-13
seed 6123 sweep 4000 beta 0.0543693 slice trials/move 5.03918 maxerr 1.69864e-13
seed 6123 sweep 5000 beta 0.0500085 slice trials/move 5.03951 maxerr 1.69864e-13
seed 6123 sweep 6000 beta 0.0409167 slice trials/move 5.04406 maxerr 1.69864e-13
seed 6123 sweep 7000 beta 0.0485953 slice trials/move 5.04775 maxerr 1.69864e-13
seed 6123 sweep 8000 beta 0.0344911 slice trials/move 5.04583 maxerr 1.69864e-13
COMPLETE seed 6123 n 117 sweeps 8000 coordinate moves 1064000 trials/move 5.04583 radial trials 28357 max recompute 1.69864e-13

```

## joint17 10

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102

```

## joint17 24

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102

```

## joint17a 10

```text
incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3
active source/spectator/null dimensions 31 112 62 47 2
shape diagnostics entropy_shape_173609_N10 F2/d2 chains [4.998975830002775e-05, 4.942674204841764e-05, 4.884746460651798e-05] block80 SE [1.5568323865546217e-06, 1.9034764414064202e-06, 1.6650682583178032e-06] split Rhat 0.9996209779030409 ESS block [1697.0911991080598, 1153.0676045286946, 1358.1624152091545] pooled mean 4.9421321651654455e-05 SE 9.89915930643276e-07
shape diagnostics entropy_shape_173609_N10 beta chains [0.0017458070505555507, 0.0017128866054131318, 0.001734898313109316] block80 SE [4.965737561162055e-05, 5.119122944612876e-05, 5.5852564598509445e-05] split Rhat 0.999385880221072 ESS block [1796.111468700793, 1621.2033718209425, 1413.6927462442359] pooled mean 0.0017311973230259995 SE 3.019548512438102e-05
joint chart conditional finite radius N,width,n 10 0.0005609749687209334 512 seed 9132 stable det rel error mean/range [2.610376151346294e-10, 1.0441483302980892e-09] [6.252776074688882e-13, 2.4871216197652757e-12] [1.7188881429319736e-09, 6.875552793772499e-09] log reweight mean/range -2.333372709634185e-08 -1.5746357506785102e-07 -5.482592158045918e-11 ESS 511.99999999999955 max angle 8.832090618652676e-05
  exact finite-width chart free F2/d2,Avar,C1/C0,C2/C0,Y3,Y5,share 4.74242525498977e-05 0.5319904590842668 0.0025900586305242653 7.431490102923434e-06 0.4020151261020857 0.4472135954980933 0.5266114818342703
  relative finite-width log normalizer chart (soft ref) -2.333372677748948e-08 NOT absolute full Z
joint chart conditional finite radius N,width,n 10 0.0011219499374418669 256 seed 9132 stable det rel error mean/range [9.519688301540263e-10, 3.8078728338900025e-09] [2.518873998269555e-12, 1.0072165324004345e-11] [1.0520109228195906e-08, 4.208043447029297e-08] log reweight mean/range -8.506801469493341e-08 -9.305204238252429e-07 -2.2106805275257102e-10 ESS 255.99999999999693 max angle 0.00014856465117793266
  exact finite-width chart free F2/d2,Avar,C1/C0,C2/C0,Y3,Y5,share 4.500035528159635e-05 0.5319904590526073 0.002590058629632916 7.431490097792814e-06 0.4020151260976434 0.44721359549247947 0.5266114818338957
  relative finite-width log normalizer chart (soft ref) -8.506800868406693e-08 NOT absolute full Z
flat active HMC N,g2,seed 10 0.0 7341 accept 0.9958333333333333 W mean,blockSE 23.452801093023112 0.33408979502250596 samples 450 W half 23.64982949635424 23.255772689691987
finite chart literal active reweight N,g²,n 10 0.0 450 log ratio range -0.00015376986405186814 0.0001941103316881888 ESS 449.99999945511433 F2/d²,Avar,C1/C0,C2/C0,Y3,Y5,Y5share,signcross1/2,mean A 4.843715050037651e-05 0.5323985552207221 0.0025314330443694214 2.5650450414182944e-05 0.4020151261020605 0.4472135954980622 0.5266114818342686 [0.4993204381283612, 0.49999126691279594] 0.0
  split groups [[0.402015126101996, 0.44721359549797923], [0.4020151261022474, 0.447213595498296], [0.40201512610190754, 0.4472135954978708], [0.4020151261020897, 0.4472135954981014]]
flat active HMC N,g2,seed 10 1.0 7341 accept 0.9945833333333334 W mean,blockSE 10.090727798398884 0.10032333960997493 samples 450 W half 10.033876619081582 10.147578977716186
finite chart literal active reweight N,g²,n 10 1.0 450 log ratio range -0.0001531902955548223 0.00019694831936935427 ESS 449.99999954270106 F2/d²,Avar,C1/C0,C2/C0,Y3,Y5,Y5share,signcross1/2,mean A 4.843713739202569e-05 0.23001315875574962 0.001288882748751976 1.5965665759470736e-05 0.4116946365275061 0.4494404093630611 0.5219162911878236 [0.49963586121136266, 0.49999386869685253] 8.775251299853381e-21
  split groups [[0.41199040638687745, 0.44945239900222506], [0.4116746481325685, 0.4494773156296634], [0.41167405490842274, 0.44941311018399377], [0.41143696225308757, 0.44941837891599384]]
periodic 49-null joint active chart completed

```

## joint17a 24

```text
incidence row counts Counter({'history': 480, 'vertex': 90, 'face': 90, 'edge': 50}) row arities Counter({np.int64(2): 660, np.int64(3): 32, np.int64(5): 12, np.int64(4): 6}) coordinate occurrences Counter({np.int64(2): 90, np.int64(3): 64, np.int64(15): 64, np.int64(5): 24, np.int64(4): 12})
proper colour count 8 sizes [67 66 56 26 15  8  8  8] geometry colours [59 58 48 18  7] history colours [8 8 8 8 8 8 8 8] max graph degree 15
trace tail individual coordinate upper power -2.0 time slices per colour (integer alternative) 3
active source/spectator/null dimensions 31 112 62 47 2
shape diagnostics entropy_shape_173609_N24 F2/d2 chains [0.020072769297342686, 0.020147848470852558, 0.0200829034295128, 0.020231341836826428] block80 SE [0.00010552196436665958, 0.00013205364472851995, 9.896570436434625e-05, 9.86633057548881e-05] split Rhat 0.99974447551032 ESS block [2490.437243027259, 1612.2374209349464, 2707.2656160323954, 2921.8329408899963] pooled mean 0.020133715758633618 SE 5.4830254304021365e-05
shape diagnostics entropy_shape_173609_N24 beta chains [1.0935092423925208, 1.0986769101831935, 1.0912170868511868, 1.1029487903861983] block80 SE [0.003892846174384757, 0.004785502630821817, 0.003634513351095034, 0.0041481528568083305] split Rhat 1.0000788236782618 ESS block [2561.6482614173633, 1762.005623738757, 2797.4480046185663, 2404.8646680733505] pooled mean 1.0965880074532748 SE 0.002068697449328921
joint chart conditional finite radius N,width,n 24 0.0005609749687209334 512 seed 9146 stable det rel error mean/range [6.072554408144588e-07, 2.4290234605923826e-06] [3.0457619026869054e-07, 1.2183051667502554e-06] [1.0938724925857457e-06, 4.375495345376734e-06] log reweight mean/range -4.1780483118047246e-05 -7.630883440201686e-05 -2.048040966018405e-05 ESS 511.99999996849647 max angle 0.001682264113345237
  exact finite-width chart free F2/d2,Avar,C1/C0,C2/C0,Y3,Y5,share 0.019788707713241965 0.53198848168447 0.002589979293705871 7.427591979562865e-06 0.40201512542098405 0.4472135946463093 0.5266114817818124
  relative finite-width log normalizer chart (soft ref) -4.178045235290181e-05 NOT absolute full Z
joint chart conditional finite radius N,width,n 24 0.0011219499374418669 256 seed 9146 stable det rel error mean/range [2.400198187464328e-06, 9.600819127339975e-06] [1.5901292758080388e-06, 6.360528035820323e-06] [3.682203834953768e-06, 1.4728876766456622e-05] log reweight mean/range -0.00016499437114162602 -0.0002567148221737092 -0.0001047919259105079 ESS 255.999999805527 max angle 0.003528410926658511
  exact finite-width chart free F2/d2,Avar,C1/C0,C2/C0,Y3,Y5,share 0.01949522518896119 0.5319884697988326 0.002589979080049516 7.427590748603329e-06 0.40201512341834983 0.44721359214182654 0.5266114816275745
  relative finite-width log normalizer chart (soft ref) -0.00016499399130904808 NOT absolute full Z
flat active HMC N,g2,seed 24 0.0 7355 accept 0.9975 W mean,blockSE 55.912154535453055 0.5423882565953831 samples 450 W half 56.65246145402248 55.17184761688364
finite chart literal active reweight N,g²,n 24 0.0 450 log ratio range -0.004077080599682183 0.005557980405746633 ESS 449.9995956239444 F2/d²,Avar,C1/C0,C2/C0,Y3,Y5,Y5share,signcross1/2,mean A 0.019814197822613844 0.5287692432334317 0.002665166037470861 1.2630701088899957e-06 0.402015125421023 0.44721359464636334 0.5266114817818184 [0.4992388511600208, 0.500000661226065] 0.0
  split groups [[0.40201512543035434, 0.44721359465797805], [0.4020151254078316, 0.44721359462998217], [0.40201512541453216, 0.4472135946383217], [0.40201512543140133, 0.44721359465920507]]
flat active HMC N,g2,seed 24 1.0 7355 accept 0.9966666666666667 W mean,blockSE 24.207653309767743 0.15597817539589703 samples 450 W half 24.278895049775414 24.136411569760064
finite chart literal active reweight N,g²,n 24 1.0 450 log ratio range -0.0031271677844490406 0.004599632378816438 ESS 449.9996899005337 F2/d²,Avar,C1/C0,C2/C0,Y3,Y5,Y5share,signcross1/2,mean A 0.01981422603600145 0.22982360719774883 0.00126104366361506 -5.302057587941041e-06 0.4117231399637375 0.44939482357755817 0.5218737067444849 [0.4996309102605043, 0.5000011668311862] -1.1120133840862821e-20
  split groups [[0.41166571461901985, 0.4493799601569185], [0.4117484186965483, 0.44944315585395156], [0.4116578156194012, 0.4493984534627841], [0.41182077693444175, 0.4493574718198077]]
periodic 49-null joint active chart completed

```

## metric17 {}

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102

```

## metric17 {}

```text
periodic extent (10, 1, 1, 1) vertices edges faces 10 110 270 rank grad/curl 9 97 cycle D,b1 101 4 one-cell formula exponent general 3 integrability True
periodic extent (4, 2, 1, 1) vertices edges faces 8 88 216 rank grad/curl 7 77 cycle D,b1 81 4 one-cell formula exponent general -17 integrability False
periodic extent (3, 2, 2, 1) vertices edges faces 12 132 324 rank grad/curl 11 117 cycle D,b1 121 4 one-cell formula exponent general 23 integrability True
periodic extent (2, 2, 2, 2) vertices edges faces 16 176 432 rank grad/curl 15 157 cycle D,b1 161 4 one-cell formula exponent general 63 integrability True
periodic extent (3, 2, 2, 2) vertices edges faces 24 264 648 rank grad/curl 23 237 cycle D,b1 241 4 one-cell formula exponent general 143 integrability True
periodic extent (3, 3, 2, 1) vertices edges faces 18 198 486 rank grad/curl 17 177 cycle D,b1 181 4 one-cell formula exponent general 83 integrability True
4D torus boundary rank replay complete

```

## renyi17

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102

```
