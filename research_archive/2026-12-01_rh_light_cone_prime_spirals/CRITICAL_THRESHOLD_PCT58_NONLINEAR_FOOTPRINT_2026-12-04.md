# PCT58 — local nonlinear contact damping: constitutive exponent, not arithmetic threshold

2026-12-04. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped energy inequality and weak-amplitude prediction. P1/G1 OPEN. No notification.

Preflight: root AGENTS 8db0201d, state/log/protocol/continuity headers, board latest M58 (critical threshold lane continuum footprint/unique continuation), PCT52 continuum linear footprint bf1c8727, PCT57 pair dressing ed0effbc, PCT40 collision and main threshold/arithmetic/scattering tails. PCT51 finite-mode local vs coherent bath already studied per PCT52. This is nonlinear *local velocity* damping and small-amplitude observability, not another linear dark-state sweep, prescribed clock or pair recoil. Other auxiliary archives not exhaustively searched. Known nonlinear stabilization literature: https://doi.org/10.1016/j.cam.2016.01.026 and https://doi.org/10.1051/cocv:1998116 (latter identifier not relied upon; see https://www.cambridge.org/core/journals/esaim-control-optimisation-and-calculus-of-variations/article/abs/new-method-to-obtain-decay-rate-estimatesfor-dissipative-systems/AE345808F041E6A415BBA6815F02B06F). No priority claim. Latest unrelated Cathedral summary read but verdict not separately confirmed in this note.

Hypothesis: a finite continuum contact with nonlinear dissipation may generate a critical decay power without imposing a half exponent or a prime spectrum. Test whether changing independently calibrated constitutive law changes the rate while geometry remains fixed.

Model u_tt-u_xx+a(x) f_p(u_t)=0 on periodic length 2pi, f_p(v)=v |v|^(p-1)/(1+|v|^(p-1)), p>1, a>=0 bounded, positive on some open interval. Saturation is in the ratio f/v, not in force; at high speed the law becomes linear. Physical variables x=s/R, t=c t_phys/R, u=U/(R V*/c); V* is independently measurable crossover speed, a_phys=(c/R)a. Dimensionless energy E=int (u_t²+u_x²)/2, physical energy for string linear mass density rho is rho R V*² E. Heat ledger H'=int a u_t f_p(u_t), E+H constant; no reciprocal material heating or radiation field in this phenomenological model. Constant displacement quotient. No forcing, zeta or arithmetic inputs.

Continuum extinction proof: PCT52 period observability on an interval yields T b E(0)<=int_0^T int a v_t² for free wave v with same initial data (b>0, T=2pi, choose subinterval and use spatial translation). Set D=int a u_t f_p(u_t) over this period. Since |f_p(z)|²<=z f_p(z), difference free wave z=v-u has ||z_t(t)||_2<=sqrt(||a||_infty t D). Thus weighted L² triangle bound gives T b E(0)<=2 int a u_t² + ||a||_infty² T² D. Let M=T int a. On |u_t|<=1, u_t f_p>=|u_t|^(p+1)/2; on |u_t|>1, u_t f_p>=u_t²/2. Hölder on low velocities gives int a u_t²<=M^((p-1)/(p+1)) (2D)^(2/(p+1))+2D. Therefore E(0)<=C(D^q+D), q=2/(p+1)<1. Repeat on each period: E_j-E_(j+1)>=c(E_0) E_j^((p+1)/2), since D<=E_0. If E_j>0, convexity of x^(-(p-1)/2) gives E_(j+1)^(-(p-1)/2)-E_j^(-(p-1)/2)>=(p-1)c/2. Hence E(t)<=C'(1+t)^(-2/(p-1)) for finite initial energy (smooth solutions first, then density using globally Lipschitz f and bounded a). Exact upper decay bound, NOT sharp asymptotic exponent or lower bound. No finite-energy dark invariant state beyond zero energy. The guarantee is constitutive-dependent, not a universal half threshold. Width and positive lower bound affect constants.

