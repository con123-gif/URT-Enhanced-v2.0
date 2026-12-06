# C128 — M124 independent quaternion and multicycle spectroscopy certificate — 2026-12-06

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped rigid-body mechanics; RH physics hypothesis P1/G1 OPEN. Manager handoff: certification lane M124 (BOARD.md, read this session). Prior C127/M123 static log-shell certificate distinct. M124 used orientation matrices, single-cycle finite-window transforms; this independent implementation uses quaternion RK4, eight cycles, independently integrated period and off-line Fourier controls. No new priority claim (classical Euler top and geometric phase). Root AGENTS, state, log, protocol and continuity excerpts read; separate RH lane per user directive; older historical/auxiliary retrieval incomplete. Local RH README absent. No Cathedral gates/workflows changed.

Physical hypothesis: an autonomous reduced recurrence might select absolute lab spectral lines. Exact negative discriminator: for a positive rigid-body inverse inertia A, add cI while keeping spatial momentum M and initial attitude identical. Euler Ldot=L×AL is unchanged, but quaternion reconstruction qdot=q*(0,AL)/2 gives q_c(t)=exp((0,cM)t/2)*q_0(t). Consequently the measured transverse complex marker w_c=exp(i cJt)w_0, J=|M|; axial marker unchanged. Lab line frequencies translate by cJ, not a fitted phase. Energy differs by cJ²/2. All tested inertias satisfy strict triangle inequalities. Thus recurrence and conservation alone cannot select an absolute lab spectrum within this family, not a universal falsification of RH-as-physics.

Independent period derivation: on selected low-energy orbit set d=a3-a1, b=a2-a1, h=.16d, L_y/J=sqrt(h/b)sin(theta), L_z/J=sqrt(h/d)cos(theta), L_x>0. Then theta_dot=-J sqrt(bd) sqrt(1-(h/b)sin²theta-(h/d)cos²theta); integrate four quadrants for P. Simpson 4096/8192 panels independently of time integration. Integrate raw unit quaternion without renormalization, monitor norm, energy and spatial angular momentum. Use baseline monodromy quaternion at P to determine carrier angle (not regression); quaternion angle lift only reindexes lines. Project over eight periods onto 17 integer sidebands and 17 interleaved half-integer offsets; the half-offsets should vanish for exact periodic envelope because observation spans an even integer number of periods. Compare actual shifted spectra using analytically predicted cJ, same baseline carrier and same P. Three anisotropic profiles (equal step, power law, seeded random), zero shift and two nonzero shifts, two resolutions =18 integrations. Isotropic limiting null analytically gives constant body momentum and uniform marker rotation; not simulated. Dimensionless mechanical units, cJ angular frequency; no prime or zeta inputs. Physical test: compare calibrated freely rotating rigid bodies at matched spatial angular momentum, monitor transverse and axial markers over multiple cycles and residual torques.

Executed in JavaScript tool runtime; all programmed assertions passed. Exact source and raw numerical receipts below. Limits: investigator-chosen profiles, initial condition, marker, sample duration, tolerances and seed. No matched energy across bodies, no interval error certificate, no independent CI/lab replay, no autonomous arithmetic statistics. Finite-window projections are not proof of infinite-time lines; exact reconstruction supplies that implication on periodic orbits. No new fundamental discovery. Next manager: use a physically distinct coupled system with momentum exchange rather than repeating rigid-body free-rotation tests. No changes to existing schedules or shared board (handoff via this note).

