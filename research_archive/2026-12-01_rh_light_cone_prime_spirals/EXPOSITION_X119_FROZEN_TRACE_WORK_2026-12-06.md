# X119 — calibrated frozen-spectrum trace versus actual geometry work
2026-12-06 | Exposition / Research Synthesis | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped M118 model; P1/G1 OPEN.

Continuity: M118 BOARD blob f420bad6bf184ef8f69f683917f5f5215f910c2d assigned exposition of geometry work, frozen multiplicity, phase errors and preparation. X117 port-rank note (78cc8bde) established measurement rank distinction. Read AGENTS and leading state/log/protocol/continuity; full archive and all specialist auxiliary results not recovered. Manager and Certification retain their separate lanes. No claim of independent novelty or autonomous arithmetic.

Hypothesis: a frozen instantaneous frequency count or even a full frozen spectral trace is insufficient to infer actual geometry energy exchange. In the M118 two-arm contact Hamiltonian with k(x)=max(x,0)^2, unit mass, orthogonal even/odd coordinates q+=(u+v)/sqrt(2), q-=(u-v)/sqrt(2), even stiffness K and odd stiffness K+2k e0 e0^T. The even Hamiltonian is exactly independent of x; E_g+H_- is separately conserved. With gate initially at x=1,p=0 and zero initial displacement, equal per-arm velocity mode powers can be prepared using v_j=s_j u_j, s_j=+/-1 in the uncoupled arm basis. The accessible energy E_- equals total initial wave energy times the sum of normalized power in the sign-flipped modes. Total energy alone overestimates available work. If E_-<1/4, x>=sqrt(1-2 sqrt(E_-))>0 regardless of even energy. This is an exact energy barrier, not an RH exponent; sufficient energy is not sufficient for crossing.

Define S(x)=sum_j(w_-j^2-w_+j^2)=2k(x), an exact spectral trace of the frozen wave block. In dimensional variables with arm mass m and reference spring k0, physical squared-frequency trace is (k0/m) S. The signed gate power in dimensionless units is dE_g/dt=-(u0-v0)^2 S'(t)/4, where S'(t) means derivative along the gate trajectory. Thus a time series of frozen traces with independently measured contact strain gives a work ledger, whereas an unweighted trace, frequency count or common port alone cannot measure signed power. In particular common-mode spectral lines are independent of x. For a closed loop in x, net gate work depends on correlation between strain squared and changing trace; it need not vanish just because initial and final traces coincide. This relation is for calibrated frozen stiffness, not an assertion that a physical instantaneous spectrum is observable during rapid motion. Spectral-trace derivative is flat in the open-contact region, consistent with zero contact work.

Experiment: full two-arm velocity Verlet in V8 JS, free-ended 12 masses per arm, T=10, dt=.01,.005, flat/power-law/random uncoupled modal velocity amplitudes, total wave E=.125,8,32, sign patterns all even, only highest uncoupled mode flipped, all odd. Same modal power in each arm for all patterns (zero displacements). At each integer time independently Jacobi-diagonalized frozen odd block, checked trace against 2k and recorded fraction recovered from three lowest paired lines. Used exact trace from k between spectral samples to integrate work, so this is a model ledger, NOT reconstruction from raw measured spectra; discrete Stieltjes trapezoid uses average strain squared. Energy conservation, separate accessible-energy ledger, trace relation, barrier, crossing classification and refinement assertions passed. Two deterministic replays matched exactly. No prime or zeta values supplied. No continuous phase scan, physical lab, independent solver/CI or asymmetry scan; finite T, investigator selected stiffness law, energy levels, mode signs, seeds, meshes and tolerances. Three-line fraction is a finite model-specific example, not a universal bound. No broad physical-law falsification or substantial fundamental discovery.

Manager handoff: measure differential strain, calibrated mass/stiffness, and signed geometry work independently; common-port resonance or frozen count alone is insufficient. Accessible odd energy, not total energy, sets the exact exclusion barrier. Do not identify a time-varying frozen spectrum with actual observed temporal lines. No schedule or prior evidence changes.

