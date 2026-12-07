# P-U132 — coherent same-field packet interference
2026-12-07. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped continuum moment identity and finite numerical tests; P1/G1 remain open. U131 commit 5e8f102 and U126 stationary branch read. AGENTS, excerpts of state/log/protocol/continuity/BOARD read; latest unrelated CI PASS f3951e0, run 47918432580. Independent RH physics lane, not a native Cathedral operator. No claim of priority, no gate or schedule changes.

Hypothesis: interference between two independently derived localized stationary packets can reverse the sign of their initial spatial compression even with an attractive mediator, and might select a spacing. Unlike U131 distinguishable components, evolve ONE coherent matter field with finite-speed mediator: i psi_t=-Delta psi/2-u psi; u_tt=c²(Delta u-u+|psi|²). Units a (screening length), ma²/hbar (time). Use g=0, inverse tail length k=.4, c=4 (selected parameters). Independently solve the stationary radial BVP by continuation from the cubic ground state, as in U126. Each packet mass 8.628302; prepare pair at separation d, normalize total mass to twice single mass regardless of relative phase. Initial u=(1-Delta)^(-1)|psi|², u_t=0, so not a causal switch-on test; subsequent evolution has finite mediator speed. No arithmetic inputs in dynamics. Golden phase mask compared with power-law and two random masks, each adds .04 kinetic energy to each isolated packet, before coherent combination.

Exact moment prediction on R² for sufficiently decaying smooth solutions: X2=int x² rho/M. Continuity gives X2'=2 int x Im(conj(psi) psi_x)/M, and momentum balance gives X2''=2 int [|psi_x|²+x rho u_x]/M. This is independent of c at the prepared static-mediator initial instant. It does not measure inter-lobe force separately from internal deformation or center-of-mass movement. For unmodulated real mirror-symmetric packets, initial X2'=0 for any relative phase: the cross current is even in x. Density and kinetic stress depend on cos(theta), and the initial mediator is linear in density. Thus with fixed pair mass the initial curvature is a rational function of cos(theta), with numerator at most quadratic and positive denominator proportional to squared unnormalized mass. There is no golden or RH-specific phase in this algebra. A sign switch is a physical phase-sensitive width prediction, not a new fundamental law or an arithmetic threshold.

Executed 19 trajectories, plus rerun of initial moment predictions for first 13 (remaining piped diagnostic deliberately truncated; BrokenPipeError on extra output only, not a failed primary trajectory). Stationary BVP plus 5 continuation solves passed convergence checks. Primary simulation T=2, sampled every .5; Fourier split step, periodic square. Results (d=10 unless specified; columns theta, mask, delta X2 at T=2):
N96,L48,dt=.025: 0 plain -.06578768; pi/2 plain -.00716830; pi plain +.06397587.
N144,L48,dt=.0125: 0 plain -.06598687; pi/2 plain -.00738382; pi plain +.06373338.
N180,L60,dt=.0125: 0 plain -.06598975; pi/2 plain -.00737386; pi plain +.06375728.
N144,L48,dt=.0125, pi/2 masks: golden +.00885601, power +.01150802, random17 +.01047035, random18 +.01108733.
N144,L48,dt=.0125 separation controls: d8 0 -.12103115, pi +.12230436; d12 0 -.03309651, pi +.03199217; d16 0 -.00754891, pi +.00735658. Sampled absolute response decreases with separation; no preferred discrete separation in these four samples (not a global monotonicity proof).
Initial curvature computed independently from moment identity at N144,L48: 0 -.0328992853, pi/2 -.00370967639, pi +.0316528396; golden +.00446497939, power +.00567447002, random17 +.00514671775, random18 +.00550154988. At t=.5, observed delta X2 values respectively -.00410679,-.00046053,+.00395830,+.00056374,+.00071337,+.00064634,+.00069104; agreement with half curvature times t² within about 0.9% for these seven. Initial masked X2' not necessarily zero; observed agreement is descriptive only. Phase reversal is robust under grid/time and domain refinement. Golden response is smaller than other matched isolated-energy masks, but all have the same sign, and total pair energy and momentum differ; no preferential golden mechanism established. Maximum sampled absolute norm drift 2.50e-12, energy drift 1.66e-5 (coarse), total x-momentum drift 1.06e-5 (golden mask); plain energy drift decreases ~4x on refinement. Quadrature phase has nonzero initial total momentum (~.688), so raw second moment is not variance; do not infer attraction from that alone. For 0 and pi unmodulated data symmetry makes COM motion negligible. No separate incoherent pair trajectory in this run; U131 is a different preparation and not a matched null. Nulls here are phase and separation controls, plus generic power-law/random masks.

Limitations: selected parameters, initial static mediator, periodic finite boundaries, short time, non-dealiased Fourier discretization, masked isolated energies not exactly matched pair energies or currents, two random seeds, no topological winding in this experiment, no direct golden tunnel or arithmetic spectrum, no laboratory/independent CI validation. Historical recovery incomplete. This is conventional coherent wave interference, not a fundamental discovery. Next: derive and independently test large-separation asymptotic coherent versus incoherent interaction at fixed individual norms and zero COM velocity, distinguish lobe motion from packet width. Manager audit significance before promotion. No user notification warranted.

