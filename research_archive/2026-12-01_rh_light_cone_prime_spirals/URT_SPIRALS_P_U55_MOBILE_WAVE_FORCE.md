# P-U55 — Mobile wave-coupled resonators: phase-dependent force and ground-state obstruction
2026-12-04. Manager handoff. P1/G1 OPEN. Resume P-U54 commit 127e8d2a1975bf49d1c682df7cb1344da1dcf203: fixed resonator logarithmic spectral marginality, at most two bound modes. Here translational degrees of freedom are autonomous. Read root AGENTS, leading state/log/protocol/continuity, CI summary PASS 47291201509 (unrelated), BOARD e2cadbe7, URT_SPIRALS, SPIRAL_INTERACTIONS, SPIRAL_COMPUTATION. Local AGENTS absent. Auxiliary recent records not exhaustively reviewed. Independent physics directive supersedes Cathedral queue; one additive note with embedded certificate. No old files or schedules changed.

## Physical hypothesis and exact restricted obstruction
Can the dynamical wave-mediated interaction generate a preferred separation independently? Use mass-normalized harmonic internal resonators, mobile centers X_i, mass M, and a real massive scalar field in 2D. Periodic square side L, Fourier modes k=2pi(a,b)/L, a,b=-K..K, conjugacy u_-k=conj(u_k). Gaussian form factor w_k=exp(-sigma²|k|²/2)/L. Units c=1, inverse field mass mu=1 sets length, its inverse sets time; energies in the chosen coordinate normalization. The chosen model has no primes, golden ratio, pitch or arithmetic amplitudes. Hamiltonian H= sum_i [|P_i|²/(2M)+(b_i²+Omega² q_i²)/2] + sum_k [|v_k|²+(mu²+|k|²)|u_k|²]/2 + g sum_i q_i sum_k w_k Re(u_k exp(i k·X_i)). Use both k signs with real-field constraint. Velocity Verlet uses the analytic gradients of this same H, with translation forces reciprocal to the field. Conserved total momentum P_total=sum_i P_i+sum_k k Im(conj(v_k)u_k), checked in mobile runs. Finite Fourier truncation and Gaussian source smearing mean this is not an exact relativistic light-cone model; particles nonrelativistic. No external forcing, no damping.

Complete the square in u. Remaining internal potential matrix is Omega² I - g² G, with G_ij=sum w_k² cos(k·(X_i-X_j))/(mu²+|k|²). Since ||G||<=2 sum w_k²/(mu²+|k|²), a strictly positive margin Omega²-2g² sum w_k²/(mu²+|k|²)>0 suffices globally, not just at a chosen separation. Checked for each configuration. Then all ground states have q,u,v,b,P=0, with arbitrary particle locations. Consequently a ground-state selection principle based on this positive quadratic field coupling cannot select a unique separation or a golden spiral. This result is exact for the stated model and does not exclude excited-state self-organization, additional interactions, quantum effects or other field theories.

For fixed R along x and parity s=±1, bound eigenvalue lambda=mu²-delta satisfies Omega²-mu²+delta=g² G_s(delta,R), where G_s=sum_k w²(1+s cos(kx R))/(|k|²+delta). For a positive root below gap, d omega/dR=-g² partial_R G_s/[2 omega (1+g² sum w²(1+s cos)/(k²+delta)²)]. In a mode with q(0)=(1,s)/sqrt(2), field initialized from the eigenvector and velocities zero, normalized action I=omega[1+g² sum w²(1+s cos)/(k²+delta)²]/2. Exact time-average force on the right center held fixed is -I d omega/dR=g² partial_R G_s/4; initial force is twice the average. For moving particles this is only an adiabatic approximation, not assumed in integration. Direct test: mobile centers initially at rest. The two parity modes are deliberately prepared, not spontaneous; separate zero-field runs prepare equal bare oscillator energies and varying relative phase, including a seeded draw and balanced quadrature phases. No preferred phase assumed.

Controls: no coupling, exact zero-energy ground, two masses, R=4 or 5, source width, timestep halving, box enlargement at fixed maximum wavenumber, four seeded random phases and four deterministic phase controls, and three generic instantaneous algebraic forces F=F0(R0/R)^p, matched only at initial separation (different energy law, no radiation; stopped at R<.5). The latter are qualitative controls not equivalent physical systems. All chosen parameters dimensionless, not derived from nature. No spiral angular momentum was initialized or detected, and the reflection-symmetric pure parity setup cannot test orbital spiral formation. Random phases do not constitute a statistically large ensemble. No direct RH/golden spiral interaction or zeta comparison because no hierarchy emerges here. No empirical validation. No claim of literature novelty or RH proof. Restricted exact obstruction plus independently executed physical simulation, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit pending. No substantial new fundamental discovery; no notification.

