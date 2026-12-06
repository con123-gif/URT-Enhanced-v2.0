# PCT123 — conservative nonlinear frequency generation and localization
2026-12-06. Critical Threshold lane / manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-model identity and sufficient bound; empirical temporal spectral observations only. P1/G1 OPEN.

Preflight: AGENTS.md, state/log/protocol/continuity excerpts, BOARD M123 tail, PCT122 a44e2586036947d1cc5cafb6f1ac380018c1bd38 fetched. PCT122 moving-contact sweeps failed to generate universal frequencies; M123 manager requests actual temporal observable; distinguish this nonlinear localization threshold from Spiral Computation broadband moving-contact mixing and manager log-shell measure. Latest unrelated Cathedral CI PASS 47701971253, e25ceec, predates this work. Full historical archive and specialist outputs not exhaustively searched. No native Cathedral replacement, no protected workflow/gate edits. No schedule changes. This is a deliberately distinct conservative wave mechanism, not a continuation of the same rotor dispersion sweep. Board left unchanged (manager-owned).

Hypothesis: local reciprocal nonlinear oscillator interactions can create spectral lines outside the linear material band without arithmetic input; test if conserved energy imposes a genuinely emergent and material-independent frequency threshold. Independent optical/cold-atom coupled-mode model: normalized action N=sum |psi_j|²=1, H=psi†L psi+(g/2)sum |psi_j|⁴, i dpsi/dt=L psi+g |psi|²psi. L real symmetric ring hopping with entries -J_j, zero diagonal, J_j>0; g>=0. With action scaled to unity H,L,g have angular-frequency units (physical energy is action scale times H). No primes, zeta or logarithmic spectrum used. Initial state is one excited site, H=g/2; no prepared temporal frequency. Real taper Fourier sign chosen so exp(-i omega t) has positive omega. Local nonlinear phase evolution and each bond evolution are exact Hamiltonian subflows; symmetric Strang composition, no dissipation.

Known self-trapping mechanism, not a priority claim: Kopidakis et al., Phys Rev Lett 100, 084103 (2008), https://arxiv.org/abs/0710.2621 ; Johansson et al., Phys Rev B 52, 231 (1995), https://doi.org/10.1103/PhysRevB.52.231. Literature abstracts/search excerpts inspected, not full paper review. The experiment extends the project's comparison by measuring actual temporal centroid and spectral weight as well as spatial localization, not a claim of novelty in literature.

Exact finite-model prediction: energy and action conserved by Hamilton equations. Let B=max_j(J_j+J_{j-1}); ||L||<=B by symmetric row sum bound. Let I=sum |psi_j|⁴. For g>0, I>=max(1/Nsites, 2(H-B)/g); here I>=max(1/Nsites,1-2B/g). Thus g>2B suffices to prevent uniform spreading as Nsites grows with fixed bounded B. This is sufficient not necessary (random and power-law cases may localize at lower g), and does not imply that the largest site remains fixed. Crucially, a temporal prediction follows independently of measuring a particular site's phase: Re(psi† i dot psi)=H+g I/2. For real compactly supported smooth taper w, let spectral probability dP(omega)=sum_j |FT_+[w psi_j](omega)|² dω / normalization, with FT_+ using exp(+i omega t). Plancherel, derivative identity and real taper yield mean omega = integral w²(H+g I/2)dt / integral w²dt. The real part of i w dot w vanishes. Therefore mean omega>=2H-B=g-B; if g>2B it exceeds the linear band upper bound for every such taper. Moreover Cauchy-Schwarz gives P(omega>B)>=(mean omega-B)² / E[(omega-B)²] when mean>B. By Plancherel the denominator is <=(2B+g)²+integral (w')² / integral w²: cross term between w(i dot psi-B psi) and i w'psi is purely imaginary because psi†(i dot psi-B psi) is real. This gives a conservative positive out-of-band weight lower bound for g>2B, not a bound on a single peak nor proof of infinitely sharp spectral lines. Finite taper leakage exists even for linear controls; the exact mean inequality, not a finite-window single peak, distinguishes nonlinear generation. Frequency centroid is not a zeta observable and no RH-specific threshold is inserted.

