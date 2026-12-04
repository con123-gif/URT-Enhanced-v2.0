# SC62 — Autonomous resonant reflection can confine a wave, but cannot populate its exact trapped mode from radiation

2026-12-04. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact linear model; P1/G1 OPEN, independent audit pending. No claim of a new fundamental law.

Preflight: AGENTS.md, continuity 61459cfd, state cb6b54a1, research log 8b070977, protocol ca67d897, BOARD latest M59 tail, SC61 commit bac1f6e67f50654ee314a04ac890ab9d0fc419c7 full note, main SPIRAL_COMPUTATION b5cf0ec0, SPIRAL_INTERACTIONS 63cdcb79, SCATTERING 9a87e999, CONE_ENERGY 66f5f61a. Peer main files searched for BIC/Fabry/Fano/compact mode/side coupling; no matching results. Auxiliary peer records and full historical transcripts not exhaustively recovered. SC61 used prescribed reflectivity; here reflection arises from independently evolving material displacement. Static attachment positions are a new assumption, not freely moving reflectors. Manager requests autonomous mixing/confinement and radiative work ledger; do not duplicate branching escape lane. All prior records, physical gates, workflows, board and schedules unchanged.

## Exact reciprocal system

Infinite 1D nearest-neighbor mass-spring lattice (unit mass and spring), two side oscillators v_j of masses m_j>0 attached by springs K_j>0 at sites a=0,b=L. Unit time sqrt(M/k_s), displacement unit U, energy k_s U^2, spacing d; physical frequencies multiply sqrt(k_s/M). The Hamiltonian is the sum of chain kinetic energy, bond energy, and side energies (m_j vdot_j^2 + K_j(v_j-u_at)^2)/2. Chain equation uddot_i=u_(i+1)+u_(i-1)-2u_i+sum_j delta_(i,at_j)K_j(v_j-u_i). Side equation m_j vddot_j=-K_j(v_j-u_at). Forces are reciprocal, energy conserved, no external radiation drive or prescribed reflectivity. Fixed ends are used only at remote numerical boundaries.

For harmonic motion exp(-i omega t), free chain dispersion omega^2=4 sin^2(k/2), 0<k<pi. At a single attachment eliminate v=K u/(K-m omega^2) away from its resonance. Effective positive-signed force D u with D=K m omega^2/(K-m omega^2), leading to chain recurrence u_(i+1)+u_(i-1)-2cos(k)u_i+D delta_(i,at)u_i=0. For incoming amplitude 1 from the left, continuity and the junction equation give r=-D/(2i sin(k)+D), transmission 1+r. Hence reflection intensity D^2/(4 sin^2(k)+D^2), plus transmission intensity 1. At omega^2=K/m in the band, the side equation requires u_at=0 and reflection is exactly -1, transmission zero. This is an autonomous *linear material* response rather than specified optical reflectivity; the springs/masses and geometry remain chosen.

### Exact necessary and sufficient in-band compact confinement condition
On the infinite chain any square summable eigenmode with frequency strictly in the band must vanish on both exterior half-lines (free solutions are linear combinations of exp(+-ikj), no square summable nonzero combination). Recurrence at the adjacent exterior sites forces u_0=u_L=0. The segment solution is u_j=A sin(kj), 0<j<L, and a nontrivial solution requires kL=n*pi, 1<=n<L. Both near-end amplitudes are nonzero. Endpoint junction forces require v_Lft=-A sin(k)/K_Lft and v_Rgt=-A sin(k(L-1))/K_Rgt. Their nonzero displacement with zero endpoint chain displacement forces K_Lft/m_Lft=K_Rgt/m_Rgt=omega^2. Conversely these formulas give an exact compact eigenvector for every positive mass ratio at matched frequency. Thus for this two-attachment model there is no in-band compact mode at unequal attachment resonance frequencies. This does not exclude out-of-band localized eigenmodes. One matched resonance yields exactly one such in-band frequency, not an independently generated hierarchy. In particular neither phi nor any arithmetic constant is selected.

