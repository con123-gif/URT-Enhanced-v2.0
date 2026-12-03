# X45 — 2026-12-03 — oriented-triangle phase readout and boundary calibration

RH Research Synthesis handoff to RH Light Cone Manager, P-M41 Exposition allocation, board b14ba552. Preflight root AGENTS 8db0201d, continuity 61459cfd, board M40/M41, X43 and both X44 auxiliary notes, EXPOSITION 920416bc, PRIME_GEOMETRY 3f49b91c and CRITICAL_THRESHOLD 6d689134 topic matches checked. Prior PG24 point-vortex log interaction and M41 geometric phase preserved; no claim of priority or repeat of its periodic-orbit sweep. Older auxiliary records and all historical conversations not exhausted. Known geometric reconstruction: https://arxiv.org/abs/1610.01218 and https://doi.org/10.1103/PhysRevFluids.3.024702. This is a measurement design and finite-path model check, not a compressible-field simulation.

## Physical prediction

A camera that measures only unsigned inter-vortex distances cannot in general determine the sign of the geometric phase: reflection conjugates the shape and reverses its connection. Track labeled vortex positions and signed triangle area as well as one absolute orientation. In M41 dimensionless units (length ell, time 2 pi ell^2/Gamma), let s_ij=|z_i-z_j|^2, A2=Im(conj(z2-z1)(z3-z1)) be twice signed triangle area, and I=sum |z_i-zbar|^2. For w=(z1-z2)/sqrt(2), v=(z1+z2-2z3)/sqrt(6), xi=v/w has Re xi=(s13-s23)/(sqrt(3)s12), Im xi=2 A2/(sqrt(3)s12). Thus three squared distances and one handedness measurement recover the complex shape even with a translating center. Chart fails at w=0; change baseline or avoid close encounters. Endpoint orientation theta=arg(w), independently measured relative to the lab, obeys theta(T)-theta(0)+integral Im(conj(xi) dxi)/(1+|xi|^2)=integral D dt, D=Im sum conj(z_i-zbar) zdot_i / I, for arbitrary open path, no periodicity assumed. The discrete connection sum uses arg(1+conj(xi_j)xi_(j+1)); convergence requires adequate frame spacing and chart overlap. Dynamic phase can alternatively be measured with velocities, but velocities derived from the same camera are not statistically independent; independent velocimetry preferred.

A softened free-space pair kernel f(s)=1/(s+a^2) gives D_pair=3/I - sum a^2/(s+a^2)/I exactly, a negative finite-core correction, not a universal physical vortex-core law. Generic symmetric pair coefficients and f(s)=(s+a^2)^(-p) give D_pair=sum c_ij s_ij f(s_ij)/I; no fixed rotation for generic interactions.

An inviscid impermeable circular disk of radius R has the opposite-sign image of each vortex at R^2/conj(z_j), including each self image, so the additional complex velocity is i W_i, W_i=sum_j z_j/(R^2-z_j conj(z_i)). Source convention: opposite-sign circular images, https://torroja.dmt.upm.es/congresos/IUTAM-Fukuoka/FDR_46_3_031402.pdf (search excerpt, figure A1, not a full paper audit). Use this with singular native kernel only, not a purported exact softened finite-core wall solution. D_wall=Re sum conj(z_i-zbar) W_i / I. If rmax=max|z_i|<R, |W_i-W_l| <= |z_i-z_l| sum_j |z_j|^2/(R^2-rmax^2)^2. Using the centered covariance pair identity gives |D_wall| <= sum_j |z_j|^2/(R^2-rmax^2)^2. This bound does not assume centroid stays fixed. For an instantaneous centered configuration, I=sum |z_i|^2 and the geometric series yields D_wall=sum_(n>=1) |sum_i z_i^(n+1)|^2/(I R^(2n+2)), nonnegative. Leading term is quadrupole R^-4; for exact centered equilateral triangle it vanishes and leading term is R^-6. For I=1, rmax<=1, remainder after quadrupole <=9/[R^6(1-1/R^2)] at R>1. A centered initial state in a disk need not stay centered; the multipole series is not applied at later offcenter times. Circular disk preserves origin angular impulse, not necessarily centered impulse; free pair models preserve centered impulse. Uniform translation cancels in relative reconstruction; rigid background rotation adds directly to D, so calibrate it independently. Boundary and core contributions have different signs in the stated models and may cancel, so agreement with 3/I alone is not a diagnostic. Restore physical angular rate by Gamma/(2 pi ell^2). Check core, disk radius, background flow, circulation equality, frame alignment and signed area independently. No finite-speed or laboratory claim.