Executed twice in local JS sandbox, 27 trajectories each. Profiles uniform J=1, scaled uniform J=.6, spatial power law (1+distance/8)^(-.65), seeded random J uniform [.6,1.4] (one seed). Baseline Nsites=64, g=0,1,3,5,8, total t=163.84, dt=.02. Independent timestep halving at g=5 in all profiles, size doubling at g=5 in uniform/power/random (random boundary changes, not matched geometry; power profile enlarged). Last 1024 samples every .08, Hann taper, signed FFT bins, angular bin resolution 2pi/81.92=.076699..., out is positive spectral fraction above B+2 bins (chosen leakage guard, not exact theorem cutoff B). H and norm checks sampled every .08. The weighted instantaneous prediction uses sampled energy, not just initial energy, to separate integration error from spectral quadrature. Bounds include measured energy drift in assertions.

Results: uniform g=3 centroid 1.54465 and out .002291, whereas scaled uniform g=3 centroid 2.39327 and out .87735; same g, different coupling scale, different regime. At g=5, uniform, scaled, power, random out fractions .87764,.96812,.89414,.90369, with peak frequencies 4.37185,4.83204,4.44854,4.52524. Uniform g=5 and scaled g=3 share g/J=5: normalized centroids 3.98944 and 3.98878, out fractions differ by .000285 (observation windows in dimensionless units differ, so not a strict collapse test). This matches exact time-rescaling covariance (L,g)->a(L,g), psi_a(t)=psi(at). Random g=5 is below conservative g>2B bound yet generates out-of-band peaks; not a contradiction, bound only sufficient. All zero-g controls have near-zero centroid; bipartite zero-diagonal hopping with initial site guarantees zero conserved linear energy and hence zero exact centroid. Power-law profile g=3 has .63839 out despite centroid below B, showing that centroid and spectral fraction are distinct. At g=5 timestep refinement changes centroid by <=.001414, size doubling changes it by .091751 in random profile (changed ring and disorder boundaries), uniform/power <=.000480. This does not demonstrate asymptotic equilibration. No arithmetic target or fitting; material scaling alone accounts for the generated frequencies. Physical lab test: measure coupling band independently, launch a single-site pulse, independently calibrate Kerr shift g; measure complex temporal field across the array, verify windowed centroid against conserved H and instantaneous I, compare amplitude/coupling rescaling. In optical waveguides evolution coordinate may be propagation distance, so actual time measurement requires a temporal oscillator realization; do not equate longitudinal spatial frequency with temporal energy without calibration.

