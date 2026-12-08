# P-U139 — finite-speed field vortex splitting and spiral-phase projection
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for numerical scoped result only; no claim of novel vortex physics or RH. P1/G1 open. Read AGENTS, leading state/log/protocol/continuity and BOARD entries, U138 (46a118031ecbe3c7a7a42a627abeef9406cdff5f), latest unrelated Cathedral CI 48007828742 PASS on b280364. Commit searches for multiply charged, vortex splitting, relativistic vortex: recovered P-G16 6d68f3401bdf5c458e32a8b7f053d2b4972adca8 (near-BPS vortex splitting stiffness; not this ungauged model). U137/U138 are instantaneous point/finite-core drift, U66 previously tests GP dipole collision; no novelty claim, archive and board tail incompletely retrieved. This is a distinct finite-speed local PDE, not another centroid drift experiment. No protected files, prior notes, gate, queue or schedules changed.

## Hypothesis and independently derived prediction
Can coherent spiral twist stabilize interacting quantized circulation in a truly local wave field, rather than merely reduce its excitation of an unstable mode? Use global complex scalar field with energy E=int[|psi_t|²/2+|grad psi|²/2+(1-|psi|²)²/4] d²x. In physical length units ell, time ell/c, this gives psi_tt=lap psi+(1-|psi|²)psi, hyperbolic principal part with finite speed c, energy conserved with fixed boundary, global phase charge conserved only in absence of boundary flux. Choice of potential, ell and winding are investigator assumptions; no arithmetic input. Stationary n-vortex f(r)exp(in theta) satisfies f''+f'/r-n² f/r²+(1-f²)f=0, f(0)=0, f(R)=1. Perturbations u exp(i(n+m)theta)+conj(v) exp(i(n-m)theta) yield the real symmetric radial stiffness H with diagonal -radial_lap+(n±m)²/r²+2f²-1, off-diagonal f². Because the inertial dynamics are second order, a negative eigenvalue lambda predicts cosh(sqrt(-lambda)t) from zero initial velocity, not merely an energetic saddle. Growth rate in dimensional units c sqrt(-lambda)/ell. On a disk with a radial vortex, replacing the lowest eigenvector (u,v) by exp(i p(r))(u,v) leaves its local angular/potential energy unchanged and adds int r(p')²(|u|²+|v|²)dr to the Rayleigh quotient (real original components). However its projection onto the negative mode generally survives. A positive trial curvature is not stabilization. This is a test of phase-preparation effects, not an RH criterion. For m=2 the pattern orientation varies as -p/2; p=2*k*log(1+r) with k=pi/(2 log(phi)) represents regularized golden pitch asymptotically, not a literal logarithmic spiral at the origin. Golden is introduced only in the perturbation control, never the field law.

## Executed results
Local Python NumPy/SciPy. 52 radial mode solves (n=1,2,4; m=0..n+1; four combinations R=20,40 and h=.05,.025). Max eigen residual <1.3e-12, stationary discrete residual <1.2e-10. At R40,h=.025, n1 m0..2 lowest eigenvalues .003670399706,.000428255742,.016406030674. n2 m0..3: .003779307500,.000631256322,-.418701532312,.025137073871. n4 m0..5: .004102383143,.000987432322,-.177755346925,-.485737804595,-.777778813323,-.482041954222. At R20,h=.025 n2 m2 -.418701532291; doubling radius at fixed resolution changes it by 2.12e-11. Halving h at R40 changes it by 4.26e-5; not rigorous continuum certification. n1 finite-box positive results are only for sampled angular sectors.

14 phase-control Rayleigh evaluations at n2,m2,R40,h=.025: (curvature, squared overlap) flat (-.4187015323,1), golden (8.060319982,.0038139058), half-golden (1.702124310,.2756194841), ordinary logarithmic p=log(1+r) (-.2196323353,.8889409564), log5 (4.556142264,.0421883957), generic bounded power profile (.2245088725,.7976097149), eight smooth randomized controls curvature range [-.3228569276,8.6049192415], overlaps [.0600186512,.9650361131]. Phase controls not gradient-energy matched. Golden twist reduces projection, but does not make the underlying negative eigenvalue disappear.