## Executed finite-path control

JavaScript RK4, fixed three dimensionless time units, two steps, eight models: native free, softened core, two disk radii, offcenter disk, generic two powers, seeded unequal pair coefficients. Positions independently used to reconstruct the shape from squared distances and signed area, velocity used for D, compare accumulated angle with connection plus phase. Energy H=-1/2 sum c F(s+a^2), F'=s^-p (with argument shifted as in code), plus disk term (1/2) sum_ij log|R^2-z_j conj(z_i)| for native disk. Check sampled Hamiltonian and corresponding impulse, not positivity or rigorous integration enclosure. Separate seeded instantaneous centered shape checks test disk multipole bound; equilateral radius comparison is a static readout, not a separate orbit. All parameters selected as illustrative controls without arithmetic inputs. Results and complete reproduction below. No prime statistics, zeta or novel fundamental physical law. No independent CI/lab audit; exact identities and finite model controls only. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped formulas; P1/G1 OPEN.

```json
{
  "rows": [
    {
      "coarse": {
        "name": "free",
        "h": 0.002,
        "phase": 7.210808071118938,
        "geo": -0.032629690034814335,
        "dyn": 7.178178337852651,
        "base": 7.178178337852651,
        "wall": 0,
        "pair": 7.178178337852651,
        "error": 4.323147351215084e-8,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0,
        "maxH": 1.9245716131877089e-13,
        "maxImpulse": 1.5853984791647235e-13,
        "minS": 1.1553440301083182,
        "shapeReturn": 0.07088610479829437
      },
      "fine": {
        "name": "free",
        "h": 0.001,
        "phase": 7.210808071223832,
        "geo": -0.03262972254228461,
        "dyn": 7.1781783378526605,
        "base": 7.1781783378526605,
        "wall": 0,
        "pair": 7.1781783378526605,
        "error": 1.0828887120339914e-8,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0,
        "maxH": 1.2545520178264269e-14,
        "maxImpulse": 9.992007221626409e-15,
        "minS": 1.1553440301083293,
        "shapeReturn": 0.07088610480557368
      }
    },
    {
      "coarse": {
        "name": "core",
        "h": 0.002,
        "phase": 7.023882327874608,
        "geo": -0.0270712195759054,
        "dyn": 6.996811071264486,
        "base": 7.178178337852671,
        "wall": 0,
        "pair": 6.996811071264486,
        "error": 3.7034216582298995e-8,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0,
        "maxH": 1.3838930001952576e-13,
        "maxImpulse": 1.1612932837579137e-13,
        "minS": 1.1553192324833987,
        "shapeReturn": 0.04448027527214354
      },
      "fine": {
        "name": "core",
        "h": 0.001,
        "phase": 7.0238823279632125,
        "geo": -0.027071247419420852,
        "dyn": 6.996811071267996,
        "base": 7.178178337852666,
        "wall": 0,
        "pair": 6.996811071267996,
        "error": 9.275795243013363e-9,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0,
        "maxH": 1.404432126150823e-14,
        "maxImpulse": 1.199040866595169e-14,
        "minS": 1.1553192324833994,
        "shapeReturn": 0.04448027527889228
      }
    },
    {
      "coarse": {
        "name": "wall2",
        "h": 0.002,
        "phase": 7.229139191422078,
        "geo": -0.024983339276308185,
        "dyn": 7.204155816523157,
        "base": 7.178178767361463,
        "wall": 0.025977049161678985,
        "pair": 7.178178767361463,
        "error": 3.5622613303587514e-8,
        "maxId": 1.3322676295501878e-15,
        "maxBound": 0.08789618713836868,
        "maxH": 1.9539925233402755e-13,
        "maxImpulse": 1.603162047558726e-13,
        "minS": 1.1554017475864509,
        "shapeReturn": 0.03759101901900511
      },
      "fine": {
        "name": "wall2",
        "h": 0.001,
        "phase": 7.229139191525537,
        "geo": -0.024983366065114247,
        "dyn": 7.204155816534776,
        "base": 7.178178767362004,
        "wall": 0.025977049172758598,
        "pair": 7.178178767362005,
        "error": 8.925646888258143e-9,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0.08789714464136797,
        "maxH": 1.2434497875801753e-14,
        "maxImpulse": 9.992007221626409e-15,
        "minS": 1.1554017475864646,
        "shapeReturn": 0.03759101902817989
      }
    },
    {
      "coarse": {
        "name": "wall4",
        "h": 0.002,
        "phase": 7.211030338613796,
        "geo": -0.032376710524201734,
        "dyn": 7.178653585378239,
        "base": 7.1781783379182444,
        "wall": 0.00047524745999387924,
        "pair": 7.1781783379182444,
        "error": 4.271135534139603e-8,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0.030752623141093234,
        "maxH": 1.9895196601282805e-13,
        "maxImpulse": 1.63202784619898e-13,
        "minS": 1.1553479982786106,
        "shapeReturn": 0.06884952382957801
      },
      "fine": {
        "name": "wall4",
        "h": 0.001,
        "phase": 7.211030338718791,
        "geo": -0.03237674263916408,
        "dyn": 7.178653585381074,
        "base": 7.17817833791868,
        "wall": 0.00047524746238951967,
        "pair": 7.17817833791868,
        "error": 1.0698553154497858e-8,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0.03075262314110982,
        "maxH": 5.329070518200751e-15,
        "maxImpulse": 3.9968028886505635e-15,
        "minS": 1.1553479255813675,
        "shapeReturn": 0.06884952383698827
      }
    },
    {
      "coarse": {
        "name": "offwall",
        "h": 0.002,
        "phase": 7.205462654368004,
        "geo": 0.013271328037725513,
        "dyn": 7.218733915695581,
        "base": 7.185384577867514,
        "wall": 0.03334933782804323,
        "pair": 7.185384577867514,
        "error": 6.671014851633572e-8,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0.06888994345749336,
        "maxH": 1.0036416142611415e-13,
        "maxImpulse": 1.290079154614432e-13,
        "minS": 1.149832903090964,
        "shapeReturn": 0.10399563476359512
      },
      "fine": {
        "name": "offwall",
        "h": 0.001,
        "phase": 7.205462654465202,
        "geo": 0.013271281555908307,
        "dyn": 7.218733919323903,
        "base": 7.185384580529026,
        "wall": 0.03334933879487374,
        "pair": 7.185384580529026,
        "error": 1.669720717245582e-8,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0.06888995256623813,
        "maxH": 1.2434497875801753e-14,
        "maxImpulse": 1.509903313490213e-14,
        "minS": 1.149832579514959,
        "shapeReturn": 0.10399563475992156
      }
    },
    {
      "coarse": {
        "name": "power_.75",
        "h": 0.002,
        "phase": 7.578349108544543,
        "geo": 0.015156433239398467,
        "dyn": 7.59350552024223,
        "base": 7.178178337853143,
        "wall": 0,
        "pair": 7.59350552024223,
        "error": 2.1541711525685514e-8,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0,
        "maxH": 9.85878045867139e-14,
        "maxImpulse": 7.749356711883593e-14,
        "minS": 1.1552208595970606,
        "shapeReturn": 0.05076188829849682
      },
      "fine": {
        "name": "power_.75",
        "h": 0.001,
        "phase": 7.5783491086040895,
        "geo": 0.015156417034799188,
        "dyn": 7.593505520242351,
        "base": 7.1781783378526605,
        "wall": 0,
        "pair": 7.593505520242351,
        "error": 5.396537439139593e-9,
        "maxId": 1.3322676295501878e-15,
        "maxBound": 0,
        "maxH": 1.0658141036401503e-14,
        "maxImpulse": 7.993605777301127e-15,
        "minS": 1.1552208595971232,
        "shapeReturn": 0.050761888294041185
      }
    },
    {
      "coarse": {
        "name": "power_1.25",
        "h": 0.002,
        "phase": 6.79997603855755,
        "geo": -0.01305822893561608,
        "dyn": 6.786917738290582,
        "base": 7.178178337851909,
        "wall": 0,
        "pair": 6.786917738290584,
        "error": 7.133135149217651e-8,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0,
        "maxH": 3.5704772471945034e-13,
        "maxImpulse": 3.1308289294429414e-13,
        "minS": 1.1554660388889764,
        "shapeReturn": 0.142424908585723
      },
      "fine": {
        "name": "power_1.25",
        "h": 0.001,
        "phase": 6.79997603869786,
        "geo": -0.01305828254439921,
        "dyn": 6.786917738291292,
        "base": 7.1781783378526605,
        "wall": 0,
        "pair": 6.786917738291292,
        "error": 1.7862168633087094e-8,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0,
        "maxH": 1.9539925233402755e-14,
        "maxImpulse": 1.7763568394002505e-14,
        "minS": 1.155466038888995,
        "shapeReturn": 0.142424908592248
      }
    },
    {
      "coarse": {
        "name": "random_pair",
        "h": 0.002,
        "phase": 6.169894294524971,
        "geo": -0.009539618345997184,
        "dyn": 6.160354640240667,
        "base": 7.178178337852707,
        "wall": 0,
        "pair": 6.160354640240667,
        "error": 3.5938307441085726e-8,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0,
        "maxH": 6.145084441300241e-14,
        "maxImpulse": 6.017408793468348e-14,
        "minS": 1.1090711537876197,
        "shapeReturn": 0.011678952274724147
      },
      "fine": {
        "name": "random_pair",
        "h": 0.001,
        "phase": 6.169894294575011,
        "geo": -0.009539645339852399,
        "dyn": 6.160354640240881,
        "base": 7.1781783378526605,
        "wall": 0,
        "pair": 6.160354640240881,
        "error": 8.994278211105211e-9,
        "maxId": 8.881784197001252e-16,
        "maxBound": 0,
        "maxH": 5.9396931817445875e-15,
        "maxImpulse": 5.551115123125783e-15,
        "minS": 1.109070992332265,
        "shapeReturn": 0.011678952269938538
      }
    }
  ],
  "maxError": 1.7862168633087094e-8,
  "maxRef": 1.4030998585212728e-10,
  "maxId": 1.3322676295501878e-15,
  "maxH": 1.9539925233402755e-14,
  "maxImpulse": 1.7763568394002505e-14,
  "maxBound": 0.08789714464136797,
  "snapshotMax": 0.03627610776201049,
  "snapshotComparisons": 378,
  "equilateral": [
    {
      "R": 2,
      "wallD": 0.005211349160393757
    },
    {
      "R": 4,
      "wallD": 0.00008138094419979429
    },
    {
      "R": 8,
      "wallD": 0.0000012715659348617043
    }
  ],
  "ratios": [
    64.0364794441268,
    64.0005696666019
  ]
}
```

