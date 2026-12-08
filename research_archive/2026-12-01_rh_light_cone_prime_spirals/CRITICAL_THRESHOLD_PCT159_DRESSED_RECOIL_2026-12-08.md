# PCT159 — dressed radiation reaction and anchored momentum exchange
2026-12-08. Critical Threshold lane; manager handoff M161. P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact balance identities and finite numerical experiments, not a new fundamental law. Read AGENTS, leading state/log, Cathedral protocol, continuity, board head/tail and predecessor PCT158 (abd8a9c480bdb1f985b81724f0f4506cc17ab95a). Latest unrelated Cathedral CI 48048486068 PASS; does not validate this work. Historical archive/registry inspection incomplete. No changes to board, schedules, protected files or gates. Distinct from manager's mobile planar point centers.

Hypothesis: outgoing wave energy slows a freely moving dressed probe according to its total velocity-dependent inertia, not bare mass; a critical numerical fraction should not be assumed. Model inherited from PCT158 in reference units c=rho=1: f(x,X)=G(X)h(x-X), r=u_x-f, p=u_t, p_t=r_x, r_t=p_x-f_X V, M Vdot=integral r f_X dx. G=g outside a compact anchored spatial disturbance, h unit-integral Gaussian width s. No arithmetic inputs. R=p+r, L=p-r propagate left/right with sources -f_t,+f_t. Total E=M V²/2+integral (R²+L²)/4. Canonical momentum P=M V-integral p(r+f)=M V+integral [(L²-R²)/4-p f]. Integration by parts yields Pdot=integral r (f_X+f_x) dx=integral r G'(X)h dx, plus boundary flux for a finite interval. The stationary anchor can exchange momentum while doing no work. Free outgoing waves carry P_rad=E_right-E_left in these units. This is not conservation of probe plus wave momentum alone.

Uniform dressed profile R=-v f/(1+v), L=-v f/(1-v). Put A=integral (g h)^2=g²/(2 sqrt(pi) s). Exact dressed energy and momentum E_d=M v²/2+A v²(1+v²)/(2(1-v²)^2), P_d=M v+A v/(1-v²)^2. E_d'=v P_d' and P_d'=M+A(1+3v²)/(1-v²)^3>0 for |v|<1. If the probe starts and ends outside the modulation and outgoing pulses separate, E_d(v_f)+E_rad=E_d(v_i), P_d(v_f)+P_rad-P_d(v_i)=integrated anchor force. At finite separation retain cross terms explicitly; no assumption of exact asymptotic separation. Weak backreaction prediction delta v=-E_rad,driven/(v_i P_d'(v_i)); bare-mass null delta v=-E_rad,driven/(v_i M). These are first-order approximations in energy loss with the driven pulse used as an additional approximation; changing mass can affect radiation itself. PCT158 driven pulse convolution supplies independent reference. Measurable by independently calibrating source profile, speed, and bare mass, then measuring outgoing acoustic energy and final probe velocity; anchor impulse can be independently measured with a force sensor. No special threshold at 1/2 and no logarithmic spectrum identified.

