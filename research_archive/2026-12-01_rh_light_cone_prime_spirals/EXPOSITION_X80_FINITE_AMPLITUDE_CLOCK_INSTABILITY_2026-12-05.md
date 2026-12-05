# X80 — finite-amplitude logarithmic clock is transversely unstable (2026-12-05)
Research Synthesis lane; handoff to RH Light Cone Manager. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped inequality and local checks; independent audit pending. P1/G1 open. No RH proof or new fundamental law claimed. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated CI 47454677866 PASS, BOARD f34bb1bd (M78), EXPOSITION 920416bc, OBLIGATIONS f1b44be5; X79 commit 0e1332f4. Searched main records for Floquet, collinear, inverse square, shape clock. X79 leaves finite-amplitude stability open; M78 treats different radiative rotor. Other auxiliary archives and prior conversations incompletely searched. No other owner files or schedules changed.

Physical hypothesis: the autonomous zero-energy logarithmic clock from X79 might survive finite-amplitude oscillation even if its infinitesimal collinear limit is unstable. Test full planar reflection-breaking linear perturbation (not confined to symmetric sector), remove trivial global rotation at fixed angular momentum. Generic power and seeded random pair-strength controls. Result: exact instability for every symmetric libration amplitude 0<a<pi/4 in equal-mass equal-strength inverse-square model. This is a narrow model falsification, not decisive against wider physical-law hypothesis.

Use X79 units and coordinates q=R y, y=cos(h)q0+sin(h)b, q0=(-1,0,0,0,1,0)/sqrt(2), b=(0,1,0,-2,0,1)/sqrt(6). Attractive potential U=-sum g_ij/d_ij^2, g=1/9 for equal strengths. E=0, R^2=1+2vt, v>0 constant, d tau/dt=R^-2. Shape eq y''=v^2 y-grad U(y); h''=A'(h), A=-U(y), h(0)=a, h'(0)=0, v^2=2A(a), w^2=2(A(h)-A(a)). Reflection plus label swap leaves the shape plane invariant; complementary COM plane spanned by Jq0,Jb with J global 90-degree rotation. The transverse perturbation eta in that complement has zero first-order radial and energy variation by reflection. Write z=Jy, n=J dy/dh, eta=f z+B n. z'=w n, n'=-w z; rotational invariance gives (v^2 I-Hess U)z=z''. The first-order angular momentum is delta L=f'-2w B; set it zero (physical fixed L). Project eta''=(v^2 I-Hess U)eta onto n to obtain B''=C(tau)B, C=v^2-H_nn-3w^2=8A(a)-6A(h)-H_nn. B is physical normalized nonrotation deformation, not angle of the whole assembly. The radial scale is unchanged to first order; dimensional clock follows tau=(log(1+2vt))/(2v) in the stated units.

For x=sin^2 h in [0,1/2], A=1/[18(1-x)]+4/[9(1+2x)], H_nn=x/[9(1-x)^2]+16/[9(1+2x)^2]*[(3-2x)/2-6/(1+2x)]. Pair Hessian 2g/d^4 (I-4 ee^T), e unit separation. A decreases to 1/3 at x=1/2; A(a)>=1/3. Thus C>=8/3-6A-H_nn>=4/3. Exact factor of last expression minus 4/3 is (2x-1)(16x^4-8x^3-24x^2+26x-19)/[3(x-1)^2(2x+1)^3]. Polynomial <=1+13-19=-5 on interval. This proves bound, not just sampled sign. For positive B(0)=1, B'(0)=sqrt(4/3), Volterra comparison gives B(tau)>=exp(sqrt(4/3) tau) for all tau>=0 in variational model. Over a periodic shape cycle P, fundamental matrix trace>=2cosh(sqrt(4/3) P), determinant=1 (no first derivative), so positive real Floquet multiplier >=exp(sqrt(4/3)P). Follows by separately comparing fundamental solutions initialized (1,0) and (0,1) to cosh and sinh/k and their derivatives; exact strict linear instability. In physical time this means algebraic lower growth (1+2vt)^(1/(sqrt(3)v)), NOT stationary exponential growth. No claim of nonlinear late-time trajectory after departure; local linear instability of periodic comoving orbit suffices to reject robust Lyapunov stability. Even exact threshold energy preparation and finite oscillation amplitude do not stabilize the clock.