### Exact loading obstruction
Let B denote this compact eigenvector mass-normalized with inner product sum chain coordinates plus sum m_j side coordinates. The stiffness operator is self-adjoint in that inner product after multiplication by inverse mass, and B satisfies A B=omega^2 B. For any finite-energy square summable displacement/velocity data, its modal coordinate c=<B,U> satisfies cddot=-omega^2 c by self-adjointness (for general finite-energy data the compact support allows the same finite summation). E_B=(cdot^2+omega^2 c^2)/2 is separately conserved. This also holds on the finite chain with Dirichlet endpoints lying outside the compact support. An incident packet initially disjoint from that support, with side oscillators at rest, gives c=cdot=0 identically, even when the packet excites large transient cavity intensity. A local oscillator displacement v_left=1, all other data zero, yields E_B/H0 = m_left times B_left^2 when K_left=m_left omega^2; it does not acquire more B-mode energy through continued radiation interactions. For a matched preparation, all positive total energy can be confined, but this mode is not an attracting state or passively loaded storage mode. In a detuned model the same B projection is only a diagnostic, no longer an invariant. No conclusion about full late-time aperture energy: out-of-band modes and finite-duration scattering remain possible.

For aperture [l,r] including both attachments, take all site kinetic energies and only internal bond energies plus both side energies. Differentiation gives exactly dH_ap/dt = udot_l (u_(l-1)-u_l)+udot_r (u_(r+1)-u_r). This measures actual boundary work, not a prescribed escape coefficient. No logarithmic spectrum is produced by the linear static system: B has an ordinary harmonic frequency. Log reparametrization is not a physical mode-generation mechanism.

Discriminating laboratory prediction: independently measure chain dispersion, spacing L and both bare attachment frequencies. Matched conditions predict zero in-band radiation for a correctly prepared internal standing mode and zero exact mode loading from a remote incoming packet; detuning destroys the compact eigenvector. Measure projection onto the calibrated eigenvector using simultaneous chain and side displacement/velocity measurements, plus aperture boundary power. Contrast this projection with transient aperture energy. Vary the mass ratio with spring constants adjusted to retain measured bare frequencies as a positive control; this is deliberate resonance preparation, not automatic selection. The conservation constraint is independent of the golden ratio. Friction, finite travel time, disorder, and nonlinear coupling can invalidate the ideal model. Real mechanical BICs and Fabry-Perot BICs are established phenomena; see https://doi.org/10.1103/PhysRevA.32.3231 , https://doi.org/10.1088/1361-6633/abefb9 and https://pmc.ncbi.nlm.nih.gov/articles/PMC9674641/ . No claim of literature novelty.

## Executed certificate (JS sandbox)
26 trajectories, twice executed, 641 sites, L=12, mode n=3, duration 180, dt .05 and .025 except four randomized controls. Golden and nongolden mass ratios, matched-mode, remote compact packet, local excitation, detuning, power-law detuning size and random phases/masses. Identical matched bare frequency is an explicitly engineered positive control; all dimensionless model parameters and preparations investigator-selected, no target arithmetic inputs except golden control. Four random phases are seeded descriptive controls, not statistical inference. All assertions completed both times. Max sampled total energy relative error 0.0005518791776911725, aperture work error / initial energy 0.0007281816848617728, guard displacement 1.3741255682043567e-17, max tuned modal-energy drift / initial energy 0.0003661033469816166, maximum final aperture fraction step-refinement discrepancy 0.00015440448912351634. Guard displacement is a finite-time indicator, not a rigorous continuum or infinite-domain error certificate. Time integration is velocity Verlet; work uses trapezoidal quadrature each step. The approximate packet is compactly supported, not exactly one-way; exact loading result does not require one-way preparation. The power-law controls apply to detuning magnitude, not an emergent temporal power-law process. No actual prime/zero spectrum comparison was run because this model has just one compact in-band mode. No CI or physical experiment claimed.

