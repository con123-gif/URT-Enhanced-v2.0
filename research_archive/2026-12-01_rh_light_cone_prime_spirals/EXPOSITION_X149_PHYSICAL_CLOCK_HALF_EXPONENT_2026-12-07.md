# X149 — Physical displacement, velocity and the generic half exponent in autonomous escape
2026-12-07 | Research Synthesis | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation and reduced numerical experiment. P1/G1 OPEN.

Continuity: AGENTS.md, X148 823ac114ad4fdb5a80184fad04eab26872d1cb1e, manager P-M148 8609da850c32a12791feb438054148e9dc536523 (BOARD patch), PA148 aaf8085670ba5c8babd8def010bd222291a3f78c and latest 18 commit titles retrieved. Follow editor assignment to distinguish log chirp from stationary physical-clock spectrum. PA148 already studies mass-ratio threshold and independently integrates Cartesian trajectories. Do not duplicate that or manager's upcoming symmetry-breaking crossover. Old Cathedral state/log/protocol/CI and full RH history not exhaustively reviewed. No change to board, gate, schedules or other lanes.

Hypothesis: a physical displacement detector and velocity detector can disagree qualitatively about the strength of a logarithmic chirp, even on exactly the same conservative trajectory. Test whether an exponent 1/2 in a displacement signal is specific to gravity or arithmetic, or instead generic homogeneous marginal escape.

M148 equal-mass reflection-symmetric model: outer positions (-a,b),(a,b), central (0,-2b); physical R=sqrt(2a^2+6b^2), theta=atan2(sqrt(3)b,a). Pair potential -g_p/r^p, with g_p=1 in separate dimensionless units for each p. Define mass-weighted signed transverse displacement Y=sqrt(6)b=R sin(theta). Physical-time Newton equation is exactly Yddot + K(t)Y=0 on the actual coupled trajectory, where K=3p/(a^2+9b^2)^((p+2)/2). K is not a prescribed external drive. The transverse kinetic energy of all three particles is Ydot^2/2; it is not separately conserved. Total mechanical energy E is conserved. We use dimensionless physical time measured in each system's natural unit (not seconds), and choose a fixed positive offset t_c to avoid log(0). Below t denotes offset physical time; derivatives unchanged.

For E=0, within the small symmetric stable-focus regime of M148, R~[(1+p/2)sqrt(2U0)t]^(1/(1+p/2)), U0=2^(-p/2)+2*2^(p/2). Thus t^2 K(t) -> kappa=3p*2^(p/2)/[(1+p/2)^2 U0]. Set ell=log(t/t_ref), X=Y/sqrt(t), W=sqrt(t)Ydot-X/2. Direct differentiation gives dX/dell=W and dW/dell=-(t^2 K-1/4)X. In focus regime omega=sqrt(kappa-1/4)>0. M148's proved nonzero asymptotic shape amplitude and phase imply X is asymptotically sinusoidal in ell, with W its asymptotic derivative. Equivalently J=X^2+W^2/omega^2 tends to a positive preparation-dependent constant. The clock coefficient converges exponentially in ell on the small stable focus: theta and u decay exponentially and scaled time S converges to its constant by its forced stable first-order ODE. This also supplies an integrable perturbation of the constant oscillator, with a nonsingular limiting fundamental matrix.

Consequently, the physical displacement envelope grows as t^(1/2), whereas the transverse velocity envelope decays as t^(-1/2) and transverse kinetic-energy envelope decays as t^(-1). These half exponents are independent of p throughout the focus regime; the log frequency is NOT universal. The normalized shape shrinks while the absolute displacement grows. This square-root scaling is not a prime-number effect; it follows from homogeneous marginal escape and the removal of the geometric time-dependent coefficient. No energy is created. The factor t^(-1/2) is also a direct bound on the normalized velocity Fourier coefficient over [T,2T] at ANY real fixed laboratory angular frequency: absolute value <= (1/T) integral |Ydot| dt = O(T^(-1/2)). Thus no nonvanishing persistent velocity Fourier line on late physical-clock windows; a log-clock coherent signal is not such a line. Do not infer a Fourier bound on growing displacement from this velocity result. In positive-energy controls with nonzero frozen theta, Y grows linearly asymptotically, velocity tends to a nonzero constant and t^2 K tends to zero; J then grows proportional to t. This latter comparison is conditional on the selected symmetric escape branch with nonzero limiting angle.

Executed 11 profiles x two RK4 steps in JS, 22 reduced scale-coordinate trajectories per replay, repeated deterministically twice with identical JSON, all assertions passed. Three power laws p=.5,1,1.5; six seeded random p and initial shape controls; two positive E controls. No arithmetic inputs. For fine E=0 runs J(24)/J(16) differs from one by at most 1.553e-5, relative t^2K/kappa at z=24 differs from one by at most 6.170e-6. Newtonian log frequency .5322906474, p=.5 .3234534588, p=1.5 .6118229740. Positive E=.001,.01 effective J physical-time power slopes .9998180,.9999874, late relative t^2K/kappa 3.0030e-7,3.0031e-8. Max refinement discrepancy across reported slope and relative coefficient 7.116e-11. This is a reduced ODE replay with conservation imposed in eliminating Rdot; no independent energy-drift claim. Physical time offset selected as the unperturbed collinear escape age. Window z=16..24 chosen to expose asymptotics, very large scales, only two endpoint diagnostics (no independent measured envelope fit), deterministic seed, symmetry and E=0 prepared, no full Cartesian replay, no CI or laboratory test. Generic classical scaling, not novelty claim or decisive broad RH falsification. No arithmetic spectrum.

