# PCT142 — random near-degeneracy yields square-root relaxation without arithmetic
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytic model and executed simulation); broader physics discovery open. Manager handoff via this note, not direct dispatch. PCT141 (4791001cc05a325325ad94ea3840a9fce4e8a19e) exhibited exact dark interference and detuning leakage. Related prior work: PSI91_two_mode_dark_channel_routing.md, search excerpt at b89f3eaab2f28624c707bca22b4696b42774f2ec, establishes quadratic linewidth and singular routing in a two-lead model; URT_SPIRALS_P_U30.md excerpt shows quadratic small separation suppression. PCT136 already exhibited square-root decay from spatial participation. This run extends the dark-mode mechanism to an ensemble of independent pairs, with independently randomized gaps and varied near-degeneracy density, not a claim of new fundamental physics. Read AGENTS, leading research state/log/protocol/continuity, leading BOARD and latest CI summary run 47873939957 (not CI for this result); default-branch search returned related PSI91 and U30, no exact ensemble match; complete branch/archive search not established. No native Cathedral operator, no changes to gates, board, schedules, workflows or registry.

Physical hypothesis: collective radiation and ordinary random near-degeneracies may produce an emergent square-root relaxation even in the absence of arithmetic structure. Test passive bright/dark pair envelopes, with loss in bright component only, and independently integrate full second-order unit-mass mechanical oscillator equations. In dimensionless time, write real dark amplitude d and quadrature bright amplitude y: y'=-Gamma y+delta d, d'=-delta y. Energy proxy Q=d²+y², Q'=-2Gamma y². Gamma and delta have frequency units before nondimensionalization. Initially d=1,y=0; no arithmetic input. delta is half of bare frequency mismatch in rotating-wave description. For 0<=delta<Gamma/2 the two rates are r=-(Gamma-sqrt(Gamma²-4delta²))/2 and f=-(Gamma+sqrt(Gamma²-4delta²))/2. Put s=r-f. Exact solution d=(-f exp(rt)+r exp(ft))/s, y=delta(exp(rt)-exp(ft))/s. Slow amplitude r=-delta²/Gamma+O(delta^4/Gamma³). Thus Q ~ exp(-2delta² t/Gamma) in the rescaled small-gap limit. For gap density p(delta)~C delta^a with a>-1 and finite support below Gamma/2, the ensemble mean Q(t)~ C/2 * GammaFunction((a+1)/2)*(Gamma/(2t))^((a+1)/2). Justification: on rescaling delta=u/sqrt(t) the slow coefficient tends to one, fast terms vanish and the integrand is dominated by a constant times u^a exp(-2u²/Gamma) near zero; fixed gaps bounded away from zero are exponentially suppressed. Finite samples eventually cross over to their smallest gap; this is an infinite-ensemble asymptotic, not an individual decay law. If gaps are differences of independently uniform bare frequencies, the triangular density p(delta)=2(1-delta/D)/D has nonzero density at zero. Square-root energy decay follows without putting the exponent in the dynamics. Independent baths damp both amplitudes and Q=exp(-2Gamma t); fixed positive gap decays exponentially; exactly zero gap is a permanent dark state. Repelling gap distributions p(delta) proportional to delta^a (a=1,2 controls; prescribed rather than generated) change the exponent to 1 and 1.5. This is conventional statistical subradiance, not an RH physical identification.

Mechanical check: b''+2G b'+Omega² b+2Omega delta q=0; q''+Omega² q+2Omega delta b=0, with b=q=b'=0, q'=sqrt(2). H=(b'²+q'²+Omega²(b²+q²))/2+2Omega delta bq is positive for 2delta<Omega, H'=-2G b'². The characteristic polynomial is (z²+Omega²)(z²+2Gz+Omega²)-(2Omega delta)². At z=iOmega, derivative at delta=0 is -4G Omega²; perturbation gives z=iOmega-delta²/G+O(delta^4) at fixed G,Omega, agreeing with the envelope energy rate to leading order. Independent RK4 with integrated energy loss checks the law, with deviations at larger gaps. No threshold value of 1/2 imposed; it is a decay exponent, not an RH abscissa or critical energy. An explicit falsifiable prediction: prepare equal-energy antiphase pairs coupled to a common Markov acoustic port; measure gap distribution independently and mean late retained energy. For near-zero gap density constant, quadratic single-pair linewidth and ensemble t^-1/2 follow; gap suppression changes the exponent. Separate baths remove this tail. Test time and sample-size cutoffs.

Executed twice in V8; quadrature 4 x 80,000 midpoint samples, 3 x 80,000 random pairs, 7 full mechanical integrations including timestep refinement. Fit last three times 10,000, 30,000, 100,000. Uniform slope 0.50001454, triangular 0.49604786, random seeds 0.48304–0.49846, repelling controls 1.00001930 and 1.50001454. Max ledger error 4.4729463e-5, refined 1.3725058e-6 for the worst case. Full mechanical measured/predicted energy rate ratios 1.0098–1.1193, consistent with a leading-order small-gap approximation, not exact equality at finite delta. All programmed assertions passed. Limitations: investigator-chosen Gamma, gap support, preparation and sample sizes; independent pairs and local Markov loss, no finite causal waveguide propagation or self-consistent nonlinear detuning, no emitted spectrum or arithmetic map; midpoint normalization and finite fits, three seeds, no confidence intervals or independent CI/laboratory validation; incomplete archive coverage. No user notification warranted. Next: test whether interacting pairs or a shared causal bath change the independently measured small-linewidth distribution and late tail, rather than prescribing gap statistics; distinguish finite size and continuum limits.

