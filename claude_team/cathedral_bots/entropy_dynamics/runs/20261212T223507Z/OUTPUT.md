# Executed output 20261212T223507Z

Numeric diagnostics reproduced verbatim from this run; time columns are host-dependent. Initial unsegmented reference failed radial refinement; repaired run is segmented. MC errors and truncation are scoped in REPORT.

## Sparse graph construction

```text
sparse high seam 8 swap D M h 329 317 12 physical/independent 400 360 tri/shape nnz (768, 317) 2078 flat G min/max [0.07319084506593106, 32.00000000000001] pin det unit
sparse high seam 96 swap D M h 3937 3837 100 physical/independent 4800 4320 tri/shape nnz (9216, 3837) 25134 flat G min/max [0.0005333433099961107, 383.99999999999994] pin det unit
sparse high seam 96 swap0 D M h 4033 3838 195 physical/independent 4800 4416 tri/shape nnz (9216, 3838) 24564 flat G min/max [0.0002659776563368646, 384.0000000000003] pin det unit

```

## Shape sampling completion

```text
COMPLETE seed 223550 dimensions 3837 moves 11511000 tries/move 2.27355 radial trials 15712 drift 6.84175e-15
COMPLETE seed 223551 dimensions 3837 moves 11511000 tries/move 2.27438 radial trials 15837 drift 7.16094e-15
COMPLETE seed 223552 dimensions 3837 moves 11511000 tries/move 2.27357 radial trials 15683 drift 6.43929e-15
COMPLETE seed 223550 dimensions 3838 moves 11514000 tries/move 2.26409 radial trials 15627 drift 4.05231e-15
COMPLETE seed 223551 dimensions 3838 moves 11514000 tries/move 2.26408 radial trials 15706 drift 3.85803e-15
COMPLETE seed 223552 dimensions 3838 moves 11514000 tries/move 2.26415 radial trials 15726 drift 3.77476e-15

```

