# PCT97 — local bulk propagation, logarithmic susceptibility and bound-mode threshold
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped scalar conservative lattice. P1/G1 OPEN. Manager handoff: distinguish logarithmic response from discrete logarithmic frequencies; a codimension-two marginal local spectral density yields an exponentially shallow bound mode with vanishing line participation, not an arithmetic spectrum. No routine notification requested.

Preflight: PCT96 commit b63baf11d9c76abd9019a413846acb0cb7c7949e exact diff read; PCT95-PCT93 through its provenance. Root AGENTS a45bff80, current state/log/protocol/continuity opening sections, BOARD opening, Cathedral CI f4596877 (PASS dbb75c6, unrelated to this result) inspected. Code searches for codimension Green, transverse logarithmic and PCT97 (no existing PCT97). Read PCE82 (2D reciprocal Maxwell logarithmic inertia), I78 (transverse saddle phase volume), PS66 (transverse inverse scattering) openings. This is a different physical observable: below-band guided-mode pole and residue for a local line defect. Not exhaustive archive search. No named Cathedral operator or old gate, schedule, board or workflow edits.

Hypothesis: effective nonlocal interactions from native local higher-dimensional waves might select a logarithmic spectrum or unique positive threshold. Independent model: unit masses, unit reference springs, a scalar bulk displacement y on Z longitudinal times Z^d transverse, and line displacement x on longitudinal Z. All nearest-neighbor bulk bonds have positive stiffness, with transverse a,b (and unit third coefficient if d=3). Line bonds have stiffness c_l>0. A positive spring k links each line site to its adjacent bulk site at transverse origin. Hamiltonian is sum of kinetic energies and positive squared bond extensions /2. Exact energy conservation and stable real frequencies; lattice locality does not mean strict relativistic causal support. Units: omega in sqrt(k0/m), squared frequency in k0/m; all spring constants in k0. Fourier longitudinal q=pi/2, bulk edge A=2, line bare A_l=2-delta, c_l=1-delta/2>0 for tested deltas. This is one Fourier channel; no imposed prime/zeta frequencies or critical half. Parameters chosen to probe detuning, not fundamental constants.

Let lambda=omega^2=A-epsilon with epsilon>0. Transverse positive Laplacian L has symbol sum_j 4a_j sin²(p_j/2). G(e)=<0|(L+e)^(-1)|0>. Bulk equation (L+e)y=k(x-y0)|0>; y0=kG x/(1+kG). Line equation yields exact scalar root
 delta = e+k/(1+kG(e)).
The right side strictly increases since G'<0; there is precisely one below-band mode when delta>k/(1+kG(0)) (taking inverse infinity as zero). Here e<delta so positive lambda. No such mode for strictly smaller delta; threshold equality excluded. The normalized line participation Z=[1+(k/(1+kG))²*(-G'(e))]^(-1) follows from ||(L+e)^(-1)|0>||²=-G'(e). No decay/damping imposed. A localized line mode would be measurable via frequency and oscillator strength in line response, not inferred from total bulk energy alone.

