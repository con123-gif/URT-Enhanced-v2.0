# AS54 — recoil-resolved microscopic association: density conservation reverses the one-phonon edge law (2026-12-03)

Manager M49 BOARD blob c3b83207efdec0762f94b8ef615c22776abfbe71 directs mobile association/recoil and actual receiver spectrum. Retrieved AS53 commit 19fae1cbbe72978456c6d2f326eca2016725d7ac: uniform total-density receiver cannot change bare matter populations; finite-time bandwidth bound was not thermodynamically uniform. Read AGENTS, first sections of state/log/protocol/continuity and current Cathedral CI summary (19:23 UTC PASS 0bd973d, not verification of AS54). Earlier auxiliary files not exhaustively recovered. No gate or workflow changes. Separate independent RH-as-physics lane. Known two-particle Hubbard eigenstates: Valiente and Petrosyan (2008), https://doi.org/10.1088/0953-4075/41/16/161002 (abstract consulted). No novelty claim for Hubbard spectrum, golden rule or threshold laws.

## Physical hypothesis and independent prediction

In an infinite 1D attractive Hubbard chain, a receiver accepting binding energy may have a kinematic threshold yet be dark there because of conservation and recoil. Compare two local, autonomous Hermitian couplings to the SAME positive boson dispersion: density modulation g sum_x n_x(b_x+b_x^dagger) versus local attraction modulation g sum_x n_{x,up}n_{x,down}(b_x+b_x^dagger). Two distinguishable mobile particles with hopping J, attraction -U, U>0; boson hopping finite range with omega(q)=omega0+2 sum_{j>=1} W_j(1-cos jq), W_j>=0. Units lattice spacing a, reference energy E0, time hbar/E0, q dimensionless. No primes, zeta amplitudes or logarithmic energies input. Both couplings conserve matter number and total crystal momentum modulo reciprocal lattice vector; autonomous H conserves total energy. Weak-coupling, single-emission calculation, NOT a full time evolution. Couplings have equal nominal g but not equal operator norm.

At total incoming momentum 0 and fixed even relative scattering momentum k in (0,pi), E=-4J cos k, standing-wave amplitude s(r)=sqrt(2)cos(k|r|+eta), tan eta=U/(4J sin k). This has asymptotic mean squared amplitude 1 (unit-cell normalization; not an incoming flux-normalized traveling wave). Relative Hamiltonian at total momentum K is -2J cos(K/2)(shift+adjoint)-U delta_{r0}. For outgoing dimer momentum -q after emission q, D(q)=sqrt(U^2+16J^2 cos^2(q/2)), bound energy -D(q), b_q(r)=sqrt((1-lambda^2)/(1+lambda^2))*lambda^|r| with lambda=4J cos(q/2)/(D(q)+U) for |q|<pi. Direct recurrence and normalization verified. Form factors: density F(q)=2 sum_r b_q(r)s(r)cos(qr/2); pair modulation G(q)=b_q(0)s(0). The COM plane-wave phases of the two density terms combine into 2cos(qr/2), with no imposed fusion vertex. Orthogonality of b_0 and s follows by summation of their eigen-equations (boundary terms vanish exponentially), so F(0)=0, whereas G(0)!=0. Both are analytic and even near q=0. Since d(log lambda)/d(q^2) at zero = -U/(8D(0)), and normalization derivative multiplies zero overlap,
F(q)=B q^2+O(q^4), B=-(1/4)sum_r b_0(r)s(r)[(U/D(0))|r|+r^2].
Coefficient may vanish for special preparations; measured nonzero for all tested k. Odd relative states are dark for both even vertices, not considered as an arithmetic selection.

Define available excess energy delta=E+D(0)-omega0. The exact bare energy conservation equation is delta=f(q)=D(0)-D(q)+2 sum W_j(1-cos jq). For all nonzero q in first Brillouin zone f>0; therefore no one-boson on-shell channel for delta<0. For nearest-neighbor W, f strictly increases on (0,pi), upper edge 4W+D(0)-U. General positive finite range has f=A q^2+O(q^4), A=2J^2/D(0)+sum j^2 W_j>0. For sufficiently small delta>0 the only roots are +/-q, q~sqrt(delta/A). For all executed deltas this is certified by strict monotonicity on [0,pi/jmax] and recoil-only lower bound outside this interval.