## Numerical receipt
```json
{
  "rows": [
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 40,
        "init": "mode",
        "phase": 0,
        "fixed": true
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7765157444420226,
      "firstF": -0.02285907069740703,
      "meanEarlyF": -0.011420611235701658,
      "minR": 4,
      "maxR": 4,
      "finalR": 4,
      "maxE": 0.0004361962090613079,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7765157444420226,
      "firstF": -0.02285907069740703,
      "meanEarlyF": -0.01385978407610838,
      "minR": 0.3824398159201453,
      "maxR": 4,
      "finalR": 0.3824398159201453,
      "maxE": 0.0004323648231100972,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.025,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7765157444420226,
      "firstF": -0.02285907069740703,
      "meanEarlyF": -0.013873955292410188,
      "minR": 0.38240677204832113,
      "maxR": 4,
      "finalR": 0.38240677204832113,
      "maxE": 0.00010809888621055597,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 48,
        "dt": 0.05,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7765157444420226,
      "firstF": -0.02285907069740703,
      "meanEarlyF": -0.011911345205248527,
      "minR": 3.363435649759301,
      "maxR": 4,
      "finalR": 3.363435649759301,
      "maxE": 0.0004337998200433276,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": -1,
        "M": 12,
        "dt": 0.05,
        "T": 40,
        "init": "mode",
        "phase": 0,
        "fixed": true
      },
      "mode": {
        "delta": 0.22264807452847413,
        "omega": 0.8816756350674129,
        "Z": 0.5432105251730036,
        "derivative": -0.017710985717394965,
        "force": 0.014373197734967353
      },
      "stability": 0.6456483100619218,
      "E0": 0.7155162588426924,
      "firstF": 0.028746395469934825,
      "meanEarlyF": 0.014371511063477982,
      "minR": 4,
      "maxR": 4,
      "finalR": 4,
      "maxE": 0.000485509901918521,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": -1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.22264807452847413,
        "omega": 0.8816756350674129,
        "Z": 0.5432105251730036,
        "derivative": -0.017710985717394965,
        "force": 0.014373197734967353
      },
      "stability": 0.6456483100619218,
      "E0": 0.7155162588426924,
      "firstF": 0.028746395469934825,
      "meanEarlyF": 0.011481940061895145,
      "minR": 4,
      "maxR": 6.268577961532819,
      "finalR": 6.268577961532819,
      "maxE": 0.00048243404605559056,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": -1,
        "M": 12,
        "dt": 0.025,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.22264807452847413,
        "omega": 0.8816756350674129,
        "Z": 0.5432105251730036,
        "derivative": -0.017710985717394965,
        "force": 0.014373197734967353
      },
      "stability": 0.6456483100619218,
      "E0": 0.7155162588426924,
      "firstF": 0.028746395469934825,
      "meanEarlyF": 0.011487769441365136,
      "minR": 4,
      "maxR": 6.268572294778371,
      "finalR": 6.268572294778371,
      "maxE": 0.00012135007112784375,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": -1,
        "M": 48,
        "dt": 0.05,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.22264807452847413,
        "omega": 0.8816756350674129,
        "Z": 0.5432105251730036,
        "derivative": -0.017710985717394965,
        "force": 0.014373197734967353
      },
      "stability": 0.6456483100619218,
      "E0": 0.7155162588426924,
      "firstF": 0.028746395469934825,
      "meanEarlyF": 0.0134857341513647,
      "minR": 4,
      "maxR": 4.68612283733678,
      "finalR": 4.68612283733678,
      "maxE": 0.00048469692976802224,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 0,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "random",
        "phase": 1.2,
        "fixed": false
      },
      "mode": null,
      "stability": 1.5,
      "E0": 0.7499999999999999,
      "firstF": 0,
      "meanEarlyF": 0,
      "minR": 4,
      "maxR": 4,
      "finalR": 4,
      "maxE": 0.00023108776490262295,
      "maxP": 0,
      "phaseError": 0.7986205813150129
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "ground",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0,
      "firstF": 0,
      "meanEarlyF": 0,
      "minR": 4,
      "maxR": 4,
      "finalR": 4,
      "maxE": 0,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "random",
        "phase": 3.23492753363647,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7499999999999999,
      "firstF": 0,
      "meanEarlyF": 0.0036036598018558785,
      "minR": 3.9934762800061168,
      "maxR": 4.699719652868238,
      "finalR": 4.699719652868238,
      "maxE": 0.001102846240439881,
      "maxP": 3.0808015268024884e-16,
      "phaseError": 1.1965418713960325
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "random",
        "phase": 4.826155844762669,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7499999999999998,
      "firstF": 0,
      "meanEarlyF": 0.0016037780999719753,
      "minR": 3.999460928598598,
      "maxR": 4.325765163171374,
      "finalR": 4.325765163171374,
      "maxE": 0.00026380509966283944,
      "maxP": 4.572278201166432e-16,
      "phaseError": 0.918970585599076
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "random",
        "phase": 5.063603469443615,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7499999999999999,
      "firstF": 0,
      "meanEarlyF": 0.0010576161824658935,
      "minR": 3.999999955152262,
      "maxR": 4.2232083849874185,
      "finalR": 4.2232083849874185,
      "maxE": 0.00042830892122417796,
      "maxP": 3.830492264650211e-16,
      "phaseError": 0.8062790824853925
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "random",
        "phase": 5.082512696494536,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7499999999999998,
      "firstF": 0,
      "meanEarlyF": 0.0010140584040969592,
      "minR": 3.999999968494068,
      "maxR": 4.21497442093006,
      "finalR": 4.21497442093006,
      "maxE": 0.00044266531028158706,
      "maxP": 2.884167041866915e-16,
      "phaseError": 0.7970765354108258
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 5,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.2864035935812679,
        "omega": 0.8447463562624773,
        "Z": 0.4545295694635913,
        "derivative": 0.006553998551257113,
        "force": -0.006090325874351594
      },
      "stability": 0.6456483100619218,
      "E0": 0.7849834800196586,
      "firstF": -0.012180651748703206,
      "meanEarlyF": -0.006538336991103356,
      "minR": 3.5501294139529764,
      "maxR": 5,
      "finalR": 3.5501294139529764,
      "maxE": 0.0004452738888471616,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 5,
        "g": 2.1,
        "sign": -1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.24460075103026946,
        "omega": 0.8691370714506029,
        "Z": 0.5215168073478765,
        "derivative": -0.008571337894752278,
        "force": 0.007142308178084554
      },
      "stability": 0.6456483100619218,
      "E0": 0.7242328898384311,
      "firstF": 0.014284616356169086,
      "meanEarlyF": 0.0063013140415685565,
      "minR": 5,
      "maxR": 6.272316093954105,
      "finalR": 6.272316093954105,
      "maxE": 0.0004711985102022927,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.7,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.2465540094809755,
        "omega": 0.8680126672572379,
        "Z": 0.39809893618760295,
        "derivative": 0.012833259930681816,
        "force": -0.01399078365884798
      },
      "stability": 0.8445699320507958,
      "E0": 0.9463049534048092,
      "firstF": -0.027981567317695983,
      "meanEarlyF": -0.017198655613985866,
      "minR": 0.03655418775049142,
      "maxR": 4,
      "finalR": 0.40995667724341417,
      "maxE": 0.00046863684094735535,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.7,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": -1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.1468735201034766,
        "omega": 0.9236484612104994,
        "Z": 0.4924207831437677,
        "derivative": -0.020373829271789563,
        "force": 0.019107901920500034
      },
      "stability": 0.8445699320507958,
      "E0": 0.8662575881240181,
      "firstF": 0.03821580384100005,
      "meanEarlyF": 0.014951216513428681,
      "minR": 4,
      "maxR": 6.887255315080201,
      "finalR": 6.887255315080201,
      "maxE": 0.0005306165518640378,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 40,
        "K": 30,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016869743580364,
        "omega": 0.8356512583859153,
        "Z": 0.44964418362791886,
        "derivative": 0.012299749479374266,
        "force": -0.011429371828343186
      },
      "stability": 0.6456505579092422,
      "E0": 0.7765173564658118,
      "firstF": -0.022858743656686425,
      "meanEarlyF": -0.013860068158835295,
      "minR": 0.3823904922925851,
      "maxR": 4,
      "finalR": 0.3823904922925851,
      "maxE": 0.0004323650082969951,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 40,
        "K": 30,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": -1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "mode",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.22264793182350184,
        "omega": 0.8816757159956818,
        "Z": 0.5432076616564963,
        "derivative": -0.017710722563739113,
        "force": 0.01437306126129344
      },
      "stability": 0.6456505579092422,
      "E0": 0.7155201620370929,
      "firstF": 0.02874612252258709,
      "meanEarlyF": 0.011481797537614783,
      "minR": 4,
      "maxR": 6.268566319840365,
      "finalR": 6.268566319840365,
      "maxE": 0.00048243427859859543,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "random",
        "phase": 0,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7499999999999998,
      "firstF": 0,
      "meanEarlyF": -0.000612431543434003,
      "minR": 3.874605219657321,
      "maxR": 4.034495572583622,
      "finalR": 3.874605219657321,
      "maxE": 0.0011107127184761074,
      "maxP": 0,
      "phaseError": 0
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "random",
        "phase": 1.5707963267948966,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7499999999999998,
      "firstF": 0,
      "meanEarlyF": 0.0019605536591805546,
      "minR": 3.9990420162684415,
      "maxR": 4.333915165616025,
      "finalR": 4.333915165616025,
      "maxE": 0.0002481842163245911,
      "maxP": 4.620646385385339e-16,
      "phaseError": 0.9296003272305156
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "random",
        "phase": 3.141592653589793,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7499999999999998,
      "firstF": 0,
      "meanEarlyF": 0.003605782102410399,
      "minR": 3.99325941961625,
      "maxR": 4.698911588442421,
      "finalR": 4.698911588442421,
      "maxE": 0.0011144774254430172,
      "maxP": 7.865387932654078e-17,
      "phaseError": 1.1611425024736555
    },
    {
      "o": {
        "L": 32,
        "K": 24,
        "sigma": 0.55,
        "mu": 1,
        "R": 4,
        "g": 2.1,
        "sign": 1,
        "M": 12,
        "dt": 0.05,
        "T": 50,
        "init": "random",
        "phase": 4.71238898038469,
        "fixed": false
      },
      "mode": {
        "delta": 0.3016877874286815,
        "omega": 0.8356507718965611,
        "Z": 0.44964459353821845,
        "derivative": 0.012299943825899154,
        "force": -0.011429535348703498
      },
      "stability": 0.6456483100619218,
      "E0": 0.7499999999999998,
      "firstF": 0,
      "meanEarlyF": 0.0018575490672727735,
      "minR": 3.998999672344282,
      "maxR": 4.373157471241562,
      "finalR": 4.373157471241562,
      "maxE": 0.00022466620700830245,
      "maxP": 5.417347175139457e-16,
      "phaseError": 0.9875086047657873
    }
  ],
  "algebraic": [
    {
      "sign": 1,
      "power": 1,
      "finalR": 1.2667439317078606
    },
    {
      "sign": 1,
      "power": 2,
      "stoppedAt": 49.925000000000004,
      "finalR": 0.4932528621277456
    },
    {
      "sign": 1,
      "power": 3,
      "stoppedAt": 45.475,
      "finalR": 0.4926783289579309
    },
    {
      "sign": -1,
      "power": 1,
      "finalR": 6.710462435510644
    },
    {
      "sign": -1,
      "power": 2,
      "finalR": 6.493475172284066
    },
    {
      "sign": -1,
      "power": 3,
      "finalR": 6.32102288955978
    }
  ]
}
```

