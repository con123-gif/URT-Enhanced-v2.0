# AS89 — 2026-12-05 — massive coherent moving cavity: logarithmic recurrence is a scale-free limit, not generic propagation

Status: exact inertial wedge result and finite reciprocal Galerkin model, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for those restricted claims. No substantial fundamental discovery, no RH proof, no notification. Manager audit requested.

Preflight: read root AGENTS, openings of Cathedral state/log/protocol/continuity, BOARD and ARITHMETIC_SPECTRUM, AS88 commit cb158fb2fcbcbdcf0056c665290fb334674a2c62. AS88 records PSI26/46/47 ray recoil, PS50 moving membrane kinetic block and SC53 Milne field; do not claim these underlying constructions as new. AS89 adds a mass perturbation and self-consistent relativistic mirror in a coherent scalar Galerkin model, plus exact separated massive inertial comparison. Directory listing response was unparseable; PROTOCOL.md within RH folder absent (404); auxiliary archive and CI not fully reviewed. Explicit separate research mission supersedes Cathedral queue and registry; no changes to gates, peers or schedules.

## Physical hypothesis and prediction

Does the AS88 logarithmic clock survive a physical rest frequency? In a 1+1 KG field with fixed left Dirichlet boundary and right boundary L=vt (0<v<1), set t=tau cosh xi, x=tau sinh xi. In units c=1, mass frequency mu has inverse-time dimension. Wave equation w_tt-w_xx+mu^2 w=0 becomes w_tautau+tau^-1 w_tau-tau^-2 w_xixi+mu^2 w=0. Dirichlet eigenfunctions sin(k xi) with k=n pi/atanh(v). For mode f(tau), logarithmic variable s=log(tau/tau0) gives f_ss+[k^2+mu^2 tau^2]f=0. For mu=0 the exact half-cycle log spacing is pi/k. For mu>0 the transformed z=sqrt(tau) f obeys z''+[mu^2+(k^2+1/4)/tau^2]z=0. At large tau this has ordinary oscillatory asymptotics z=A cos(mu tau)+B sin(mu tau)+o(1), by variation of constants with integrable inverse-square potential (the transfer map is invertible, so A,B not both zero for nonzero data). Hence successive late zero gaps tend to pi/mu in proper time and shrink to zero in log time; f amplitude scales as tau^-1/2. The crossover is mu tau approximately k, not an arithmetic fixed threshold. The 1/4 term comes from the measure-removing change of variable and does not make a critical line. This is an exact model-specific obstruction to asymptotic constant log frequency for each massive separated mode. It is an inertial, prescribed boundary, not a fully reciprocal proof. At fixed xi, lab time differs by constant factor and conclusion persists. A generic oscillator control replaces inverse square by inverse 2p with p=.5,.8; these are not exact KG boundary dynamics.

## Autonomous reciprocal finite model

Let y=x/L, w=sum_i q_i sqrt(2) sin(i pi y). Define A_ij=int f_i y f'_j dy, B_ij=int y^2 f'_i f'_j dy, K=diag((i pi)^2), C=B-A^T A>=0 (squared norm of omitted components of y partial_y w). Field Lagrangian L/2 qdot^T qdot-v qdot^T A q+v^2 q^T B q/(2L)-q^T K q/(2L)-L mu^2 q^T q/2. Mirror contributes -M sqrt(1-v^2). No time-dependent external drive. Fixed support can exchange momentum, but does no work. Canonical p=L qdot-v A q; P=M gamma v-p^T A q/L+v R/L, R=q^T C q. Solve strictly monotone M gamma v+v R/L=P+J/L with J=p^T A q. Exact finite physical energy H=M gamma+(p^T p+q^T K q+v^2 R)/(2L)+L mu^2 q^T q/2. Hamilton equations:
Ldot=v; Pdot=(p^T p+q^T K q)/(2L^2)-mu^2 q^T q/2+v J/L^2-v^2 R/(2L^2);
qdot=(p+v A q)/L; pdot=-Kq/L-L mu^2 q-v A^T p/L+v^2 Cq/L.
Energy is conserved exactly in this autonomous finite model. The canonical gradients follow by Legendre envelope at fixed P,p. The residual kinetic term C is retained, not silently projected out. No primes, zeta, phi or log frequencies enter the dynamics. Parameter values are exploratory, not derived universal constants.