Six full nonlinear Cartesian field trajectories (base, flat and golden preparations at h=.25 and .125, fixed square boundary; zero initial velocity; eps=1e-5; base-subtracted projection, time 0..10; fit log amplitude on [5,10]). Analytic rate from independent radial solve .6470715048.
h=.25: flat .6464345213, golden .6464281069; initial/final projection flat 1/321.45708, golden .0608050/19.6400. Relative total energy error 9.48e-10.
h=.125: flat .6467454302, golden .6467439117; flat 1/322.56896, golden .0607349/19.61435. Relative total energy error 5.78e-11.
Refined rates differ by ~1.52e-6 absolute despite opposite signs of initial trial curvature. The growth fit is a measurement, not a fitted input. The golden preparation reduces the unstable-mode seed by a factor ~16.5, not its rate; small initial projection predicts a delay in reaching a fixed small amplitude, approx log(1/.0607)/.647=4.33 time units, not directly tested beyond t=10. This provides a specific warning against mistaking finite-time spiral suppression for genuine stability. No zeta modes or prime statistics predicted; no substantial RH physical discovery. Conventional field instability, no user notification. 

Limitations: chosen ungauged scalar model and winding, isolated disk/box boundaries, finite lattice principal speed not exact continuum cone, radial cell-center centrifugal discretization, finite time, no direct nonlinear saturation or defect tracking, unmatched control gradient energies, no independent CI/lab or rigorous continuum enclosure, no test of all possible angular modes. Dynamic base is sampled radial solution, not exactly stationary on Cartesian grid, hence base subtraction. Energy drift is total relative energy not perturbation energy. Historical retrieval incomplete; no novelty claim. No literal interacting spiral background or golden tunnel coupling. Next distinct question should demand a measurable autonomous logarithmic/arithmetic frequency observable, not further parameter scans of this known model.

## Reproduction (executed)
Save first code block as u139.py, second as u139_dynamic.py; run OPENBLAS_NUM_THREADS=1 python u139.py then OPENBLAS_NUM_THREADS=1 python u139_dynamic.py. First preliminary phase control used p=k log(1+r); corrected to include m=2 and retained as half_gold. Assertions executed locally; this Markdown archive is not a registered CI check.

~~~python
import numpy as np
from scipy.sparse import diags,bmat
from scipy.sparse.linalg import spsolve,eigsh

def radial(R,N):
 h=R/N;r=(np.arange(N)+.5)*h; face=np.arange(1,N)*h
 d=(np.arange(N)*h+np.arange(1,N+1)*h)/(r*h*h);d[-1]+=R/(r[-1]*h*h)
 off=-face/(h*h*np.sqrt(r[:-1]*r[1:]));K=diags([off,d,off],[-1,0,1],format='csc');w=np.sqrt(r*h)
 b=np.zeros(N);b[-1]=2*R/(r[-1]*h*h)*w[-1]
 return r,w,K,b

def vortex(n,R,N):
 r,w,K,b=radial(R,N);A=K+diags(n*n/r**2); f=(r/np.sqrt(r*r+n*n))**n;z=w*f
 for i in range(80):
  f=z/w;g=A@z+(f*f-1)*z-b
  if np.max(abs(g))<2e-9:break
  dz=spsolve(A+diags(3*f*f-1),-g);a=1
  while np.linalg.norm(A@(z+a*dz)+(((z+a*dz)/w)**2-1)*(z+a*dz)-b)>np.linalg.norm(g):
   a*=.5
   if a<1e-8:raise RuntimeError('line search')
  z+=a*dz
 assert np.max(abs(g))<2e-9 and min(z)>0
 return r,w,K,z/w,np.max(abs(g))

def mode(n,m,r,K,f):
 D=diags(f*f);V=2*f*f-1
 H=bmat([[K+diags((n+m)**2/r**2+V),D],[D,K+diags((n-m)**2/r**2+V)]],format='csc')
 vals,vec=eigsh(H,k=2,sigma=-1.01,which='LM',v0=np.linspace(1,2,H.shape[0]));x=vec[:,0];res=np.linalg.norm(H@x-vals[0]*x)
 assert res<1e-7
 return vals,x,H,res

