# PS100 — 2026-12-06: exact three-cusp waves, logarithmic spatial comb versus physical pulse clock

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the analytic scattering and pulse-moment identities; finite numerical checks executed in JavaScript tool isolate twice; independent audit requested. P1 OPEN. No fundamental discovery claimed. Root AGENTS.md (8db0201d), RESEARCH_STATE (91e1c96f), research log head (4fccb595), protocol ca67d897, continuity 61459cfd, CI summary 45c07807 (07:12 UTC unrelated PASS), BOARD and SCATTERING.md, PS99 at 7ed0d5a91ec753ea5831b92e910c391aa7cd7a7b, PS25 (squarefree cover relative phases and exact passive graph control), and retrieved historical conversation excerpts checked. Historical recovery was incomplete. No matching Gamma(2) scattering file found by keyword search, not proof of novelty. PS25 already established generic modular relative-phase equivalence; PS96 already distinguished group delay from storage. New delta: actual three-cusp geometric scattering matrix, with finite-band physical-clock comparison and an exact threshold asymptotic for a specified pulse family. Instead of pretending to have a full PDE solver for the PS99 twisted torus, use a tractable same-area topology control and disclose changed topology. PS99 fixed golden orbit and twist comparison not completed. No board, old notes, workflows, gates, schedules or registry edits.

## Geometry and wave model

Let Gamma=PSL(2,Z). Compare its commutator subgroup (index six, once-punctured torus, cusp width six) with Gamma(2) (kernel of mod-2 action, index six, genus zero and three width-two cusps). Both torsion-free quotients have curvature -1/ell^2 and area 2pi ell^2, continuous threshold 1/(4ell^2). They are not topology-matched and both are arithmetic. Scalar wave u_tt=-Delta u for dimensionless time t=c_wave*t_phys/ell and positive unit-curvature Laplacian Delta; conserved nonnegative energy 1/2 integral (|u_t|^2+|grad u|^2). Constant angular cusp channel has omega^2=k^2+1/4, physical angular frequency (c_wave/ell)*omega. With exp(+i omega t) and outward radial r=log y, input proportional to y^(1/2+ik), output y^(1/2-ik); equal cusp circumference charts x modulo 1, unit incident flux normalization and equal reference height. A common height multiplies all channels by same phase, cancels relative ratio.

For Re s>1, compute the Gamma(2) Eisenstein constant term by unfolding primitive integer bottom rows. At infinity c even, d odd, gcd(c,d)=1; any such row has determinant-one lift congruent to identity mod 2 (adjust top row by bottom row). For fixed c>0 even, d modulo 2c gives 2*totient(c) choices. For odd c, each parity of d gives totient(c) choices. The two other cusps correspond to these distinct nonzero bottom-row parity classes. A common cusp scaling z->z/2 yields the incoming normalization 2^(-s); integrating over a width-two strip yields the normalized outgoing constant coefficient 2^(1-2s) times the even-c Dirichlet sum for the diagonal, and 2^(-2s) times the odd-c sum for each off-diagonal. More explicitly the diagonal before normalization is C(s)*sum_even totient(c)c^(-2s), where C(s)=sqrt(pi) Gamma(s-1/2)/Gamma(s), by integrating the whole real line and dividing by the width. Mod-2 quotient S3 permutes the three cusps, so the matrix has common diagonal d and common off-diagonal b. The row sum agrees with the base Eisenstein series rescaled by 2^(-s), since the three primitive-row parity sets partition the modular series.

Write D(s)=sum_c totient(c)c^(-2s). Only now identify the classical D(s)=zeta(2s-1)/zeta(2s) via multiplicativity; even-c fraction is 1/(2^(2s)-1) by the factor sum_{j>=0}totient(2^j)2^(-2sj)=(1-2^(-2s))/(1-2^(1-2s)). Define Phi(s)=C(s)D(s), lambda0=2^(1-2s)Phi(s). Then
d=lambda0/(2^(2s)-1), b=(lambda0-d)/2.
With P=J_3/3, S=lambda0 P+lambda1(I-P), lambda1=d-b. Analytic continuation yields at s=1/2+ik
R(k)=lambda1/lambda0=(4-2^(2s))/(2(2^(2s)-1))=(x-1/2)/(1-x/2), x=exp(-ik L), L=2 log 2.
|R|=1 and |lambda0|=1 by modular completed-zeta functional equation, so S is unitary. Common scalar Phi is not independently calculated numerically; it cancels in every relative observable tested. On the index-six one-cusp torus, the Eisenstein sum is the base modular series because the width-one parabolic generator maps onto the abelian quotient C6, so Gamma=Gamma_infty H. Normalized scalar coefficient is 6^(1-2s)Phi(s), no differential eigenchannel. Both share the threshold but only the three-cusp topology has this parity-channel differential response. The factor R is a known elementary lossless feedback filter, not an RH resonance. Indeed R has poles at x=2, corresponding to s with Re s=0, not the putative zeta pole line Re s=1/4. No claims about uncanceled full-matrix poles from R alone. Direct geometry input is integer gluing, so log 2 is not spontaneous arithmetic selection. Known formulas: Borthwick, Spectral Theory on Hyperbolic Surfaces, July 2010, PDF p64 visually checked https://math.dartmouth.edu/~specgeom/Borthwick_slides.pdf ; normalized constant terms and widths https://link.springer.com/article/10.1007/s00208-023-02671-1 section 2.6; congruence background PS25. No literature priority asserted.

