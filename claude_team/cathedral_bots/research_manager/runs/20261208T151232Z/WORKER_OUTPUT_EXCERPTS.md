# Worker output backfill, 8 Dec 2026
Recovered private checkpoints; scoped excerpts, not independent validation. Full private archives preserved. Existing worker code is in commits cited in REPORT.md. No unrelated material copied.

## Independent audit — 144308Z (latest private report not visible during census)
Conditional external canonical Euclidean time, prescribed uniform holonomy Phi/N. Native nonvertex 140 channels: 94 positive,46 flat; history complement 56:54 positive,2 flat. These spectators are decoupled quadratic fields even with retained nonlinear vertex/history interaction. With lambda>0, omega=sqrt(kappa), kappa=lambda+2r²[1-cos((q Phi-2pi m)/N)], the complex oscillator determinant gives dynamic Hessian
D(nu)=kappa''/(2 omega)-kappa'^2/[omega(nu²+4omega²)].
The bubble integral is 1/[omega(nu²+4omega²)] by convolution of exp(-omega|t|)/(2omega).
D(nu)-D(0)=kappa'^2 nu²/[4omega³(nu²+4omega²)].
M=sum kappa'^2/(16omega^5), positive periodic and fixed conditional on canonical kinetic convention. Each lambda contributes between r^4 q²/[8N(lambda+4r²)^(5/2)] and r^4 q²/[8N lambda^(5/2)]. Soft modes explicitly retained; integrating them out gives divergent inertia. Rotor estimate outside adiabatic domain, so retain nonlocal kernel. Source NOV7 SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. This is an audit of assumed dynamics, not a derived physical time, gauge law or gate closure.
Captured stdout:
spectators all, positive, flat [(140, 94, 46), (56, 54, 2)]
positive gap 0.7639320225002124 9.999999999999986
25 independent bubble quadratures max error 1.7763568394002505e-15
4 independent finite-time Fourier bubble max subtracted error 1.0737015920456172e-10
3 direct finite-time logdet Hessians max error 2.306481579512909e-09
uniform analytic inertia bounds 0.004506315517495271 0.09810970295302024
65-phase inertia min,max 0.01533717221461886 0.01533720645933379 periodicity error 6.938893903907228e-18 nu=.01 max relative deviation 7.753696384393827e-06
inertia at Phi=0,pi/2,pi 0.015337172214618864 0.015337189336978313 0.01533720645933379
soft Phi, Phi^3 M, leading coefficient 0.01 244.00218056430427 244.00218619989874
soft Phi, Phi^3 M, leading coefficient 0.005 244.0021851576043 244.00218619989874
soft Phi, Phi^3 M, leading coefficient 0.0025 244.0021908957289 244.00218619989874
free rotor estimate 1/(2M), lowest spectator pair threshold 32.60053372312122 1.7480640977952866
kernel/nu^2 at rotor estimate relative to M 0.020784490032034964
gapless sector retained explicitly; no time selection, full nonlinear vacuum or physical gate closure
ALL ASSERTIONS PASSED

## Continuum metric
b2b1cd442636a24521b5a91eb0798637a75b2840. Captured stdout:
blob 7d34dc24a88d2d809e2bab85c1a8073bf61ff94c r M 0.355508034923519 0.790940592107124 E(pi) 2.053123687281028
crossing levels per carrier {'u': 9, 'c': 8, 't': 9, 'd': 9, 's': 9, 'b': 8, 'e': 9, 'mu': 9, 'tau': 8, 'nu1': 10, 'nu2': 10, 'nu3': 9} color-weighted 211
root gamma scale 1.0 Clifford square error 1.4291903003978456e-14 minimum crossing slope 1.605749841697438
root gamma scale 0.7071067811865475 Clifford square error 1.0679789065271565e-14 minimum crossing slope 1.0981624197972384
uniform scalar vertex checks 60 max relative derivative error 2.3717575789325103e-08 normalized charge error 4.083245109443799e-14
ALL ASSERTIONS PASSED

