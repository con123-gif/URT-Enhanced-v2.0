# P-U42 dipole work during causal screening — 2026-12-03
Manager handoff, P1/G1 OPEN. Read U40 and U41 banded replay f8eac0c0878cb4c8d44bf9f875f03eefee3ce7f8, root AGENTS, leading state/log/protocol/continuity, BOARD M47 tail. Separate Cathedral CI FAIL run 47154714453 left untouched per independent lane. Older archive search incomplete. First broader JS batch had syntax error then timeout, no accepted results; reduced to dipole probes here. No schedules changed.

Hypothesis: transient nonlinear radial screening can transfer energy to angular disturbances even if stationary Hessian positive. U40 action and causal radial evolution, U41 j=1 polar Hessian, regular singlet displacement with zero velocity, no arithmetic inputs. Polar diagonal (4/r²+B,2/r²+A,2/r²+C), cross -2sqrt(2)/r² and G, A=h²-1+k s², B=A+2h², C=k(h²-1)+3b s²+5d s⁴, G=2khs. For the infinitesimal probe Ytt=-H(t)Y, exact semidiscrete energy derivative Edot=Y^T Hdot Y/2, including off-diagonal work. This distinguishes background-to-probe work from energy production. Frozen uncondensed background is matched null; probe energy alone not conserved on evolving background. Full nonlinear backreaction not included. Also measure positive local displacement/velocity squared within r<=16 (dimensionless). Cavity 96 has estimated return from r=16 at t=160, cavity 48 at t=64; approximate only. Seven radial runs, 14 matched dipole probe trajectories, two resolutions, uncoupled and subthreshold, sextic and changed material/seed control (fixed illustrative values, not random ensemble). Peak is sampled max E/E0 including initial value; late maxima last 30 time units; work final integrated work/E0, err max relative energy ledger discrepancy. No continuum error enclosure or nonlinear stability, direct RH/golden interaction, empirical validation, arithmetic spectrum or universal law. Chosen action, cavity, material, seed, probe and windows investigator decisions.