## Unsegmented trial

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
radial native sparse det diagnostic swap r 1e-05 relative log correction -1.4023953553987667e-08 null q1/q2 log corrections [np.float64(2.128039966464712e-10), np.float64(8.509319915361857e-10)]
radial native sparse det diagnostic swap r 0.001 relative log correction -0.00014041252757124312 null q1/q2 log corrections [np.float64(2.1293674876687874e-06), np.float64(8.51746637331452e-06)]
radial native sparse det diagnostic swap r 0.1 relative log correction -1.4009885502330235 null q1/q2 log corrections [np.float64(0.021253803771078772), np.float64(0.08454381564777091)]
radial native sparse det diagnostic swap r 0.5 relative log correction -33.43878986685142 null q1/q2 log corrections [np.float64(0.5094660412776724), np.float64(1.8350943835423552)]
radial native sparse det diagnostic swap r 1.0 relative log correction -121.03317352049635 null q1/q2 log corrections [np.float64(1.835094383542355), np.float64(5.748262309645103)]
det group count [(1, 14), (2, 3)] seconds 5 full eval 0.08590572699904442 base normalized log determinant -202112.65553371367
shape virial target/means 3837 [3839.68572120158, 3826.5174551320893, 3845.1942439048303] triangle square means [0.08231735463391891, 0.0821834892859097, 0.08283520728876857]
flat angular sample 0 logI -5.2524826379804095 radial stats [0.09087348520258784, 0.08080953941922452, 0.010135874805313798, 0.03682666455202372] rmax 1.4313569918675455 delta range [np.float64(-139.9029212456922), np.float64(-0.031483601156310215)]
flat angular sample 4 logI -5.294460036306782 radial stats [0.0890399862217782, 0.0699752884002645, 0.009690021720607537, 0.03483844971859076] rmax 1.591395282025891 delta range [np.float64(-169.71955955225957), np.float64(-0.040589502824957435)]
flat angular sample 8 logI -5.316533909355507 radial stats [0.0857544906705583, 0.014209991629564744, 0.009762262785629153, 0.03393170185614973] rmax 4.276886555830145 delta range [np.float64(-620.634560609497), np.float64(-0.28743961047956645)]
flat angular sample 12 logI -5.281031615706038 radial stats [0.08917364497015526, 0.03179085662608586, 0.009620267144079047, 0.03465109789464945] rmax 2.415995688458475 delta range [np.float64(-302.5744483883301), np.float64(-0.09258334753866393)]
flat angular sample 16 logI -5.314666605209891 radial stats [0.08995320620659118, 0.03974586252663009, 0.009844632940440549, 0.03567957127523429] rmax 2.9926980815633675 delta range [np.float64(-409.2643086383034), np.float64(-0.14683135899332456)]
flat angular sample 20 logI -5.264365280962687 radial stats [0.09065184711252414, 0.03448093702778444, 0.00991670295521083, 0.036203394721311684] rmax 2.7234192970005155 delta range [np.float64(-365.6709821013899), np.float64(-0.1159805010272521)]
flat angular sample 24 logI -5.367690288679579 radial stats [0.08690176300085613, 0.031576529814760064, 0.009906069692833261, 0.035023282696189435] rmax 3.814223988461594 delta range [np.float64(-575.3060125854832), np.float64(-0.24231633375865158)]
flat angular sample 28 logI -5.344277912258484 radial stats [0.0827092786788243, 0.021807804790784015, 0.00906081083866646, 0.03145975394805775] rmax 4.376641899344929 delta range [np.float64(-642.9652268483417), np.float64(-0.31009562783611955)]
flat compact angular integral mode swap directions 32 order 16 logI angular mean -5.298428371415714 normalized toron log factor relative base -272.1614954551687 ESS 31.96251420766243 weighted radius,rms angle,soft pivots,rmax [0.08767777688369444, 0.03763688830210222, 0.009503236004994774, 0.03411712550634388, 3.0440249714128793] log weights min/max [np.float64(-5.373077214763622), np.float64(-5.194357650403073)]
finite-width paired radial direction 2 flat refinement log diff -0.05856333072406095 log I(d)/I(0) [np.float64(-0.14643989484275455), np.float64(-0.8919051655527293), np.float64(-3.229534346955398)]
finite-width paired radial direction 30 flat refinement log diff 0.006584012180309351 log I(d)/I(0) [np.float64(-0.35277538225388216), np.float64(-0.9096163940605306), np.float64(-3.1343047561890423)]
finite-width paired radial direction 22 flat refinement log diff -0.006005894434431447 log I(d)/I(0) [np.float64(-0.4843749742160739), np.float64(-1.1063195196298796), np.float64(-3.1539436905196974)]
finite-width paired radial direction 23 flat refinement log diff 0.0007742508325812025 log I(d)/I(0) [np.float64(-0.7436218755220585), np.float64(-1.912783610649127), np.float64(-4.143887496576779)]
finite-width paired radial direction 31 flat refinement log diff -0.0002670356752076941 log I(d)/I(0) [np.float64(-1.4801797312182146), np.float64(-3.128835237796034), np.float64(-5.957582540414048)]
finite-width paired radial direction 18 flat refinement log diff 0.01235089957173674 log I(d)/I(0) [np.float64(-0.32860755557193855), np.float64(-0.8882599671199252), np.float64(-2.7007941312959813)]
finite-width paired radial direction 15 flat refinement log diff 0.00036859445126413704 log I(d)/I(0) [np.float64(-0.2701225590301837), np.float64(-0.7453081654256906), np.float64(-2.2066807780959836)]
finite-width paired radial direction 10 flat refinement log diff 0.0008107656988443068 log I(d)/I(0) [np.float64(0.0451051412301231), np.float64(-0.6013246954186284), np.float64(-2.2932415148471277)]
paired finite-width ratio log (half,base,double) swap [-0.388391156551382, -1.0624152099189663, -2.9469848473278164] paired angular ESS 7.986595819166601

