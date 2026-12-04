# SC60 — Common logarithmic frequency without collective phase locking: shared radiation recoil

2026-12-04. Spiral Computation lane. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic model; independent audit pending. P1/G1 OPEN. No RH proof or literature novelty claim. Preflight: AGENTS 8db0201d; state d5399d3e; log 65e391bc; protocol ca67d897; continuity 61459cfd; manager BOARD M57 tail; SC59 commit 0a5e19d42b2f491f1835cd05a8ede3f6628d838e full note. SCATTERING 9a87e999, SPIRAL_INTERACTIONS 63cdcb79 and main SPIRAL_COMPUTATION b5cf0ec0 read for overlap: other lanes concern curved-domain scattering, saddle residence, and two-mode exchange, not this shared finite-mass recoil map. Earlier full conversation/auxiliary archive not exhaustively recovered. No modification to existing research, workflows, registry, board or schedules. No CI assertion. This new lane-owned note is the manager handoff.

## Physical question and exact scope

SC59 found a logarithmic comb and half-weighted poles from one massless ray between two free reflectors. Does mutual recoil of several such rays create nontrivial independent frequencies or lock their return phases? Consider a finite positive number of collinear distinguishable noninteracting massless packets inside the same two positive-rest-mass point mirrors, initially at rest and separated by L>0, no drive, perfect elastic reflections. Rays cross freely, no same-mirror coincident collisions; separate simultaneous collisions at opposite mirrors commute. All rays interact mechanically via the two shared mirrors, not via direct forces. Units c=L=1 in numerics; restore t by ct/L and energies by rest-energy units. No arithmetic amplitudes or frequencies in the model. Escape comparator: a single designated packet transmits through its first mirror without impulse, afterwards free; account for its four-momentum separately. All asymptotics refer to trapped rays after this event.