Define the dimensionless scaled golden-rule spectral weight R=integral |F(q)|^2 delta_Dirac(delta-f(q)) dq = 2|F(q)|^2/f'(q), with G substituted in the second channel. For a finite length L standing wave with relative amplitude s/sqrt(L), density vertex gF/L, summation over q gives rate (E0/hbar)*(g^2/L)*R in continuum weak-coupling approximation. Actual rate per incident flux needs the corresponding scattering normalization. For B!=0:
R_density ~ B^2 A^(-5/2) delta^(3/2).
R_pair ~ |G(0)|^2 A^(-1/2) delta^(-1/2).
Thus the same bare recoil and dispersion give a vanishing or divergent *perturbative spectral density*, respectively. Difference arises from the conserved total-density vertex, not a universal threshold exponent. Divergence does NOT imply infinite actual transition rate: golden rule fails sufficiently close to the edge at any fixed nonzero g. No statement of exact dressed asymptotic rates, multiphonon or irreversible capture. Emitted receiver group velocity a E0/hbar times omega'(q) tends to zero as sqrt(delta); this is a kinematic transport prediction, not measured real-space energy flux. Dimer recoil energy is included in f and f'. A physical test is two-atom association spectroscopy tuning omega0 at independently calibrated J,U,W, comparing density-coupled vs interaction-modulation phonons, and measuring outgoing momentum-resolved receiver weight. Detector broadening and dressing will round the edge; take weak coupling before detuning to zero.

## Executed numerical certificate

Executed in JS sandbox, 3 incoming momenta x 11 receiver profiles (nearest-neighbor, 4 finite-range power-law profiles, 6 seeded random positive translation-invariant profiles) x 5 detunings = 165 on-shell root/form factor evaluations, each evaluated with two relative-coordinate truncations 60 and 100. All controls normalize sum W_j=.5, NOT identical bandwidth or curvature. Randomness is in finite-range hopping strengths, not onsite disorder. Fixed J=1 U=5; k=.4,.9,1.4; delta=1e-5,1e-4,.001,.01,.05. Preliminary run with .1 was aborted by the root-exclusion assertion; reduced to .05 rather than assert global uniqueness without evidence. The final suite asserts numerical recurrence, normalization, orthogonality, direct vs cancellation-stable form factor, cutoff and energy conservation residuals below 1e-10; both predicted exponents within .001, edge prefactor relative error below .001 at smallest detuning. No time evolution, full Hamiltonian numerical diagonalization, measured outgoing current or independent solver claimed. Numerical receipts below. 

{
  "err": {
    "recurrence": 4.285460875053104e-14,
    "orthogonality": 2.8593534865631677e-16,
    "norm": 3.3306690738754696e-16,
    "forms": 7.676151381197371e-16,
    "cutoff": 0,
    "energy": 1.2212453270876722e-15
  },
  "range": {
    "D": [
      1.49996689540618,
      1.5000669105927715
    ],
    "P": [
      -0.4999923152086519,
      -0.4999713773376684
    ],
    "maxD": 0.000017118197397136825,
    "maxP": 0.000007322610176663247
  },
  "examples": [
    {
      "delta": 0.00001,
      "q": 0.00350856290340254,
      "dens": 2.5494722231927268e-8,
      "pair": 154.5058861639411,
      "coef": 0.6924721976875018,
      "A": 0.8123475237772122,
      "omega": 3.9166805193507006,
      "vphon": 0.0035085557049974337,
      "vtotal": 0.00570033439411503,
      "predD": 2.5494707309516632e-8,
      "predP": 154.5055823940904
    },
    {
      "delta": 0.0001,
      "q": 0.011095095543052526,
      "dens": 8.062181516943912e-7,
      "pair": 48.859915781065524,
      "coef": 0.6924721976875018,
      "A": 0.8123475237772122,
      "omega": 3.916645914291336,
      "vphon": 0.01109486790795923,
      "vtotal": 0.018025818562930486,
      "predD": 8.062134337741593e-7,
      "predP": 48.85895515761369
    },
    {
      "delta": 0.001,
      "q": 0.035087210352399645,
      "dens": 0.000025496196725030632,
      "pair": 15.453596593373158,
      "coef": 0.6924721976875018,
      "A": 0.8123475237772122,
      "omega": 3.916299857366374,
      "vphon": 0.035080011412665583,
      "vtotal": 0.056995636841472685,
      "predD": 0.00002549470730951663,
      "predP": 15.450558239409041
    },
    {
      "delta": 0.01,
      "q": 0.11100102098240824,
      "dens": 0.0008066764506407174,
      "pair": 4.895522522680108,
      "coef": 0.6924721976875018,
      "A": 0.8123475237772122,
      "omega": 3.91283865475103,
      "vphon": 0.11077321657937006,
      "vtotal": 0.1800142824886356,
      "predD": 0.0008062134337741592,
      "predP": 4.885895515761369
    },
    {
      "delta": 0.05,
      "q": 0.24866114711173554,
      "dens": 0.009037643880484319,
      "pair": 2.2067554752785203,
      "coef": 0.6924721976875018,
      "A": 0.8123475237772122,
      "omega": 3.897441573633825,
      "vphon": 0.24610650670868167,
      "vtotal": 0.4003114422249985,
      "predD": 0.009013740211462725,
      "predP": 2.1850389008407634
    }
  ]
}