```

## Segmented swap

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
radial native sparse det diagnostic swap r 1e-05 relative log correction -1.4023953553987667e-08 null q1/q2 log corrections [np.float64(2.128039966464712e-10), np.float64(8.509319915361857e-10)]
radial native sparse det diagnostic swap r 0.001 relative log correction -0.00014041252757124312 null q1/q2 log corrections [np.float64(2.1293674876687874e-06), np.float64(8.51746637331452e-06)]
radial native sparse det diagnostic swap r 0.1 relative log correction -1.4009885502330235 null q1/q2 log corrections [np.float64(0.021253803771078772), np.float64(0.08454381564777091)]
radial native sparse det diagnostic swap r 0.5 relative log correction -33.43878986685142 null q1/q2 log corrections [np.float64(0.5094660412776724), np.float64(1.8350943835423552)]
radial native sparse det diagnostic swap r 1.0 relative log correction -121.03317352049635 null q1/q2 log corrections [np.float64(1.835094383542355), np.float64(5.748262309645103)]
det group count [(1, 14), (2, 3)] seconds 5 full eval 0.09079207700415282 base normalized log determinant -202112.65553371367
shape virial target/means 3837 [3839.68572120158, 3826.5174551320893, 3845.1942439048303] triangle square means [0.08231735463391891, 0.0821834892859097, 0.08283520728876857]
flat angular sample 0 logI -5.292935799088541 radial stats [0.08906925761057163, 0.021152537936306115, 0.009628082281119608, 0.03407372228086031] rmax 4.579150910951357 delta range [np.float64(-647.3823154483025), np.float64(-4.9848367780214176e-06)]
flat angular sample 4 logI -5.2773448594644075 radial stats [0.08974576808347932, 0.09308784032068425, 0.009804434532529292, 0.03494273069551255] rmax 1.2517455973112648 delta range [np.float64(-115.34991424969563), np.float64(-4.904743036604486e-06)]
flat angular sample 8 logI -5.2590731731189315 radial stats [0.09059498688988782, 0.09548686367467431, 0.010042882793190794, 0.036205011335213345] rmax 1.340901282822721 delta range [np.float64(-125.39086483079673), np.float64(-4.819585228688084e-06)]
flat angular sample 12 logI -5.293352643712424 radial stats [0.08904887887483894, 0.06335674208348376, 0.009639152736893482, 0.034237448780112714] rmax 1.6427743780481232 delta range [np.float64(-176.34956423779965), np.float64(-4.986641215509735e-06)]
flat angular sample 16 logI -5.301489227728721 radial stats [0.0886917809092341, 0.06212572002486427, 0.00958931686530416, 0.03424673060168646] rmax 1.9979836887942526 delta range [np.float64(-233.09860463185456), np.float64(-5.0281141739105806e-06)]
flat angular sample 20 logI -5.307741869771705 radial stats [0.08841710400229222, 0.045605794943623795, 0.009521751137653344, 0.03395351602447489] rmax 2.4006580287060006 delta range [np.float64(-303.24716945358216), np.float64(-5.059982868260704e-06)]
flat compact angular integral mode swap directions 24 order 8 logI angular mean -5.288241465688323 normalized toron log factor relative base -272.1513085494413 ESS 23.995374811754 weighted radius,rms angle,soft pivots,rmax [0.08928531315553728, 0.04802929137301165, 0.009726994453879909, 0.03483557774871995, 2.694089495115023] log weights min/max [np.float64(-5.314548593658435), np.float64(-5.2590731731189315)]
finite-width paired radial direction 7 flat refinement log diff -2.462368087208233e-10 log I(d)/I(0) [np.float64(-0.47561161206062774), np.float64(-1.204736601547177), np.float64(-2.868753401698312)] shape beta 589.296012104616
finite-width paired radial direction 3 flat refinement log diff -2.5421531546498954e-10 log I(d)/I(0) [np.float64(-0.25988885177613863), np.float64(-0.6864059015954966), np.float64(-1.694576869385437)] shape beta 248.00940086358312
finite-width paired radial direction 11 flat refinement log diff -2.645235142040292e-10 log I(d)/I(0) [np.float64(-0.28316527195309416), np.float64(-0.7435909964959571), np.float64(-1.8265690428849073)] shape beta 282.4714874055896
finite-width paired radial direction 12 flat refinement log diff -2.622737582669288e-10 log I(d)/I(0) [np.float64(-0.24344747527238209), np.float64(-0.6461071362399649), np.float64(-1.6027600285471149)] shape beta 228.90569222136617
finite-width paired radial direction 10 flat refinement log diff -2.664926057605044e-10 log I(d)/I(0) [np.float64(-0.3434783517731894), np.float64(-0.8903483724857439), np.float64(-2.1616236313898494)] shape beta 369.6907281505925
finite-width paired radial direction 5 flat refinement log diff -2.383231390012952e-10 log I(d)/I(0) [np.float64(-0.3303212909823383), np.float64(-0.8582091518140249), np.float64(-2.0890875014945607)] shape beta 352.00522857783926
finite-width paired radial direction 19 flat refinement log diff -2.497539952628358e-10 log I(d)/I(0) [np.float64(-0.34619945279519015), np.float64(-0.8964200596298726), np.float64(-2.1752373220721726)] shape beta 376.1381269360811
finite-width paired radial direction 6 flat refinement log diff -2.6292656940540837e-10 log I(d)/I(0) [np.float64(-0.3616109680935953), np.float64(-0.9336844879971844), np.float64(-2.259842461679696)] shape beta 391.81899913200886
paired finite-width ratio log (half,base,double) swap [-0.3282829119154158, -0.8447387863211855, -2.0220542097718956] paired angular ESS 7.999442036617089

```