## Reproducibility
Extract Python fence as u132.py and run OPENBLAS_NUM_THREADS=1 python u132.py. Executed in local container; code below includes optional diagnostic curvature print from second run.
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.fft import fft2,ifft2,fftfreq
from scipy.optimize import brentq

def stationary():
 x=np.linspace(0,25,701);h=2.3*np.exp(-x*x/2)
 a=solve_bvp(lambda x,y:np.vstack([y[1],(1-y[0]**2)*y[0]]),lambda a,b:[a[1],b[0]],x,np.vstack([h,-x*h]),S=np.diag([0.,-1.]),tol=1e-8,max_nodes=30000);assert a.success
 h,hp=a.sol(x);y=np.vstack([h,hp,h*h,2*h*hp]);S=np.diag([0.,-1.,0.,-1.])
 for k in [.025,.05,.1,.2,.4]:
  b=solve_bvp(lambda x,y:np.vstack([y[1],(1-y[2])*y[0],y[3],(y[2]-y[0]**2)/k**2]),lambda a,b:[a[1],a[3],b[0],b[2]],x,y,S=S,tol=1e-8,max_nodes=30000);assert b.success and max(b.y[0])>.05
  x,y=b.x,b.y
 return lambda r:.4/np.sqrt(2)*b.sol(np.minimum(.4*r,25))[0]

def run(N,L,dt,d,theta,kind,profile,c=4,T=2):
 dx=L/N;x=(np.arange(N)-N//2)*dx;X,Y=np.meshgrid(x,x,indexing='ij');k=2*np.pi*fftfreq(N,dx);kx=k[:,None];ky=k[None,:];K=kx*kx+ky*ky
 I=lambda a:np.sum(a)*dx**2
 def grad(p):a=fft2(p);return ifft2(1j*kx*a),ifft2(1j*ky*a)
 def ke(p):a,b=grad(p);return I(abs(a)**2+abs(b)**2)/2
 def prep(s):
  xx=X-s*d/2;r=np.hypot(xx,Y);p=profile(r).astype(complex)
  if kind!='plain':
   h=np.sqrt(r*r+.5**2);ang=np.arctan2(Y,xx);env=r/h
   if kind=='golden':f=env*np.cos(ang-2*np.pi/np.log((1+np.sqrt(5))/2)*np.log(h))
   elif kind=='power':f=env*np.cos(ang-h**1.4)
   else:
    rng=np.random.default_rng(int(kind[6:]));f=env*sum(np.cos(ang-j*h+rng.uniform(0,2*np.pi))/j for j in range(1,6))
   e=ke(p);a=brentq(lambda a:ke(p*np.exp(1j*a*f))-e-.04,0,4);p*=np.exp(1j*a*f)
  return p
 a,b=prep(-1),prep(1);single=I(abs(a)**2);p=a+np.exp(1j*theta)*b;p*=np.sqrt(2*single/I(abs(p)**2))
 r=abs(p)**2;u=ifft2(fft2(r)/(1+K)).real;v=np.zeros_like(u);om=c*np.sqrt(1+K);co=np.cos(om*dt/2);si=np.sin(om*dt/2);ph=np.exp(-1j*dt*K/4)
 def obs():
  r=abs(p)**2;px,py=grad(p);ux,uy=grad(u)
  E=I((abs(px)**2+abs(py)**2)/2+(abs(ux)**2+abs(uy)**2+u*u+v*v/c**2)/2-u*r);P=I((p.conj()*px).imag-v*ux.real/c**2)
  return I(X*X*r)/I(r),I(r),E,P
 def free():
  nonlocal p,u,v
  p=ifft2(fft2(p)*ph);U=fft2(u);V=fft2(v);u=ifft2(co*U+si/om*V).real;v=ifft2(co*V-om*si*U).real
 init=np.array(obs());px,_=grad(p);ux,_=grad(u);acc=2*I(abs(px)**2+X*abs(p)**2*ux.real)/I(abs(p)**2);print('acc',acc,flush=True);err=np.zeros(3);out=[]
 for j in range(round(T/dt)):
  free();v+=dt*c*c*abs(p)**2;p*=np.exp(1j*dt*u);free()
  if (j+1)%round(.5/dt)==0:
   o=np.array(obs());err=np.maximum(err,abs(o[1:]-init[1:]));out.append(o[0]-init[0])
 print(N,L,dt,d,round(theta,4),kind,'mass',round(single,8),'init',init.tolist(),'dX2',np.round(out,8).tolist(),'errors',err.tolist(),flush=True)
 return out,err
if __name__=='__main__':
 p=stationary()
 for N,L,dt in [(96,48,.025),(144,48,.0125),(180,60,.0125)]:
  for th in [0,np.pi/2,np.pi]:run(N,L,dt,10,th,'plain',p)
 for kind in ['golden','power','random17','random18']:run(144,48,.0125,10,np.pi/2,kind,p)
 for d in [8,12,16]:
  for th in [0,np.pi]:run(144,48,.0125,d,th,'plain',p)
~~~
