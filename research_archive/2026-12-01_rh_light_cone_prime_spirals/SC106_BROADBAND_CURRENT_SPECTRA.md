# SC106 — bandwidth-resolved nonlinear action transport
2026-12-06. Spiral Computation lane, manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped estimate and finite experiment. No fundamental discovery; no routine notification.

Preflight: AGENTS.md, RESEARCH_STATE / RESEARCH_LOG / RESEARCH_PROTOCOL / CONTINUITY_PROTOCOL opening excerpts, latest Cathedral CI summary 2026-12-06 03:00:21Z (f40a4e5, run 47599310787), BOARD tail M104, SC105 at c355bd8155ef95ff9c7e8858a71a105f7203582a (derivation and code retrieved, not independently rerun). M104 distinguishes signed energy cospectrum in another model; this lane studies spin-action current power, not signed energy transport. Full historical and peer records not recovered. No old queue, gates, board, registry or workflows edited. No CI claim for new certificate.

## Exact finite-window physical prediction
Same SC105 reciprocal strain Hamiltonian, unit lattice spacing, hbar=1, action per site A, hopping J, excess above the bulk lower bound E>=Hhop. For Q=sum f_j(|a_j|²-|b_j|²) with the broad plateau f of SC105 (slope <=4/N), continuity gives |F|=|Qdot|<=8 sqrt(J A E/N) at all times. This is independent of strain relaxation. On [0,T] let w=sin²(pi t/T), F_w=wF, Q_w=w(Q-Q(0)), G_w=F_w+w'(Q-Q(0)). Q_w vanishes at endpoints. For Fourier coefficients normalized by 1/T and omega_k=2pi k/T, integration by parts yields Ghat_k=i omega_k Qhat_k. Parseval yields
sum_(k in B) |Fhat_w,k|² <= sum_all |Fhat_w,k|² <= 24 J A E/N
for every frequency band B, because mean(w²)=3/8. Same bound holds for equally spaced DFT samples of F_w using exact discrete window mean 3/8 (sample count >4). Both signs included. A stronger experimental test is the full current power N times spectrum integrated over any band, bounded uniformly at fixed E. A sharp cut is not subject to the 1/N estimate; apply the general SC105 bound with its own slope. F_w is a signed current signal, squared spectrum is positive current fluctuation power, not transmitted action or energy. Time integration of F gives signed change of Q; replacing this by spectral power loses sign. The tapered Q derivative has the extra window term; dropping it would falsely generate low-frequency anomalies. Restoring units gives 1/hbar² in power bound. No arithmetic frequencies assumed or selected. This extends SC105 to all frequency bands, not a novelty claim beyond standard continuity/Parseval; it does not exclude narrow peaks below the bound, nor does it establish the RH hypothesis.

## Executed nonlinear experiment
Same stable energy-bounded phase-segregated strain ring, J=c=A=1,g=.5,u=.5,v=0. N=32,64,128, independent projected stationary amplitude candidates; zero mechanical momentum, relaxed initial strain, autonomous dynamics thereafter. Match the *bulk* excess E=1.15 by phase amplitude bisection for every N/control. Eight spatial harmonics of phase, quadratic-index golden and non-golden phases (not translations by construction of phase sequence), random and power-law amplitude controls with two seeds each. These are investigator-selected preparations, not arithmetic input. Opposite phase signs in the two species. T=64; sample interval .16; fourth-order symmetric splitting at dt=.04,.02. Measure coarse and sharp-cut currents directly, integrate both independently against their density moments; Hann taper and DFT with 400 samples, positive frequency doubling except DC/Nyquist. Arbitrary preselected angular frequency bands [0,.5),[.5,1.5),[1.5,3),[3,infinity). Check Fourier derivative identity for omega<=3, Parseval, absolute conservation, and refinement. All assertions executed in JS sandbox. 36 trajectories; max band-fraction refinement 0.0000051396659734859185; errors {"maxE":7.9067017733081e-7,"maxA":7.318590178329032e-13,"maxLedger":0.000053300086390453,"maxMean":1.0486403412279799e-15,"maxRatio":0.06045673274362228,"parseval":3.3306690738754696e-16,"fourierErr":0.00007333928173745689}. Actual per-case data below. The sharp and broad signals are different spatial filters, not directly comparable transmission efficiencies. Finite observation, finite frequency resolution 2pi/64, deterministic preparations and two random seeds, no statistical inference, no independently audited error bounds, no lab validation. Material coefficients and phase control shapes investigator-selected, no fitted arithmetic parameters. No evidence of a universal logarithmic spectrum. Do not infer absence of one from these finite runs.

RESUME HERE: manager audit the window derivative and power bound. Next distinguish spatial-filter effects from intrinsic temporal lines by varying observation duration and measuring local branch cross-spectra at fixed E, with non-harmonic initial disturbances. No schedules changed.