## Segmented swap0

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
radial native sparse det diagnostic swap0 r 1e-05 relative log correction -1.4140368875814602e-08 null q1/q2 log corrections [np.float64(2.1286084006533201e-10), np.float64(8.540583795735301e-10)]
radial native sparse det diagnostic swap0 r 0.001 relative log correction -0.0001413034831330151 null q1/q2 log corrections [np.float64(2.134811381893087e-06), np.float64(8.539242291272231e-06)]
radial native sparse det diagnostic swap0 r 0.1 relative log correction -1.4098984675240445 null q1/q2 log corrections [np.float64(0.021308239691639308), np.float64(0.08476153157638433)]
radial native sparse det diagnostic swap0 r 0.5 relative log correction -33.661387872927136 null q1/q2 log corrections [np.float64(0.5108253843152928), np.float64(1.840509293013952)]
radial native sparse det diagnostic swap0 r 1.0 relative log correction -121.9216703659913 null q1/q2 log corrections [np.float64(1.8405092930139517), np.float64(5.769632617631945)]
det group count [(1, 14), (2, 3)] seconds 5 full eval 0.07233769000595203 base normalized log determinant -202112.65553371367
shape virial target/means 3838 [3817.86149582287, 3850.6900831309467, 3846.450079859653] triangle square means [0.08227317988654176, 0.08237338188664751, 0.08284546375679223]
flat angular sample 0 logI -78.65616567977247 radial stats [0.7929079542279697, 0.24506470053172, 0.2955065380354605, 0.6005574118500612] rmax 3.6122757396772047 delta range [np.float64(-514.3160366452198), np.float64(-0.001609982357535955)]
flat angular sample 4 logI -79.65324540963627 radial stats [0.7839273426518141, 0.17005108063008106, 0.3058122344428587, 0.605517174190178] rmax 4.762929252556282 delta range [np.float64(-733.2316898512697), np.float64(-0.0016410047707040576)]
flat angular sample 8 logI -79.53703488806806 radial stats [0.7847909105489138, 0.0952649171925977, 0.28370216085809785, 0.5493537638298135] rmax 5.871274417073269 delta range [np.float64(-916.8013216970592), np.float64(-0.0016354888381329147)]
flat angular sample 12 logI -79.12067096713764 radial stats [0.790570606032137, 0.21059467318771666, 0.3134924208883353, 0.6125395243381616] rmax 4.51698925359111 delta range [np.float64(-661.6244847904889), np.float64(-0.0016331499961097506)]
flat compact angular integral mode swap0 directions 16 order 8 logI angular mean -79.23370921798029 normalized toron log factor relative base -625.777020422121 ESS 8.704411616108953 weighted radius,rms angle,soft pivots,rmax [0.7910269578048712, 0.23930089943590302, 0.30781632461747627, 0.6174052932133496, 4.158501262761834] log weights min/max [np.float64(-80.71536444066444), np.float64(-77.90533215699735)]
finite-width paired radial direction 10 flat refinement log diff -0.0024069513886644245 log I(d)/I(0) [np.float64(-0.002365627012991922), np.float64(-0.013629585493461605), np.float64(-0.06283740966924256)] shape beta 276.5890552506377
finite-width paired radial direction 0 flat refinement log diff -0.001420574413756981 log I(d)/I(0) [np.float64(-0.009756436795413492), np.float64(-0.032247526155657624), np.float64(-0.11539703255556333)] shape beta 401.4989879368101
finite-width paired radial direction 6 flat refinement log diff -0.00336180983985912 log I(d)/I(0) [np.float64(-0.0034232853093953963), np.float64(-0.01522521679235922), np.float64(-0.06395805240998698)] shape beta 262.6630685974761
finite-width paired radial direction 7 flat refinement log diff -0.002205558019895193 log I(d)/I(0) [np.float64(-0.003228647506574589), np.float64(-0.013573460154034933), np.float64(-0.055599732432639826)] shape beta 227.92806079288465
finite-width paired radial direction 14 flat refinement log diff -0.003155017015799899 log I(d)/I(0) [np.float64(-0.004183709023266147), np.float64(-0.016769950994373062), np.float64(-0.06713199489951194)] shape beta 268.7724723511563
finite-width paired radial direction 15 flat refinement log diff -0.003288039532833409 log I(d)/I(0) [np.float64(-0.004228235268911362), np.float64(-0.016600613669794484), np.float64(-0.06576225339435382)] shape beta 256.9582684796223
finite-width paired radial direction 12 flat refinement log diff -0.0017380736230308003 log I(d)/I(0) [np.float64(-0.004340739969265428), np.float64(-0.01551048420495249), np.float64(-0.05832500429283982)] shape beta 218.28331662099066
finite-width paired radial direction 11 flat refinement log diff -0.0014359562838990314 log I(d)/I(0) [np.float64(-0.004620676060582696), np.float64(-0.017718843752149382), np.float64(-0.06933420311932537)] shape beta 269.26488215364395
paired finite-width ratio log (half,base,double) swap0 [-0.00542127724550312, -0.01997684258139998, -0.07634688018785596] paired angular ESS 4.953301611758767

