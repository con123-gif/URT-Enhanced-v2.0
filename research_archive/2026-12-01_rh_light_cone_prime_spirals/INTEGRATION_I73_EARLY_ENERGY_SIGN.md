# P-I73 — exact early-time energy-response sign reversal (2026-12-04)
Pending manager audit. Sources: root AGENTS a45bff80, current BOARD M73, manuscript blob 29132c7b04838742dfb3777a5ef0115f394ee40e, I72 INTEGRATION_I72_ENERGY_FLUX.md blob 3b7c7631829ac4c1824916e2498762043f68583e. I72 local energy balance accepted by manager, numerical transport not promoted. No arithmetic frequencies, prime or RH inputs. Historical retrieval incomplete. P1/G1 OPEN.

Continue I72 actual local energy experiment in the same open rotor chain, unit inertia and dimensionless energy J2/time sqrt(I/J2). V=sum_a V_a(theta), three-site contributions, e_i=p_i²/2+sum_{a contains i} V_a/3. Paired opposite kick h at c and fixed initial q,p; D_i(s)=[e_i(s;p+h e_c)+e_i(s;p-h e_c)-2 e_i(s;p)]/h². Exact D_i(0)=delta_ic; D_i'(0)=0 since derivative of e_i is linear in p. Let H_a=Hessian V_a, H=sum H_a, g=grad V. Kinetic second derivative is g_i²-p_i(Hp)_i; potential second derivative is p^T H_a p - grad V_a dot g. Taking paired differences gives the exact, finite-h identity
D_i''(0)=2[-delta_ic H_cc + sum_{a contains i} (H_a)_cc/3].
In particular D_out''(0)=4 H_cc/3 for the sum over all i != c, and D_c''(0)=-4 H_cc/3. Sum D_i''=0. This is independent of initial momentum and kick magnitude; it is not a long-time transport or velocity law. At unstable high-energy initial geometries H_cc<0, nearby sites can have negative excess and the central site can retain more than all injected energy, by redistributing stored background energy. A probability or passive nonnegative transport-kernel interpretation of finite-amplitude paired excess is thus false in this family. No violation of conservation; local absolute energies need not be negative. Local partition affects coefficients; the specified equal division is essential for the prediction. For a Gibbs ensemble E H_cc=E g_c²/t >=0 by integration by parts, so this deterministic counterexample does not imply negative initial outward *equilibrium averaged* response. Dimensional D'' in physical time multiplies by J2/I.

V_a=3-2 cos u-2 cos v+cos(u+v) or golden detuning d=phi adding d(2-cos u-cos v)/2, with A=2+d/2. Diagonal Hessian at three successive positions is [A cos u-cos(u+v), A(cos u+cos v), A cos v-cos(u+v)]. At all-zero bonds H_cc=6 (native), at all-pi bonds H_cc=-10 (native) for an interior site; exact outside acceleration +8 versus -40/3. Golden detuning also reverses sign; positive random triplet weights preserve all-pi negative curvature, while sextic V=(u-v)^2/2+(u^6+v^6)/4 has positive diagonal curvature everywhere. The all-pi state is deliberately prepared, stationary but unstable, not an equilibrium or an autonomous selected geometry. Physically measurable discriminator: calibrate diagonal stiffness with small static angle displacements, apply paired equal and opposite angular impulses at one site, measure early local calorimetric/elastic energy change and sign of the outward excess, with matched initial states. No fitted constants; preparation, amplitudes and time windows chosen by investigator. Reversal is not unique to critical coupling. This is ordinary Hamiltonian mechanics, no literature novelty claim or fundamental RH law.

Executed JavaScript tool runtime: 17 sites, c=8, four material families, four independently prepared states for each of flat/low-angle/inverted, two kick magnitudes, two time windows, timestep refinement at fine time; symmetric positive/negative physical times are numerical estimators cancelling odd terms, not an experimental requirement (forward prediction has O(s³) correction). Same initial states for plus, minus and base. Random material uses one fixed realization, not an ensemble; sextic at inverted angles has much higher stored energy, not a fixed-energy material comparison. Finite time smaller for stiff sextic. Sampled final total-energy error and conservation checks, not certified ODE error bounds. No lab, independent CI or manager replay. No new arithmetic mechanism. Next: distinguish energy-release signatures from coherent wave energy by calibrated stable prepared states; do not equate signed excess to a probability; avoid more unmotivated rotor sweeps.