At each reflection of a ray of energy e and signed direction d=±1 off a mirror of mass m and momentum p, put a=sqrt(m²+p²)+d p. SC59 exact local conservation gives
e'=e m²/[a(a+2e)], p'=p+d(e+e').
Total energy and momentum including every trapped and transmitted packet are conserved. Initially stationary mirrors move monotonically outward in signed momentum, bounded by total E. There is a strict uniform subluminal speed cap. Each packet reaches the opposite mirror in finite time regardless of intervening impacts by other packets, since their speeds are bounded away from c; time between its hits at least L/(1+vmax), so finitely many events in finite time. Both mirrors acquire strictly positive outward speed after first impacts; every subsequent e'/e is bounded above by q<1 independent of packet and hit count. Thus each ray energy tends to zero and momenta have limits. Let limiting signed rapidities yR>0>yL. In terms of conserved trapped subsystem four-momentum (E,P) after any escape, the invariant mass fixes
cosh(yR-yL)=(E²-P²-mL²-mR²)/(2mLmR).
Set G=2(yR-yL), r=exp(G)>1. This is a prediction from energy/momentum and masses, not a fit or externally prescribed frequency.

## Exact common-map obstruction to asymptotic phase locking

Let xL(t), xR(t) be the actual shared mirror worldlines (including reciprocal recoil from all packets). For any right collision at time t, its next left collision u and next right collision v=F(t) satisfy the causal null propagation relations
u+xL(u)=t+xR(t),    v-xR(v)=u-xL(u).
These define a single strictly increasing locally bi-Lipschitz return map F for ALL rays along the realized worldlines, regardless of ray energy. Derivative exists almost everywhere (piecewise inertial) and obeys
F'(t)=[(1+vR(t))/(1+vL(u))]*[(1-vL(u))/(1-vR(F(t)))].
Here vR,L are ordinary signed mirror velocities; distinct v=F(t) denotes a time. At finitely many breakpoints on any compact interval the derivative formula is used only a.e.

Rate estimate: since mirror momenta converge to nonzero outward limits, D(t)=xR(t)-xL(t) is asymptotic to (vR∞-vL∞)t. Each one-way flight beginning at t lasts between D(t)/(1+vmax) and D(t)/(1-vmax), by integrating the relative closing speed to the opposite mirror. Thus late hit times of each ray increase by factors uniformly bounded above and bounded away from 1. Hit counts are at least a positive constant times log t minus a constant. With uniform per-hit redshift q<1 each remaining ray energy is O(t^-a) for some a>0. The sum of future impulses of a given ray is bounded by 2e(t)/(1-q); finite rays imply vR,L(t)-vR,L∞=O(t^-a). Integrating gives xR,L(t)=vR,L∞ t+O(t^(1-b)) for b=min(a/2,1/2)>0. Substitution into null flight relations yields F(t)=r t+O(t^(1-b)); derivative F'(t)=r+O(t^-b) a.e., since u,F(t)>t. Here r is exactly the limiting product of the two relativistic Doppler factors in F'.

For each ray j index consecutive right hits t_j,k. Their geometric lower growth and summable ratio errors imply the positive product limit t_j,k/r^k→C_j>0. At the two reflections per cycle e_j,k+1/e_j,k = r^-1(1+O(t_j,k^-a)); so incident energies e_j,k r^k→B_j>0. Neither common period nor e*t→B_j C_j requires phase synchronization. To distinguish return phase from frequency, take any two distinct right-return orbits and late starting representatives t1<t2<F(t1) (monotonic F permits shifting the second ray index to the unique hit within this interval). The strict inequality excludes coincident orbits. Set a_k=F^k(t1), b_k=F^k(t2), c_k=F^k(F(t1)). Strict order is preserved. Absolute continuity gives
b_(k+1)-a_(k+1)= integral_(a_k)^(b_k) F'(w)dw = r (b_k-a_k)(1+O(a_k^-b)).
The relative errors are summable, all ratios positive, so (b_k-a_k)/r^k tends to a strictly positive finite constant. The same argument applies to c_k-b_k. Hence 1<C2/C1<r for these aligned representatives, and
0 < lim_k log(b_k/a_k) < G.
The limiting return phases modulo G cannot coalesce, even though all ray frequencies asymptotically coincide. This excludes exact phase locking of initially distinct return orbits for this particular autonomous reciprocal model; not a universal synchronization no-go. It also proves the strict limiting phase ordering without extrapolating finite numerics. The map is evaluated along the realized many-body trajectory; this does not imply the derivative of that trajectory with respect to its own initial data is F'.

Improved tail: t_j,k~C_j r^k and e_j,k~B_j r^-k imply e_j(t)=O(1/t) between hits. Remaining impulses give velocity error O(1/t), hence position error O(log t), F(t)=r t+O(log t), and F'=r+O(1/t) a.e. Consequently t_j,k=C_j r^k+O(k+1) (sum tail of ratio product, or divide recurrence by r^k and sum), and e_j,k=B_j r^-k(1+O(r^-k)). In the same energy-normalized return transform convention as SC59, for any reference E_ref>0, t_ref=L/c, each mathematical square-root-energy coefficient is sqrt(e_j,k/E_ref). For finite rays, summing over j gives
F_total(z)= [sum_j sqrt(B_j/E_ref)(C_j/t_ref)^z] / [1-exp((z-1/2)G)] + R(z),
where R holomorphic Re z<3/2 by compact-uniform O((k+1) r^((Re z-3/2)k)) residual. Thus poles can occur only on ONE equally spaced vertical lattice in this strip, and numerator may cancel individual harmonics. The real pole at 1/2 is not canceled (positive coefficients). This is a mathematical return-packet weighting, not electromagnetic field phase. No independent RH spectrum can arise from this finite family of ideal collinear rays in this asymptotic receiver. Energy weights instead give the SC59 line at 1. The frequency is continuously tunable by input invariant mass.

## Executed numerical test and controls

Local JavaScript event integrator, twice executed with fixed seed 601204. 35 physical-model trajectories per execution, 13282 reflection/transmission events each execution, up to 5 packets, each trapped packet reaches at least 64 right hits. No fixed timestep. 24 randomized physical preparations, golden and non-golden mass, one-packet matched total four-momentum, six position perturbations holding energies/momenta fixed, opposite directions, transparent escape including energy and momentum ledger. 512 independent phase-scrambled surrogate controls (32 events each) and four synthetic power-law time schedules; these are not physical trajectories. Power-law finite-window coherence can be substantial, so it cannot alone prove a line. Numerics use float64 (not interval arithmetic), and late tiny individual impulses are below mirror momentum precision; analytic result above supplies the limiting statement. No lab results. Coherence is equal-event-count phase modulus, not energy-weighted physical-field coherence. Initial positions chosen by investigator, not fitted.

Measured max relative E ledger error 3.7101391812180415e-16, normalized P error 3.517032532059671e-16, max final spacing error 1.3988810110276972e-14, max energy decrement error 2.1760371282653068e-14, max late log(e*t) spread 2.842170943040401e-14, max offset drift 4.263256414560601e-14. All assertions passed on both executions. Minimum distinct cyclic separation among tested multi-ray preparations is 0.056015201784845536 turns (not a universal quantitative lower bound). Golden vs non-golden mass receiver coherences 0.5706375362886752, 0.5683469222176449; same-order phase separations 0.306696138492283, 0.30758315624531735. Varying positions at unchanged masses and four-momentum changes normalized collective fundamental response from 0.9845559746874322 to 0.337326522528541, while G unchanged; second harmonic can nearly disappear or dominate. Escape changes predicted G to 0.7157375014857392 with escaped energy .06. Random phase RMS 0.17776691129272212, theoretical 1/sqrt(32)=.1767766953. Phase-coherence control is a different sample size from the number of distinct physical rays, hence no claim of statistical significance between those ensembles. The test does not measure photon electromagnetic phase, losses or diffraction. No unique golden advantage; no arithmetic-specific result.

Complete numerical output:
~~~json
{
  "cases": 35,
  "events": 13282,
  "maxE": 3.7101391812180415e-16,
  "maxP": 3.517032532059671e-16,
  "maxGap": 1.3988810110276972e-14,
  "maxRed": 2.1760371282653068e-14,
  "maxEnergyTimeSpread": 2.842170943040401e-14,
  "maxOffsetDrift": 4.263256414560601e-14,
  "minSeparation": 0.056015201784845536,
  "phaseRMS": 0.17776691129272212,
  "power": [
    {
      "b": 0.5,
      "coherence": 0.8573277043575454
    },
    {
      "b": 1,
      "coherence": 0.5053834806815155
    },
    {
      "b": 2,
      "coherence": 0.18593516121965958
    },
    {
      "b": 4,
      "coherence": 0.13461476341976217
    }
  ],
  "rows": [
    {
      "name": "golden",
      "G": 1.1229212541081244,
      "omega": 5.595392628105504,
      "offs": [
        0.6465428379928037,
        0.33984669950052065
      ],
      "sep": 0.306696138492283,
      "comb": 0.5706375362886752,
      "line2": 0.34874560435678187,
      "gold": 0.00044248810926736577,
      "gapErr": 3.3306690738754696e-15,
      "redErr": 3.3306690738754696e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 1.6338618710736302e-16,
      "maxP": 6.126982016526114e-17,
      "n": 254,
      "escapeEnergy": 0
    },
    {
      "name": "non-golden",
      "G": 1.1392362000733862,
      "omega": 5.515261283634458,
      "offs": [
        0.6565559629205163,
        0.348972806675199
      ],
      "sep": 0.30758315624531735,
      "comb": 0.5683469222176449,
      "line2": 0.3539635520114604,
      "gold": 0.05744872748099347,
      "gapErr": 1.199040866595169e-14,
      "redErr": 2.220446049250313e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.1316282072803006e-14,
      "maxE": 1.7080354225002407e-16,
      "maxP": 9.607699251563854e-17,
      "n": 254,
      "escapeEnergy": 0
    },
    {
      "name": "matched one",
      "G": 1.1229212541081244,
      "omega": 5.595392628105504,
      "offs": [
        0.41725659189499364
      ],
      "sep": 1,
      "comb": 1,
      "line2": 1,
      "gold": 0.0007058146513387126,
      "gapErr": 3.3306690738754696e-15,
      "redErr": 3.3306690738754696e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 1.6338618710736302e-16,
      "maxP": 4.0846546776840756e-17,
      "n": 127,
      "escapeEnergy": 0
    },
    {
      "name": "position 0.28",
      "G": 1.1229212541081244,
      "omega": 5.595392628105504,
      "offs": [
        0.46059199321136646,
        0.4045767914265209
      ],
      "sep": 0.056015201784845536,
      "comb": 0.9845559746874322,
      "line2": 0.9387009345854388,
      "gold": 0.0006471351127984619,
      "gapErr": 3.3306690738754696e-15,
      "redErr": 3.3306690738754696e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 1.6338618710736302e-16,
      "maxP": 6.126982016526114e-17,
      "n": 254,
      "escapeEnergy": 0
    },
    {
      "name": "position 0.4",
      "G": 1.1229212541081244,
      "omega": 5.595392628105504,
      "offs": [
        0.515275373611786,
        0.38738456776735103
      ],
      "sep": 0.12789080584443496,
      "comb": 0.9203660514320738,
      "line2": 0.6941473372573338,
      "gold": 0.00041766670177426107,
      "gapErr": 1.0880185641326534e-14,
      "redErr": 3.3306690738754696e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 1.6338618710736302e-16,
      "maxP": 6.126982016526114e-17,
      "n": 254,
      "escapeEnergy": 0
    },
    {
      "name": "position 0.52",
      "G": 1.1229212541081244,
      "omega": 5.595392628105504,
      "offs": [
        0.5667942915372001,
        0.3698538947476401
      ],
      "sep": 0.19694039678956,
      "comb": 0.8146293423915537,
      "line2": 0.3272419309705904,
      "gold": 0.00008941687117443325,
      "gapErr": 3.3306690738754696e-15,
      "redErr": 3.3306690738754696e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 1.6338618710736302e-16,
      "maxP": 6.126982016526114e-17,
      "n": 254,
      "escapeEnergy": 0
    },
    {
      "name": "position 0.64",
      "G": 1.1229212541081244,
      "omega": 5.595392628105504,
      "offs": [
        0.6154950457505102,
        0.35197117875721834
      ],
      "sep": 0.26352386699329183,
      "comb": 0.6764352360815971,
      "line2": 0.08487074277446822,
      "gold": 0.0002493639180775269,
      "gapErr": 3.3306690738754696e-15,
      "redErr": 3.3306690738754696e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.1316282072803006e-14,
      "maxE": 1.6338618710736302e-16,
      "maxP": 6.126982016526114e-17,
      "n": 254,
      "escapeEnergy": 0
    },
    {
      "name": "position 0.76",
      "G": 1.1229212541081244,
      "omega": 5.595392628105504,
      "offs": [
        0.6616700268508475,
        0.33372199040445893
      ],
      "sep": 0.3279480364463886,
      "comb": 0.5145795167104783,
      "line2": 0.4704158419640211,
      "gold": 0.0005224540243156581,
      "gapErr": 1.0880185641326534e-14,
      "redErr": 3.3306690738754696e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 1.6338618710736302e-16,
      "maxP": 6.126982016526114e-17,
      "n": 254,
      "escapeEnergy": 0
    },
    {
      "name": "position 0.88",
      "G": 1.1229212541081244,
      "omega": 5.595392628105504,
      "offs": [
        0.7055683566070579,
        0.31509099456458073
      ],
      "sep": 0.3904773620424771,
      "comb": 0.337326522528541,
      "line2": 0.7724216343976035,
      "gold": 0.0006785206906321767,
      "gapErr": 3.3306690738754696e-15,
      "redErr": 3.3306690738754696e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 1.6338618710736302e-16,
      "maxP": 6.126982016526114e-17,
      "n": 254,
      "escapeEnergy": 0
    },
    {
      "name": "opposite",
      "G": 1.1329041353633897,
      "omega": 5.546087361720323,
      "offs": [
        0.5709178244883268,
        0.9963117639910813
      ],
      "sep": 0.4253939395027545,
      "comb": 0.23224178285331523,
      "line2": 0.8921275085942273,
      "gold": 0.0659530329581721,
      "gapErr": 0,
      "redErr": 1.4210854715202004e-14,
      "spread": 2.1316282072803006e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 3.2677237421472604e-16,
      "maxP": 1.0083991235532563e-16,
      "n": 255,
      "escapeEnergy": 0
    },
    {
      "name": "transparent escape",
      "G": 0.7157375014857392,
      "omega": 8.778616872997224,
      "offs": [
        0.6533488680907684
      ],
      "sep": 1,
      "comb": 1,
      "line2": 0.9999999999999999,
      "gold": 0.038240786401567965,
      "gapErr": 1.5543122344752192e-15,
      "redErr": 5.551115123125783e-15,
      "spread": 7.105427357601002e-15,
      "offsetDrift": 2.1316282072803006e-14,
      "maxE": 1.6338618710736302e-16,
      "maxP": 8.169309355368151e-17,
      "n": 128,
      "escapeEnergy": 0.06
    },
    {
      "name": "random 0",
      "G": 1.2166800580844703,
      "omega": 5.16420505574142,
      "offs": [
        0.8837691928049284,
        0.13306285586316158
      ],
      "sep": 0.24929366305823308,
      "comb": 0.7086741251540197,
      "line2": 0.004438031325630668,
      "gold": 0.029202420219122786,
      "gapErr": 6.661338147750939e-15,
      "redErr": 6.661338147750939e-15,
      "spread": 2.1316282072803006e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 3.143778304989668e-16,
      "maxP": 9.824307203092712e-17,
      "n": 256,
      "escapeEnergy": 0
    },
    {
      "name": "random 1",
      "G": 1.5032621597006834,
      "omega": 4.1797003048561,
      "offs": [
        0.9722061427198576,
        0.2041575990624068,
        0.4820021772410085
      ],
      "sep": 0.2319514563425491,
      "comb": 0.31304651994393046,
      "line2": 0.35858909237065517,
      "gold": 0.05878109044103555,
      "gapErr": 1.1102230246251565e-15,
      "redErr": 1.1102230246251565e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 2.8350724324498436e-16,
      "maxP": 1.7719202702811522e-16,
      "n": 384,
      "escapeEnergy": 0
    },
    {
      "name": "random 2",
      "G": 1.7866155487340458,
      "omega": 3.5168088129713775,
      "offs": [
        0.8605183254136382,
        0.5990054739010734,
        0.11917897167388063,
        0.21404454282566174
      ],
      "sep": 0.09486557115178111,
      "comb": 0.21017877368039367,
      "line2": 0.38928758850299333,
      "gold": 0.07092338518190347,
      "gapErr": 1.2212453270876722e-14,
      "redErr": 1.9984014443252818e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 1.609854593308331e-16,
      "maxP": 2.213550065798955e-16,
      "n": 512,
      "escapeEnergy": 0
    },
    {
      "name": "random 3",
      "G": 1.9737892032820072,
      "omega": 3.183311215165194,
      "offs": [
        0.966521524798815,
        0.7706607792331837,
        0.1304698093669852,
        0.23171228827938334,
        0.4798396317999643
      ],
      "sep": 0.10124247891239813,
      "comb": 0.22410081217320638,
      "line2": 0.06701466693654869,
      "gold": 0.09418618053668662,
      "gapErr": 1.1546319456101628e-14,
      "redErr": 1.1546319456101628e-14,
      "spread": 2.842170943040401e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 1.4160845592352016e-16,
      "maxP": 1.5045898441874016e-16,
      "n": 640,
      "escapeEnergy": 0
    },
    {
      "name": "random 4",
      "G": 1.2223857361996922,
      "omega": 5.140100314581181,
      "offs": [
        0.1293629714762865,
        0.44227818000268004
      ],
      "sep": 0.31291520852639354,
      "comb": 0.5544851783629654,
      "line2": 0.385092373951581,
      "gold": 0.058438439576862226,
      "gapErr": 8.659739592076221e-15,
      "redErr": 8.659739592076221e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 4.263256414560601e-14,
      "maxE": 3.7101391812180415e-16,
      "maxP": 7.826074835381807e-17,
      "n": 256,
      "escapeEnergy": 0
    },
    {
      "name": "random 5",
      "G": 1.5059034243314018,
      "omega": 4.172369360252451,
      "offs": [
        0.5506648403192591,
        0.9392549266134567,
        0.09930421023877756
      ],
      "sep": 0.1600492836253209,
      "comb": 0.26544112918184076,
      "line2": 0.6770126978001832,
      "gold": 0.06965201947675709,
      "gapErr": 8.659739592076221e-15,
      "redErr": 8.659739592076221e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 2.719413885519528e-16,
      "maxP": 6.79853471379882e-17,
      "n": 384,
      "escapeEnergy": 0
    },
    {
      "name": "random 6",
      "G": 1.6785720428974074,
      "omega": 3.743172855622026,
      "offs": [
        0.9061745778131334,
        0.6064738136450254,
        0.4402888084499469,
        0.24283331168446937
      ],
      "sep": 0.1661850051950785,
      "comb": 0.21493946439861922,
      "line2": 0.1612760738133854,
      "gold": 0.019329197061159275,
      "gapErr": 7.105427357601002e-15,
      "redErr": 7.105427357601002e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 2.981325590090317e-16,
      "maxP": 3.517032532059671e-16,
      "n": 512,
      "escapeEnergy": 0
    },
    {
      "name": "random 7",
      "G": 1.6955257464272793,
      "omega": 3.7057445576507324,
      "offs": [
        0.6858987975804234,
        0.6043122907683262,
        0.48586675496756265,
        0.3599026752411764,
        0.19739943920272188
      ],
      "sep": 0.08158650681209723,
      "comb": 0.5016963571183668,
      "line2": 0.24415380244731102,
      "gold": 0.02912406360080166,
      "gapErr": 2.220446049250313e-16,
      "redErr": 1.4432899320127035e-14,
      "spread": 2.842170943040401e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 2.823020694507586e-16,
      "maxP": 9.704133637369827e-17,
      "n": 640,
      "escapeEnergy": 0
    },
    {
      "name": "random 8",
      "G": 1.1961666589034672,
      "omega": 5.252767463807609,
      "offs": [
        0.499627167115105,
        0.3113376287777728
      ],
      "sep": 0.1882895383373322,
      "comb": 0.8300890151786849,
      "line2": 0.3780955462406379,
      "gold": 0.0042822818904187905,
      "gapErr": 2.220446049250313e-15,
      "redErr": 2.220446049250313e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 1.9401971000091207e-16,
      "maxP": 1.8189347812585507e-16,
      "n": 254,
      "escapeEnergy": 0
    },
    {
      "name": "random 9",
      "G": 1.0341852102111229,
      "omega": 6.07549329186105,
      "offs": [
        0.9975877938293343,
        0.13142823867170997,
        0.5602653400783327
      ],
      "sep": 0.13384044484237578,
      "comb": 0.27552592717656593,
      "line2": 0.7775688535630402,
      "gold": 0.08165605403961163,
      "gapErr": 2.4424906541753444e-15,
      "redErr": 2.4424906541753444e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 3.552713678800501e-14,
      "maxE": 2.560977244487035e-16,
      "maxP": 9.403588319600831e-17,
      "n": 384,
      "escapeEnergy": 0
    },
    {
      "name": "random 10",
      "G": 1.5852224721934949,
      "omega": 3.9635984332757115,
      "offs": [
        0.6930396767943546,
        0.5623589652179115,
        0.44941330601345053,
        0.24254642966546305
      ],
      "sep": 0.11294565920446098,
      "comb": 0.5444066236702039,
      "line2": 0.22347360581092254,
      "gold": 0.02301874161102779,
      "gapErr": 1.2434497875801753e-14,
      "redErr": 1.7763568394002505e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 2.638294167231321e-16,
      "maxP": 1.7313805472455543e-16,
      "n": 512,
      "escapeEnergy": 0
    },
    {
      "name": "random 11",
      "G": 1.676605024421838,
      "omega": 3.7475644028600508,
      "offs": [
        0.8343641446477276,
        0.9214165530415367,
        0.9978954569346541,
        0.14057543096361994,
        0.26876352767163314
      ],
      "sep": 0.0764789038931174,
      "comb": 0.5865458538291323,
      "line2": 0.1983641079905532,
      "gold": 0.008468062377449568,
      "gapErr": 8.215650382226158e-15,
      "redErr": 8.215650382226158e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 2.909982984377711e-16,
      "maxP": 5.456218095708208e-17,
      "n": 640,
      "escapeEnergy": 0
    },
    {
      "name": "random 12",
      "G": 1.0966313503962886,
      "omega": 5.729532814203276,
      "offs": [
        0.5022984045576382,
        0.06880342797505591
      ],
      "sep": 0.4334949765825823,
      "comb": 0.2074149438119813,
      "line2": 0.9139580821669454,
      "gold": 0.05868107618758573,
      "gapErr": 9.103828801926284e-15,
      "redErr": 5.10702591327572e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 2.1632933616952707e-16,
      "maxP": 1.1915014218712233e-16,
      "n": 256,
      "escapeEnergy": 0
    },
    {
      "name": "random 13",
      "G": 1.2391499803016928,
      "omega": 5.070560793334988,
      "offs": [
        0.9839056578835751,
        0.20627686762055786,
        0.4869499917083304
      ],
      "sep": 0.22237120973698288,
      "comb": 0.32706610545273235,
      "line2": 0.37485037302347207,
      "gold": 0.01249652227740307,
      "gapErr": 2.886579864025407e-15,
      "redErr": 2.886579864025407e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 2.6484334803462856e-16,
      "maxP": 1.634580038651223e-16,
      "n": 384,
      "escapeEnergy": 0
    },
    {
      "name": "random 14",
      "G": 1.5267447071850169,
      "omega": 4.115413190961314,
      "offs": [
        0.7116589022315728,
        0.9517706583628794,
        0.4069338331856354,
        0.14651864863553016
      ],
      "sep": 0.19474799027265066,
      "comb": 0.1234035920185054,
      "line2": 0.021643328735064214,
      "gold": 0.012106883783021515,
      "gapErr": 2.220446049250313e-16,
      "redErr": 2.220446049250313e-16,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 1.362265271048615e-16,
      "maxP": 8.673798405504854e-17,
      "n": 511,
      "escapeEnergy": 0
    },
    {
      "name": "random 15",
      "G": 2.040875025136905,
      "omega": 3.0786722507705244,
      "offs": [
        0.049373754345566866,
        0.8999200246749035,
        0.7263092248530204,
        0.6206407760136532,
        0.5316392928021737
      ],
      "sep": 0.08900148321147949,
      "comb": 0.4317732559481005,
      "line2": 0.3474912726596653,
      "gold": 0.003178622368588273,
      "gapErr": 7.549516567451064e-15,
      "redErr": 2.1760371282653068e-14,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 1.9680803692688754e-16,
      "maxP": 3.075125576982618e-16,
      "n": 637,
      "escapeEnergy": 0
    },
    {
      "name": "random 16",
      "G": 1.158646484357618,
      "omega": 5.4228665878731235,
      "offs": [
        0.6387817398285918,
        0.35123956728754996
      ],
      "sep": 0.2875421725410418,
      "comb": 0.6189898980648036,
      "line2": 0.23370301218744785,
      "gold": 0.016264354761433345,
      "gapErr": 0,
      "redErr": 0,
      "spread": 7.105427357601002e-15,
      "offsetDrift": 7.105427357601002e-15,
      "maxE": 1.3855501253994046e-16,
      "maxP": 6.927750626997023e-17,
      "n": 254,
      "escapeEnergy": 0
    },
    {
      "name": "random 17",
      "G": 1.2705815669209737,
      "omega": 4.945125500605016,
      "offs": [
        0.668553977323087,
        0.016465669302705387,
        0.3537449865315641
      ],
      "sep": 0.31480899079152286,
      "comb": 0.035018632997057,
      "line2": 0.07207969276156641,
      "gold": 0.06145330735232114,
      "gapErr": 7.549516567451064e-15,
      "redErr": 7.549516567451064e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 2.6154058442468946e-16,
      "maxP": 1.9206886668688134e-16,
      "n": 383,
      "escapeEnergy": 0
    },
    {
      "name": "random 18",
      "G": 1.5644022438244465,
      "omega": 4.016348948604979,
      "offs": [
        0.6351517214730881,
        0.8937978876725698,
        0.9917176053672585,
        0.14477161793635815
      ],
      "sep": 0.09791971769468866,
      "comb": 0.4622691646716944,
      "line2": 0.3077297161357847,
      "gold": 0.0018567251678425765,
      "gapErr": 1.3988810110276972e-14,
      "redErr": 2.220446049250313e-16,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 3.5453806801113837e-16,
      "maxP": 2.7144320832102784e-16,
      "n": 511,
      "escapeEnergy": 0
    },
    {
      "name": "random 19",
      "G": 1.7224812818216657,
      "omega": 3.6477524449697363,
      "offs": [
        0.7907945586922206,
        0.015985780774155956,
        0.5914215182060314,
        0.46866466083953223,
        0.34627426113347665
      ],
      "sep": 0.12239039970605559,
      "comb": 0.24119248854977618,
      "line2": 0.25856230235568295,
      "gold": 0.007051105747078312,
      "gapErr": 7.993605777301127e-15,
      "redErr": 7.993605777301127e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 2.5895927422441913e-16,
      "maxP": 1.578033077305054e-16,
      "n": 640,
      "escapeEnergy": 0
    },
    {
      "name": "random 20",
      "G": 1.0024575188389502,
      "omega": 6.267782114554633,
      "offs": [
        0.5662255076384342,
        0.05590210712139183
      ],
      "sep": 0.4896765994829577,
      "comb": 0.032426234049131995,
      "line2": 0.9978970786907819,
      "gold": 0.0016923535287518417,
      "gapErr": 5.329070518200751e-15,
      "redErr": 5.329070518200751e-15,
      "spread": 7.105427357601002e-15,
      "offsetDrift": 1.4210854715202004e-14,
      "maxE": 2.8143449424963265e-16,
      "maxP": 3.270576642158817e-17,
      "n": 255,
      "escapeEnergy": 0
    },
    {
      "name": "random 21",
      "G": 1.2224819605269366,
      "omega": 5.139695725629598,
      "offs": [
        0.8553852881977578,
        0.5127176336290087,
        0.18155609712542653
      ],
      "sep": 0.3261708089276686,
      "comb": 0.017814312241902403,
      "line2": 0.035027884794959566,
      "gold": 0.060602151342020835,
      "gapErr": 1.9984014443252818e-15,
      "redErr": 1.9984014443252818e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 2.8288766100692407e-16,
      "maxP": 1.1285118117317235e-16,
      "n": 384,
      "escapeEnergy": 0
    },
    {
      "name": "random 22",
      "G": 1.5195041562179945,
      "omega": 4.135023442659261,
      "offs": [
        0.6963160623245442,
        0.4872970781031204,
        0.4228843441456023,
        0.13767939814114635
      ],
      "sep": 0.06441273395751812,
      "comb": 0.4014098618582244,
      "line2": 0.21963722668876276,
      "gold": 0.032772567617388164,
      "gapErr": 1.0658141036401503e-14,
      "redErr": 1.0658141036401503e-14,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 2.842170943040401e-14,
      "maxE": 2.5413646028249984e-16,
      "maxP": 1.0324293698976557e-16,
      "n": 511,
      "escapeEnergy": 0
    },
    {
      "name": "random 23",
      "G": 1.9868100431559963,
      "omega": 3.1624489360839494,
      "offs": [
        0.8518833836607308,
        0.937422111916682,
        0.05710930956325535,
        0.4916551756460178,
        0.26438722891573013
      ],
      "sep": 0.08553872825595121,
      "comb": 0.27702126827716106,
      "line2": 0.3506245785867782,
      "gold": 0.04630835290141401,
      "gapErr": 1.7763568394002505e-15,
      "redErr": 1.7763568394002505e-15,
      "spread": 1.4210854715202004e-14,
      "offsetDrift": 4.263256414560601e-14,
      "maxE": 3.227751186337987e-16,
      "maxP": 2.319946165180428e-16,
      "n": 640,
      "escapeEnergy": 0
    }
  ]
}
~~~

Reproduction (save as sc60.js, run node sc60.js; executed here in JS tool runtime, not CI):
~~~javascript
function sc60(){
 const phi=(1+Math.sqrt(5))/2;let seed=601204;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const assert=(q,m)=>{if(!q)throw Error(m)};
 const sum=a=>a.reduce((s,x)=>s+x,0);
 const coh=a=>Math.hypot(sum(a.map(Math.cos)),sum(a.map(Math.sin)))/a.length;
 const wrap=(a,g)=>((a%g)+g)%g;
 function run(name,mL,mR,init,K=64){
  let m=[mL,mR],p=[0,0],x=[-.5,.5],t=0;
  let rays=init.map(([pos,e,d,escape=false])=>({x:pos-.5,e,d,escape,active:true,ev:[]}));
  let E0=mL+mR+sum(rays.map(a=>a.e)),P0=sum(rays.map(a=>a.e*a.d));
  let trapped=rays.filter(a=>!a.escape),Et=mL+mR+sum(trapped.map(a=>a.e)),Pt=sum(trapped.map(a=>a.e*a.d));
  let G=2*Math.acosh((Et*Et-Pt*Pt-mL*mL-mR*mR)/(2*mL*mR));
  let maxE=0,maxP=0,n=0,escapeEnergy=0,escapeP=0;
  while(Math.min(...trapped.map(a=>a.ev.length))<K){
   let v=p.map((a,i)=>a/Math.hypot(a,m[i]));
   let dt=Infinity,j=-1,i=-1;
   for(let k=0;k<rays.length;k++){let a=rays[k];if(!a.active)continue;let h=a.d===1?1:0,tt=(x[h]-a.x)/(a.d-v[h]);if(tt<dt){dt=tt;j=k;i=h}}
   assert(dt>0&&Number.isFinite(dt),name+" event "+dt);assert(++n<20000,"event limit");
   t+=dt;x=x.map((a,h)=>a+v[h]*dt);for(let a of rays)if(a.active)a.x+=a.d*dt;
   let a=rays[j];a.x=x[i];
   if(a.escape){a.active=false;escapeEnergy+=a.e;escapeP+=a.e*a.d}
   else{
    if(i===1)a.ev.push([Math.log(t),Math.log(a.e)]);
    let z=Math.hypot(m[i],p[i])+a.d*p[i],ep=a.e*m[i]*m[i]/(z*(z+2*a.e));
    assert(ep>0&&ep<=a.e*(1+1e-13),"redshift");p[i]+=a.d*(a.e+ep);a.e=ep;a.d=-a.d;
   }
   let E=sum(m.map((v,h)=>Math.hypot(v,p[h])))+sum(rays.filter(a=>a.active).map(a=>a.e))+escapeEnergy;
   let P=sum(p)+sum(rays.filter(a=>a.active).map(a=>a.e*a.d))+escapeP;
   maxE=Math.max(maxE,Math.abs(E-E0)/E0);maxP=Math.max(maxP,Math.abs(P-P0)/E0);
  }
  let gapErr=0,redErr=0,spread=0,offsetDrift=0,offs=[];
  for(let a of trapped){let es=a.ev,tail=es.slice(-12),off=tail.map((r,j)=>r[0]-G*(es.length-12+j));
   let inv=tail.map(r=>r[0]+r[1]);spread=Math.max(spread,Math.max(...inv)-Math.min(...inv));
   offsetDrift=Math.max(offsetDrift,Math.max(...off)-Math.min(...off));
   gapErr=Math.max(gapErr,Math.abs(es.at(-1)[0]-es.at(-2)[0]-G));redErr=Math.max(redErr,Math.abs(es.at(-1)[1]-es.at(-2)[1]+G));
   offs.push(wrap(sum(off)/off.length,G)/G);
  }
  let sorted=offs.slice().sort((a,b)=>a-b);
  let sep=sorted.length===1?1:Math.min(...sorted.map((a,i)=>i===sorted.length-1?sorted[0]+1-a:sorted[i+1]-a));
  let comb=coh(offs.map(a=>2*Math.PI*a));
  let line2=coh(offs.map(a=>4*Math.PI*a));
  let gold=coh(trapped.flatMap(a=>a.ev.slice(-12).map(r=>2*Math.PI*r[0]/Math.log(phi))));
  assert(maxE<1e-12&&maxP<1e-12,"ledger");
  assert(gapErr<1e-8&&redErr<1e-8&&spread<1e-6&&offsetDrift<1e-6,"late asymptotics "+JSON.stringify({name,gapErr,redErr,spread,offsetDrift}));
  assert(sep>1e-6,"finite distinct phase "+name+" "+sep);
  return {name,G,omega:2*Math.PI/G,offs,sep,comb,line2,gold,gapErr,redErr,spread,offsetDrift,maxE,maxP,n,escapeEnergy};
 }
 const rows=[];
 const two=(x=.72)=>[[.19,.04,1],[x,.06,1]];
 rows.push(run("golden",1,phi,two()),run("non-golden",1,1.5,two()),run("matched one",1,phi,[[.19,.1,1]]));
 for(let x of [.28,.40,.52,.64,.76,.88])rows.push(run("position "+x,1,phi,two(x)));
 rows.push(run("opposite",1,phi,[[.19,.04,1],[.72,.06,-1]]));
 rows.push(run("transparent escape",1,phi,[[.19,.04,1],[.72,.06,1,true]]));
 for(let j=0;j<24;j++){
  let N=2+j%4;
  let init=Array.from({length:N},(_,i)=>[(i+.15+.7*rnd())/N,.025+.06*rnd(),rnd()<.5?-1:1]);
  rows.push(run("random "+j,.8+1.1*rnd(),.8+1.1*rnd(),init));
 }
 const phase=[],power=[];
 for(let j=0;j<512;j++)phase.push(coh(Array.from({length:32},()=>2*Math.PI*rnd())));
 for(let b of [.5,1,2,4])power.push({b,coherence:coh(Array.from({length:32},(_,i)=>2*Math.PI*b*Math.log(i+33)/rows[0].G))});
 const max=k=>Math.max(...rows.map(r=>r[k])),min=k=>Math.min(...rows.map(r=>r[k]));
 const pos=rows.filter(r=>r.name.startsWith("position"));
 assert(Math.max(...pos.map(r=>r.comb))-Math.min(...pos.map(r=>r.comb))>.2,"position sensitivity");
 assert(Math.abs(rows[0].G-rows[2].G)<1e-14,"matched fourmomentum");
 const phaseRMS=Math.sqrt(sum(phase.map(x=>x*x))/phase.length);
 assert(Math.abs(phaseRMS-1/Math.sqrt(32))<.025,"phase controls");
 return {cases:rows.length,events:sum(rows.map(r=>r.n)),maxE:max("maxE"),maxP:max("maxP"),maxGap:max("gapErr"),maxRed:max("redErr"),maxEnergyTimeSpread:max("spread"),maxOffsetDrift:max("offsetDrift"),minSeparation:min("sep"),phaseRMS,power,rows};
}
console.log(JSON.stringify(sc60(),null,2));
~~~

## Manager handoff / resume

Physical test: independently measure E,P and mirror masses and release two distinguishable collinear pulses at known offsets in a shared isolated finite-mass cavity, record their late return times and energy. Predict common logarithmic gap G, redshift -G, and preservation of nonzero fractional return offset under the assumptions above. Repeating with varied initial offsets at fixed E,P should vary collective event-comb strength, unlike universal synchronization. Real implementations require transparent or sufficiently weak readout, finite mirror reflectivity bandwidth, actual field propagation and nonzero pulse width; these invalidate the ideal point collision model if not controlled. No new fundamental law. This is a scoped falsification of exact shared-recoil phase locking, not sufficient evidence to falsify RH-as-physics broadly. No routine notification. Retire this finite collinear mirror family as an independent arithmetic spectrum generator; do not repeat mass scans. Next distinct direction if manager board permits: wave branching among multiple causal paths with reciprocal dynamical scattering rather than a single monotone return map; begin with finite lossless junctions and a measured escape/work ledger, verify overlap with interaction lane branching before committing. No new schedules. P1/G1 OPEN.
