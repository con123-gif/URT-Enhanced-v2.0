# SC53 — Causal light-cone field: broadband reciprocal exchange and a radial virial exclusion

2026-12-03. Spiral computation lane, dedicated independent RH physics project. Resume SC52 (commit 5fe0a7f4c4fdd458d8cb2e875b5b546bfcfd525e, commit patch read) on instantaneous inverse-distance spin exchange and collective receiver cancellation. Read AGENTS.md, board M50 (blob 8d1e90c6ba5deeb9edfa316d6d038d672f9b8ef6), continuity, research state/log/protocol excerpts, owned older spiral report and targeted recovered conversation summaries. M50 specifically requests broadband transfer ledger without two-mode preparation. Earlier Milne analogy and scattering/echo are not this field theory; recovered P-G48/49 concerned stationary radial inertia and outgoing impedance rather than this virial. Recovery is incomplete (full historical transcripts, latest peer auxiliary files, native CI and old archive certificates not exhaustively examined). New file only; no old gates, workflows, registry, shared board or schedules changed.

## 1. Physical model, no logarithmic clock encoded in the law

Take two real massless classical scalar fields Phi=(Phi_1,Phi_2) in 3+1 Minkowski spacetime, units c=hbar=1, canonical kinetic terms and quartic potential V(Phi)=lambda/4*(Phi_1^4+Phi_2^4+2 gamma Phi_1^2 Phi_2^2). lambda>0, gamma>=0 (lambda=0 free control). Phi has inverse-length units; lambda,gamma dimensionless. This is an independently specified local Lorentz-invariant effective classical model, not an electromagnetic or quantum spin gauge theory. Full physical-time equations are autonomous; standard Minkowski stress-energy conserved where smooth. gamma=1 gives O(2) internal symmetry. Impose spatial spherical symmetry, use physical radius R>=0 and Minkowski time t: Phi_tt-Phi_RR-2 Phi_R/R+grad V(Phi)=0. Define u=R Phi. Then u_tt-u_RR+R^-2 grad V(u)=0, using homogeneity of V. At smooth origin u=O(R).

Inside future light cone set t=tau cosh r, R=tau sinh r, tau>0, r>=0, T=log(tau/tau0). Then dt²-dR²=tau²(dT²-dr²). The 1+1 wave operator on u becomes tau^-2*(u_TT-u_rr), so EXACTLY
u_TT-u_rr+g(r) grad V(u)=0, g(r)=csch² r.
This is causal with characteristics d r/dT=+/-1, corresponding to ordinary Minkowski light rays. T is a coordinate obtained from independently specified spacetime and the scale-invariant field action, not prescribed oscillation. u, r, T are dimensionless. Finite smooth compact data on a proper-time hyperbola define a cone evolution. Conserved dilation-coordinate energy E=integral_0^infty [(|u_T|²+|u_r|²)/2+g V(u)] dr is positive and NOT ordinary Minkowski energy. The 4pi angular factor is omitted throughout. E conservation follows by multiplication by u_T and vanishing boundary flux. The unshifted Minkowski physical energy is a different conserved quantity on full spacelike constant-t slices; no numerical certification of it is claimed. Neither the action nor data contain prime/zeta frequencies. In the free control the half-line Dirichlet Laplacian has continuous spectrum k², k>=0 by sine transform; a log-coordinate change supplies no discrete arithmetic modes.

## 2. Exact obstruction and a measurable integrated activity bound