def run():
 for R,N in [(20,400),(20,800),(40,800),(40,1600)]:
  for n in [1,2,4]:
   r,w,K,f,stat=vortex(n,R,N)
   for m in range(0,n+2):
    v,x,H,res=mode(n,m,r,K,f);print('mode',R,N,n,m,*v, 'res',res,'stat',stat)
   if n==2 and R==40 and N==1600:
    v,x,H,res=mode(n,n,r,K,f);phi=(1+np.sqrt(5))/2;k=np.pi/(2*np.log(phi));s=np.log1p(r);rng=np.random.default_rng(139)
    phases={'flat':0*s,'gold_m2':2*k*s,'half_gold':k*s,'log1':s,'log5':5*s,'power':k*r/(1+r)}
    for i in range(8): phases[f'random{i}']=sum(rng.normal()*np.sin(j*s) for j in range(1,5))
    for name,p in phases.items():
     y=x*np.tile(np.exp(1j*p),2);q=np.vdot(y,H@y).real;over=abs(np.vdot(x,y))**2; print('control',name,q,over)
    assert v[0]<-.01
if __name__=='__main__':run()
~~~
~~~python
from u139 import *

def test(h):
 R=30.; r,w,K,f,stat=vortex(2,R,1200);vals,x,H,res=mode(2,2,r,K,f);u=x[:len(r)]/w;v=x[len(r):]/w
 L=16.;axis=np.linspace(-L,L,round(2*L/h)+1);X,Y=np.meshgrid(axis,axis);rr=np.hypot(X,Y);theta=np.arctan2(Y,X)
 bg=np.interp(rr,r,f,left=0,right=1)*np.exp(2j*theta)
 U=np.interp(rr,r,u,left=0,right=0);V=np.interp(rr,r,v,left=v[0],right=0)
 k=np.pi/(2*np.log((1+np.sqrt(5))/2));p=2*k*np.log1p(rr)
 raw=U*np.exp(4j*theta)+V;tw=U*np.exp(4j*theta+1j*p)+V*np.exp(-1j*p)
 for d in [raw,tw]:d[[0,-1],:]=0;d[:,[0,-1]]=0
 norm=lambda z:np.sqrt(np.sum(abs(z)**2)*h*h)
 raw/=norm(raw);tw/=norm(tw)
 def accel(z):
  a=np.zeros_like(z);c=z[1:-1,1:-1];a[1:-1,1:-1]=(z[2:,1:-1]+z[:-2,1:-1]+z[1:-1,2:]+z[1:-1,:-2]-4*c)/h**2+(1-abs(c)**2)*c;return a
 def energy(z,v):return h*h*(.5*np.sum(abs(v)**2)+.25*np.sum((1-abs(z)**2)**2))+.5*(np.sum(abs(np.diff(z,axis=0))**2)+np.sum(abs(np.diff(z,axis=1))**2))
 dt=h/5;eps=1e-5;z=[bg.copy(),bg+eps*raw,bg+eps*tw];vel=[np.zeros_like(bg) for _ in z];E0=[energy(a,b) for a,b in zip(z,vel)];a=[accel(q) for q in z];proj=lambda q:np.vdot(raw,q).real*h*h/eps
 t0=[];p0=[];p1=[];err=0
 for j in range(round(10/dt)+1):
  if j%max(1,round(.2/dt))==0:
   t0.append(j*dt);p0.append(proj(z[1]-z[0]));p1.append(proj(z[2]-z[0]));err=max(err,max(abs(energy(q,b)/e-1) for q,b,e in zip(z,vel,E0)))
  for i in range(3):
   vel[i]+=dt*a[i]/2;z[i]+=dt*vel[i];a[i]=accel(z[i]);vel[i]+=dt*a[i]/2
 t0=np.array(t0);p0=np.array(p0);p1=np.array(p1);sel=t0>=5
 growth=np.polyfit(t0[sel],np.log(abs(p0[sel])),1)[0];gt=np.polyfit(t0[sel],np.log(abs(p1[sel])),1)[0]
 print('dynamic',h,'pred',np.sqrt(-vals[0]),'fit',growth,gt,'projection initial/final',p0[0],p0[-1],p1[0],p1[-1],'energy error',err,flush=True)
 assert abs(growth/np.sqrt(-vals[0])-1)<.03
if __name__=='__main__':
 for h in [.25,.125]:test(h)
~~~