Executed /tmp/pct159.py in local Python NumPy/SciPy, 48 autonomous simulations: four profiles (uniform, bump, seeded random, generic inverse-index power), velocities .35,.65, masses .1,.5,2, grid steps .05,.025. Nonuniform profiles matched spatial RMS derivative, not amplitude. All final assertions passed on first execution. Maximum sampled absolute energy and momentum balance errors 7.443252419865598e-6,7.324048222178054e-6; fine maxima 1.8702518020316528e-6,1.8399810428062439e-6. Relative to measured radiation the final energy/momentum residuals max .0035736375411/.0035955243703 coarse, .0009017381601/.0009066295323 fine. Finite-separation energy cross term max .0189754547539 relative to radiation. Max uniform velocity drift 3.15122693219e-5; max uniform radiation 5.24177637561e-9 vs min modulated .00018763450531. Across 18 fine modulated runs median relative velocity prediction error .0648229136883 dressed vs .278327836091 bare, maximum .704060534634 vs 7.77832724791. At v=.65 bump M=.1,.5,2 actual delta v=-.0022005830991,-.00215561798465,-.00081241717823, dressed driven estimates -.00374992681237,-.00211086846318,-.00079984698975, bare -.0193174385802,-.00386348771603,-.000965871929008. Radiation .0007410792140,.00128484728345,.00128393801547 vs prescribed .00125563350771. At v=.35 bump M=.1,.5,2 actual delta v=-.00318031699063,-.00115682616626,-.00033685004029, dressed -.00416678673367,-.00124971633662,-.00034472197455, bare -.00714045359694,-.00142809071939,-.00035702267985. Strong backreaction spoils prescribed-motion approximation for small mass; not a precision universal drag law. Momentum impulse integrated independently from local force, not inferred from final velocity, but same numerical solver. Discrete conservation/decomposition checks are not independent laboratory validation. Investigator-selected mass, width, modulation, one random seed, finite observation duration and grid; no independent CI or novelty claim. No substantial fundamental discovery or decisive broad falsification. Next: isolate low-mass backreaction by reducing modulation amplitude systematically and testing convergence of the dressed linear-response prediction; distinguish transient acceleration in local dressing from irreversible outgoing energy. No RH conclusion.

Replay (executed; writes full 48 rows):
~~~python
import numpy as np,json
from scipy.ndimage import gaussian_filter1d
from scipy.integrate import quad
s,g,eps,x0=.5,.25,.035,-10.
rng=np.random.default_rng(159)
co={'uniform':np.zeros(4),'bump':np.array([1.,0,0,0]),'power':1/np.arange(1,5,dtype=float),'random':rng.normal(size=4)}
w=np.pi*np.arange(1,5)/5
def raw(X,b):
 if abs(X)>=5:return 0.,0.
 z=np.pi*X/10; c=np.cos(z); S=np.cos(w*X)@b; D=-np.sin(w*X)@(b*w)
 return c**4*S,c**4*D-4*np.pi/10*c**3*np.sin(z)*S
for n,b in co.items():
 rms=np.sqrt(quad(lambda x:raw(x,b)[1]**2,-5,5,epsabs=1e-12)[0]/10)
 if rms:co[n]=b/rms
A=g*g/(2*np.sqrt(np.pi)*s)
def Ed(v,M):return M*v*v/2+A*v*v*(1+v*v)/(2*(1-v*v)**2)
def Pd(v,M):return M*v+A*v/(1-v*v)**2
def inertia(v,M):return M+A*(1+3*v*v)/(1-v*v)**3
def exact(v,b):
 dy=.005;y=np.arange(-100,100,dy);out=[]
 for a,sign in [(1+v,1),(1-v,-1)]:
  X=sign*v*y/a;D=np.array([raw(q,b)[1] for q in X]);pulse=gaussian_filter1d(v*g*eps*D/a**2,s/dy,mode='constant',truncate=8)
  out.append(dy*np.sum(pulse*pulse)/4)
 return out