Assume smooth finite-E solutions for all T>=0, with u(0,T)=0, u=O(r) at origin and boundary terms vanishing at infinity (compact initial data and finite propagation suffice at every finite T if smooth global existence). More generally any smooth strictly decreasing positive g with origin behavior ensuring gV→0 and same boundary conditions works. Define P(T)=integral u_T dot u_r dr. Differentiate and integrate by parts:
P' = -|u_r(0,T)|²/2 + integral g'(r) V(u) dr.
The u_T boundary term vanishes because u_T(0,T)=0. The potential boundary term vanishes since u=O(r), g=O(r^-2), V=O(r^4). Thus P is nonincreasing, |P|<=E by Cauchy/2ab<=a²+b². For every S>=0:
integral_0^S [|u_r(0,T)|²/2 + integral (-g') V(u) dr] dT = P(0)-P(S) <= 2E.
In particular for any compact [a,b] in (0,infty), lambda>0, gamma>=0, -g'>0 and V>=lambda |u|^4/8, the time integral of the local fourth power is bounded by 16E/[lambda min_[a,b](-g')], independently of observation duration. Average quartic activity therefore tends to zero at rate O(1/S). A nonzero smooth time-periodic finite-E localized solution is impossible: integrate P' over a period, force V(u)=0 for all r>0, hence u=0. More generally nonzero local time-averaged fourth power cannot persist. Does not rule out scattering radiation, outgoing wave packets, a singular continuum of transient frequency components, nonradial or focusing interactions, driven or reflective systems, or a noncompact/infinite-energy source. This is a radial virial/Morawetz argument, not claimed novel in mathematical physics: compare the broader scalar shifted hyperbolic-wave setting of Shen & Staffilani, https://arxiv.org/abs/1402.3879 (abstract checked; independent derivation above, no imported theorem). The specific two-component reciprocal transfer and explicit receiver ledger below connect it to SC52. The obstruction does NOT prove or disprove RH. It excludes the proposed positive quartic radial causal field as a sustained localized logarithmic oscillator, even though its coordinate dynamics are exactly scale invariant.

## 3. Reciprocal broadband polarization transfer and independent charge diagnostic

Let u=(a,b), Ea=integral [a_T²/2+a_r²/2+lambda g a^4/4], Eb analogous, C=lambda gamma/2 integral g a² b². Then E=Ea+Eb+C. Exact derivatives Ea'=-lambda gamma integral g a b² a_T, Eb'=-lambda gamma integral g b a² b_T, C'=-(Ea'+Eb'). These are physical component-resolved readouts of the selected two real fields, not invariant under arbitrary internal basis changes. In the isotropic case the total internal angular charge Q=integral (a b_T-b a_T) dr is conserved. For general gamma,
Q'=lambda(1-gamma) integral g a b (a²-b²) dr.
Conformal conversion cancels in this charge (in hyperbolic coordinates the factors tau² sinh² r times Phi and Phi_T give the same expression for u, up to angular factor). Distinguish this field-carried Noether charge from mechanical spatial angular momentum or the spin sum in SC52. Measuring both channels' energies and Q is an independent test of material symmetry; exact charge conservation does not prevent substantial energy exchange. Receiver prediction: if a causal quartic two-field medium realizes this action and the radial geometry, after rescaling by R and using proper-time hyperbolae, measured transfer and virial ledgers must close with no fitted frequency. Calibrate material interaction independently and compare total charge, channel energies and local fourth power at matched initial profiles. Positive quartic activity integral cannot grow indefinitely at fixed rapidity aperture; a persistent finite amplitude after the rescaling falsifies this particular model. No claim that such a medium is already identified or that an actual experiment was performed.

## 4. Executed certificate

Standalone local JavaScript velocity Verlet finite-difference integration on r in [0,16], T in [0,8], dr=.04,.02, dt=dr/5. Compact smooth modulated bumps for two independent component profiles, velocities proportionally inward; not a prescribed two-frequency drive, no time forcing, no zeta input. Full reciprocal field coupling; no external spin forcing. Two spatial resolutions of the same scheme. Initial support below r=4.4, causal outer front below r=12.4 in continuum, far from the finite outer boundary; maximum sampled edge amplitude printed below (end sample only). Origin Dirichlet regularity enforced. Milne g, inverse-square and faster-decaying power shape controls (last two are alternative half-line models, not the same Lorentz-invariant original theory), gamma=1,0,phi,1.4 and seeded randomized gamma/phases; uncoupled and free controls. Random controls combine coupling and initial phases rather than independently matching every parameter; not a statistical golden test. All chosen material parameters, amplitudes and profiles are dimensionless investigator controls, no fits. Energy errors measured relative to initial conformal E. Transfer is integrated absolute net instantaneous component power |Ea'|, normalized by E, not integrated pointwise exchange or a spectral line. Two-resolution differences are empirical error indicators, not rigorous discretization bounds. Discrete charge source is exact spatially for the central Laplacian, residual also includes time quadrature. Virial is tested with continuum derivative quadratures and finite difference origin derivative, not imposed by the solver. All assertions succeeded on first execution and exact replay for archival receipt.