Executed code (local JS, save u42.js then node u42.js):
~~~javascript
function run(R,dx,dt,k,b,d,seed,T=160){
const n=Math.round(R/dx)-1,iv=1/dx**2,Z=()=>new Float64Array(n),r=Z(),u=Z(),w=Z(),p=Z(),q=Z(),a=Z(),c=Z(),D=Z(),J=Z(),B=Z(),A=Z(),C=Z(),G=Z(),B0=Z(),A0=Z(),C0=Z(),G0=Z(),H=Z(),I=Z(),K=Z(),M=Z();
for(let i=0;i<n;i++){r[i]=(i+1)*dx;u[i]=r[i]**2/Math.sqrt(r[i]**2+2);}
const lap=(v,i,right=0)=>iv*((i?v[i-1]:0)-2*v[i]+(i<n-1?v[i+1]:right));
for(let it=0;it<15;it++){for(let i=0;i<n;i++){let h=u[i]/r[i];D[i]=2*iv+2/r[i]**2+3*h*h-1;J[i]=lap(u,i,R)-(2/r[i]**2+h*h-1)*u[i];}for(let i=1;i<n;i++){let f=-iv/D[i-1];D[i]+=f*iv;J[i]-=f*J[i-1];}J[n-1]/=D[n-1];for(let i=n-2;i>=0;i--)J[i]=(J[i]+iv*J[i+1])/D[i];for(let i=0;i<n;i++)u[i]+=J[i];}
let res=0;for(let i=0;i<n;i++){let h=u[i]/r[i];res=Math.max(res,Math.abs(lap(u,i,R)-(2/r[i]**2+h*h-1)*u[i]));A0[i]=h*h-1;B0[i]=3*h*h-1;C0[i]=k*(h*h-1);w[i]=1e-4*r[i]*Math.exp(-r[i]*r[i]/64)*(1+.12*Math.sin(seed*r[i]/7));}
function bg(){for(let i=0;i<n;i++){let h=u[i]/r[i],s=w[i]/r[i];A[i]=h*h-1+k*s*s;B[i]=A[i]+2*h*h;C[i]=k*(h*h-1)+3*b*s*s+5*d*s**4;G[i]=2*k*h*s;a[i]=lap(u,i,R)-(2/r[i]**2+A[i])*u[i];c[i]=lap(w,i)-(k*(h*h-1)+b*s*s+d*s**4)*w[i];}}
function Ebg(){let E=0;for(let i=0;i<n;i++){let U=u[i]-(i?u[i-1]:0),W=w[i]-(i?w[i-1]:0),h=u[i]/r[i],s=w[i]/r[i],v=h*h-1;E+=.5*(p[i]**2+q[i]**2+iv*(U*U+W*W))+h*h+r[i]**2*(v*v/4+k*v*s*s/2+b*s**4/4+d*s**6/6);}return dx*(E+.5*iv*((R-u[n-1])**2+w[n-1]**2));}
let probes=[];for(let frozen of [false,true]){let Y=[Z(),Z(),Z()],V=[Z(),Z(),Z()],F=[Z(),Z(),Z()];for(let i=0;i<n;i++)Y[2][i]=r[i]**2*Math.exp(-r[i]*r[i]/36);probes.push({Y,V,F,frozen,work:0,err:0,peak:1,localPeak:1,late:0,lateLocal:0});}
function force(P){const {Y,F,frozen}=P,aa=frozen?A0:A,bb=frozen?B0:B,cc=frozen?C0:C,gg=frozen?G0:G;for(let i=0;i<n;i++){let ir=1/r[i]**2,x=Y[0][i],y=Y[1][i],z=Y[2][i];F[0][i]=lap(Y[0],i)-(4*ir+bb[i])*x+2*Math.SQRT2*ir*y-gg[i]*z;F[1][i]=lap(Y[1],i)-(2*ir+aa[i])*y+2*Math.SQRT2*ir*x;F[2][i]=lap(Y[2],i)-(2*ir+cc[i])*z-gg[i]*x;}}
function meas(P){let e=0,l=0;for(let m=0;m<3;m++)for(let i=0;i<n;i++){let y=P.Y[m][i],v=P.V[m][i];e+=v*v-y*P.F[m][i];if(r[i]<=16)l+=y*y+v*v;}return [.5*dx*e,dx*l];}
bg();let e0=Ebg(),bgerr=0,maxs=0;for(let P of probes){force(P);[P.e0,P.l0]=meas(P);if(P.e0<=0)throw Error("initial E");}
for(let t=1;t<=Math.round(T/dt);t++){
H.set(A);I.set(B);K.set(C);M.set(G);
for(let P of probes)for(let m=0;m<3;m++)for(let i=0;i<n;i++){P.V[m][i]+=.5*dt*P.F[m][i];P.Y[m][i]+=dt*P.V[m][i];}
for(let i=0;i<n;i++){p[i]+=.5*dt*a[i];q[i]+=.5*dt*c[i];u[i]+=dt*p[i];w[i]+=dt*q[i];}bg();
for(let i=0;i<n;i++){p[i]+=.5*dt*a[i];q[i]+=.5*dt*c[i];}
for(let P of probes){if(!P.frozen){let work=0;for(let i=0;i<n;i++){let x=P.Y[0][i]-.5*dt*P.V[0][i],y=P.Y[1][i]-.5*dt*P.V[1][i],z=P.Y[2][i]-.5*dt*P.V[2][i];work+=(B[i]-I[i])*x*x+(A[i]-H[i])*y*y+(C[i]-K[i])*z*z+2*(G[i]-M[i])*x*z;}P.work+=.5*dx*work;}force(P);for(let m=0;m<3;m++)for(let i=0;i<n;i++)P.V[m][i]+=.5*dt*P.F[m][i];}
if(t%Math.round(1/dt)===0){bgerr=Math.max(bgerr,Math.abs(Ebg()-e0));for(let i=0;i<n;i++)maxs=Math.max(maxs,Math.abs(w[i]/r[i]));for(let P of probes){let [e,l]=meas(P);P.err=Math.max(P.err,Math.abs(e-P.e0-P.work)/P.e0);P.peak=Math.max(P.peak,e/P.e0);P.localPeak=Math.max(P.localPeak,l/P.l0);if(t*dt>=T-30){P.late=Math.max(P.late,e/P.e0);P.lateLocal=Math.max(P.lateLocal,l/P.l0);}}}
}
let out={R,dx,dt,k,b,d,seed,res,bgerr,maxs,probes:probes.map(({frozen,err,peak,localPeak,late,lateLocal,work,e0})=>({frozen,err,peak,localPeak,late,lateLocal,work:work/e0}))};if(res>1e-8||!Number.isFinite(bgerr)||bgerr>.001||out.probes.some(P=>!Number.isFinite(P.err)||P.err>.02))throw Error(JSON.stringify(out));return out;
}
const cases=[[96,0.4,0.08,0.5,1,0,0],[96,0.2,0.04,0.5,1,0,0],[48,0.4,0.08,0.5,1,0,0],[96,0.4,0.08,0,1,0,0],[96,0.4,0.08,0.2,1,0,0],[96,0.4,0.08,0.5,1,4,0],[96,0.4,0.08,0.63,1.7,0,3]];
for(const c of cases)console.log(JSON.stringify(run(...c)));
~~~