## Physical prediction and threshold clock

R=-1/2+(3/4)sum_{n>=1}(1/2)^(n-1) exp(-inkL). This is a spatial-wavenumber delay comb, not physical temporal impulses for the ordinary positive-energy wave equation. Its flux amplitudes can also be implemented by a passive junction plus massive lead of length L/2 as in PS25; arbitrary L and loop coefficient a in [0,1) are nonarithmetic controls. At real k one-port reflection probability |1+2R|^2/9, each other port |1-R|^2/9. At kL=0 mod 2pi all power reflects; at kL=pi mod 2pi power is 1/9,4/9,4/9. Physical frequency notches are nonlinear in integer m: omega=sqrt(1/4+(2pi m/L)^2).

Take differential spectral phase between uniform incident channel (1,1,1)/sqrt(3) and an orthogonal channel. At identical incident spectra, phase-calibrated outgoing signals yield exact relative group delay in physical dimensionless time,
tau_a(omega)=-d arg R/d omega=(omega/k)*L*(1-a^2)/(1+a^2-2a cos(kL)), a=1/2.
A measured phase difference is invariant under common reference-plane displacement and the common modular phase. For nonzero k it is finite; as k->0 it grows like [L(1+a)/(2(1-a))]/k. But this is not an increased capacity to resolve isolated returns.

Use flux-normalized analytic spectral pulse A(omega)=F((omega-omega0)/b), omega0=sqrt(k0^2+1/4), b=(omega0-1/2)/4, F(x)=(1+cos(pi*x))/2 on |x|<=1 and zero elsewhere. It is C1 compactly supported entirely above cutoff. For inverse Fourier transform with exp(+i omega t), Parseval gives time centroid of R A as mean tau under A^2, and variance = int|A'|^2/int A^2 + Var_(A^2)(tau). The unfiltered pulse variance is first term. For actual two outgoing eigenchannels multiplied by common lambda0, their centroid difference is the same mean tau; their individual widths can additionally contain common phase dispersion, so the equalized R A width is not asserted to be either actual width. This is a flux-normalized reconstructed analytic channel signal, not a pointwise local energy density. All times in ell/c_wave units. At k0->0, b~k0^2/4, k(omega0+bx)/k0->sqrt(1+x/4) uniformly. Hence k0*mean tau tends to [L(1+a)/(2(1-a))]*mean_(F^2)((1+x/4)^(-1/2)); input rms duration is sqrt(int F'^2/int F^2)/b ~ (4pi/sqrt(3))/k0^2. Their ratio is O(k0)->0. Finite relative delays thus diverge while becoming small compared to input pulse duration. Does not exclude interferometric sub-pulse timing, or imply no localized energy; does exclude interpreting this divergence as a sequence of resolved fixed-time echoes. Power-law and seeded smooth packet controls test dependence on window. Matched pure propagation a=0 isolates generic cutoff dispersion. Random a is a deliberately selected nonarithmetic feedback control, not random geometry.

## Execution and scope