Numerically compare mu=0,.5,1.5, three preparations (pure low mode, mixed and seeded random). Initial L=M=1, v=.22, canonical p=0. Integrate to lab t=80 with RK4 at 8 and 16 modes and steps .008/.004 times min(L,3). Measure half-cycle gaps of the first lab-coordinate sine projection q1, not an instantaneous eigenfrequency nor a local detector. Log coordinate uses log(1+t) to avoid origin singularity. Initial masses share q amplitudes, not exactly matched total energies. Compare independent inertial wedge calculation for mu=0,.5,1.5 and p=.5,.8,1, to tau=160. These controls separate physical dispersion and generic power-law frequency drift.

18 autonomous integrations, 9 inertial/reduced oscillator controls, plus initial exploratory execution of the same configuration. Final assertions passed in local JS isolate. Maximum H drift, coarse/fine differences and all raw summary measurements below. Refinement combines mode cutoff and temporal step, not independent convergence of each; finite duration, one random preparation, few massless late zero gaps, chosen masses and initial states, no continuum convergence theorem, no lab/CI validation. No zeta spectrum inferred. The exact inertial result is stronger than finite reciprocal evidence; do not conflate them. The massless first-mode gap varies with initial shape due to mode mixing and arbitrary time origin. For mu>0 late lab gaps approach pi/mu in tested model, while log gaps contract markedly. This is consistent with a physical crossover rather than universal log spectrum.

## Reproduce with Node.js

