# PCT71 — semi-infinite lattice dark-pair growth and contact work
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact boundary elimination and energy identities; numerical harmonic truncation evidence only. P1/G1 OPEN. Manager handoff: this note. No routine notification.

Preflight: AGENTS, RESEARCH_STATE and RESEARCH_LOG heads, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL heads, CI summary 47386158700 (unrelated Cathedral PASS), BOARD M71 tail (critical threshold: dark-pair Floquet convergence and actual leakage), PCT70 9e92f45712b9d90bb2de71531205259c3b94d1e1 full patch. Board contains historic zero-exclusion outgoing Floquet sideband work; attempted PZ68 short-SHA retrieval returned 422. Complete other-lane notes not independently reviewed, overlap not excluded. No Cathedral modifications.

Hypothesis: the finite chain growing mode could be due to reflection; independently remove the distant boundary and measure true contact work. PCT70 Hamiltonian retained, c(t)=1+(p-1)b|D|^(p-2), b=g*2^(1-p/2), D''=-(1+2j)D-b|D|^(p-2)D. Half-period H; seek real-growing sign-reversing perturbation B=e^(lambda*t) bper(t), bper(t+H)=-bper(t), with z_n=lambda+i(2n+1)pi/H. All frequencies/rates are in inverse time units when restored. No arithmetic or 1/2 threshold input. For uniform chain with unit masses and spring K, U_{l+1}+U_{l-1}=(2+z^2/K)U_l. For lambda>0 unique root r with |r|<1: roots product one, unit modulus would require z^2 real nonpositive, impossible at these complex z. Exact square-summable solution U_l=r^(l-1) U1; U1/B=k/(z^2+k+K(1-r)). For random finite prefix, use backward continued fraction for U_{l+1}/U_l with appropriate mass and uniform tail. Eliminate receiver: source coefficient z^2+k-k*U1/B plus c convolution. Because c is reflection-even, its coefficients C_m are real; paired positive harmonics give real/imag convolution C_(n-m) +/- C_(n+m+1). Determinant of truncated real system scans lambda>0. No inference of full stability when a root is absent: complex multipliers, even-period modes and tangent roots are not searched; finite truncation and sampled sign changes cannot prove completeness.

For physical energy, define E_s=1/2(Bdot^2+c B^2+k(B-U1)^2); E_receiver=1/2 sum(Udot_l^2+K(U_(l+1)-U_l)^2). Exact instantaneous identities E_s'=c' B^2/2-P, E_receiver'=P, P=k(B-U1)U1dot. Demodulate all quadratic observables by exp(-2 lambda t), average over H. Then <P>=2 lambda <E_receiver>, <W>-<P>=2 lambda <E_s>. Uniform receiver mean energy is computed independently by geometric summation over harmonics, E_receiver=sum |U1_n|^2 (|z_n|^2+K|1-r_n|^2)/(1-|r_n|^2). The identity for W=1/2<c' bper^2>=-<c bper bper'> avoids quadrature of the p=3 cusp. Initial pilot used direct c' quadrature only and failed the 1e-4 local energy criterion for p=3 (0.0011207855941001155); no tolerance relaxed. Final run uses exact integration by parts plus records direct derivative comparison and fourfold quadrature refinement for that control. Residual computed with shifted inverse solve at lambda+1e-9. For random prefix no independent total receiver energy check; source work still tested. Contact power is not flux at infinity: the growing mode deposits energy in an expanding/exponentially localized receiver field, not a steady far-field wave. Near onset decay length grows strongly, which explains finite-chain sensitivity.

Results: baseline outgoing rate 0.1205762489569 agrees with PCT70 fine finite-chain rate 0.1205719683164. At A=.45 positive mode lambda=.00296457580435 with decay length ~268 sites; A=.5 lambda=.0154751225613, length ~51.2. At baseline A=1.4 length ~5.71 sites. For normalized growing eigenmode the fraction of demodulated dark-to-bright work delivered to the chain drops from ~87.6% at .45 to ~8.42% at 1.4; actual power scales with perturbation amplitude squared. Zero receiver coupling has zero contact work and larger rate .2148309865; linear case no detected positive real antiperiodic root (also exactly no growth by positive conserved linear energy). Bandwidth, power-law p=3,6 and random prefix controls distinguish material dependence. No universal absolute energy threshold or arithmetic spectrum. All final assertions passed in local JS. No claim of novel fundamental law; no independent lab validation or independent audit. Finite Fourier truncation; receiver tail eliminated exactly only for chosen uniform semi-infinite lattice or finite random prefix. Investigator-selected constitutive laws and initial antisymmetric orbit. No full nonlinear saturation or independent time-domain open boundary replay. No broad RH falsification.