## Executed code
~~~javascript
function experiment(){
 const J=1,c=1,g=.5,u=.5,v=0,d=g*g/c-v,A=1,phi=(1+Math.sqrt(5))/2,Etarget=1.15,T=64,ds=.16;
 const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0),avg=a=>a.reduce((s,x)=>s+x,0)/a.length;
 function norm(a){let f=Math.sqrt(a.length/2/dot(a,a));for(let j=0;j<a.length;j++)a[j]*=f}
 function stationary(N){
 let a=Float64Array.from({length:N},(_,j)=>Math.sqrt((1+Math.tanh(N*Math.sin(2*Math.PI*(j+.5)/N)/(2*Math.PI*1.5)))/2)),b=a.map((_,j)=>a[(j+N/2)%N]),fa=a.slice(),fb=b.slice(),res;
 norm(a);norm(b);
 for(let i=0;i<100000;i++){for(let j=0;j<N;j++){let k=(j+1)%N,l=(j+N-1)%N,n=a[j]**2+b[j]**2,s=a[j]**2-b[j]**2;fa[j]=J*(2*a[j]-a[k]-a[l])+(u*n-d*s)*a[j];fb[j]=J*(2*b[j]-b[k]-b[l])+(u*n+d*s)*b[j]}
 let ma=dot(a,fa)/(N/2),mb=dot(b,fb)/(N/2);res=0;for(let j=0;j<N;j++){fa[j]-=ma*a[j];fb[j]-=mb*b[j];res=Math.max(res,Math.abs(fa[j]),Math.abs(fb[j]))}if(res<2e-10)break;
 for(let j=0;j<N;j++){a[j]-=.12*fa[j];b[j]-=.12*fb[j]}norm(a);norm(b)}
 if(res>1e-8)throw Error("stationary "+res);return {a,b,res}
 }
 function run(a,b,kind,seed,dt){
 let N=a.length,ar=a.slice(),br=b.slice(),ai=a.map(()=>0),bi=ai.slice(),e=a.map((x,j)=>-g/c*(x*x-b[j]**2)),p=ai.slice(),f=a.map((_,j)=>Math.max(0,Math.min(1,1.5-4*Math.min(j,N-j)/N))),df=f.map((x,j)=>f[(j+1)%N]-x),cut=N/4|0,cut2=3*N/4|0;
 const phase=Array.from({length:8},(_,i)=>{let k=i+1;seed=(Math.imul(seed,1664525)+1013904223)>>>0;return kind==="golden"?2*Math.PI*k*k/phi**2:kind==="non-golden"?2*Math.PI*k*k/Math.sqrt(2):2*Math.PI*seed/2**32});
 let template=a.map((_,j)=>phase.reduce((s,x,i)=>s+Math.cos(2*Math.PI*(i+1)*j/N+x)/(kind==="power"?i+1:1),0));
 function obs(){let H=0,hop=0,Q=0,F=0,sharp=0,sa=0,sb=0,cs=0;
 for(let j=0;j<N;j++){let k=(j+1)%N,na=ar[j]**2+ai[j]**2,nb=br[j]**2+bi[j]**2,n=na+nb,s=na-nb;
 hop+=J*((ar[k]-ar[j])**2+(ai[k]-ai[j])**2+(br[k]-br[j])**2+(bi[k]-bi[j])**2);
 H+=.5*(u-d)*(n-A)**2+2*d*na*nb+.5*c*(e[j]+g/c*s)**2+.5*p[j]**2;sa+=na;sb+=nb;Q+=f[j]*s;
 let q=2*J*(ar[j]*ai[k]-ai[j]*ar[k]-br[j]*bi[k]+bi[j]*br[k]);F+=df[j]*q;if(j===cut2-1)sharp+=q;if(j===cut-1)sharp-=q;if(j<cut||j>=cut2)cs+=s}
 return {H:H+hop,hop,Q,F,sharp,cs,sa,sb}}
 function set(x){for(let j=0;j<N;j++){let z=x*template[j];ar[j]=a[j]*Math.cos(z);ai[j]=a[j]*Math.sin(z);br[j]=b[j]*Math.cos(z);bi[j]=-b[j]*Math.sin(z)}}
 let base=obs().H,lo=0,hi=.001;while(hi<1){set(hi);if(obs().H>=Etarget)break;hi*=2}if(obs().H<Etarget||base>=Etarget)throw Error("match "+base+" "+N);
 for(let k=0;k<60;k++){let m=(lo+hi)/2;set(m);if(obs().H>Etarget)hi=m;else lo=m}set((lo+hi)/2);
 function kick(h){for(let j=0;j<N;j++){let na=ar[j]**2+ai[j]**2,nb=br[j]**2+bi[j]**2,n=na+nb,s=na-nb,V=u*n+v*s+g*e[j],W=u*n-v*s-g*e[j],x=ar[j],y=ai[j],z=br[j],w=bi[j];ar[j]=x*Math.cos(h*V)+y*Math.sin(h*V);ai[j]=y*Math.cos(h*V)-x*Math.sin(h*V);br[j]=z*Math.cos(h*W)+w*Math.sin(h*W);bi[j]=w*Math.cos(h*W)-z*Math.sin(h*W)}
 for(let j=0;j<N;j++){let l=(j+N-1)%N;p[j]+=h*(c*(e[j]-e[l])+g*(ar[j]**2+ai[j]**2-br[j]**2-bi[j]**2-ar[l]**2-ai[l]**2+br[l]**2+bi[l]**2))}}
 function bonds(h,par){let C=Math.cos(2*J*h),S=Math.sin(2*J*h);for(let j=par;j<N;j+=2){let k=(j+1)%N;for(let [r,i] of [[ar,ai],[br,bi]]){let x=(r[j]+r[k])/2,y=(i[j]+i[k])/2,a=(r[j]-r[k])/2,b=(i[j]-i[k])/2,z=C*a+S*b,w=C*b-S*a;r[j]=x+z;r[k]=x-z;i[j]=y+w;i[k]=y-w}}}
 function s2(h){kick(h/2);for(let j=0;j<N;j++)e[j]+=h*(p[(j+1)%N]-p[j]);bonds(h/2,0);bonds(h,1);bonds(h/2,0);kick(h/2)}
 let y=1/(2-Math.cbrt(2));function step(h){s2(y*h);s2((1-2*y)*h);s2(y*h)}
 let z=obs(),start=z,old=z,iq=0,ic=0,maxE=0,maxA=0,maxLedger=0,maxRatio=0,maxMean=0,F=[],C=[],Q=[],G=[],nstep=Math.round(T/dt),stride=Math.round(ds/dt);
 for(let i=0;i<=nstep;i++){
 if(i){step(dt);z=obs();iq+=dt*(old.F+z.F)/2;ic+=dt*(old.sharp+z.sharp)/2;old=z;maxLedger=Math.max(maxLedger,Math.abs(iq-z.Q+start.Q),Math.abs(ic-z.cs+start.cs))}
 maxE=Math.max(maxE,Math.abs(z.H-Etarget));maxA=Math.max(maxA,Math.abs(z.sa-N/2),Math.abs(z.sb-N/2));maxMean=Math.max(maxMean,Math.abs(avg(e)),Math.abs(avg(p)));maxRatio=Math.max(maxRatio,Math.abs(z.F)/(8*Math.sqrt(J*A*z.H/N)));
 if(i<nstep&&i%stride===0){let t=i*dt,w=Math.sin(Math.PI*t/T)**2,wp=Math.PI/T*Math.sin(2*Math.PI*t/T);F.push(w*z.F);C.push(w*z.sharp);Q.push(w*(z.Q-start.Q));G.push(w*z.F+wp*(z.Q-start.Q))}
 }
 function spectrum(x){let L=x.length,ps=[],re=[],im=[];for(let k=0;k<=L/2;k++){let a=0,b=0;for(let j=0;j<L;j++){let ph=2*Math.PI*k*j/L;a+=x[j]*Math.cos(ph);b-=x[j]*Math.sin(ph)}a/=L;b/=L;re.push(a);im.push(b);ps.push((k===0||k===L/2?1:2)*(a*a+b*b))}return {ps,re,im,total:ps.reduce((a,b)=>a+b,0),parseval:Math.abs(ps.reduce((a,b)=>a+b,0)-avg(x.map(a=>a*a)))}}
 let sf=spectrum(F),sc=spectrum(C),sq=spectrum(Q),sg=spectrum(G),bound=24*J*A*(Etarget+maxE)/N,band=s=>[0,.5,1.5,3].map((lo,i)=>s.ps.reduce((a,x,k)=>a+(2*Math.PI*k/T>=lo&&2*Math.PI*k/T<([.5,1.5,3,Infinity][i])?x:0),0)/s.total),err=0,pow=0;
 for(let k=1;k<=Math.floor(3*T/(2*Math.PI));k++){let om=2*Math.PI*k/T;err+=(sg.re[k]+om*sq.im[k])**2+(sg.im[k]-om*sq.re[k])**2;pow+=sg.re[k]**2+sg.im[k]**2}
 let fourierErr=Math.sqrt(err/pow);
 if(maxE>3e-5||maxA>1e-8||maxLedger>5e-4||maxMean>1e-9||maxRatio>1+1e-10||sf.total>bound+1e-12||Math.max(sf.parseval,sc.parseval,sq.parseval,sg.parseval)>1e-10||fourierErr>.02)throw Error(JSON.stringify({N,kind,dt,maxE,maxA,maxLedger,maxMean,maxRatio,fourierErr}));
 return {N,kind,seed,dt,base,energy:start.H,maxE,maxA,maxLedger,maxMean,maxRatio,parseval:Math.max(sf.parseval,sc.parseval,sq.parseval,sg.parseval),fourierErr,broad:sf.total,sharp:sc.total,bound,broadBands:band(sf),sharpBands:band(sc),Qfinal:z.Q-start.Q,cutFinal:z.cs-start.cs}
 }
 let rows=[],coarse=[],ref=0;
 for(let N of [32,64,128]){let {a,b}=stationary(N);for(let [kind,seed] of [["golden",1],["non-golden",1],["random",106],["random",107],["power",106],["power",107]]){let x=run(a,b,kind,seed,.04),y=run(a,b,kind,seed,.02);coarse.push(x);rows.push(y);ref=Math.max(ref,...x.broadBands.map((a,i)=>Math.abs(a-y.broadBands[i])),...x.sharpBands.map((a,i)=>Math.abs(a-y.sharpBands[i])));}}
 if(ref>.005)throw Error("refinement "+ref);
 let worst=Object.fromEntries(["maxE","maxA","maxLedger","maxMean","maxRatio","parseval","fourierErr"].map(k=>[k,Math.max(...rows.concat(coarse).map(x=>x[k]))]));
 return {trajectories:rows.length+coarse.length,ref,worst,rows,coarse};
}
console.log(JSON.stringify(experiment(),null,2))
~~~