```

## Primitive shape ratio & dense comparison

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
sparse high seam 8 swap D M h 329 317 12 physical/independent 400 360 tri/shape nnz (768, 317) 2078 flat G min/max [0.07319084506593106, 32.00000000000001] pin det unit
split graph (2, 8, 1, 1) mode swap region [0, 2, 4, 6] C 8 sites 32 phys/variables 400 360 D,M,h 329 317 12 alpha 43.0 power D-98 231 logdetG 5.34635928559432 logcof 32.30934976817513 beta min/max [0.00015949782096647414, 0.7618931646620566] lift max row1 63 60
independent sparse vs old dense literal incidence swap logdetG difference -1.7763568394002505e-15
sparse high seam 8 swap0 D M h 337 318 19 physical/independent 400 368 tri/shape nnz (768, 318) 2036 flat G min/max [0.035946975590667035, 32.00000000000001] pin det unit
split graph (2, 8, 1, 1) mode swap0 region [0, 2, 4, 6] C 8 sites 32 phys/variables 400 368 D,M,h 337 318 19 alpha 39.5 power D-98 239 logdetG -2.3558195423149106 logcof 32.30934976817513 beta min/max [0.00016888890533005605, 0.7500000000000017] lift max row1 63 60
independent sparse vs old dense literal incidence swap0 logdetG difference -1.2878587085651816e-14
shape virial target/means 3838 [3817.86149582287, 3850.6900831309467, 3846.450079859653] triangle square means [0.08227317988654176, 0.08237338188664751, 0.08284546375679223]
eta primitive nonzero coordinates 192 coeff max 1 line active rows 3072 eta coordinates variance linear direction 0.9999999999999996
eta density at0 conditional RB 0.06734390352164626 SE naive 0.0008293416406010387 eta sample mean/std 0.31447771587255696 5.647964681795392 max quad difference 0.00024785754294498474 n 48
eta density at0 conditional RB 0.06298407960079651 SE naive 0.0026952878192442195 eta sample mean/std -1.8089574501450503 5.3230906912805676 max quad difference 0.0002627060912345769 n 48
eta density at0 conditional RB 0.06515991159523842 SE naive 0.0008673597429291103 eta sample mean/std -1.5266646653577383 6.379139094095607 max quad difference 0.0002440678513266903 n 48
leading swap0/swap electric zero log probability estimates [-360.25148031198705, -360.1845499222868, -360.2185123595791] shape f_eta(0) [0.06734390352164626, 0.06298407960079651, 0.06515991159523842] toron log ratio -353.62571187267974 derived width power 1

```