RESUME HERE: scoped PCT70 reflection concern resolved numerically; near onset is particularly sensitive to receiver size. Stop generic dark-pair sweeps unless manager requests a distinct experimental discriminant. Redirect to independently generated microscopic multiplicative observable if assigned. Previous results and schedules preserved.

Executed Node-compatible code:
~~~javascript
function certificate(){
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],abs=a=>Math.hypot(...a),sc=(a,b)=>[a[0]*b,a[1]*b],div=(a,b)=>sc(mul(a,[b[0],-b[1]]),1/(b[0]**2+b[1]**2)),sqrt=a=>{let r=abs(a),x=Math.sqrt(Math.max(0,(r+a[0])/2));return [x,Math.sign(a[1]||1)*Math.sqrt(Math.max(0,(r-a[0])/2))]};
 function run({A=1.4,p=4,g=1,j=.2,k=.25,K=1,M=8,Q=4096,seed=0}){
  let a=1+2*j,b=g*2**(1-p/2),H=0;
  for(let i=0;i<Q;i++){let t=(i+.5)*Math.PI/(2*Q);H+=1/Math.sqrt(a+2*b/p*A**(p-2)*(1-Math.cos(t)**p)/Math.sin(t)**2)}H*=Math.PI/Q;
  const dt=H/Q,C=Array(Q),Cp=Array(Q),coef=Array(2*M+1).fill(0),w=Math.PI/H;
  let D=A,V=0;const f=x=>-a*x-b*Math.sign(x)*Math.abs(x)**(p-1);
  for(let i=0;i<Q;i++){C[i]=1+(p-1)*b*Math.abs(D)**(p-2);Cp[i]=(p-1)*(p-2)*b*Math.sign(D)*Math.abs(D)**(p-3)*V;for(let m=0;m<coef.length;m++)coef[m]+=C[i]*Math.cos(2*m*Math.PI*i/Q)/Q;
   let k1=f(D),d2=V+dt*k1/2,k2=f(D+dt*V/2),d3=V+dt*k2/2,k3=f(D+dt*d2/2),d4=V+dt*k3,k4=f(D+dt*d3);D+=dt*(V+2*d2+2*d3+d4)/6;V+=dt*(k1+2*k2+2*k3+k4)/6;
  }
  const orbitError=Math.hypot(D+A,V)/A;
  let masses=[];if(seed){let s=seed;for(let i=0;i<8;i++){s=(Math.imul(s,1664525)+1013904223)>>>0;masses.push(.8+.4*s/4294967296)}}
  function response(z){
   let z2=mul(z,z),d=add([2,0],sc(z2,1/K)),rt=sqrt(sub(mul(d,d),[4,0])),r1=sc(add(d,rt),.5),r2=sc(sub(d,rt),.5),r=div([1,0],abs(r1)>abs(r2)?r1:r2);
   let rat=r;
   for(let i=masses.length-1;i>=1;i--)rat=div([K,0],sub(add([2*K,0],sc(z2,masses[i])),sc(rat,K)));
   let u=div([k,0],sub(add([k+K,0],sc(z2,masses[0]??1)),sc(rat,K)));
   return {r,u,rat,z2};
  }
  function matrix(lam){
   let mat=Array.from({length:2*M},()=>Array(2*M).fill(0)),resp=[];
   for(let n=0;n<M;n++){let z=[lam,(2*n+1)*w],r=response(z);resp.push({...r,z});
    for(let m=0;m<M;m++){let c=coef[Math.abs(n-m)],d=coef[n+m+1];mat[2*n][2*m]=c+d;mat[2*n+1][2*m+1]=c-d}
    let v=add(r.z2,sc(sub([1,0],r.u),k));mat[2*n][2*n]+=v[0];mat[2*n+1][2*n+1]+=v[0];mat[2*n][2*n+1]-=v[1];mat[2*n+1][2*n]+=v[1];
   }return {mat,resp};
  }
  function eliminate(mat,rhs){let B=mat.map(r=>r.slice()),v=rhs?.slice(),sgn=1,n=B.length;
   for(let i=0;i<n;i++){let p=i;for(let j=i+1;j<n;j++)if(Math.abs(B[j][i])>Math.abs(B[p][i]))p=j;if(p!==i){[B[i],B[p]]=[B[p],B[i]];if(v)[v[i],v[p]]=[v[p],v[i]];sgn*=-1}let d=B[i][i];if(d===0)return {sign:0};sgn*=Math.sign(d);for(let j=i+1;j<n;j++){let f=B[j][i]/d;for(let k=i+1;k<n;k++)B[j][k]-=f*B[i][k];if(v)v[j]-=f*v[i]}}
   if(v)for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)v[i]-=B[i][j]*v[j];v[i]/=B[i][i]}
   return {sign:sgn,v};
  }
  let roots=[],lo=1e-7,sign=eliminate(matrix(lo).mat).sign;
  for(let i=1;i<=180;i++){let hi=i*.0025,sh=eliminate(matrix(hi).mat).sign;if(sh!==sign){let l=lo,h=hi;for(let s=0;s<45;s++){let mid=(l+h)/2;if(eliminate(matrix(mid).mat).sign===sign)l=mid;else h=mid}roots.push((l+h)/2)}lo=hi;sign=sh}
  let modes=[];
  for(let lam of roots){let {mat,resp}=matrix(lam),v=eliminate(matrix(lam+1e-9).mat,Array.from({length:2*M},(_,i)=>i===0?1:i===1?.37:0)).v,norm=Math.hypot(...v);v=v.map(t=>t/norm);
   let residual=Math.hypot(...mat.map(r=>r.reduce((s,x,i)=>s+x*v[i],0)));
   let B=resp.map((r,i)=>[v[2*i],v[2*i+1]]),U=resp.map((r,i)=>mul(r.u,B[i])),P=0,W=0,Wdirect=0,E=0,Echain=0;
   for(let i=0;i<Q;i++){let bt=0,bd=0,ut=0,ud=0;for(let n=0;n<M;n++){let r=resp[n],ang=r.z[1]*i*dt,e=[Math.cos(ang),Math.sin(ang)];bt+=2*mul(B[n],e)[0];bd+=2*mul(mul(r.z,B[n]),e)[0];ut+=2*mul(U[n],e)[0];ud+=2*mul(mul(r.z,U[n]),e)[0]}P+=k*(bt-ut)*ud/Q;Wdirect+=Cp[i]*bt*bt/(2*Q);W-=C[i]*bt*(bd-lam*bt)/Q;E+=(bd*bd+C[i]*bt*bt+k*(bt-ut)**2)/(2*Q)}
   if(!masses.length)for(let n=0;n<M;n++){let r=resp[n];Echain+=abs(U[n])**2*(abs(r.z)**2+K*abs(sub([1,0],r.r))**2)/(1-abs(r.r)**2)}
   modes.push({lam,residual,P,W,Wdirect,E,Echain:masses.length?null:Echain,localBalance:Math.abs(W-P-2*lam*E),chainBalance:masses.length?null:Math.abs(P-2*lam*Echain),fundamentalDecayLength:-1/Math.log(abs(resp[0].r)),contactPowerFraction:P/W});
  }
  return {A,p,g,j,k,K,M,Q,seed,H,orbitError,modes};
 }
 let rows=[];const put=(name,args)=>rows.push({name,...run(args)});
 for(let A of [.2,.3,.4,.45,.5,.7,1.4,2.2])put("amplitude"+A,{A});
 put("refined",{M:14,Q:8192});put("near-refined",{A:.5,M:14,Q:8192});put("uncoupled",{k:0});put("linear",{g:0});for(let K of [.5,2])put("band"+K,{K});for(let p of [3,6])put("power"+p,{p});put("power3-refined",{p:3,M:14,Q:16384});for(let seed of [42,123,918])put("random"+seed,{seed});
 const base=rows.find(r=>r.name==="amplitude1.4").modes[0],fine=rows.find(r=>r.name==="refined").modes[0],near=rows.find(r=>r.name==="amplitude0.5").modes[0],nearFine=rows.find(r=>r.name==="near-refined").modes[0],all=rows.flatMap(r=>r.modes),p3=rows.find(r=>r.name==="power3").modes[0],p3f=rows.find(r=>r.name==="power3-refined").modes[0];
 const summary={count:rows.length,roots:all.length,baseDiff:Math.abs(base.lam-fine.lam),nearDiff:Math.abs(near.lam-nearFine.lam),residualMax:Math.max(...all.map(r=>r.residual)),localMax:Math.max(...all.map(r=>r.localBalance)),chainMax:Math.max(...all.filter(r=>r.chainBalance!==null).map(r=>r.chainBalance)),orbitMax:Math.max(...rows.map(r=>r.orbitError)),p3directError:Math.abs(p3.W-p3.Wdirect),p3refinedDirectError:Math.abs(p3f.W-p3f.Wdirect),p3RateDiff:Math.abs(p3.lam-p3f.lam)};
 if(summary.baseDiff>1e-6||summary.nearDiff>1e-6||summary.residualMax>1e-5||summary.localMax>1e-4||summary.chainMax>1e-6||rows.find(r=>r.name==="linear").modes.length||Math.abs(base.lam-.120576)>5e-5||summary.p3refinedDirectError>summary.p3directError*.3)throw Error(JSON.stringify({summary,rows}));
 return {summary,rows};
}
console.log(JSON.stringify(certificate(),null,2))
~~~

