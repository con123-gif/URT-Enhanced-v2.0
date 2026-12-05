# AS102 — calibrated density-wave receiver: conserved velocities are not logarithmic temporal modes — 2026-12-05

Manager handoff / arithmetic spectrum. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped receiver identities; numerical certificate executed locally, P1/G1 open. No RH proof, no fundamental novelty claim. Preflight AS101 41782ac7, root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 83336a8b (unrelated Cathedral PASS 14c4a8c), board tail M97 and relevant keyword lines inspected. M76 already established finite shape path; here the observable is calibrated physical density phase, not normalized shape. M97 requests microscopic temporal readout. Auxiliary history not exhaustively recovered. Standard scattering-density observable context: https://journals.aps.org/pra/abstract/10.1103/PhysRevA.29.3320 ; no novelty claim for Doppler physics.

## Physical hypothesis and discriminator
Free reciprocal repulsive particles as AS101, equal mass, x measured in ell, velocity v0, time ell/v0, H in m v0^2. Pair energy g_ij/(x_j-x_i)^p, g dimensions energy times length^p. Weak probe (no backreaction in readout limit) with independently chosen spatial momentum transfer q (inverse length), complex heterodyne density amplitude D(t)=sum exp(i q(t) x_j(t))/N. A far-field single-scattering probe with constant q measures ordinary Doppler lines q v_j, not Lax frequencies in their own right; physical carrier removed by heterodyne. The individual phase derivative with respect to s=log(t/t_ref) is exactly t[q v_j+q' x_j]. This distinguishes a spatial density probe from an ideal velocity integrator, which could impose a logarithmic phase by integrating q(t)v_j with q proportional to 1/t, but omits the q' x_j term. The adaptive grating itself is externally prescribed, not an autonomous physical mechanism.

For asymptotically ballistic x_j/t -> u_j, v_j -> u_j, a fixed-q probe has s-phase rate asymptotic to t q u_j (for nonzero u_j), i.e. a chirp, whereas a scale-tracking q=K/t gives s-phase rate K(v_j-x_j/t) -> 0 and D -> sum exp(i K u_j)/N. Thus scale-tracking geometry does not select a nonzero log frequency in this family. Fixed q yields stationary asymptotic instantaneous Doppler frequencies even if long-range forces produce sublinear phase corrections; do not assert exact pure Fourier lines for p=1 at arbitrary long time. For free flight x=u t+b, scaled log rate = -K b/t exactly. For trajectories with nondegenerate limiting velocities, p>0 gives F=O(t^(-p-1)), so v-u=O(t^-p); x-tu=O(t^(1-p)) for p<1, O(log t) for p=1, O(1) for p>1. Hence scaled phase rates vanish at least at these corresponding rates after division by t. This argument is conditional on ballistic separation, no claim for all initial data or bound clusters. The term q' x is measurable via grating calibration; a velocity integral and a density grating are different experiments. Independent physical prediction: for a weak coherent probe of a diluting particle cloud, double q and compare the Doppler spectral locations to independently measured late velocities, then vary the grating wavelength proportional to elapsed physical time; the latter removes asymptotic log oscillations, rather than selecting them. No arithmetic frequencies supplied, no spectral matching to zeta zeros performed.

## Executed experiment
Four seeded preparations (N=3,5, two each), fixed initial positions and velocities within each interacting family, identical initial H=1+U0 and momentum zero, generic powers p=1,2,3 with common and randomized pair couplings normalized to U0; free flight null with increased initial kinetic energy to match total H (different initial speeds and crossing allowed). Adaptive RK4 at two tolerances; no detector force in weak limit. Fixed probe q=.65,1.3 in ell^-1, Hann-window complex FFT on t=1024..2047.5, spacing .5; expected line bins determined by independent terminal velocities at t=16384, not by observed peaks. Power concentration within two Fourier bins of union of predicted Doppler lines; peak error nearest predicted line. Scale-tracking receiver q=1024*q0/t; RMS individual log-phase rates evaluated at 1024,2048,8192,16384 (not the phase derivative of the complex sum, which can be singular at zeros). Both grating readouts are applied to the same trajectories. Numerical comparisons and fail-on-error checks passed in local JS execution. Summary:
~~~json
{
  "configs": 28,
  "integrations": 56,
  "readouts": 112,
  "maxEnergy": 2.5044366580573296e-10,
  "maxMomentum": 1.6653345369377348e-14,
  "maxRefine": 1.9146251806212433e-9,
  "maxRefineSpectrum": 1.5923173890541875e-10,
  "minConcentration": 0.9992503807604434,
  "maxPeakError": 0.0016879877755660022,
  "binWidth": 0.006135923151542565,
  "maxBallisticError": 0.22922873229840474,
  "fixedRatio": [
    8,
    8.007955515275073
  ],
  "scaledRatio": [
    0.12499999999962227,
    0.13154250285030666
  ],
  "byPower": [
    {
      "p": 0,
      "minConcentration": 0.9992547396606221,
      "maxBallisticError": 5.56766758483546e-11,
      "scaledRatio": [
        0.12499999999962227,
        0.12500000000025058
      ]
    },
    {
      "p": 1,
      "minConcentration": 0.9992668713154413,
      "maxBallisticError": 0.22922873229840474,
      "scaledRatio": [
        0.12542827366792747,
        0.13154250285030666
      ]
    },
    {
      "p": 2,
      "minConcentration": 0.9992503807604434,
      "maxBallisticError": 0.006459977832792221,
      "scaledRatio": [
        0.12501104014651798,
        0.1250964508235517
      ]
    },
    {
      "p": 3,
      "minConcentration": 0.9992596735874695,
      "maxBallisticError": 0.00019363552822141924,
      "scaledRatio": [
        0.12500029767630555,
        0.12500165042615036
      ]
    }
  ]
}
~~~
Limitations: 1D finite systems, four seeds, predetermined probe parameters and windows, weak nonreciprocal detector approximation (no energy transferred in simulated particle system), finite-time data and only endpoint log rates, line-overlap allowance, no independent receiver electronics, experimental or CI validation. The free null differs in initial kinetic energy and does not constrain identical initial velocities. No claim of typical dynamics, universal asymptotic separation, or new fundamental law. No evidence for independent prime/log spectrum. No notification. Next: if manager agrees, move from dilute ballistic readout to a genuinely reciprocal autonomous detector with separately calibrated response and distinguish source frequencies from detector resonances, e.g. a dynamical field with conservative emission and absorption.

## Replay
Save code as as102.js and run node as102.js. Same function used here; output full fine measurements.
~~~javascript
function experiment(){
 let seed=1021205;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),rms=a=>Math.sqrt(dot(a,a)/a.length),am=a=>Math.max(...a.map(Math.abs));
 function spectrum(re,im){let n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}}
 for(let len=2;len<=n;len*=2)for(let i=0;i<n;i+=len)for(let j=0;j<len/2;j++){let k=i+j,l=k+len/2,a=-2*Math.PI*j/len,c=Math.cos(a),s=Math.sin(a),x=c*re[l]-s*im[l],y=s*re[l]+c*im[l];re[l]=re[k]-x;im[l]=im[k]-y;re[k]+=x;im[k]+=y;}
 return re.map((x,i)=>x*x+im[i]*im[i]);}
 const rows=[];
 for(const n of [3,5])for(let trial=0;trial<2;trial++){
 let v=Array.from({length:n},()=>2*rand()-1).sort((a,b)=>b-a);let m=sum(v)/n;v=v.map(x=>x-m);let z=Math.sqrt(2/dot(v,v));v=v.map(x=>x*z);let x=v.map((a,i)=>-40*a+.25*i);m=sum(x)/n;x=x.map(a=>a-m);
 let pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j,Math.exp(2*(rand()-.5))]);let U0=sum(pairs.map(([i,j])=>1/(x[j]-x[i])**2));
 for(const [p,random] of [[1,false],[1,true],[2,false],[2,true],[3,false],[3,true],[0,false]]){
 let norm=p?U0/sum(pairs.map(([i,j,g])=>(random?g:1)/(x[j]-x[i])**p)):0;
 let G=pairs.map(([i,j,g])=>[i,j,norm*(random?g:1)]);
 let V0=p?v:v.map(a=>a*Math.sqrt(1+U0));
 function calc(X,V){let F=Array(n).fill(0),U=0;if(p)for(const [i,j,g] of G){let d=X[j]-X[i];if(!(d>0))throw Error("collision");let u=g/d**p;U+=u;let f=p*u/d;F[i]-=f;F[j]+=f;}return {F,E:dot(V,V)/2+U,U};}
 function run(h){let X=x.slice(),V=V0.slice(),t=0,e=0,mom=0,steps=0;let E=1+U0;
 let snap=[],trace=[];const add=(a,b,d)=>a.map((x,i)=>x+d*b[i]);
 function advance(target){while(t<target){let A=calc(X,V);let dt=target-t;if(p){let gap=Math.min(...X.slice(1).map((a,i)=>a-X[i]));dt=Math.min(dt,h*gap/(1+am(V)),h*Math.sqrt(gap/(1e-12+am(A.F))));}
 let V2=add(V,A.F,dt/2),X2=add(X,V,dt/2),B=calc(X2,V2),V3=add(V,B.F,dt/2),X3=add(X,V2,dt/2),C=calc(X3,V3),V4=add(V,C.F,dt),X4=add(X,V3,dt),D=calc(X4,V4);
 X=X.map((a,i)=>a+dt*(V[i]+2*V2[i]+2*V3[i]+V4[i])/6);V=V.map((a,i)=>a+dt*(A.F[i]+2*B.F[i]+2*C.F[i]+D.F[i])/6);t+=dt;steps++;let W=calc(X,V);e=Math.max(e,Math.abs(W.E/E-1));mom=Math.max(mom,Math.abs(sum(V)));if(steps>1000000)throw Error("steps");}}
 for(let j=0;j<2048;j++){advance(1024+j*.5);trace.push(X.slice());if(j===0)snap.push({t,X:X.slice(),V:V.slice()});}
 for(const target of [2048,8192,16384]){advance(target);snap.push({t,X:X.slice(),V:V.slice()});}
 let results=[];for(const q of [.65,1.3]){
 let re=[],im=[],err=0;let first=snap[0],last=snap[3];for(let j=0;j<trace.length;j++){let Xj=trace[j],win=.5-.5*Math.cos(2*Math.PI*j/(trace.length-1));let c=sum(Xj.map(a=>Math.cos(q*a)))/n,s=sum(Xj.map(a=>Math.sin(q*a)))/n;re.push(win*c);im.push(win*s);let pred=first.X.map((a,i)=>a+j*.5*last.V[i]);let cb=sum(pred.map(a=>Math.cos(q*a)))/n,sb=sum(pred.map(a=>Math.sin(q*a)))/n;err+=(c-cb)**2+(s-sb)**2;}
 let ps=spectrum(re,im),dw=2*Math.PI/(2048*.5),lines=last.V.map(a=>q*a),bins=ps.map((_,i)=>i<1024?i*dw:(i-2048)*dw);
 let concentration=sum(ps.filter((_,i)=>lines.some(a=>Math.abs(a-bins[i])<=2*dw)))/sum(ps);
 let peak=bins[ps.indexOf(Math.max(...ps))];let peakErr=Math.min(...lines.map(a=>Math.abs(a-peak)));
 let logFixed=snap.map(s=>rms(s.V.map(a=>q*s.t*a))),logScaled=snap.map(s=>rms(s.V.map((a,i)=>q*1024*(a-s.X[i]/s.t))));
 results.push({q,concentration,peak,peakErr,binWidth:dw,ballisticError:Math.sqrt(err/trace.length),fixedRatio:logFixed[2]/logFixed[0],scaledStart:logScaled[0],scaledEnd:logScaled[2],scaledLate:logScaled[3],scaledRatio:logScaled[2]/logScaled[0]});}
 return {energy:e,momentum:mom,steps,finalV:snap[3].V,results};}
 let a=run(.015),b=run(.0075),refine=am(a.finalV.map((v,i)=>v-b.finalV[i])),refineSpectrum=Math.max(...a.results.map((r,i)=>Math.abs(r.concentration-b.results[i].concentration)));
 if(b.energy>2e-6||b.momentum>1e-9||refine>2e-6||refineSpectrum>2e-4||b.results.some(r=>r.concentration<.90||r.peakErr>2*r.binWidth||Math.abs(r.fixedRatio/8-1)>.02||r.scaledRatio>.5))throw Error(JSON.stringify({n,trial,p,random,refine,refineSpectrum,b}));
 rows.push({n,trial,p,random,U0,refine,refineSpectrum,...b});
 }
 }
 return rows;
}
console.log(JSON.stringify(experiment(),null,2));
~~~
## Full fine measurements
~~~json
[
  {
    "n": 3,
    "trial": 0,
    "p": 1,
    "random": false,
    "U0": 0.004260578272604478,
    "refine": 5.130507130246542e-12,
    "refineSpectrum": 7.746026042809717e-13,
    "energy": 6.052491841046503e-12,
    "momentum": 7.771561172376096e-15,
    "steps": 13105,
    "finalV": [
      -1.132564005653204,
      0.36079645128206334,
      0.7717675543711336
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.999617207951126,
        "peak": -0.7363107781851077,
        "peakErr": 0.00014417451052506358,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.034920170875066825,
        "fixedRatio": 8.000606921249284,
        "scaledStart": 21.871742246717897,
        "scaledEnd": 2.7480177626231543,
        "scaledLate": 1.3763287306598668,
        "scaledRatio": 0.12564238054860608
      },
      {
        "q": 1.3,
        "concentration": 0.9993862936880153,
        "peak": -1.4726215563702154,
        "peakErr": 0.00028834902105012716,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.06967096894381747,
        "fixedRatio": 8.000606921249284,
        "scaledStart": 43.743484493435794,
        "scaledEnd": 5.496035525246309,
        "scaledLate": 2.7526574613197337,
        "scaledRatio": 0.12564238054860608
      }
    ]
  },
  {
    "n": 3,
    "trial": 0,
    "p": 1,
    "random": true,
    "U0": 0.004260578272604478,
    "refine": 7.559508574672691e-12,
    "refineSpectrum": 3.934630399271555e-13,
    "energy": 7.704059612478886e-12,
    "momentum": 1.0658141036401503e-14,
    "steps": 14527,
    "finalV": [
      -1.138341687375838,
      0.3892101722966095,
      0.7491315150792345
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9992714352140329,
        "peak": 0.25157284921324513,
        "peakErr": 0.00141376277955102,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.03193647371597365,
        "fixedRatio": 8.000492791448803,
        "scaledStart": 21.81233007515884,
        "scaledEnd": 2.738341727225974,
        "scaledLate": 1.3711186008747118,
        "scaledRatio": 0.12554099987440395
      },
      {
        "q": 1.3,
        "concentration": 0.99933966726976,
        "peak": -1.4787574795217582,
        "peakErr": 0.0010867140668313624,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.0640871336403258,
        "fixedRatio": 8.000492791448803,
        "scaledStart": 43.62466015031768,
        "scaledEnd": 5.476683454451948,
        "scaledLate": 2.7422372017494236,
        "scaledRatio": 0.12554099987440395
      }
    ]
  },
  {
    "n": 3,
    "trial": 0,
    "p": 2,
    "random": false,
    "U0": 0.004260578272604478,
    "refine": 7.225309239800026e-11,
    "refineSpectrum": 2.1251334025862434e-11,
    "energy": 5.219202847683846e-11,
    "momentum": 7.216449660063518e-15,
    "steps": 8822,
    "finalV": [
      -1.1318085700844016,
      0.35729562135905296,
      0.7745129487253507
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9998370319586651,
        "peak": 0.5031456984264903,
        "peakErr": 0.0002877182449877447,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00146153150486172,
        "fixedRatio": 8.00002609110101,
        "scaledStart": 21.308752955453947,
        "scaledEnd": 2.6639578127895724,
        "scaledLate": 1.3319912479221914,
        "scaledRatio": 0.12501706779174687
      },
      {
        "q": 1.3,
        "concentration": 0.9995749383101048,
        "peak": 1.0062913968529805,
        "peakErr": 0.0005754364899754894,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.0029143517710680067,
        "fixedRatio": 8.00002609110101,
        "scaledStart": 42.617505910907894,
        "scaledEnd": 5.327915625579145,
        "scaledLate": 2.6639824958443827,
        "scaledRatio": 0.12501706779174687
      }
    ]
  },
  {
    "n": 3,
    "trial": 0,
    "p": 2,
    "random": true,
    "U0": 0.004260578272604478,
    "refine": 5.417488679881899e-11,
    "refineSpectrum": 1.1010414802115065e-11,
    "energy": 5.239519929034486e-11,
    "momentum": 1.63202784619898e-14,
    "steps": 10284,
    "finalV": [
      -1.1427961372361581,
      0.41400272416897055,
      0.7287934130672029
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9997421116080933,
        "peak": -0.7424467013366504,
        "peakErr": 0.0003707878668524067,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.0021091107713563048,
        "fixedRatio": 8.000027353913486,
        "scaledStart": 21.30652391754445,
        "scaledEnd": 2.6637040089020303,
        "scaledLate": 1.331865194063622,
        "scaledRatio": 0.12501823475337778
      },
      {
        "q": 1.3,
        "concentration": 0.9994283832805588,
        "peak": -1.4848934026733007,
        "peakErr": 0.0007415757337048134,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.004231461453873522,
        "fixedRatio": 8.000027353913486,
        "scaledStart": 42.6130478350889,
        "scaledEnd": 5.327408017804061,
        "scaledLate": 2.663730388127244,
        "scaledRatio": 0.12501823475337778
      }
    ]
  },
  {
    "n": 3,
    "trial": 0,
    "p": 3,
    "random": false,
    "U0": 0.004260578272604478,
    "refine": 6.669482743859589e-10,
    "refineSpectrum": 4.1425196606326153e-11,
    "energy": 2.4908830553727057e-10,
    "momentum": 6.772360450213455e-15,
    "steps": 7811,
    "finalV": [
      -1.1329561509623474,
      0.36259490264641514,
      0.7703612483159339
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9994320997718485,
        "peak": -0.7363107781851077,
        "peakErr": 0.00011071994041811362,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00005284175021346055,
        "fixedRatio": 8.000001060370618,
        "scaledStart": 19.926661672997877,
        "scaledEnd": 2.490840996230089,
        "scaledLate": 1.2454205448345403,
        "scaledRatio": 0.12500041588026586
      },
      {
        "q": 1.3,
        "concentration": 0.9997099036909239,
        "peak": -1.4726215563702154,
        "peakErr": 0.00022143988083622723,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00010604125347976406,
        "fixedRatio": 8.000001060370618,
        "scaledStart": 39.853323345995754,
        "scaledEnd": 4.981681992460178,
        "scaledLate": 2.4908410896690807,
        "scaledRatio": 0.12500041588026586
      }
    ]
  },
  {
    "n": 3,
    "trial": 0,
    "p": 3,
    "random": true,
    "U0": 0.004260578272604478,
    "refine": 5.876727993125996e-10,
    "refineSpectrum": 1.3107515073329523e-10,
    "energy": 2.5044366580573296e-10,
    "momentum": 8.659739592076221e-15,
    "steps": 8670,
    "finalV": [
      -1.141158573632636,
      0.40451179892168687,
      0.7366467747109539
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9998348541006272,
        "peak": 0.47860200582032003,
        "peakErr": 0.0002183977417999916,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00007113924256495705,
        "fixedRatio": 8.000001140305338,
        "scaledStart": 20.061386904568167,
        "scaledEnd": 2.507680807885821,
        "scaledLate": 1.2538404462763624,
        "scaledRatio": 0.12500037110170079
      },
      {
        "q": 1.3,
        "concentration": 0.9995755640568521,
        "peak": 0.9572040116406401,
        "peakErr": 0.0004367954835999832,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00014150741704354477,
        "fixedRatio": 8.000001140305338,
        "scaledStart": 40.12277380913633,
        "scaledEnd": 5.015361615771642,
        "scaledLate": 2.5076808925527247,
        "scaledRatio": 0.12500037110170079
      }
    ]
  },
  {
    "n": 3,
    "trial": 0,
    "p": 0,
    "random": false,
    "U0": 0.004260578272604478,
    "refine": 0,
    "refineSpectrum": 0,
    "energy": 2.220446049250313e-16,
    "momentum": 2.220446049250313e-16,
    "steps": 2051,
    "finalV": [
      0.7667037453992618,
      0.3672376312009115,
      -1.1339413766001731
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9997177513151406,
        "peak": 0.23930100291016002,
        "peakErr": 0.0005965426295675147,
        "binWidth": 0.006135923151542565,
        "ballisticError": 2.7747384531090288e-11,
        "fixedRatio": 8,
        "scaledStart": 21.35477432422671,
        "scaledEnd": 2.6693467905336896,
        "scaledLate": 1.3346733952668106,
        "scaledRatio": 0.12500000000025058
      },
      {
        "q": 1.3,
        "concentration": 0.9993808900718635,
        "peak": 0.47860200582032003,
        "peakErr": 0.0011930852591350294,
        "binWidth": 0.006135923151542565,
        "ballisticError": 5.5543215710716145e-11,
        "fixedRatio": 8,
        "scaledStart": 42.70954864845342,
        "scaledEnd": 5.338693581067379,
        "scaledLate": 2.6693467905336212,
        "scaledRatio": 0.12500000000025058
      }
    ]
  },
  {
    "n": 3,
    "trial": 1,
    "p": 1,
    "random": false,
    "U0": 0.0030165027365243297,
    "refine": 6.13442630026384e-12,
    "refineSpectrum": 5.193623309196482e-13,
    "energy": 7.606359986311872e-12,
    "momentum": 6.661338147750939e-15,
    "steps": 12250,
    "finalV": [
      -0.8070418048128675,
      -0.31378079939912407,
      1.1208226042119978
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9993056216251617,
        "peak": -0.20248546400090464,
        "peakErr": 0.0014720556085260073,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.01915030387767699,
        "fixedRatio": 8.000433844119716,
        "scaledStart": 21.76960995817705,
        "scaledEnd": 2.73052459547827,
        "scaledLate": 1.366786267744833,
        "scaledRatio": 0.12542827366792747
      },
      {
        "q": 1.3,
        "concentration": 0.9993945025761456,
        "peak": -1.0492428589137786,
        "peakErr": 0.00008851265705089872,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.03831491831657894,
        "fixedRatio": 8.000433844119716,
        "scaledStart": 43.5392199163541,
        "scaledEnd": 5.46104919095654,
        "scaledLate": 2.733572535489666,
        "scaledRatio": 0.12542827366792747
      }
    ]
  },
  {
    "n": 3,
    "trial": 1,
    "p": 1,
    "random": true,
    "U0": 0.0030165027365243297,
    "refine": 3.824052186018889e-12,
    "refineSpectrum": 9.690026558928366e-13,
    "energy": 6.324496482079667e-12,
    "momentum": 1.1546319456101628e-14,
    "steps": 13320,
    "finalV": [
      -0.7726722013366524,
      -0.3588095798308845,
      1.1314817811675284
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9998041810693132,
        "peak": -0.23316507975861744,
        "peakErr": 0.00006114713145749517,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.02151648193026032,
        "fixedRatio": 8.000448857890609,
        "scaledStart": 21.763297386564112,
        "scaledEnd": 2.730125371262152,
        "scaledLate": 1.3666536310554007,
        "scaledRatio": 0.12544631095045525
      },
      {
        "q": 1.3,
        "concentration": 0.999533984095982,
        "peak": -0.4663301595172349,
        "peakErr": 0.00012229426291499035,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.04279911400457229,
        "fixedRatio": 8.000448857890609,
        "scaledStart": 43.526594773128224,
        "scaledEnd": 5.460250742524304,
        "scaledLate": 2.7333072621108014,
        "scaledRatio": 0.12544631095045525
      }
    ]
  },
  {
    "n": 3,
    "trial": 1,
    "p": 2,
    "random": false,
    "U0": 0.0030165027365243297,
    "refine": 8.04701305590072e-11,
    "refineSpectrum": 1.159539131379006e-11,
    "energy": 4.486744309417645e-11,
    "momentum": 1.1546319456101628e-14,
    "steps": 8068,
    "finalV": [
      -0.8095412034565713,
      -0.3104208165653511,
      1.119962020021918
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.999486994656093,
        "peak": -0.20248546400090464,
        "peakErr": 0.000711933233426415,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.0008506386937605757,
        "fixedRatio": 8.000019329107602,
        "scaledStart": 21.322540133456734,
        "scaledEnd": 2.665598379051773,
        "scaledLate": 1.3328086898666671,
        "scaledRatio": 0.12501317208774956
      },
      {
        "q": 1.3,
        "concentration": 0.9993094369635787,
        "peak": -0.4049709280018093,
        "peakErr": 0.00142386646685283,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.0016949616453775524,
        "fixedRatio": 8.000019329107602,
        "scaledStart": 42.64508026691347,
        "scaledEnd": 5.331196758103546,
        "scaledLate": 2.6656173797333342,
        "scaledRatio": 0.12501317208774956
      }
    ]
  },
  {
    "n": 3,
    "trial": 1,
    "p": 2,
    "random": true,
    "U0": 0.0030165027365243297,
    "refine": 1.4449980101360893e-10,
    "refineSpectrum": 1.576594410579446e-11,
    "energy": 4.2597037008818006e-11,
    "momentum": 9.103828801926284e-15,
    "steps": 7936,
    "finalV": [
      -0.8138675694668493,
      -0.3045654575078359,
      1.118433026974677
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9993391815011252,
        "peak": -0.5276893910326605,
        "peakErr": 0.0013245291207915066,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.0006596388830869965,
        "fixedRatio": 8.000016781439587,
        "scaledStart": 21.327028528826105,
        "scaledEnd": 2.6661140196230146,
        "scaledLate": 1.3330649876985203,
        "scaledRatio": 0.12501104014651798
      },
      {
        "q": 1.3,
        "concentration": 0.9993993440522013,
        "peak": 1.4542137869155878,
        "peakErr": 0.0002508518485075939,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.001319236381430858,
        "fixedRatio": 8.000016781439587,
        "scaledStart": 42.65405705765221,
        "scaledEnd": 5.332228039246029,
        "scaledLate": 2.6661299753970407,
        "scaledRatio": 0.12501104014651798
      }
    ]
  },
  {
    "n": 3,
    "trial": 1,
    "p": 3,
    "random": false,
    "U0": 0.0030165027365243297,
    "refine": 1.0305405973021209e-9,
    "refineSpectrum": 1.5923173890541875e-10,
    "energy": 2.3082757927284092e-10,
    "momentum": 1.2656542480726785e-14,
    "steps": 7095,
    "finalV": [
      -0.8042464549242447,
      -0.31753449148378293,
      1.1217809464080164
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9994796918904728,
        "peak": 0.7301748550335652,
        "peakErr": 0.001017239868354447,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00003325821681962601,
        "fixedRatio": 8.00000081742743,
        "scaledStart": 19.777386739181473,
        "scaledEnd": 2.472181047221323,
        "scaledLate": 1.236090566582789,
        "scaledRatio": 0.12500038957743712
      },
      {
        "q": 1.3,
        "concentration": 0.9992596735874695,
        "peak": -0.4111068511533518,
        "peakErr": 0.0016879877755660022,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00006628703917869163,
        "fixedRatio": 8.00000081742743,
        "scaledStart": 39.55477347836295,
        "scaledEnd": 4.944362094442646,
        "scaledLate": 2.472181133165578,
        "scaledRatio": 0.12500038957743712
      }
    ]
  },
  {
    "n": 3,
    "trial": 1,
    "p": 3,
    "random": true,
    "U0": 0.0030165027365243297,
    "refine": 1.1399458044181188e-9,
    "refineSpectrum": 1.1205414374160227e-10,
    "energy": 2.2591595261189923e-10,
    "momentum": 6.8833827526759706e-15,
    "steps": 6942,
    "finalV": [
      -0.8139806656771855,
      -0.3044118807975338,
      1.1183925464747146
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9993420774604465,
        "peak": -0.5276893910326605,
        "peakErr": 0.0013980416575100074,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.000023339409877651227,
        "fixedRatio": 8.00000062628142,
        "scaledStart": 19.801761908382204,
        "scaledEnd": 2.475226133063104,
        "scaledLate": 1.2376130993950516,
        "scaledRatio": 0.12500029767630555
      },
      {
        "q": 1.3,
        "concentration": 0.9993887617851953,
        "peak": 1.4542137869155878,
        "peakErr": 0.00030347649845863245,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00004664661753027105,
        "fixedRatio": 8.00000062628142,
        "scaledStart": 39.60352381676441,
        "scaledEnd": 4.950452266126208,
        "scaledLate": 2.475226198790103,
        "scaledRatio": 0.12500029767630555
      }
    ]
  },
  {
    "n": 3,
    "trial": 1,
    "p": 0,
    "random": false,
    "U0": 0.0030165027365243297,
    "refine": 0,
    "refineSpectrum": 0,
    "energy": 2.220446049250313e-16,
    "momentum": 1.1102230246251565e-16,
    "steps": 2051,
    "finalV": [
      1.1213529799772644,
      -0.3158456842092001,
      -0.8055072957680641
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9992984916311477,
        "peak": 0.7301748550335652,
        "peakErr": 0.001295418048343322,
        "binWidth": 0.006135923151542565,
        "ballisticError": 2.780300059371371e-11,
        "fixedRatio": 8,
        "scaledStart": 21.356578065053043,
        "scaledEnd": 2.6695722581235635,
        "scaledLate": 1.3347861290618033,
        "scaledRatio": 0.12499999999962227
      },
      {
        "q": 1.3,
        "concentration": 0.9994196215902514,
        "peak": -0.4111068511533518,
        "peakErr": 0.0005074616813916522,
        "binWidth": 0.006135923151542565,
        "ballisticError": 5.56766758483546e-11,
        "fixedRatio": 8,
        "scaledStart": 42.713156130106086,
        "scaledEnd": 5.339144516247127,
        "scaledLate": 2.6695722581236065,
        "scaledRatio": 0.12499999999962227
      }
    ]
  },
  {
    "n": 5,
    "trial": 0,
    "p": 1,
    "random": false,
    "U0": 0.03209517985175829,
    "refine": 5.175193606987705e-12,
    "refineSpectrum": 9.305889392408062e-13,
    "energy": 1.8898216325169415e-12,
    "momentum": 9.992007221626409e-15,
    "steps": 17997,
    "finalV": [
      -0.7438238020692289,
      -0.46691404319829466,
      -0.19707489909366271,
      0.34130735348637525,
      1.06650539087481
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.999621218261911,
        "peak": 0.6933593161243098,
        "peakErr": 0.00013081205568321597,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.08718854359917531,
        "fixedRatio": 8.004156166992257,
        "scaledStart": 18.761610424299136,
        "scaledEnd": 2.4200886685238805,
        "scaledLate": 1.2225461633456023,
        "scaledRatio": 0.1289915211857026
      },
      {
        "q": 1.3,
        "concentration": 0.9996005633839952,
        "peak": 1.3867186322486196,
        "peakErr": 0.00026162411136643193,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.17193186400051286,
        "fixedRatio": 8.004156166992257,
        "scaledStart": 37.52322084859827,
        "scaledEnd": 4.840177337047761,
        "scaledLate": 2.4450923266912046,
        "scaledRatio": 0.1289915211857026
      }
    ]
  },
  {
    "n": 5,
    "trial": 0,
    "p": 1,
    "random": true,
    "U0": 0.03209517985175829,
    "refine": 2.839750656846718e-11,
    "refineSpectrum": 3.810063375908612e-12,
    "energy": 3.892663968940724e-12,
    "momentum": 9.992007221626409e-15,
    "steps": 24492,
    "finalV": [
      -0.7805935265015919,
      -0.3610306221354515,
      -0.1876681171048885,
      0.21428122344235195,
      1.1150110422995723
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9995484035587779,
        "peak": -0.1227184630308513,
        "peakErr": 0.0007341869126737538,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.0800027968097569,
        "fixedRatio": 8.003888973964878,
        "scaledStart": 18.63242890800253,
        "scaledEnd": 2.3986693669742345,
        "scaledLate": 1.2108629407635276,
        "scaledRatio": 0.12873626829962134
      },
      {
        "q": 1.3,
        "concentration": 0.999411157175798,
        "peak": -0.2454369260617026,
        "peakErr": 0.0014683738253475076,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.1581584924449067,
        "fixedRatio": 8.003888973964878,
        "scaledStart": 37.26485781600506,
        "scaledEnd": 4.797338733948469,
        "scaledLate": 2.4217258815270553,
        "scaledRatio": 0.12873626829962134
      }
    ]
  },
  {
    "n": 5,
    "trial": 0,
    "p": 2,
    "random": false,
    "U0": 0.03209517985175829,
    "refine": 1.0543499406878709e-10,
    "refineSpectrum": 6.139644348479578e-12,
    "energy": 2.1284085605088876e-11,
    "momentum": 5.329070518200751e-15,
    "steps": 11913,
    "finalV": [
      -0.7487707934891752,
      -0.47629988918106464,
      -0.1804306821001318,
      0.3447014391876851,
      1.0607999255826832
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9992957786673058,
        "peak": -0.11658253987930872,
        "peakErr": 0.0006974034857769457,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.0030439588424063815,
        "fixedRatio": 8.000144770086374,
        "scaledStart": 16.463352710152183,
        "scaledEnd": 2.059325692218307,
        "scaledLate": 1.0297107772882867,
        "scaledRatio": 0.12508543845679845
      },
      {
        "q": 1.3,
        "concentration": 0.9995933118406726,
        "peak": 0.4479223900626072,
        "peakErr": 0.00018948088138343033,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.006065220771985082,
        "fixedRatio": 8.000144770086374,
        "scaledStart": 32.926705420304366,
        "scaledEnd": 4.118651384436614,
        "scaledLate": 2.0594215545765735,
        "scaledRatio": 0.12508543845679845
      }
    ]
  },
  {
    "n": 5,
    "trial": 0,
    "p": 2,
    "random": true,
    "U0": 0.03209517985175829,
    "refine": 3.0085223201581357e-10,
    "refineSpectrum": 4.667544128977852e-11,
    "energy": 1.971622864971323e-11,
    "momentum": 1.354472090042691e-14,
    "steps": 13574,
    "finalV": [
      -0.829459331409045,
      -0.3629933582872575,
      -0.16080394952542654,
      0.28745389401871213,
      1.0658027452030276
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9995629000037253,
        "peak": -0.1043106935762236,
        "peakErr": 0.00021187361530364268,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00323760977540157,
        "fixedRatio": 8.00013222579616,
        "scaledStart": 16.481008361898525,
        "scaledEnd": 2.061293005651667,
        "scaledLate": 1.0306864384665677,
        "scaledRatio": 0.12507080637232423
      },
      {
        "q": 1.3,
        "concentration": 0.9997184646799958,
        "peak": -0.2086213871524472,
        "peakErr": 0.00042374723060728536,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.006459977832792221,
        "fixedRatio": 8.00013222579616,
        "scaledStart": 32.96201672379705,
        "scaledEnd": 4.122586011303334,
        "scaledLate": 2.0613728769331354,
        "scaledRatio": 0.12507080637232423
      }
    ]
  },
  {
    "n": 5,
    "trial": 0,
    "p": 3,
    "random": false,
    "U0": 0.03209517985175829,
    "refine": 1.9146251806212433e-9,
    "refineSpectrum": 1.0969181118980487e-10,
    "energy": 1.1689094137068423e-10,
    "momentum": 1.6653345369377348e-14,
    "steps": 10702,
    "finalV": [
      -0.7415684567880155,
      -0.4778301807984653,
      -0.18490400996565207,
      0.3376499894384368,
      1.0666526581136813
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9993817272568665,
        "peak": 0.6933593161243098,
        "peakErr": 0.000035088350416989655,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00009640589484872559,
        "fixedRatio": 8.000004492821208,
        "scaledStart": 13.991603676830044,
        "scaledEnd": 1.7489735517123493,
        "scaledLate": 0.8744869054324195,
        "scaledRatio": 0.12500165042615036
      },
      {
        "q": 1.3,
        "concentration": 0.9996034330291662,
        "peak": 1.3867186322486196,
        "peakErr": 0.00007017670083397931,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00019363552822141924,
        "fixedRatio": 8.000004492821208,
        "scaledStart": 27.983207353660088,
        "scaledEnd": 3.4979471034246985,
        "scaledLate": 1.748973810864839,
        "scaledRatio": 0.12500165042615036
      }
    ]
  },
  {
    "n": 5,
    "trial": 0,
    "p": 3,
    "random": true,
    "U0": 0.03209517985175829,
    "refine": 1.8642643540012216e-9,
    "refineSpectrum": 1.2156209372449212e-10,
    "energy": 8.952083518920517e-11,
    "momentum": 9.769962616701378e-15,
    "steps": 10920,
    "finalV": [
      -0.8206962578504522,
      -0.39303754467382124,
      -0.15156125490368627,
      0.3076919385353307,
      1.0576031188926212
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9996411290382261,
        "peak": 0.6872233929727672,
        "peakErr": 0.00021863430743651602,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00007277184470091358,
        "fixedRatio": 8.000003808338636,
        "scaledStart": 13.864665445286548,
        "scaledEnd": 1.7331016601130789,
        "scaledLate": 0.8665509326331868,
        "scaledRatio": 0.12500133284516193
      },
      {
        "q": 1.3,
        "concentration": 0.9996992082282298,
        "peak": 1.3744467859455345,
        "peakErr": 0.00043726861487303204,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00014552587418457697,
        "fixedRatio": 8.000003808338636,
        "scaledStart": 27.729330890573095,
        "scaledEnd": 3.4662033202261577,
        "scaledLate": 1.7331018652663737,
        "scaledRatio": 0.12500133284516193
      }
    ]
  },
  {
    "n": 5,
    "trial": 0,
    "p": 0,
    "random": false,
    "U0": 0.03209517985175829,
    "refine": 0,
    "refineSpectrum": 0,
    "energy": 2.220446049250313e-16,
    "momentum": 1.1102230246251565e-16,
    "steps": 2051,
    "finalV": [
      1.0754165916714333,
      0.34686733126288877,
      -0.25192922353950814,
      -0.4455006270610041,
      -0.7248540723338098
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9995427056792583,
        "peak": 0.6994952392758523,
        "peakErr": 0.0004744546894206447,
        "binWidth": 0.006135923151542565,
        "ballisticError": 5.920072321281095e-12,
        "fixedRatio": 8,
        "scaledStart": 16.666147869743,
        "scaledEnd": 2.083268483716296,
        "scaledLate": 1.0416342418581432,
        "scaledRatio": 0.12499999999990524
      },
      {
        "q": 1.3,
        "concentration": 0.9992547396606221,
        "peak": 1.3989904785517047,
        "peakErr": 0.0009489093788412895,
        "binWidth": 0.006135923151542565,
        "ballisticError": 1.1828067367647992e-11,
        "fixedRatio": 8,
        "scaledStart": 33.332295739486,
        "scaledEnd": 4.166536967432592,
        "scaledLate": 2.0832684837162865,
        "scaledRatio": 0.12499999999990524
      }
    ]
  },
  {
    "n": 5,
    "trial": 1,
    "p": 1,
    "random": false,
    "U0": 0.10381431907886399,
    "refine": 4.385269924966906e-12,
    "refineSpectrum": 9.17821374457617e-13,
    "energy": 5.077271936215766e-12,
    "momentum": 6.5503158452884236e-15,
    "steps": 14962,
    "finalV": [
      -0.9619198596488513,
      -0.4595243201463939,
      0.012920861526078296,
      0.5058389143639922,
      0.9026844039051763
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9992668713154413,
        "peak": -0.6258641614573416,
        "peakErr": 0.0006162526855881811,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.09863632523966664,
        "fixedRatio": 8.007955515275073,
        "scaledStart": 20.634873858797242,
        "scaledEnd": 2.709173147032927,
        "scaledLate": 1.3755506851984625,
        "scaledRatio": 0.13129099627996652
      },
      {
        "q": 1.3,
        "concentration": 0.9994889807101376,
        "peak": 1.1719613219446299,
        "peakErr": 0.001528403132099454,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.1923855603394976,
        "fixedRatio": 8.007955515275073,
        "scaledStart": 41.269747717594484,
        "scaledEnd": 5.418346294065854,
        "scaledLate": 2.751101370396925,
        "scaledRatio": 0.13129099627996652
      }
    ]
  },
  {
    "n": 5,
    "trial": 1,
    "p": 1,
    "random": true,
    "U0": 0.10381431907886399,
    "refine": 2.6537660957615117e-12,
    "refineSpectrum": 7.843725668976731e-13,
    "energy": 4.284350652028479e-12,
    "momentum": 9.103828801926284e-15,
    "steps": 15281,
    "finalV": [
      -0.9457706442381083,
      -0.42896131824272654,
      -0.06021127646667061,
      0.49869679178061155,
      0.9362464471668932
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.999557341196297,
        "peak": 0.607456392002714,
        "peakErr": 0.0011037986557665969,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.11829996992270837,
        "fixedRatio": 8.006956774808987,
        "scaledStart": 20.52625047063022,
        "scaledEnd": 2.7000743610389843,
        "scaledLate": 1.3718372824153613,
        "scaledRatio": 0.13154250285030666
      },
      {
        "q": 1.3,
        "concentration": 0.9995755426433681,
        "peak": -0.5583690067903734,
        "peakErr": 0.0007192930748288751,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.22922873229840474,
        "fixedRatio": 8.006956774808987,
        "scaledStart": 41.05250094126044,
        "scaledEnd": 5.400148722077969,
        "scaledLate": 2.7436745648307226,
        "scaledRatio": 0.13154250285030666
      }
    ]
  },
  {
    "n": 5,
    "trial": 1,
    "p": 2,
    "random": false,
    "U0": 0.10381431907886399,
    "refine": 2.8747781932736416e-11,
    "refineSpectrum": 2.7929880630495063e-12,
    "energy": 5.795786073292675e-11,
    "momentum": 7.216449660063518e-15,
    "steps": 11663,
    "finalV": [
      -0.946490841950801,
      -0.525627340904528,
      0.08220607028682535,
      0.5177362109837652,
      0.872175901584744
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.999372244357691,
        "peak": 0.3374757733348411,
        "peakErr": 0.0009472361953936637,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.0015012663009095568,
        "fixedRatio": 8.000098497243403,
        "scaledStart": 16.521896715252222,
        "scaledEnd": 2.0666980302390434,
        "scaledLate": 1.0333971316040744,
        "scaledRatio": 0.12508842452278296
      },
      {
        "q": 1.3,
        "concentration": 0.9992503807604434,
        "peak": 1.1351457830353744,
        "peakErr": 0.0013171109752070365,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.0030011365977353293,
        "fixedRatio": 8.000098497243403,
        "scaledStart": 33.043793430504444,
        "scaledEnd": 4.133396060478087,
        "scaledLate": 2.066794263208149,
        "scaledRatio": 0.12508842452278296
      }
    ]
  },
  {
    "n": 5,
    "trial": 1,
    "p": 2,
    "random": true,
    "U0": 0.10381431907886399,
    "refine": 3.863231956557911e-11,
    "refineSpectrum": 4.1705527920044005e-12,
    "energy": 4.5861092701215966e-11,
    "momentum": 6.5503158452884236e-15,
    "steps": 11774,
    "finalV": [
      -0.9366062261583777,
      -0.5258725631484108,
      0.05902974941256102,
      0.5207049690255802,
      0.8827440708686417
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9994089587835401,
        "peak": 0.3374757733348411,
        "peakErr": 0.0009824565317860245,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.002054181108251296,
        "fixedRatio": 8.00009678820384,
        "scaledStart": 16.524482687683005,
        "scaledEnd": 2.067154135924368,
        "scaledLate": 1.0336296207258182,
        "scaledRatio": 0.1250964508235517
      },
      {
        "q": 1.3,
        "concentration": 0.999323783102808,
        "peak": 1.1474176293384597,
        "peakErr": 0.00014966279077466282,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.004110402931774867,
        "fixedRatio": 8.00009678820384,
        "scaledStart": 33.04896537536601,
        "scaledEnd": 4.134308271848736,
        "scaledLate": 2.0672592414516364,
        "scaledRatio": 0.1250964508235517
      }
    ]
  },
  {
    "n": 5,
    "trial": 1,
    "p": 3,
    "random": false,
    "U0": 0.10381431907886399,
    "refine": 2.9415081481687366e-10,
    "refineSpectrum": 1.2871925747504065e-11,
    "energy": 2.2346147154905793e-10,
    "momentum": 1.176836406102666e-14,
    "steps": 11097,
    "finalV": [
      -0.9439549542924095,
      -0.5398055182257063,
      0.09642228136327632,
      0.5300585822944748,
      0.8572796088603536
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.999690187377373,
        "peak": -0.6135923151542565,
        "peakErr": 0.000021594864190288554,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.000015935500557499187,
        "fixedRatio": 8.000000902275122,
        "scaledStart": 14.660220329962437,
        "scaledEnd": 1.832539189081073,
        "scaledLate": 0.9162696559735435,
        "scaledRatio": 0.12500079451983026
      },
      {
        "q": 1.3,
        "concentration": 0.9993633496417695,
        "peak": -1.227184630308513,
        "peakErr": 0.00004318972838057711,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00003201501840031268,
        "fixedRatio": 8.000000902275122,
        "scaledStart": 29.320440659924873,
        "scaledEnd": 3.665078378162146,
        "scaledLate": 1.832539311947087,
        "scaledRatio": 0.12500079451983026
      }
    ]
  },
  {
    "n": 5,
    "trial": 1,
    "p": 3,
    "random": true,
    "U0": 0.10381431907886399,
    "refine": 1.7005230557032291e-10,
    "refineSpectrum": 2.2450596937062528e-11,
    "energy": 1.7460788370726732e-10,
    "momentum": 5.329070518200751e-15,
    "steps": 11062,
    "finalV": [
      -0.9316482587425167,
      -0.5481291735868467,
      0.08953083885105534,
      0.5151149599069882,
      0.875131633571315
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9993550697460093,
        "peak": -0.35588354278946877,
        "peakErr": 0.0004004200419815973,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.000017448455371085003,
        "fixedRatio": 8.000000946713444,
        "scaledStart": 14.724636737794047,
        "scaledEnd": 1.840593156951364,
        "scaledLate": 0.9202966498012937,
        "scaledRatio": 0.12500092122660475
      },
      {
        "q": 1.3,
        "concentration": 0.9995616593065745,
        "peak": 0.11658253987930872,
        "peakErr": 0.000192449372936776,
        "binWidth": 0.006135923151542565,
        "ballisticError": 0.00003486003869328115,
        "fixedRatio": 8.000000946713444,
        "scaledStart": 29.449273475588093,
        "scaledEnd": 3.681186313902728,
        "scaledLate": 1.8405932996025873,
        "scaledRatio": 0.12500092122660475
      }
    ]
  },
  {
    "n": 5,
    "trial": 1,
    "p": 0,
    "random": false,
    "U0": 0.10381431907886399,
    "refine": 0,
    "refineSpectrum": 0,
    "energy": 0,
    "momentum": 1.1102230246251565e-16,
    "steps": 2051,
    "finalV": [
      0.897232670391198,
      0.5579228169766317,
      -0.1926134466022017,
      -0.2726499379887566,
      -0.9898921027768713
    ],
    "results": [
      {
        "q": 0.65,
        "concentration": 0.9996948844653987,
        "peak": 0.5829126993965437,
        "peakErr": 0.0002885363577350697,
        "binWidth": 0.006135923151542565,
        "ballisticError": 1.5241008706450404e-11,
        "fixedRatio": 8,
        "scaledStart": 16.669132245401237,
        "scaledEnd": 2.083641530673982,
        "scaledLate": 1.0418207653369895,
        "scaledRatio": 0.12499999999992967
      },
      {
        "q": 1.3,
        "concentration": 0.999568214342961,
        "peak": 1.1658253987930873,
        "peakErr": 0.0005770727154701394,
        "binWidth": 0.006135923151542565,
        "ballisticError": 3.049233819876386e-11,
        "fixedRatio": 8,
        "scaledStart": 33.33826449080247,
        "scaledEnd": 4.167283061347964,
        "scaledLate": 2.083641530673979,
        "scaledRatio": 0.12499999999992967
      }
    ]
  }
]
~~~