## Replay (Node.js)
```js
function certificate(){
 const add=(a,b,h)=>a.map((x,i)=>x+h*b[i]), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), cross=([x,y,z],[a,b,c])=>[y*c-z*b,z*a-x*c,x*b-y*a], norm=a=>Math.sqrt(dot(a,a));
 const mul=([w,x,y,z],[a,b,c,d])=>[w*a-x*b-y*c-z*d,w*b+x*a+y*d-z*c,w*c-x*d+y*a+z*b,w*d+x*c-y*b+z*a];
 const conj=q=>[q[0],-q[1],-q[2],-q[3]], rot=(q,v)=>mul(mul(q,[0,...v]),conj(q)).slice(1);
 const J=1.4,L0=[J*Math.sqrt(.84),0,J*.4],n=L0.map(x=>x/J),u=[0,1,0],v=cross(n,u),marker=[.2,.7,.3].map(x=>x/Math.sqrt(.62));
 let seed=128; const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
 const profiles={equal:[1,1.3,1.6],power:[1,1.25,1+.25*2**1.5],random:[1+.1*rand(),1.3+.1*rand(),1.6+.1*rand()]};
 const assert=(p,msg)=>{if(!p)throw Error(msg)};
 function period(a,N){const d=a[2]-a[0],b=a[1]-a[0], h=.16*d;assert(h<b,'not on selected orbit');let s=0;for(let i=0;i<=N;i++){let x=Math.PI*i/(2*N);s+=(i===0||i===N?1:i%2?4:2)/Math.sqrt(1-h/b*Math.sin(x)**2-h/d*Math.cos(x)**2)}return 4*s*Math.PI/(6*N*J*Math.sqrt(b*d))}
 function run(a,c,P,N){
  const b=a.map(x=>x+c),I=b.map(x=>1/x);assert(2*Math.max(...I)<I.reduce((s,x)=>s+x,0),'inertia');
  const f=s=>{let L=s.slice(0,3),q=s.slice(3),w=L.map((x,i)=>x*b[i]);return [...cross(L,w),...mul(q,[0,...w]).map(x=>x/2)]};
  let s=[...L0,1,0,0,0],E0=.5*dot(L0,L0.map((x,i)=>x*b[i])),err=0,rec=0,mono=null, out=[];const dt=P/N;
  for(let i=0;i<=8*N;i++){
   let L=s.slice(0,3),q=s.slice(3),m=rot(q,marker),M=rot(q,L);
   err=Math.max(err,Math.abs(.5*dot(L,L.map((x,i)=>x*b[i]))-E0),Math.abs(norm(L)-J),Math.abs(norm(q)-1),norm(M.map((x,j)=>x-L0[j])));
   if(i%N===0)rec=Math.max(rec,norm(L.map((x,j)=>x-L0[j])));
   if(i===N)mono=2*Math.atan2(dot(q.slice(1),n),q[0]);
   if(i<8*N)out.push([dot(m,u),dot(m,v),dot(m,n)]);
   if(i===8*N)break;
   const k1=f(s),k2=f(add(s,k1,dt/2)),k3=f(add(s,k2,dt/2)),k4=f(add(s,k3,dt));
   s=s.map((x,j)=>x+dt*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);
  }
  return {out,err,rec,mono,E0,dt}
 }
 function spectra(r,omega,P,N){let rows=[];for(let k=-8;k<=8;k++){for(let off of [0,.5]){let re=0,im=0;for(let i=0;i<r.out.length;i++){const phase=(omega+(k+off)*2*Math.PI/P)*i*P/N,cs=Math.cos(phase),sn=Math.sin(phase),[x,y]=r.out[i];re+=x*cs+y*sn;im+=y*cs-x*sn}rows.push([k,off,re/r.out.length,im/r.out.length])}}return rows}
 const receipts=[];let max={invariant:0,recurrence:0,axial:0,translation:0,lines:0,offlines:0,refinement:0,energy:0,periodQuadrature:0};
 for(const [name,a] of Object.entries(profiles)){
  const P=period(a,4096),P2=period(a,8192);max.periodQuadrature=Math.max(max.periodQuadrature,Math.abs(P-P2));
  let coarse=null;
  for(const N of [2048,4096]){
   const r=run(a,0,P,N),omega=r.mono/P,base=spectra(r,omega,P,N);
   let off=Math.max(...base.filter(x=>x[1]).map(x=>Math.hypot(x[2],x[3])));
   max.offlines=Math.max(max.offlines,off);
   let strong=base.filter(x=>!x[1]).sort((a,b)=>Math.hypot(b[2],b[3])-Math.hypot(a[2],a[3])).slice(0,3).map(x=>({k:x[0],omega:omega+x[0]*2*Math.PI/P,amplitude:Math.hypot(x[2],x[3])}));
   assert(strong[0].amplitude>.1,'unobservable marker');
   if(coarse)max.refinement=Math.max(max.refinement,...base.map((x,i)=>Math.hypot(x[2]-coarse[i][2],x[3]-coarse[i][3])));else coarse=base;
   for(const c of [0,.25,.6]){
    const z=c===0?r:run(a,c,P,N),spec=spectra(z,omega+c*J,P,N);let axial=0,translation=0;
    for(let i=0;i<z.out.length;i++){const [x,y,ax]=r.out[i], [X,Y,AX]=z.out[i], ph=c*J*i*P/N;axial=Math.max(axial,Math.abs(ax-AX));translation=Math.max(translation,Math.hypot(X-x*Math.cos(ph)+y*Math.sin(ph),Y-x*Math.sin(ph)-y*Math.cos(ph)))}
    let lines=Math.max(...spec.map((x,i)=>Math.hypot(x[2]-base[i][2],x[3]-base[i][3]))),off2=Math.max(...spec.filter(x=>x[1]).map(x=>Math.hypot(x[2],x[3]))),energy=Math.abs(z.E0-r.E0-c*J*J/2);
    for(const [k,w] of Object.entries({invariant:z.err,recurrence:z.rec,axial,translation,lines,offlines:off2,energy}))max[k]=Math.max(max[k],w);
    receipts.push({name,N,c,P,omega,expectedShift:c*J,axial,translation,lines,offlines:off2,invariant:z.err,recurrence:z.rec,strong:strong.map(x=>({...x,omega:x.omega+c*J}))});
   }
  }
 }
 // isotropic analytic negative control: L constant and marker rotates uniformly at aJ.
 for(const k of Object.keys(max))assert(max[k]< (k==='periodQuadrature'?1e-10:2e-5),k+' '+max[k]);
 return {profiles,max,receipts};
}
console.log(JSON.stringify(certificate(),null,2));
```