## Executable V8 JavaScript (Node replay)
~~~javascript
function experiment(){
 const gamma=1,D=.3,N=80000,times=[100,300,1000,3000,10000,30000,100000];
 function energy(delta,t){const s=Math.sqrt(gamma*gamma-4*delta*delta),r=-2*delta*delta/(gamma+s),f=-(gamma+s)/2,a=Math.exp(r*t),b=Math.exp(f*t);return ((-f*a+r*b)/s)**2+(delta*(a-b)/s)**2}
 function rng(s){return ()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return (s+.5)/4294967296}}
 function fit(t,e){let x=t.map(Math.log),y=e.map(Math.log),m=x.reduce((a,b)=>a+b,0)/x.length,n=y.reduce((a,b)=>a+b,0)/y.length;return -x.reduce((a,b,i)=>a+(b-m)*(y[i]-n),0)/x.reduce((a,b)=>a+(b-m)**2,0)}
 function quad(alpha,tri=false){let out=times.map(()=>0),norm=0;for(let j=0;j<N;j++){const x=(j+.5)/N,delta=D*x,w=tri?2*(1-x):(alpha+1)*x**alpha;norm+=w;times.forEach((t,i)=>out[i]+=w*energy(delta,t))}out=out.map(x=>x/norm);return {alpha,tri,energy:out,lateSlope:fit(times.slice(-3),out.slice(-3)),predicted:(alpha+1)/2}}
 let rows=[quad(0),quad(1),quad(2),quad(0,true)];
 let random=[];for(let seed of [17,31,73]){let r=rng(seed),out=times.map(()=>0);for(let j=0;j<N;j++){let d=D*Math.abs(r()-r());times.forEach((t,i)=>out[i]+=energy(d,t)/N)}random.push({seed,energy:out,lateSlope:fit(times.slice(-3),out.slice(-3))})}
 function mech(O,G,d,h){let b=0,q=0,v=0,w=Math.sqrt(2),loss=0,maxErr=0;let t1=G/(d*d),t2=2*t1,steps=Math.round(t2/h),mid=Math.round(t1/h),e1=0,e2=0;h=t2/steps;function deriv(z){let [b,q,v,w]=z;return [v,w,-O*O*b-2*O*d*q-2*G*v,-O*O*q-2*O*d*b,2*G*v*v]}function E(z){let [b,q,v,w]=z;return (v*v+w*w+O*O*(b*b+q*q))/2+2*O*d*b*q}let z=[b,q,v,w,loss];for(let k=1;k<=steps;k++){let a=deriv(z),c=deriv(z.map((x,i)=>x+h*a[i]/2)),f=deriv(z.map((x,i)=>x+h*c[i]/2)),g=deriv(z.map((x,i)=>x+h*f[i]));z=z.map((x,i)=>x+h*(a[i]+2*c[i]+2*f[i]+g[i])/6);if(k%100===0||k===steps)maxErr=Math.max(maxErr,Math.abs(E(z)+z[4]-1));if(k===mid)e1=E(z);if(k===steps)e2=E(z)}let rate=-Math.log(e2/e1)/((steps-mid)*h),pred=2*d*d/G;return {O,G,d,h,rate,pred,ratio:rate/pred,maxErr,e1,e2}}
 let mechanical=[];for(let O of [2,4])for(let d of [.02,.04,.06])mechanical.push(mech(O,.2,d,.02));mechanical.push(mech(4,.2,.02,.01));
 let controls={independentAt100:Math.exp(-2*gamma*100),fixedGapAt100:energy(.15,100),fixedGapAt10000:energy(.15,10000),exactDarkAt100000:energy(0,100000)};
 const maxError=Math.max(...mechanical.map(x=>x.maxErr)),maxSlopeError=Math.max(...rows.map(x=>Math.abs(x.lateSlope-x.predicted)));
 if(maxError>1e-3||maxSlopeError>.035||Math.abs(mechanical[3].rate-mechanical[6].rate)>1e-5||Math.abs(mechanical[0].ratio-1)>.03)throw Error(JSON.stringify({maxError,maxSlopeError,mechanical}));
 return {N,times,rows,random,mechanical,controls,maxError,maxSlopeError};
}
console.log(JSON.stringify(experiment(),null,2));
~~~
## Complete executed output
~~~json
{
  "N": 80000,
  "times": [
    100,
    300,
    1000,
    3000,
    10000,
    30000,
    100000
  ],
  "rows": [
    {
      "alpha": 0,
      "tri": false,
      "energy": [
        0.2096805596896994,
        0.12075168772380075,
        0.06608026145208741,
        0.038141904130635146,
        0.02088935238922419,
        0.012060171666789798,
        0.006605570267161731
      ],
      "lateSlope": 0.500014541640121,
      "predicted": 0.5
    },
    {
      "alpha": 1,
      "tri": false,
      "energy": [
        0.05583906246036028,
        0.018549590575900738,
        0.005558338918643251,
        0.0018521607128153131,
        0.0005555833519113838,
        0.00018518828483155437,
        0.00005555584635972859
      ],
      "lateSlope": 1.0000192975941675,
      "predicted": 1
    },
    {
      "alpha": 2,
      "tri": false,
      "energy": [
        0.017474745429567805,
        0.003354241878681085,
        0.0005506692601173475,
        0.0001059497425412827,
        0.000017407793788977553,
        0.0000033500476881423417,
        5.504641889929344e-7
      ],
      "lateSlope": 1.500014544824682,
      "predicted": 1.5
    },
    {
      "alpha": 0,
      "tri": true,
      "energy": [
        0.3635220569190435,
        0.2229537848716971,
        0.12660218398553238,
        0.07443164754845445,
        0.04122312142653715,
        0.023935155048748154,
        0.013155584687963585
      ],
      "lateSlope": 0.4960478559659498,
      "predicted": 0.5
    }
  ],
  "random": [
    {
      "seed": 17,
      "energy": [
        0.3641633455156892,
        0.22356325730606855,
        0.12691024005516974,
        0.07437234960665548,
        0.04118860444913602,
        0.024123461659810264,
        0.013541856093963205
      ],
      "lateSlope": 0.4830427716085111
    },
    {
      "seed": 31,
      "energy": [
        0.36317939653874254,
        0.22274237624705445,
        0.1265668917071029,
        0.07428278854271397,
        0.04095945843533924,
        0.02384829828353006,
        0.01323439799410389
      ],
      "lateSlope": 0.49062571141464056
    },
    {
      "seed": 73,
      "energy": [
        0.364720445885396,
        0.2238455648709586,
        0.12682392210776375,
        0.07422553735672406,
        0.040843651942764306,
        0.02361664867867814,
        0.012961611749080377
      ],
      "lateSlope": 0.49846318693826636
    }
  ],
  "mechanical": [
    {
      "O": 2,
      "G": 0.2,
      "d": 0.02,
      "h": 0.02,
      "rate": 0.004044068533564526,
      "pred": 0.004,
      "ratio": 1.0110171333911315,
      "maxErr": 6.600701085712757e-7,
      "e1": 0.13685926146546512,
      "e2": 0.018118234144104177
    },
    {
      "O": 2,
      "G": 0.2,
      "d": 0.04,
      "h": 0.02,
      "rate": 0.016652641425679383,
      "pred": 0.016,
      "ratio": 1.0407900891049615,
      "maxErr": 1.3657348207907205e-7,
      "e1": 0.14123632264218938,
      "e2": 0.017616824030505147
    },
    {
      "O": 2,
      "G": 0.2,
      "d": 0.06,
      "h": 0.01999840012798976,
      "rate": 0.04029226200157457,
      "pred": 0.036,
      "ratio": 1.1192295000437382,
      "maxErr": 3.953361671360511e-8,
      "e1": 0.15351487892122206,
      "e2": 0.01636816833127415
    },
    {
      "O": 4,
      "G": 0.2,
      "d": 0.02,
      "h": 0.02,
      "rate": 0.0040392949018211825,
      "pred": 0.004,
      "ratio": 1.0098237254552955,
      "maxErr": 0.00004472946306122161,
      "e1": 0.13667172172012787,
      "e2": 0.018136643738342336
    },
    {
      "O": 4,
      "G": 0.2,
      "d": 0.04,
      "h": 0.02,
      "rate": 0.016695036324939808,
      "pred": 0.016,
      "ratio": 1.043439770308738,
      "maxErr": 0.000011250145082852825,
      "e1": 0.14174775061282627,
      "e2": 0.01758716778812587
    },
    {
      "O": 4,
      "G": 0.2,
      "d": 0.06,
      "h": 0.01999840012798976,
      "rate": 0.03988802277084313,
      "pred": 0.036,
      "ratio": 1.1080006325234204,
      "maxErr": 0.0000050483468206907745,
      "e1": 0.15162052205831178,
      "e2": 0.016533350258759683
    },
    {
      "O": 4,
      "G": 0.2,
      "d": 0.02,
      "h": 0.01,
      "rate": 0.004039124019245263,
      "pred": 0.004,
      "ratio": 1.0097810048113158,
      "maxErr": 0.0000013725058006786028,
      "e1": 0.13668325890758737,
      "e2": 0.018139724564191707
    }
  ],
  "controls": {
    "independentAt100": 1.3838965267367376e-87,
    "fixedGapAt100": 0.010726167940750236,
    "fixedGapAt10000": 9.80241514196874e-201,
    "exactDarkAt100000": 1
  },
  "maxError": 0.00004472946306122161,
  "maxSlopeError": 0.003952144034050198
}
~~~
