# P-I72 — actual local energy excess versus signed momentum impulse (2026-12-04)

Pending independent audit. Source I71 INTEGRATION_I71_SPATIAL_IMPULSE.md blob 628da80e17cae5fcb8544f55621e7ac001fe4890, manager BOARD ad7652bf3f641b543e0da072761234e747d7d813 accepts its exact canonical identities only. AGENTS a45bff80 read; M71, PA71 and C78 accepted scoped results fetched for separate manuscript integration. Historical records and all peer certificates not exhaustively retrieved. P1/G1 OPEN. No prime, zeta or RH input.

Continue I71 native compact rotor chain with open ends, H=sum p_i^2/2+sum over consecutive triples V_j, u=theta_(j+1)-theta_j, v=theta_(j+2)-theta_(j+1). Native V=3-2cos u-2cos v+cos(u+v). Controls golden detuning, noncompact sextic and fixed independently randomized positive triplet weights normalized to mean one. Units J2 for energy, sqrt(I/J2) for time, angular momentum sqrt(I J2), dimensionless temperature t=k_B T/J2. Partition each triple potential equally between its three sites. Write g_(a,j)=partial V_a/partial theta_j. Local energy e_j=p_j^2/2+sum_(a contains j) V_a/3. Direct Hamilton differentiation: dot e_j=-sum_(a contains j) sum_(k in a) (p_j g_(a,j)-p_k g_(a,k))/3. The antisymmetric bond current J_(j->k) is the corresponding sum. Exact integrated outward flux for any region A equals E_A(0)-E_A(s); different local partition conventions change local energy and corresponding flux consistently. Physical current units J2 sqrt(J2/I).

Define paired finite kick observable D_j(s;h) = E[(e_j(s;p+h e_c)+e_j(s;p-h e_c))/2-e_j(s;p)]/(h^2/2). Exact total sum one for every individual preparation, not merely equilibrium; energy injection is h^2/2 after averaging paired opposite kicks, which cancel the odd p_c h work. For any region containing c, sum D_j + normalized paired integrated outward current =1. Exact equilibrium Gaussian change of variables yields D_j=2/h^2 E[e_j(s)(exp(-h^2/(2t)) cosh(h p_c/t)-1)]. In the h->0 limit D_j=E[e_j(s)(p_c^2/t^2-1/t)], assuming integrability (compact potentials bounded, energy conservation; sextic nonnegative polynomial potential confining in open bond variables). This is energy susceptibility, distinct from signed momentum covariance I71; neither signed local excess nor squared coherent momentum is a probability or a speed. No assertion that every D_j is nonnegative. Operational prediction: paired calibrated opposite angular impulses on repeated same preparation, measure local calorimetric energy and force-velocity current on boundary, compare exact work budget and signed velocity response. Opposite kicks require matched preparation or ensemble averaging. No laboratory feasibility or fundamental arithmetic relation established.

Executed JS in tool sandbox: 128 rotors, t=.01, h=.2 (two thermal momentum standard deviations, finite amplitude, no h->0 claim), 24 Gibbs preparations per material using 181-point truncated midpoint conditional sampler with triplet-specific weights, Gaussian p. Fixed random material realization (not averaged over disorder); same initial condition for paired and unperturbed runs and both timesteps, independent preparations across materials. Velocity Verlet dt=.05,.025; trapezoidal outward current evaluated at full steps across central region |j-c|<=16. Times 0,4,12,24. Report signed excess, flux, coherent signed momentum and squared coherent momentum fraction, standard error of paired excess across 24 samples (not confidence interval), signed near-edge excess (not boundary reflection guarantee). Cold geometry not substituted for nonlinear trajectories. Numeric tolerances are not rigorous bounds. No grid/cutoff, amplitude or time-window sweep, no CI or laboratory validation. Selected constitutive models and finite time/cut investigator choices. Not a fundamental physical discovery. Manager audit requested; do not promote without independent review.