At refined step the exact-mode preparations retain 0.999981819 of initial energy inside the aperture (numerical oscillatory error); remote packets have peak aperture fractions ~0.4806 but final exact-mode projection below 4e-31 of total energy, as predicted. Local preparation retains 0.17434 or 0.17003 in exact mode, not the entire aperture energy. 8% detuning reduces the final aperture fraction to 0.82903 and 0.76719 respectively, but these finite-time differences are not evidence of a golden advantage and do not establish late decay rates. Full receipt:

~~~json
{
  "N": 641,
  "L": 12,
  "k": 0.7853981633974483,
  "w": 0.7653668647301796,
  "T": 180,
  "trajectories": 26,
  "ref": 0.00015440448912351634,
  "maxE": 0.0005518791776911725,
  "maxWork": 0.0007281816848617728,
  "maxGuard": 1.3741255682043567e-17,
  "maxTunedModalDrift": 0.0003661033469816166,
  "rows": [
    {
      "name": "golden-mode",
      "m": [
        1,
        1.618033988749895
      ],
      "rat": [
        1,
        1
      ],
      "prep": "mode",
      "dt": 0.05,
      "phase": 0,
      "M0": 1,
      "A0": 1,
      "finalM": 0.9999291098175491,
      "finalA": 0.9999291098175493,
      "peakA": 1,
      "maxE": 0.00036610334698128355,
      "maxWork": 0.00036610334698128355,
      "maxMode": 0.0003661033469810615,
      "maxGuard": 8.68449313083092e-108,
      "res": 4.163336342344337e-16
    },
    {
      "name": "golden-mode",
      "m": [
        1,
        1.618033988749895
      ],
      "rat": [
        1,
        1
      ],
      "prep": "mode",
      "dt": 0.025,
      "phase": 0,
      "M0": 1,
      "A0": 1,
      "finalM": 0.9999818190926558,
      "finalA": 0.9999818190926558,
      "peakA": 1,
      "maxE": 0.00009152780604082533,
      "maxWork": 0.00009152780604082533,
      "maxMode": 0.00009152780604060329,
      "maxGuard": 1.380197329285695e-108,
      "res": 4.163336342344337e-16
    },
    {
      "name": "nongolden-mode",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1
      ],
      "prep": "mode",
      "dt": 0.05,
      "phase": 0,
      "M0": 1,
      "A0": 1,
      "finalM": 0.9999291098175539,
      "finalA": 0.9999291098175541,
      "peakA": 1,
      "maxE": 0.00036610334698128355,
      "maxWork": 0.00036610334698128355,
      "maxMode": 0.0003661033469816166,
      "maxGuard": 2.9470189174281472e-108,
      "res": 3.885780586188048e-16
    },
    {
      "name": "nongolden-mode",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1
      ],
      "prep": "mode",
      "dt": 0.025,
      "phase": 0,
      "M0": 1,
      "A0": 1,
      "finalM": 0.9999818190926473,
      "finalA": 0.9999818190926472,
      "peakA": 1,
      "maxE": 0.00009152780605237165,
      "maxWork": 0.00009152780605237165,
      "maxMode": 0.0000915278060525937,
      "maxGuard": 2.904432399882918e-107,
      "res": 3.885780586188048e-16
    },
    {
      "name": "golden-packet",
      "m": [
        1,
        1.618033988749895
      ],
      "rat": [
        1,
        1
      ],
      "prep": "packet",
      "dt": 0.05,
      "phase": 0.2,
      "M0": 0,
      "A0": 0,
      "finalM": 7.538003370147826e-32,
      "finalA": 0.00010365146430813251,
      "peakA": 0.4805835601023945,
      "maxE": 0.00017870084681426146,
      "maxWork": 0.00012066158966589358,
      "maxMode": 8.1253496771851e-32,
      "maxGuard": 1.3289041923278844e-17,
      "res": 0.07212306116773642
    },
    {
      "name": "golden-packet",
      "m": [
        1,
        1.618033988749895
      ],
      "rat": [
        1,
        1
      ],
      "prep": "packet",
      "dt": 0.025,
      "phase": 0.2,
      "M0": 0,
      "A0": 0,
      "finalM": 2.3310047250250289e-32,
      "finalA": 0.0001036595939305694,
      "peakA": 0.4806357425123308,
      "maxE": 0.00004461997120264183,
      "maxWork": 0.000030139984462385083,
      "maxMode": 1.4618765193563226e-31,
      "maxGuard": 1.3741255682043567e-17,
      "res": 0.07212306116773642
    },
    {
      "name": "nongolden-packet",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1
      ],
      "prep": "packet",
      "dt": 0.05,
      "phase": 0.2,
      "M0": 0,
      "A0": 0,
      "finalM": 2.011896015596482e-31,
      "finalA": 0.00010075907628395166,
      "peakA": 0.4805443472974116,
      "maxE": 0.00017857227213380344,
      "maxWork": 0.00012053744591117299,
      "maxMode": 2.336829735230437e-31,
      "maxGuard": 1.3289041923278844e-17,
      "res": 0.07212306116773642
    },
    {
      "name": "nongolden-packet",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1
      ],
      "prep": "packet",
      "dt": 0.025,
      "phase": 0.2,
      "M0": 0,
      "A0": 0,
      "finalM": 3.2262535980916045e-31,
      "finalA": 0.00010076545716780492,
      "peakA": 0.4805936081325609,
      "maxE": 0.00004458760396230943,
      "maxWork": 0.000030108697904485116,
      "maxMode": 3.4136010163385613e-31,
      "maxGuard": 1.3741255682043567e-17,
      "res": 0.07212306116773642
    },
    {
      "name": "golden-local",
      "m": [
        1,
        1.618033988749895
      ],
      "rat": [
        1,
        1
      ],
      "prep": "local",
      "dt": 0.05,
      "phase": 0,
      "M0": 0.17434411324476237,
      "A0": 1,
      "finalM": 0.17433175395876507,
      "finalA": 0.23445157348822485,
      "peakA": 1,
      "maxE": 0.0005518791776911725,
      "maxWork": 0.0007275436568298099,
      "maxMode": 0.00006382796338577634,
      "maxGuard": 2.2133971298159929e-91,
      "res": 0.585786437626905
    },
    {
      "name": "golden-local",
      "m": [
        1,
        1.618033988749895
      ],
      "rat": [
        1,
        1
      ],
      "prep": "local",
      "dt": 0.025,
      "phase": 0,
      "M0": 0.17434411324476237,
      "A0": 1,
      "finalM": 0.17434094351059312,
      "finalA": 0.23431137215237718,
      "peakA": 1,
      "maxE": 0.00013799274846326703,
      "maxWork": 0.000182174403716151,
      "maxMode": 0.000015957334182387095,
      "maxGuard": 3.029868207487215e-91,
      "res": 0.585786437626905
    },
    {
      "name": "nongolden-local",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1
      ],
      "prep": "local",
      "dt": 0.05,
      "phase": 0,
      "M0": 0.17003599264046695,
      "A0": 1,
      "finalM": 0.17002393875792718,
      "finalA": 0.2296919729791996,
      "peakA": 1,
      "maxE": 0.0005518791776911725,
      "maxWork": 0.0007281816848617728,
      "maxMode": 0.00006225074601270975,
      "maxGuard": 2.2133971298159929e-91,
      "res": 0.585786437626905
    },
    {
      "name": "nongolden-local",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1
      ],
      "prep": "local",
      "dt": 0.025,
      "phase": 0,
      "M0": 0.17003599264046695,
      "A0": 1,
      "finalM": 0.17003290123183912,
      "finalA": 0.2295432516667675,
      "peakA": 1,
      "maxE": 0.00013799274846326703,
      "maxWork": 0.00018229109748890693,
      "maxMode": 0.00001556302135485854,
      "maxGuard": 3.029868207487215e-91,
      "res": 0.585786437626905
    },
    {
      "name": "golden-detune",
      "m": [
        1,
        1.618033988749895
      ],
      "rat": [
        1,
        1.08
      ],
      "prep": "mode",
      "dt": 0.05,
      "phase": 0,
      "M0": 0.9823861138583272,
      "A0": 1,
      "finalM": 0.8156400559774007,
      "finalA": 0.8289417345341867,
      "peakA": 1,
      "maxE": 0.00037288362669751773,
      "maxWork": 0.00037396114765572003,
      "maxMode": 0.1703040872336432,
      "maxGuard": 1.1271648950956019e-100,
      "res": 0.04070017517230082
    },
    {
      "name": "golden-detune",
      "m": [
        1,
        1.618033988749895
      ],
      "rat": [
        1,
        1.08
      ],
      "prep": "mode",
      "dt": 0.025,
      "phase": 0,
      "M0": 0.9823861138583272,
      "A0": 1,
      "finalM": 0.8156343428885776,
      "finalA": 0.8290323672927326,
      "peakA": 1,
      "maxE": 0.00009322001872325014,
      "maxWork": 0.00009351240639361713,
      "maxMode": 0.17027348549914822,
      "maxGuard": 1.6013680710929137e-100,
      "res": 0.04070017517230082
    },
    {
      "name": "nongolden-detune",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1.08
      ],
      "prep": "mode",
      "dt": 0.05,
      "phase": 0,
      "M0": 0.9788581661397076,
      "A0": 1,
      "finalM": 0.7547834641467183,
      "finalA": 0.767032529235685,
      "peakA": 1,
      "maxE": 0.00037402138960496156,
      "maxWork": 0.0003756375055319061,
      "maxMode": 0.23099622773794604,
      "maxGuard": 1.1323384869483884e-100,
      "res": 0.04019416999805944
    },
    {
      "name": "nongolden-detune",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1.08
      ],
      "prep": "mode",
      "dt": 0.025,
      "phase": 0,
      "M0": 0.9788581661397076,
      "A0": 1,
      "finalM": 0.7548346000383748,
      "finalA": 0.7671869337248085,
      "peakA": 1,
      "maxE": 0.00009350456924284156,
      "maxWork": 0.00009390091653968535,
      "maxMode": 0.23099574564826497,
      "maxGuard": 1.6088332971629567e-100,
      "res": 0.04019416999805944
    },
    {
      "name": "power-detune-0.5",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1.0565685424949238
      ],
      "prep": "mode",
      "dt": 0.05,
      "phase": 0,
      "M0": 0.9851242539844237,
      "A0": 1,
      "finalM": 0.8552960320481577,
      "finalA": 0.8681903326376832,
      "peakA": 1,
      "maxE": 0.00037143412145113075,
      "maxWork": 0.0003723251759360918,
      "maxMode": 0.13122198316546174,
      "maxGuard": 7.9647805121377e-101,
      "res": 0.028101397663224864
    },
    {
      "name": "power-detune-0.5",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1.0565685424949238
      ],
      "prep": "mode",
      "dt": 0.025,
      "phase": 0,
      "M0": 0.9851242539844237,
      "A0": 1,
      "finalM": 0.8552916165370776,
      "finalA": 0.8682540717365086,
      "peakA": 1,
      "maxE": 0.00009285793602609171,
      "maxWork": 0.00009305951519715527,
      "maxMode": 0.13209382818469384,
      "maxGuard": 1.1316729280242099e-100,
      "res": 0.028101397663224864
    },
    {
      "name": "power-detune-1",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1.04
      ],
      "prep": "mode",
      "dt": 0.05,
      "phase": 0,
      "M0": 0.9895194503561573,
      "A0": 1,
      "finalM": 0.9179350218361925,
      "finalA": 0.9288250575937819,
      "peakA": 1,
      "maxE": 0.0003696600974872899,
      "maxWork": 0.000370089873351985,
      "maxMode": 0.07158442851996483,
      "maxGuard": 5.610244971586211e-101,
      "res": 0.019710602595202215
    },
    {
      "name": "power-detune-1",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1.04
      ],
      "prep": "mode",
      "dt": 0.025,
      "phase": 0,
      "M0": 0.9895194503561573,
      "A0": 1,
      "finalM": 0.9179261612544489,
      "finalA": 0.9288422036738991,
      "peakA": 1,
      "maxE": 0.00009241450174346522,
      "maxWork": 0.00009253211767389774,
      "maxMode": 0.07173579786832607,
      "maxGuard": 7.971454805822415e-101,
      "res": 0.019710602595202215
    },
    {
      "name": "power-detune-2",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1.02
      ],
      "prep": "mode",
      "dt": 0.05,
      "phase": 0,
      "M0": 0.9947834965103995,
      "A0": 1,
      "finalM": 0.9751538323979123,
      "finalA": 0.9807445065226309,
      "peakA": 1,
      "maxE": 0.00036757048042868057,
      "maxWork": 0.0003681170585351813,
      "maxMode": 0.019629664112487233,
      "maxGuard": 2.791647819882516e-101,
      "res": 0.009758680696644234
    },
    {
      "name": "power-detune-2",
      "m": [
        1,
        1.31
      ],
      "rat": [
        1,
        1.02
      ],
      "prep": "mode",
      "dt": 0.025,
      "phase": 0,
      "M0": 0.9947834965103995,
      "A0": 1,
      "finalM": 0.9751647418119886,
      "finalA": 0.9807489806749597,
      "peakA": 1,
      "maxE": 0.00009189212855165163,
      "maxWork": 0.00009202854366479121,
      "maxMode": 0.0196187546984109,
      "maxGuard": 3.966676148896257e-101,
      "res": 0.009758680696644234
    },
    {
      "name": "random-phase-0",
      "m": [
        1.5881487315520646,
        1.4562410783022643
      ],
      "rat": [
        1,
        1
      ],
      "prep": "phase",
      "dt": 0.05,
      "phase": 2.1183402269504135,
      "M0": 0.02272977017063059,
      "A0": 1,
      "finalM": 0.022726840086953606,
      "finalA": 0.058906431070351296,
      "peakA": 1.000069083113944,
      "maxE": 0.00016299272029107748,
      "maxWork": 0.00013530146791746085,
      "maxMode": 0.000007866300908924984,
      "maxGuard": 9.922112597223341e-92,
      "res": 0.4843148460018761
    },
    {
      "name": "random-phase-1",
      "m": [
        1.1059484973549845,
        1.5114141834899784
      ],
      "rat": [
        1,
        1
      ],
      "prep": "phase",
      "dt": 0.05,
      "phase": 3.7905517184368476,
      "M0": 0.06742759112284495,
      "A0": 1,
      "finalM": 0.0674312058501646,
      "finalA": 0.10032785014350588,
      "peakA": 1.000032669476665,
      "maxE": 0.00009910986629502183,
      "maxWork": 0.00020598886190104082,
      "maxMode": 0.00002098908015266132,
      "maxGuard": 2.3351072815098958e-91,
      "res": 0.5161504344457266
    },
    {
      "name": "random-phase-2",
      "m": [
        1.0178602488711477,
        1.219606625288725
      ],
      "rat": [
        1,
        1
      ],
      "prep": "phase",
      "dt": 0.05,
      "phase": 2.4097043981805104,
      "M0": 0.008239581525183977,
      "A0": 1,
      "finalM": 0.008238289164585633,
      "finalA": 0.041589381737967716,
      "peakA": 1,
      "maxE": 0.00017505750142754462,
      "maxWork": 0.0002782165365607936,
      "maxMode": 0.0000018446085676294272,
      "maxGuard": 1.269950040465779e-91,
      "res": 0.4435576903325
    },
    {
      "name": "random-phase-3",
      "m": [
        1.4526276256889106,
        1.587504211999476
      ],
      "rat": [
        1,
        1
      ],
      "prep": "phase",
      "dt": 0.05,
      "phase": 5.005600152984093,
      "M0": 0.1983507162021979,
      "A0": 1,
      "finalM": 0.19835595169963544,
      "finalA": 0.23779647547058957,
      "peakA": 1.0000478819605694,
      "maxE": 0.00013918255101152965,
      "maxWork": 0.00018207712767204232,
      "maxMode": 0.00007111627948611088,
      "maxGuard": 9.919013400916224e-93,
      "res": 0.5130259773209472
    }
  ]
}
~~~