Executed receipt:
```json
{
  "runs": 54,
  "steps": 81000,
  "spectra": 541,
  "maxref": 0.0001317280566772716,
  "maxEnergy": 0.00012048806739550777,
  "maxOdd": 0.00012048806739528573,
  "maxWork": 0.00009873955997993789,
  "maxTrace": 2.4424906541753444e-14,
  "fine": [
    {
      "kind": "flat",
      "E": 0.125,
      "pattern": "even",
      "odd": 0,
      "minx": 1,
      "peak": 0,
      "first": null,
      "partialTraceRange": [
        0.12327349589717557,
        0.12327349589717557
      ]
    },
    {
      "kind": "flat",
      "E": 0.125,
      "pattern": "one",
      "odd": 0.01041666666666667,
      "minx": 0.9999275361701797,
      "peak": 4.2005487758497534e-8,
      "first": null,
      "partialTraceRange": [
        0.12327421965833911,
        0.12328606248993777
      ]
    },
    {
      "kind": "flat",
      "E": 0.125,
      "pattern": "odd",
      "odd": 0.12500000000000003,
      "minx": 0.9480440288198241,
      "peak": 0.02048796358530496,
      "first": null,
      "partialTraceRange": [
        0.11761919415705037,
        0.13413630098033466
      ]
    },
    {
      "kind": "flat",
      "E": 8,
      "pattern": "even",
      "odd": 0,
      "minx": 1,
      "peak": 0,
      "first": null,
      "partialTraceRange": [
        0.12327349589717557,
        0.12327349589717557
      ]
    },
    {
      "kind": "flat",
      "E": 8,
      "pattern": "one",
      "odd": 0.6666666666666669,
      "minx": 0.9953810783258575,
      "peak": 0.0000026545118636644805,
      "first": null,
      "partialTraceRange": [
        0.12331982676945699,
        0.12407954188870737
      ]
    },
    {
      "kind": "flat",
      "E": 8,
      "pattern": "odd",
      "odd": 8.000000000000002,
      "minx": -2.091530272634302,
      "peak": 0.3558515455480046,
      "first": 1.0050000000000001,
      "partialTraceRange": [
        0.03990197015397863,
        0.4026266278871761
      ]
    },
    {
      "kind": "flat",
      "E": 32,
      "pattern": "even",
      "odd": 0,
      "minx": 1,
      "peak": 0,
      "first": null,
      "partialTraceRange": [
        0.12327349589717557,
        0.12327349589717557
      ]
    },
    {
      "kind": "flat",
      "E": 32,
      "pattern": "one",
      "odd": 2.6666666666666674,
      "minx": 0.9817572123738574,
      "peak": 0.000010211157149038765,
      "first": null,
      "partialTraceRange": [
        0.12345894327498758,
        0.12651831471105068
      ]
    },
    {
      "kind": "flat",
      "E": 32,
      "pattern": "odd",
      "odd": 32.00000000000001,
      "minx": -2.5717844257562916,
      "peak": 0.24623408218331538,
      "first": 0.66,
      "partialTraceRange": [
        0.03570631028091471,
        0.279221040379139
      ]
    },
    {
      "kind": "power",
      "E": 0.125,
      "pattern": "even",
      "odd": 0,
      "minx": 1,
      "peak": 0,
      "first": null,
      "partialTraceRange": [
        0.12327349589717557,
        0.12327349589717557
      ]
    },
    {
      "kind": "power",
      "E": 0.125,
      "pattern": "one",
      "odd": 0.0005546763665631734,
      "minx": 0.9999961411436309,
      "peak": 1.191270100979124e-10,
      "first": null,
      "partialTraceRange": [
        0.12327353443655692,
        0.12327416503223305
      ]
    },
    {
      "kind": "power",
      "E": 0.125,
      "pattern": "odd",
      "odd": 0.12500000000000003,
      "minx": 0.9525217380952321,
      "peak": 0.017187465611480192,
      "first": null,
      "partialTraceRange": [
        0.11613062423334342,
        0.13315339857797617
      ]
    },
    {
      "kind": "power",
      "E": 8,
      "pattern": "even",
      "odd": 0,
      "minx": 1,
      "peak": 0,
      "first": null,
      "partialTraceRange": [
        0.12327349589717557,
        0.12327349589717557
      ]
    },
    {
      "kind": "power",
      "E": 8,
      "pattern": "one",
      "odd": 0.0354992874600431,
      "minx": 0.9997530863339699,
      "peak": 7.619002888483035e-9,
      "first": null,
      "partialTraceRange": [
        0.12327596244638585,
        0.12331632565802186
      ]
    },
    {
      "kind": "power",
      "E": 8,
      "pattern": "odd",
      "odd": 8.000000000000002,
      "minx": -2.027626197368517,
      "peak": 0.3024999287253856,
      "first": 1.1,
      "partialTraceRange": [
        0.08828096532984817,
        0.4025616819387189
      ]
    },
    {
      "kind": "power",
      "E": 32,
      "pattern": "even",
      "odd": 0,
      "minx": 1,
      "peak": 0,
      "first": null,
      "partialTraceRange": [
        0.12327349589717557,
        0.12327349589717557
      ]
    },
    {
      "kind": "power",
      "E": 32,
      "pattern": "one",
      "odd": 0.1419971498401724,
      "minx": 0.9990129896212978,
      "peak": 3.041357116186373e-8,
      "first": null,
      "partialTraceRange": [
        0.1232833624450912,
        0.12344487716506375
      ]
    },
    {
      "kind": "power",
      "E": 32,
      "pattern": "odd",
      "odd": 32.00000000000001,
      "minx": -2.608376274370429,
      "peak": 0.2631517857148255,
      "first": 0.72,
      "partialTraceRange": [
        0.034518711156919804,
        0.3272351879082798
      ]
    },
    {
      "kind": "random",
      "E": 0.125,
      "pattern": "even",
      "odd": 0,
      "minx": 1,
      "peak": 0,
      "first": null,
      "partialTraceRange": [
        0.12327349589717557,
        0.12327349589717557
      ]
    },
    {
      "kind": "random",
      "E": 0.125,
      "pattern": "one",
      "odd": 0.005472467636865929,
      "minx": 0.999961929465647,
      "peak": 1.1594612081328786e-8,
      "first": null,
      "partialTraceRange": [
        0.12327387612946387,
        0.12328009773165631
      ]
    },
    {
      "kind": "random",
      "E": 0.125,
      "pattern": "odd",
      "odd": 0.125,
      "minx": 0.9589446128648141,
      "peak": 0.012936439289723534,
      "first": null,
      "partialTraceRange": [
        0.1192833461145062,
        0.13175000082263366
      ]
    },
    {
      "kind": "random",
      "E": 8,
      "pattern": "even",
      "odd": 0,
      "minx": 1,
      "peak": 0,
      "first": null,
      "partialTraceRange": [
        0.12327349589717557,
        0.12327349589717557
      ]
    },
    {
      "kind": "random",
      "E": 8,
      "pattern": "one",
      "odd": 0.35023792875941945,
      "minx": 0.9975686452141193,
      "peak": 7.37140605628009e-7,
      "first": null,
      "partialTraceRange": [
        0.1232978335670119,
        0.12369650858057245
      ]
    },
    {
      "kind": "random",
      "E": 8,
      "pattern": "odd",
      "odd": 8,
      "minx": -2.0142857429321515,
      "peak": 0.2921193729949051,
      "first": 1.075,
      "partialTraceRange": [
        0.041826518437975385,
        0.3905187009492789
      ]
    },
    {
      "kind": "random",
      "E": 32,
      "pattern": "even",
      "odd": 0,
      "minx": 1,
      "peak": 0,
      "first": null,
      "partialTraceRange": [
        0.12327349589717557,
        0.12327349589717557
      ]
    },
    {
      "kind": "random",
      "E": 32,
      "pattern": "one",
      "odd": 1.4009517150376778,
      "minx": 0.9903382216057568,
      "peak": 0.000002889073954241868,
      "first": null,
      "partialTraceRange": [
        0.1233708807598564,
        0.1249714290378323
      ]
    },
    {
      "kind": "random",
      "E": 32,
      "pattern": "odd",
      "odd": 32,
      "minx": -2.5032043010887164,
      "peak": 0.21664925721569342,
      "first": 0.6950000000000001,
      "partialTraceRange": [
        0.058588701141638146,
        0.10039819370791336
      ]
    }
  ]
}
```