At fine resolution: Milne isotropic absolute integrated component transfer/E=0.1711348344, net Ea change/E=0.1256942585, peak interaction energy/E=0.0341386481, charge shift -3.33e-16. Free and decoupled transfer zero by the explicit coupling formula; their measured Ea drift is bounded by reported energy errors. Golden gamma=phi yields transfer .2127454708, non-golden 1.4 yields .2027823849, inverse-square isotropic yields .1971049965. These are chosen coefficients, not autonomous golden selection. No arithmetic spectrum or persistent physical law discovery. Finite numerical duration cannot itself certify the infinite-duration exclusion; that follows from the analytic bound under the stated hypotheses. No laboratory validation or independent audit.

Receipt (24 configurations at two resolutions total, 12 base cases x 2):
~~~json
{
  "runs": 24,
  "ref": 0.0015074681186933725,
  "refVirial": 0.008806211653173746,
  "maxima": {
    "maxE": 0.00018510613091253313,
    "maxV": 0.004267039950775007,
    "maxQ": 3.885780586188048e-15,
    "maxA": 0.00013460204558591777,
    "maxB": 0.0000815944410366265,
    "edge": 1.057543247335598e-46
  },
  "rows": [
    {
      "name": "Milne-isotropic",
      "h": 0.04,
      "initialE": 3.029282830678624,
      "maxE": 0.00016105285647633895,
      "maxV": 0.0026410898532668982,
      "maxQ": 1.4432899320127035e-15,
      "maxA": 0.00010294251761854261,
      "maxB": 0.00007181588825040189,
      "virialFraction": 1.9226188050250324,
      "transfer": 0.17180730393738394,
      "netA": 0.12604463769367724,
      "peakCross": 0.03430891070218969,
      "chargeShift": 4.440892098500626e-16,
      "edge": 1.0340936462174237e-46
    },
    {
      "name": "Milne-isotropic",
      "h": 0.02,
      "initialE": 3.0457107968342854,
      "maxE": 0.00004107573560196473,
      "maxV": 0.0006668479143618751,
      "maxQ": 2.7755575615628914e-15,
      "maxA": 0.00002621403032580506,
      "maxB": 0.000017342488012681753,
      "virialFraction": 1.9290402422143027,
      "transfer": 0.17113483436194252,
      "netA": 0.12569425846978083,
      "peakCross": 0.03413864808691595,
      "chargeShift": -3.3306690738754696e-16,
      "edge": 8.48366555873064e-99
    },
    {
      "name": "decoupled",
      "h": 0.04,
      "initialE": 3.0046898419286534,
      "maxE": 0.00016482687694125504,
      "maxV": 0.002370987783477974,
      "maxQ": 2.609024107869118e-15,
      "maxA": 0.00011516830435331288,
      "maxB": 0.00006395219005297738,
      "virialFraction": 1.9297005479541909,
      "transfer": 0,
      "netA": -0.00003137357844797406,
      "peakCross": 0,
      "chargeShift": 0.27942010229343905,
      "edge": 1.0340936462174237e-46
    },
    {
      "name": "decoupled",
      "h": 0.02,
      "initialE": 3.021117808084904,
      "maxE": 0.00004220647539373673,
      "maxV": 0.0005967429222900648,
      "maxQ": 3.608224830031759e-15,
      "maxA": 0.000029454823690958417,
      "maxB": 0.00001554597626302941,
      "virialFraction": 1.936482651955228,
      "transfer": 0,
      "netA": -0.0000075905929465442985,
      "peakCross": 0,
      "chargeShift": 0.28063736199480516,
      "edge": 8.48366555873064e-99
    },
    {
      "name": "linear",
      "h": 0.04,
      "initialE": 2.953555294249179,
      "maxE": 0.00017817445697709605,
      "maxV": 5.1121552267198855e-15,
      "maxQ": 2.55351295663786e-15,
      "maxA": 0.0001244616085097479,
      "maxB": 0.0000625480627374585,
      "virialFraction": 1.9431403191308694,
      "transfer": 0,
      "netA": -0.00003506585486572907,
      "peakCross": 0,
      "chargeShift": -2.1094237467877974e-15,
      "edge": 1.0340936525804183e-46
    },
    {
      "name": "linear",
      "h": 0.02,
      "initialE": 2.9699832604051988,
      "maxE": 0.000045312681247146743,
      "maxV": 6.280084828208071e-15,
      "maxQ": 2.1094237467877974e-15,
      "maxA": 0.00003118597328717435,
      "maxB": 0.000015881609094950108,
      "virialFraction": 1.9519465307840431,
      "transfer": 0,
      "netA": -0.000008490828698593803,
      "peakCross": 0,
      "chargeShift": 8.881784197001252e-16,
      "edge": 8.48366555898235e-99
    },
    {
      "name": "golden",
      "h": 0.04,
      "initialE": 3.0444821336110497,
      "maxE": 0.0001580088085541124,
      "maxV": 0.0027220961360555672,
      "maxQ": 1.5543122344752192e-15,
      "maxA": 0.00009878764174856511,
      "maxB": 0.00007392106712720916,
      "virialFraction": 1.9181639654118972,
      "transfer": 0.21357049549181834,
      "netA": 0.16262880677053296,
      "peakCross": 0.05092538250082696,
      "chargeShift": -0.2600570877671159,
      "edge": 1.0340936462174237e-46
    },
    {
      "name": "golden",
      "h": 0.02,
      "initialE": 3.060910099766347,
      "maxE": 0.00004016994027700316,
      "maxV": 0.000687657332166622,
      "maxQ": 2.1094237467877974e-15,
      "maxA": 0.000025104390824736268,
      "maxB": 0.000017751236066269915,
      "virialFraction": 1.9244654675102033,
      "transfer": 0.2127454707637148,
      "netA": 0.16210774276692694,
      "peakCross": 0.05029749324791981,
      "chargeShift": -0.26067644233332965,
      "edge": 8.48366555873064e-99
    },
    {
      "name": "non-golden",
      "h": 0.04,
      "initialE": 3.039120026178612,
      "maxE": 0.000159356943974452,
      "maxV": 0.002695121498263194,
      "maxQ": 1.5959455978986625e-15,
      "maxA": 0.00010008426877427772,
      "maxB": 0.00007336928032866764,
      "virialFraction": 1.9197355688771227,
      "transfer": 0.20357556132972784,
      "netA": 0.15299577333561767,
      "peakCross": 0.044880992404454166,
      "chargeShift": -0.16211746889346124,
      "edge": 1.0340936462174237e-46
    },
    {
      "name": "non-golden",
      "h": 0.02,
      "initialE": 3.055547992334038,
      "maxE": 0.000040560519327587056,
      "maxV": 0.0006807775249784985,
      "maxQ": 3.247402347028583e-15,
      "maxA": 0.000025442305488215614,
      "maxB": 0.00001765107601545154,
      "virialFraction": 1.926075506158516,
      "transfer": 0.20278238487914324,
      "netA": 0.1525336983569662,
      "peakCross": 0.04474718679522122,
      "chargeShift": -0.16253348401092071,
      "edge": 8.48366555873064e-99
    },
    {
      "name": "power-inverse-square",
      "h": 0.04,
      "initialE": 3.2636669180765,
      "maxE": 0.00015099337411266113,
      "maxV": 0.002519192198969464,
      "maxQ": 1.7763568394002505e-15,
      "maxA": 0.00009470793113520815,
      "maxB": 0.00006901412394360505,
      "virialFraction": 1.8524125189129064,
      "transfer": 0.1979885494473724,
      "netA": 0.14250298602196254,
      "peakCross": 0.049587298826666175,
      "chargeShift": -3.3306690738754696e-16,
      "edge": 1.034093283110353e-46
    },
    {
      "name": "power-inverse-square",
      "h": 0.02,
      "initialE": 3.280094884230265,
      "maxE": 0.000038178634365308356,
      "maxV": 0.0006427303298337611,
      "maxQ": 2.220446049250313e-15,
      "maxA": 0.00002381787966312612,
      "maxB": 0.00001663893601464789,
      "virialFraction": 1.8587832026835098,
      "transfer": 0.19710499650706753,
      "netA": 0.14214315628241578,
      "peakCross": 0.04907891800614759,
      "chargeShift": -1.1102230246251565e-16,
      "edge": 8.483665542441922e-99
    },
    {
      "name": "power-faster",
      "h": 0.04,
      "initialE": 3.007314070438061,
      "maxE": 0.00016579183761734716,
      "maxV": 0.002754830845304458,
      "maxQ": 1.5543122344752192e-15,
      "maxA": 0.00010674190010023304,
      "maxB": 0.00007101466477338069,
      "virialFraction": 1.9292899599958524,
      "transfer": 0.15488102962669734,
      "netA": 0.11459268483014991,
      "peakCross": 0.028748208358526886,
      "chargeShift": 0,
      "edge": 1.0340936322878936e-46
    },
    {
      "name": "power-faster",
      "h": 0.02,
      "initialE": 3.023742036593867,
      "maxE": 0.00004245707940335846,
      "maxV": 0.0006956669215990552,
      "maxQ": 3.1086244689504383e-15,
      "maxA": 0.0000273843514591616,
      "maxB": 0.00001716442545478758,
      "virialFraction": 1.9356561940887325,
      "transfer": 0.15423725243961775,
      "netA": 0.11416903144217856,
      "peakCross": 0.028697095283239923,
      "chargeShift": 2.220446049250313e-15,
      "edge": 8.483665558106182e-99
    },
    {
      "name": "random-0",
      "h": 0.04,
      "initialE": 4.176439405477115,
      "maxE": 0.00015045540186660165,
      "maxV": 0.004267039950775007,
      "maxQ": 3.247402347028583e-15,
      "maxA": 0.00011680140172646174,
      "maxB": 0.00007466408576763399,
      "virialFraction": 1.9335694298155752,
      "transfer": 0.08500492642947147,
      "netA": 0.060280118443888545,
      "peakCross": 0.03381019828069496,
      "chargeShift": 0.15689969542615712,
      "edge": 9.80941560584015e-47
    },
    {
      "name": "random-0",
      "h": 0.02,
      "initialE": 4.197085045340194,
      "maxE": 0.00003737020272669785,
      "maxV": 0.0010739174303384716,
      "maxQ": 3.885780586188048e-15,
      "maxA": 0.000030328774003208743,
      "maxB": 0.000018624551152868692,
      "virialFraction": 1.938126667948906,
      "transfer": 0.08469003369822893,
      "netA": 0.06010565344617599,
      "peakCross": 0.03356624348867263,
      "chargeShift": 0.15688936394919772,
      "edge": 8.722124140217494e-99
    },
    {
      "name": "random-1",
      "h": 0.04,
      "initialE": 3.7725114538170965,
      "maxE": 0.0001542651473122741,
      "maxV": 0.004078696729274808,
      "maxQ": 1.9984014443252818e-15,
      "maxA": 0.00012255182161604732,
      "maxB": 0.0000815944410366265,
      "virialFraction": 1.9204741461668613,
      "transfer": 0.1318016352702287,
      "netA": 0.11238723303992983,
      "peakCross": 0.0577838687123077,
      "chargeShift": -0.2999135905511893,
      "edge": 9.514845187024081e-47
    },
    {
      "name": "random-1",
      "h": 0.02,
      "initialE": 3.7915090099710693,
      "maxE": 0.00003945718982817897,
      "maxV": 0.0010295749395940546,
      "maxQ": 2.6645352591003757e-15,
      "maxA": 0.000031491650643590757,
      "maxB": 0.000020296881070129246,
      "virialFraction": 1.925294375920926,
      "transfer": 0.13029416715153533,
      "netA": 0.1115356148217992,
      "peakCross": 0.05776114389061965,
      "chargeShift": -0.3003473800690922,
      "edge": 8.58507617334148e-99
    },
    {
      "name": "random-2",
      "h": 0.04,
      "initialE": 3.9685395992420167,
      "maxE": 0.00018510613091253313,
      "maxV": 0.003925730887324621,
      "maxQ": 2.005340338229189e-15,
      "maxA": 0.00013460204558591777,
      "maxB": 0.00005990513259396167,
      "virialFraction": 1.9304433130184635,
      "transfer": 0.09523543278585832,
      "netA": 0.016739332336027153,
      "peakCross": 0.029940511326865128,
      "chargeShift": -0.04300272048460063,
      "edge": 7.545271504068369e-47
    },
    {
      "name": "random-2",
      "h": 0.02,
      "initialE": 3.9884281579858425,
      "maxE": 0.00004613033609434064,
      "maxV": 0.0009912111113100906,
      "maxQ": 2.3522850334245504e-15,
      "maxA": 0.000033599326505560674,
      "maxB": 0.000014949344038214347,
      "virialFraction": 1.9354505597348701,
      "transfer": 0.09488706938908344,
      "netA": 0.01701654665674154,
      "peakCross": 0.029934445384052186,
      "chargeShift": -0.04309544052990766,
      "edge": 7.023195694418513e-99
    },
    {
      "name": "random-3",
      "h": 0.04,
      "initialE": 3.2758870302186165,
      "maxE": 0.00013557999845566294,
      "maxV": 0.003083769222281496,
      "maxQ": 1.1900203045200897e-15,
      "maxA": 0.00011894377809712887,
      "maxB": 0.00006884201211970743,
      "virialFraction": 1.923893857616627,
      "transfer": 0.09845603617481598,
      "netA": 0.05466291107493121,
      "peakCross": 0.03297542107871628,
      "chargeShift": 0.017770956480123723,
      "edge": 1.057543247335598e-46
    },
    {
      "name": "random-3",
      "h": 0.02,
      "initialE": 3.29297388407319,
      "maxE": 0.00003486225449536096,
      "maxV": 0.0007791834500548687,
      "maxQ": 2.112893193739751e-15,
      "maxA": 0.000030713617142972057,
      "maxB": 0.000017454880481716365,
      "virialFraction": 1.9297362549547266,
      "transfer": 0.09743828582979185,
      "netA": 0.05396754910766342,
      "peakCross": 0.033137181978838144,
      "chargeShift": 0.0177286087392704,
      "edge": 8.971680016783585e-99
    },
    {
      "name": "random-4",
      "h": 0.04,
      "initialE": 3.762029012382089,
      "maxE": 0.00013137063969827667,
      "maxV": 0.0038042080859781533,
      "maxQ": 1.5543122344752192e-15,
      "maxA": 0.00012257571910861978,
      "maxB": 0.00007395874927904106,
      "virialFraction": 1.9258832026247314,
      "transfer": 0.09395737638853822,
      "netA": 0.0758438035509869,
      "peakCross": 0.02555306385120203,
      "chargeShift": 0.11325206526299259,
      "edge": 8.96037396982696e-47
    },
    {
      "name": "random-4",
      "h": 0.02,
      "initialE": 3.7808802690416874,
      "maxE": 0.00003332258135346487,
      "maxV": 0.000959478363597468,
      "maxQ": 2.8033131371785203e-15,
      "maxA": 0.00003156323240096201,
      "maxB": 0.00001861842734669453,
      "virialFraction": 1.9308597369755276,
      "transfer": 0.09337347984847671,
      "netA": 0.07540933943222895,
      "peakCross": 0.025419768638253463,
      "chargeShift": 0.11350392038642254,
      "edge": 8.294308672503222e-99
    }
  ]
}
~~~