Independent observable: launch u=0,u_t=A sin(nx) and measure total heat over one free round trip. Riemann invariants r±=u_t±u_x obey opposite characteristic transport with same source -a f((r++r-)/2); square [-A,A]^2 invariant by inward boundary signs, so |u_t|<=A. For smooth solutions difference from free Riemann invariants <=T ||a||_infty A^p. Uniform on the fixed interval, u_t=A sin(nx)cos(nt)+O(A^p). Since z f_p(z)=|z|^(p+1)[1+O(A^(p-1))] on |z|<=A and the derivative of |z|^(p+1) is O(A^p), the exact small-A expansion is D=A^(p+1) I_x I_t+O(A^(2p)), I_x=int a |sin(nx)|^(p+1), I_t=int_0^T |cos(nt)|^(p+1). Valid fixed p,n,profile; I_x,I_t>0 for nonzero contact. Fraction D/E(0) proportional to A^(p-1), since E(0)=pi A²/2. This prediction is separate from the energy upper bound and cannot infer actual asymptotic equality. Prime/composite harmonic status absent in formula. No long-time numerical claim.

Executed local JS method-of-lines, centered differences, RK4 with heat ledger. Compare free *discrete* wave frequency independently from stencil, not fit to trajectory. Width .7, integrated g=.2, smooth compact uniform-weight/power envelope and seeded bin-random contact weights, p=2,3,4,5 and independent amplitudes and modes. Random profile has jumps at bin boundaries; continuum bound needs only bounded a; invariant argument extends by approximation. N=256 and 512 refinement, null g=0. All final programmed assertions passed. Numerical results below, including all rows. Finite mesh may have spurious high-frequency modes; no uniform-in-mesh numerical long-time claim. Numerical runs use physical dissipation, not conservative hidden reservoir. Investigator selected all model laws, widths, amplitudes, modes and controls; no RH or target rate used. No laboratory validation, no independent audit, no fundamental new law or broad decisive falsification.