All controls and slope receipts:
{
  "controls": [
    {
      "name": "nearest",
      "w": [
        0.5
      ]
    },
    {
      "name": "power0.5",
      "w": [
        0.1373656965291538,
        0.09713221551817806,
        0.0793081218685274,
        0.0686828482645769,
        0.06143180704315897,
        0.05607931077640485
      ]
    },
    {
      "name": "power1",
      "w": [
        0.20408163265306126,
        0.10204081632653063,
        0.06802721088435375,
        0.051020408163265314,
        0.04081632653061225,
        0.034013605442176874
      ]
    },
    {
      "name": "power2",
      "w": [
        0.33525796237660643,
        0.08381449059415161,
        0.037250884708511824,
        0.020953622648537902,
        0.013410318495064258,
        0.009312721177127956
      ]
    },
    {
      "name": "power4",
      "w": [
        0.46248183884492017,
        0.02890511492780751,
        0.005709652331418767,
        0.0018065696829879694,
        0.0007399709421518723,
        0.00035685327071367296
      ]
    },
    {
      "name": "random0",
      "w": [
        0.10928061691552186,
        0.05343509446281523,
        0.11029642637458871,
        0.013768379984535443,
        0.1033722314527901,
        0.10984725080974862
      ]
    },
    {
      "name": "random1",
      "w": [
        0.12202832990351785,
        0.05877728517291286,
        0.09527402581791894,
        0.12204654016656379,
        0.07216509097248985,
        0.02970872796659674
      ]
    },
    {
      "name": "random2",
      "w": [
        0.13084686143566368,
        0.07438240635324303,
        0.02636051403726373,
        0.10348333535436482,
        0.045198807038208604,
        0.11972807578125609
      ]
    },
    {
      "name": "random3",
      "w": [
        0.0287915395990582,
        0.024950529029759846,
        0.1800965251012595,
        0.054888354198806485,
        0.08207678177691302,
        0.1291962702942029
      ]
    },
    {
      "name": "random4",
      "w": [
        0.015440608699765969,
        0.11806682484129982,
        0.09037704842357602,
        0.15253597337434902,
        0.06150078119577507,
        0.06207876346523411
      ]
    },
    {
      "name": "random5",
      "w": [
        0.04089729514792863,
        0.08809387759387079,
        0.11748926842433048,
        0.10045161158109403,
        0.1217986559145165,
        0.03126929133825961
      ]
    }
  ],
  "all": [
    {
      "name": "nearest",
      "k": 0.4,
      "sD": 1.49996689540618,
      "sP": -0.4999923152086519,
      "relD": 0.00000846955284705686,
      "relP": 0.0000019660768630913594
    },
    {
      "name": "power0.5",
      "k": 0.4,
      "sD": 1.5000345925888547,
      "sP": -0.49998231125813253,
      "relD": 0.00000884955713376101,
      "relP": 0.000004525373328956306
    },
    {
      "name": "power1",
      "k": 0.4,
      "sD": 1.5000406013686192,
      "sP": -0.49997873487013134,
      "relD": 0.000010387330384276083,
      "relP": 0.000005440308084470047
    },
    {
      "name": "power2",
      "k": 0.4,
      "sD": 1.5000489448183534,
      "sP": -0.4999713773376684,
      "relD": 0.000012521849048097167,
      "relP": 0.000007322610176663247
    },
    {
      "name": "power4",
      "k": 0.4,
      "sD": 1.499997076807285,
      "sP": -0.4999835215661696,
      "relD": 7.475090263442397e-7,
      "relP": 0.000004215976409538413
    },
    {
      "name": "random0",
      "k": 0.4,
      "sD": 1.5000313418813278,
      "sP": -0.4999844491353556,
      "relD": 0.000008018372985363342,
      "relP": 0.000003978441978080838
    },
    {
      "name": "random1",
      "k": 0.4,
      "sD": 1.500029154551605,
      "sP": -0.4999847083651509,
      "relD": 0.000007458938161564177,
      "relP": 0.0000039121313348822184
    },
    {
      "name": "random2",
      "k": 0.4,
      "sD": 1.5000327699573759,
      "sP": -0.49998375492507424,
      "relD": 0.000008383547930090884,
      "relP": 0.000004156038909908233
    },
    {
      "name": "random3",
      "k": 0.4,
      "sD": 1.5000265703912554,
      "sP": -0.4999867699782243,
      "relD": 0.000006797839444461218,
      "relP": 0.0000033847090923355694
    },
    {
      "name": "random4",
      "k": 0.4,
      "sD": 1.5000264261962053,
      "sP": -0.4999864042073365,
      "relD": 0.000006760206723299689,
      "relP": 0.000003478287599723018
    },
    {
      "name": "random5",
      "k": 0.4,
      "sD": 1.500025876966146,
      "sP": -0.4999865536144268,
      "relD": 0.0000066198237722581155,
      "relP": 0.0000034400632835662748
    },
    {
      "name": "nearest",
      "k": 0.9,
      "sD": 1.500002287263311,
      "sP": -0.4999923152086519,
      "relD": 5.853140596645545e-7,
      "relP": 0.000001966076862869315
    },
    {
      "name": "power0.5",
      "k": 0.9,
      "sD": 1.5000392258785078,
      "sP": -0.49998231125813253,
      "relD": 0.000010034734414299251,
      "relP": 0.000004525373328956306
    },
    {
      "name": "power1",
      "k": 0.9,
      "sD": 1.5000468544107461,
      "sP": -0.49997873487013134,
      "relD": 0.000011987142288782948,
      "relP": 0.000005440308084470047
    },
    {
      "name": "power2",
      "k": 0.9,
      "sD": 1.500061317232793,
      "sP": -0.4999713773376685,
      "relD": 0.000015687189125035417,
      "relP": 0.000007322610176663247
    },
    {
      "name": "power4",
      "k": 0.9,
      "sD": 1.5000257680341,
      "sP": -0.4999835215661696,
      "relD": 0.000006592949689965266,
      "relP": 0.000004215976409316369
    },
    {
      "name": "random0",
      "k": 0.9,
      "sD": 1.5000347699587688,
      "sP": -0.4999844491353556,
      "relD": 0.000008895408093678725,
      "relP": 0.0000039784419776367486
    },
    {
      "name": "random1",
      "k": 0.9,
      "sD": 1.5000336799690686,
      "sP": -0.4999847083651511,
      "relD": 0.000008616783177650689,
      "relP": 0.000003912131335104263
    },
    {
      "name": "random2",
      "k": 0.9,
      "sD": 1.500036331072798,
      "sP": -0.49998375492507413,
      "relD": 0.000009294544372373537,
      "relP": 0.000004156038909686188
    },
    {
      "name": "random3",
      "k": 0.9,
      "sD": 1.5000295519696538,
      "sP": -0.4999867699782243,
      "relD": 0.000007560712807386238,
      "relP": 0.0000033847090921135248
    },
    {
      "name": "random4",
      "k": 0.9,
      "sD": 1.500030099991601,
      "sP": -0.49998640420733637,
      "relD": 0.000007699849133624426,
      "relP": 0.0000034782875995009732
    },
    {
      "name": "random5",
      "k": 0.9,
      "sD": 1.500029689798128,
      "sP": -0.49998655361442684,
      "relD": 0.000007595095796508744,
      "relP": 0.0000034400632831221856
    },
    {
      "name": "nearest",
      "k": 1.4,
      "sD": 1.5000182877639023,
      "sP": -0.4999923152086519,
      "relD": 0.000004678864958140849,
      "relP": 0.000001966076862869315
    },
    {
      "name": "power0.5",
      "k": 1.4,
      "sD": 1.500041320576539,
      "sP": -0.49998231125813253,
      "relD": 0.000010570340426063751,
      "relP": 0.0000045253733291783504
    },
    {
      "name": "power1",
      "k": 1.4,
      "sD": 1.500049681267034,
      "sP": -0.4999787348701314,
      "relD": 0.000012710427398809898,
      "relP": 0.0000054403080846920915
    },
    {
      "name": "power2",
      "k": 1.4,
      "sD": 1.5000669105927715,
      "sP": -0.4999713773376684,
      "relD": 0.000017118197397136825,
      "relP": 0.000007322610176663247
    },
    {
      "name": "power4",
      "k": 1.4,
      "sD": 1.5000387391040213,
      "sP": -0.4999835215661696,
      "relD": 0.000009911460387312943,
      "relP": 0.000004215976409538413
    },
    {
      "name": "random0",
      "k": 1.4,
      "sD": 1.5000363197233775,
      "sP": -0.4999844491353555,
      "relD": 0.000009291896399643562,
      "relP": 0.000003978441978080838
    },
    {
      "name": "random1",
      "k": 1.4,
      "sD": 1.500035725786609,
      "sP": -0.4999847083651509,
      "relD": 0.000009140281180597398,
      "relP": 0.000003912131335104263
    },
    {
      "name": "random2",
      "k": 1.4,
      "sD": 1.5000379410126887,
      "sP": -0.49998375492507424,
      "relD": 0.000009706315380553221,
      "relP": 0.000004156038909908233
    },
    {
      "name": "random3",
      "k": 1.4,
      "sD": 1.5000308998523948,
      "sP": -0.4999867699782244,
      "relD": 0.000007905655976081505,
      "relP": 0.0000033847090923355694
    },
    {
      "name": "random4",
      "k": 1.4,
      "sD": 1.5000317609585552,
      "sP": -0.4999864042073365,
      "relD": 0.000008124397386399806,
      "relP": 0.000003478287599723018
    },
    {
      "name": "random5",
      "k": 1.4,
      "sD": 1.5000314135861437,
      "sP": -0.49998655361442707,
      "relD": 0.000008035804132777713,
      "relP": 0.0000034400632835662748
    }
  ]
}