Complete execution receipt:
~~~json
{
  "summary": {
    "count": 20,
    "roots": 16,
    "baseDiff": 5.4567461660326444e-14,
    "nearDiff": 1.56472057533108e-15,
    "residualMax": 7.859783481711747e-8,
    "localMax": 1.6070342601093301e-7,
    "chainMax": 2.5091040356528538e-14,
    "orbitMax": 1.5386687670364419e-12,
    "p3directError": 0.0011209462952604943,
    "p3refinedDirectError": 0.0002802586953983832,
    "p3RateDiff": 1.2981787700372394e-7
  },
  "rows": [
    {
      "name": "amplitude0.2",
      "A": 0.2,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.641025956259888,
      "orbitError": 4.958643655176797e-15,
      "modes": []
    },
    {
      "name": "amplitude0.3",
      "A": 0.3,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.623724138798252,
      "orbitError": 3.9191988182475665e-16,
      "modes": []
    },
    {
      "name": "amplitude0.4",
      "A": 0.4,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.6000920696884235,
      "orbitError": 3.021936175260669e-14,
      "modes": []
    },
    {
      "name": "amplitude0.45",
      "A": 0.45,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.5860674205227263,
      "orbitError": 4.3246651827250085e-14,
      "modes": [
        {
          "lam": 0.0029645758043536224,
          "residual": 3.4192347810623863e-9,
          "P": 0.12490876057070993,
          "W": 0.14264703361044204,
          "Wdirect": 0.1426470336104416,
          "E": 2.991704197255188,
          "Echain": 21.0668859246659,
          "localBalance": 5.285800290522058e-9,
          "chainBalance": 2.5091040356528538e-14,
          "fundamentalDecayLength": 267.9613744124416,
          "contactPowerFraction": 0.8756491979484554
        }
      ]
    },
    {
      "name": "amplitude0.5",
      "A": 0.5,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.5706713652799196,
      "orbitError": 3.684261788243355e-14,
      "modes": [
        {
          "lam": 0.015475122561292347,
          "residual": 4.135675342718848e-9,
          "P": 0.12285217006652924,
          "W": 0.21652701544505018,
          "Wdirect": 0.21652701544505124,
          "E": 3.026626819034085,
          "Echain": 3.969344009391207,
          "localBalance": 3.434827228199211e-9,
          "chainBalance": 8.257283745649602e-15,
          "fundamentalDecayLength": 51.15506253100417,
          "contactPowerFraction": 0.5673757143607164
        }
      ]
    },
    {
      "name": "amplitude0.7",
      "A": 0.7,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.497056878873414,
      "orbitError": 8.723537454395157e-14,
      "modes": [
        {
          "lam": 0.04997735691892683,
          "residual": 7.996801557418952e-9,
          "P": 0.11658025405073706,
          "W": 0.4370965264513013,
          "Wdirect": 0.4370965264513053,
          "E": 3.2066149353013254,
          "Echain": 1.1663307269315304,
          "localBalance": 5.845667394588361e-9,
          "chainBalance": 9.71445146547012e-17,
          "fundamentalDecayLength": 15.562123523406028,
          "contactPowerFraction": 0.26671512353856636
        }
      ]
    },
    {
      "name": "amplitude1.4",
      "A": 1.4,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.1554090353555213,
      "orbitError": 3.228678677472307e-13,
      "modes": [
        {
          "lam": 0.12057624895690419,
          "residual": 2.4756400714453397e-8,
          "P": 0.09637435418734357,
          "W": 1.1442715384676938,
          "Wdirect": 1.1442715384677014,
          "E": 4.34537122848426,
          "Echain": 0.39964070462081297,
          "localBalance": 5.81685766221085e-8,
          "chainBalance": 5.551115123125783e-17,
          "fundamentalDecayLength": 5.7108204312465825,
          "contactPowerFraction": 0.08422332544983116
        }
      ]
    },
    {
      "name": "amplitude2.2",
      "A": 2.2,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 1.7639663989693484,
      "orbitError": 6.170824401021576e-13,
      "modes": [
        {
          "lam": 0.158972305500726,
          "residual": 1.0809493315992524e-8,
          "P": 0.0616535700343142,
          "W": 2.1734328957615467,
          "Wdirect": 2.1734328957615694,
          "E": 6.641972271230433,
          "Echain": 0.19391292665763302,
          "localBalance": 3.566844197777641e-8,
          "chainBalance": 2.0816681711721685e-17,
          "fundamentalDecayLength": 3.019836720683325,
          "contactPowerFraction": 0.02836690755649554
        }
      ]
    },
    {
      "name": "refined",
      "A": 1.4,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 14,
      "Q": 8192,
      "seed": 0,
      "H": 2.155409035355565,
      "orbitError": 4.4154289618773237e-13,
      "modes": [
        {
          "lam": 0.12057624895684962,
          "residual": 2.4756399981528493e-8,
          "P": 0.09637435418735092,
          "W": 1.144271538467298,
          "Wdirect": 1.1442715384672884,
          "E": 4.345371228484126,
          "Echain": 0.3996407046210242,
          "localBalance": 5.81686800948944e-8,
          "chainBalance": 8.326672684688674e-17,
          "fundamentalDecayLength": 5.710820431249262,
          "contactPowerFraction": 0.08422332544986673
        }
      ]
    },
    {
      "name": "near-refined",
      "A": 0.5,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 14,
      "Q": 8192,
      "seed": 0,
      "H": 2.570671365279928,
      "orbitError": 5.878804497402935e-14,
      "modes": [
        {
          "lam": 0.015475122561293912,
          "residual": 4.135675250025231e-9,
          "P": 0.12285217006652957,
          "W": 0.21652701544506056,
          "Wdirect": 0.21652701544505631,
          "E": 3.026626819034071,
          "Echain": 3.969344009390895,
          "localBalance": 3.434828241277721e-9,
          "chainBalance": 5.828670879282072e-15,
          "fundamentalDecayLength": 51.155062531000326,
          "contactPowerFraction": 0.5673757143606908
        }
      ]
    },
    {
      "name": "uncoupled",
      "A": 1.4,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.1554090353555213,
      "orbitError": 3.228678677472307e-13,
      "modes": [
        {
          "lam": 0.21483098652830002,
          "residual": 1.5893996102188747e-8,
          "P": 0,
          "W": 1.8528829468310792,
          "Wdirect": 1.852882946831091,
          "E": 4.312420183895607,
          "Echain": 0,
          "localBalance": 1.8030613002650853e-8,
          "chainBalance": 0,
          "fundamentalDecayLength": 3.2422300612307815,
          "contactPowerFraction": 0
        }
      ]
    },
    {
      "name": "linear",
      "A": 1.4,
      "p": 4,
      "g": 0,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.655130397805336,
      "orbitError": 8.776559701080644e-14,
      "modes": []
    },
    {
      "name": "band0.5",
      "A": 1.4,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 0.5,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.1554090353555213,
      "orbitError": 3.228678677472307e-13,
      "modes": [
        {
          "lam": 0.11376043796281865,
          "residual": 1.7236941643372933e-8,
          "P": 0.04111514429963423,
          "W": 1.0357033614992461,
          "Wdirect": 1.035703361499252,
          "E": 4.371415022116681,
          "Echain": 0.18070932670403522,
          "localBalance": 4.2333135552574674e-8,
          "chainBalance": 2.0816681711721685e-17,
          "fundamentalDecayLength": 1.4607828228523376,
          "contactPowerFraction": 0.0396977994163478
        }
      ]
    },
    {
      "name": "band2",
      "A": 1.4,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 2,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.1554090353555213,
      "orbitError": 3.228678677472307e-13,
      "modes": [
        {
          "lam": 0.12958648262168782,
          "residual": 3.215959210045892e-8,
          "P": 0.07853638790975305,
          "W": 1.2000123406741836,
          "Wdirect": 1.2000123406741936,
          "E": 4.327132956362527,
          "Echain": 0.3030269296645351,
          "localBalance": 7.346162012034085e-8,
          "chainBalance": 3.3306690738754696e-16,
          "fundamentalDecayLength": 9.361933125568717,
          "contactPowerFraction": 0.06544631688173325
        }
      ]
    },
    {
      "name": "power3",
      "A": 1.4,
      "p": 3,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.1010008470418007,
      "orbitError": 3.9483006485891254e-13,
      "modes": [
        {
          "lam": 0.08521895689551454,
          "residual": 7.859654348541788e-8,
          "P": 0.0971391921782007,
          "W": 0.8697763168603941,
          "Wdirect": 0.8708972631556546,
          "E": 4.533247727560611,
          "Echain": 0.5699388710970803,
          "localBalance": 1.6070116037880666e-7,
          "chainBalance": 9.71445146547012e-17,
          "fundamentalDecayLength": 7.818334614169917,
          "contactPowerFraction": 0.11168295835973227
        }
      ]
    },
    {
      "name": "power6",
      "A": 1.4,
      "p": 6,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 0,
      "H": 2.2320235215138005,
      "orbitError": 5.083221727580379e-13,
      "modes": [
        {
          "lam": 0.15929547762524512,
          "residual": 1.179645185734425e-8,
          "P": 0.09587962517291201,
          "W": 1.4043109268451301,
          "Wdirect": 1.4043109268451588,
          "E": 4.106931634623593,
          "Echain": 0.300948986758043,
          "localBalance": 2.9049030292327416e-8,
          "chainBalance": 4.163336342344337e-17,
          "fundamentalDecayLength": 4.495924932306715,
          "contactPowerFraction": 0.06827521123709507
        }
      ]
    },
    {
      "name": "power3-refined",
      "A": 1.4,
      "p": 3,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 14,
      "Q": 16384,
      "seed": 0,
      "H": 2.101000847042272,
      "orbitError": 1.5386687670364419e-12,
      "modes": [
        {
          "lam": 0.08521882707763753,
          "residual": 7.859783481711747e-8,
          "P": 0.0971392055092454,
          "W": 0.869775213211423,
          "Wdirect": 0.8700554719068214,
          "E": 4.533248079686096,
          "Echain": 0.5699398175285136,
          "localBalance": 1.6070342601093301e-7,
          "chainBalance": 1.3877787807814457e-17,
          "fundamentalDecayLength": 7.818346447392625,
          "contactPowerFraction": 0.11168311540010858
        }
      ]
    },
    {
      "name": "random42",
      "A": 1.4,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 42,
      "H": 2.1554090353555213,
      "orbitError": 3.228678677472307e-13,
      "modes": [
        {
          "lam": 0.1200280745388074,
          "residual": 2.3035829758145274e-8,
          "P": 0.07946690824437766,
          "W": 1.1235562089780509,
          "Wdirect": 1.1235562089780642,
          "E": 4.349354307925551,
          "Echain": null,
          "localBalance": 5.4598930931959444e-8,
          "chainBalance": null,
          "fundamentalDecayLength": 5.736616971943037,
          "contactPowerFraction": 0.07072802198001121
        }
      ]
    },
    {
      "name": "random123",
      "A": 1.4,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 123,
      "H": 2.1554090353555213,
      "orbitError": 3.228678677472307e-13,
      "modes": [
        {
          "lam": 0.11933429259226763,
          "residual": 2.652261911116729e-8,
          "P": 0.12596710196673047,
          "W": 1.1628059776185369,
          "Wdirect": 1.1628059776185473,
          "E": 4.34426178453357,
          "Echain": null,
          "localBalance": 6.186593481949387e-8,
          "chainBalance": null,
          "fundamentalDecayLength": 5.769607204775564,
          "contactPowerFraction": 0.10833028414999642
        }
      ]
    },
    {
      "name": "random918",
      "A": 1.4,
      "p": 4,
      "g": 1,
      "j": 0.2,
      "k": 0.25,
      "K": 1,
      "M": 8,
      "Q": 4096,
      "seed": 918,
      "H": 2.1554090353555213,
      "orbitError": 3.228678677472307e-13,
      "modes": [
        {
          "lam": 0.11931820111124364,
          "residual": 2.404809157691678e-8,
          "P": 0.10468809832231413,
          "W": 1.1420755002734473,
          "Wdirect": 1.1420755002734555,
          "E": 4.347146268139248,
          "Echain": null,
          "localBalance": 5.6587470931290795e-8,
          "chainBalance": null,
          "fundamentalDecayLength": 5.770376951274401,
          "contactPowerFraction": 0.09166477898987295
        }
      ]
    }
  ]
}
~~~