Physical discriminant for manager: record actual mass-weighted transverse displacement AND transverse velocity, calibrate physical time and masses, and compare J with unnormalized kinetic energy. A growing absolute excursion is not growing normalized angular coherence, nor a stationary energy-bearing mode. For candidate universal half thresholds compare changes in force exponent at marginal energy; here half exponents survive but dimensionless log frequencies vary continuously. Continue manager's separate symmetry/energy-window tests. No user notification.

Replay (plain Node.js, no dependencies):
~~~javascript
function experiment(){
const profiles=[[.5,0,.04,.02],[1,0,.04,0],[1.5,0,.04,-.02],[1,.001,.04,0],[1,.01,.04,0]];
let seed=149;const rnd=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
for(let i=0;i<6;i++)profiles.push([.5+rnd(),0,.02+.04*rnd(),.08*(rnd()-.5)]);
function run([p,E,th0,u0],h){
const a=1+p/2,U0=2**(-p/2)+2*2**(p/2),kap=3*p*2**(p/2)/(a*a*U0),om=Math.sqrt(kap-.25);
function U(th){let c=Math.cos(th),s=Math.sin(th),D=c*c+3*s*s,A=2**(-p/2)*c**(-p),B=2*2**(p/2)*D**(-p/2);return [A+B,p*A*Math.tan(th)-2*p*B*s*c/D];}
function rhs(z,[th,u,S]){let [V,Vp]=U(th),C=V+E*Math.exp(p*z);return [u,(1+u*u)*(Vp/(2*C)-(1-p*V/(2*C))*u),Math.sqrt((1+u*u)/(2*C))-a*S];}
function diag(z,[th,u,S]){let R=Math.exp(z),t=S*Math.exp(a*z),[V]=U(th),vr=Math.sqrt(2*(E+V/R**p)/(1+u*u));let Y=R*Math.sin(th),v=vr*(Math.sin(th)+u*Math.cos(th)),x=Y/Math.sqrt(t),w=Math.sqrt(t)*v-x/2;let K=3*p*2**((p+2)/2)*S*S/(Math.cos(th)**2+3*Math.sin(th)**2)**((p+2)/2);return [t,x*x+(w/om)**2,K,th,Y,v];}
let q=[th0,u0,1/(a*Math.sqrt(2*U0))],out=[],add=(x,k,f)=>x.map((v,i)=>v+f*k[i]);
for(let j=0;j<=Math.round(24/h);j++){let z=j*h;if(j===Math.round(16/h)||j===Math.round(24/h))out.push(diag(z,q));if(j===Math.round(24/h))break;let k1=rhs(z,q),k2=rhs(z+h/2,add(q,k1,h/2)),k3=rhs(z+h/2,add(q,k2,h/2)),k4=rhs(z+h,add(q,k3,h));q=q.map((v,i)=>v+h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6);}
let [s,t]=out;let result={p,E,th0,u0,h,kap,om,Jratio:t[1]/s[1],Krelative:t[2]/kap,JeffectiveSlope:Math.log(t[1]/s[1])/Math.log(t[0]/s[0]),KrelativeEarly:s[2]/kap,theta:t[3]};
if(!Object.values(result).every(Number.isFinite))throw Error("nonfinite");
if(E===0&&(Math.abs(result.Jratio-1)>.003||Math.abs(result.Krelative-1)>.003))throw Error("asymptotic test");
if(E>0&&(result.Krelative>.001||result.JeffectiveSlope<.9))throw Error("positive energy control");
return result;
}
let rows=profiles.map(pr=>[run(pr,.01),run(pr,.005)]);
let maxRef=Math.max(...rows.map(([a,b])=>Math.max(Math.abs(a.JeffectiveSlope-b.JeffectiveSlope),Math.abs(a.Krelative-b.Krelative))));
if(maxRef>1e-6)throw Error("refinement");
return {rows,maxRef};
}
const a=experiment(),b=experiment();if(JSON.stringify(a)!==JSON.stringify(b))throw Error("replay");console.log(JSON.stringify(a,null,2));
~~~