## Literal portal conditional correction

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
literal active HMC seed 223600 accept 0.9875 samples 90 W/site mean and halves 0.7371786528264792 0.7406611310764626 0.733696174576496
literal active HMC seed 223601 accept 0.98125 samples 90 W/site mean and halves 0.7275661160365622 0.72275100524182 0.732381226831304
selected holon active log normalized g1 ratio 0.0002901482473281379 overlap 0.5006389244582446 ESS 89.93956419362468 89.95115200985391 split [-0.001989726095639399, 0.005665067029906223, -0.002805637929484169] ranges -0.14382342596610442 0.12267371888276557 -0.11836791009437775 0.128977698242295
shape virial target/means 3837 [3839.68572120158, 3826.5174551320893, 3845.1942439048303] triangle square means [0.08231735463391891, 0.0821834892859097, 0.08283520728876857]
literal active HMC seed 223602 accept 0.9895833333333334 samples 90 W/site mean and halves 0.7273184425246386 0.7256396805369099 0.7289972045123675
selected holon active log normalized g1 ratio 0.00022149952358511597 overlap 0.49991715360295297 ESS 89.99978410495702 89.999711631959 split [-0.00012267366482519173, -0.00029680101204779957, 0.001083973780329334] ranges -0.007487071174352877 0.006963269354571366 -0.008181304877552975 0.008251420052317826
selected high-h literal conditional portal swap radius 0.09 beta 260.09571946886655 flat nonzero vs joint active logratio 0.0002901482473281379 finite width vs same flat 0.00022149952358511597
literal active HMC seed 223600 accept 0.9875 samples 90 W/site mean and halves 0.7371786528264792 0.7406611310764626 0.733696174576496
literal active HMC seed 223601 accept 0.98125 samples 90 W/site mean and halves 0.7275641831108457 0.7227161693616172 0.7324121968600742
selected holon active log normalized g1 ratio 0.06536173153461895 overlap 0.45233224093652835 ESS 81.95044341909079 81.78821883548935 split [0.07907840876632963, 0.021225169741613693, 0.09562375114976945] ranges -1.8237739498180758 1.5724733802131254 -1.181221714503863 1.7054749626764192
shape virial target/means 3838 [3817.86149582287, 3850.6900831309467, 3846.450079859653] triangle square means [0.08227317988654176, 0.08237338188664751, 0.08284546375679223]
literal active HMC seed 223602 accept 0.9854166666666667 samples 90 W/site mean and halves 0.7275611144590306 0.7259862050815287 0.7291360238365326
selected holon active log normalized g1 ratio -0.0001953324289576285 overlap 0.4999715829621459 ESS 89.99997025178965 89.99997428794536 split [-0.00011992309284932226, -6.631700478734233e-05, -0.00039975719221742296] ranges -0.00342327212138116 0.0024464488202511347 -0.002509523533205993 0.002478477473005114
selected high-h literal conditional portal swap0 radius 0.79 beta 169.6262074310477 flat nonzero vs joint active logratio 0.06536173153461895 finite width vs same flat -0.0001953324289576285