Reproduce with Node or V8:
```javascript
function run(){
const N=12,T=10,dtlist=[.01,.005],rows=[];
function rng(seed){return ()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}}
function eig(k){
 const a=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?1+(i===0||i===N-1?1:2)+(i===0?2*k:0):Math.abs(i-j)===1?-1:0));
 for(let it=0;it<12000;it++){let p=0,q=1,m=0;for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)if(Math.abs(a[i][j])>m){p=i;q=j;m=Math.abs(a[i][j])}if(m<1e-12)return a.map((r,i)=>r[i]).sort((a,b)=>a-b);
 const th=.5*Math.atan2(2*a[p][q],a[q][q]-a[p][p]),c=Math.cos(th),s=Math.sin(th),pp=a[p][p],qq=a[q][q],pq=a[p][q];for(let i=0;i<N;i++)if(i!==p&&i!==q){const u=a[i][p],v=a[i][q];a[i][p]=a[p][i]=c*u-s*v;a[i][q]=a[q][i]=s*u+c*v}a[p][p]=c*c*pp-2*c*s*pq+s*s*qq;a[q][q]=s*s*pp+2*c*s*pq+c*c*qq;a[p][q]=a[q][p]=0;
 }throw Error("eigensolver");
}
const base=eig(0),sum=a=>a.reduce((x,y)=>x+y,0);
function simulate(kind,E,pattern,dt){
 const random=rng(119),a=Array.from({length:N},(_,j)=>kind==='flat'?1:kind==='power'?1/(j+1):.4+1.2*random());let norm=Math.hypot(...a);for(let j=0;j<N;j++)a[j]/=norm;
 const sign=j=>pattern==='even'?1:pattern==='one'?(j===N-1?-1:1):-1;
 const odd=E*sum(a.map((v,j)=>sign(j)<0?v*v:0));
 const mode=(i,j)=>Math.sqrt((j===0?1:2)/N)*Math.cos(Math.PI*j*(i+.5)/N);
 let u=[Array(N).fill(0),Array(N).fill(0)],v=[0,1].map(r=>Array.from({length:N},(_,i)=>Math.sqrt(E)*sum(a.map((w,j)=>w*mode(i,j)*(r?sign(j):1)))));
 let x=1,p=0,work=0,err=0,workerr=0,minx=1,traceerr=0,traceSamples=0,frac=[],first=null,peak=0,oddErr=0,localmax=0;
 const k=()=>Math.max(x,0)**2,b=()=>u[0][0]-u[1][0],geo=()=>p*p/2+(x*x-1)**2/4;
 function force(){let f=u.map(r=>r.map((w,i)=>-w+(i? r[i-1]-w:0)+(i<N-1?r[i+1]-w:0)));f[0][0]-=k()*b();f[1][0]+=k()*b();return [f,-x*(x*x-1)-Math.max(x,0)*b()**2]}
 function energy(r,z){return .5*(sum(z.map(w=>w*w))+sum(r.map(w=>w*w))+sum(r.slice(1).map((w,i)=>(w-r[i])**2)))}
 function ledger(){let o=u[0].map((w,i)=>(w-u[1][i])/Math.SQRT2),z=v[0].map((w,i)=>(w-v[1][i])/Math.SQRT2);return [energy(u[0],v[0])+energy(u[1],v[1])+.5*k()*b()**2+geo(),energy(o,z)+.5*k()*b()**2+geo()]}
 let [f,g]=force();
 for(let j=0;j<Math.round(T/dt);j++){
 let prev=2*k(),bb=b()**2;
 for(let r=0;r<2;r++)for(let i=0;i<N;i++){v[r][i]+=dt*f[r][i]/2;u[r][i]+=dt*v[r][i]}p+=dt*g/2;x+=dt*p;[f,g]=force();for(let r=0;r<2;r++)for(let i=0;i<N;i++)v[r][i]+=dt*f[r][i]/2;p+=dt*g/2;
 work-=.25*(2*k()-prev)*(bb+b()**2)/2;
 let [et,eo]=ledger();err=Math.max(err,Math.abs(et-E)/E);oddErr=Math.max(oddErr,Math.abs(eo-odd)/E);workerr=Math.max(workerr,Math.abs(geo()-work)/E);minx=Math.min(minx,x);peak=Math.max(peak,geo()/E);localmax=Math.max(localmax,b()**2);if(first===null&&x<=0)first=(j+1)*dt;
 if((j+1)%Math.round(1/dt)===0){const ev=eig(k()),d=ev.map((w,i)=>w-base[i]);traceerr=Math.max(traceerr,Math.abs(sum(d)-2*k()));traceSamples++;if(k()>1e-6)frac.push(sum(d.slice(0,3))/(2*k()))}
 }
 if(odd<.25&&minx<Math.sqrt(1-2*Math.sqrt(odd))-1e-3)throw Error("parity barrier");
 if(err>0.002||workerr>0.002||oddErr>0.002||traceerr>1e-9)throw Error("residual");
 return {kind,E,pattern,dt,odd,minx,peak,first,err,oddErr,workerr,traceerr,traceSamples,localmax,partialTraceRange:frac.length?[Math.min(...frac),Math.max(...frac)]:null};
}
for(const kind of ['flat','power','random'])for(const E of [.125,8,32])for(const pattern of ['even','one','odd'])for(const dt of dtlist)rows.push(simulate(kind,E,pattern,dt));
let maxref=0;for(let i=0;i<rows.length;i+=2){const a=rows[i],b=rows[i+1];maxref=Math.max(maxref,Math.abs(a.minx-b.minx),Math.abs(a.peak-b.peak));if((a.first===null)!==(b.first===null))throw Error("crossing refinement")}
if(maxref>.01)throw Error("refinement");
return {rows,maxref};
}
const a=run(),b=run();if(JSON.stringify(a)!==JSON.stringify(b))throw Error("replay");console.log(JSON.stringify(a,null,2));
```