Receipt:
~~~json
[
  {
    "R": 96,
    "dx": 0.4,
    "dt": 0.08,
    "k": 0.5,
    "b": 1,
    "d": 0,
    "seed": 0,
    "res": 1.3353270617336935e-13,
    "bgerr": 2.3715691099823744e-7,
    "maxs": 0.3467511545350882,
    "probes": [
      {
        "frozen": false,
        "err": 0.00022895124785499754,
        "peak": 1.0019404469182167,
        "localPeak": 1,
        "late": 1.0019404469182167,
        "lateLocal": 0.000005871120622112522,
        "work": 0.0017410556414920403
      },
      {
        "frozen": true,
        "err": 0.00022895116923788003,
        "peak": 1,
        "localPeak": 1,
        "late": 0.9998805293369589,
        "lateLocal": 0.000006873700765734023,
        "work": 0
      }
    ]
  },
  {
    "R": 96,
    "dx": 0.2,
    "dt": 0.04,
    "k": 0.5,
    "b": 1,
    "d": 0,
    "seed": 0,
    "res": 6.702998434116611e-13,
    "bgerr": 5.951369530521333e-8,
    "maxs": 0.34867073602817933,
    "probes": [
      {
        "frozen": false,
        "err": 0.00005655706452649189,
        "peak": 1.002035088551057,
        "localPeak": 1,
        "late": 1.002035088551057,
        "lateLocal": 0.000012314270398308334,
        "work": 0.0017428363210555977
      },
      {
        "frozen": true,
        "err": 0.000056557042390837565,
        "peak": 1,
        "localPeak": 1,
        "late": 0.9999700569842634,
        "lateLocal": 0.000014417906020605677,
        "work": 0
      }
    ]
  },
  {
    "R": 48,
    "dx": 0.4,
    "dt": 0.08,
    "k": 0.5,
    "b": 1,
    "d": 0,
    "seed": 0,
    "res": 7.50900636971568e-14,
    "bgerr": 5.389683792600408e-7,
    "maxs": 0.34668754039925437,
    "probes": [
      {
        "frozen": false,
        "err": 0.00023038626603813742,
        "peak": 1.0455279376041695,
        "localPeak": 1,
        "late": 1.0233070095641295,
        "lateLocal": 0.0003127440835013993,
        "work": 0.022345259224263194
      },
      {
        "frozen": true,
        "err": 0.00023182331053399032,
        "peak": 1,
        "localPeak": 1,
        "late": 0.9999930331699887,
        "lateLocal": 0.0007290134934315366,
        "work": 0
      }
    ]
  },
  {
    "R": 96,
    "dx": 0.4,
    "dt": 0.08,
    "k": 0,
    "b": 1,
    "d": 0,
    "seed": 0,
    "res": 1.3353270617336935e-13,
    "bgerr": 2.1884716261411086e-12,
    "maxs": 0.0000947815122313987,
    "probes": [
      {
        "frozen": false,
        "err": 0.0002913075687724722,
        "peak": 1,
        "localPeak": 1,
        "late": 0.9998447727014278,
        "lateLocal": 0.000005989409216276281,
        "work": -1.4238640100306635e-8
      },
      {
        "frozen": true,
        "err": 0.0002913075676325231,
        "peak": 1,
        "localPeak": 1,
        "late": 0.9998447869692906,
        "lateLocal": 0.000005989409217885453,
        "work": 0
      }
    ]
  },
  {
    "R": 96,
    "dx": 0.4,
    "dt": 0.08,
    "k": 0.2,
    "b": 1,
    "d": 0,
    "seed": 0,
    "res": 1.3353270617336935e-13,
    "bgerr": 1.0231815394945443e-12,
    "maxs": 0.0001081457305592976,
    "probes": [
      {
        "frozen": false,
        "err": 0.00027772472776727925,
        "peak": 1,
        "localPeak": 1,
        "late": 0.9998606841986183,
        "lateLocal": 0.000006336864778699858,
        "work": -2.6006466079797324e-8
      },
      {
        "frozen": true,
        "err": 0.00027772471414238675,
        "peak": 1,
        "localPeak": 1,
        "late": 0.999860709833358,
        "lateLocal": 0.000006336065453516998,
        "work": 0
      }
    ]
  },
  {
    "R": 96,
    "dx": 0.4,
    "dt": 0.08,
    "k": 0.5,
    "b": 1,
    "d": 4,
    "seed": 0,
    "res": 1.3353270617336935e-13,
    "bgerr": 2.2266723931352317e-7,
    "maxs": 0.31049098423635685,
    "probes": [
      {
        "frozen": false,
        "err": 0.00022895123872275,
        "peak": 1.0018072261659312,
        "localPeak": 1,
        "late": 1.0018072261659312,
        "lateLocal": 0.000005899091836669613,
        "work": 0.001738525473199393
      },
      {
        "frozen": true,
        "err": 0.00022895116923788003,
        "peak": 1,
        "localPeak": 1,
        "late": 0.9998805293369589,
        "lateLocal": 0.000006873700765734023,
        "work": 0
      }
    ]
  },
  {
    "R": 96,
    "dx": 0.4,
    "dt": 0.08,
    "k": 0.63,
    "b": 1.7,
    "d": 0,
    "seed": 3,
    "res": 1.3353270617336935e-13,
    "bgerr": 0.000002334607728471383,
    "maxs": 0.3559882005255671,
    "probes": [
      {
        "frozen": false,
        "err": 0.0002136336548119164,
        "peak": 1.0019151909921749,
        "localPeak": 1,
        "late": 1.0016082072964279,
        "lateLocal": 0.000007241057880708752,
        "work": 0.001599547092723202
      },
      {
        "frozen": true,
        "err": 0.00021363300447689018,
        "peak": 1,
        "localPeak": 1,
        "late": 0.9998868112216611,
        "lateLocal": 0.000007102587034869079,
        "work": 0
      }
    ]
  }
]
~~~
RESUME HERE: compare dipole work and local retention to frozen controls; independent audit pending. Next test compact nonspherical perturbations closer to screening core or move to distinct reciprocal geometry if no durable amplification. No fundamental discovery or broad falsification.