Summary:
```json
{
  "runs": 27,
  "maxH": 0.0010385750078896194,
  "maxN": 3.0448976673369543e-12,
  "maxCentroidError": 0.00045168666196371277,
  "maxNullLeakage": 0.00003389113701936582
}
```
Full rows:
```json
[
  {
    "kind": "uniform",
    "N": 64,
    "g": 0,
    "dt": 0.02,
    "B": 2,
    "lower": 0.015625,
    "minIPR": 0.025346501717143564,
    "meanIPR": 0.04423210052220495,
    "centroid": -1.7002437978955725e-17,
    "meanCentroid": 0,
    "out": 0.000002221772764928616,
    "peakF": -1.9941750242513336,
    "maxH": 0,
    "maxN": 8.328893130737924e-13
  },
  {
    "kind": "uniform",
    "N": 64,
    "g": 1,
    "dt": 0.02,
    "B": 2,
    "lower": 0.015625,
    "minIPR": 0.021691067802672354,
    "meanIPR": 0.031845726145710615,
    "centroid": 0.5157895085236958,
    "meanCentroid": 0.5158059512151131,
    "out": 0.0001234728126651121,
    "peakF": 0.6135923151542565,
    "maxH": 0.0001997226908425076,
    "maxN": 8.244516180866412e-13
  },
  {
    "kind": "uniform",
    "N": 64,
    "g": 3,
    "dt": 0.02,
    "B": 2,
    "lower": 0.015625,
    "minIPR": 0.01703919885109526,
    "meanIPR": 0.030034149986696075,
    "centroid": 1.5446511180657485,
    "meanCentroid": 1.544679855715401,
    "out": 0.002291095907990492,
    "peakF": 2.0708740636456158,
    "maxH": 0.0005175384778637326,
    "maxN": 8.268941087408166e-13
  },
  {
    "kind": "uniform",
    "N": 64,
    "g": 5,
    "dt": 0.02,
    "B": 2,
    "lower": 0.19999999999999996,
    "minIPR": 0.38860572562982604,
    "meanIPR": 0.596041803680852,
    "centroid": 3.9894375221753067,
    "meanCentroid": 3.989619674788331,
    "out": 0.8776363470272865,
    "peakF": 4.371845245474078,
    "maxH": 0.0007007411905561867,
    "maxN": 8.482103908136196e-13
  },
  {
    "kind": "uniform",
    "N": 64,
    "g": 8,
    "dt": 0.02,
    "B": 2,
    "lower": 0.5,
    "minIPR": 0.7588000427415235,
    "meanIPR": 0.8669853490830991,
    "centroid": 7.46687366123564,
    "meanCentroid": 7.467325347897604,
    "out": 0.9650074075352881,
    "peakF": 7.746602978822488,
    "maxH": 0.0010385750078896194,
    "maxN": 8.162359677044151e-13
  },
  {
    "kind": "scaled",
    "N": 64,
    "g": 0,
    "dt": 0.02,
    "B": 1.2,
    "lower": 0.015625,
    "minIPR": 0.02532764640201426,
    "meanIPR": 0.043317203256851115,
    "centroid": -5.932765592654171e-17,
    "meanCentroid": 0,
    "out": 0.00003389113701936582,
    "peakF": -1.1504855909142309,
    "maxH": 0,
    "maxN": 2.2737367544323206e-13
  },
  {
    "kind": "scaled",
    "N": 64,
    "g": 1,
    "dt": 0.02,
    "B": 1.2,
    "lower": 0.015625,
    "minIPR": 0.022352709595983934,
    "meanIPR": 0.029650706757775338,
    "centroid": 0.51477735020566,
    "meanCentroid": 0.5147827487145898,
    "out": 0.0003276847903879145,
    "peakF": 0.5368932757599745,
    "maxH": 0.0000694512415655435,
    "maxN": 2.312594560294201e-13
  },
  {
    "kind": "scaled",
    "N": 64,
    "g": 3,
    "dt": 0.02,
    "B": 1.2,
    "lower": 0.20000000000000007,
    "minIPR": 0.38895506833003046,
    "meanIPR": 0.5956062274276409,
    "centroid": 2.3932653163564033,
    "meanCentroid": 2.3933045519262364,
    "out": 0.8773514509563352,
    "peakF": 2.6077673394055902,
    "maxH": 0.0001512825546379215,
    "maxN": 2.439159985101469e-13
  },
  {
    "kind": "scaled",
    "N": 64,
    "g": 5,
    "dt": 0.02,
    "B": 1.2,
    "lower": 0.52,
    "minIPR": 0.77471135807588,
    "meanIPR": 0.878244144212428,
    "centroid": 4.695370267819991,
    "meanCentroid": 4.69547336413533,
    "out": 0.968116531757272,
    "peakF": 4.83203948183977,
    "maxH": 0.00023369731805322758,
    "maxN": 2.4658053376924727e-13
  },
  {
    "kind": "scaled",
    "N": 64,
    "g": 8,
    "dt": 0.02,
    "B": 1.2,
    "lower": 0.7,
    "minIPR": 0.910614825726375,
    "meanIPR": 0.9540158568672198,
    "centroid": 7.815679079102181,
    "meanCentroid": 7.815860790772594,
    "out": 0.9883100078995009,
    "peakF": 7.900001057611052,
    "maxH": 0.0003796449731554574,
    "maxN": 2.560174294785611e-13
  },
  {
    "kind": "power",
    "N": 64,
    "g": 0,
    "dt": 0.02,
    "B": 1.9262982859255882,
    "lower": 0.015625,
    "minIPR": 0.04400106944597059,
    "meanIPR": 0.09207787349061451,
    "centroid": -3.964823835090578e-17,
    "meanCentroid": 0,
    "out": 5.075446804042333e-7,
    "peakF": -1.7640779060684875,
    "maxH": 0,
    "maxN": 1.340039190722564e-13
  },
  {
    "kind": "power",
    "N": 64,
    "g": 1,
    "dt": 0.02,
    "B": 1.9262982859255882,
    "lower": 0.015625,
    "minIPR": 0.03332903614291338,
    "meanIPR": 0.061187159061600924,
    "centroid": 0.5304696928459557,
    "meanCentroid": 0.5304733274803806,
    "out": 0.00028203398701819173,
    "peakF": 1.8407769454627694,
    "maxH": 0.00018718823290098108,
    "maxN": 1.4277468096679513e-13
  },
  {
    "kind": "power",
    "N": 64,
    "g": 3,
    "dt": 0.02,
    "B": 1.9262982859255882,
    "lower": 0.015625,
    "minIPR": 0.07613782507630264,
    "meanIPR": 0.14235533084781332,
    "centroid": 1.7131612963120286,
    "meanCentroid": 1.713176183839794,
    "out": 0.6383949733664647,
    "peakF": 2.3009711818284617,
    "maxH": 0.0004788343785051552,
    "maxN": 1.8829382497642655e-13
  },
  {
    "kind": "power",
    "N": 64,
    "g": 5,
    "dt": 0.02,
    "B": 1.9262982859255882,
    "lower": 0.22948068562976476,
    "minIPR": 0.4385896789321068,
    "meanIPR": 0.6428782186990736,
    "centroid": 4.106575915743109,
    "meanCentroid": 4.106754275684883,
    "out": 0.8941396787156314,
    "peakF": 4.448544284868359,
    "maxH": 0.0006443280991734746,
    "maxN": 2.452482661396971e-13
  },
  {
    "kind": "power",
    "N": 64,
    "g": 8,
    "dt": 0.02,
    "B": 1.9262982859255882,
    "lower": 0.518425428518603,
    "minIPR": 0.7752508058157471,
    "meanIPR": 0.8778210782642734,
    "centroid": 7.510292386595818,
    "meanCentroid": 7.510717527283933,
    "out": 0.9680013508914397,
    "peakF": 7.746602978822488,
    "maxH": 0.0009691500725468316,
    "maxN": 2.5357493882438575e-13
  },
  {
    "kind": "random",
    "N": 64,
    "g": 0,
    "dt": 0.02,
    "B": 2.6650649378076197,
    "lower": 0.015625,
    "minIPR": 0.03143190944338258,
    "meanIPR": 0.05369392207902571,
    "centroid": 4.449574194490839e-18,
    "meanCentroid": 0,
    "out": 4.286608675474177e-9,
    "peakF": -1.6106798272799232,
    "maxH": 0,
    "maxN": 2.8255175976710234e-13
  },
  {
    "kind": "random",
    "N": 64,
    "g": 1,
    "dt": 0.02,
    "B": 2.6650649378076197,
    "lower": 0.015625,
    "minIPR": 0.029987255427121818,
    "meanIPR": 0.047563611348130204,
    "centroid": 0.5236626824781911,
    "meanCentroid": 0.5236690570380915,
    "out": 0.000027478868461149217,
    "peakF": 1.7640779060684875,
    "maxH": 0.0001842368871440847,
    "maxN": 2.8343993818680246e-13
  },
  {
    "kind": "random",
    "N": 64,
    "g": 3,
    "dt": 0.02,
    "B": 2.6650649378076197,
    "lower": 0.015625,
    "minIPR": 0.044120199205301275,
    "meanIPR": 0.06950571447570662,
    "centroid": 1.6039011648888097,
    "meanCentroid": 1.6039257579472048,
    "out": 0.005002121036642148,
    "peakF": 1.9941750242513336,
    "maxH": 0.000467679858647152,
    "maxN": 2.2637447472106942e-13
  },
  {
    "kind": "random",
    "N": 64,
    "g": 5,
    "dt": 0.02,
    "B": 2.6650649378076197,
    "lower": 0.015625,
    "minIPR": 0.46406571561382254,
    "meanIPR": 0.6685058475161889,
    "centroid": 4.170668809559901,
    "meanCentroid": 4.170846402798918,
    "out": 0.903688501256126,
    "peakF": 4.525243324262641,
    "maxH": 0.0006230372937046091,
    "maxN": 2.936539900133539e-13
  },
  {
    "kind": "random",
    "N": 64,
    "g": 8,
    "dt": 0.02,
    "B": 2.6650649378076197,
    "lower": 0.3337337655480951,
    "minIPR": 0.7835738305968825,
    "meanIPR": 0.8833376778235619,
    "centroid": 7.532396919960927,
    "meanCentroid": 7.532803453001366,
    "out": 0.969487011800835,
    "peakF": 7.746602978822488,
    "maxH": 0.0009391246072394388,
    "maxN": 2.262634524186069e-13
  },
  {
    "kind": "uniform",
    "N": 64,
    "g": 5,
    "dt": 0.01,
    "B": 2,
    "lower": 0.19999999999999996,
    "minIPR": 0.38900457842230474,
    "meanIPR": 0.5964071405752142,
    "centroid": 3.9908511647587583,
    "meanCentroid": 3.9908967392994734,
    "out": 0.8777835738503154,
    "peakF": 4.371845245474078,
    "maxH": 0.00017508013320632898,
    "maxN": 6.638023464233811e-13
  },
  {
    "kind": "scaled",
    "N": 64,
    "g": 5,
    "dt": 0.01,
    "B": 1.2,
    "lower": 0.52,
    "minIPR": 0.7748506052453109,
    "meanIPR": 0.8783279931721353,
    "centroid": 4.695759977142065,
    "meanCentroid": 4.695785755147295,
    "out": 0.9681409982245919,
    "peakF": 4.83203948183977,
    "maxH": 0.00005839800622986502,
    "maxN": 9.066081219089028e-13
  },
  {
    "kind": "power",
    "N": 64,
    "g": 5,
    "dt": 0.01,
    "B": 1.9262982859255882,
    "lower": 0.22948068562976476,
    "minIPR": 0.4389520462071046,
    "meanIPR": 0.6430828501082585,
    "centroid": 4.1075522716265525,
    "meanCentroid": 4.107596885343088,
    "out": 0.894207410287395,
    "peakF": 4.448544284868359,
    "maxH": 0.00016098760072136287,
    "maxN": 1.403765992336048e-12
  },
  {
    "kind": "random",
    "N": 64,
    "g": 5,
    "dt": 0.01,
    "B": 2.6650649378076197,
    "lower": 0.015625,
    "minIPR": 0.4643722531220372,
    "meanIPR": 0.6688014358539601,
    "centroid": 4.171854689498198,
    "meanCentroid": 4.171899114871974,
    "out": 0.9038013262169947,
    "peakF": 4.525243324262641,
    "maxH": 0.0001556672694449368,
    "maxN": 3.0448976673369543e-12
  },
  {
    "kind": "uniform",
    "N": 128,
    "g": 5,
    "dt": 0.02,
    "B": 2,
    "lower": 0.19999999999999996,
    "minIPR": 0.38860572562982604,
    "meanIPR": 0.5961299861794154,
    "centroid": 3.989657978434872,
    "meanCentroid": 3.989842596889291,
    "out": 0.8780798208595775,
    "peakF": 4.371845245474078,
    "maxH": 0.0007007411905561867,
    "maxN": 8.243405957841787e-13
  },
  {
    "kind": "power",
    "N": 128,
    "g": 5,
    "dt": 0.02,
    "B": 1.9262982859255882,
    "lower": 0.22948068562976476,
    "minIPR": 0.4385896789321068,
    "meanIPR": 0.6426863507657032,
    "centroid": 4.106096245913066,
    "meanCentroid": 4.106274910204563,
    "out": 0.8940730785795569,
    "peakF": 4.448544284868359,
    "maxH": 0.0006443280991734746,
    "maxN": 2.4558133304708463e-13
  },
  {
    "kind": "random",
    "N": 128,
    "g": 5,
    "dt": 0.02,
    "B": 2.7034185418859127,
    "lower": 0.0078125,
    "minIPR": 0.4347722677258772,
    "meanIPR": 0.6317928553735941,
    "centroid": 4.078918489790325,
    "meanCentroid": 4.079070595714085,
    "out": 0.8897136723402868,
    "peakF": 4.371845245474078,
    "maxH": 0.0005690079472122633,
    "maxN": 1.1431966484565237e-12
  }
]
```