## Geometric transfer
0bb71b33fa4053b62b5c1833f3cbc5c5a259dc52.
unrestricted real-source saturation: 0.133176213357266
32 random prepared texture current range: -0.00215943389729 0.00499981936301
max zero/sign-reversal control residual: 1.38777878078e-16
ALL ASSERTIONS PASSED (local numerical diagnostics; bound proven analytically)

## Hidden selector
aa12ff3a4cfe93041ebfb69da2b8eeb3f12e0f42.
P3 pump k,i,j,m,h, masses,p, ordered Gram 18 0 1 9 9 4.243845982730506 1.415117806536006 1.5438302082873858 1.520389933771634 1.1233981159720872
P5 mixed Gram 0.0007549907905921955
P5 channel 0 0 parent k 18 Gram 0.1623988085557662 central invariant minus parent mass squared -7.999995099636742
P5 channel 1 1 parent k 18 Gram 3.401580020135535e-06 central invariant minus parent mass squared -6.476581877055157
P5 channel 0 1 parent k 18 Gram 0.0007549907905921955 central invariant minus parent mass squared 2.0000000000000107
half-angle 0.4 P5 resonant channel count 0
half-angle 0.8 P5 resonant channel count 1
PASS: conditional cold counterpropagating beam can produce P3 without on-shell P5 at narrow angles; preparation/escape unselected

## Source interactions
fadade7b9c438a01787273771e8ca9393d10b4e5.
Components (even,odd,matching size): [((1, 0, 0), 24), ((90, 120, 90), 2)]
Graph-protected nullity per chirality: 84
R exact rational lift ranks: [166, 166] R exact nullity: 112
Isolated source columns identically zero: 24
L numerical zero count: 84 nonzero gap: 2.3609890252158414
Exact charged mass-square zero count lower bound: 196
Exact source-dark zero count lower bound: 172
PASS
grid 20 step 0.1 min eigenvalue per moving mode 0.0009763130446496231 alpha inverse per moving mode 9.821106156424259 168 structural 1649.9458342792755 172 dark 1689.2302589049725 196 native 1924.9368066591546
grid 24 step 0.05 min eigenvalue per moving mode 0.00024445991422216237 alpha inverse per moving mode 9.831852570855093 168 structural 1651.7512319036555 172 dark 1691.078642187076 196 native 1927.0431038875981

## Control law
e84da6e46f580520c8c78fab0a7cfe9b8cb74e63.
exact ranks 11,4,4; c3,c5: 2/9 7/32
exact normalized squared-amplitude bound: 24/49 603/1051
exact kinetic ratio 1/2; free low-energy displacement ratio 9/17
All exact and sampling assertions passed.

## Physical observables
df557e37427663ed04fa92e7f3c968f8b2052bc7.
exact_projective_classes 15 class_sizes [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4] abs_interclass_inner_products ['0', '8/5', '24/5'] minimum_projective_edge_distance_squared 16/5
clock_uniform_max 1.7763568394002505e-15 domain_wall_cases 210 two_wall_excess_range [np.float64(0.011584447224334049), np.float64(0.081091130570349)] per_edge_bound 0.00508633411890155 random_cases 256 random_excess_range [np.float64(0.6177044509202343), np.float64(0.833409733242112)]
source_squared_singulars [0.07917339551003227, 0.7768266044899679, 1.3519999999999968] source_mass_ratios_only [0.31924756254045367, 0.7580078435576693] projector_residual 1.1102230246251565e-15
local_charge_weight_up_down_e_nu [1.3333333333333333, 0.3333333333333333, 1.0, 0.0] ward 1.7554167342883506e-16
PASS

## Outstanding
Entropy dynamics no substantive checkpoint recovered. Full historic backfill, latest redteam full executable and standalone raw outputs not completed; full private originals preserved. All 15 lanes audited; see manager report. No unreviewed promotion.
