# X84 — conservative local triple area interaction supports a stable logarithmic clock, but no universal frequency

2026-12-05. Research Synthesis lane / manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for model-specific identities; independent audit pending. P1/G1 OPEN. Preflight AGENTS, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY, BOARD, EXPOSITION, OBLIGATIONS and X83 commit d6051fee read. Searched sampled records for signed area/shape sphere/three-body area; no matching result. X79–X83 showed instability for selected pair interactions. This deliberately changes the premise to an angular-dependent triple potential. Other peer archives, external literature and current CI not exhaustively checked; no novelty claim. No other owner file, protected workflow, gate or schedule changed.

Hypothesis: a conservative three-body angular interaction can independently generate stable logarithmic shape oscillations at marginal escape, unlike purely central pair attractions. In planar equal-mass Jacobi coordinates u,v (mass weighted), R²=|u|²+|v|² and normalized area a=2 cross(u,v)/R². The potential V=-g R^(-p) F(a), F(a)=(1-w)a²+w a⁴; g>0. Primary choice p=2,w=0 is the simplest reflection-even squared-area term, selected not derived from native microphysics. For p=2, V=-4g cross(u,v)²/R⁶. g has units R^(p+2)/time². No prime, zeta, golden or RH quantities enter. It is translationally/rotationally invariant, permutation invariant for equal masses, instantaneous and non-pairwise; not a relativistic local field theory. Area maxima a=±1 are equilateral shapes; w in [-.4,.8] gives strictly increasing F in a². 

At p=2, write q=(u,v)/R on unit S³, dτ/dt=R^-2, U(q)=-g F(a). Exact decoupling: shape energy h=|q'|²/2+U is conserved and E=Rdot²/2+h/R². On E=0,h<0,R²=R0²+2 sqrt(-2h)t. Consequently τ=log(R²/R0²)/(2 sqrt(-2h)). Shape dynamics q''=-|q'|²q-grad_S U. Total mechanical energy and angular momentum are conserved. For h near -g, shape stays near its equilateral orbit forever (energy bound, modulo overall rotation); a cannot change sign. This is nonlinear orbital stability in normalized shape, not bounded absolute displacement during expansion. Positive radial expansion is selected by initial data. 

Zero angular momentum invariant slice q=(cos(π/4+x),0,0,sin(π/4+x)) gives a=cos2x, kinetic metric dx². Around x=0, U=-g+4g(1+w)x²+O(x⁴); both horizontal shape modes have curvature 8g(1+w). Thus small-amplitude frequency in s=log(R²/R0²) is sqrt(1+w). For primary w=0 it equals 1 and the physical shifted-time cycle ratio tends to exp(2π), about 535.49. This unit frequency is not universal: random symmetry-preserving material changes alter it without changing geometry, stability or conservation. For w=0 finite turning amplitude A, h=-g cos²2A, the exact period in s is 4 cos(2A) K(sin(2A)), K complete elliptic integral of first kind, from x''=-2g sin4x in τ. This depends on initial amplitude.

Generic p control at zero total energy: P=R² xdot, v=P R^(p/2-1)/sqrt(g), s=log(R²/R0²). Let F(x)=F(cos2x), D=2F-v²>0. Exact reduced equations x_s=v/(2 sqrt(D)), v_s=(p-2)v/4+F_x/(2 sqrt(D)). Thus (v²/2-F)_s=(p-2)v²/4. Small-amplitude eigenvalues have real part (p-2)/8 and imaginary magnitude sqrt(1+w-((p-2)/8)²). These generic power controls use the same zero-energy expanding setup, not imposed clocks. Small p<2 damps normalized shape and p>2 amplifies it. No claim of global generic-p escape. The p=2 model separates radial critical energy and shape stability; neither selects arithmetic spectra.