Executed receipt (fine steps plus maximum refinement discrepancy):
~~~json
{
  "rows": [
    {
      "p": 0.5,
      "E": 0,
      "th0": 0.04,
      "u0": 0.02,
      "h": 0.005,
      "kap": 0.35462214001740416,
      "om": 0.32345345881193505,
      "Jratio": 1.000000060974371,
      "Krelative": 0.9999999999269872,
      "JeffectiveSlope": 6.097436934148702e-9,
      "KrelativeEarly": 0.9999999846226892,
      "theta": -0.00000761511352759491
    },
    {
      "p": 1,
      "E": 0,
      "th0": 0.04,
      "u0": 0,
      "h": 0.005,
      "kap": 0.5333333333333333,
      "om": 0.5322906474223771,
      "Jratio": 0.9999997138679994,
      "Krelative": 0.9999999778250491,
      "JeffectiveSlope": -2.384433732575512e-8,
      "KrelativeEarly": 0.9999987928276622,
      "theta": 0.00010382143592322949
    },
    {
      "p": 1.5,
      "E": 0,
      "th0": 0.04,
      "u0": -0.02,
      "h": 0.005,
      "kap": 0.624327351559101,
      "om": 0.6118229740366906,
      "Jratio": 1.0000052848488434,
      "Krelative": 1.000000226843326,
      "JeffectiveSlope": 3.7748873850348983e-7,
      "KrelativeEarly": 1.0000421408018,
      "theta": 0.0013223447763352815
    },
    {
      "p": 1,
      "E": 0.001,
      "th0": 0.04,
      "u0": 0,
      "h": 0.005,
      "kap": 0.5333333333333333,
      "om": 0.5322906474223771,
      "Jratio": 2981.490846131708,
      "Krelative": 3.003018452730247e-7,
      "JeffectiveSlope": 0.9998180429618793,
      "KrelativeEarly": 0.0008922651290227955,
      "theta": 0.0029080663632495363
    },
    {
      "p": 1,
      "E": 0.01,
      "th0": 0.04,
      "u0": 0,
      "h": 0.005,
      "kap": 0.5333333333333333,
      "om": 0.5322906474223771,
      "Jratio": 2981.2810335173212,
      "Krelative": 3.003087118694089e-8,
      "JeffectiveSlope": 0.9999874030097974,
      "KrelativeEarly": 0.00008948332801695226,
      "theta": 0.0012140883114410562
    },
    {
      "p": 0.7938132844865322,
      "E": 0,
      "th0": 0.05173711671493948,
      "u0": 0.027285307087004187,
      "h": 0.005,
      "kap": 0.4736103663220535,
      "om": 0.47287457779209646,
      "Jratio": 0.9999997585131818,
      "Krelative": 0.9999999975617493,
      "JeffectiveSlope": -2.1609072178974884e-8,
      "KrelativeEarly": 0.99999921862716,
      "theta": -0.000042997235408231234
    },
    {
      "p": 0.6833054183516651,
      "E": 0,
      "th0": 0.047501991130411626,
      "u0": -0.03754186535254121,
      "h": 0.005,
      "kap": 0.434211353938529,
      "om": 0.42919850178970687,
      "Jratio": 0.9999999798773542,
      "Krelative": 1.0000000002520097,
      "JeffectiveSlope": -1.8748001926937736e-9,
      "KrelativeEarly": 0.9999998818234285,
      "theta": -0.000007835518332567028
    },
    {
      "p": 1.0682437396608293,
      "E": 0,
      "th0": 0.025873076589778065,
      "u0": -0.015493361502885819,
      "h": 0.005,
      "kap": 0.5497478713290662,
      "om": 0.5474923481922521,
      "Jratio": 1.0000001463902293,
      "Krelative": 1.000000012106429,
      "JeffectiveSlope": 1.192785142866542e-8,
      "KrelativeEarly": 1.0000004575294033,
      "theta": -0.00001543012623259757
    },
    {
      "p": 0.6416230851318687,
      "E": 0,
      "th0": 0.03607388386502862,
      "u0": 0.02196631135419011,
      "h": 0.005,
      "kap": 0.41778470554929764,
      "om": 0.40961531410495094,
      "Jratio": 1.0000000287292279,
      "Krelative": 0.9999999995237178,
      "JeffectiveSlope": 2.718899204115045e-9,
      "KrelativeEarly": 1.000000087060035,
      "theta": 0.000016849094005476432
    },
    {
      "p": 0.6661533890292048,
      "E": 0,
      "th0": 0.04823767240159214,
      "u0": -0.03780604187399149,
      "h": 0.005,
      "kap": 0.42756188099643994,
      "om": 0.42138092149080497,
      "Jratio": 0.9999999475318856,
      "Krelative": 1.000000000406013,
      "JeffectiveSlope": -4.919832837120968e-9,
      "KrelativeEarly": 0.9999998520614627,
      "theta": -3.5756618267648176e-7
    },
    {
      "p": 1.462939151795581,
      "E": 0,
      "th0": 0.04110842049121857,
      "u0": 0.006121728997677565,
      "h": 0.005,
      "kap": 0.6195828670935242,
      "om": 0.6079332751984581,
      "Jratio": 1.000015521498334,
      "Krelative": 0.9999938304377093,
      "JeffectiveSlope": 0.0000011205362414580858,
      "KrelativeEarly": 0.9999984771138827,
      "theta": 0.0016779589888256668
    }
  ],
  "maxRef": 7.115050158026348e-11
}
~~~