Ran 256 exact integer gcd parity-count checks, nine Dirichlet truncations (three s>1, three cutoffs), 120 real-frequency group-derivative and three-port flux checks, 20 pulse-moment trapezoid calculations (4096 subintervals), and repeated with the code below. Tail bound for truncation ratio error: D_N>=1 and sum_{c>N}totient(c)c^(-2s)<=N^(2-2s)/(2s-2), so absolute ratio error <= this bound. Floating arithmetic not interval-enclosed. Final assertions passed, max relative finite-difference group-delay error 7.56e-10, unit-modulus defect 6.67e-16, flux defect 4.45e-16. Geometric packet k0=.4 gives mean relative delay 4.17437 and input rms 51.70745, ratio .08073; k0=.025 gives mean 83.23966, rms 11615.5666, ratio .0071662. Generic propagation and randomized feedback also show shrinking ratio, so this is not a specifically arithmetic law. No zeta amplitudes or zeros were inserted into relative calculation, but congruence geometry was selected. No full independent PDE solve, no lab experiment, no dynamical geometry selection, no CI test of this standalone note, no nonarithmetic surface of same topology, no new evidence for fundamental RH law. Need independent audit of normalization and Parseval interpretation. No notification warranted.

Replay in Node.js:
~~~javascript
function certificate(){
const L=2*Math.log(2), a=.5, gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
const check=(x,m)=>{if(!x)throw Error(m)};
const N=32768, phi=Array.from({length:N+1},(_,i)=>i);for(let p=2;p<=N;p++)if(phi[p]===p)for(let j=p;j<=N;j+=p)phi[j]-=phi[j]/p;
for(let c=1;c<=256;c++){let n=[0,0];for(let d=0;d<2*c;d++)if(gcd(c,d)===1)n[d%2]++;check(c%2?n[0]===phi[c]&&n[1]===phi[c]:n[0]===0&&n[1]===2*phi[c],"parity "+c)}
const sums=[];for(let s of [1.5,2,2.5])for(let n of [256,2048,32768]){let e=0,o=0;for(let c=1;c<=n;c++)if(c%2)o+=phi[c]*c**(-2*s);else e+=phi[c]*c**(-2*s);let err=Math.abs(e/(e+o)-1/(2**(2*s)-1)),bound=n**(2-2*s)/(2*s-2);check(err<bound,"sum bound");sums.push({s,n,err,bound})}
function R(k,a){let x=Math.cos(k*L),y=-Math.sin(k*L),d=(1-a*x)**2+(a*y)**2;return [((x-a)*(1-a*x)-a*y*y)/d,((x-a)*a*y+y*(1-a*x))/d]}
function tau(k,a){return Math.hypot(k,.5)/k*L*(1-a*a)/(1+a*a-2*a*Math.cos(k*L))}
function dot(x,y){return x[0]*y[0]+x[1]*y[1]}
let err=0,unit=0,flux=0;
for(let j=1;j<=120;j++){let k=j/20,r=R(k,a),h=1e-6,p=R(k+h,a),m=R(k-h,a),dr=p.map((x,i)=>(x-m[i])/(2*h)),calc=-(r[0]*dr[1]-r[1]*dr[0])*Math.hypot(k,.5)/k;err=Math.max(err,Math.abs(calc/tau(k,a)-1));unit=Math.max(unit,Math.abs(dot(r,r)-1));let refl=((1+2*r[0])**2+4*r[1]**2)/9,trans=((1-r[0])**2+r[1]**2)/9;flux=Math.max(flux,Math.abs(refl+2*trans-1))}
check(err<1e-8&&unit<1e-13&&flux<1e-13,"phase or flux");
const rng=(Math.imul(1664525,100126)+1013904223)>>>0, ar=.2+.6*rng/2**32;
const rows=[];
for(let k0 of [.4,.2,.1,.05,.025])for(let [label,aa,shape] of [["geometric",a,0],["pure-delay",0,0],["power-law packet",a,1],["randomized control",ar,2]]){
let w0=Math.hypot(k0,.5),b=(w0-.5)/4, I=0,I1=0,I2=0,J=0,NQ=4096;
for(let j=0;j<=NQ;j++){let x=-1+2*j/NQ, w=w0+b*x,k=Math.sqrt((w-.5)*(w+.5)),win=.5*(1+Math.cos(Math.PI*x)),dw=-.5*Math.PI*Math.sin(Math.PI*x),f=1,df=0;
if(shape===1){f=(w/w0)**(-2);df=-2*b/w*f}if(shape===2){f=1+.2*Math.cos(3*Math.PI*x+rng%6);df=-.6*Math.PI*Math.sin(3*Math.PI*x+rng%6)}
let A=win*f,der=dw*f+win*df,tt=tau(k,aa),q=j===0||j===NQ?.5:1;
I+=q*A*A;I1+=q*A*A*tt;I2+=q*A*A*tt*tt;J+=q*der*der;}
let mean=I1/I,rms=Math.sqrt(J/I)/b,outRms=Math.sqrt(J/I/b**2+I2/I-mean**2);
rows.push({k0,label,mean,rms,outRms,ratio:mean/rms,kmean:k0*mean,k2rms:k0*k0*rms})
}
let geo=rows.filter(r=>r.label==="geometric");check(geo.every((r,i)=>!i||r.ratio<geo[i-1].ratio),"resolution");check(Math.abs(geo[4].kmean/geo[3].kmean-1)<.02,"asymptotic delay");check(Math.abs(geo[4].k2rms/geo[3].k2rms-1)<.02,"asymptotic rms");return {sums,err,unit,flux,ar,rows}
}
console.log(JSON.stringify(certificate(),null,2))
~~~