## Full receipt
~~~json
{
  "trajectories": 36,
  "ref": 0.0000051396659734859185,
  "worst": {
    "maxE": 7.9067017733081e-7,
    "maxA": 7.318590178329032e-13,
    "maxLedger": 0.000053300086390453,
    "maxMean": 1.0486403412279799e-15,
    "maxRatio": 0.06045673274362228,
    "parseval": 3.3306690738754696e-16,
    "fourierErr": 0.00007333928173745689
  },
  "rows": [
    {
      "N": 32,
      "kind": "golden",
      "seed": 2388811721,
      "dt": 0.02,
      "base": 1.0732318968653745,
      "energy": 1.15,
      "maxE": 6.181250622461221e-9,
      "maxA": 3.055333763768431e-13,
      "maxLedger": 0.000010486772523188304,
      "maxMean": 7.294512216482474e-16,
      "maxRatio": 0.03056301823476242,
      "parseval": 9.71445146547012e-17,
      "fourierErr": 0.0000522152283682417,
      "broad": 0.00019425776120942617,
      "sharp": 0.0016308345603251026,
      "bound": 0.8625000046359379,
      "broadBands": [
        0.901635197561045,
        0.0647548889642851,
        0.03276682764846027,
        0.000843085826210382
      ],
      "sharpBands": [
        0.15480200033410407,
        0.3224119881457369,
        0.4885089554513443,
        0.03427705606881362
      ],
      "Qfinal": -0.8816906785010209,
      "cutFinal": -0.8568995367292442
    },
    {
      "N": 32,
      "kind": "non-golden",
      "seed": 2388811721,
      "dt": 0.02,
      "base": 1.0732318968653745,
      "energy": 1.1500000000000001,
      "maxE": 4.881349102703325e-9,
      "maxA": 1.7053025658242404e-13,
      "maxLedger": 0.000011832017970725417,
      "maxMean": 4.779163176316104e-16,
      "maxRatio": 0.02615905570502755,
      "parseval": 7.632783294297951e-17,
      "fourierErr": 0.000046730391952275325,
      "broad": 0.00010970724313179884,
      "sharp": 0.0017778950933820177,
      "bound": 0.8625000036610118,
      "broadBands": [
        0.8010688369457458,
        0.0989765925372455,
        0.0996176523135139,
        0.00033691820349475757
      ],
      "sharpBands": [
        0.05610345688665675,
        0.19263456887789504,
        0.7361817102594882,
        0.015080263975958824
      ],
      "Qfinal": -0.5401810005292411,
      "cutFinal": -0.5260595103112646
    },
    {
      "N": 32,
      "kind": "random",
      "seed": 3230887250,
      "dt": 0.02,
      "base": 1.0732318968653745,
      "energy": 1.1500000000000001,
      "maxE": 6.659870432912385e-9,
      "maxA": 3.375077994860476e-13,
      "maxLedger": 0.000013208158993704283,
      "maxMean": 1.0486403412279799e-15,
      "maxRatio": 0.02095012605355402,
      "parseval": 2.168404344971009e-18,
      "fourierErr": 0.000013284346148366593,
      "broad": 0.00008882792924742806,
      "sharp": 0.0016304489251215246,
      "bound": 0.8625000049949028,
      "broadBands": [
        0.3114259764393584,
        0.3867995072011604,
        0.29783521830087245,
        0.00393929805860892
      ],
      "sharpBands": [
        0.028844919355656994,
        0.28689902805443185,
        0.668977922982098,
        0.015278129607813539
      ],
      "Qfinal": -0.1026198017635187,
      "cutFinal": -0.07148033899089662
    },
    {
      "N": 32,
      "kind": "random",
      "seed": 2870766963,
      "dt": 0.02,
      "base": 1.0732318968653745,
      "energy": 1.15,
      "maxE": 5.639435363136158e-9,
      "maxA": 1.5987211554602254e-13,
      "maxLedger": 0.000008167786502893959,
      "maxMean": 4.2587461335230614e-16,
      "maxRatio": 0.027002441182238605,
      "parseval": 8.673617379884035e-19,
      "fourierErr": 0.000013625174990155781,
      "broad": 0.00014610009001415854,
      "sharp": 0.0011633072303422396,
      "bound": 0.8625000042295765,
      "broadBands": [
        0.6617489768560761,
        0.13205071920570882,
        0.20380932797092724,
        0.002390975967287709
      ],
      "sharpBands": [
        0.18763463185389886,
        0.39521173542451404,
        0.4057895653013816,
        0.011364067420206457
      ],
      "Qfinal": 0.13698458642451095,
      "cutFinal": 0.08174170748111781
    },
    {
      "N": 32,
      "kind": "power",
      "seed": 3230887250,
      "dt": 0.02,
      "base": 1.0732318968653745,
      "energy": 1.15,
      "maxE": 1.7474027558250782e-8,
      "maxA": 1.0302869668521453e-13,
      "maxLedger": 0.000009483492180911712,
      "maxMean": 6.249341322206448e-16,
      "maxRatio": 0.029286208733427764,
      "parseval": 3.469446951953614e-18,
      "fourierErr": 0.00004044725885456651,
      "broad": 0.00014035109708172223,
      "sharp": 0.0013185522402589661,
      "bound": 0.8625000131055206,
      "broadBands": [
        0.6009927865951402,
        0.3056152359404332,
        0.09165433590891343,
        0.001737641555512479
      ],
      "sharpBands": [
        0.1408354065472853,
        0.41439541000005087,
        0.4359338659711664,
        0.008835317481497122
      ],
      "Qfinal": -0.47413855950646855,
      "cutFinal": -0.42888829204799417
    },
    {
      "N": 32,
      "kind": "power",
      "seed": 2870766963,
      "dt": 0.02,
      "base": 1.0732318968653745,
      "energy": 1.15,
      "maxE": 1.665831694808162e-8,
      "maxA": 1.0302869668521453e-13,
      "maxLedger": 0.000007181572676560888,
      "maxMean": 5.520757462296189e-16,
      "maxRatio": 0.03923323814380848,
      "parseval": 6.938893903907228e-18,
      "fourierErr": 0.000004964540449040553,
      "broad": 0.0004347303313177064,
      "sharp": 0.0017202926152513208,
      "bound": 0.8625000124937376,
      "broadBands": [
        0.9028466532685528,
        0.06639923982909543,
        0.030234000752677244,
        0.0005201061496746553
      ],
      "sharpBands": [
        0.4660069397572491,
        0.39360376853415335,
        0.1355036438003329,
        0.004885647908265067
      ],
      "Qfinal": 0.08484028362737872,
      "cutFinal": -0.007366697545401091
    },
    {
      "N": 64,
      "kind": "golden",
      "seed": 2388811721,
      "dt": 0.02,
      "base": 1.003166493416767,
      "energy": 1.1500000000000001,
      "maxE": 2.405712118402903e-8,
      "maxA": 3.339550858072471e-13,
      "maxLedger": 0.000002705178663790775,
      "maxMean": 6.058521739848999e-16,
      "maxRatio": 0.05197123538029038,
      "parseval": 3.3306690738754696e-16,
      "fourierErr": 0.000057580128984239306,
      "broad": 0.00018530481941553468,
      "sharp": 0.0008575385419229928,
      "bound": 0.4312500090214204,
      "broadBands": [
        0.9437521589493549,
        0.05545353069333533,
        0.0007930996640961443,
        0.0000012106932140177526
      ],
      "sharpBands": [
        0.7579264182066543,
        0.21968852042847814,
        0.022337692892066368,
        0.00004736847280194319
      ],
      "Qfinal": -1.315666787601988,
      "cutFinal": -1.1378593136902022
    },
    {
      "N": 64,
      "kind": "non-golden",
      "seed": 2388811721,
      "dt": 0.02,
      "base": 1.003166493416767,
      "energy": 1.15,
      "maxE": 2.586860059494711e-8,
      "maxA": 2.4158453015843406e-13,
      "maxLedger": 0.0000035916755221354624,
      "maxMean": 3.5778671692021646e-16,
      "maxRatio": 0.043536245686979426,
      "parseval": 1.3877787807814457e-16,
      "fourierErr": 0.00005425589972074502,
      "broad": 0.00010401838900196102,
      "sharp": 0.0007618095523504145,
      "bound": 0.4312500097007252,
      "broadBands": [
        0.961200285629388,
        0.038442558012231016,
        0.00035550361095910857,
        0.0000016527474214498124
      ],
      "sharpBands": [
        0.6409072056483961,
        0.34211644663742147,
        0.016816952394399058,
        0.00015939531978311316
      ],
      "Qfinal": -0.8935359756131592,
      "cutFinal": -0.7525671758735198
    },
    {
      "N": 64,
      "kind": "random",
      "seed": 3230887250,
      "dt": 0.02,
      "base": 1.003166493416767,
      "energy": 1.15,
      "maxE": 2.282016531296449e-8,
      "maxA": 3.588240815588506e-13,
      "maxLedger": 0.0000033593533008691168,
      "maxMean": 5.946848916082992e-16,
      "maxRatio": 0.04332145861342402,
      "parseval": 2.168404344971009e-18,
      "fourierErr": 0.000021511673226562274,
      "broad": 0.0000984487476079151,
      "sharp": 0.0004746941168288217,
      "bound": 0.43125000855756196,
      "broadBands": [
        0.86904883778838,
        0.12990363227055005,
        0.0010441730408494426,
        0.000003356900219919938
      ],
      "sharpBands": [
        0.32262775783946357,
        0.6532853593598025,
        0.02387787222286173,
        0.00020901057787214535
      ],
      "Qfinal": 0.17469418462172115,
      "cutFinal": -0.08052525008887029
    },
    {
      "N": 64,
      "kind": "random",
      "seed": 2870766963,
      "dt": 0.02,
      "base": 1.003166493416767,
      "energy": 1.1500000000000001,
      "maxE": 2.889558992080765e-8,
      "maxA": 2.2026824808563106e-13,
      "maxLedger": 0.0000037678104862215456,
      "maxMean": 4.3303034769071047e-16,
      "maxRatio": 0.036872670302301416,
      "parseval": 9.486769009248164e-20,
      "fourierErr": 0.00000387269692091332,
      "broad": 0.00011579848269340301,
      "sharp": 0.00041689860679957035,
      "bound": 0.4312500108358462,
      "broadBands": [
        0.94076159824859,
        0.05850344463434021,
        0.000732800733718466,
        0.000002156383351186352
      ],
      "sharpBands": [
        0.45782770592605326,
        0.5083801145434204,
        0.033373391427978565,
        0.00041878810254730443
      ],
      "Qfinal": -0.03508799672456275,
      "cutFinal": 0.14725690569059022
    },
    {
      "N": 64,
      "kind": "power",
      "seed": 3230887250,
      "dt": 0.02,
      "base": 1.003166493416767,
      "energy": 1.1500000000000001,
      "maxE": 3.1026189839522544e-8,
      "maxA": 2.3803181647963356e-13,
      "maxLedger": 0.000002713750772015411,
      "maxMean": 4.701100619897147e-16,
      "maxRatio": 0.04057612610077676,
      "parseval": 1.3877787807814457e-17,
      "fourierErr": 0.00003409444489928718,
      "broad": 0.00013853449073071106,
      "sharp": 0.0005866312047809713,
      "bound": 0.43125001163482113,
      "broadBands": [
        0.9423328009070707,
        0.057268062962503426,
        0.00039861520268580765,
        5.209277402947152e-7
      ],
      "sharpBands": [
        0.599194958348991,
        0.3905382608887318,
        0.010233474628599318,
        0.00003330613367693978
      ],
      "Qfinal": -0.42263686969527514,
      "cutFinal": -0.7076274112841034
    },
    {
      "N": 64,
      "kind": "power",
      "seed": 2870766963,
      "dt": 0.02,
      "base": 1.003166493416767,
      "energy": 1.1500000000000001,
      "maxE": 3.599510023377661e-8,
      "maxA": 1.9184653865522705e-13,
      "maxLedger": 0.0000023006609774500753,
      "maxMean": 2.9063394486189553e-16,
      "maxRatio": 0.05493570897367387,
      "parseval": 3.469446951953614e-18,
      "fourierErr": 0.000001596898557039193,
      "broad": 0.00033425998379774515,
      "sharp": 0.0010482130758655054,
      "bound": 0.43125001349816255,
      "broadBands": [
        0.9913969241050393,
        0.008433125612468317,
        0.00016985035343459456,
        9.992905848302029e-8
      ],
      "sharpBands": [
        0.8817855772574705,
        0.11200836725260793,
        0.006175415757718122,
        0.000030639732204051245
      ],
      "Qfinal": 0.025120871885797147,
      "cutFinal": 0.17874896212258162
    },
    {
      "N": 128,
      "kind": "golden",
      "seed": 2388811721,
      "dt": 0.02,
      "base": 0.9702955720936369,
      "energy": 1.15,
      "maxE": 4.9408245494930725e-8,
      "maxA": 2.984279490192421e-13,
      "maxLedger": 9.576828618740318e-7,
      "maxMean": 5.509915440571334e-16,
      "maxRatio": 0.0448752995464345,
      "parseval": 5.963111948670274e-19,
      "fourierErr": 0.0000718989223292347,
      "broad": 0.0002860009561132478,
      "sharp": 0.0009239044576786744,
      "bound": 0.215625009264046,
      "broadBands": [
        0.9997857916016789,
        0.00021336683855837488,
        8.412799436853376e-7,
        2.798177986910054e-10
      ],
      "sharpBands": [
        0.9631018937363052,
        0.03685004609901256,
        0.000048049044526978235,
        1.1120155439649097e-8
      ],
      "Qfinal": -1.2746591318349303,
      "cutFinal": -1.772201964659763
    },
    {
      "N": 128,
      "kind": "non-golden",
      "seed": 2388811721,
      "dt": 0.02,
      "base": 0.9702955720936369,
      "energy": 1.15,
      "maxE": 4.747490200962545e-8,
      "maxA": 5.613287612504791e-13,
      "maxLedger": 0.000001221215973845613,
      "maxMean": 4.2717565595928875e-16,
      "maxRatio": 0.038166578768825045,
      "parseval": 6.938893903907228e-17,
      "fourierErr": 0.00007333928173745689,
      "broad": 0.00017940952312260657,
      "sharp": 0.0007390651792412393,
      "bound": 0.21562500890154412,
      "broadBands": [
        0.9989129037202534,
        0.001086930095972872,
        1.660196714973697e-7,
        1.6410202722502494e-10
      ],
      "sharpBands": [
        0.9553637702436732,
        0.04445274347425824,
        0.0001834184894960946,
        6.779257215346069e-8
      ],
      "Qfinal": -0.9460293263443514,
      "cutFinal": -1.456583977755883
    },
    {
      "N": 128,
      "kind": "random",
      "seed": 3230887250,
      "dt": 0.02,
      "base": 0.9702955720936369,
      "energy": 1.1500000000000001,
      "maxE": 4.095478645105288e-8,
      "maxA": 7.318590178329032e-13,
      "maxLedger": 0.0000011143528405171965,
      "maxMean": 5.489315599294109e-16,
      "maxRatio": 0.05256448146698585,
      "parseval": 1.734723475976807e-17,
      "fourierErr": 0.000018724874711817984,
      "broad": 0.0001631512323463078,
      "sharp": 0.0012502458990369585,
      "bound": 0.21562500767902243,
      "broadBands": [
        0.9966017284646701,
        0.0033952357184765494,
        0.000003035700561254366,
        1.1629294237482978e-10
      ],
      "sharpBands": [
        0.9633750075298406,
        0.03651933907028905,
        0.00010561693394530057,
        3.6465924296373466e-8
      ],
      "Qfinal": 0.22896506408766015,
      "cutFinal": 0.8998286259820562
    },
    {
      "N": 128,
      "kind": "random",
      "seed": 2870766963,
      "dt": 0.02,
      "base": 0.9702955720936369,
      "energy": 1.1500000000000001,
      "maxE": 4.6675395548589904e-8,
      "maxA": 3.339550858072471e-13,
      "maxLedger": 0.0000015761061683272626,
      "maxMean": 8.089232408914349e-16,
      "maxRatio": 0.04150756404304837,
      "parseval": 3.469446951953614e-18,
      "fourierErr": 0.00000511113944949601,
      "broad": 0.00008804770409017733,
      "sharp": 0.0007578269618997315,
      "bound": 0.21562500875163665,
      "broadBands": [
        0.9933957672957398,
        0.006592551092720055,
        0.000011680497859596192,
        1.1136815745319695e-9
      ],
      "sharpBands": [
        0.9544550904933558,
        0.04527347931031343,
        0.0002713366960390324,
        9.35002910671074e-8
      ],
      "Qfinal": 0.04876981115918744,
      "cutFinal": -0.36724488217623874
    },
    {
      "N": 128,
      "kind": "power",
      "seed": 3230887250,
      "dt": 0.02,
      "base": 0.9702955720936369,
      "energy": 1.1500000000000004,
      "maxE": 4.354222715718947e-8,
      "maxA": 4.263256414560601e-13,
      "maxLedger": 0.0000011702781439193455,
      "maxMean": 7.617333413340033e-16,
      "maxRatio": 0.040198930817359015,
      "parseval": 8.673617379884035e-18,
      "fourierErr": 0.00004359376974675277,
      "broad": 0.00012578488615376423,
      "sharp": 0.0010295322349392498,
      "bound": 0.21562500816416758,
      "broadBands": [
        0.995897848009831,
        0.004101305888380727,
        8.459452174937902e-7,
        1.5657148745702835e-10
      ],
      "sharpBands": [
        0.9607717410414842,
        0.03918224071697812,
        0.00004600262655236454,
        1.5614987546056595e-8
      ],
      "Qfinal": -0.39501142432471814,
      "cutFinal": 0.13006010902696905
    },
    {
      "N": 128,
      "kind": "power",
      "seed": 2870766963,
      "dt": 0.02,
      "base": 0.9702955720936369,
      "energy": 1.15,
      "maxE": 4.7962233518106245e-8,
      "maxA": 3.410605131648481e-13,
      "maxLedger": 0.0000011043587875014804,
      "maxMean": 5.258922637640939e-16,
      "maxRatio": 0.06045673274362228,
      "parseval": 2.0816681711721685e-17,
      "fourierErr": 0.00002522635472172339,
      "broad": 0.00012954988914675944,
      "sharp": 0.0005761499222681137,
      "bound": 0.21562500899291875,
      "broadBands": [
        0.9982242333206133,
        0.0017741651624256453,
        0.0000016006468978414804,
        8.700629883499149e-10
      ],
      "sharpBands": [
        0.9671558410428496,
        0.03272350569249495,
        0.00012061288689582345,
        4.037776068219412e-8
      ],
      "Qfinal": 0.32828602636116133,
      "cutFinal": 0.17900377955343344
    }
  ],
  "coarse": [
    {
      "N": 32,
      "kind": "golden",
      "seed": 2388811721,
      "dt": 0.04,
      "base": 1.0732318968653745,
      "energy": 1.15,
      "maxE": 9.876417883525335e-8,
      "maxA": 8.526512829121202e-14,
      "maxLedger": 0.000045451323585909975,
      "maxMean": 8.396061623727746e-16,
      "maxRatio": 0.030563169962333502,
      "parseval": 2.7755575615628914e-17,
      "fourierErr": 0.00005208542451536652,
      "broad": 0.0001942578547499792,
      "sharp": 0.0016308472867571225,
      "bound": 0.8625000740731341,
      "broadBands": [
        0.9016356957850648,
        0.06475442869813004,
        0.0327667684830745,
        0.0008431070337306763
      ],
      "sharpBands": [
        0.15480217802311602,
        0.3224094855267441,
        0.4885094690967891,
        0.03427886735335026
      ],
      "Qfinal": -0.8816857568196936,
      "cutFinal": -0.8568952312973718
    },
    {
      "N": 32,
      "kind": "non-golden",
      "seed": 2388811721,
      "dt": 0.04,
      "base": 1.0732318968653745,
      "energy": 1.1500000000000001,
      "maxE": 7.806784796393629e-8,
      "maxA": 1.2967404927621828e-13,
      "maxLedger": 0.00005086232604045726,
      "maxMean": 2.8709673527416157e-16,
      "maxRatio": 0.026155588937301157,
      "parseval": 2.7755575615628914e-17,
      "fourierErr": 0.00004665329673782877,
      "broad": 0.00010970725631957253,
      "sharp": 0.0017779033741740944,
      "bound": 0.862500058550886,
      "broadBands": [
        0.801070605451375,
        0.09897523714369019,
        0.09961726209602947,
        0.00033689530890598004
      ],
      "sharpBands": [
        0.05610365892982035,
        0.19263352300999873,
        0.7361818500050128,
        0.015080968055167952
      ],
      "Qfinal": -0.5401778719075192,
      "cutFinal": -0.5260554335555009
    },
    {
      "N": 32,
      "kind": "random",
      "seed": 3230887250,
      "dt": 0.04,
      "base": 1.0732318968653745,
      "energy": 1.1500000000000001,
      "maxE": 1.0638305392163261e-7,
      "maxA": 1.616484723854228e-13,
      "maxLedger": 0.000053300086390453,
      "maxMean": 2.749536709423239e-16,
      "maxRatio": 0.02095026094995269,
      "parseval": 8.673617379884035e-19,
      "fourierErr": 0.000013590856608463628,
      "broad": 0.00008882808393887045,
      "sharp": 0.00163045426395101,
      "bound": 0.8625000797872904,
      "broadBands": [
        0.3114267508575198,
        0.3867992154591444,
        0.2978342548295283,
        0.003939778853808227
      ],
      "sharpBands": [
        0.02884521222983272,
        0.2868988219407584,
        0.668977128243553,
        0.01527883758585616
      ],
      "Qfinal": -0.10261886835777245,
      "cutFinal": -0.07147722426370168
    },
    {
      "N": 32,
      "kind": "random",
      "seed": 2870766963,
      "dt": 0.04,
      "base": 1.0732318968653745,
      "energy": 1.15,
      "maxE": 9.000307565898424e-8,
      "maxA": 7.815970093361102e-14,
      "maxLedger": 0.00003164374612416032,
      "maxMean": 7.173081573164097e-16,
      "maxRatio": 0.02700246142494579,
      "parseval": 1.734723475976807e-18,
      "fourierErr": 0.000013985618968510853,
      "broad": 0.00014610069172426494,
      "sharp": 0.0011633140007626,
      "bound": 0.8625000675023067,
      "broadBands": [
        0.6617507834485963,
        0.1320497437522185,
        0.20380834199392758,
        0.0023911308052573617
      ],
      "sharpBands": [
        0.1876357340758599,
        0.39521111148330285,
        0.4057894167672483,
        0.01136373767358906
      ],
      "Qfinal": 0.13698265219754924,
      "cutFinal": 0.08174049795198285
    },
    {
      "N": 32,
      "kind": "power",
      "seed": 3230887250,
      "dt": 0.04,
      "base": 1.0732318968653745,
      "energy": 1.15,
      "maxE": 2.7940474733867404e-7,
      "maxA": 2.2026824808563106e-13,
      "maxLedger": 0.00004078942711285838,
      "maxMean": 3.5041414214731503e-16,
      "maxRatio": 0.029284134049800008,
      "parseval": 1.3877787807814457e-17,
      "fourierErr": 0.00004040451396053116,
      "broad": 0.00014035130689509922,
      "sharp": 0.0013185570031452062,
      "bound": 0.8625002095535604,
      "broadBands": [
        0.6009924007469103,
        0.3056155367560477,
        0.09165423928423046,
        0.001737823212812304
      ],
      "sharpBands": [
        0.14083624717286963,
        0.41439446696517424,
        0.4359338203947345,
        0.008835465467220496
      ],
      "Qfinal": -0.47413527761223284,
      "cutFinal": -0.42888224872330494
    },
    {
      "N": 32,
      "kind": "power",
      "seed": 2870766963,
      "dt": 0.04,
      "base": 1.0732318968653745,
      "energy": 1.15,
      "maxE": 2.6641165007390555e-7,
      "maxA": 1.2079226507921703e-13,
      "maxLedger": 0.000029486403212264367,
      "maxMean": 2.445960101127298e-16,
      "maxRatio": 0.03922850678904569,
      "parseval": 1.734723475976807e-18,
      "fourierErr": 0.00000633471659694627,
      "broad": 0.00043473232138335836,
      "sharp": 0.001720304246417781,
      "bound": 0.8625001998087375,
      "broadBands": [
        0.9028472681854058,
        0.06639876414541258,
        0.03023384769507436,
        0.0005201199741070355
      ],
      "sharpBands": [
        0.4660083157513219,
        0.39360249214171084,
        0.13550346323036128,
        0.0048857288766064565
      ],
      "Qfinal": 0.08483696663185447,
      "cutFinal": -0.007370567862999666
    },
    {
      "N": 64,
      "kind": "golden",
      "seed": 2388811721,
      "dt": 0.04,
      "base": 1.003166493416767,
      "energy": 1.1500000000000001,
      "maxE": 3.8508015709481924e-7,
      "maxA": 2.984279490192421e-13,
      "maxLedger": 0.000017178647008730952,
      "maxMean": 2.7538735181131813e-16,
      "maxRatio": 0.051971220312093606,
      "parseval": 8.326672684688674e-17,
      "fourierErr": 0.00005740830436660795,
      "broad": 0.00018530662751559132,
      "sharp": 0.000857550128467929,
      "bound": 0.4312501444050589,
      "broadBands": [
        0.9437525283948153,
        0.05545317158563481,
        0.0007930896543703374,
        0.0000012103651806074473
      ],
      "sharpBands": [
        0.7579285373659705,
        0.21968682986707808,
        0.022337273625688908,
        0.00004735914126289849
      ],
      "Qfinal": -1.3156597475719445,
      "cutFinal": -1.1378482767415394
    },
    {
      "N": 64,
      "kind": "non-golden",
      "seed": 2388811721,
      "dt": 0.04,
      "base": 1.003166493416767,
      "energy": 1.15,
      "maxE": 4.1398889649713055e-7,
      "maxA": 1.1368683772161603e-13,
      "maxLedger": 0.000018052747954216963,
      "maxMean": 3.0617869350990645e-16,
      "maxRatio": 0.04353612871188045,
      "parseval": 6.938893903907228e-17,
      "fourierErr": 0.00005411449076172596,
      "broad": 0.00010401930835416677,
      "sharp": 0.0007618145400446069,
      "bound": 0.43125015524583615,
      "broadBands": [
        0.9612007929781624,
        0.03844206041830767,
        0.000355493141137396,
        0.0000016534623924873996
      ],
      "sharpBands": [
        0.6409123453143696,
        0.3421115101182487,
        0.016816729510053544,
        0.0001594150573283078
      ],
      "Qfinal": -0.893530943782175,
      "cutFinal": -0.7525587549699753
    },
    {
      "N": 64,
      "kind": "random",
      "seed": 3230887250,
      "dt": 0.04,
      "base": 1.003166493416767,
      "energy": 1.15,
      "maxE": 3.651927000802857e-7,
      "maxA": 2.1316282072803006e-13,
      "maxLedger": 0.000013529006997164972,
      "maxMean": 4.803015624110785e-16,
      "maxRatio": 0.04332145018162318,
      "parseval": 3.0357660829594124e-18,
      "fourierErr": 0.000021851290952003743,
      "broad": 0.00009844882420005386,
      "sharp": 0.0004746930678268054,
      "bound": 0.4312501369472625,
      "broadBands": [
        0.8690490520766291,
        0.1299034479305997,
        0.0010441441967403747,
        0.0000033557960303577167
      ],
      "sharpBands": [
        0.3226322541916135,
        0.6532810426992542,
        0.023877653470506997,
        0.00020904963862493898
      ],
      "Qfinal": 0.17469457295969448,
      "cutFinal": -0.0805284535560154
    },
    {
      "N": 64,
      "kind": "random",
      "seed": 2870766963,
      "dt": 0.04,
      "base": 1.003166493416767,
      "energy": 1.1500000000000001,
      "maxE": 4.623770963885221e-7,
      "maxA": 3.481659405224491e-13,
      "maxLedger": 0.000016008411783313692,
      "maxMean": 5.88938620094126e-16,
      "maxRatio": 0.03687252425690936,
      "parseval": 1.3010426069826053e-18,
      "fourierErr": 0.0000056427210896408956,
      "broad": 0.00011579850430523968,
      "sharp": 0.00041689673712545853,
      "bound": 0.43125017339141114,
      "broadBands": [
        0.9407619759065082,
        0.0585030863911934,
        0.000732781669786255,
        0.0000021560325121361177
      ],
      "sharpBands": [
        0.4578305424122529,
        0.5083772135800038,
        0.03337349819505346,
        0.0004187458126895041
      ],
      "Qfinal": -0.03509103880749476,
      "cutFinal": 0.1472564053333008
    },
    {
      "N": 64,
      "kind": "power",
      "seed": 3230887250,
      "dt": 0.04,
      "base": 1.003166493416767,
      "energy": 1.1500000000000001,
      "maxE": 4.964715472066672e-7,
      "maxA": 1.2434497875801753e-13,
      "maxLedger": 0.000011045691643271627,
      "maxMean": 3.898791012257874e-16,
      "maxRatio": 0.04057611217917698,
      "parseval": 6.938893903907228e-17,
      "fourierErr": 0.00003412514160101672,
      "broad": 0.0001385348049736777,
      "sharp": 0.0005866311194892834,
      "bound": 0.4312501861768302,
      "broadBands": [
        0.942333023240311,
        0.05726785319911723,
        0.0003986028658451971,
        5.206947267626887e-7
      ],
      "sharpBands": [
        0.5991987357481625,
        0.39053458911663463,
        0.010233349298967659,
        0.000033325836234386434
      ],
      "Qfinal": -0.42263377315432404,
      "cutFinal": -0.7076264050231753
    },
    {
      "N": 64,
      "kind": "power",
      "seed": 2870766963,
      "dt": 0.04,
      "base": 1.003166493416767,
      "energy": 1.1500000000000001,
      "maxE": 5.759879835309789e-7,
      "maxA": 1.7053025658242404e-13,
      "maxLedger": 0.000010911521431566928,
      "maxMean": 4.63279588303056e-16,
      "maxRatio": 0.05493571814729477,
      "parseval": 6.938893903907228e-18,
      "fourierErr": 0.00000468782228234918,
      "broad": 0.0003342603994631645,
      "sharp": 0.0010482151235005086,
      "bound": 0.4312502159954938,
      "broadBands": [
        0.9913969950708642,
        0.008433059231445661,
        0.00016984591634227637,
        9.978134900023378e-8
      ],
      "sharpBands": [
        0.8817868090020785,
        0.11200716110418257,
        0.00617539843625329,
        0.00003063145748567311
      ],
      "Qfinal": 0.025115165384387517,
      "cutFinal": 0.17874428612415622
    },
    {
      "N": 128,
      "kind": "golden",
      "seed": 2388811721,
      "dt": 0.04,
      "base": 0.9702955720936369,
      "energy": 1.15,
      "maxE": 7.9067017733081e-7,
      "maxA": 1.8474111129762605e-13,
      "maxLedger": 0.000013604764645264167,
      "maxMean": 4.787836793695988e-16,
      "maxRatio": 0.044875301472960226,
      "parseval": 9.71445146547012e-17,
      "fourierErr": 0.00007158416494451997,
      "broad": 0.00028600133898423443,
      "sharp": 0.0009239120329545226,
      "bound": 0.21562514825065823,
      "broadBands": [
        0.9997857921432028,
        0.00021336628854671296,
        8.412879509302134e-7,
        2.802987782169029e-10
      ],
      "sharpBands": [
        0.9631023604182635,
        0.036849579469251076,
        0.00004804902052620075,
        1.109195862309035e-8
      ],
      "Qfinal": -1.2746553562117802,
      "cutFinal": -1.7721960050812424
    },
    {
      "N": 128,
      "kind": "non-golden",
      "seed": 2388811721,
      "dt": 0.04,
      "base": 0.9702955720936369,
      "energy": 1.15,
      "maxE": 7.596895912342916e-7,
      "maxA": 2.7711166694643907e-13,
      "maxLedger": 0.000012550298934932425,
      "maxMean": 3.1951438023147816e-16,
      "maxRatio": 0.03816623155806184,
      "parseval": 4.85722573273506e-17,
      "fourierErr": 0.0000730242372872935,
      "broad": 0.00017940987766047422,
      "sharp": 0.0007390721763184765,
      "bound": 0.21562514244179834,
      "broadBands": [
        0.9989129181682546,
        0.0010869156539328813,
        1.660146019438573e-7,
        1.6321046059352957e-10
      ],
      "sharpBands": [
        0.9553644021454721,
        0.0444521125466313,
        0.0001834170609544564,
        6.824694181067608e-8
      ],
      "Qfinal": -0.9460262290353528,
      "cutFinal": -1.456577362972417
    },
    {
      "N": 128,
      "kind": "random",
      "seed": 3230887250,
      "dt": 0.04,
      "base": 0.9702955720936369,
      "energy": 1.1500000000000001,
      "maxE": 6.55469412969012e-7,
      "maxA": 2.7711166694643907e-13,
      "maxLedger": 0.000006892632495092421,
      "maxMean": 3.922643460052555e-16,
      "maxRatio": 0.05256375398276664,
      "parseval": 3.469446951953614e-18,
      "fourierErr": 0.00001895330584405973,
      "broad": 0.00016315116485082288,
      "sharp": 0.0012502609706160936,
      "bound": 0.21562512290051492,
      "broadBands": [
        0.996601788840903,
        0.003395175365810307,
        0.0000030356780224934146,
        1.1526501671400012e-10
      ],
      "sharpBands": [
        0.9633756017714465,
        0.03651874558306821,
        0.0001056156229666969,
        3.7022518898809324e-8
      ],
      "Qfinal": 0.22896369574855058,
      "cutFinal": 0.8998235158405833
    },
    {
      "N": 128,
      "kind": "random",
      "seed": 2870766963,
      "dt": 0.04,
      "base": 0.9702955720936369,
      "energy": 1.1500000000000001,
      "maxE": 7.469639398127725e-7,
      "maxA": 3.552713678800501e-13,
      "maxLedger": 0.00000817533882921384,
      "maxMean": 3.5648567431323386e-16,
      "maxRatio": 0.04150759812144863,
      "parseval": 1.734723475976807e-18,
      "fourierErr": 0.000006255687537626488,
      "broad": 0.00008804740597689704,
      "sharp": 0.0007578351269223377,
      "bound": 0.21562514005573868,
      "broadBands": [
        0.9933958687365309,
        0.006592449862786671,
        0.000011680284716444089,
        1.115967107053531e-9
      ],
      "sharpBands": [
        0.9544559162355039,
        0.04527265690007257,
        0.0002713334883862302,
        9.337603709753233e-8
      ],
      "Qfinal": 0.04877000897635009,
      "cutFinal": -0.36724121143519795
    },
    {
      "N": 128,
      "kind": "power",
      "seed": 3230887250,
      "dt": 0.04,
      "base": 0.9702955720936369,
      "energy": 1.1500000000000004,
      "maxE": 6.968610581914447e-7,
      "maxA": 2.7711166694643907e-13,
      "maxLedger": 0.000006364037529599242,
      "maxMean": 5.909443941132242e-16,
      "maxRatio": 0.040198848058050074,
      "parseval": 6.071532165918825e-18,
      "fourierErr": 0.00004379967699538492,
      "broad": 0.0001257844173662056,
      "sharp": 0.0010295452671655976,
      "bound": 0.2156251306614484,
      "broadBands": [
        0.9958979044609343,
        0.004101249432070044,
        8.45951780797653e-7,
        1.5521620771073004e-10
      ],
      "sharpBands": [
        0.9607724293332963,
        0.03918155222947013,
        0.000046002398108390794,
        1.6039126993049052e-8
      ],
      "Qfinal": -0.3950109229965406,
      "cutFinal": 0.13005882478796432
    },
    {
      "N": 128,
      "kind": "power",
      "seed": 2870766963,
      "dt": 0.04,
      "base": 0.9702955720936369,
      "energy": 1.15,
      "maxE": 7.675916648963721e-7,
      "maxA": 4.121147867408581e-13,
      "maxLedger": 0.000008372722639288233,
      "maxMean": 5.786658045098259e-16,
      "maxRatio": 0.06045648657853717,
      "parseval": 5.421010862427522e-19,
      "fourierErr": 0.0000252566800065911,
      "broad": 0.00012954899215602037,
      "sharp": 0.000576155340189309,
      "bound": 0.21562514392343715,
      "broadBands": [
        0.9982242581029175,
        0.001774140417419056,
        0.0000016006092130429791,
        8.704500117996053e-10
      ],
      "sharpBands": [
        0.9671563912712609,
        0.03272295683996855,
        0.00012061133973279874,
        4.054903924728281e-8
      ],
      "Qfinal": 0.32828512819393985,
      "cutFinal": 0.179004180126909
    }
  ]
}
~~~