Receipt:
```json
{
  "seed": 731205,
  "runs": 1728,
  "maxE": 1.2676676375278362e-9,
  "maxP": 2.55351295663786e-15,
  "maxSum": 2.0682282553252662e-9,
  "maxErr": 0.00025212095207660266,
  "maxRef": 6.09068955255411e-7,
  "rows": [
    {
      "kind": "critical",
      "preparation": "flat",
      "minOut": 7.999639729939019,
      "maxOut": 7.999646722340571,
      "maxCoarse": 0.00018015705410734384,
      "maxFine": 0.00004504051809206544
    },
    {
      "kind": "critical",
      "preparation": "low",
      "minOut": 7.946460990953064,
      "maxOut": 8.005757663580475,
      "maxCoarse": 0.0001810712602649422,
      "maxFine": 0.00004526903646446629
    },
    {
      "kind": "critical",
      "preparation": "inverted",
      "minOut": -13.328922628730307,
      "maxOut": -13.309890302595463,
      "maxCoarse": 0.0003186552934230631,
      "maxFine": 0.00007965174370678355
    },
    {
      "kind": "golden",
      "preparation": "flat",
      "minOut": 12.313889377511938,
      "maxOut": 12.31389881256047,
      "maxCoarse": 0.00028193106462505603,
      "maxFine": 0.00007048797802582705
    },
    {
      "kind": "golden",
      "preparation": "low",
      "minOut": 12.157147726629836,
      "maxOut": 12.310774995916148,
      "maxCoarse": 0.0002814556565107218,
      "maxFine": 0.00007036906948443705
    },
    {
      "kind": "golden",
      "preparation": "inverted",
      "minOut": -17.622387026960947,
      "maxOut": -17.58878776393481,
      "maxCoarse": 0.0004182084564881355,
      "maxFine": 0.00010453218361483585
    },
    {
      "kind": "sextic",
      "preparation": "flat",
      "minOut": 7.999647278479352,
      "maxOut": 7.999647278799133,
      "maxCoarse": 0.00017638308297174277,
      "maxFine": 0.00004409687293005504
    },
    {
      "kind": "sextic",
      "preparation": "low",
      "minOut": 7.999679922298871,
      "maxOut": 8.012278123888212,
      "maxCoarse": 0.00017757044093765398,
      "maxFine": 0.00004439374857496832
    },
    {
      "kind": "sextic",
      "preparation": "inverted",
      "minOut": 3719.724193413438,
      "maxOut": 4292.025016638944,
      "maxCoarse": 0.0010080988308759783,
      "maxFine": 0.00025212095207660266
    },
    {
      "kind": "random",
      "preparation": "flat",
      "minOut": 9.284297356768652,
      "maxOut": 9.284304642475682,
      "maxCoarse": 0.0002053040978989789,
      "maxFine": 0.00005132785025604803
    },
    {
      "kind": "random",
      "preparation": "low",
      "minOut": 9.132274156253684,
      "maxOut": 9.268190300691645,
      "maxCoarse": 0.00020198562827031716,
      "maxFine": 0.00005049815380799707
    },
    {
      "kind": "random",
      "preparation": "inverted",
      "minOut": -16.499306576989166,
      "maxOut": -16.47986826351181,
      "maxCoarse": 0.0003939978746723582,
      "maxFine": 0.00009848273734905616
    }
  ]
}
```
Reproduce (Node):
```javascript
function certificate(){
let seed=731205, rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const N=17,c=8,phi=(1+Math.sqrt(5))/2;
function V(kind,u,v){if(kind==="sextic")return [(u-v)**2/2+(u**6+v**6)/4,u-v+1.5*u**5,v-u+1.5*v**5,1+7.5*u**4,4+7.5*(u**4+v**4),1+7.5*v**4];let A=2+(kind==="golden"?phi/2:0),b=Math.cos(u+v);return [2*A-1-A*(Math.cos(u)+Math.cos(v))+b,A*Math.sin(u)-Math.sin(u+v),A*Math.sin(v)-Math.sin(u+v),A*Math.cos(u)-b,A*(Math.cos(u)+Math.cos(v)),A*Math.cos(v)-b]}
function calc(kind,w,q,p){let g=new Float64Array(N),e=p.map(x=>x*x/2);for(let a=0;a<N-2;a++){let [U,u,v]=V(kind,q[a+1]-q[a],q[a+2]-q[a+1]);g[a]-=w[a]*u;g[a+1]+=w[a]*(u-v);g[a+2]+=w[a]*v;for(let i=a;i<a+3;i++)e[i]+=w[a]*U/3}return {g,e}}
let runs=0,maxE=0,maxP=0,maxSum=0,maxErr=0,maxRef=0,rows=[];
const sum=a=>a.reduce((s,x)=>s+x,0), absmax=a=>Math.max(...a.map(Math.abs));
function evolve(kind,w,q,p,kick,T,n){runs++;q=q.slice();p=p.slice();p[c]+=kick;let {g,e}=calc(kind,w,q,p),E=sum(e),P=sum(p),dt=T/n;for(let j=0;j<n;j++){for(let i=0;i<N;i++){p[i]-=dt*g[i]/2;q[i]+=dt*p[i]}g=calc(kind,w,q,p).g;for(let i=0;i<N;i++)p[i]-=dt*g[i]/2}e=calc(kind,w,q,p).e;maxE=Math.max(maxE,Math.abs(sum(e)-E)/Math.max(1,Math.abs(E)));maxP=Math.max(maxP,Math.abs(sum(p)-P));return e}
function curvature(kind,w,q){let pred=new Float64Array(N),H=0;for(let a=c-2;a<=c;a++){let z=w[a]*V(kind,q[a+1]-q[a],q[a+2]-q[a+1])[3+c-a];H+=z;for(let j=a;j<a+3;j++)pred[j]+=2*z/3}pred[c]-=2*H;return pred}
function observed(kind,w,q,p,h,T,n){let D=new Float64Array(N);for(let sign of [-1,1]){let plus=evolve(kind,w,q,p,h,sign*T,n),minus=evolve(kind,w,q,p,-h,sign*T,n),base=evolve(kind,w,q,p,0,sign*T,n);for(let i=0;i<N;i++)D[i]+=(plus[i]+minus[i]-2*base[i])/(h*h)}maxSum=Math.max(maxSum,Math.abs(sum(D)-2));D[c]-=2;return D.map(x=>x/(T*T))}
for(let kind of ["critical","golden","sextic","random"]){let w=Array.from({length:N-2},()=>kind==="random"?.5+rng():1),s=sum(w)/(N-2);w=w.map(x=>x/s);
for(let preparation of ["flat","low","inverted"]){let errors=[],minOut=Infinity,maxOut=-Infinity;
for(let j=0;j<4;j++){let q=[0];for(let i=1;i<N;i++)q.push(q[i-1]+(preparation==="flat"?0:preparation==="low"?.4*(rng()-.5):Math.PI+.2*(rng()-.5)));let p=Array.from({length:N},()=>.2*(rng()-.5)),pred=curvature(kind,w,q),scale=Math.max(1,absmax(pred));
let T=kind==="sextic"&&preparation==="inverted"?.001:.01;
for(let h of [.2,.6]){let a=observed(kind,w,q,p,h,T,64),b=observed(kind,w,q,p,h,T/2,64),d=observed(kind,w,q,p,h,T/2,128),err=absmax(d.map((x,i)=>x-pred[i]))/scale,ref=absmax(d.map((x,i)=>x-b[i]))/scale;maxErr=Math.max(maxErr,err);maxRef=Math.max(maxRef,ref);errors.push([absmax(a.map((x,i)=>x-pred[i]))/scale,err]);if(err>.003||ref>.0001)throw Error(JSON.stringify({kind,preparation,h,err,ref}));
let out=sum(d)-d[c];minOut=Math.min(minOut,out);maxOut=Math.max(maxOut,out);
if(preparation==="inverted"&&kind!=="sextic"&&!(out<0))throw Error("missing sign reversal");if((preparation==="flat"||kind==="sextic")&&!(out>0))throw Error("unexpected sign");}}
rows.push({kind,preparation,minOut,maxOut,maxCoarse:Math.max(...errors.map(x=>x[0])),maxFine:Math.max(...errors.map(x=>x[1]))})}}
if(maxE>1e-6||maxP>1e-10||maxSum>.0001)throw Error(JSON.stringify({maxE,maxP,maxSum}));return {seed:731205,runs,maxE,maxP,maxSum,maxErr,maxRef,rows}}
console.log(JSON.stringify(certificate(),null,2))
```