Numerical test: two step resolutions of RK4 on reduced physical log-radius equations, comparing measured upward crossing intervals, crossing amplitude growth, and integrated shape energy balance. Independent coordinate formulation integrates S³ constrained shape equations for random horizontal perturbation orientation and amplitude, testing energy, constraint, angular momentum and exact area confinement. Both use RK4, not independent numerical methods. Finite trajectories only; nonlinear normalized stability for p=2 follows from conserved energy, not simulation. Generic controls small-amplitude. Random control w drawn deterministically before measurement, no fit. Numerical outputs from JS sandbox; no laboratory validation or CI claim. Full equations are instantaneous idealized three-body potential and do not establish causal field propagation. 

Summary:
```json
{
  "sliceRows": 33,
  "sphereRows": 16,
  "integrations": 98,
  "maxerr": 6.254441409225819e-12,
  "maxref": 2.9840796999747236e-9,
  "maxfreq": 0.000001673855729245055,
  "maxgrowth": 1.5884234340533395e-7,
  "sphereErr": 2.898014606067534e-9,
  "sphereRef": 4.472467622306285e-8,
  "sphereBound": 0,
  "sphereConstraint": 1.9117331329088216e-9,
  "sphereAngular": 2.6859482520069644e-15,
  "baseline": [
    {
      "p": 2,
      "w": 0,
      "A": 0.001,
      "target": 1.0000010000014168,
      "freq": 1.0000010000334267,
      "rate": -6.908430403105058e-8,
      "ref": 1.1450162995716654e-12,
      "err": 2.220446049250313e-16
    },
    {
      "p": 2,
      "w": 0,
      "A": 0.1,
      "target": 1.010143827647952,
      "freq": 1.0101438276561312,
      "rate": -1.1992308482983199e-8,
      "ref": 1.6058649570223572e-10,
      "err": 1.7208456881689926e-14
    },
    {
      "p": 2,
      "w": 0,
      "A": 0.25,
      "target": 1.068608583141579,
      "freq": 1.0686085830836076,
      "rate": 2.365497312315322e-8,
      "ref": 7.65971825215997e-10,
      "err": 2.814415367424772e-13
    },
    {
      "p": 2,
      "w": 0,
      "A": 0.4,
      "target": 1.20783622997749,
      "freq": 1.2078362301940495,
      "rate": 1.4621343040927437e-7,
      "ref": 2.9840796999747236e-9,
      "err": 6.254441409225819e-12
    },
    {
      "p": 0.5,
      "w": 0,
      "A": 0.00001,
      "target": 0.982264602843857,
      "freq": 0.9822646076344872,
      "rate": -0.18749998822345557,
      "ref": 2.0961070217554572e-16,
      "err": 1.9901150568667086e-16
    },
    {
      "p": 1,
      "w": 0,
      "A": 0.00001,
      "target": 0.9921567416492215,
      "freq": 0.9921567184118295,
      "rate": -0.12500009088833722,
      "ref": 8.805617290611238e-16,
      "err": 1.9776051257322896e-16
    },
    {
      "p": 1.5,
      "w": 0,
      "A": 0.00001,
      "target": 0.998044963916957,
      "freq": 0.9980449562016863,
      "rate": -0.06250006213341702,
      "ref": 3.4117164515546263e-15,
      "err": 1.9694423399435423e-16
    },
    {
      "p": 2.5,
      "w": 0,
      "A": 0.00001,
      "target": 0.998044963916957,
      "freq": 0.9980449665260785,
      "rate": 0.062499984284094416,
      "ref": 3.4866337678894406e-14,
      "err": 1.967558448506162e-16
    },
    {
      "p": 3,
      "w": 0,
      "A": 0.00001,
      "target": 0.9921567416492215,
      "freq": 0.9921567605642783,
      "rate": 0.12499995520316397,
      "ref": 2.2272145023281604e-13,
      "err": 2.4474930984129303e-16
    }
  ],
  "randomFreqRange": [
    0.7802566834408902,
    1.3359323266245426
  ]
}
```
Exact executed Node-compatible code:
```javascript
const experiment=function(){
const check=(x,m)=>{if(!x)throw Error(m)};
let seed=842026;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),norm=a=>Math.sqrt(dot(a,a)),add=(a,b,h)=>a.map((v,i)=>v+h*b[i]);
function rk(z,h,f){let a=f(z),b=f(add(z,a,h/2)),c=f(add(z,b,h/2)),d=f(add(z,c,h));return z.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);}
const F=(x,w)=>{let z=Math.cos(2*x)**2;return (1-w)*z+w*z*z};
const dF=(x,w)=>-2*Math.sin(4*x)*(1-w+2*w*Math.cos(2*x)**2);
function slice(p,w,A,h,T=24){
let z=[A,0,0],e0=-F(A,w),cross=[],err=0,n=Math.ceil(T/h);h=T/n;
const f=([x,v,I])=>{let D=2*F(x,w)-v*v;check(D>0,"expansion");return [v/(2*Math.sqrt(D)),(p-2)*v/4+dF(x,w)/(2*Math.sqrt(D)),(p-2)*v*v/4]};
for(let i=0;i<n;i++){let a=z;z=rk(z,h,f);if(a[0]<0&&z[0]>=0){let f=-a[0]/(z[0]-a[0]);cross.push([h*(i+f),a[1]+f*(z[1]-a[1])]);}err=Math.max(err,Math.abs(z[1]**2/2-F(z[0],w)-e0-z[2]));}
let j=cross.length-1;return {freq:j>0?2*Math.PI*j/(cross[j][0]-cross[0][0]):null,rate:j>0?Math.log(cross[j][1]/cross[0][1])/(cross[j][0]-cross[0][0]):null,err,z,cross};
}
function K(k){let a=1,b=Math.sqrt(1-k*k);for(let i=0;i<12;i++){let c=(a+b)/2;b=Math.sqrt(a*b);a=c;}return Math.PI/(2*a);}
const rows=[];let maxerr=0,maxref=0,maxfreq=0,maxgrowth=0;
for(let [p,w,A] of [[2,0,.001],[2,0,.1],[2,0,.25],[2,0,.4],...[.5,1,1.5,2.5,3].map(p=>[p,0,1e-5]),...Array.from({length:24},()=>[2,-.4+1.2*rng(),.001])]){
let a=slice(p,w,A,.008),b=slice(p,w,A,.004),ref=norm(add(a.z,b.z,-1)),lin=Math.sqrt(1+w-((p-2)/8)**2),target=p===2&&w===0?2*Math.PI/(4*Math.cos(2*A)*K(Math.sin(2*A))):lin;
check(b.freq!==null,"crossings");let ferr=Math.abs(b.freq-target),gerr=Math.abs(b.rate-(p-2)/8);
check(ferr<.0002&&gerr<.0002&&ref<1e-5&&b.err<1e-7,"slice check");maxerr=Math.max(maxerr,b.err);maxref=Math.max(maxref,ref);maxfreq=Math.max(maxfreq,ferr);maxgrowth=Math.max(maxgrowth,gerr);
rows.push({p,w,A,target,freq:b.freq,rate:b.rate,ref,err:b.err});
}
// Independent four-coordinate sphere dynamics, g=1, tau=integral dt/R^2.
const area=q=>2*(q[0]*q[3]-q[1]*q[2]),grad=q=>[2*q[3],-2*q[2],-2*q[1],2*q[0]],J=q=>[-q[1],q[0],-q[3],q[2]];
function sphere(w,eps,angle,h,T=35){
let q0=[Math.SQRT1_2,0,0,Math.SQRT1_2],u=[Math.SQRT1_2,0,0,-Math.SQRT1_2],v=[0,Math.SQRT1_2,Math.SQRT1_2,0];
let dir=u.map((x,i)=>x*Math.cos(angle)+v[i]*Math.sin(angle));let q=q0.map((x,i)=>x*Math.cos(eps)+dir[i]*Math.sin(eps)),z=q.concat([0,0,0,0]);
const U=q=>{let a=area(q);return -((1-w)*a*a+w*a**4)};
const energy=z=>.5*dot(z.slice(4),z.slice(4))+U(z.slice(0,4)),e0=energy(z),bound=area(q),n=Math.ceil(T/h);h=T/n;
function f(z){let q=z.slice(0,4),v=z.slice(4),a=area(q),G=grad(q).map(x=>-(2*(1-w)*a+4*w*a**3)*x),d=dot(q,G)-dot(v,v);return v.concat(q.map((x,i)=>d*x-G[i]));}
let err=0,cons=0,angular=0,minarea=1;
for(let i=0;i<n;i++){z=rk(z,h,f);let q=z.slice(0,4),v=z.slice(4);err=Math.max(err,Math.abs(energy(z)-e0));cons=Math.max(cons,Math.abs(dot(q,q)-1),Math.abs(dot(q,v)));angular=Math.max(angular,Math.abs(dot(J(q),v)));minarea=Math.min(minarea,area(q));}
return {z,err,cons,angular,minarea,bound};
}
let sphereRows=[],sphereErr=0,sphereRef=0,sphereBound=0,sphereConstraint=0,sphereAngular=0;
for(let i=0;i<16;i++){let w=i<4?0:-.4+1.2*rng(),eps=.01+.29*rng(),angle=2*Math.PI*rng(),a=sphere(w,eps,angle,.004),b=sphere(w,eps,angle,.002),ref=norm(add(a.z,b.z,-1)),bounderr=Math.max(0,b.bound-b.minarea);
check(ref<1e-5&&b.err<1e-7&&b.cons<1e-7&&bounderr<1e-7,"sphere checks");sphereErr=Math.max(sphereErr,b.err);sphereRef=Math.max(sphereRef,ref);sphereBound=Math.max(sphereBound,bounderr);sphereConstraint=Math.max(sphereConstraint,b.cons);sphereAngular=Math.max(sphereAngular,b.angular);sphereRows.push({w,eps,angle,ref,bounderr,...b});}
return {summary:{sliceRows:rows.length,sphereRows:sphereRows.length,integrations:2*(rows.length+sphereRows.length),maxerr,maxref,maxfreq,maxgrowth,sphereErr,sphereRef,sphereBound,sphereConstraint,sphereAngular,baseline:rows.slice(0,9),randomFreqRange:[Math.min(...rows.slice(9).map(r=>r.freq)),Math.max(...rows.slice(9).map(r=>r.freq))]},rows,sphereRows};
};
console.log(JSON.stringify(experiment(),null,2));
```
Complete numerical rows:
```json
{"rows":[{"p":2,"w":0,"A":0.001,"target":1.0000010000014168,"freq":1.0000010000334267,"rate":-6.908430403105058e-8,"ref":1.1450162995716654e-12,"err":2.220446049250313e-16},{"p":2,"w":0,"A":0.1,"target":1.010143827647952,"freq":1.0101438276561312,"rate":-1.1992308482983199e-8,"ref":1.6058649570223572e-10,"err":1.7208456881689926e-14},{"p":2,"w":0,"A":0.25,"target":1.068608583141579,"freq":1.0686085830836076,"rate":2.365497312315322e-8,"ref":7.65971825215997e-10,"err":2.814415367424772e-13},{"p":2,"w":0,"A":0.4,"target":1.20783622997749,"freq":1.2078362301940495,"rate":1.4621343040927437e-7,"ref":2.9840796999747236e-9,"err":6.254441409225819e-12},{"p":0.5,"w":0,"A":0.00001,"target":0.982264602843857,"freq":0.9822646076344872,"rate":-0.18749998822345557,"ref":2.0961070217554572e-16,"err":1.9901150568667086e-16},{"p":1,"w":0,"A":0.00001,"target":0.9921567416492215,"freq":0.9921567184118295,"rate":-0.12500009088833722,"ref":8.805617290611238e-16,"err":1.9776051257322896e-16},{"p":1.5,"w":0,"A":0.00001,"target":0.998044963916957,"freq":0.9980449562016863,"rate":-0.06250006213341702,"ref":3.4117164515546263e-15,"err":1.9694423399435423e-16},{"p":2.5,"w":0,"A":0.00001,"target":0.998044963916957,"freq":0.9980449665260785,"rate":0.062499984284094416,"ref":3.4866337678894406e-14,"err":1.967558448506162e-16},{"p":3,"w":0,"A":0.00001,"target":0.9921567416492215,"freq":0.9921567605642783,"rate":0.12499995520316397,"ref":2.2272145023281604e-13,"err":2.4474930984129303e-16},{"p":2,"w":0.2783455732278526,"A":0.001,"target":1.130639453242214,"freq":1.1306404747990666,"rate":-5.493252816558633e-8,"ref":2.2712831487965453e-12,"err":3.3306690738754696e-16},{"p":2,"w":-0.15144134126603606,"A":0.001,"target":0.9211724370246669,"freq":0.9211735723049639,"rate":-6.944571439970605e-8,"ref":1.320338107389946e-12,"err":3.3306690738754696e-16},{"p":2,"w":0.7847107187844812,"A":0.001,"target":1.335930656428125,"freq":1.3359323266245426,"rate":4.183387348534215e-8,"ref":1.011359596159645e-11,"err":4.440892098500626e-16},{"p":2,"w":0.09246630612760776,"A":0.001,"target":1.045211129929072,"freq":1.0452121031446056,"rate":-4.725896945814088e-8,"ref":2.8284819724700447e-12,"err":3.3306690738754696e-16},{"p":2,"w":-0.038511376176029455,"A":0.001,"target":0.9805552630137532,"freq":0.9805562858303171,"rate":1.3143054820499476e-8,"ref":6.990868834879731e-13,"err":3.3306690738754696e-16},{"p":2,"w":0.3348521620035171,"A":0.001,"target":1.155358023299928,"freq":1.1553590828005718,"rate":-1.5192005171495296e-8,"ref":4.4726822289054856e-12,"err":3.3306690738754696e-16},{"p":2,"w":0.4782404717989266,"A":0.001,"target":1.215829129359437,"freq":1.2158303281435219,"rate":-8.405752578210691e-8,"ref":4.6585452038623295e-12,"err":3.3306690738754696e-16},{"p":2,"w":-0.09539732430130249,"A":0.001,"target":0.951106027579837,"freq":0.9511070981393868,"rate":2.0188703802581708e-8,"ref":1.172488217017325e-12,"err":3.3306690738754696e-16},{"p":2,"w":0.6520489419810472,"A":0.001,"target":1.2853205600086879,"freq":1.285321999560161,"rate":1.5884234340533395e-7,"ref":8.338979492538068e-12,"err":4.440892098500626e-16},{"p":2,"w":0.44843257032334805,"A":0.001,"target":1.2035084421487654,"freq":1.2035096070874465,"rate":-1.0526087543784e-7,"ref":5.551551165102656e-12,"err":3.3306690738754696e-16},{"p":2,"w":0.30739903831854454,"A":0.001,"target":1.1434155142897724,"freq":1.1434165542835057,"rate":-3.166751959820908e-9,"ref":3.4268281189607927e-12,"err":3.3306690738754696e-16},{"p":2,"w":0.06753874290734524,"A":0.001,"target":1.0332176648254447,"freq":1.0332186415188587,"rate":3.713568656844839e-8,"ref":2.5076522301132515e-12,"err":3.3306690738754696e-16},{"p":2,"w":-0.1906805836595595,"A":0.001,"target":0.8996218185106676,"freq":0.8996230109491771,"rate":1.1929549044086338e-8,"ref":1.0727451664598306e-12,"err":4.440892098500626e-16},{"p":2,"w":-0.3152343608438969,"A":0.001,"target":0.8275056731866575,"freq":0.8275071217483555,"rate":4.0511132890099934e-8,"ref":4.507089577276359e-13,"err":3.3306690738754696e-16},{"p":2,"w":-0.39120212001726035,"A":0.001,"target":0.7802550095851609,"freq":0.7802566834408902,"rate":-2.4526128970240886e-8,"ref":4.869270810590277e-13,"err":3.3306690738754696e-16},{"p":2,"w":0.5744598371908068,"A":0.001,"target":1.254774815331742,"freq":1.2547761381128033,"rate":-7.210407059548249e-8,"ref":3.179362074925565e-12,"err":4.440892098500626e-16},{"p":2,"w":0.24378159521147602,"A":0.001,"target":1.1152495663354798,"freq":1.1152505697116792,"rate":2.7017447781856167e-8,"ref":1.3426983344330711e-12,"err":3.3306690738754696e-16},{"p":2,"w":0.04305094964802264,"A":0.001,"target":1.0212986583992083,"freq":1.0212996412039537,"rate":8.21948751059954e-9,"ref":2.056043316638728e-12,"err":3.3306690738754696e-16},{"p":2,"w":-0.3347555576823652,"A":0.001,"target":0.8156251849456555,"freq":0.8156266857666636,"rate":3.6835754923646456e-8,"ref":5.144117127813208e-13,"err":3.3306690738754696e-16},{"p":2,"w":-0.3113696714863181,"A":0.001,"target":0.8298375313961655,"freq":0.8298389700742285,"rate":-9.759434531210232e-9,"ref":4.3528237852680914e-13,"err":3.3306690738754696e-16},{"p":2,"w":0.48085080375894895,"A":0.001,"target":1.216902134010352,"freq":1.216903335903079,"rate":-1.1363606954811133e-7,"ref":4.55980391701591e-12,"err":4.440892098500626e-16},{"p":2,"w":-0.33259156793355943,"A":0.001,"target":0.816950691331148,"freq":0.8169521862314856,"rate":-6.443330235785582e-8,"ref":5.089140749513097e-13,"err":3.3306690738754696e-16},{"p":2,"w":0.5036669594235718,"A":0.001,"target":1.2262409874994278,"freq":1.226242216734182,"rate":-1.6303182744655667e-8,"ref":3.6040776815015354e-12,"err":4.440892098500626e-16},{"p":2,"w":0.12891608830541368,"A":0.001,"target":1.062504629780696,"freq":1.0625056021922519,"rate":6.341933355519952e-8,"ref":2.9477407353339296e-12,"err":3.3306690738754696e-16}],"sphereRows":[{"w":0,"eps":0.28433229957940054,"angle":4.320602344098694,"ref":2.2562637560758544e-9,"bounderr":0,"z":[0.7544182089871982,0.18293849296217518,0.18293849296217518,0.6032579727409298,0.0028986482233716764,0.02968138629503339,0.02968138629503339,-0.02162678265682799],"err":2.839095625262189e-10,"cons":2.0094884090049447e-10,"angular":2.5916768731093498e-15,"minarea":0.842620851177137,"bound":0.8426208493609455},{"w":0,"eps":0.26990310730179773,"angle":5.37626680773237,"ref":1.2208839652325902e-9,"bounderr":0,"z":[0.6030694739570494,0.11388383595869891,0.11388383595869891,0.7812606181617155,0.26032990187282185,-0.24850773654382208,-0.24850773654382208,-0.12850383862845766],"err":1.9182455623933947e-10,"cons":1.2293269180396749e-10,"angular":1.0824674490095276e-15,"minarea":0.857808298972523,"bound":0.8578082973054766},{"w":0,"eps":0.23092908637830986,"angle":0.345869166336207,"ref":2.5564777512240134e-9,"bounderr":0,"z":[0.8263782470794367,0.04817939710974578,0.04817939710974578,0.5589780712399243,0.15033026406509423,0.06928125731401388,0.06928125731401388,-0.23418721642454204],"err":5.720912632511954e-11,"cons":3.667138814833493e-11,"angular":8.534839501805891e-16,"minarea":0.8952260201440859,"bound":0.895226018775259},{"w":0,"eps":0.2971021001669578,"angle":0.2543632220834755,"ref":5.533784279680537e-9,"bounderr":0,"z":[0.5476974840068416,-0.03734955738537671,-0.03734955738537671,0.8350074773516853,-0.44017264911400295,-0.09366459649351164,-0.09366459649351164,0.28033855581219824],"err":4.042878254395532e-10,"cons":3.1505359432415503e-10,"angular":4.145989107584569e-16,"minarea":0.8285942936989871,"bound":0.8285942892401661},{"w":0.1698204728774726,"eps":0.1805920027848333,"angle":1.341029703749928,"ref":1.978355679470287e-9,"bounderr":0,"z":[0.7053308521889788,-0.007417346434726207,-0.007417346434726207,0.7088006453791532,-0.09016009859506555,-0.36805834764042183,-0.36805834764042183,0.08201553853703862],"err":2.9302116288931757e-11,"cons":1.5955660404021188e-11,"angular":1.2892248033025133e-15,"minarea":0.9354790744720419,"bound":0.9354790731187552},{"w":-0.023319605551660072,"eps":0.062405583525542166,"angle":4.601405507831866,"ref":1.961281600816456e-9,"bounderr":0,"z":[0.7106057875929028,0.043648069020785295,0.043648069020785295,0.7008773835568242,-0.0005377178493467336,-0.011012892653431907,-0.011012892653431907,0.001916866551333511],"err":1.0380585280245214e-12,"cons":4.776179451937423e-13,"angular":4.838116669445003e-16,"minarea":0.9922211922568348,"bound":0.992221192236916},{"w":0.24213542016223066,"eps":0.28635238359216597,"angle":2.8113671154220627,"ref":1.1447602044519128e-8,"bounderr":0,"z":[0.8468385149930701,-0.05496416385479327,-0.05496416385479327,0.5261391557789324,0.199184615670229,-0.09239256837584385,-0.09239256837584385,-0.33989822296914113],"err":1.0938829841933284e-9,"cons":7.674153534864558e-10,"angular":6.036837696399289e-16,"minarea":0.8404383195961099,"bound":0.8404383183117092},{"w":-0.09862887598574166,"eps":0.1195913385390304,"angle":1.110203998235638,"ref":1.4142089721062274e-9,"bounderr":0,"z":[0.7208018088848295,0.029105834069742376,0.029105834069742376,0.6919179526174878,0.08282791567311698,0.18619855787547232,0.18619855787547232,-0.10195058508979278],"err":3.247402347028583e-12,"cons":1.659561377209684e-12,"angular":6.123573870198129e-16,"minarea":0.9715319302492329,"bound":0.9715319302005787},{"w":0.28685355251654976,"eps":0.20158950956538318,"angle":2.9654258216826985,"ref":1.7428733969935784e-9,"bounderr":0,"z":[0.7518042383255383,-0.00823490712183872,-0.00823490712183872,0.6592835200921086,-0.37624641944961323,0.07183574771432868,0.07183574771432868,0.43084161142077504],"err":8.604572609982597e-11,"cons":4.766087524643581e-11,"angular":4.904930628324422e-16,"minarea":0.9198183754005352,"bound":0.9198183735358179},{"w":-0.3037293242290616,"eps":0.210551720589865,"angle":1.542079075200385,"ref":1.2722919963317722e-9,"bounderr":0,"z":[0.7073460021393709,0.011701568141826166,0.011701568141826166,0.7066737435769411,-0.00428085940075266,-0.35202388782679733,-0.35202388782679733,0.015943017425464643],"err":6.785572104206494e-12,"cons":4.433342581933175e-12,"angular":2.6859482520069644e-15,"minarea":0.912638444870705,"bound":0.9126384448477713},{"w":0.5443608433939516,"eps":0.03806520549114793,"angle":1.6169423177149298,"ref":4.7575634773451875e-9,"bounderr":0,"z":[0.7078338865809904,-0.026637413163453614,-0.026637413163453614,0.7053737204120993,-0.00010617237617114245,0.012638698614731015,0.012638698614731015,0.0010611068397189368],"err":1.6224799281872038e-12,"cons":4.591487780258863e-13,"angular":3.0392897400199903e-16,"minarea":0.997103479706031,"bound":0.9971034796479235},{"w":0.03338738530874247,"eps":0.2083630454982631,"angle":5.129846162889118,"ref":1.747878568705212e-9,"bounderr":0,"z":[0.7024629865970737,0.010268968143031219,0.010268968143031219,0.7115720968684117,-0.17234585818816012,0.37392714716222647,0.37392714716222647,0.15934702171040846],"err":3.481315236086857e-11,"cons":2.1767893043644904e-11,"angular":1.3019099687205937e-15,"minarea":0.9144190151341083,"bound":0.9144190150875565},{"w":0.37976965708658095,"eps":0.29317137208767236,"angle":4.25921846387655,"ref":4.472467622306285e-8,"bounderr":0,"z":[0.677234217659989,-0.05574958159678175,-0.05574958159678175,0.7315311222120201,-0.3077096221388233,-0.526100903297442,-0.526100903297442,0.20468257369296755],"err":2.898014606067534e-9,"cons":1.9117331329088216e-9,"angular":2.4771851236948805e-15,"minarea":0.8329698723605095,"bound":0.8329698720301308},{"w":-0.11272762995213276,"eps":0.28188357765087857,"angle":4.128465287561926,"ref":2.344122574096299e-9,"bounderr":0,"z":[0.575551091620001,-0.15932492675536555,-0.15932492675536555,0.7861119998407254,0.09588058796420258,0.09617030040815393,0.09617030040815393,-0.03121632154132162],"err":1.2368406299145818e-10,"cons":9.121312039006568e-11,"angular":1.4224732503009818e-15,"minarea":0.8452480435048301,"bound":0.8452480429586866},{"w":0.14033833490684622,"eps":0.23962982655037193,"angle":0.3357922720788278,"ref":1.950311912117456e-9,"bounderr":0,"z":[0.5357225278478959,-0.053276905917358376,-0.053276905917358376,0.8410258710758785,0.14351349964470614,0.04010959216420217,0.04010959216420217,-0.08633454375025738],"err":1.5643231154882642e-10,"cons":9.479500517883821e-11,"angular":9.913944665207453e-16,"minarea":0.887336558718226,"bound":0.8873365564418577},{"w":0.1346784953027963,"eps":0.011371568178292364,"angle":4.289502101357321,"ref":2.2090885743808374e-10,"bounderr":0,"z":[0.7064856322536143,-0.0013766287354705625,-0.0013766287354705625,0.7077247072173356,-0.009815139221506808,-0.02169663158130107,-0.02169663158130107,0.009713548722348886],"err":4.9404924595819466e-14,"cons":2.2060478443997056e-14,"angular":1.2459515840931856e-16,"minarea":0.9997413860268892,"bound":0.9997413860219669}]}
```

Manager handoff: a stable autonomous logarithmic clock is possible in this selected scale-free conservative interaction, unlike prior pair-only tests. But neither its dimensionless frequency nor its stability establishes arithmetic selection. The exact logarithmic clock needs inverse-square *potential*, zero escape energy, and h<0. A finite scale cutoff or nonzero total energy changes the indefinite clock; experimental validation would need calibrated effective angular potential, energy and area readouts versus log physical radius. Next discriminating question: whether a microscopic local mediator actually derives this or another scale-free angular interaction with its amplitude and radial power fixed independently, instead of constructing a shape-minimizing potential by hand. No substantial fundamental discovery or decisive falsification of wider hypothesis; no notification.