For d=1, G=1/sqrt(e(e+4a)), obtained by elementary cosine integration; small delta yields e~delta²/(4a). For d=2 anisotropic square lattice, integrate one angle then substitute tan(p/2) to the elliptic integral; equivalently G=1/[sqrt(D) AGM(1,sqrt(z/D))], z=e(e+4(a+b)), D=z+16ab. This gives G=(1/(4pi sqrt(ab))) log(64ab/((a+b)e))+o(1). With fixed k>0 and delta->0+, root yields e~64ab/(a+b) exp[-4pi sqrt(ab)(1/delta-1/k)]. Indeed e is exponentially small, e/delta²->0, by the log asymptotic and root; hence replacing 1/(delta-e) by 1/delta adds o(1) to log. Z~4pi sqrt(ab)*e/delta²: log singularity makes the line residue vanish exponentially, not an observable finite-weight series. Derivative asymptotic follows also by scaling momenta sqrt(e) near the quadratic minimum. d=3 has finite G(0), since radial integral r²/r² converges, and a positive nonuniversal detuning threshold. More generally local spectral density nu(E)~C E^(alpha-1) gives marginal log only for alpha=1; power law controls alpha=.5,1,1.5 use normalized densities on [0,8]. The uniform (alpha=1) control shares the exponential mechanism with different coefficient, so it is not uniquely tied to spatial arithmetic. Random empirical uniform spectral measures (4096 samples; no physical locality claim for these controls) test finite cutoff sensitivity. In finite periodic transverse geometry the zero mode has weight N^-2, creating algebraic finite-size effects even when continuum gap is exponentially tiny. Finite G2 evaluated by discrete first coordinate and exact periodic cosine resolvent for second coordinate, coth(N asinh(sqrt(z/(4b))))/sqrt(z(z+4b)). In d=3 quadrature is approximate, especially at zero; refinement recorded. No claim about upper-band modes, all q or nonlinear spectra. Literature context: lattice impurity Green-function methods are established (Molina, Phys Rev B 74 045412, https://doi.org/10.1103/PhysRevB.74.045412); no novelty claim.

Executed in local V8. First AGM convergence tolerance 2e-16 was too strict for rounded iteration; corrected to 1e-15. Root residual checks and independent 16x16 real-space stencil reconstruction included. Null root means no detected root above 1e-20, not a certified absence below numerical cutoff; d=3 asymptotic threshold independently derived. The random spectral measures are diagnostic controls only. No time-domain measurement, laboratory validation or independent CI replay. Next: if pursuing this route, test finite wave packet spectral weight / threshold detectability rather than treating the bound frequency as a zeta mode. This specific log response is generic and does not produce an independently generated logarithmic rank spectrum or critical-line law.

## Executed source
```javascript
function experiment(){
 const pi=Math.PI,deltas=[.4,.5,.6,.8,1.2];
 function agm(a,b){for(let j=0;j<60;j++){let x=(a+b)/2,y=Math.sqrt(a*b);if(Math.abs(x-y)<1e-15*x)return x;a=x;b=y}throw Error("agm")}
 function G1(e,b=1){return 1/Math.sqrt(e*(e+4*b))}
 function G2(e,a=1,b=1){let z=e*(e+4*(a+b)),d=z+16*a*b;return 1/(Math.sqrt(d)*agm(1,Math.sqrt(z/d)))}
 function G3(e,N=4096){let s=0;for(let i=0;i<N;i++){let t=4*Math.sin(pi*(i+.5)/(2*N))**2;s+=G2(e+t)}return s/N}
 function finiteG(e,N,a=1,b=1){let s=0;for(let j=0;j<N;j++){let z=e+4*a*Math.sin(pi*j/N)**2;let h=N*Math.asinh(Math.sqrt(z/(4*b)));s+=G1(z,b)/Math.tanh(h)}return s/N}
 function power(e,a,W){if(a===.5)return Math.atan(Math.sqrt(W/e))/Math.sqrt(W*e);if(a===1)return Math.log1p(W/e)/W;if(a===1.5)return 3/W*(1-Math.sqrt(e/W)*Math.atan(Math.sqrt(W/e)));throw Error("power")}
 function root(G,d,k=1){let l=1e-20,h=d;if(l+k/(1+k*G(l))>=d)return null;for(let j=0;j<75;j++){let m=Math.sqrt(l*h);if(m+k/(1+k*G(m))>d)h=m;else l=m}let e=Math.sqrt(l*h),g=G(e),der=-(G(e*1.0001)-G(e*.9999))/(.0002*e),Z=1/(1+(k/(1+k*g))**2*der),res=Math.abs(e+k/(1+k*g)-d);if(res>1e-10||!(Z>0&&Z<=1)||e>=d)throw Error("root or residue");return {e,Z,res}}
 let rows=[];for(let d of deltas){for(let [name,G] of [["d1",G1],["d2",G2],["d3",G3],...([.5,1,1.5].map(a=>["power_"+a,e=>power(e,a,8)]))]){let r=root(G,d);rows.push({d,name,r,asym:name==="d2"?32*Math.exp(-4*pi*(1/d-1)):null})}}
 let anis=[];let seed=971205;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 for(let i=0;i<6;i++){let a=.6+.8*rng(),b=.6+.8*rng(),k=.8+.4*rng(),d=.4,r=root(e=>G2(e,a,b),d,k),approx=64*a*b/(a+b)*Math.exp(-4*pi*Math.sqrt(a*b)*(1/d-1/k));anis.push({a,b,k,d,r,approx,ratio:r.e/approx})}
 let finite=[];for(let d of [.4,.5,.6])for(let N of [32,128,512,2048]){let r=root(e=>finiteG(e,N),d);finite.push({d,N,r,ratio:r.e/root(G2,d).e})}
 let rand=[];for(let i=0;i<6;i++){let vals=Array.from({length:4096},()=>8*rng());let G=e=>vals.reduce((s,v)=>s+1/(e+v),0)/vals.length;for(let d of [.4,.6,.8])rand.push({i,d,r:root(G,d),min:Math.min(...vals)})}
 let d3ref=[2048,8192,32768].map(N=>({N,G0:G3(0,N),threshold:1/(1+G3(0,N)),root:root(e=>G3(e,N),1.2)}));
 let N=16,d=.6,r=root(e=>finiteG(e,N),d),e=r.e,lambda=2-e,g=finiteG(e,N),factor=1/(1+g),u=new Float64Array(N*N);
 for(let x=0;x<N;x++)for(let y=0;y<N;y++){let s=0;for(let j=0;j<N;j++)for(let l=0;l<N;l++)s+=Math.cos(2*pi*(j*x+l*y)/N)/(e+4*Math.sin(pi*j/N)**2+4*Math.sin(pi*l/N)**2);u[x*N+y]=factor*s/(N*N)}
 let resid=Math.abs((2-d+1-lambda)-u[0]),norm=1;
 for(let x=0;x<N;x++)for(let y=0;y<N;y++){let i=x*N+y;let z=(6-lambda)*u[i]-u[((x+1)%N)*N+y]-u[((x+N-1)%N)*N+y]-u[x*N+(y+1)%N]-u[x*N+(y+N-1)%N]+(i===0?u[0]-1:0);resid=Math.max(resid,Math.abs(z));norm+=u[i]**2}
 let exactZ=1/norm;if(resid>1e-10||Math.abs(exactZ-r.Z)>1e-6)throw Error("stencil");
 return {rows,anis,finite,rand,d3ref,stencil:{N,d,lambda,resid,exactZ,derivativeZ:r.Z},maxRootResidual:Math.max(...[...rows,...anis,...finite,...rand].map(x=>x.r?.res??0)),maxAnisRelativeAsymError:Math.max(...anis.map(x=>Math.abs(x.ratio-1)))}
}
console.log(JSON.stringify(experiment(),null,2));
```
## Numerical receipt
```json
{
  "rows": [
    {
      "d": 0.4,
      "name": "d1",
      "r": {
        "e": 0.06337220307535571,
        "Z": 0.35850428325734796,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 0.4,
      "name": "d2",
      "r": {
        "e": 2.083936806056814e-7,
        "Z": 0.00001636694333596542,
        "res": 1.1102230246251565e-16
      },
      "asym": 2.0839718835455698e-7
    },
    {
      "d": 0.4,
      "name": "d3",
      "r": null,
      "asym": null
    },
    {
      "d": 0.4,
      "name": "power_0.5",
      "r": {
        "e": 0.06771794227550439,
        "Z": 0.3650640133315304,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 0.4,
      "name": "power_1",
      "r": {
        "e": 0.00004903362303113936,
        "Z": 0.0024462983076264985,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 0.4,
      "name": "power_1.5",
      "r": null,
      "asym": null
    },
    {
      "d": 0.5,
      "name": "d1",
      "r": {
        "e": 0.10438904584614545,
        "Z": 0.45990188032784063,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 0.5,
      "name": "d2",
      "r": {
        "e": 0.0001109563451540104,
        "Z": 0.005547980542128393,
        "res": 1.1102230246251565e-16
      },
      "asym": 0.00011159495539868791
    },
    {
      "d": 0.5,
      "name": "d3",
      "r": null,
      "asym": null
    },
    {
      "d": 0.5,
      "name": "power_0.5",
      "r": {
        "e": 0.10901097441527993,
        "Z": 0.4590025405229452,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 0.5,
      "name": "power_1",
      "r": {
        "e": 0.0024788350001943285,
        "Z": 0.07419403735376554,
        "res": 1.1102230246251565e-16
      },
      "asym": null
    },
    {
      "d": 0.5,
      "name": "power_1.5",
      "r": null,
      "asym": null
    },
    {
      "d": 0.6,
      "name": "d1",
      "r": {
        "e": 0.1548803499595934,
        "Z": 0.5473231697046609,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 0.6,
      "name": "d2",
      "r": {
        "e": 0.005935856921675385,
        "Z": 0.17378241974791508,
        "res": 1.1102230246251565e-16
      },
      "asym": 0.007358902260358407
    },
    {
      "d": 0.6,
      "name": "d3",
      "r": null,
      "asym": null
    },
    {
      "d": 0.6,
      "name": "power_0.5",
      "r": {
        "e": 0.15910559571495883,
        "Z": 0.5406767703624936,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 0.6,
      "name": "power_1",
      "r": {
        "e": 0.022848275027412056,
        "Z": 0.3549648663957941,
        "res": 1.1102230246251565e-16
      },
      "asym": null
    },
    {
      "d": 0.6,
      "name": "power_1.5",
      "r": null,
      "asym": null
    },
    {
      "d": 0.8,
      "name": "d1",
      "r": {
        "e": 0.27823320655667605,
        "Z": 0.6767849261500769,
        "res": 1.1102230246251565e-16
      },
      "asym": null
    },
    {
      "d": 0.8,
      "name": "d2",
      "r": {
        "e": 0.10899779120111149,
        "Z": 0.7323341060957607,
        "res": 1.1102230246251565e-16
      },
      "asym": 1.3828453844407123
    },
    {
      "d": 0.8,
      "name": "d3",
      "r": {
        "e": 0.000549457690164375,
        "Z": 0.47791630680488073,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 0.8,
      "name": "power_0.5",
      "r": {
        "e": 0.2805179099915858,
        "Z": 0.6653285939064276,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 0.8,
      "name": "power_1",
      "r": {
        "e": 0.13770264935067397,
        "Z": 0.7186814549584047,
        "res": 1.1102230246251565e-16
      },
      "asym": null
    },
    {
      "d": 0.8,
      "name": "power_1.5",
      "r": {
        "e": 0.048833362171789296,
        "Z": 0.8067504511545707,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 1.2,
      "name": "d1",
      "r": {
        "e": 0.5802036985584876,
        "Z": 0.8138027785281821,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 1.2,
      "name": "d2",
      "r": {
        "e": 0.4460490534475283,
        "Z": 0.8988049872686265,
        "res": 2.220446049250313e-16
      },
      "asym": 259.85687669343264
    },
    {
      "d": 1.2,
      "name": "d3",
      "r": {
        "e": 0.368186186399329,
        "Z": 0.9545586832140542,
        "res": 2.220446049250313e-16
      },
      "asym": null
    },
    {
      "d": 1.2,
      "name": "power_0.5",
      "r": {
        "e": 0.5782034775724822,
        "Z": 0.8049364018625286,
        "res": 2.220446049250313e-16
      },
      "asym": null
    },
    {
      "d": 1.2,
      "name": "power_1",
      "r": {
        "e": 0.46602638014824166,
        "Z": 0.8798607955371339,
        "res": 0
      },
      "asym": null
    },
    {
      "d": 1.2,
      "name": "power_1.5",
      "r": {
        "e": 0.40692229652076106,
        "Z": 0.9309729920805098,
        "res": 2.220446049250313e-16
      },
      "asym": null
    }
  ],
  "anis": [
    {
      "a": 1.103138369321823,
      "b": 0.7830497859045863,
      "k": 1.1668686049059034,
      "d": 0.4,
      "r": {
        "e": 1.3589822370296985e-7,
        "Z": 0.000009919943340345257,
        "res": 0
      },
      "approx": 1.3589961759823082e-7,
      "ratio": 0.999989743199535
    },
    {
      "a": 0.7180163757875562,
      "b": 1.1967621602118015,
      "k": 0.8617904636077584,
      "d": 0.4,
      "r": {
        "e": 0.000004795953425581879,
        "Z": 0.00034905254094693875,
        "res": 5.551115123125783e-17
      },
      "approx": 0.000004797674939856397,
      "ratio": 0.9996411773836078
    },
    {
      "a": 1.1317277859896422,
      "b": 1.3818287873640656,
      "k": 0.8755707748234273,
      "d": 0.4,
      "r": {
        "e": 2.151410112873351e-8,
        "Z": 0.000002113052579880601,
        "res": 5.551115123125783e-17
      },
      "approx": 2.1514147534530233e-8,
      "ratio": 0.9999978430102029
    },
    {
      "a": 1.27678030859679,
      "b": 0.9320214498788119,
      "k": 1.0963569537736477,
      "d": 0.4,
      "r": {
        "e": 1.2140239944350354e-8,
        "Z": 0.0000010401303159334508,
        "res": 5.551115123125783e-17
      },
      "approx": 1.2140252926464813e-8,
      "ratio": 0.9999989306553548
    },
    {
      "a": 0.7058145396411419,
      "b": 1.3354505499824882,
      "k": 0.8077819896861911,
      "d": 0.4,
      "r": {
        "e": 0.000006073726402218219,
        "Z": 0.0004629260895959347,
        "res": 5.551115123125783e-17
      },
      "approx": 0.000006076611478198452,
      "ratio": 0.9995252163165962
    },
    {
      "a": 1.0216191926971079,
      "b": 1.2755785316228867,
      "k": 1.1721019818447531,
      "d": 0.4,
      "r": {
        "e": 1.99578837607302e-9,
        "Z": 1.789379327246037e-7,
        "res": 1.1102230246251565e-16
      },
      "approx": 1.9957887431185077e-9,
      "ratio": 0.9999998160900101
    }
  ],
  "finite": [
    {
      "d": 0.4,
      "N": 32,
      "r": {
        "e": 0.0010724046141350784,
        "Z": 0.007312545141668873,
        "res": 5.551115123125783e-17
      },
      "ratio": 5146.051507023681
    },
    {
      "d": 0.4,
      "N": 128,
      "r": {
        "e": 0.00008909384294174875,
        "Z": 0.0008062363608183319,
        "res": 5.551115123125783e-17
      },
      "ratio": 427.52660581071285
    },
    {
      "d": 0.4,
      "N": 512,
      "r": {
        "e": 0.000008179268227858496,
        "Z": 0.00010783474111285026,
        "res": 5.551115123125783e-17
      },
      "ratio": 39.24911832300305
    },
    {
      "d": 0.4,
      "N": 2048,
      "r": {
        "e": 9.461135971043187e-7,
        "Z": 0.000022292509822139975,
        "res": 5.551115123125783e-17
      },
      "ratio": 4.540030169602585
    },
    {
      "d": 0.5,
      "N": 32,
      "r": {
        "e": 0.002335906137148825,
        "Z": 0.021626586669968712,
        "res": 1.1102230246251565e-16
      },
      "ratio": 21.05247909803197
    },
    {
      "d": 0.5,
      "N": 128,
      "r": {
        "e": 0.0003081498636401011,
        "Z": 0.005724666716175584,
        "res": 1.1102230246251565e-16
      },
      "ratio": 2.777217140780735
    },
    {
      "d": 0.5,
      "N": 512,
      "r": {
        "e": 0.00011316519915773081,
        "Z": 0.005335204856985049,
        "res": 1.1102230246251565e-16
      },
      "ratio": 1.0199074149446294
    },
    {
      "d": 0.5,
      "N": 2048,
      "r": {
        "e": 0.00011095634525529483,
        "Z": 0.00554798049252403,
        "res": 1.1102230246251565e-16
      },
      "ratio": 1.0000000009128314
    },
    {
      "d": 0.6,
      "N": 32,
      "r": {
        "e": 0.008254857821907383,
        "Z": 0.14137381895395404,
        "res": 1.1102230246251565e-16
      },
      "ratio": 1.3906766842313754
    },
    {
      "d": 0.6,
      "N": 128,
      "r": {
        "e": 0.005936672134696187,
        "Z": 0.1736784068146344,
        "res": 1.1102230246251565e-16
      },
      "ratio": 1.0001373370402216
    },
    {
      "d": 0.6,
      "N": 512,
      "r": {
        "e": 0.005935856921675335,
        "Z": 0.17378241974791378,
        "res": 1.1102230246251565e-16
      },
      "ratio": 0.9999999999999916
    },
    {
      "d": 0.6,
      "N": 2048,
      "r": {
        "e": 0.005935856921675562,
        "Z": 0.17378241976586042,
        "res": 1.1102230246251565e-16
      },
      "ratio": 1.0000000000000298
    }
  ],
  "rand": [
    {
      "i": 0,
      "d": 0.4,
      "r": null,
      "min": 0.0024886857718229294
    },
    {
      "i": 0,
      "d": 0.6,
      "r": {
        "e": 0.02600818415585353,
        "Z": 0.36961488319968994,
        "res": 0
      },
      "min": 0.0024886857718229294
    },
    {
      "i": 0,
      "d": 0.8,
      "r": {
        "e": 0.14108625881165535,
        "Z": 0.7137746188009094,
        "res": 1.1102230246251565e-16
      },
      "min": 0.0024886857718229294
    },
    {
      "i": 1,
      "d": 0.4,
      "r": null,
      "min": 0.004888556897640228
    },
    {
      "i": 1,
      "d": 0.6,
      "r": {
        "e": 0.021424817625366133,
        "Z": 0.370156271861601,
        "res": 1.1102230246251565e-16
      },
      "min": 0.004888556897640228
    },
    {
      "i": 1,
      "d": 0.8,
      "r": {
        "e": 0.13655204926269135,
        "Z": 0.7175581018051266,
        "res": 1.1102230246251565e-16
      },
      "min": 0.004888556897640228
    },
    {
      "i": 2,
      "d": 0.4,
      "r": null,
      "min": 0.004955228418111801
    },
    {
      "i": 2,
      "d": 0.6,
      "r": {
        "e": 0.015839662756526457,
        "Z": 0.3185548610342355,
        "res": 1.1102230246251565e-16
      },
      "min": 0.004955228418111801
    },
    {
      "i": 2,
      "d": 0.8,
      "r": {
        "e": 0.12895046206653765,
        "Z": 0.7240008358941168,
        "res": 0
      },
      "min": 0.004955228418111801
    },
    {
      "i": 3,
      "d": 0.4,
      "r": {
        "e": 0.00018899646179988916,
        "Z": 0.007239295585429491,
        "res": 5.551115123125783e-17
      },
      "min": 0.0003580525517463684
    },
    {
      "i": 3,
      "d": 0.6,
      "r": {
        "e": 0.025498318515111095,
        "Z": 0.3585107517071829,
        "res": 1.1102230246251565e-16
      },
      "min": 0.0003580525517463684
    },
    {
      "i": 3,
      "d": 0.8,
      "r": {
        "e": 0.13944883996707474,
        "Z": 0.7128098506447532,
        "res": 2.220446049250313e-16
      },
      "min": 0.0003580525517463684
    },
    {
      "i": 4,
      "d": 0.4,
      "r": null,
      "min": 0.0013592205941677094
    },
    {
      "i": 4,
      "d": 0.6,
      "r": {
        "e": 0.018665902149383403,
        "Z": 0.3121565306927718,
        "res": 0
      },
      "min": 0.0013592205941677094
    },
    {
      "i": 4,
      "d": 0.8,
      "r": {
        "e": 0.1319642960178978,
        "Z": 0.7239776709575816,
        "res": 1.1102230246251565e-16
      },
      "min": 0.0013592205941677094
    },
    {
      "i": 5,
      "d": 0.4,
      "r": null,
      "min": 0.0014999192208051682
    },
    {
      "i": 5,
      "d": 0.6,
      "r": {
        "e": 0.018285666698840873,
        "Z": 0.34238209424422755,
        "res": 1.1102230246251565e-16
      },
      "min": 0.0014999192208051682
    },
    {
      "i": 5,
      "d": 0.8,
      "r": {
        "e": 0.13350398150959794,
        "Z": 0.7236257511328501,
        "res": 1.1102230246251565e-16
      },
      "min": 0.0014999192208051682
    }
  ],
  "d3ref": [
    {
      "N": 2048,
      "G0": 0.25270407680148194,
      "threshold": 0.798273126525852,
      "root": {
        "e": 0.3681861863993287,
        "Z": 0.9545586832140542,
        "res": 0
      }
    },
    {
      "N": 8192,
      "G0": 0.2527242765944893,
      "threshold": 0.7982602546176273,
      "root": {
        "e": 0.3681861863993287,
        "Z": 0.9545586832290252,
        "res": 0
      }
    },
    {
      "N": 32768,
      "G0": 0.2527293265426218,
      "threshold": 0.7982570367055081,
      "root": {
        "e": 0.3681861863993287,
        "Z": 0.9545586832128661,
        "res": 0
      }
    }
  ],
  "stencil": {
    "N": 16,
    "d": 0.6,
    "lambda": 1.9836717784500595,
    "resid": 3.3029134982598407e-15,
    "exactZ": 0.1587699723553123,
    "derivativeZ": 0.15876997109678034
  },
  "maxRootResidual": 2.220446049250313e-16,
  "maxAnisRelativeAsymError": 0.00047478368340381216
}
```