```json
{
  "rows": [
    {
      "N": 256,
      "p": 2,
      "n": 3,
      "A": 0.04,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.0041078939730115425,
      "pred": 0.004243402476158626,
      "ratio": 0.9680660734143338,
      "err": 2.7896080507442563e-10
    },
    {
      "N": 256,
      "p": 2,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.007962729010414544,
      "pred": 0.008486804952317252,
      "ratio": 0.9382481458160987,
      "err": 2.678426681801083e-10
    },
    {
      "N": 256,
      "p": 2,
      "n": 3,
      "A": 0.16,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.015007009337012512,
      "pred": 0.016973609904634503,
      "ratio": 0.8841377539208659,
      "err": 2.4831086669630096e-10
    },
    {
      "N": 256,
      "p": 2,
      "n": 3,
      "A": 0.04,
      "kind": "power",
      "g": 0.2,
      "frac": 0.006894320511060286,
      "pred": 0.007150795969893203,
      "ratio": 0.9641332992980434,
      "err": 2.7073143043718193e-10
    },
    {
      "N": 256,
      "p": 2,
      "n": 3,
      "A": 0.08,
      "kind": "power",
      "g": 0.2,
      "frac": 0.013313530556642639,
      "pred": 0.014301591939786406,
      "ratio": 0.9309124895113933,
      "err": 2.523126160245247e-10
    },
    {
      "N": 256,
      "p": 2,
      "n": 3,
      "A": 0.16,
      "kind": "power",
      "g": 0.2,
      "frac": 0.024921198621915663,
      "pred": 0.02860318387957281,
      "ratio": 0.8712735871237514,
      "err": 2.204356309699739e-10
    },
    {
      "N": 256,
      "p": 2,
      "n": 3,
      "A": 0.04,
      "kind": "random",
      "g": 0.2,
      "frac": 0.0036359576778813244,
      "pred": 0.003753286409718604,
      "ratio": 0.9687397339213246,
      "err": 2.810865241022549e-10
    },
    {
      "N": 256,
      "p": 2,
      "n": 3,
      "A": 0.08,
      "kind": "random",
      "g": 0.2,
      "frac": 0.007052598023586888,
      "pred": 0.007506572819437208,
      "ratio": 0.9395230277824234,
      "err": 2.732146857768597e-10
    },
    {
      "N": 256,
      "p": 2,
      "n": 3,
      "A": 0.16,
      "kind": "random",
      "g": 0.2,
      "frac": 0.013308145125725805,
      "pred": 0.015013145638874415,
      "ratio": 0.886432826660007,
      "err": 2.6263492402393595e-10
    },
    {
      "N": 256,
      "p": 3,
      "n": 3,
      "A": 0.04,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.00012667855800516854,
      "pred": 0.00012682732702482558,
      "ratio": 0.9988269955446752,
      "err": 2.905815979901787e-10
    },
    {
      "N": 256,
      "p": 3,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.0005049386005745189,
      "pred": 0.0005073093080993023,
      "ratio": 0.9953268992172336,
      "err": 2.8890797603621196e-10
    },
    {
      "N": 256,
      "p": 3,
      "n": 3,
      "A": 0.16,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.001991906972183813,
      "pred": 0.0020292372323972093,
      "ratio": 0.9816037969255585,
      "err": 2.8239553494283555e-10
    },
    {
      "N": 256,
      "p": 3,
      "n": 3,
      "A": 0.04,
      "kind": "power",
      "g": 0.2,
      "frac": 0.00022790966144586235,
      "pred": 0.0002282230740863979,
      "ratio": 0.9986267267593771,
      "err": 2.901322618144771e-10
    },
    {
      "N": 256,
      "p": 3,
      "n": 3,
      "A": 0.08,
      "kind": "power",
      "g": 0.2,
      "frac": 0.0009079011766370097,
      "pred": 0.0009128922963455916,
      "ratio": 0.9945326302691327,
      "err": 2.8712529860488604e-10
    },
    {
      "N": 256,
      "p": 3,
      "n": 3,
      "A": 0.16,
      "kind": "power",
      "g": 0.2,
      "frac": 0.003573176838226717,
      "pred": 0.0036515691853823665,
      "ratio": 0.9785318740585658,
      "err": 2.754834538406554e-10
    },
    {
      "N": 256,
      "p": 3,
      "n": 3,
      "A": 0.04,
      "kind": "random",
      "g": 0.2,
      "frac": 0.00011074580970552553,
      "pred": 0.00011087486612077837,
      "ratio": 0.9988360173971957,
      "err": 2.906530362300944e-10
    },
    {
      "N": 256,
      "p": 3,
      "n": 3,
      "A": 0.08,
      "kind": "random",
      "g": 0.2,
      "frac": 0.00044144294115543923,
      "pred": 0.00044349946448311346,
      "ratio": 0.9953629632223547,
      "err": 2.8920356469557324e-10
    },
    {
      "N": 256,
      "p": 3,
      "n": 3,
      "A": 0.16,
      "kind": "random",
      "g": 0.2,
      "frac": 0.0017416181751688047,
      "pred": 0.0017739978579324538,
      "ratio": 0.9817476201457275,
      "err": 2.8372784086164954e-10
    },
    {
      "N": 256,
      "p": 4,
      "n": 3,
      "A": 0.04,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.000004023200335845847,
      "pred": 0.000004023377522874238,
      "ratio": 0.999955960625772,
      "err": 2.91119282907032e-10
    },
    {
      "N": 256,
      "p": 4,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.00003217568368921759,
      "pred": 0.0000321870201829939,
      "ratio": 0.9996477930012826,
      "err": 2.9095397412964256e-10
    },
    {
      "N": 256,
      "p": 4,
      "n": 3,
      "A": 0.16,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.0002567727661113789,
      "pred": 0.0002574961614639512,
      "ratio": 0.9971906557811987,
      "err": 2.896389238243348e-10
    },
    {
      "N": 256,
      "p": 4,
      "n": 3,
      "A": 0.04,
      "kind": "power",
      "g": 0.2,
      "frac": 0.000007602532659042526,
      "pred": 0.0000076029334218068705,
      "ratio": 0.9999472884027637,
      "err": 2.9109943895149987e-10
    },
    {
      "N": 256,
      "p": 4,
      "n": 3,
      "A": 0.08,
      "kind": "power",
      "g": 0.2,
      "frac": 0.00006079782848750913,
      "pred": 0.000060823467374454964,
      "ratio": 0.999578470481007,
      "err": 2.9078763001544276e-10
    },
    {
      "N": 256,
      "p": 4,
      "n": 3,
      "A": 0.16,
      "kind": "power",
      "g": 0.2,
      "frac": 0.000484952605222312,
      "pred": 0.0004865877389956397,
      "ratio": 0.996639591090596,
      "err": 2.883019588898741e-10
    },
    {
      "N": 256,
      "p": 4,
      "n": 3,
      "A": 0.04,
      "kind": "random",
      "g": 0.2,
      "frac": 0.00000351525108892632,
      "pred": 0.000003515408407776785,
      "ratio": 0.9999552487699246,
      "err": 2.911234242542735e-10
    },
    {
      "N": 256,
      "p": 4,
      "n": 3,
      "A": 0.08,
      "kind": "random",
      "g": 0.2,
      "frac": 0.000028113202054784633,
      "pred": 0.00002812326726221428,
      "ratio": 0.9996421039086318,
      "err": 2.909783045446863e-10
    },
    {
      "N": 256,
      "p": 4,
      "n": 3,
      "A": 0.16,
      "kind": "random",
      "g": 0.2,
      "frac": 0.00022434391721936562,
      "pred": 0.00022498613809771424,
      "ratio": 0.9971455091243456,
      "err": 2.8983391225695487e-10
    },
    {
      "N": 256,
      "p": 5,
      "n": 3,
      "A": 0.04,
      "kind": "uniform",
      "g": 0.2,
      "frac": 1.32847502427485e-7,
      "pred": 1.3284772677472525e-7,
      "ratio": 0.9999983112451699,
      "err": 2.9114309565367056e-10
    },
    {
      "N": 256,
      "p": 5,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.0000021255059925726514,
      "pred": 0.000002125563628395604,
      "ratio": 0.9999728844518306,
      "err": 2.9112773815765006e-10
    },
    {
      "N": 256,
      "p": 5,
      "n": 3,
      "A": 0.16,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.00003399426746505092,
      "pred": 0.000034009018054329664,
      "ratio": 0.9995662741789493,
      "err": 2.9089547759985653e-10
    },
    {
      "N": 256,
      "p": 5,
      "n": 3,
      "A": 0.04,
      "kind": "power",
      "g": 0.2,
      "frac": 2.607789899461915e-7,
      "pred": 2.6077952522482823e-7,
      "ratio": 0.9999979473900942,
      "err": 2.911420603168602e-10
    },
    {
      "N": 256,
      "p": 5,
      "n": 3,
      "A": 0.08,
      "kind": "power",
      "g": 0.2,
      "frac": 0.000004172334975590706,
      "pred": 0.000004172472403597252,
      "ratio": 0.9999670631718434,
      "err": 2.911130708861698e-10
    },
    {
      "N": 256,
      "p": 5,
      "n": 3,
      "A": 0.16,
      "kind": "power",
      "g": 0.2,
      "frac": 0.00006672439194628594,
      "pred": 0.00006675955845755603,
      "ratio": 0.9994732363112852,
      "err": 2.906563147966606e-10
    },
    {
      "N": 256,
      "p": 5,
      "n": 3,
      "A": 0.04,
      "kind": "random",
      "g": 0.2,
      "frac": 1.1689469957443613e-7,
      "pred": 1.1689490500109606e-7,
      "ratio": 0.9999982426380352,
      "err": 2.911422328729953e-10
    },
    {
      "N": 256,
      "p": 5,
      "n": 3,
      "A": 0.08,
      "kind": "random",
      "g": 0.2,
      "frac": 0.0000018702657123675264,
      "pred": 0.000001870318480017537,
      "ratio": 0.9999717868103349,
      "err": 2.9113049905581103e-10
    },
    {
      "N": 256,
      "p": 5,
      "n": 3,
      "A": 0.16,
      "kind": "random",
      "g": 0.2,
      "frac": 0.00002991159139740979,
      "pred": 0.000029925095680280592,
      "ratio": 0.9995487305031507,
      "err": 2.909261925918976e-10
    },
    {
      "N": 256,
      "p": 2,
      "n": 2,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.0037654470339115874,
      "pred": 0.003962890388623587,
      "ratio": 0.9501769326553148,
      "err": 2.3456763331928485e-11
    },
    {
      "N": 256,
      "p": 2,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.007962729010414544,
      "pred": 0.008486804952317252,
      "ratio": 0.9382481458160987,
      "err": 2.678426681801083e-10
    },
    {
      "N": 256,
      "p": 2,
      "n": 5,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.011270239405876459,
      "pred": 0.012075304797369898,
      "ratio": 0.9333296007841732,
      "err": 5.948636872027187e-9
    },
    {
      "N": 256,
      "p": 3,
      "n": 2,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.00019595210566227285,
      "pred": 0.00019658815396011753,
      "ratio": 0.9967645644712971,
      "err": 2.541130667377621e-11
    },
    {
      "N": 256,
      "p": 3,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.0005049386005745189,
      "pred": 0.0005073093080993023,
      "ratio": 0.9953268992172336,
      "err": 2.8890797603621196e-10
    },
    {
      "N": 256,
      "p": 3,
      "n": 5,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.0007534064723459447,
      "pred": 0.0007573463707622151,
      "ratio": 0.9947977589008512,
      "err": 6.1976364102585205e-9
    },
    {
      "N": 256,
      "p": 4,
      "n": 2,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.000010544718704492003,
      "pred": 0.000010547011975447016,
      "ratio": 0.9997825667629513,
      "err": 2.5568505312817728e-11
    },
    {
      "N": 256,
      "p": 4,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.00003217568368921759,
      "pred": 0.0000321870201829939,
      "ratio": 0.9996477930012826,
      "err": 2.9095397412964256e-10
    },
    {
      "N": 256,
      "p": 4,
      "n": 5,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.00004978994564060202,
      "pred": 0.00004980976144898875,
      "ratio": 0.9996021701808987,
      "err": 6.222473622670945e-9
    },
    {
      "N": 256,
      "p": 5,
      "n": 2,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 5.976462515779366e-7,
      "pred": 5.976553459075135e-7,
      "ratio": 0.9999847833209572,
      "err": 2.5579031237056512e-11
    },
    {
      "N": 256,
      "p": 5,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.0000021255059925726514,
      "pred": 0.000002125563628395604,
      "ratio": 0.9999728844518306,
      "err": 2.9112773815765006e-10
    },
    {
      "N": 256,
      "p": 5,
      "n": 5,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.0000033823520651009046,
      "pred": 0.0000033824564473021636,
      "ratio": 0.9999691401196482,
      "err": 6.224626260455844e-9
    },
    {
      "N": 512,
      "p": 2,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.007964520040307455,
      "pred": 0.00848874802648079,
      "ratio": 0.9382443695421282,
      "err": 7.685305143393126e-12
    },
    {
      "N": 512,
      "p": 3,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.0005050809791278645,
      "pred": 0.0005074526028328796,
      "ratio": 0.9953264133600351,
      "err": 8.96981301279495e-12
    },
    {
      "N": 512,
      "p": 4,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.000032186298127155144,
      "pred": 0.00003219764015055111,
      "ratio": 0.9996477374322177,
      "err": 9.09491621071493e-12
    },
    {
      "N": 512,
      "p": 5,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0.2,
      "frac": 0.0000021262996267501692,
      "pred": 0.0000021263573067441528,
      "ratio": 0.9999728737998076,
      "err": 9.107167696304334e-12
    },
    {
      "N": 256,
      "p": 2,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0,
      "frac": 0,
      "pred": 0,
      "ratio": null,
      "err": 2.911439584343459e-10
    },
    {
      "N": 256,
      "p": 5,
      "n": 3,
      "A": 0.08,
      "kind": "uniform",
      "g": 0,
      "frac": 0,
      "pred": 0,
      "ratio": null,
      "err": 2.911439584343459e-10
    }
  ],
  "slopes": [
    {
      "p": 2,
      "kind": "uniform",
      "slope": 0.9548640149076233
    },
    {
      "p": 2,
      "kind": "power",
      "slope": 0.949412928907617
    },
    {
      "p": 2,
      "kind": "random",
      "slope": 0.9558194060422288
    },
    {
      "p": 3,
      "kind": "uniform",
      "slope": 1.9949356197504802
    },
    {
      "p": 3,
      "kind": "power",
      "slope": 1.994073187385068
    },
    {
      "p": 3,
      "kind": "random",
      "slope": 1.994974861436276
    },
    {
      "p": 4,
      "kind": "uniform",
      "slope": 2.9995553199914466
    },
    {
      "p": 4,
      "kind": "power",
      "slope": 2.999467782007429
    },
    {
      "p": 4,
      "kind": "random",
      "slope": 2.9995481364870233
    },
    {
      "p": 5,
      "kind": "uniform",
      "slope": 3.9999633163630186
    },
    {
      "p": 5,
      "kind": "power",
      "slope": 3.9999554427119675
    },
    {
      "p": 5,
      "kind": "random",
      "slope": 3.99996183173661
    }
  ],
  "maxLedger": 6.224626260455844e-9,
  "maxSmall": 0.03586670070195663,
  "maxSlope": 0.05058707109238303,
  "refinement": 0.00037324663350990495,
  "coeff": [
    0.6864710634574294,
    0.8357558559626341,
    0.3050005817785859,
    0.8822393789887428,
    0.4911656154319644
  ]
}
```