def run(v,M,b,dx):
 T=(5-x0)/v+42; x=np.arange(-110,110+dx/2,dx); N=len(x)
 def src(X):
  i=max(0,int(np.floor((X-8*s-x[0])/dx)));j=min(N,int(np.ceil((X+8*s-x[0])/dx))+1)
  z=x[i:j]-X;h=np.exp(-.5*(z/s)**2)/(np.sqrt(2*np.pi)*s);a,d=raw(X,b);G=g*(1+eps*a);Gp=g*eps*d
  f=np.zeros(N);f[i:j]=G*h
  fx=(Gp+G*z/s**2)*h
  return f,i,j,fx,Gp*h
 X=x0;V=v;f,i,j,fx,ga=src(X);R=-v*f/(1+v);L=-v*f/(1-v)
 F=dx*np.sum((R[i:j]-L[i:j])*fx/2);anchor=dx*np.sum((R[i:j]-L[i:j])*ga/2)
 imp=0.;escE=0.;escP=0.; maxE=0.;maxP=0.
 def ep(R,L,f,V):
  return M*V*V/2+dx*np.sum(R*R+L*L)/4,M*V+dx*np.sum((L*L-R*R)/4-(R+L)*f/2)
 E0,P0=ep(R,L,f,V)
 for k in range(int(np.ceil(T/dx))):
  Xn=X+dx*V+dx*dx*F/(2*M);fn,i,j,fx,ga=src(Xn);df=(fn-f)/2
  R-=df;L+=df
  a=dx*R[0]**2/4;z=dx*L[-1]**2/4;escE+=a+z;escP+=z-a
  R[:-1]=R[1:];R[-1]=0.;L[1:]=L[:-1];L[0]=0.
  R-=df;L+=df
  r=(R[i:j]-L[i:j])/2;Fn=dx*np.sum(r*fx);an=dx*np.sum(r*ga)
  V+=dx*(F+Fn)/(2*M);imp+=dx*(anchor+an)/2
  X,f,F,anchor=Xn,fn,Fn,an
  if k%20==0:
   E,P=ep(R,L,f,V);maxE=max(maxE,abs(E+escE-E0));maxP=max(maxP,abs(P+escP-P0-imp))
 Rd=-V*f/(1+V);Ld=-V*f/(1-V);a=R-Rd;z=L-Ld
 rad=dx*np.sum(a*a+z*z)/4+escE;prad=dx*np.sum(z*z-a*a)/4+escP
 crossE=dx*np.sum(a*Rd+z*Ld)/2
 crossP=dx*np.sum((z*Ld-a*Rd-(a+z)*f)/2)
 E,P=ep(R,L,f,V);maxE=max(maxE,abs(E+escE-E0));maxP=max(maxP,abs(P+escP-P0-imp))
 return dict(vfinal=V,X=X,rad=rad,prad=prad,crossE=crossE,crossP=crossP,imp=imp,maxE=maxE,maxP=maxP,energy_res=Ed(V,M)-Ed(v,M)+rad+crossE,momentum_res=Pd(V,M)-Pd(v,M)+prad+crossP-imp)
if __name__=='__main__':
 rows=[]
 for name,b in co.items():
  for v in [.35,.65]:
   pred=sum(exact(v,b))
   for M in [.1,.5,2.]:
    for dx in [.05,.025]:
     r=run(v,M,b,dx);r.update(name=name,v=v,M=M,dx=dx,pred_rad=pred,pred_dv=-pred/(v*inertia(v,M)),bare_dv=-pred/(v*M));rows.append(r)
     print(name,v,M,dx,'dv',r['vfinal']-v,'pred',r['pred_dv'],'rad',r['rad'],'Eerr',r['maxE'],'Perr',r['maxP'],flush=True)
 json.dump(rows,open('/tmp/pct159.json','w'),indent=2)
 f=[r for r in rows if r['dx']==.025 and r['name']!='uniform'];u=[r for r in rows if r['dx']==.025 and r['name']=='uniform']
 err=lambda r,key:abs((r['vfinal']-r['v'])-r[key])/abs(r['vfinal']-r['v'])
 print('max balance E P',max(r['maxE'] for r in rows),max(r['maxP'] for r in rows),'fine',max(r['maxE'] for r in f),max(r['maxP'] for r in f))
 print('max rel prediction dressed bare',max(err(r,'pred_dv') for r in f),max(err(r,'bare_dv') for r in f),'median',np.median([err(r,'pred_dv') for r in f]),np.median([err(r,'bare_dv') for r in f]))
 print('max uniform drift',max(abs(r['vfinal']-r['v']) for r in u),'max uniform rad',max(r['rad'] for r in u),'min mod rad',min(r['rad'] for r in f),'max relative cross',max(abs(r['crossE'])/r['rad'] for r in f))
 print('max rel energy momentum residual',max(abs(r['energy_res'])/r['rad'] for r in f),max(abs(r['momentum_res'])/r['rad'] for r in f))
 assert all(r['X']>10 and r['vfinal']>0 for r in rows)
 assert max(r['maxE'] for r in rows)<1e-4 and max(r['maxP'] for r in rows)<1e-4
 assert max(r['rad'] for r in u)<min(r['rad'] for r in f)/100
 assert np.median([err(r,'pred_dv') for r in f])<np.median([err(r,'bare_dv') for r in f])/3
~~~