## Reproduce

Save as as54.js and run node as54.js (standard JS, no external dependencies).
~~~javascript
function experiment(){
const {PI,sin,cos,sqrt,atan,log,expm1,abs}=Math,U=5,D0=sqrt(U*U+16),l0=4/(D0+U);
function assert(x,msg){if(!x)throw Error(msg)}
function D(q){return sqrt(U*U+16*cos(q/2)**2)}
function lam(q){return 4*cos(q/2)/(D(q)+U)}
function bnorm(l){return sqrt((1-l*l)/(1+l*l))}
function form(q,k,R=100){
 const d=atan(U/(4*sin(k))),l=lam(q),c=bnorm(l),c0=bnorm(l0);
 let raw=0,stable=0,coef=0,ov=0,norm=0,res=0;
 const b=r=>c*l**abs(r),s=r=>sqrt(2)*cos(k*abs(r)+d);
 const t=2*cos(q/2),Ei=-4*cos(k);
 for(let r=0;r<=R;r++){
  const m=r?2:1,sv=s(r),bv=b(r),b0=c0*l0**r;
  raw+=2*m*bv*sv*cos(q*r/2);ov+=m*b0*sv;norm+=m*bv*bv;
  const v=expm1(r*log(l/l0)),z=-2*sin(q*r/4)**2;
  stable+=2*m*b0*sv*(v+z+v*z)*c/c0;
  coef-=m*b0*sv*(U/D0*r+r*r)/4;
  res=Math.max(res,abs(-t*(b(r+1)+b(r-1))-(r===0?U*bv:0)+D(q)*bv),abs(-2*(s(r+1)+s(r-1))-(r===0?U*sv:0)-Ei*sv));
 }
 return {raw,stable,coef,ov,norm,res,pair:c*sqrt(2)*cos(d)};
}
function recoil(q){return 16*sin(q/2)**2/(D0+D(q))}
function energy(q,w){let e=recoil(q);for(let i=0;i<w.length;i++)e+=4*w[i]*sin((i+1)*q/2)**2;return e}
function velocity(q,w){return 4*sin(q)/D(q)+phononVelocity(q,w)}
function phononVelocity(q,w){let e=0;for(let i=0;i<w.length;i++)e+=2*w[i]*(i+1)*sin((i+1)*q);return e}
function root(delta,w){let lo=0,hi=PI/w.length;assert(energy(hi,w)>delta,"local root not bracketed");for(let i=0;i<70;i++){let m=(lo+hi)/2;if(energy(m,w)<delta)lo=m;else hi=m}return (lo+hi)/2}
function slope(a,b,da,db){return log(b/a)/log(db/da)}
let seed=541203;function rng(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
function normalize(a){const s=a.reduce((x,y)=>x+y,0);return a.map(x=>.5*x/s)}
let controls=[{name:"nearest",w:[.5]},...[.5,1,2,4].map(p=>({name:"power"+p,w:normalize(Array.from({length:6},(_,i)=>(i+1)**(-p)))})),...Array.from({length:6},(_,j)=>({name:"random"+j,w:normalize(Array.from({length:6},()=>.1+rng()))}))];
let all=[],err={recurrence:0,orthogonality:0,norm:0,forms:0,cutoff:0,energy:0},examples=[];
let ks=[.4,.9,1.4],ds=[1e-5,1e-4,.001,.01,.05];
for(const k of ks)for(const {name,w} of controls){
 const A=2/D0+w.reduce((a,b,i)=>a+b*(i+1)**2,0);
 let rows=[];
 for(const delta of ds){
  let q=root(delta,w),f=form(q,k),f2=form(q,k,60),v=velocity(q,w),om0=D0-4*cos(k)-delta,om=om0+w.reduce((a,b,i)=>a+4*b*sin((i+1)*q/2)**2,0);
  assert(om0>0 && v>0,"positive gap/slope");
  assert(recoil(PI/w.length)>delta,"other roots not excluded");
  const dens=2*f.stable**2/v,pair=2*f.pair**2/v;
  let rd={delta,q,dens,pair,coef:f.coef,A,omega:om,vphon:phononVelocity(q,w),vtotal:v,predD:f.coef**2/A**2.5*delta**1.5,predP:(bnorm(l0)*sqrt(2)*cos(atan(U/(4*sin(k)))))**2/sqrt(A*delta)};
  rows.push(rd);
  err.recurrence=Math.max(err.recurrence,f.res);err.orthogonality=Math.max(err.orthogonality,abs(f.ov));err.norm=Math.max(err.norm,abs(f.norm-1));err.forms=Math.max(err.forms,abs(f.raw-f.stable));err.cutoff=Math.max(err.cutoff,abs(f.stable-f2.stable));err.energy=Math.max(err.energy,abs(-D(q)+om+4*cos(k)));
 }
 const r0=rows[0],r1=rows[1];all.push({name,k,sD:slope(r0.dens,r1.dens,r0.delta,r1.delta),sP:slope(r0.pair,r1.pair,r0.delta,r1.delta),relD:abs(r0.dens/r0.predD-1),relP:abs(r0.pair/r0.predP-1)});
 if(k===.9&&name==="nearest")examples=rows;
}
for(const [name,v] of Object.entries(err))assert(v<1e-10,name+" "+v);
assert(all.every(r=>abs(r.sD-1.5)<.001&&abs(r.sP+.5)<.001&&r.relD<.001&&r.relP<.001),"threshold slopes");
return {controls,ks,ds,all,err,examples,range:{D:[Math.min(...all.map(r=>r.sD)),Math.max(...all.map(r=>r.sD))],P:[Math.min(...all.map(r=>r.sP)),Math.max(...all.map(r=>r.sP))],maxD:Math.max(...all.map(r=>r.relD)),maxP:Math.max(...all.map(r=>r.relP))}};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact bare one-emission selection and executed numerical spectral checks. No independently arising arithmetic spectrum, fundamental discovery or broad RH falsification. Limitations: investigator-selected local couplings, 1D optical lattice, bare matter scattering states, asymptotically weak coupling and one-boson channel, no time-domain association or real-space energy ledger, no independent CI/lab test. Next handoff: compute the dressed threshold self-energy and finite-g pole/residue (different edge singularities may yield different nonperturbative binding) in a conserved momentum sector, explicitly measure outgoing flux for a finite incoming packet if feasible; compare against PCT lane to avoid duplicating generic Fano threshold analysis. No routine user notification. Existing schedules and prior files unchanged.