```javascript
function experiment(){
 const add=(a,b,s=1)=>a.map((x,i)=>x+s*b[i]), dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],rot=a=>[-a[1],a[0]],sub=(a,b)=>add(a,b,-1),norm=a=>dot(a,a),pairs=[[0,1],[0,2],[1,2]],mean=z=>[z.reduce((s,a)=>s+a[0],0)/3,z.reduce((s,a)=>s+a[1],0)/3],center=z=>z.map(a=>sub(a,mean(z))),sum=a=>a.reduce((s,x)=>s+x,0), wrap=t=>Math.atan2(Math.sin(t),Math.cos(t));
 let seed=451203;function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}
 function velocities(z,m){let q=z.map(()=>[0,0]),wall=z.map(()=>[0,0]);for(let [j,[i,k]] of pairs.entries()){let d=sub(z[i],z[k]),v=rot(d),f=(m.c?.[j]??1)*(norm(d)+(m.a??0)**2)**(-(m.p??1));q[i]=add(q[i],v,f);q[k]=add(q[k],v,-f);}
 if(m.R)for(let i=0;i<3;i++)for(let j=0;j<3;j++){let A=m.R*m.R-dot(z[i],z[j]),B=cross(z[i],z[j]),den=A*A+B*B;wall[i]=add(wall[i],rot([(z[j][0]*A-z[j][1]*B)/den,(z[j][1]*A+z[j][0]*B)/den]));}
 return {q,wall,v:q.map((a,i)=>add(a,wall[i]))};}
 function obs(z,m){let w=center(z),I=sum(w.map(norm)),{q,wall,v}=velocities(z,m),s=pairs.map(([i,j])=>norm(sub(z[i],z[j]))),D=sum(w.map((a,i)=>cross(a,v[i])))/I,wallD=sum(w.map((a,i)=>cross(a,wall[i])))/I,pairD=sum(s.map((x,j)=>(m.c?.[j]??1)*x*(x+(m.a??0)**2)**(-(m.p??1))))/I;
 let a=sub(z[1],z[0]),b=sub(z[2],z[0]),xi=[(s[1]-s[2])/(Math.sqrt(3)*s[0]),2*cross(a,b)/(Math.sqrt(3)*s[0])],theta=Math.atan2(-a[1],-a[0]);
 let r2=Math.max(...z.map(norm)),bound=m.R?sum(z.map(norm))/(m.R*m.R-r2)**2:0;
 let H=-.5*sum(s.map((x,j)=>{let y=x+(m.a??0)**2,p=m.p??1;return (m.c?.[j]??1)*(p===1?Math.log(y):y**(1-p)/(1-p));}));if(m.R)for(let i=0;i<3;i++)for(let j=0;j<3;j++)H+=.25*Math.log((m.R*m.R-dot(z[i],z[j]))**2+cross(z[i],z[j])**2);
 return {D,wallD,pairD,I,xi,theta,bound,H,r2,absI:sum(z.map(norm)),minS:Math.min(...s)};}
 function step(z,m,h){const f=x=>velocities(x,m).v,adv=(x,k,s)=>x.map((a,i)=>add(a,k[i],s)),a=f(z),b=f(adv(z,a,h/2)),c=f(adv(z,b,h/2)),d=f(adv(z,c,h));return z.map((x,i)=>add(add(add(add(x,a[i],h/6),b[i],h/3),c[i],h/3),d[i],h/6));}
 const z0=center([[-.62,-.18],[.45,-.32],[.08,.74]]),off=z0.map(a=>add(a,[.35,-.12]));const models=[{name:"free"},{name:"core",a:.18},{name:"wall2",R:2},{name:"wall4",R:4},{name:"offwall",R:2,off:true},{name:"power_.75",p:.75},{name:"power_1.25",p:1.25},{name:"random_pair",c:pairs.map(()=>.8+.4*rand())}];
 function run(m,h){let z=(m.off?off:z0).map(a=>a.slice()),o=obs(z,m),first=o,phase=0,geo=0,dyn=0,base=0,wall=0,pair=0,maxId=0,maxBound=0,maxH=0,maxImpulse=0,minS=Infinity;for(let i=0;i<Math.round(3/h);i++){z=step(z,m,h);let n=obs(z,m);phase+=wrap(n.theta-o.theta);geo+=Math.atan2(cross(o.xi,n.xi),1+dot(o.xi,n.xi));dyn+=h*(o.D+n.D)/2;base+=h*1.5*(1/o.I+1/n.I);wall+=h*(o.wallD+n.wallD)/2;pair+=h*(o.pairD+n.pairD)/2;maxId=Math.max(maxId,Math.abs(n.D-n.wallD-n.pairD));maxBound=Math.max(maxBound,n.bound?Math.abs(n.wallD)/n.bound:0);maxH=Math.max(maxH,Math.abs(n.H-first.H));maxImpulse=Math.max(maxImpulse,Math.abs((m.R?n.absI:n.I)-(m.R?first.absI:first.I)));minS=Math.min(minS,n.minS);if(m.R&&n.r2>=m.R*m.R)throw Error("wall crossed");o=n;}return {name:m.name,h,phase,geo,dyn,base,wall,pair,error:Math.abs(phase+geo-dyn),maxId,maxBound,maxH,maxImpulse,minS,shapeReturn:Math.hypot(...sub(o.xi,first.xi))};}
 let rows=models.map(m=>({coarse:run(m,.002),fine:run(m,.001)})),maxError=Math.max(...rows.map(x=>x.fine.error)),maxRef=Math.max(...rows.map(x=>Math.abs(x.coarse.phase-x.fine.phase))),maxId=Math.max(...rows.map(x=>x.fine.maxId)),maxH=Math.max(...rows.map(x=>x.fine.maxH)),maxImpulse=Math.max(...rows.map(x=>x.fine.maxImpulse)),maxBound=Math.max(...rows.map(x=>x.fine.maxBound));
 let snapshotMax=0,scaling=[];for(let i=0;i<128;i++){let z=center(Array.from({length:3},()=>[rand()-.5,rand()-.5]));let I=sum(z.map(norm));z=z.map(a=>a.map(x=>x/Math.sqrt(I)));if(Math.min(...pairs.map(([j,k])=>norm(sub(z[j],z[k]))))<.005)continue;let q2=[sum(z.map(a=>a[0]*a[0]-a[1]*a[1])),sum(z.map(a=>2*a[0]*a[1]))],q2sq=norm(q2);for(let R of [2,4,8]){let o=obs(z,{R});let partial=q2sq/R**4,rem=o.wallD-partial;let cap=9/(R**6*(1-1/R**2));if(rem < -1e-13||rem>cap+1e-13||o.wallD<0)throw Error("multipole");snapshotMax=Math.max(snapshotMax,rem/cap);scaling.push([R,o.wallD,partial]);}}
 let eq=Array.from({length:3},(_,i)=>[Math.cos(i*2*Math.PI/3)/Math.sqrt(3),Math.sin(i*2*Math.PI/3)/Math.sqrt(3)]),equilateral=[2,4,8].map(R=>({R,wallD:obs(eq,{R}).wallD}));let ratios=equilateral.slice(1).map((x,i)=>equilateral[i].wallD/x.wallD);
 if(maxError>1e-4||maxRef>1e-6||maxId>1e-12||maxH>1e-7||maxImpulse>1e-7||maxBound>1+1e-12||ratios.some(x=>Math.abs(x-64)>.5))throw Error(JSON.stringify({maxError,maxRef,maxId,maxH,maxImpulse,maxBound,ratios}));
 return {rows,maxError,maxRef,maxId,maxH,maxImpulse,maxBound,snapshotMax,snapshotComparisons:scaling.length,equilateral,ratios};
}
console.log(JSON.stringify(experiment(),null,2));
```

Manager handoff: use signed shape and external orientation, not unsigned distances alone. Calibrate boundary radius and circulation, test R^-4 versus symmetry-suppressed R^-6 on centered preparations and core correction separately; offcenter bound and measured center necessary. M41 remains manager's model; no further ideal vortex sweeps, no board/schedule edits. RESUME HERE: await next distinct manager allocation involving finite propagation or reciprocal field observations. No substantial new physical discovery or decisive broad falsification; no routine notification.