Standalone reproduction:
~~~javascript
function experiment(){
 const assert=(b,m)=>{if(!b)throw Error(m)}, phi=(1+Math.sqrt(5))/2;
 const N=641,a=310,L=12,b=a+L,k=3*Math.PI/L,w=2*Math.sin(k/2),T=180;
 let seed=621204;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 function run(name,m,rat,prep,dt,phase=0){
  const K=m.map((v,i)=>v*w*w*rat[i]**2),u=new Float64Array(N),p=new Float64Array(N),f=new Float64Array(N),v=[0,0],q=[0,0],g=[0,0],at=[a,b],l=a-2,r=b+2;
  const B=new Float64Array(N),C=[-Math.sin(k)/(m[0]*w*w),-Math.sin(k*(L-1))/(m[1]*w*w)];
  for(let j=1;j<L;j++)B[a+j]=Math.sin(k*j);
  let norm=C.reduce((s,x,i)=>s+m[i]*x*x,0);for(let x of B)norm+=x*x;
  for(let j=0;j<N;j++)B[j]/=Math.sqrt(norm);for(let i=0;i<2;i++)C[i]/=Math.sqrt(norm);
  if(prep==="mode"){u.set(B);v[0]=C[0];v[1]=C[1]}
  if(prep==="local"){v[0]=1}
  if(prep==="phase"){v[0]=Math.cos(phase);q[0]=w*Math.sin(phase);v[1]=Math.cos(2*phase+.4);q[1]=w*Math.sin(2*phase+.4)}
  if(prep==="packet"){for(let j=a-95;j<=a-35;j++){let x=j-(a-65),env=(.5+.5*Math.cos(Math.PI*x/30));u[j]=env*Math.cos(k*x+phase);p[j]=w*env*Math.sin(k*x+phase)}}
  function forces(){for(let j=0;j<N;j++)f[j]=(j?u[j-1]:0)+(j+1<N?u[j+1]:0)-2*u[j];for(let i=0;i<2;i++){let F=K[i]*(v[i]-u[at[i]]);f[at[i]]+=F;g[i]=-F/m[i]}}
  function energy(lo,hi){let E=0;for(let j=lo;j<=hi;j++){E+=.5*p[j]**2;if(j<hi)E+=.5*(u[j+1]-u[j])**2}if(lo===0)E+=.5*u[0]**2;if(hi===N-1)E+=.5*u[N-1]**2;for(let i=0;i<2;i++)if(at[i]>=lo&&at[i]<=hi)E+=.5*(m[i]*q[i]**2+K[i]*(v[i]-u[at[i]])**2);return E}
  function modal(){let x=0,y=0;for(let j=a+1;j<b;j++){x+=B[j]*u[j];y+=B[j]*p[j]}for(let i=0;i<2;i++){x+=m[i]*C[i]*v[i];y+=m[i]*C[i]*q[i]}return .5*(y*y+w*w*x*x)}
  function flux(){return p[l]*(u[l-1]-u[l])+p[r]*(u[r+1]-u[r])}
  const H0=energy(0,N-1),M0=modal()/H0,A0=energy(l,r)/H0;
  forces();let res=0;for(let j=0;j<N;j++)res=Math.max(res,Math.abs(f[j]+w*w*u[j]));for(let i=0;i<2;i++)res=Math.max(res,Math.abs(g[i]+w*w*v[i]));
  let last=flux(),int=0,maxE=0,maxWork=0,maxMode=0,maxGuard=0,peakA=A0;
  for(let s=1;s<=Math.round(T/dt);s++){
   for(let j=0;j<N;j++){p[j]+=.5*dt*f[j];u[j]+=dt*p[j]}for(let i=0;i<2;i++){q[i]+=.5*dt*g[i];v[i]+=dt*q[i]}
   forces();for(let j=0;j<N;j++)p[j]+=.5*dt*f[j];for(let i=0;i<2;i++)q[i]+=.5*dt*g[i];
   let now=flux();int+=dt*(last+now)/2;last=now;
   if(s%20===0||s===Math.round(T/dt)){
    let A=energy(l,r)/H0;maxE=Math.max(maxE,Math.abs(energy(0,N-1)/H0-1));maxWork=Math.max(maxWork,Math.abs(A-A0-int/H0));maxMode=Math.max(maxMode,Math.abs(modal()/H0-M0));peakA=Math.max(peakA,A);
    maxGuard=Math.max(maxGuard,Math.abs(u[0]),Math.abs(u[N-1]));
   }
  }
  let out={name,m,rat,prep,dt,phase,M0,A0,finalM:modal()/H0,finalA:energy(l,r)/H0,peakA,maxE,maxWork,maxMode,maxGuard,res};
  assert(maxE<.002&&maxWork<.003&&maxGuard<1e-9,"ledger "+JSON.stringify(out));
  if(rat.every(x=>x===1)){assert(maxMode<.001,"mode projection "+JSON.stringify(out));if(prep==="mode")assert(res<1e-12&&out.finalA>.999,"compact mode");if(prep==="packet")assert(M0===0&&out.finalM<1e-22,"no loading")}
  return out;
 }
 let specs=[["golden-mode",[1,phi],[1,1],"mode",0],["nongolden-mode",[1,1.31],[1,1],"mode",0],["golden-packet",[1,phi],[1,1],"packet",.2],["nongolden-packet",[1,1.31],[1,1],"packet",.2],["golden-local",[1,phi],[1,1],"local",0],["nongolden-local",[1,1.31],[1,1],"local",0],["golden-detune",[1,phi],[1,1.08],"mode",0],["nongolden-detune",[1,1.31],[1,1.08],"mode",0]];
 for(let a of [.5,1,2])specs.push(["power-detune-"+a,[1,1.31],[1,1+.08*(.5**a)],"mode",0]);
 for(let i=0;i<4;i++)specs.push(["random-phase-"+i,[.8+.8*rnd(),.8+.8*rnd()],[1,1],"phase",2*Math.PI*rnd()]);
 let rows=[];for(let [name,m,rat,prep,phase] of specs){rows.push(run(name,m,rat,prep,.05,phase));if(!name.startsWith("random"))rows.push(run(name,m,rat,prep,.025,phase))}
 let ref=0;for(let i=0;i<rows.length-1;i++)if(rows[i].name===rows[i+1].name)ref=Math.max(ref,Math.abs(rows[i].finalA-rows[i+1].finalA));
 assert(ref<.006,"refinement "+ref);
 return {N,L,k,w,T,trajectories:rows.length,ref,maxE:Math.max(...rows.map(x=>x.maxE)),maxWork:Math.max(...rows.map(x=>x.maxWork)),maxGuard:Math.max(...rows.map(x=>x.maxGuard)),maxTunedModalDrift:Math.max(...rows.filter(x=>x.rat.every(y=>y===1)).map(x=>x.maxMode)),rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

RESUME HERE / manager handoff: audit mass-weighted projection and exact in-band necessity, not just retained aperture energy. Static linear lossless confinement can exist without prescribed reflectivity, but cannot autonomously accumulate energy in the exact isolated spectral component from a remote wave; it requires internal overlap or symmetry-breaking interactions. Next distinct step: a positive-energy local nonlinear spring interaction with an initially unexcited exact compact mode, derive which nonlinear forcing terms can populate it and measure reciprocal energy/escape, distinguishing symmetry-protected invariant subspaces from finite-duration conversion. First check other lanes. No RH proof, no arithmetic-specific law and no substantial new fundamental discovery notification.