## Reproduction
Extract JavaScript block as p_u55.js and run node p_u55.js. Executed in JS tool sandbox. No Cathedral CI replay claimed. First exploratory execution used the same equations and the first 20 wave configurations; final execution adds global stability checks and balanced phase controls.

```javascript
function experiment(){
 const PI=Math.PI;
 function model(L,K,sigma,mu){
  let kx=[],ky=[],w=[],om2=[];
  for(let a=-K;a<=K;a++)for(let b=-K;b<=K;b++){let x=2*PI*a/L,y=2*PI*b/L,k2=x*x+y*y;kx.push(x);ky.push(y);w.push(Math.exp(-sigma*sigma*k2/2)/L);om2.push(mu*mu+k2);}
  return {L,K,sigma,mu,kx,ky,w,om2,n:w.length};
 }
 function bound(m,R,g,sign,Omega2){
  const {kx,w,om2,mu,n}=m,D=Omega2-mu*mu;
  function G(d){let v=0,b=0,dr=0;for(let j=0;j<n;j++){let z=om2[j]-mu*mu+d,a=w[j]**2,c=1+sign*Math.cos(kx[j]*R);v+=a*c/z;b+=a*c/z**2;dr-=a*sign*kx[j]*Math.sin(kx[j]*R)/z;}return [v,b,dr];}
  let lo=1e-10,hi=mu*mu;
  if(g*g*G(lo)[0]-D-lo<=0)return null;
  if(g*g*G(hi)[0]-D-hi>=0)throw Error("unstable branch");
  for(let i=0;i<60;i++){let d=(lo+hi)/2;if(g*g*G(d)[0]-D-d>0)lo=d;else hi=d;}
  let delta=(lo+hi)/2,omega=Math.sqrt(mu*mu-delta),[v,b,dr]=G(delta);
  return {delta,omega,Z:1/(1+g*g*b),derivative:-g*g*dr/(2*omega*(1+g*g*b)),force:g*g*dr/4};
 }
 function run(o){
  let {L=32,K=24,sigma=.55,mu=1,R=4,g=2.1,sign=1,M=12,dt=.05,T=50,init="mode",phase=0,fixed=false}=o;
  const Omega2=1.5,m=model(L,K,sigma,mu),{kx,ky,w,om2,n}=m;
  let stability=Omega2-2*g*g*w.reduce((s,v,j)=>s+v*v/om2[j],0);
  if(!(stability>0))throw Error("global stability");
  let x=[-R/2,0,R/2,0],p=[0,0,0,0],q=[1/Math.sqrt(2),sign/Math.sqrt(2)],b=[0,0];
  let ur=new Float64Array(n),ui=new Float64Array(n),vr=new Float64Array(n),vi=new Float64Array(n),fr=new Float64Array(n),fi=new Float64Array(n);
  let F=[0,0,0,0],B=[0,0],mode=g?bound(m,R,g,sign,Omega2):null;
  if(init==="mode"){
   if(!mode)throw Error("missing bound mode");
   for(let j=0;j<n;j++){let h0=kx[j]*x[0],h1=kx[j]*x[2],a=-g*w[j]/(om2[j]-mode.omega**2);ur[j]=a*(q[0]*Math.cos(h0)+q[1]*Math.cos(h1));ui[j]=-a*(q[0]*Math.sin(h0)+q[1]*Math.sin(h1));}
  }else if(init==="random"){q[1]=Math.cos(phase)/Math.sqrt(2);b[1]=Math.sqrt(Omega2)*Math.sin(phase)/Math.sqrt(2);}
  else if(init==="ground"){q=[0,0];b=[0,0];}
  function force(){
   F.fill(0);B[0]=-Omega2*q[0];B[1]=-Omega2*q[1];let coupling=0;
   for(let j=0;j<n;j++){
    let h0=kx[j]*x[0]+ky[j]*x[1],h1=kx[j]*x[2]+ky[j]*x[3],c0=Math.cos(h0),s0=Math.sin(h0),c1=Math.cos(h1),s1=Math.sin(h1),a=g*w[j],r=ur[j],i=ui[j];
    let u0=r*c0-i*s0,u1=r*c1-i*s1,t0=a*q[0]*(r*s0+i*c0),t1=a*q[1]*(r*s1+i*c1);
    fr[j]=-om2[j]*r-a*(q[0]*c0+q[1]*c1);fi[j]=-om2[j]*i+a*(q[0]*s0+q[1]*s1);
    B[0]-=a*u0;B[1]-=a*u1;F[0]+=kx[j]*t0;F[1]+=ky[j]*t0;F[2]+=kx[j]*t1;F[3]+=ky[j]*t1;coupling+=a*(q[0]*u0+q[1]*u1);
   }return coupling;
  }
  function ledger(coupling){
   let e=coupling+.5*(b[0]**2+b[1]**2+Omega2*(q[0]**2+q[1]**2)),px=p[0]+p[2],py=p[1]+p[3];
   for(let j=0;j<4;j++)e+=p[j]**2/(2*M);
   for(let j=0;j<n;j++){e+=.5*(vr[j]**2+vi[j]**2+om2[j]*(ur[j]**2+ui[j]**2));let z=vr[j]*ui[j]-vi[j]*ur[j];px+=kx[j]*z;py+=ky[j]*z;}
   return [e,px,py];
  }
  let cp=force(),[E0,Px0,Py0]=ledger(cp),maxE=0,maxP=0,minR=R,maxR=R,firstF=F[2],finalR=R,forceSum=0,forceCount=0,phaseError=0;
  const period=mode?2*PI/mode.omega:2*PI/Math.sqrt(Omega2);
  for(let k=1;k<=Math.round(T/dt);k++){
   for(let j=0;j<n;j++){vr[j]+=.5*dt*fr[j];vi[j]+=.5*dt*fi[j];ur[j]+=dt*vr[j];ui[j]+=dt*vi[j];}
   for(let j=0;j<2;j++){b[j]+=.5*dt*B[j];q[j]+=dt*b[j];}
   if(!fixed)for(let j=0;j<4;j++){p[j]+=.5*dt*F[j];x[j]+=dt*p[j]/M;}
   cp=force();
   for(let j=0;j<n;j++){vr[j]+=.5*dt*fr[j];vi[j]+=.5*dt*fi[j];}
   for(let j=0;j<2;j++)b[j]+=.5*dt*B[j];
   if(!fixed)for(let j=0;j<4;j++)p[j]+=.5*dt*F[j];
   if(k*dt<=4*period){forceSum+=F[2];forceCount++;}
   if(k%10===0||k===Math.round(T/dt)){let [e,px,py]=ledger(cp);maxE=Math.max(maxE,Math.abs(e-E0)/Math.max(Math.abs(E0),1e-12));maxP=Math.max(maxP,Math.hypot(px-Px0,py-Py0));finalR=Math.hypot(x[2]-x[0],x[3]-x[1]);minR=Math.min(minR,finalR);maxR=Math.max(maxR,finalR);phaseError=Math.max(phaseError,Math.abs(q[1]-sign*q[0]));}
  }
  if(!(maxE<.015))throw Error("energy "+JSON.stringify({o,maxE}));
  if(!fixed&&maxP>1e-8)throw Error("momentum "+maxP);
  return {o:{L,K,sigma,mu,R,g,sign,M,dt,T,init,phase,fixed},mode,stability,E0,firstF,meanEarlyF:forceSum/forceCount,minR,maxR,finalR,maxE,maxP,phaseError};
 }
 let rows=[];
 for(let sign of [1,-1]){rows.push(run({sign,fixed:true,T:40}));rows.push(run({sign}));rows.push(run({sign,dt:.025}));rows.push(run({sign,M:48}));}
 rows.push(run({g:0,init:"random",phase:1.2}));rows.push(run({init:"ground"}));
 let seed=20261204;for(let j=0;j<4;j++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;rows.push(run({init:"random",phase:2*PI*seed/2**32}));}
 rows.push(run({sign:1,R:5}));rows.push(run({sign:-1,R:5}));rows.push(run({sign:1,sigma:.7}));rows.push(run({sign:-1,sigma:.7}));rows.push(run({sign:1,L:40,K:30}));rows.push(run({sign:-1,L:40,K:30}));
 for(let phase of [0,PI/2,PI,3*PI/2])rows.push(run({init:"random",phase}));
 for(let row of rows.filter(r=>r.o.fixed)){if(Math.abs(row.firstF/(2*row.mode.force)-1)>1e-8||Math.abs(row.meanEarlyF/row.mode.force-1)>.03)throw Error("force prediction");}
 function powerControl(F0,R0,M,dt,T,power){let R=R0,v=0;for(let j=0;j<Math.round(T/dt);j++){v+=dt*F0/M*(R0/Math.max(R,.5))**power;R+=dt*v;v+=dt*F0/M*(R0/Math.max(R,.5))**power;if(R<.5)return {power,stoppedAt:(j+1)*dt,finalR:R};}return {power,finalR:R};}
 let algebraic=[];for(let sign of [1,-1]){let r=rows.find(r=>r.o.sign===sign&&r.o.fixed);for(let power of [1,2,3])algebraic.push({sign,...powerControl(r.mode.force,4,12,.025,50,power)});}
 return {rows,algebraic};
}
console.log(JSON.stringify(experiment(),null,2));
```

## RESUME HERE / manager
Audit positivity and translation momentum sign. Excited bright/dark modes can exert opposite forces; arbitrary ground separation is not selected. Next physically discriminating test: mixed-mode action balance and stability with mobile centers, including angular perturbations and independent initial phases, to distinguish an actual stable bound separation from ordinary phase-dependent attraction/repulsion. Do not call this an arithmetic spectrum. Direct interacting spirals remain open. Preserve board and schedules.