Executed receipt:
```json
{
  "seed": 721204,
  "N": 128,
  "t": 0.01,
  "h": 0.2,
  "ns": 24,
  "runs": 576,
  "max": {
    "energy": 0.0015387573781118322,
    "momentum": 1.0880185641326534e-14,
    "flux": 0.001221726082899324,
    "pairedSum": 0.0030227824914581536,
    "pairedFlux": 0.003744510146245439,
    "refinement": 0.0017191256263386911
  },
  "rows": [
    {
      "kind": "critical",
      "weightMin": 1,
      "weightMax": 1,
      "out": [
        {
          "time": 0,
          "innerExcess": 1.0000000000000004,
          "integratedOutwardFlux": 0,
          "totalExcess": 1,
          "momentumInner": 0.9999999999999996,
          "momentumSquaredInner": 1,
          "edgeEnergy": 0,
          "standardError": 4.960793989405702e-16,
          "refinement": 0
        },
        {
          "time": 4,
          "innerExcess": 1.0003526952054151,
          "integratedOutwardFlux": 2.5907876416469957e-8,
          "totalExcess": 1.0003527211255006,
          "momentumInner": 0.9999699097134181,
          "momentumSquaredInner": 0.9999999991873627,
          "edgeEnergy": 0,
          "standardError": 0.000005207443114541067,
          "refinement": 0.0010609094636382377
        },
        {
          "time": 12,
          "innerExcess": 0.4806185223226946,
          "integratedOutwardFlux": 0.5195919245724673,
          "totalExcess": 1.0004073641323517,
          "momentumInner": 0.6586531258171651,
          "momentumSquaredInner": 0.5091678425781289,
          "edgeEnergy": 0,
          "standardError": 0.00401990427087495,
          "refinement": 0.0000739048930240016
        },
        {
          "time": 24,
          "innerExcess": 0.21167716370129094,
          "integratedOutwardFlux": 0.7884415327311987,
          "totalExcess": 1.0004579643913858,
          "momentumInner": 1.2189243968831747,
          "momentumSquaredInner": 0.2227972925069243,
          "edgeEnergy": -3.712385680801313e-7,
          "standardError": 0.008069481942022286,
          "refinement": 0.00010011995385802996
        }
      ]
    },
    {
      "kind": "golden",
      "weightMin": 1,
      "weightMax": 1,
      "out": [
        {
          "time": 0,
          "innerExcess": 1.0000000000000004,
          "integratedOutwardFlux": 0,
          "totalExcess": 0.9999999999999993,
          "momentumInner": 0.9999999999999996,
          "momentumSquaredInner": 1,
          "edgeEnergy": 0,
          "standardError": 4.3724847423230136e-16,
          "refinement": 0
        },
        {
          "time": 4,
          "innerExcess": 1.0005750968733338,
          "integratedOutwardFlux": -7.695023290678194e-9,
          "totalExcess": 1.0005750891003697,
          "momentumInner": 1.0000460908437727,
          "momentumSquaredInner": 0.9999999979227171,
          "edgeEnergy": 0,
          "standardError": 0.0000011911032750663477,
          "refinement": 0.0017191256263386911
        },
        {
          "time": 12,
          "innerExcess": 0.3190322385943894,
          "integratedOutwardFlux": 0.6812506241134715,
          "totalExcess": 1.0006264410105157,
          "momentumInner": 0.6032017101980234,
          "momentumSquaredInner": 0.35397312960229776,
          "edgeEnergy": 3.8850577847397234e-17,
          "standardError": 0.0007025039025352456,
          "refinement": 0.0008155644031727638
        },
        {
          "time": 24,
          "innerExcess": 0.109508151594212,
          "integratedOutwardFlux": 0.8906295418363884,
          "totalExcess": 1.000665032862506,
          "momentumInner": -0.053545688464654746,
          "momentumSquaredInner": 0.13262956207978235,
          "edgeEnergy": 8.473449681409491e-7,
          "standardError": 0.000476308403777209,
          "refinement": 0.00015195840345548495
        }
      ]
    },
    {
      "kind": "sextic",
      "weightMin": 1,
      "weightMax": 1,
      "out": [
        {
          "time": 0,
          "innerExcess": 1.0000000000000009,
          "integratedOutwardFlux": 0,
          "totalExcess": 0.9999999999999999,
          "momentumInner": 0.9999999999999996,
          "momentumSquaredInner": 1,
          "edgeEnergy": 0,
          "standardError": 4.1438484209782427e-16,
          "refinement": 0
        },
        {
          "time": 4,
          "innerExcess": 1.0003620664244426,
          "integratedOutwardFlux": 1.1340728827577727e-8,
          "totalExcess": 1.0003620778330835,
          "momentumInner": 0.9999622594625491,
          "momentumSquaredInner": 0.9999999987674874,
          "edgeEnergy": 0,
          "standardError": 0.000014566912342865575,
          "refinement": 0.0010980969308551636
        },
        {
          "time": 12,
          "innerExcess": 0.48138443353180616,
          "integratedOutwardFlux": 0.5188426732528376,
          "totalExcess": 1.0004174756460507,
          "momentumInner": 0.6582013819396209,
          "momentumSquaredInner": 0.4812360338647165,
          "edgeEnergy": 3.6140072416183476e-18,
          "standardError": 0.005692715715637647,
          "refinement": 0.0002998424937137312
        },
        {
          "time": 24,
          "innerExcess": 0.22559799684079654,
          "integratedOutwardFlux": 0.7745422916632252,
          "totalExcess": 1.0004447704143016,
          "momentumInner": 1.2777870771388617,
          "momentumSquaredInner": 0.2211394046031717,
          "edgeEnergy": -8.242369104762772e-7,
          "standardError": 0.011514378710173799,
          "refinement": 0.0010970404285527424
        }
      ]
    },
    {
      "kind": "random",
      "weightMin": 0.4942219043336978,
      "weightMax": 1.4439031531954845,
      "out": [
        {
          "time": 0,
          "innerExcess": 0.9999999999999992,
          "integratedOutwardFlux": 0,
          "totalExcess": 1.0000000000000002,
          "momentumInner": 0.9999999999999996,
          "momentumSquaredInner": 1,
          "edgeEnergy": 0,
          "standardError": 3.1440934941665825e-16,
          "refinement": 0
        },
        {
          "time": 4,
          "innerExcess": 1.0004138363998718,
          "integratedOutwardFlux": -8.592226793463521e-8,
          "totalExcess": 1.0004137506325923,
          "momentumInner": 0.999974565512733,
          "momentumSquaredInner": 0.9999999993782469,
          "edgeEnergy": 0,
          "standardError": 0.000005292545624384214,
          "refinement": 0.0012315847213597575
        },
        {
          "time": 12,
          "innerExcess": 0.6936530272801615,
          "integratedOutwardFlux": 0.30679090342967574,
          "totalExcess": 1.0005205940365332,
          "momentumInner": 0.7522242639834034,
          "momentumSquaredInner": 0.6402146430108928,
          "edgeEnergy": 0,
          "standardError": 0.00207331248249524,
          "refinement": 0.0011197439800531006
        },
        {
          "time": 24,
          "innerExcess": 0.48133029155329676,
          "integratedOutwardFlux": 0.5189540327779484,
          "totalExcess": 1.0003849296129232,
          "momentumInner": 1.3780810826445173,
          "momentumSquaredInner": 0.4826538642856084,
          "edgeEnergy": 1.668427591144275e-7,
          "standardError": 0.004172972732416052,
          "refinement": 0.0009070461679069886
        }
      ]
    }
  ]
}
```