Controls: random outer/inner strength ratio r with inner pair strengths equal, g=.5/(4+r/2) so common A(0)=.5. Reflection preserved by construction, not generic unequal masses or three independent strengths. Random a below corresponding barrier sin^2 a<(4-sqrt(r))/(4+2sqrt(r)). Generalize A and H formula in code; bound proved only r=1. For power s other than 2, evaluate longitudinal linearized collinear marginal escape equation with X79 damping b0=1-s/2, k=(s+1)*3s/(2+2^-s)+s/2; no Floquet claim there, damping/amplification changes normalized bending envelope. Test positive growth and independent physical readout B, not energy. No arithmetic or zeta inputs, no emergent spectral count. This extension eliminates finite symmetric amplitude as a stabilization mechanism in the equal-strength model, not all possible logarithmic clocks.

Executed local JS: 19 configurations at two step sizes (38 period + variational integrations), 14 generic/random power linear integrations; analytic Hessian checked against independent pair assembly. All assertions passed. Determinant is exact analytically; direct numerical subtraction is ill-conditioned when both products grow, so report absolute and scaled errors, not a claim of accurate tiny determinant. Max coarse/fine Floquet rate discrepancy 3.0189628574817107e-11; max fine shape energy residual 3.7192471324942744e-15; max Hessian difference 1.7763568394002505e-14; max shape closure error 1.1333791853785471e-13; max determinant absolute error 257, scaled 1.074288830531836e-15. Random controls growth rates 1.9257115697930127–2.781608192371477. No independent full nonlinear Cartesian perturbation integration, laboratory validation or peer audit. Exact inverse-square attraction and zero energy are selected, not dynamically explained. Singular interaction not a causal field completion. Falsifiable observation: measure R(t), h(t), and reflection-breaking B orthogonal to global rotation at independently calibrated zero E and zero L, compare perturbation over complete bending cycles, fit neither the threshold nor time exponent; finite perturbation linear only until departures. Positive-energy clocks have finite tau and do not obey indefinite physical-time prediction.

