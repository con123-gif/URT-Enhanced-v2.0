# Executed stdout, 9 December 2026
Both scripts replayed with OPENBLAS_NUM_THREADS=1 and pinned native source. Outputs are numerical diagnostics except the explicitly rational interval certificate. The numerical eigenspace headers do not establish the exact rank.

## neutral_certificate.py
```
k -1.7763568394e-15 dim 1 portal 0
k 2 dim 5 portal 5
k 2.38085330565 dim 3 portal 3
k 3 dim 4 portal 0
k 4 dim 3 portal 3
k 5 dim 8 portal 0
k 5.2360679775 dim 3 portal 0
k 6 dim 8 portal 5
k 6.30208326205 dim 3 portal 3
k 7.2360679775 dim 3 portal 0
k 7.40756305179 dim 3 portal 3
k 8.43736442552 dim 3 portal 3
k 9 dim 3 portal 3
portal cyclic modes 28 vertex spectators 21 rank portal 8
covariance congruence residual upper 2.663073881e-14 bare quartic interval [2193159157825341855154020/1000000000000000000000000,2193159157825341855248095/1000000000000000000000000] effective mean < 2
positive vertex stiffness > 1999/1000, congruence residual 4.244798923794e-12
D upper [869723624964618961227780/1000000000000000000000000,869723624964618961229380/1000000000000000000000000] radial lower enclosure [241604135768490173214697/1000000000000000000000000,241604135768490173301919/1000000000000000000000000] exp(-1.43) [239308922243754529518858/1000000000000000000000000,239308922243754529518866/1000000000000000000000000]
CERTIFIED neutral sector negative-log gap > 1/100 at |g_a|<=1; conditional full positive cyclic model
```
stdout SHA256 bee84ad9167b1ff937ef19b3a5fb5112958e6d8cd6afac544b5005423ba0e8b6.

## variational.py
```
k -1.7763568394e-15 dim 1 portal 0
k 2 dim 5 portal 5
k 2.38085330565 dim 3 portal 3
k 3 dim 4 portal 0
k 4 dim 3 portal 3
k 5 dim 8 portal 0
k 5.2360679775 dim 3 portal 0
k 6 dim 8 portal 5
k 6.30208326205 dim 3 portal 3
k 7.2360679775 dim 3 portal 0
k 7.40756305179 dim 3 portal 3
k 8.43736442552 dim 3 portal 3
k 9 dim 3 portal 3
portal cyclic modes 28 vertex spectators 21 rank portal 8
threshold comparator neutral 1.446418554119234 base free energy 69.36914702533376
g 0 t 1.1441149763243172e-06 upper energy 2.886579864025407e-14 squeeze cost 2.842170943040401e-14 mean quartic 0.0 radial cost 4.440892098500626e-16 gap lower 1.4464185541192052 unsqueezed 4.440892098500626e-16
g 0.25 t 0.14830132492688103 upper energy 0.11842007475890703 squeeze cost 0.000527963220456229 mean quartic 0.12159037769058649 radial cost 0.1178921115384508 gap lower 1.327998479360327 unsqueezed 0.11895289428018074
g 0.5 t 0.543997580036017 upper energy 0.4323315166731905 squeeze cost 0.005959686784208884 mean quartic 0.4758892513516785 radial cost 0.4263718298889816 gap lower 1.0140870374460436 unsqueezed 0.43845845767433245
g 1 t 1.7522894873061612 upper energy 1.348953071566742 squeeze cost 0.03955404057587941 mean quartic 1.8131659729434322 radial cost 1.3093990309908625 gap lower 0.0974654825524921 unsqueezed 1.3908445975407377
QMC mean quartic and overlap [1.81308098 0.29282741] SE [0.00082496 0.00012781] exact mean 1.8131659798659832 radial lower overlap 0.26998225758152344 QMC trial energy 1.267725934458292
all assertions passed; floating numerical variational test, not interval certified
```
stdout SHA256 30fce81709aabfb9a32629f873371e40ef16f7f09aad3f4f3c9efc8be13e76a6. Last floating digits platform dependent.