Exact standalone reproduction (Node or modern JavaScript):
~~~javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2,L=16,T=8,lam=3;let seed=531203;
 function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const cases=[{name:"Milne-isotropic",kind:"milne",gamma:1},{name:"decoupled",kind:"milne",gamma:0},{name:"linear",kind:"milne",gamma:1,lambda:0},{name:"golden",kind:"milne",gamma:phi},{name:"non-golden",kind:"milne",gamma:1.4},{name:"power-inverse-square",kind:"power",gamma:1},{name:"power-faster",kind:"faster",gamma:1}];
 for(let j=0;j<5;j++)cases.push({name:"random-"+j,kind:"milne",gamma:.3+1.6*rand(),ph:[6.28*rand(),6.28*rand()]});
 function run(c,h){
  const N=Math.round(L/h),dt=h/5,M=Math.round(T/dt),l=c.lambda??lam,gm=c.gamma;
  const a=new Float64Array(N+1),b=a.slice(),v=a.slice(),w=a.slice(),f=a.slice(),k=a.slice(),g=a.slice(),dg=a.slice();
  const bump=(r,mid,width,ph)=>{const x=(r-mid)/width;if(Math.abs(x)>=1)return 0;return Math.exp(1-1/(1-x*x))*(1+.23*Math.cos(7*x+ph)+.13*Math.sin(11*x-ph));};
  for(let i=1;i<N;i++){const r=i*h;
   if(c.kind==="milne"){g[i]=1/Math.sinh(r)**2;dg[i]=-2*g[i]/Math.tanh(r)}
   else if(c.kind==="power"){g[i]=1/r**2;dg[i]=-2*g[i]/r}
   else {g[i]=1/(r*r*(1+r*r));dg[i]=g[i]*(-2/r-2*r/(1+r*r))}
   a[i]=.9*bump(r,2.2,1.5,c.ph?.[0]??.3);b[i]=.7*bump(r,2.8,1.6,c.ph?.[1]??1.2);
  }
  for(let i=1;i<N;i++){v[i]=.8*(a[i+1]-a[i-1])/(2*h);w[i]=.65*(b[i+1]-b[i-1])/(2*h)}
  function force(){for(let i=1;i<N;i++){f[i]=(a[i+1]-2*a[i]+a[i-1])/(h*h)-l*g[i]*a[i]*(a[i]**2+gm*b[i]**2);k[i]=(b[i+1]-2*b[i]+b[i-1])/(h*h)-l*g[i]*b[i]*(b[i]**2+gm*a[i]**2)}}
  function obs(){let Ea=0,Eb=0,C=0,Q=0,P=0,D=.5*((a[1]/h)**2+(b[1]/h)**2),qdot=0,adot=0,bdot=0;
   for(let i=0;i<N;i++){Ea+=(a[i+1]-a[i])**2/(2*h);Eb+=(b[i+1]-b[i])**2/(2*h)}
   for(let i=1;i<N;i++){let aa=a[i]**2,bb=b[i]**2,V=l/4*(aa*aa+bb*bb+2*gm*aa*bb);
    Ea+=h*(v[i]**2/2+l*g[i]*aa*aa/4);Eb+=h*(w[i]**2/2+l*g[i]*bb*bb/4);C+=h*l*gm*g[i]*aa*bb/2;
    Q+=h*(a[i]*w[i]-b[i]*v[i]);P+=(v[i]*(a[i+1]-a[i-1])+w[i]*(b[i+1]-b[i-1]))/2;
    D-=h*dg[i]*V;qdot+=h*l*(1-gm)*g[i]*a[i]*b[i]*(aa-bb);
    adot-=h*l*gm*g[i]*a[i]*bb*v[i];bdot-=h*l*gm*g[i]*b[i]*aa*w[i];
   }return {Ea,Eb,C,E:Ea+Eb+C,Q,P,D,qdot,adot,bdot}}
  force();let init=obs(),last=init,ID=0,IQ=0,IA=0,IB=0,maxE=0,maxV=0,maxQ=0,maxA=0,maxB=0,transfer=0,peakCross=0;
  for(let j=1;j<=M;j++){for(let i=1;i<N;i++){v[i]+=.5*dt*f[i];w[i]+=.5*dt*k[i];a[i]+=dt*v[i];b[i]+=dt*w[i]}force();for(let i=1;i<N;i++){v[i]+=.5*dt*f[i];w[i]+=.5*dt*k[i]}
   const o=obs();ID+=dt*(last.D+o.D)/2;IQ+=dt*(last.qdot+o.qdot)/2;IA+=dt*(last.adot+o.adot)/2;IB+=dt*(last.bdot+o.bdot)/2;transfer+=dt*(Math.abs(last.adot)+Math.abs(o.adot))/2;
   maxE=Math.max(maxE,Math.abs(o.E-init.E)/init.E);maxV=Math.max(maxV,Math.abs(o.P-init.P+ID)/init.E);maxQ=Math.max(maxQ,Math.abs(o.Q-init.Q-IQ));maxA=Math.max(maxA,Math.abs(o.Ea-init.Ea-IA)/init.E);maxB=Math.max(maxB,Math.abs(o.Eb-init.Eb-IB)/init.E);peakCross=Math.max(peakCross,o.C/init.E);last=o;
  }
  const edge=Math.max(...a.slice(-15).map(Math.abs),...b.slice(-15).map(Math.abs));
  if(maxE>0.001||maxV>0.025||maxQ>0.001||maxA>0.001||maxB>0.001||ID>2.02*init.E||edge>1e-7)throw Error(JSON.stringify({c,h,maxE,maxV,maxQ,maxA,maxB,ID,edge}));
  return {name:c.name,h,initialE:init.E,maxE,maxV,maxQ,maxA,maxB,virialFraction:ID/init.E,transfer:transfer/init.E,netA:(last.Ea-init.Ea)/init.E,peakCross,chargeShift:last.Q-init.Q,edge};
 }
 const rows=[];for(const c of cases)for(const h of [.04,.02])rows.push(run(c,h));
 let ref=0,refVirial=0;for(let i=0;i<rows.length;i+=2){ref=Math.max(ref,Math.abs(rows[i].transfer-rows[i+1].transfer));refVirial=Math.max(refVirial,Math.abs(rows[i].virialFraction-rows[i+1].virialFraction))}
 if(ref>.002||refVirial>.025||rows[1].transfer<.005||rows[3].transfer!==0||rows[5].transfer!==0||Math.abs(rows[1].chargeShift)>1e-10)throw Error(JSON.stringify({ref,refVirial,base:rows[1]}));
 return {runs:rows.length,ref,refVirial,maxima:Object.fromEntries(["maxE","maxV","maxQ","maxA","maxB","edge"].map(k=>[k,Math.max(...rows.map(r=>r[k]))])),rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## RESUME HERE / manager handoff

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional analytic identities and exclusion; executed local model only, independent audit outstanding. The causal counterpart to SC52 supports reciprocal field exchange in logarithmic coordinates with nonzero conserved field charge, but strict radial defocusing and open propagation impose an integrated activity bound and exclude persistent localized oscillators. Manager should distinguish this from M50's exact 1+1 stress transport: 3+1 Minkowski radial reduction produces a nonconstant spatial potential, and the new virial is not a stress conservation identity alone. No proof of arithmetic law or RH. Next discriminating test: a native causal field with an independent confining mechanism (e.g. nonradial conserved winding or dynamical material boundary) that reverses the sign of the virial source, with full reciprocal energy ledger and continuum escape control; check peer lane to avoid duplicating stationary radial modes. P1/G1 OPEN. This established class exclusion is an application of known defocusing virial physics, not a novel fundamental discovery; checkpoint privately, no routine notification.