Reproduction:
```javascript
function certificate(){
 let seed=721204;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296),gauss=()=>Math.sqrt(-2*Math.log(Math.max(rand(),1e-15)))*Math.cos(2*Math.PI*rand());
 const N=128,c=N>>1,t=.01,h=.2,ns=24,times=[0,4,12,24],phi=(1+Math.sqrt(5))/2;
 const inside=i=>Math.abs(i-c)<=16, sum=a=>a.reduce((s,v)=>s+v,0);
 let runs=0,rows=[],max={energy:0,momentum:0,flux:0,pairedSum:0,pairedFlux:0,refinement:0};
 function model(kind){let d=kind==="golden"?phi:0;return kind==="sextic"?(u,v)=>[(u-v)**2/2+(u**6+v**6)/4,u-v+1.5*u**5,v-u+1.5*v**5]:(u,v)=>[3-2*Math.cos(u)-2*Math.cos(v)+Math.cos(u+v)+d*(2-Math.cos(u)-Math.cos(v))/2,(2+d/2)*Math.sin(u)-Math.sin(u+v),(2+d/2)*Math.sin(v)-Math.sin(u+v)]}
 function sampler(V,w,kind){let n=181,a=Math.min(kind==="sextic"?Infinity:Math.PI,7*t**(kind==="sextic"?.25:kind==="golden"?.5:1/3)),x=Array.from({length:n},(_,i)=>(2*i+1-n)*a/n),U=x.map(u=>Float64Array.from(x,v=>V(u,v)[0])),msg=Array(N-1);msg[N-2]=Float64Array.from(x,()=>1);
 let K=w.map(z=>U.map(row=>row.map(v=>Math.exp(-z*v/t))));
 for(let j=N-3;j>=0;j--){let m=Float64Array.from(K[j],row=>row.reduce((z,v,i)=>z+v*msg[j+1][i],0)),scale=Math.max(...m);msg[j]=m.map(v=>v/scale)}
 function pick(a){let z=rand()*sum(a);for(let i=0;i<a.length;i++){z-=a[i];if(z<=0)return i}return a.length-1}
 return ()=>{let k=pick(msg[0]),q=[0,x[k]];for(let j=0;j<N-2;j++){k=pick(K[j][k].map((v,i)=>v*msg[j+1][i]));q.push(q.at(-1)+x[k])}return q}
 }
 function evolve(V,w,q0,p0,dt,kick){let q=Float64Array.from(q0),p=Float64Array.from(p0),F=new Float64Array(N),vpot=new Float64Array(N),cross=[],flux=0,oldJ=0,profile=[],step=0;p[c]+=kick;
 function calc(){F.fill(0);vpot.fill(0);cross=[];for(let j=0;j<N-2;j++){let [v,a,b]=V(q[j+1]-q[j],q[j+2]-q[j+1]);v*=w[j];a*=w[j];b*=w[j];F[j]+=a;F[j+1]+=b-a;F[j+2]-=b;for(let k=j;k<j+3;k++)vpot[k]+=v/3;let count=+inside(j)+ +inside(j+1)+ +inside(j+2);if(count>0&&count<3)cross.push([j,-a,a-b,b,count])}}
 function current(){let J=0;for(let [j,a,b,d,count] of cross){let x=p[j]*a,y=p[j+1]*b,z=p[j+2]*d;J+=(inside(j)?x:0)+(inside(j+1)?y:0)+(inside(j+2)?z:0)-count*(x+y+z)/3}return J}
 function read(){let e=vpot.map((v,i)=>v+p[i]**2/2);return {e:Array.from(e),p:Array.from(p),E:sum(e),inner:sum(e.filter((_,i)=>inside(i))),flux,P:sum(p)}}
 calc();oldJ=current();let initial=read();for(let time of times){let last=Math.round(time/dt);for(;step<last;step++){for(let i=0;i<N;i++){p[i]+=dt*F[i]/2;q[i]+=dt*p[i]}calc();for(let i=0;i<N;i++)p[i]+=dt*F[i]/2;let J=current();flux+=dt*(J+oldJ)/2;oldJ=J}
 let a=read();max.energy=Math.max(max.energy,Math.abs(a.E-initial.E)/initial.E);max.momentum=Math.max(max.momentum,Math.abs(a.P-initial.P));max.flux=Math.max(max.flux,Math.abs(a.inner-initial.inner+a.flux));profile.push(a)}
 runs++;return profile
 }
 for(let kind of ["critical","golden","sextic","random"]){let V=model(kind),w=Array.from({length:N-2},()=>kind==="random"?.5+rand():1),m=sum(w)/w.length;w=w.map(v=>v/m);let sample=sampler(V,w,kind),agg=[.05,.025].map(()=>times.map(()=>({energy:0,flux:0,sum:0,mom:new Float64Array(N),energyProfile:new Float64Array(N),samples:[]})));
 for(let j=0;j<ns;j++){let q=sample(),p=q.map(()=>Math.sqrt(t)*gauss());for(let d=0;d<2;d++){let dt=[.05,.025][d],a=evolve(V,w,q,p,dt,h),b=evolve(V,w,q,p,dt,-h),z=evolve(V,w,q,p,dt,0);
 for(let k=0;k<times.length;k++){let r=agg[d][k],norm=h*h/2,f=(a[k].inner/2+b[k].inner/2-z[k].inner)/norm,J=(a[k].flux/2+b[k].flux/2-z[k].flux)/norm,total=(a[k].E/2+b[k].E/2-z[k].E)/norm;r.energy+=f/ns;r.flux+=J/ns;r.sum+=total/ns;r.samples.push(f);max.pairedSum=Math.max(max.pairedSum,Math.abs(total-1));max.pairedFlux=Math.max(max.pairedFlux,Math.abs(f+J-1));for(let i=0;i<N;i++){r.mom[i]+=(a[k].p[i]-b[k].p[i])/(2*h*ns);r.energyProfile[i]+=(a[k].e[i]/2+b[k].e[i]/2-z[k].e[i])/(norm*ns)}}
 }}
 let out=times.map((time,k)=>{let a=agg[0][k],b=agg[1][k],ref=Math.abs(a.energy-b.energy);max.refinement=Math.max(max.refinement,ref);return {time,innerExcess:b.energy,integratedOutwardFlux:b.flux,totalExcess:b.sum,momentumInner:sum(b.mom.filter((_,i)=>inside(i))),momentumSquaredInner:sum(b.mom.filter((_,i)=>inside(i)).map(v=>v*v))/sum(b.mom.map(v=>v*v)),edgeEnergy:sum(b.energyProfile.filter((_,i)=>Math.abs(i-c)>=N/2-4)),standardError:Math.sqrt(sum(b.samples.map(v=>(v-b.energy)**2))/(ns*(ns-1))),refinement:ref}});
 rows.push({kind,weightMin:Math.min(...w),weightMax:Math.max(...w),out})
 }
 if(max.energy>.01||max.momentum>1e-9||max.flux>.003||max.pairedSum>.08||max.pairedFlux>.1||max.refinement>.06)throw Error(JSON.stringify({max,rows}));
 return {seed:721204,N,t,h,ns,runs,max,rows}
}
console.log(JSON.stringify(certificate(),null,2));
```

RESUME HERE: exact paired energy/flux identity and finite comparison are separate from momentum transport; if continued, examine finite-amplitude and ensemble-size convergence before claiming energy transport differences. P1/G1 OPEN; no arithmetic mode generation.