```javascript
function experiment(){
 const pi=Math.PI,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),mv=(A,x)=>A.map(r=>dot(r,x));
 function matrices(N){
  const I=k=>k===0?1/3:2*(-1)**k/(pi*k)**2;
  const A=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?-.5:-(j+1)*((-1)**(i+j+2)/(i+j+2)+(-1)**(i-j)/(i-j))));
  const AT=A[0].map((_,j)=>A.map(r=>r[j]));
  const C=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>(i+1)*(j+1)*pi*pi*(I(i-j)+I(i+j+2))-dot(AT[i],AT[j])));
  return {A,AT,C,K:Array.from({length:N},(_,i)=>(pi*(i+1))**2)};
 }
 function rk(y,h,F){
  let a=F(y),b=F(y.map((z,i)=>z+h*a[i]/2)),c=F(y.map((z,i)=>z+h*b[i]/2)),d=F(y.map((z,i)=>z+h*c[i]));
  return y.map((z,i)=>z+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);
 }
 function run(N,mu,coeff,step){
  const {A,AT,C,K}=matrices(N),M=1;
  function vars(z){
   const L=z[0],P=z[1],q=z.slice(2,N+2),p=z.slice(N+2),Aq=mv(A,q),Cq=mv(C,q),R=dot(q,Cq),J=dot(p,Aq),w=P+J/L;
   let v=w/Math.sqrt(M*M+w*w);
   for(let i=0;i<8;i++){let g=1/Math.sqrt(1-v*v);v-=(M*g*v+v*R/L-w)/(M*g**3+R/L);}
   const gamma=1/Math.sqrt(1-v*v),kq=q.map((x,i)=>x*K[i]),p2=dot(p,p),q2=dot(q,q),k2=dot(q,kq),U=p2/(2*L)+k2/(2*L)+L*mu*mu*q2/2+v*v*R/(2*L);
   return {L,q,p,Aq,Cq,R,J,v,gamma,kq,p2,q2,k2,U,H:M*gamma+U};
  }
  function F(z){
   const {L,q,p,Aq,Cq,R,J,v,kq,p2,q2,k2}=vars(z),Atp=mv(AT,p);
   return [v,(p2+k2)/(2*L*L)-mu*mu*q2/2+v*J/(L*L)-v*v*R/(2*L*L),...p.map((x,i)=>(x+v*Aq[i])/L),...q.map((x,i)=>-kq[i]/L-L*mu*mu*x-v*Atp[i]/L+v*v*Cq[i]/L)];
  }
  let q=Array.from({length:N},(_,i)=>coeff[i]||0),p=q.map(()=>0),v0=.22;
  let z=[1,v0/Math.sqrt(1-v0*v0)+v0*dot(q,mv(C,q)),...q,...p],H0=vars(z).H;
  let t=0,err=0,zeros=[],old=z[2],minV=1,maxV=0,minR=Infinity;
  while(t<80-1e-10){
   let h=Math.min(step*Math.min(z[0],3),80-t),newz=rk(z,h,F);
   if(old*newz[2]<0)zeros.push(t+h*Math.abs(old)/(Math.abs(old)+Math.abs(newz[2])));
   old=newz[2];z=newz;t+=h;
   let s=vars(z);err=Math.max(err,Math.abs(s.H-H0)/H0);minV=Math.min(minV,s.v);maxV=Math.max(maxV,s.v);minR=Math.min(minR,s.R);
  }
  function summary(lo,hi){let a=[];for(let i=1;i<zeros.length;i++)if(zeros[i-1]>=lo&&zeros[i]<=hi)a.push([zeros[i]-zeros[i-1],Math.log((zeros[i]+1)/(zeros[i-1]+1))]);return {n:a.length,dt:a.length?a.reduce((s,x)=>s+x[0],0)/a.length:null,dlog:a.length?a.reduce((s,x)=>s+x[1],0)/a.length:null};}
  let last=vars(z);
  return {N,mu,H0,err,minV,maxV,minR,zeros:zeros.length,early:summary(10,30),late:summary(40,80),last:{L:last.L,v:last.v,U:last.U,q1:last.q[0]}};
 }
 let seed=891205;const rnd=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)+.5)/4294967296;
 let preparations=[[.06,0,0],[.06,.025,-.015],Array.from({length:3},(_,i)=>(2*rnd()-1)*.06/(i+1))];
 let rows=[];
 for(const coeff of preparations)for(const mu of [0,.5,1.5]){
  let c=run(8,mu,coeff,.008),f=run(16,mu,coeff,.004);
  rows.push({coeff,coarse:c,fine:f,deltaL:Math.abs(c.last.L-f.last.L),deltaV:Math.abs(c.last.v-f.last.v),deltaU:Math.abs(c.last.U-f.last.U)});
 }
 function wedge(mu,p,k,h){
  let t=1,y=[1,0],zeros=[],old=1;
  const W=t=>mu*mu+(k*k+.25)/t**(2*p);
  function F(a){return [a[1],-W(a[2])*a[0],1];}
  while(t<160-1e-10){let dt=Math.min(h,160-t),a=rk([...y,t],dt,F);if(old*a[0]<0)zeros.push(t+dt*Math.abs(old)/(Math.abs(old)+Math.abs(a[0])));old=a[0];y=a.slice(0,2);t+=dt;}
  function interval(lo,hi){let a=[];for(let i=1;i<zeros.length;i++)if(zeros[i-1]>=lo&&zeros[i]<=hi)a.push([zeros[i]-zeros[i-1],Math.log(zeros[i]/zeros[i-1])]);return {n:a.length,dt:a.length?a.reduce((s,x)=>s+x[0],0)/a.length:null,dlog:a.length?a.reduce((s,x)=>s+x[1],0)/a.length:null};}
  return {mu,p,k,early:interval(20,40),late:interval(80,160),zeros:zeros.length};
 }
 let controls=[];for(let mu of [0,.5,1.5])for(let p of [.5,.8,1])controls.push(wedge(mu,p,pi/Math.atanh(.22),.002));
 const stats={maxEnergy:Math.max(...rows.flatMap(r=>[r.coarse.err,r.fine.err])),maxDeltaV:Math.max(...rows.map(r=>r.deltaV)),maxDeltaL:Math.max(...rows.map(r=>r.deltaL)),maxDeltaU:Math.max(...rows.map(r=>r.deltaU)),maxLateLogRef:Math.max(...rows.map(r=>Math.abs(r.fine.late.dlog-r.coarse.late.dlog)))};
 const ok=stats.maxEnergy<1e-6&&stats.maxDeltaV<.001&&stats.maxDeltaL<.02&&stats.maxLateLogRef<.002&&rows.every(r=>r.fine.minV>0&&r.fine.maxV<1&&r.fine.minR>=-1e-10&&r.fine.late.n>0&&(r.fine.mu===0?Math.abs(r.fine.late.dlog/r.fine.early.dlog-1)<.15:r.fine.late.dlog/r.fine.early.dlog<.6))&&Math.abs(controls[2].late.dlog-pi/controls[2].k)<1e-7;
 if(!ok)throw Error(JSON.stringify(stats));
 return {rows,controls,stats,assertions:"passed"};
}
console.log(JSON.stringify(experiment(),null,2));
```