```

## Width crossover and compact roots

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
shape virial target/means 3837 [3839.68572120158, 3826.5174551320893, 3845.1942439048303] triangle square means [0.08231735463391891, 0.0821834892859097, 0.08283520728876857]
width crossover swap direction 0 beta 480.00399491264 actual [np.float64(-0.051415627290612775), np.float64(-0.15065115404710294), np.float64(-0.4131033331997793), np.float64(-1.0568908037107647), np.float64(-2.5382871508818248)] soft-null-only [np.float64(-0.051110352380193014), np.float64(-0.14938053361357095), np.float64(-0.4079255226435574), np.float64(-1.0360151239674371), np.float64(-2.4546783115539696)] residual [-0.0003052749104197616, -0.0012706204335319882, -0.005177810556221907, -0.020875679743327602, -0.08360883932785512]
width crossover swap direction 1 beta 355.0113794679342 actual [np.float64(-0.0407361054909261), np.float64(-0.12084124012085962), np.float64(-0.33609995646496404), np.float64(-0.8722131615052691), np.float64(-2.1205219719056414)] soft-null-only [np.float64(-0.04044356414706396), np.float64(-0.11976651530927551), np.float64(-0.3319921459680968), np.float64(-0.8561839442308523), np.float64(-2.057400795132989)] residual [-0.0002925413438621405, -0.0010747248115841046, -0.004107810496867259, -0.01602921727441675, -0.06312117677265228]
width crossover swap direction 2 beta 212.51818492498853 actual [np.float64(-0.026552129702548832), np.float64(-0.08054702837666827), np.float64(-0.22985031925770638), np.float64(-0.6124117431844533), np.float64(-1.5243517170386482)] soft-null-only [np.float64(-0.026423794213081386), np.float64(-0.08000715392772317), np.float64(-0.22763902823782622), np.float64(-0.6034706960473928), np.float64(-1.4884549602027848)] residual [-0.000128335489467446, -0.0005398744489450991, -0.002211291019880157, -0.008941047137060565, -0.035896756835863464]
width crossover swap direction 3 beta 232.62360551657684 actual [np.float64(-0.028930755843886935), np.float64(-0.08737419484557485), np.float64(-0.24804528987269148), np.float64(-0.6572698959778984), np.float64(-1.6275212193189343)] soft-null-only [np.float64(-0.028780221908952797), np.float64(-0.0867685622405725), np.float64(-0.24561688533194115), np.float64(-0.6475541185501781), np.float64(-1.5887337581669767)] residual [-0.00015053393493413836, -0.0006056326050023486, -0.0024284045407503285, -0.00971577742772034, -0.038787461151957636]
width crossover paired mean swap [-0.036868439396293695, -0.10948581806110536, -0.30416652823181156, -0.7843486114599383, -1.8755552877974795] width multiples [0.125, 0.25, 0.5, 1, 2]
compact root order diagnostic swap root 0 nonzero torons 0 relative logdet weight [np.float64(676.9599172525632), np.float64(609.031193294999), np.float64(541.1015685551101)] local slopes [-98.00043318749321, -98.00173274168584]
compact root order diagnostic swap root 1 nonzero torons 1 relative logdet weight [np.float64(1.1907639644341543), np.float64(-1.5824852550867945), np.float64(-4.357715925871162)] local slopes [-4.000952896152061, -4.003811526063558]
compact root order diagnostic swap root 2 nonzero torons 52 relative logdet weight [np.float64(-34386.931137410866), np.float64(-34389.70376998975), np.float64(-34392.47653413631)] local slopes [-4.000063271761136, -4.00025308379799]
shape virial target/means 3838 [3817.86149582287, 3850.6900831309467, 3846.450079859653] triangle square means [0.08227317988654176, 0.08237338188664751, 0.08284546375679223]
width crossover swap0 direction 0 beta 213.47212181451357 actual [np.float64(-0.0006558855234715111), np.float64(-0.0017286948850454564), np.float64(-0.005125052525045248), np.float64(-0.01692019842178638), np.float64(-0.060511609838059144)] soft-null-only [np.float64(-8.338509556438112e-05), np.float64(-0.0003335384226801352), np.float64(-0.0013341223390028745), np.float64(-0.005335987849804269), np.float64(-0.021335935070098344)] residual [-0.00057250042790713, -0.0013951564623653212, -0.003790930186042374, -0.011584210571982112, -0.0391756747679608]
width crossover swap0 direction 1 beta 262.6630685974761 actual [np.float64(-0.0005192039098460555), np.float64(-0.0015763350154571754), np.float64(-0.005304273466776976), np.float64(-0.019213590363264643), np.float64(-0.07282793717524783)] soft-null-only [np.float64(-0.00010103005556061362), np.float64(-0.00040411734012479883), np.float64(-0.0016164232499704667), np.float64(-0.006464955443618692), np.float64(-0.02584803445527939)] residual [-0.00041817385428544185, -0.0011722176753323765, -0.0036878502168065097, -0.012748634919645951, -0.046979902719968436]
width crossover swap0 direction 2 beta 318.2940202141599 actual [np.float64(-0.0008546920525560608), np.float64(-0.002346272556209783), np.float64(-0.00723994238667558), np.float64(-0.024667500907270323), np.float64(-0.09005817670211513)] soft-null-only [np.float64(-0.0001281460552036151), np.float64(-0.0005125795935896349), np.float64(-0.0020502443460657105), np.float64(-0.008199793388499188), np.float64(-0.03278025881114388)] residual [-0.0007265459973524457, -0.0018336929626201481, -0.005189698040609869, -0.016467707518771135, -0.05727791789097125]
width crossover swap0 direction 3 beta 167.26426181767354 actual [np.float64(-0.00021577773327408067), np.float64(-0.0007603229248047683), np.float64(-0.0028356927852541958), np.float64(-0.010931202312463029), np.float64(-0.04289569756733158)] soft-null-only [np.float64(-6.635269618016082e-05), np.float64(-0.0002654095441840809), np.float64(-0.001061618329501357), np.float64(-0.004246155824503717), np.float64(-0.0169795473960761)] residual [-0.00014942503709391985, -0.0004949133806206873, -0.0017740744557528387, -0.006685046487959312, -0.02591615017125548]
width crossover paired mean swap0 [-0.0005387328496766486, -0.0015643359326560358, -0.005075895916661466, -0.017937018317155662, -0.06695974395732662] width multiples [0.125, 0.25, 0.5, 1, 2]
compact root order diagnostic swap0 root 0 nonzero torons 0 relative logdet weight [np.float64(676.9599175243056), np.float64(609.0311943819688), np.float64(541.1015729021456)] local slopes [-98.0004320113687, -98.00172803840542]
compact root order diagnostic swap0 root 1 nonzero torons 1 relative logdet weight [np.float64(1.1907807504758239), np.float64(-1.582418111152947), np.float64(-4.357447358372156)] local slopes [-4.000880245070746, -4.003520933284985]
compact root order diagnostic swap0 root 2 nonzero torons 89 relative logdet weight [np.float64(-54604.43452236272), np.float64(-54607.20715462408), np.float64(-54609.979917500605)] local slopes [-4.000062813672581, -4.000251251527746]
derived electric w0 log relative to leading-at-d reference [-2.0431118351332187, -1.2783728789914413, -0.3940565482447952, 0.7664115931427826, 2.5017427244000983] local log-slope [0.7647389561417774, 0.8843163307466461, 1.160468141387578, 1.7353311312573156] slope per log2 [1.103285099600345, 1.2757987849453107, 1.674201632689491, 2.503553617365164]

```

## Critical asymptotic diagnostic

```text
shape virial target/means 3837 [3839.68572120158, 3826.5174551320893, 3845.1942439048303] triangle square means [0.08231735463391891, 0.0821834892859097, 0.08283520728876857]
beta mean by chain [336.60498257577797, 348.52265240944917, 302.4598247324265] pooled mean 329.19581990588455 pooled range [np.float64(174.20279356479463), np.float64(589.296012104616)]
critical radial normalizer 0.005050634168348485 estimated coefficient 3193776.194774945 native d 0.0005609749687209334 leading log correction estimate at native d -7.5237031788729745
local scaled integral 0.0001 -224.05017081653335 log-leading ratio 0.4964477186484766 quad absolute error 1.4984506761447913e-06
local scaled integral 1e-06 -449.7014938636116 log-leading ratio 0.6642955009816857 quad absolute error 4.3561647765019695e-06
local scaled integral 1e-09 -788.1815023320969 log-leading ratio 0.7761970004558837 quad absolute error 8.435600421918127e-07
local scaled integral 1e-12 -1126.6615110022228 log-leading ratio 0.8321477503419137 quad absolute error 2.3917162592004132e-08

```