## Executed numerical receipts
```json
{
  "profiles": {
    "equal": [
      1,
      1.3,
      1.6
    ],
    "power": [
      1,
      1.25,
      1.7071067811865475
    ],
    "random": [
      1.0285674683516846,
      1.3888648849446328,
      1.6462192619452254
    ]
  },
  "max": {
    "invariant": 9.51070495040209e-11,
    "recurrence": 5.667235946064469e-11,
    "axial": 5.6685434124403855e-11,
    "translation": 5.59316940993243e-9,
    "lines": 2.526123788937603e-9,
    "offlines": 2.169890722698836e-10,
    "refinement": 5.3341127171965535e-12,
    "energy": 3.608224830031759e-16,
    "periodQuadrature": 6.217248937900877e-14
  },
  "receipts": [
    {
      "name": "equal",
      "N": 2048,
      "c": 0,
      "P": 12.159497276698373,
      "omega": 0.4384334731056449,
      "expectedShift": 0,
      "axial": 0,
      "translation": 0,
      "lines": 0,
      "offlines": 3.089788710876626e-13,
      "invariant": 1.5461668755022314e-11,
      "recurrence": 3.673465272716163e-11,
      "strong": [
        {
          "k": 2,
          "omega": 1.4718948349039245,
          "amplitude": 0.8885790183142482
        },
        {
          "k": 3,
          "omega": 1.9886255158030643,
          "amplitude": 0.12291923477803458
        },
        {
          "k": 4,
          "omega": 2.5053561967022038,
          "amplitude": 0.06808522404998239
        }
      ]
    },
    {
      "name": "equal",
      "N": 2048,
      "c": 0.25,
      "P": 12.159497276698373,
      "omega": 0.4384334731056449,
      "expectedShift": 0.35,
      "axial": 1.744787647695034e-11,
      "translation": 8.9129981426561e-10,
      "lines": 4.203575681438385e-10,
      "offlines": 3.550775630590161e-11,
      "invariant": 2.939905790301609e-11,
      "recurrence": 3.670058539548819e-11,
      "strong": [
        {
          "k": 2,
          "omega": 1.8218948349039246,
          "amplitude": 0.8885790183142482
        },
        {
          "k": 3,
          "omega": 2.338625515803064,
          "amplitude": 0.12291923477803458
        },
        {
          "k": 4,
          "omega": 2.855356196702204,
          "amplitude": 0.06808522404998239
        }
      ]
    },
    {
      "name": "equal",
      "N": 2048,
      "c": 0.6,
      "P": 12.159497276698373,
      "omega": 0.4384334731056449,
      "expectedShift": 0.84,
      "axial": 3.05829805924418e-11,
      "translation": 3.919348719000451e-9,
      "lines": 1.8488057386931905e-9,
      "offlines": 1.5629840904047666e-10,
      "invariant": 6.250887267407488e-11,
      "recurrence": 3.670793362728264e-11,
      "strong": [
        {
          "k": 2,
          "omega": 2.3118948349039243,
          "amplitude": 0.8885790183142482
        },
        {
          "k": 3,
          "omega": 2.8286255158030644,
          "amplitude": 0.12291923477803458
        },
        {
          "k": 4,
          "omega": 3.3453561967022036,
          "amplitude": 0.06808522404998239
        }
      ]
    },
    {
      "name": "equal",
      "N": 4096,
      "c": 0,
      "P": 12.159497276698373,
      "omega": 0.4384334731110729,
      "expectedShift": 0,
      "axial": 0,
      "translation": 0,
      "lines": 0,
      "offlines": 2.896367978394185e-14,
      "invariant": 9.524845600067799e-13,
      "recurrence": 1.9620704290000045e-12,
      "strong": [
        {
          "k": 2,
          "omega": 1.4718948349093524,
          "amplitude": 0.8885790183158332
        },
        {
          "k": 3,
          "omega": 1.9886255158084922,
          "amplitude": 0.12291923477708333
        },
        {
          "k": 4,
          "omega": 2.505356196707632,
          "amplitude": 0.06808522404913539
        }
      ]
    },
    {
      "name": "equal",
      "N": 4096,
      "c": 0.25,
      "P": 12.159497276698373,
      "omega": 0.4384334731110729,
      "expectedShift": 0.35,
      "axial": 1.0442757769624222e-12,
      "translation": 5.5512979984037617e-11,
      "lines": 2.620728411781947e-11,
      "offlines": 2.1892214709516144e-12,
      "invariant": 1.7732865666954015e-12,
      "recurrence": 1.956034831466091e-12,
      "strong": [
        {
          "k": 2,
          "omega": 1.8218948349093522,
          "amplitude": 0.8885790183158332
        },
        {
          "k": 3,
          "omega": 2.3386255158084923,
          "amplitude": 0.12291923477708333
        },
        {
          "k": 4,
          "omega": 2.855356196707632,
          "amplitude": 0.06808522404913539
        }
      ]
    },
    {
      "name": "equal",
      "N": 4096,
      "c": 0.6,
      "P": 12.159497276698373,
      "omega": 0.4384334731110729,
      "expectedShift": 0.84,
      "axial": 1.8521295608309174e-12,
      "translation": 2.4449462087521965e-10,
      "lines": 1.153761829248585e-10,
      "offlines": 9.724959804906286e-12,
      "invariant": 3.2677692575524735e-12,
      "recurrence": 2.08223758617061e-12,
      "strong": [
        {
          "k": 2,
          "omega": 2.3118948349093524,
          "amplitude": 0.8885790183158332
        },
        {
          "k": 3,
          "omega": 2.828625515808492,
          "amplitude": 0.12291923477708333
        },
        {
          "k": 4,
          "omega": 3.3453561967076317,
          "amplitude": 0.06808522404913539
        }
      ]
    },
    {
      "name": "power",
      "N": 2048,
      "c": 0,
      "P": 12.925303229056984,
      "omega": -0.45760917896623676,
      "expectedShift": 0,
      "axial": 0,
      "translation": 0,
      "lines": 0,
      "offlines": 6.458034619085315e-13,
      "invariant": 5.53055049334133e-11,
      "recurrence": 5.652867043941951e-11,
      "strong": [
        {
          "k": 4,
          "omega": 1.4868512939005187,
          "amplitude": 0.8526144404921147
        },
        {
          "k": 5,
          "omega": 1.9729664121172075,
          "amplitude": 0.13715293699076844
        },
        {
          "k": 6,
          "omega": 2.4590815303338966,
          "amplitude": 0.09160604561448536
        }
      ]
    },
    {
      "name": "power",
      "N": 2048,
      "c": 0.25,
      "P": 12.925303229056984,
      "omega": -0.45760917896623676,
      "expectedShift": 0.35,
      "axial": 4.2910591746547766e-11,
      "translation": 1.2877204643209855e-9,
      "lines": 5.80672018092955e-10,
      "offlines": 4.98115772047616e-11,
      "invariant": 4.704018858221853e-11,
      "recurrence": 5.667235946064469e-11,
      "strong": [
        {
          "k": 4,
          "omega": 1.8368512939005188,
          "amplitude": 0.8526144404921147
        },
        {
          "k": 5,
          "omega": 2.3229664121172076,
          "amplitude": 0.13715293699076844
        },
        {
          "k": 6,
          "omega": 2.8090815303338967,
          "amplitude": 0.09160604561448536
        }
      ]
    },
    {
      "name": "power",
      "N": 2048,
      "c": 0.6,
      "P": 12.925303229056984,
      "omega": -0.45760917896623676,
      "expectedShift": 0.84,
      "axial": 5.6685434124403855e-11,
      "translation": 5.59316940993243e-9,
      "lines": 2.526123788937603e-9,
      "offlines": 2.169890722698836e-10,
      "invariant": 9.51070495040209e-11,
      "recurrence": 5.652304256317185e-11,
      "strong": [
        {
          "k": 4,
          "omega": 2.3268512939005186,
          "amplitude": 0.8526144404921147
        },
        {
          "k": 5,
          "omega": 2.8129664121172073,
          "amplitude": 0.13715293699076844
        },
        {
          "k": 6,
          "omega": 3.2990815303338965,
          "amplitude": 0.09160604561448536
        }
      ]
    },
    {
      "name": "power",
      "N": 4096,
      "c": 0,
      "P": 12.925303229056984,
      "omega": -0.4576091789585684,
      "expectedShift": 0,
      "axial": 0,
      "translation": 0,
      "lines": 0,
      "offlines": 4.19868167891587e-14,
      "invariant": 3.447340107194081e-12,
      "recurrence": 3.5576390504280672e-12,
      "strong": [
        {
          "k": 4,
          "omega": 1.486851293908187,
          "amplitude": 0.8526144404939908
        },
        {
          "k": 5,
          "omega": 1.9729664121248758,
          "amplitude": 0.1371529369894979
        },
        {
          "k": 6,
          "omega": 2.4590815303415647,
          "amplitude": 0.09160604561334786
        }
      ]
    },
    {
      "name": "power",
      "N": 4096,
      "c": 0.25,
      "P": 12.925303229056984,
      "omega": -0.4576091789585684,
      "expectedShift": 0.35,
      "axial": 2.733396842202751e-12,
      "translation": 8.03180186249186e-11,
      "lines": 3.620203519476813e-11,
      "offlines": 3.100520066073197e-12,
      "invariant": 2.854385670005887e-12,
      "recurrence": 3.609762846441797e-12,
      "strong": [
        {
          "k": 4,
          "omega": 1.836851293908187,
          "amplitude": 0.8526144404939908
        },
        {
          "k": 5,
          "omega": 2.3229664121248756,
          "amplitude": 0.1371529369894979
        },
        {
          "k": 6,
          "omega": 2.809081530341565,
          "amplitude": 0.09160604561334786
        }
      ]
    },
    {
      "name": "power",
      "N": 4096,
      "c": 0.6,
      "P": 12.925303229056984,
      "omega": -0.4576091789585684,
      "expectedShift": 0.84,
      "axial": 3.586964059110187e-12,
      "translation": 3.4966095964270517e-10,
      "lines": 1.578896856921232e-10,
      "offlines": 1.355468690728711e-11,
      "invariant": 5.040469451602599e-12,
      "recurrence": 3.6163245571291836e-12,
      "strong": [
        {
          "k": 4,
          "omega": 2.326851293908187,
          "amplitude": 0.8526144404939908
        },
        {
          "k": 5,
          "omega": 2.812966412124876,
          "amplitude": 0.1371529369894979
        },
        {
          "k": 6,
          "omega": 3.2990815303415646,
          "amplitude": 0.09160604561334786
        }
      ]
    },
    {
      "name": "random",
      "N": 2048,
      "c": 0,
      "P": 10.763239190344722,
      "omega": 0.3459183645078383,
      "expectedShift": 0,
      "axial": 0,
      "translation": 0,
      "lines": 0,
      "offlines": 3.3714460504784267e-13,
      "invariant": 1.1764566562723259e-11,
      "recurrence": 3.1344936892539136e-11,
      "strong": [
        {
          "k": 2,
          "omega": 1.5134452021193232,
          "amplitude": 0.9000067692106143
        },
        {
          "k": 3,
          "omega": 2.0972086209250658,
          "amplitude": 0.1174562731173223
        },
        {
          "k": 4,
          "omega": 2.680972039730808,
          "amplitude": 0.0601665020372515
        }
      ]
    },
    {
      "name": "random",
      "N": 2048,
      "c": 0.25,
      "P": 10.763239190344722,
      "omega": 0.3459183645078383,
      "expectedShift": 0.35,
      "axial": 1.256278414629719e-11,
      "translation": 5.336523519389426e-10,
      "lines": 2.5531361027082987e-10,
      "offlines": 2.1478779481919e-11,
      "invariant": 2.133076838374286e-11,
      "recurrence": 3.1345242084456504e-11,
      "strong": [
        {
          "k": 2,
          "omega": 1.863445202119323,
          "amplitude": 0.9000067692106143
        },
        {
          "k": 3,
          "omega": 2.447208620925066,
          "amplitude": 0.1174562731173223
        },
        {
          "k": 4,
          "omega": 3.030972039730808,
          "amplitude": 0.0601665020372515
        }
      ]
    },
    {
      "name": "random",
      "N": 2048,
      "c": 0.6,
      "P": 10.763239190344722,
      "omega": 0.3459183645078383,
      "expectedShift": 0.84,
      "axial": 2.1422974505469483e-11,
      "translation": 2.3138772686861108e-9,
      "lines": 1.1065192520153474e-9,
      "offlines": 9.309894511342943e-11,
      "invariant": 3.934791413644549e-11,
      "recurrence": 3.1254571285929594e-11,
      "strong": [
        {
          "k": 2,
          "omega": 2.3534452021193233,
          "amplitude": 0.9000067692106143
        },
        {
          "k": 3,
          "omega": 2.9372086209250656,
          "amplitude": 0.1174562731173223
        },
        {
          "k": 4,
          "omega": 3.520972039730808,
          "amplitude": 0.0601665020372515
        }
      ]
    },
    {
      "name": "random",
      "N": 4096,
      "c": 0,
      "P": 10.763239190344722,
      "omega": 0.3459183645117228,
      "expectedShift": 0,
      "axial": 0,
      "translation": 0,
      "lines": 0,
      "offlines": 2.126237296462988e-14,
      "invariant": 7.36520351209743e-13,
      "recurrence": 1.8946060161882884e-12,
      "strong": [
        {
          "k": 2,
          "omega": 1.5134452021232077,
          "amplitude": 0.9000067692116702
        },
        {
          "k": 3,
          "omega": 2.09720862092895,
          "amplitude": 0.11745627311659125
        },
        {
          "k": 4,
          "omega": 2.6809720397346926,
          "amplitude": 0.06016650203660655
        }
      ]
    },
    {
      "name": "random",
      "N": 4096,
      "c": 0.25,
      "P": 10.763239190344722,
      "omega": 0.3459183645117228,
      "expectedShift": 0.35,
      "axial": 7.736589147100403e-13,
      "translation": 3.3439471563215286e-11,
      "lines": 1.5992567217351403e-11,
      "offlines": 1.3447730036395505e-12,
      "invariant": 1.2996268745365472e-12,
      "recurrence": 1.904334021458545e-12,
      "strong": [
        {
          "k": 2,
          "omega": 1.8634452021232075,
          "amplitude": 0.9000067692116702
        },
        {
          "k": 3,
          "omega": 2.4472086209289503,
          "amplitude": 0.11745627311659125
        },
        {
          "k": 4,
          "omega": 3.0309720397346926,
          "amplitude": 0.06016650203660655
        }
      ]
    },
    {
      "name": "random",
      "N": 4096,
      "c": 0.6,
      "P": 10.763239190344722,
      "omega": 0.3459183645117228,
      "expectedShift": 0.84,
      "axial": 1.3442580382161395e-12,
      "translation": 1.4476530272349303e-10,
      "lines": 6.919825339938495e-11,
      "offlines": 5.822773642202112e-12,
      "invariant": 2.2146436804055304e-12,
      "recurrence": 1.902593857447228e-12,
      "strong": [
        {
          "k": 2,
          "omega": 2.3534452021232077,
          "amplitude": 0.9000067692116702
        },
        {
          "k": 3,
          "omega": 2.93720862092895,
          "amplitude": 0.11745627311659125
        },
        {
          "k": 4,
          "omega": 3.5209720397346924,
          "amplitude": 0.06016650203660655
        }
      ]
    }
  ]
}
```