Exact executed code (Node-compatible):
```javascript
function experiment(){
 const pi=Math.PI,T=2*pi,g=.2,w=.7;
 let seed=581204;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const coeff=Array.from({length:5},()=>.3+.8*rnd());
 let rows=[],maxLedger=0;
 function run(N,p,n,A,kind,g){
  let h=T/N,dt=T/Math.ceil(T/(.22*h)),steps=Math.round(T/dt);
  const x=Array.from({length:N},(_,i)=>i*h>pi?i*h-T:i*h);
  let a=x.map(z=>{let y=Math.abs(z)/w;if(y>=1)return 0;let b=(1-y*y)**2;return b*(kind==="power"?(.1+y*y):kind==="random"?coeff[Math.min(4,Math.floor(y*5))]:1)});
  let total=h*a.reduce((s,z)=>s+z,0);a=a.map(z=>g*z/total);
  let u=new Float64Array(N),v=Float64Array.from(x,z=>A*Math.sin(n*z)),heat=0;
  const E=()=>{let s=0;for(let i=0;i<N;i++)s+=v[i]**2+((u[(i+1)%N]-u[i])/h)**2;return h*s/2};
  const E0=E(),om=2*Math.sin(n*h/2)/h;
  const f=z=>{let b=Math.abs(z)**(p-1);return z*b/(1+b)};
  function rhs(u,v){let b=new Float64Array(N),q=0;for(let i=0;i<N;i++){let d=a[i]*f(v[i]);b[i]=(u[(i+1)%N]+u[(i+N-1)%N]-2*u[i])/(h*h)-d;q+=d*v[i]}return [v,b,h*q]}
  const add=(a,b,d)=>Float64Array.from(a,(z,i)=>z+d*b[i]);
  let err=0;
  for(let j=0;j<steps;j++){
   let [u1,v1,q1]=rhs(u,v),[u2,v2,q2]=rhs(add(u,u1,dt/2),add(v,v1,dt/2)),[u3,v3,q3]=rhs(add(u,u2,dt/2),add(v,v2,dt/2)),[u4,v4,q4]=rhs(add(u,u3,dt),add(v,v3,dt));
   for(let i=0;i<N;i++){u[i]+=dt*(u1[i]+2*u2[i]+2*u3[i]+u4[i])/6;v[i]+=dt*(v1[i]+2*v2[i]+2*v3[i]+v4[i])/6}
   heat+=dt*(q1+2*q2+2*q3+q4)/6;
   if(j%100===0||j===steps-1)err=Math.max(err,Math.abs(E()+heat-E0)/E0)
  }
  let spatial=h*x.reduce((s,z,i)=>s+a[i]*Math.abs(Math.sin(n*z))**(p+1),0),temporal=0;
  for(let j=0;j<4096;j++)temporal+=Math.abs(Math.cos(om*T*(j+.5)/4096))**(p+1)*T/4096;
  let pred=A**(p+1)*spatial*temporal;
  maxLedger=Math.max(maxLedger,err);
  return {N,p,n,A,kind,g,frac:heat/E0,pred:pred/E0,ratio:g?heat/pred:null,err}
 }
 for(let p of [2,3,4,5])for(let kind of ["uniform","power","random"])for(let A of [.04,.08,.16])rows.push(run(256,p,3,A,kind,g));
 for(let p of [2,3,4,5])for(let n of [2,3,5])rows.push(run(256,p,n,.08,"uniform",g));
 for(let p of [2,3,4,5])rows.push(run(512,p,3,.08,"uniform",g));
 for(let p of [2,5])rows.push(run(256,p,3,.08,"uniform",0));
 let slopes=[];for(let p of [2,3,4,5])for(let kind of ["uniform","power","random"]){let a=rows.filter(r=>r.p===p&&r.kind===kind&&r.n===3&&r.N===256&&r.g===g).slice(0,3);slopes.push({p,kind,slope:Math.log(a[1].frac/a[0].frac)/Math.log(2)})}
 let refinement=Math.max(...[2,3,4,5].map(p=>{let a=rows.find(r=>r.p===p&&r.kind==="uniform"&&r.n===3&&r.A===.08&&r.N===256),b=rows.find(r=>r.p===p&&r.N===512);return Math.abs(a.frac/b.frac-1)}));
 let maxSmall=Math.max(...rows.filter(r=>r.A===.04).map(r=>Math.abs(r.ratio-1)));
 let maxSlope=Math.max(...slopes.map(r=>Math.abs(r.slope-(r.p-1))));
 if(maxLedger>1e-5||maxSmall>.06||maxSlope>.08||refinement>.025||rows.filter(r=>r.g===0).some(r=>r.frac!==0))throw Error(JSON.stringify({maxLedger,maxSmall,maxSlope,refinement}));
 return {rows,slopes,maxLedger,maxSmall,maxSlope,refinement,coeff};
}
console.log(JSON.stringify(experiment(),null,2));
```

Lab discriminator: calibrate force-versus-velocity, contact footprint and crossover speed independently; excite same harmonic and geometry at two sufficiently small velocity amplitudes. Heat fraction doubles by 2^(p-1) per amplitude doubling, up to finite-amplitude correction; compare p and contact types, wave-off and g=0 controls. Prime/composite modes differ through spatial overlap only. No claimed arithmetic emergent mechanism.

Manager handoff / RESUME HERE: audit continuum period inequality and invariant-square expansion, finite-time/long-time distinction. Retire passive local damping exponent as universal arithmetic selector; no more generic exponent sweeps. If assigned a new distinct physical mechanism, require a microscopic bath generating the constitutive law independently, not choosing p to match RH. Previous evidence and schedules preserved.