Final executed receipt:
~~~json
{
  "sums": [
    {
      "s": 1.5,
      "n": 256,
      "err": 0.0003280250615323166,
      "bound": 0.00390625
    },
    {
      "s": 1.5,
      "n": 2048,
      "err": 0.00004129205546704595,
      "bound": 0.00048828125
    },
    {
      "s": 1.5,
      "n": 32768,
      "err": 0.0000025822416188092667,
      "bound": 0.000030517578125
    },
    {
      "s": 2,
      "n": 256,
      "err": 0.0000010983949934734172,
      "bound": 0.00000762939453125
    },
    {
      "s": 2,
      "n": 2048,
      "err": 1.7376974623117825e-8,
      "bound": 1.1920928955078125e-7
    },
    {
      "s": 2,
      "n": 32768,
      "err": 6.796335716430235e-11,
      "bound": 4.656612873077393e-10
    },
    {
      "s": 2.5,
      "n": 256,
      "err": 3.420030814105246e-9,
      "bound": 1.9868214925130207e-8
    },
    {
      "s": 2.5,
      "n": 2048,
      "err": 6.791782414250491e-12,
      "bound": 3.8805107275644936e-11
    },
    {
      "s": 2.5,
      "n": 32768,
      "err": 3.712308238590367e-15,
      "bound": 9.473903143468002e-15
    }
  ],
  "err": 7.55258078299903e-10,
  "unit": 6.661338147750939e-16,
  "flux": 4.440892098500626e-16,
  "ar": 0.22408537487499416,
  "rows": [
    {
      "k0": 0.4,
      "label": "geometric",
      "mean": 4.174371138500267,
      "rms": 51.7074487303487,
      "outRms": 51.70793304424006,
      "ratio": 0.08073055702804767,
      "kmean": 1.669748455400107,
      "k2rms": 8.273191796855794
    },
    {
      "k0": 0.4,
      "label": "pure-delay",
      "mean": 2.222387545975192,
      "rms": 51.7074487303487,
      "outRms": 51.70747736441675,
      "ratio": 0.04298002706659948,
      "kmean": 0.8889550183900768,
      "k2rms": 8.273191796855794
    },
    {
      "k0": 0.4,
      "label": "power-law packet",
      "mean": 4.188269444836176,
      "rms": 51.72321121602479,
      "outRms": 51.723700647370634,
      "ratio": 0.08097466004853493,
      "kmean": 1.6753077779344705,
      "k2rms": 8.275713794563968
    },
    {
      "k0": 0.4,
      "label": "randomized control",
      "mean": 3.155438063045157,
      "rms": 63.94628564351875,
      "outRms": 63.946372199794716,
      "ratio": 0.04934513445606164,
      "kmean": 1.262175225218063,
      "k2rms": 10.231405702963002
    },
    {
      "k0": 0.2,
      "label": "geometric",
      "mean": 9.734942211834563,
      "rms": 188.36605324648082,
      "outRms": 188.36648860946724,
      "ratio": 0.05168097990085396,
      "kmean": 1.9469884423669126,
      "k2rms": 7.534642129859234
    },
    {
      "k0": 0.2,
      "label": "pure-delay",
      "mean": 3.739267353824718,
      "rms": 188.36605324648082,
      "outRms": 188.3660910473605,
      "ratio": 0.019851068116460507,
      "kmean": 0.7478534707649436,
      "k2rms": 7.534642129859234
    },
    {
      "k0": 0.2,
      "label": "power-law packet",
      "mean": 9.743128097400808,
      "rms": 188.37215694859913,
      "outRms": 188.3725937822298,
      "ratio": 0.051722761236202244,
      "kmean": 1.9486256194801617,
      "k2rms": 7.534886277943967
    },
    {
      "k0": 0.2,
      "label": "randomized control",
      "mean": 5.73752498798658,
      "rms": 232.9511461541509,
      "outRms": 232.95123303433462,
      "ratio": 0.024629734958204003,
      "kmean": 1.1475049975973162,
      "k2rms": 9.318045846166038
    },
    {
      "k0": 0.1,
      "label": "geometric",
      "mean": 20.462417309716333,
      "rms": 732.7038069257392,
      "outRms": 732.7042041283246,
      "ratio": 0.027927270359863483,
      "kmean": 2.046241730971633,
      "k2rms": 7.3270380692573935
    },
    {
      "k0": 0.1,
      "label": "pure-delay",
      "mean": 7.081868748100746,
      "rms": 732.7038069257392,
      "outRms": 732.7038479979518,
      "ratio": 0.009665390954927173,
      "kmean": 0.7081868748100746,
      "k2rms": 7.3270380692573935
    },
    {
      "k0": 0.1,
      "label": "power-law packet",
      "mean": 20.466600348544304,
      "rms": 732.7055567137733,
      "outRms": 732.705954289522,
      "ratio": 0.027932912697343514,
      "kmean": 2.0466600348544306,
      "k2rms": 7.327055567137734
    },
    {
      "k0": 0.1,
      "label": "randomized control",
      "mean": 11.095644643718273,
      "rms": 906.1303173959741,
      "outRms": 906.1304070259438,
      "ratio": 0.012245087081519132,
      "kmean": 1.1095644643718274,
      "k2rms": 9.061303173959743
    },
    {
      "k0": 0.05,
      "label": "geometric",
      "mean": 41.47763441705557,
      "rms": 2909.31613236518,
      "outRms": 2909.3165173425045,
      "ratio": 0.014256833059711389,
      "kmean": 2.0738817208527784,
      "k2rms": 7.273290330912951
    },
    {
      "k0": 0.05,
      "label": "pure-delay",
      "mean": 13.958341210742391,
      "rms": 2909.31613236518,
      "outRms": 2909.316174345663,
      "ratio": 0.004797808342469374,
      "kmean": 0.6979170605371197,
      "k2rms": 7.273290330912951
    },
    {
      "k0": 0.05,
      "label": "power-law packet",
      "mean": 41.47973100060318,
      "rms": 2909.3165861260095,
      "outRms": 2909.316971196756,
      "ratio": 0.014257551480788415,
      "kmean": 2.0739865500301593,
      "k2rms": 7.273291465315025
    },
    {
      "k0": 0.05,
      "label": "randomized control",
      "mean": 21.986119109912373,
      "rms": 3597.933469850899,
      "outRms": 3597.933560438751,
      "ratio": 0.006110763107252089,
      "kmean": 1.0993059554956186,
      "k2rms": 8.99483367462725
    },
    {
      "k0": 0.025,
      "label": "geometric",
      "mean": 83.23966152112489,
      "rms": 11615.566599716389,
      "outRms": 11615.566981446682,
      "ratio": 0.007166216198455382,
      "kmean": 2.080991538028122,
      "k2rms": 7.259729124822744
    },
    {
      "k0": 0.025,
      "label": "pure-delay",
      "mean": 27.81303359367134,
      "rms": 11615.566599716389,
      "outRms": 11615.566641930278,
      "ratio": 0.002394462065617224,
      "kmean": 0.6953258398417835,
      "k2rms": 7.259729124822744
    },
    {
      "k0": 0.025,
      "label": "power-law packet",
      "mean": 83.24071018502539,
      "rms": 11615.566714218648,
      "outRms": 11615.567095972301,
      "ratio": 0.00716630640872048,
      "kmean": 2.081017754625635,
      "k2rms": 7.259729196386656
    },
    {
      "k0": 0.025,
      "label": "randomized control",
      "mean": 43.86755434019503,
      "rms": 14364.900182375928,
      "outRms": 14364.900273222693,
      "ratio": 0.0030538015428756998,
      "kmean": 1.0966888585048757,
      "k2rms": 8.978062613984957
    }
  ]
}
~~~

Manager audit and RESUME HERE: do not repeat generic relative filter control (PS25) or threshold-clock confusion (PS96, PS100). Return to PS99 actual twisted-torus PDE with a geometry-generated mesh and independent cusp DtN convergence test; first implement ideal triangle gluing at finite horocycle truncation and recover known base torus scalar coefficient on at least three frequencies, then vary twist. If not feasible, report exact blocker and test a different arithmetic-sensitive absolute wave observable, not another generic oscillator bank. No changes to existing schedules or protected gates.