## Executed results
```json
{
  "rows": [
    {
      "coeff": [
        0.06,
        0,
        0
      ],
      "coarse": {
        "N": 8,
        "mu": 0,
        "H0": 1.0429220790407576,
        "err": 5.727033369338025e-9,
        "minV": 0.22026750754316682,
        "maxV": 0.28140724160205843,
        "minR": 1.7292899614526172e-7,
        "zeros": 12,
        "early": {
          "n": 2,
          "dt": 5.569628188809513,
          "dlog": 0.3098014277200487
        },
        "late": {
          "n": 2,
          "dt": 17.437196572094525,
          "dlog": 0.2930655705342369
        },
        "last": {
          "L": 23.002473188309484,
          "v": 0.28140724160205843,
          "U": 0.0008086381399195511,
          "q1": 0.018671804697424264
        }
      },
      "fine": {
        "N": 16,
        "mu": 0,
        "H0": 1.0429019133897883,
        "err": 4.354413821323944e-9,
        "minV": 0.22013401770393193,
        "maxV": 0.28133802441369643,
        "minR": 8.710160180150196e-9,
        "zeros": 12,
        "early": {
          "n": 2,
          "dt": 5.565211538498322,
          "dlog": 0.3097184924297367
        },
        "late": {
          "n": 2,
          "dt": 17.41839771627813,
          "dlog": 0.29299413741701974
        },
        "last": {
          "L": 22.996146881091576,
          "v": 0.28133802441369643,
          "U": 0.0008105147033819188,
          "q1": 0.019224676530919763
        }
      },
      "deltaL": 0.006326307217907612,
      "deltaV": 0.00006921718836200297,
      "deltaU": 0.0000018765634623677408
    },
    {
      "coeff": [
        0.06,
        0,
        0
      ],
      "coarse": {
        "N": 8,
        "mu": 0.5,
        "H0": 1.0433720790407577,
        "err": 5.806937831011934e-9,
        "minV": 0.2202675114619832,
        "maxV": 0.2758790542636231,
        "minR": 9.274399018750569e-8,
        "zeros": 18,
        "early": {
          "n": 4,
          "dt": 4.290608313133047,
          "dlog": 0.2250675392668066
        },
        "late": {
          "n": 5,
          "dt": 5.966669726887628,
          "dlog": 0.10133518117819015
        },
        "last": {
          "L": 22.712294065941972,
          "v": 0.2758790542636231,
          "U": 0.0029975916673593127,
          "q1": 0.0025328995615349647
        }
      },
      "fine": {
        "N": 16,
        "mu": 0.5,
        "H0": 1.0433519133897882,
        "err": 4.363660628019214e-9,
        "minV": 0.2201340182097193,
        "maxV": 0.2758081995990183,
        "minR": 2.6707102943073578e-9,
        "zeros": 18,
        "early": {
          "n": 4,
          "dt": 4.289288132282093,
          "dlog": 0.22506967548836643
        },
        "late": {
          "n": 5,
          "dt": 5.966498664058906,
          "dlog": 0.10135198117007778
        },
        "last": {
          "L": 22.70587291646531,
          "v": 0.2758081995990183,
          "U": 0.002999435832275522,
          "q1": 0.002358892179329431
        }
      },
      "deltaL": 0.006421149476661725,
      "deltaV": 0.00007085466460476919,
      "deltaU": 0.0000018441649162091386
    },
    {
      "coeff": [
        0.06,
        0,
        0
      ],
      "coarse": {
        "N": 8,
        "mu": 1.5,
        "H0": 1.0469720790407575,
        "err": 7.595442917856007e-9,
        "minV": 0.22026754281061214,
        "maxV": 0.2663125565290857,
        "minR": 5.2805694531817224e-9,
        "zeros": 41,
        "early": {
          "n": 9,
          "dt": 1.9882763843064408,
          "dlog": 0.10189017465208694
        },
        "late": {
          "n": 18,
          "dt": 2.0927800522709985,
          "dlog": 0.03543554474406399
        },
        "last": {
          "L": 22.082717535667193,
          "v": 0.2663125565290857,
          "U": 0.009505767088354374,
          "q1": -0.013211328305899866
        }
      },
      "fine": {
        "N": 16,
        "mu": 1.5,
        "H0": 1.0469519133897882,
        "err": 4.493778200104695e-9,
        "minV": 0.22013402225595693,
        "maxV": 0.26623880760600876,
        "minR": 2.1207863818382855e-8,
        "zeros": 41,
        "early": {
          "n": 9,
          "dt": 1.9882551858979223,
          "dlog": 0.10189741865410526
        },
        "late": {
          "n": 18,
          "dt": 2.0927526311368663,
          "dlog": 0.03543607028243943
        },
        "last": {
          "L": 22.07594314730011,
          "v": 0.26623880760600876,
          "U": 0.009507532502937911,
          "q1": -0.01318019463864391
        }
      },
      "deltaL": 0.0067743883670843275,
      "deltaV": 0.00007374892307693282,
      "deltaU": 0.000001765414583536698
    },
    {
      "coeff": [
        0.06,
        0.025,
        -0.015
      ],
      "coarse": {
        "N": 8,
        "mu": 0,
        "H0": 1.0652269468687934,
        "err": 2.6193506664122033e-8,
        "minV": 0.22009245951361692,
        "maxV": 0.34071610488673437,
        "minR": 0.0000010276341948315143,
        "zeros": 10,
        "early": {
          "n": 2,
          "dt": 7.425436336846841,
          "dlog": 0.35328032807132576
        },
        "late": {
          "n": 1,
          "dt": 17.641946731811167,
          "dlog": 0.35444673588773823
        },
        "last": {
          "L": 27.387997362461455,
          "v": 0.34071610488673437,
          "U": 0.0015852240783192873,
          "q1": 0.013975066391267593
        }
      },
      "fine": {
        "N": 16,
        "mu": 0,
        "H0": 1.065218195835066,
        "err": 3.083678700324861e-9,
        "minV": 0.22004579326906698,
        "maxV": 0.34068756683066476,
        "minR": 2.0980678099012544e-7,
        "zeros": 10,
        "early": {
          "n": 2,
          "dt": 7.422519252324126,
          "dlog": 0.3532388429503487
        },
        "late": {
          "n": 1,
          "dt": 17.641279683776617,
          "dlog": 0.35458738403669976
        },
        "last": {
          "L": 27.38502933385259,
          "v": 0.34068756683066476,
          "U": 0.0015881974434371296,
          "q1": 0.013719408757524806
        }
      },
      "deltaL": 0.0029680286088655805,
      "deltaV": 0.00002853805606961579,
      "deltaU": 0.000002973365117842292
    },
    {
      "coeff": [
        0.06,
        0.025,
        -0.015
      ],
      "coarse": {
        "N": 8,
        "mu": 0.5,
        "H0": 1.0657831968687934,
        "err": 2.6771163609253198e-8,
        "minV": 0.22009246112459563,
        "maxV": 0.33404047539076737,
        "minR": 9.469476333378473e-9,
        "zeros": 18,
        "early": {
          "n": 3,
          "dt": 4.5627824768208285,
          "dlog": 0.24341772612534415
        },
        "late": {
          "n": 6,
          "dt": 6.037951887111402,
          "dlog": 0.10158078190834043
        },
        "last": {
          "L": 27.054434364228747,
          "v": 0.33404047539076737,
          "U": 0.004841322020479067,
          "q1": 0.015872729895528508
        }
      },
      "fine": {
        "N": 16,
        "mu": 0.5,
        "H0": 1.065774445835066,
        "err": 3.1086029594644843e-9,
        "minV": 0.22004579344971173,
        "maxV": 0.3340203214526956,
        "minR": 2.1230099005433008e-7,
        "zeros": 18,
        "early": {
          "n": 3,
          "dt": 4.562377633725341,
          "dlog": 0.2434272010133716
        },
        "late": {
          "n": 6,
          "dt": 6.0382894686216915,
          "dlog": 0.1015839024087845
        },
        "last": {
          "L": 27.051470752782024,
          "v": 0.3340203214526956,
          "U": 0.004840635459252928,
          "q1": 0.015802227145474444
        }
      },
      "deltaL": 0.002963611446723746,
      "deltaV": 0.00002015393807175414,
      "deltaU": 6.865612261390888e-7
    },
    {
      "coeff": [
        0.06,
        0.025,
        -0.015
      ],
      "coarse": {
        "N": 8,
        "mu": 1.5,
        "H0": 1.0702331968687935,
        "err": 3.3979987122460956e-8,
        "minV": 0.22009247401152737,
        "maxV": 0.32139704400759445,
        "minR": 2.824631234559871e-7,
        "zeros": 41,
        "early": {
          "n": 9,
          "dt": 2.050467510353065,
          "dlog": 0.10242090574510096
        },
        "late": {
          "n": 18,
          "dt": 2.0946905821870696,
          "dlog": 0.034958623422934876
        },
        "last": {
          "L": 26.21334314890434,
          "v": 0.32139704400759445,
          "U": 0.014205093517427148,
          "q1": -0.004319482791023486
        }
      },
      "fine": {
        "N": 16,
        "mu": 1.5,
        "H0": 1.070224445835066,
        "err": 3.41468647469891e-9,
        "minV": 0.2200457948948438,
        "maxV": 0.3213545471584351,
        "minR": 1.3457073524692706e-7,
        "zeros": 41,
        "early": {
          "n": 9,
          "dt": 2.0508980564811683,
          "dlog": 0.10244010134771908
        },
        "late": {
          "n": 18,
          "dt": 2.0928968518222675,
          "dlog": 0.034931992071078034
        },
        "last": {
          "L": 26.209259443251312,
          "v": 0.3213545471584351,
          "U": 0.014212458910299144,
          "q1": -0.0046945358140549984
        }
      },
      "deltaL": 0.004083705653027181,
      "deltaV": 0.00004249684915935692,
      "deltaU": 0.000007365392871995849
    },
    {
      "coeff": [
        0.014967454983852803,
        0.025655950598884373,
        -0.009784626788459717
      ],
      "coarse": {
        "N": 8,
        "mu": 0,
        "H0": 1.04351845845014,
        "err": 2.5169291064937214e-8,
        "minV": 0.22032245243517767,
        "maxV": 0.2830073045650034,
        "minR": 3.5268793648671127e-7,
        "zeros": 11,
        "early": {
          "n": 2,
          "dt": 5.750658515900747,
          "dlog": 0.3103532420985544
        },
        "late": {
          "n": 1,
          "dt": 17.133274964208297,
          "dlog": 0.321217334762863
        },
        "last": {
          "L": 23.134327606317655,
          "v": 0.2830073045650034,
          "U": 0.0008935865002411621,
          "q1": -0.0016638145799551932
        }
      },
      "fine": {
        "N": 16,
        "mu": 0,
        "H0": 1.0434917001507318,
        "err": 7.020397236301846e-9,
        "minV": 0.22016088968058112,
        "maxV": 0.28291737464199646,
        "minR": 8.038069314647125e-9,
        "zeros": 11,
        "early": {
          "n": 2,
          "dt": 5.744564965765527,
          "dlog": 0.310239603540971
        },
        "late": {
          "n": 1,
          "dt": 17.096991883780873,
          "dlog": 0.32090699542968776
        },
        "last": {
          "L": 23.125762884417483,
          "v": 0.28291737464199646,
          "U": 0.0008956873916110063,
          "q1": -0.0013660463415240572
        }
      },
      "deltaL": 0.008564721900171435,
      "deltaV": 0.00008992992300693725,
      "deltaU": 0.0000021008913698441437
    },
    {
      "coeff": [
        0.014967454983852803,
        0.025655950598884373,
        -0.009784626788459717
      ],
      "coarse": {
        "N": 8,
        "mu": 0.5,
        "H0": 1.043640707379042,
        "err": 2.5662196135461104e-8,
        "minV": 0.22032245751344115,
        "maxV": 0.2811067289623997,
        "minR": 8.329333764275884e-8,
        "zeros": 18,
        "early": {
          "n": 4,
          "dt": 4.283936815046712,
          "dlog": 0.21795692561461072
        },
        "late": {
          "n": 5,
          "dt": 5.98054779331558,
          "dlog": 0.09966805109040558
        },
        "last": {
          "L": 23.02636085981901,
          "v": 0.2811067289623997,
          "U": 0.0016228882426526233,
          "q1": 0.007117632435775351
        }
      },
      "fine": {
        "N": 16,
        "mu": 0.5,
        "H0": 1.0436139490796337,
        "err": 7.050990907620981e-9,
        "minV": 0.22016089029905334,
        "maxV": 0.2810174217535109,
        "minR": 8.489943944170704e-9,
        "zeros": 18,
        "early": {
          "n": 4,
          "dt": 4.282292469831392,
          "dlog": 0.21797279513559134
        },
        "late": {
          "n": 5,
          "dt": 5.978788655192081,
          "dlog": 0.09965965351428488
        },
        "last": {
          "L": 23.017631870170653,
          "v": 0.2810174217535109,
          "U": 0.0016245479331106053,
          "q1": 0.00702537902551635
        }
      },
      "deltaL": 0.008728989648357555,
      "deltaV": 0.00008930720888877808,
      "deltaU": 0.0000016596904579820135
    },
    {
      "coeff": [
        0.014967454983852803,
        0.025655950598884373,
        -0.009784626788459717
      ],
      "coarse": {
        "N": 8,
        "mu": 1.5,
        "H0": 1.0446186988102575,
        "err": 3.110485396586402e-8,
        "minV": 0.22032249813712446,
        "maxV": 0.2745356278684215,
        "minR": 2.3611962340063595e-7,
        "zeros": 42,
        "early": {
          "n": 9,
          "dt": 1.9684761226577498,
          "dlog": 0.1005071166137529
        },
        "late": {
          "n": 19,
          "dt": 2.0227891887487135,
          "dlog": 0.03425331704278195
        },
        "last": {
          "L": 22.653089086983265,
          "v": 0.2745356278684215,
          "U": 0.004660270297956923,
          "q1": 0.003882145015455378
        }
      },
      "fine": {
        "N": 16,
        "mu": 1.5,
        "H0": 1.0445919405108492,
        "err": 7.346847972337776e-9,
        "minV": 0.22016089524675725,
        "maxV": 0.2744166721166682,
        "minR": 3.179585862953352e-8,
        "zeros": 42,
        "early": {
          "n": 9,
          "dt": 1.9683994402368725,
          "dlog": 0.10051720781255216
        },
        "late": {
          "n": 19,
          "dt": 2.0236416261028496,
          "dlog": 0.03426504473308616
        },
        "last": {
          "L": 22.644024735215893,
          "v": 0.2744166721166682,
          "U": 0.004670257855128832,
          "q1": 0.0038338221514634067
        }
      },
      "deltaL": 0.009064351767371193,
      "deltaV": 0.00011895575175330242,
      "deltaU": 0.0000099875571719088
    }
  ],
  "controls": [
    {
      "mu": 0,
      "p": 0.5,
      "k": 14.046531826604939,
      "early": {
        "n": 16,
        "dt": 1.2101646013966734,
        "dlog": 0.04166551648906032
      },
      "late": {
        "n": 32,
        "dt": 2.4091746903704543,
        "dlog": 0.020930492431051925
      },
      "zeros": 104
    },
    {
      "mu": 0,
      "p": 0.8,
      "k": 14.046531826604939,
      "early": {
        "n": 5,
        "dt": 3.178717662416255,
        "dlog": 0.11544069363593712
      },
      "late": {
        "n": 7,
        "dt": 9.741474418560736,
        "dlog": 0.08727138593143115
      },
      "zeros": 39
    },
    {
      "mu": 0,
      "p": 1,
      "k": 14.046531826604939,
      "early": {
        "n": 3,
        "dt": 6.5100772316071245,
        "dlog": 0.22365610902102107
      },
      "late": {
        "n": 2,
        "dt": 27.57062200019704,
        "dlog": 0.2236561090219223
      },
      "zeros": 23
    },
    {
      "mu": 0.5,
      "p": 0.5,
      "k": 14.046531826604939,
      "early": {
        "n": 16,
        "dt": 1.180733392954204,
        "dlog": 0.041174343368690525
      },
      "late": {
        "n": 35,
        "dt": 2.248256222674572,
        "dlog": 0.019540694282612084
      },
      "zeros": 108
    },
    {
      "mu": 0.5,
      "p": 0.8,
      "k": 14.046531826604939,
      "early": {
        "n": 6,
        "dt": 2.9870310136342564,
        "dlog": 0.09966241738139402
      },
      "late": {
        "n": 14,
        "dt": 5.311415766915159,
        "dlog": 0.04595093097023693
      },
      "zeros": 50
    },
    {
      "mu": 0.5,
      "p": 1,
      "k": 14.046531826604939,
      "early": {
        "n": 3,
        "dt": 4.44717144800454,
        "dlog": 0.15734141976641214
      },
      "late": {
        "n": 12,
        "dt": 6.1096215891441865,
        "dlog": 0.05141087889903967
      },
      "zeros": 39
    },
    {
      "mu": 1.5,
      "p": 0.5,
      "k": 14.046531826604939,
      "early": {
        "n": 18,
        "dt": 1.0506463865997295,
        "dlog": 0.03581640602096395
      },
      "late": {
        "n": 50,
        "dt": 1.5811516065383622,
        "dlog": 0.013645421087536103
      },
      "zeros": 133
    },
    {
      "mu": 1.5,
      "p": 0.8,
      "k": 14.046531826604939,
      "early": {
        "n": 10,
        "dt": 1.7615965550235573,
        "dlog": 0.06153771990957335
      },
      "late": {
        "n": 38,
        "dt": 2.0494506954425358,
        "dlog": 0.017645158223479233
      },
      "zeros": 92
    },
    {
      "mu": 1.5,
      "p": 1,
      "k": 14.046531826604939,
      "early": {
        "n": 9,
        "dt": 1.9882012940656628,
        "dlog": 0.06928308050377337
      },
      "late": {
        "n": 37,
        "dt": 2.087384599068307,
        "dlog": 0.01794413921239295
      },
      "zeros": 85
    }
  ],
  "stats": {
    "maxEnergy": 3.3979987122460956e-8,
    "maxDeltaV": 0.00011895575175330242,
    "maxDeltaL": 0.009064351767371193,
    "maxDeltaU": 0.0000099875571719088,
    "maxLateLogRef": 0.00031033933317525797
  },
  "assertions": "passed"
}
```

Manager handoff: AS88 scale-free clock is not robust to a rest frequency in the exact inertial cavity; finite reciprocal dynamics support crossover. This rules out that specific universality assumption, not the RH-as-physics hypothesis. Retain both massless and massive results. Next: test whether scale invariance can be dynamically restored by a field interaction that generates its own effective mass/length relation (rather than assigning mu proportional to 1/L). Avoid repeating prescribed frequency fits or ray recoil. No new physical discovery claimed.