Exact executed JS (run with Node):
```javascript
function certificate(){
const pi=Math.PI, sqrt=Math.sqrt, abs=Math.abs;
function assert(x,m){if(!x)throw Error(m)}
function rk(f,y,dt){const a=f(y),b=f(y.map((v,i)=>v+dt*a[i]/2)),c=f(y.map((v,i)=>v+dt*b[i]/2)),d=f(y.map((v,i)=>v+dt*c[i]));return y.map((v,i)=>v+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
function A(h,r){let x=Math.sin(h)**2,g=.5/(4+r/2);return g*(r/(2*(1-x))+4/(1+2*x))}
function Ap(h,r){let x=Math.sin(h)**2,g=.5/(4+r/2);return g*(r/(2*(1-x)**2)-8/(1+2*x)**2)*Math.sin(2*h)}
function H(h,r){let x=Math.sin(h)**2,g=.5/(4+r/2);return g*(r*x/(1-x)**2+16/(1+2*x)**2*((3-2*x)/2-6/(1+2*x)))}
function directH(h,r){let c=Math.cos(h),s=Math.sin(h),q=[[-1/sqrt(2),0],[0,0],[1/sqrt(2),0]],b=[[0,1/sqrt(6)],[0,-2/sqrt(6)],[0,1/sqrt(6)]],y=q.map((p,i)=>p.map((v,j)=>c*v+s*b[i][j])),n=q.map((p,i)=>[s*p[1]-c*b[i][1],-s*p[0]+c*b[i][0]]);let g=.5/(4+r/2),z=0;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let d=y[i].map((v,k)=>v-y[j][k]),u=n[i].map((v,k)=>v-n[j][k]),d2=d.reduce((a,v)=>a+v*v,0),u2=u.reduce((a,v)=>a+v*v,0),dot=d.reduce((a,v,k)=>a+v*u[k],0);z+=2*g*((i===0&&j===2)?r:1)/d2**2*(u2-4*dot**2/d2)}return z}
function period(a,r,dt){let y=[a,0],t=0;const f=([h,w])=>[w,Ap(h,r)];while(t<100){let z=rk(f,y,dt);if(z[0]<=0){let lo=0,hi=dt;for(let k=0;k<40;k++){let m=(lo+hi)/2;if(rk(f,y,m)[0]>0)lo=m;else hi=m}return 4*(t+(lo+hi)/2)}y=z;t+=dt}throw Error("no crossing")}
function test(a,r,dt){let P=period(a,r,dt),v2=2*A(a,r),minC=Infinity,maxE=0,maxH=0;let y=[a,0,1,0,0,1],N=Math.ceil(P/dt),d=P/N;const f=([h,w,b,u,c,z])=>{let K=v2-H(h,r)-3*w*w;return [w,Ap(h,r),u,K*b,z,K*c]};for(let i=0;i<N;i++){y=rk(f,y,d);let [h,w]=y,K=v2-H(h,r)-3*w*w;minC=Math.min(minC,K);maxE=Math.max(maxE,abs(w*w/2-A(h,r)+A(a,r)));if(i%37===0)maxH=Math.max(maxH,abs(H(h,r)-directH(h,r)))}let tr=y[2]+y[5],growth=Math.acosh(tr/2)/P,det=y[2]*y[5]-y[3]*y[4];let shapeError=Math.hypot(y[0]-a,y[1]);assert(maxE<2e-9&&maxH<1e-10&&shapeError<2e-7,"shape checks");if(r===1)assert(minC>=4/3-1e-9&&growth>=sqrt(4/3)-1e-9,"bound");return {a,r,P,growth,logMultiplier:growth*P,minC,maxE,maxH,shapeError,detAbsError:abs(det-1),detRelativeToProducts:abs(det-1)/(abs(y[2]*y[5])+abs(y[3]*y[4]))}}
let seed=64192;function rand(){seed=(1664525*seed+1013904223)>>>0;return seed/4294967296}
let specs=[.001,.02,.08,.2,.4,.6,.72].map(a=>[a,1]);for(let j=0;j<12;j++){let r=.4+2*rand(),bar=Math.asin(sqrt((4-sqrt(r))/(4+2*sqrt(r))));specs.push([bar*(.15+.65*rand()),r])}
let runs=specs.map(([a,r])=>test(a,r,.002)),fine=specs.map(([a,r])=>test(a,r,.001));let refinement=Math.max(...runs.map((x,i)=>abs(x.growth-fine[i].growth)));assert(refinement<2e-7,"refinement");
let power=[.5,1,1.5,2,2.5,3,...Array.from({length:8},()=>.5+2.5*rand())].map(s=>{let damp=1-s/2,lambda=3*s/(2+2**(-s)),k=(s+1)*lambda+s/2,growth=(-damp+sqrt(damp*damp+4*k))/2,omega2=lambda-s/2;let y=[1,growth,1,0],f=([a,u,h,w])=>[u,k*a-damp*u,w,-omega2*h-damp*w];for(let i=0;i<4000;i++)y=rk(f,y,.001);let err=abs(Math.log(y[0])/4-growth);assert(err<1e-8,"power growth");return {s,growth,err,normalizedBendingEnvelopeExponent:-damp/2}});
return {runs,fine,refinement,power,exactLowerGrowth:sqrt(4/3),maxH:Math.max(...fine.map(x=>x.maxH)),maxEnergy:Math.max(...fine.map(x=>x.maxE)),maxShapeError:Math.max(...fine.map(x=>x.shapeError)),maxDetRelative:Math.max(...fine.map(x=>x.detRelativeToProducts)),maxDetAbsolute:Math.max(...fine.map(x=>x.detAbsError))}}

console.log(JSON.stringify(certificate(),null,2))
```
Complete output:
```json
{
  "runs": [
    {
      "a": 0.001,
      "r": 1,
      "P": 4.866943658347285,
      "growth": 2.9999949999779694,
      "logMultiplier": 14.600806640216343,
      "minC": 8.99994666690478,
      "maxE": 1.1102230246251565e-16,
      "maxH": 1.3322676295501878e-14,
      "shapeError": 8.551564260937339e-18,
      "detAbsError": 0,
      "detRelativeToProducts": 0
    },
    {
      "a": 0.02,
      "r": 1,
      "P": 4.870633563348012,
      "growth": 2.9980016273577075,
      "logMultiplier": 14.602167349180409,
      "minC": 8.97870470671516,
      "maxE": 1.1102230246251565e-16,
      "maxH": 1.3322676295501878e-14,
      "shapeError": 1.6089037456611957e-16,
      "detAbsError": 0.002197265625,
      "detRelativeToProducts": 9.112365895841333e-16
    },
    {
      "a": 0.08,
      "r": 1,
      "P": 4.926190043389688,
      "growth": 2.9684114578657015,
      "logMultiplier": 14.622958968421887,
      "minC": 8.668188012879208,
      "maxE": 2.220446049250313e-16,
      "maxH": 1.2434497875801753e-14,
      "shapeError": 6.63068345921912e-16,
      "detAbsError": 0.000732421875,
      "detRelativeToProducts": 2.9137381766145985e-16
    },
    {
      "a": 0.2,
      "r": 1,
      "P": 5.24003980095304,
      "growth": 2.8150314796381273,
      "logMultiplier": 14.750876994239515,
      "minC": 7.196867372385587,
      "maxE": 2.831068712794149e-15,
      "maxH": 1.0658141036401503e-14,
      "shapeError": 1.8295441191212368e-15,
      "detAbsError": 0.000244140625,
      "detRelativeToProducts": 7.520056161815191e-17
    },
    {
      "a": 0.4,
      "r": 1,
      "P": 6.420251158205888,
      "growth": 2.3952478791350593,
      "logMultiplier": 15.378092970207062,
      "minC": 4.19675995915233,
      "maxE": 2.170486013142181e-14,
      "maxH": 8.881784197001252e-15,
      "shapeError": 7.0332799393900675e-15,
      "detAbsError": 0.0009765625,
      "detRelativeToProducts": 8.580018034709398e-17
    },
    {
      "a": 0.6,
      "r": 1,
      "P": 8.875604800426474,
      "growth": 1.9483123301723113,
      "logMultiplier": 17.292450270407457,
      "minC": 2.2752558544389916,
      "maxE": 4.8683279629813114e-14,
      "maxH": 9.769962616701378e-15,
      "shapeError": 1.014481670104063e-14,
      "detAbsError": 0.03125,
      "detRelativeToProducts": 5.968271281263063e-17
    },
    {
      "a": 0.72,
      "r": 1,
      "P": 12.416840896338838,
      "growth": 1.6856952609784512,
      "logMultiplier": 20.931009855281804,
      "minC": 1.6113230494034827,
      "maxE": 5.850875339774575e-14,
      "maxH": 1.0658141036401503e-14,
      "shapeError": 1.4381453709954703e-14,
      "detAbsError": 639,
      "detRelativeToProducts": 8.435031178185033e-16
    },
    {
      "a": 0.5397229291013458,
      "r": 0.6276667500846088,
      "P": 7.4074955974470456,
      "growth": 2.112497313758682,
      "logMultiplier": 15.648314551286147,
      "minC": 2.806536320574632,
      "maxE": 5.42343947529389e-14,
      "maxH": 1.0658141036401503e-14,
      "shapeError": 9.74991688655553e-15,
      "detAbsError": 0.001953125,
      "detRelativeToProducts": 9.995550398770049e-17
    },
    {
      "a": 0.479887603209493,
      "r": 1.6259035897441207,
      "P": 7.926504902341798,
      "growth": 2.1557791067656535,
      "logMultiplier": 17.087793658143976,
      "minC": 3.1249269601052365,
      "maxE": 2.2537527399890678e-14,
      "maxH": 9.769962616701378e-15,
      "shapeError": 4.302340324461405e-15,
      "detAbsError": 0.09375,
      "detRelativeToProducts": 2.6960769584050233e-16
    },
    {
      "a": 0.4887307521811635,
      "r": 0.7721919967792928,
      "P": 7.030341215494476,
      "growth": 2.214224379068886,
      "logMultiplier": 15.566752912520654,
      "minC": 3.2481427624109087,
      "maxE": 4.035660694512444e-14,
      "maxH": 1.4210854715202004e-14,
      "shapeError": 9.152635662539177e-15,
      "detAbsError": 0.001953125,
      "detRelativeToProducts": 1.1766580018508677e-16
    },
    {
      "a": 0.26823828367816727,
      "r": 1.3458038718439638,
      "P": 5.742881667625334,
      "growth": 2.6436906697673925,
      "logMultiplier": 15.1824026822793,
      "minC": 5.93633636969153,
      "maxE": 5.662137425588298e-15,
      "maxH": 1.2434497875801753e-14,
      "shapeError": 1.6427880296861552e-15,
      "detAbsError": 0.00048828125,
      "detRelativeToProducts": 6.345014654266297e-17
    },
    {
      "a": 0.22595520439394204,
      "r": 2.2992446246556937,
      "P": 6.06117099079078,
      "growth": 2.6144806309242377,
      "logMultiplier": 15.846814156142365,
      "minC": 6.06412152203127,
      "maxE": 2.220446049250313e-15,
      "maxH": 8.881784197001252e-15,
      "shapeError": 3.1262496779751356e-15,
      "detAbsError": 0.015625,
      "detRelativeToProducts": 5.376283159223389e-16
    },
    {
      "a": 0.21530647639778455,
      "r": 1.107088165450841,
      "P": 5.355308752824611,
      "growth": 2.7740086557984474,
      "logMultiplier": 14.855672834808658,
      "minC": 6.891668529449114,
      "maxE": 3.3306690738754696e-15,
      "maxH": 1.0658141036401503e-14,
      "shapeError": 8.4079151477453845e-16,
      "detAbsError": 0.000244140625,
      "detRelativeToProducts": 6.098128526192932e-17
    },
    {
      "a": 0.6113926895981225,
      "r": 0.9808092108927667,
      "P": 9.047407830627929,
      "growth": 1.9257115697879006,
      "logMultiplier": 17.422697936029852,
      "minC": 2.203285364768682,
      "maxE": 5.112577028398846e-14,
      "maxH": 9.769962616701378e-15,
      "shapeError": 1.889319942892629e-14,
      "detAbsError": 0.25,
      "detRelativeToProducts": 3.6796529301911283e-16
    },
    {
      "a": 0.14418075548645548,
      "r": 1.905911732558161,
      "P": 5.49491381256601,
      "growth": 2.781608192350758,
      "logMultiplier": 15.284697277294951,
      "minC": 7.347649594535291,
      "maxE": 7.216449660063518e-16,
      "maxH": 1.1546319456101628e-14,
      "shapeError": 3.663389509154257e-16,
      "detAbsError": 0.0029296875,
      "detRelativeToProducts": 3.1026438316561193e-16
    },
    {
      "a": 0.11516126446197665,
      "r": 2.365855501126498,
      "P": 5.635500009408178,
      "growth": 2.759796678918741,
      "logMultiplier": 15.552834210011222,
      "minC": 7.366355779088121,
      "maxE": 3.885780586188048e-16,
      "maxH": 1.1546319456101628e-14,
      "shapeError": 8.57905935837749e-16,
      "detAbsError": 0.001953125,
      "detRelativeToProducts": 1.2098732758272526e-16
    },
    {
      "a": 0.6214607647625814,
      "r": 0.6036108043976128,
      "P": 8.419216501111622,
      "growth": 1.9375943692239457,
      "logMultiplier": 16.31302648583121,
      "minC": 2.200784843986793,
      "maxE": 7.033262861000367e-14,
      "maxH": 1.0658141036401503e-14,
      "shapeError": 9.02838126104552e-15,
      "detAbsError": 0.046875,
      "detRelativeToProducts": 6.348286297742494e-16
    },
    {
      "a": 0.3817717397139196,
      "r": 1.961124542262405,
      "P": 7.06060491156731,
      "growth": 2.340195198686858,
      "logMultiplier": 16.52319371387467,
      "minC": 4.102241851481625,
      "maxE": 1.1268763699945339e-14,
      "maxH": 7.105427357601002e-15,
      "shapeError": 4.353157501923767e-15,
      "detAbsError": 0.015625,
      "detRelativeToProducts": 1.3899088331859964e-16
    },
    {
      "a": 0.26645005090725044,
      "r": 2.354559026751667,
      "P": 6.350521864566829,
      "growth": 2.5363434184836984,
      "logMultiplier": 16.107104335130902,
      "minC": 5.479525940835129,
      "maxE": 3.4416913763379853e-15,
      "maxH": 9.769962616701378e-15,
      "shapeError": 7.847396305762281e-16,
      "detAbsError": 0.0390625,
      "detRelativeToProducts": 7.986140858919793e-16
    }
  ],
  "fine": [
    {
      "a": 0.001,
      "r": 1,
      "P": 4.866943658345499,
      "growth": 2.999995000008159,
      "logMultiplier": 14.600806640357915,
      "minC": 8.99994666690478,
      "maxE": 1.1102230246251565e-16,
      "maxH": 1.3322676295501878e-14,
      "shapeError": 1.4898504453692071e-16,
      "detAbsError": 0.001708984375,
      "detRelativeToProducts": 7.106709729325997e-16
    },
    {
      "a": 0.02,
      "r": 1,
      "P": 4.8706335633462405,
      "growth": 2.9980016273877887,
      "logMultiplier": 14.602167349321613,
      "minC": 8.97870470671516,
      "maxE": 1.1102230246251565e-16,
      "maxH": 1.7763568394002505e-14,
      "shapeError": 2.9699999805285093e-15,
      "detAbsError": 0.000244140625,
      "detRelativeToProducts": 1.0124850992519904e-16
    },
    {
      "a": 0.08,
      "r": 1,
      "P": 4.9261900433880115,
      "growth": 2.968411457894305,
      "logMultiplier": 14.622958968557816,
      "minC": 8.668188012879206,
      "maxE": 2.220446049250313e-16,
      "maxH": 1.4210854715202004e-14,
      "shapeError": 1.2152673734049315e-14,
      "detAbsError": 0.001953125,
      "detRelativeToProducts": 7.769968468859949e-16
    },
    {
      "a": 0.2,
      "r": 1,
      "P": 5.2400398009517435,
      "growth": 2.8150314796602176,
      "logMultiplier": 14.750876994351618,
      "minC": 7.196867372385587,
      "maxE": 4.996003610813204e-16,
      "maxH": 1.2434497875801753e-14,
      "shapeError": 3.5138055197642605e-14,
      "detAbsError": 0.00048828125,
      "detRelativeToProducts": 1.5040112320258263e-16
    },
    {
      "a": 0.4,
      "r": 1,
      "P": 6.420251158204952,
      "growth": 2.3952478791460643,
      "logMultiplier": 15.378092970275473,
      "minC": 4.1967599591522875,
      "maxE": 1.609823385706477e-15,
      "maxH": 1.0658141036401503e-14,
      "shapeError": 8.415723844236958e-14,
      "detAbsError": 0.005859375,
      "detRelativeToProducts": 5.148010820121285e-16
    },
    {
      "a": 0.6,
      "r": 1,
      "P": 8.875604800425164,
      "growth": 1.9483123301776077,
      "logMultiplier": 17.292450270451912,
      "minC": 2.2752558544389454,
      "maxE": 3.164135620181696e-15,
      "maxH": 7.993605777301127e-15,
      "shapeError": 1.1333791853785471e-13,
      "detAbsError": 0.5625,
      "detRelativeToProducts": 1.074288830531836e-15
    },
    {
      "a": 0.72,
      "r": 1,
      "P": 12.416840896336884,
      "growth": 1.6856952609818352,
      "logMultiplier": 20.93100985532053,
      "minC": 1.6113230494034996,
      "maxE": 3.497202527569243e-15,
      "maxH": 1.1546319456101628e-14,
      "shapeError": 3.003918233026343e-14,
      "detAbsError": 257,
      "detRelativeToProducts": 3.3924929775049545e-16
    },
    {
      "a": 0.5397229291013458,
      "r": 0.6276667500846088,
      "P": 7.407495597445992,
      "growth": 2.1124973137657426,
      "logMultiplier": 15.648314551336222,
      "minC": 2.8065363205746223,
      "maxE": 3.7192471324942744e-15,
      "maxH": 1.4210854715202004e-14,
      "shapeError": 1.0808521001547268e-13,
      "detAbsError": 0.017578125,
      "detRelativeToProducts": 8.995995357992068e-16
    },
    {
      "a": 0.479887603209493,
      "r": 1.6259035897441207,
      "P": 7.926504902340681,
      "growth": 2.1557791067728815,
      "logMultiplier": 17.08779365819886,
      "minC": 3.124926960105249,
      "maxE": 1.4432899320127035e-15,
      "maxH": 9.769962616701378e-15,
      "shapeError": 9.134270621770182e-14,
      "detAbsError": 0.1875,
      "detRelativeToProducts": 5.392153916218195e-16
    },
    {
      "a": 0.4887307521811635,
      "r": 0.7721919967792928,
      "P": 7.030341215493468,
      "growth": 2.214224379077156,
      "logMultiplier": 15.566752912576563,
      "minC": 3.24814276241088,
      "maxE": 2.9976021664879227e-15,
      "maxH": 9.769962616701378e-15,
      "shapeError": 1.0350307969157347e-13,
      "detAbsError": 0.0048828125,
      "detRelativeToProducts": 2.941645004298234e-16
    },
    {
      "a": 0.26823828367816727,
      "r": 1.3458038718439638,
      "P": 5.742881667624306,
      "growth": 2.643690669783863,
      "logMultiplier": 15.182402682371169,
      "minC": 5.936336369691526,
      "maxE": 6.106226635438361e-16,
      "maxH": 1.1546319456101628e-14,
      "shapeError": 5.51536548351069e-14,
      "detAbsError": 0.0029296875,
      "detRelativeToProducts": 3.807008791860307e-16
    },
    {
      "a": 0.22595520439394204,
      "r": 2.2992446246556937,
      "P": 6.061170990789818,
      "growth": 2.6144806309396342,
      "logMultiplier": 15.84681415623317,
      "minC": 6.064121522031266,
      "maxE": 3.885780586188048e-16,
      "maxH": 1.2434497875801753e-14,
      "shapeError": 4.989835714037398e-14,
      "detAbsError": 0.01171875,
      "detRelativeToProducts": 4.032212368685253e-16
    },
    {
      "a": 0.21530647639778455,
      "r": 1.107088165450841,
      "P": 5.355308752823393,
      "growth": 2.774008655819058,
      "logMultiplier": 14.855672834915657,
      "minC": 6.891668529449106,
      "maxE": 4.440892098500626e-16,
      "maxH": 1.1546319456101628e-14,
      "shapeError": 4.080369687063954e-14,
      "detAbsError": 0.001953125,
      "detRelativeToProducts": 4.878502819910357e-16
    },
    {
      "a": 0.6113926895981225,
      "r": 0.9808092108927667,
      "P": 9.047407830626637,
      "growth": 1.9257115697930127,
      "logMultiplier": 17.422697936073618,
      "minC": 2.203285364768666,
      "maxE": 2.942091015256665e-15,
      "maxH": 1.4210854715202004e-14,
      "shapeError": 9.544128902169213e-14,
      "detAbsError": 0.25,
      "detRelativeToProducts": 3.6796529298690507e-16
    },
    {
      "a": 0.14418075548645548,
      "r": 1.905911732558161,
      "P": 5.494913812564777,
      "growth": 2.781608192371477,
      "logMultiplier": 15.28469727740537,
      "minC": 7.347649594535297,
      "maxE": 2.220446049250313e-16,
      "maxH": 1.0658141036401503e-14,
      "shapeError": 3.025780739752156e-14,
      "detAbsError": 0.0009765625,
      "detRelativeToProducts": 1.0342146103236498e-16
    },
    {
      "a": 0.11516126446197665,
      "r": 2.365855501126498,
      "P": 5.635500009406983,
      "growth": 2.759796678938652,
      "logMultiplier": 15.552834210120135,
      "minC": 7.366355779088117,
      "maxE": 2.220446049250313e-16,
      "maxH": 1.2434497875801753e-14,
      "shapeError": 2.43695190647968e-14,
      "detAbsError": 0.01171875,
      "detRelativeToProducts": 7.259239653382251e-16
    },
    {
      "a": 0.6214607647625814,
      "r": 0.6036108043976128,
      "P": 8.41921650111041,
      "growth": 1.9375943692292579,
      "logMultiplier": 16.313026485873586,
      "minC": 2.2007848439867996,
      "maxE": 3.6637359812630166e-15,
      "maxH": 1.4210854715202004e-14,
      "shapeError": 1.0540971733298356e-13,
      "detAbsError": 0.0078125,
      "detRelativeToProducts": 1.058047716200738e-16
    },
    {
      "a": 0.3817717397139196,
      "r": 1.961124542262405,
      "P": 7.060604911566402,
      "growth": 2.340195198696544,
      "logMultiplier": 16.52319371394093,
      "minC": 4.1022418514816135,
      "maxE": 9.43689570931383e-16,
      "maxH": 9.769962616701378e-15,
      "shapeError": 7.9227531653292e-14,
      "detAbsError": 0.0625,
      "detRelativeToProducts": 5.559635332007227e-16
    },
    {
      "a": 0.26645005090725044,
      "r": 2.354559026751667,
      "P": 6.3505218645659305,
      "growth": 2.5363434184971037,
      "logMultiplier": 16.10710433521375,
      "minC": 5.479525940835106,
      "maxE": 6.106226635438361e-16,
      "maxH": 1.1546319456101628e-14,
      "shapeError": 6.288451583246705e-14,
      "detAbsError": 0.01953125,
      "detRelativeToProducts": 3.993070428798237e-16
    }
  ],
  "refinement": 3.0189628574817107e-11,
  "power": [
    {
      "s": 0.5,
      "growth": 0.7303373424732338,
      "err": 2.1094237467877974e-15,
      "normalizedBendingEnvelopeExponent": -0.375
    },
    {
      "s": 1,
      "growth": 1.4711914478058505,
      "err": 5.684341886080802e-14,
      "normalizedBendingEnvelopeExponent": -0.25
    },
    {
      "s": 1.5,
      "growth": 2.2299164073007702,
      "err": 4.578559753554146e-13,
      "normalizedBendingEnvelopeExponent": -0.125
    },
    {
      "s": 2,
      "growth": 3,
      "err": 2.0192736371882347e-12,
      "normalizedBendingEnvelopeExponent": 0
    },
    {
      "s": 2.5,
      "growth": 3.7753068050872574,
      "err": 6.370903804508998e-12,
      "normalizedBendingEnvelopeExponent": 0.125
    },
    {
      "s": 3,
      "growth": 4.551589993315058,
      "err": 1.6218137943724287e-11,
      "normalizedBendingEnvelopeExponent": 0.25
    },
    {
      "s": 0.5173349253600463,
      "growth": 0.7556919744447872,
      "err": 2.9976021664879227e-15,
      "normalizedBendingEnvelopeExponent": -0.3706662686599884
    },
    {
      "s": 0.506804863223806,
      "growth": 0.7402877928321561,
      "err": 1.6653345369377348e-15,
      "normalizedBendingEnvelopeExponent": -0.3732987841940485
    },
    {
      "s": 2.9551275378325954,
      "growth": 4.481958426810239,
      "err": 1.5014656185030617e-11,
      "normalizedBendingEnvelopeExponent": 0.23878188445814885
    },
    {
      "s": 2.2550807329826057,
      "growth": 3.39519150221471,
      "err": 3.7481129311345285e-12,
      "normalizedBendingEnvelopeExponent": 0.06377018324565142
    },
    {
      "s": 1.8472378038568422,
      "growth": 2.7639180335394786,
      "err": 1.340261235327489e-12,
      "normalizedBendingEnvelopeExponent": -0.038190549035789445
    },
    {
      "s": 2.095634742407128,
      "growth": 3.1480461096509997,
      "err": 2.5703883466121624e-12,
      "normalizedBendingEnvelopeExponent": 0.023908685601782054
    },
    {
      "s": 2.5097751572029665,
      "growth": 3.790484730798008,
      "err": 6.5001337645753665e-12,
      "normalizedBendingEnvelopeExponent": 0.12744378930074163
    },
    {
      "s": 2.083713199943304,
      "growth": 3.129582250469532,
      "err": 2.495337270147502e-12,
      "normalizedBendingEnvelopeExponent": 0.020928299985826015
    }
  ],
  "exactLowerGrowth": 1.1547005383792515,
  "maxH": 1.7763568394002505e-14,
  "maxEnergy": 3.7192471324942744e-15,
  "maxShapeError": 1.1333791853785471e-13,
  "maxDetRelative": 1.074288830531836e-15,
  "maxDetAbsolute": 257
}
```
RESUME HERE: manager may independently audit fixed-L projection and inequality. Next synthesis question only if distinct from peer work: can a physically realized finite-speed energy-exchange mechanism stabilize logarithmic clock without selecting E=0? Do not pursue more symmetric amplitude sweeps. No gates changed.