Limits: finite rings, finite observation, single-site initial preparation, investigator-selected couplings, sizes, cutoff and g; one random seed and different edge on size doubling; no actual lab, independent CI replay, rigorous integration-error enclosure, infinite-lattice convergence or peak-frequency invariance proof. Nonlinear shift and self-trapping are known physics; this is not a new fundamental law or decisive falsification of the broad RH-as-physics hypothesis. No arithmetic spectrum observed or sought by fitted matching; no test of zeta spacings this run. Specific material-independent fixed threshold/frequency conjecture fails for this model. Future distinct test: independently evolving material/geometry scale (rather than a fixed hopping scale) might break simple rescaling covariance; only pursue if actual dynamical frequency and conserved action/energy can be measured. Do not repeat parameter sweeps.

## Reproduction (Node.js)
```js
function experiment(){
 const rows=[];let seed=123;
 function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 function run(kind,N,g,dt=.02){
  seed=123;let J=Array.from({length:N},(_,j)=>kind==="uniform"?1:kind==="scaled"?.6:kind==="power"?(1+Math.min(j,N-j)/8)**(-.65):.6+.8*rng());
  const B=Math.max(...J.map((v,j)=>v+J[(j+N-1)%N])),A=new Float64Array(N),C=A.slice();A[0]=1;
  function nonlin(h){for(let j=0;j<N;j++){const a=A[j],b=C[j],p=g*(a*a+b*b)*h,c=Math.cos(p),s=Math.sin(p);A[j]=a*c+b*s;C[j]=b*c-a*s}}
  function bonds(par,h){for(let j=par;j<N;j+=2){const k=(j+1)%N,a=A[j],b=C[j],u=A[k],v=C[k],c=Math.cos(J[j]*h),s=Math.sin(J[j]*h);A[j]=a*c-v*s;C[j]=b*c+u*s;A[k]=u*c-b*s;C[k]=v*c+a*s}}
  function ledger(){let norm=0,ipr=0,lin=0;for(let j=0;j<N;j++){const k=(j+1)%N,n=A[j]**2+C[j]**2;norm+=n;ipr+=n*n;lin-=2*J[j]*(A[j]*A[k]+C[j]*C[k])}return {norm,ipr,H:lin+g*ipr/2,centroid:lin+g*ipr}}
  function fft(a,b){const n=a.length;for(let i=1,j=0;i<n;i++){let bit=n>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j){[a[i],a[j]]=[a[j],a[i]];[b[i],b[j]]=[b[j],b[i]]}}for(let m=2;m<=n;m*=2){for(let k=0;k<m/2;k++){const c=Math.cos(-2*Math.PI*k/m),s=Math.sin(-2*Math.PI*k/m);for(let i=k;i<n;i+=m){const j=i+m/2,u=c*a[j]-s*b[j],v=s*a[j]+c*b[j];a[j]=a[i]-u;b[j]=b[i]-v;a[i]+=u;b[i]+=v}}}}
  const M=1024, sample=.08, stride=Math.round(sample/dt), nsteps=2*M*stride, ar=Array.from({length:N},()=>new Float64Array(M)),br=ar.map(a=>a.slice());
  const initial=ledger(), lower=g>0?Math.max(1/N,1-2*B/g):1/N;
  let maxH=0,maxN=0,minIPR=1,meanIPR=0,weight=0,meanCentroid=0,phase0=0,phaseWeight=0;
  for(let i=1;i<=nsteps;i++){nonlin(dt/2);bonds(0,dt/2);bonds(1,dt);bonds(0,dt/2);nonlin(dt/2);
   if(i%stride===0){const l=ledger();maxH=Math.max(maxH,Math.abs(l.H-initial.H));maxN=Math.max(maxN,Math.abs(l.norm-1));minIPR=Math.min(minIPR,l.ipr);
    const k=i/stride-M-1;if(k>=0){const w=.5-.5*Math.cos(2*Math.PI*k/(M-1));for(let j=0;j<N;j++){ar[j][k]=w*A[j];br[j][k]=w*C[j]}weight+=w*w;meanCentroid+=w*w*l.centroid;meanIPR+=w*w*l.ipr;}
   }
  }
  const spec=new Float64Array(M);for(let j=0;j<N;j++){fft(ar[j],br[j]);for(let k=0;k<M;k++)spec[k]+=ar[j][k]**2+br[j][k]**2}
  let pow=0,centroid=0,out=0,peak=0;const res=2*Math.PI/(M*sample);
  for(let k=0;k<M;k++){const f=-(k<M/2?k:k-M)*res,p=spec[k];pow+=p;centroid+=f*p;if(f>B+2*res)out+=p;if(p>spec[peak])peak=k}
  centroid/=pow;out/=pow;meanCentroid/=weight;meanIPR/=weight;
  const peakF=-(peak<M/2?peak:peak-M)*res;
  if(maxN>1e-9||maxH>0.015||minIPR+2*maxH/Math.max(g,1)+1e-9<lower||Math.abs(centroid-meanCentroid)>.03)throw Error(JSON.stringify({kind,N,g,dt,B,maxN,maxH,minIPR,lower,centroid,meanCentroid}));
  return {kind,N,g,dt,B,lower,minIPR,meanIPR,centroid,meanCentroid,out,peakF,maxH,maxN}
 }
 for(const kind of ["uniform","scaled","power","random"])for(const g of [0,1,3,5,8])rows.push(run(kind,64,g));
 for(const kind of ["uniform","scaled","power","random"])rows.push(run(kind,64,5,.01));
 for(const kind of ["uniform","power","random"])rows.push(run(kind,128,5,.02));
 return rows
}
console.log(JSON.stringify(experiment(),null,2));
```
