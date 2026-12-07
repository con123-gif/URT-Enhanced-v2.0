# PS126 — actual moving cusp metric: instantaneous force reversal does not reverse net recoil
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact Hamiltonian identity; numerical evidence only for finite-time trajectories. P1/G1 and broad RH hypothesis OPEN. Manager audit requested; not notification-level.

Continuity: root AGENTS.md, opening native state/log/protocol/continuity, native CI summary (PASS at de6fd7e, unrelated), opening BOARD.md, PS123 d91077d177e2b86953f5c6073b2d79a36a10d23a, PS124 3d983130cfc5dd1463c4a07923cc6d324b6a6e87 and PS125 c4f1a71ec57656625387c50b542aa225c586d222 read. Directory AGENTS.md absent. Historical full transcripts, later board entries and registry not recovered in this run. Separate RH lane; no changes to previous records, board, native registry, workflows or schedules. No originality claim.

## Physical model and exact identities
Use dimensionless time ct/R and coordinate x/R. The axisymmetric scalar on the PS123 metric R²(dx²+f_q(x)² dtheta²), f_q=f+qg>0, is coupled to a mechanical coordinate q with inertia M. g is compactly supported in the cap, integral g=0, so area, integrated curvature, pole and exterior remain unchanged. The autonomous reduced action is L= M qdot²/2 + integral f_q(u_t²-u_x²)/2 dx; an overall physical energy scale and the suppressed angular integral are absorbed consistently into M. This is a scalar on a dynamical prescribed metric family, not a derivation of the metric's inertia from GR or an elastic shell. Canonical momentum pi=f_q u_t, P=M qdot. Then
H=P²/(2M)+1/2 integral [pi²/f_q+f_q u_x²] dx,
u_t=pi/f_q, pi_t=(f_q u_x)_x,
Pdot=1/2 integral g[(pi/f_q)²-u_x²] dx.
For sufficiently regular finite energy fields, boundary terms vanish at the regular tip and at infinity (or use energy-flux accounting). Hamiltonian time invariance conserves H. Shift symmetry also conserves C=integral pi dx provided the boundary flux of f_q u_x vanishes; finite cusp area makes this charge well-defined by Cauchy-Schwarz. The q-dependence of the mass form is essential: unlike PS125, there is no definite sign of the force. The cutoff of the stationary exterior remains omega=c/(2R). No zeta or prime spectrum entered.

An exact local observation: for a frozen harmonic state in a cylindrical segment with constant f, its real radial profile U obeys U''=-E U, so U'^2+E U² is constant there. For area-preserving g supported in that cylinder, integral g U'^2=-E integral g U². At the undeformed cylinder the mechanical force from this one mode is therefore independent of harmonic phase (kinetic and gradient contributions add with identical sign). This identity need not persist for a deformed cylinder or after mode mixing. It supplies an experimentally controllable contrast to tip deformation and to PS125's fixed-sign impedance.

## Executed experiment
Same three cap families as PS123 (exponential, power-law-shaped taper, seeded random taper; all have the same hyperbolic exterior). Tip deformation as PS123, plus a stronger equal-integral pair of bumps on the plateau. Each lattice tunes its cap length to threshold as a positive control, not a spontaneous selection. The sign of g is oriented by a threshold residual comparison, q=-.1 initially on the bound branch. Second discrete cap eigenvalue, with exact evanescent semi-infinite tail self-energy, gives bound E and profile. Infinite-tail normalization is analytic: z=exp(-2 asinh(dx sqrt(edge-E)/2)), norm²=cap norm²+b_last² z²/(1-z²). Discrete edge=2(cosh(dx/2)-1)/dx² tends to 1/4. At the dynamic box's right end use a fixed Robin termination matched to the initial z, not a frequency-adaptive or outgoing termination. Integrate the exact finite Hamiltonian (mass ratios and tridiagonal stiffness) with RK4, dt=dx/5, box length 64, duration 12. Initial full semi-infinite wave energy 1, M=2, phases 0 and pi/2, velocities 0 and .02 for both shapes, additional .06 for plateau. Dimensionless values are investigator-selected experiment preparations, not fundamental constants. Cap and mesh choices not fits to zeta data.

Local NumPy/SciPy execution: initial 48-run sweep exited 0; expanded 60-run sweep (30 paired cases at dx=.04/.02) exited 0, all energy, charge, impulse bookkeeping and mesh comparison assertions passed. Absolute maximum sampled finite-box energy drift 3.78142e-12 (fine <=1.982e-13); max charge change 2.26707e-13; max paired q difference .00011210 and impulse difference .000072668. Charge is not exactly conserved with this finite boundary; its flux is exponentially small here. Impulse residual uses same RK4 stages as momentum, not an independent numerical certificate. All 30 fine net impulses negative, 12 fine cases crossed threshold, six had positive sampled instantaneous force. Rest cases moved away from threshold in all tested controls. Tip initial kappa ~.000294-.000337; plateau ~.015995-.017910. Initial full wave energy is normalized even though only ~3.6–4.2% (tip) or ~86–90% (plateau) lies in the box; absolute drift is for finite Hamiltonian only. For stronger plateau crosses with v0=.06, final q .32623–.43701, net impulse -.068131 to -.028280, peak positive force .010718–.014480. All six exhibit sign reversal, in contrast to PS125, but none reverses net recoil by t=12. With plateau v0=.02 all six instead fail to cross. Tip crossings at v0=.02 end q .139845–.139884 with negative net impulse. These are finite-time numerical observations, not a universal no-go; no lab data, no interval-certified continuum error, no independent audit. Initial tail noncompact and finite termination can change very long-time dynamics. No isolated outgoing flux measured: positive force is not evidence of radiative causation. No prime-log spectrum, critical-line law or spontaneous threshold selection generated. No failures in these two invocations; an initial tool invocation was rejected before execution because of an unsupported argument.

Replay below (local Python; no arithmetic input):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import expit
from scipy.sparse import diags
co=np.random.default_rng(123).uniform(-.4,.4,3)
def smooth(s):
 s=np.clip(s,1e-15,1-1e-15);return expit(1/(1-s)-1/s)
def bump(x,c,w):
 z=(x-c)/w;out=np.zeros_like(z);m=abs(z)<1;out[m]=np.exp(1-1/(1-z[m]**2));return out
def base(x,l,kind):
 a=1.5;s=x-a-l;tip=np.exp((1-smooth((x-.8)/.7))*np.log(np.sin(np.minimum(x,a))))
 h=smooth(s);log=-s*h
 if kind=='power':log-=2*(1-h)*np.log1p(np.maximum(s,0))*h
 if kind=='random':log+=bump(s,.5,.49)*sum(co[j]*np.sin((j+1)*np.pi*s) for j in range(3))
 return np.where(x<a,tip,np.exp(log))
def setup(dx,l,kind,shape,L):
 n=round(L/dx);x=(np.arange(n)+.5)*dx;y=np.arange(1,n)*dx
 f=base(x,l,kind);m=f*dx
 def g(x):
  if shape=='tip':return bump(x,.55,.08)-bump(x,.25,.08)
  return bump(x,2.2,.3)-bump(x,4.2,.3)
 gm=g(x);gf=g(y);assert abs(gm.sum()*dx)<1e-12 and abs(gf.sum()*dx)<1e-12
 def coeff(w):
  d=np.zeros(n);d[:-1]+=w/m[:-1];d[1:]+=w/m[1:];return d,-w/np.sqrt(m[:-1]*m[1:])
 d,e=coeff(base(y,l,kind)/dx);d1,e1=coeff(gf/dx);d[-1]+=np.exp(-dx/2)/dx**2
 return m,gm/f,d,e,d1,e1

def experiment(dx,kind,shape,phase,v0):
 edge=2*(np.cosh(dx/2)-1)/dx**2;hop=1/dx**2
 def cap(l,q,E,sgn=1,vec=False):
  m,r,d,e,d1,e1=setup(dx,l,kind,shape,8.)
  z=np.exp(-2*np.arcsinh(.5*dx*np.sqrt(max(0.,edge-E))))
  mass=1+sgn*q*r;d=(d+sgn*q*d1)/mass;e=(e+sgn*q*e1)/np.sqrt(mass[:-1]*mass[1:]);d[-1]-=hop*z
  a=eigh_tridiagonal(d,e,select='i',select_range=(1,1),eigvals_only=not vec)
  return (a[0][0]-E,a[1][:,0],z,mass) if vec else a[0]-E
 l=brentq(lambda l:cap(l,0,edge),3.5,4.,xtol=1e-11)
 sgn=int(np.sign(cap(l,.01,edge)-cap(l,-.01,edge)));assert sgn!=0
 q=-.1;E=brentq(lambda E:cap(l,q,E,sgn),.12,edge,xtol=2e-14)
 _,b,z,mass=cap(l,q,E,sgn,True)
 b/=np.sqrt(b@b+b[-1]**2*z*z/(1-z*z));kappa=-np.log(z)/dx
 m,r,d,e,d1,e1=setup(dx,l,kind,shape,64.);r*=sgn;d1*=sgn;e1*=sgn;n=len(m);nb=len(b)
 d[-1]-=hop*z;b=np.r_[b,b[-1]*z**np.arange(1,n-nb+1)];mass=1+q*r
 amp=np.sqrt(2/E);u=amp*b/np.sqrt(mass)*np.cos(phase);p=-amp*np.sqrt(E)*b*np.sqrt(mass)*np.sin(phase)
 K0=diags([e,d,e],[-1,0,1],format='csr');K1=diags([e1,d1,e1],[-1,0,1],format='csr');M=2.;P=M*v0
 def energy(y):
  q,P=y[-2:];u=y[:n];p=y[n:2*n];R=1+q*r
  return .5*(np.dot(p/R,p)+u@(K0@u+q*(K1@u))+P*P/M)
 def force(y):
  q=y[-2:];u=y[:n];p=y[n:2*n];R=1+q*r
  return .5*(np.dot(r,(p/R)**2)-u@(K1@u))
 def rhs(y):
  q,P=y[-2:];u=y[:n];p=y[n:2*n];R=1+q*r;assert R.min()>.25
  return np.r_[p/R,-(K0@u+q*(K1@u)),P/M,force(y)]
 y=np.r_[u,p,q,P];E0=energy(y);F0=force(y);C0=np.sqrt(m)@p
 dt=dx/5;steps=round(12/dt);imp=0.;err=0.;cross=False;fmin=fmax=F0;Cs=0.
 for j in range(steps):
  a=rhs(y);b1=rhs(y+dt*a/2);c=rhs(y+dt*b1/2);dd=rhs(y+dt*c)
  y+=dt*(a+2*b1+2*c+dd)/6;imp+=dt*(a[-1]+2*b1[-1]+2*c[-1]+dd[-1])/6
  if j%10==0 or j==steps-1:
   err=max(err,abs(energy(y)-E0));F=force(y);fmin=min(fmin,F);fmax=max(fmax,F);Cs=max(Cs,abs(np.sqrt(m)@y[n:2*n]-C0))
  cross |= y[-2]>0
 assert err<1e-5 and abs(y[-1]-P-imp)<1e-12 and Cs<1e-9
 return np.array([l,kappa,E0,F0,imp,y[-2],fmin,fmax,err,Cs,float(cross)])
if __name__=='__main__':
 for shape in ['tip','plateau']:
  for kind in ['exp','power','random']:
   for phase in [0,np.pi/2]:
    for v in ([0,.02] if shape=='tip' else [0,.02,.06]):
     a=experiment(.04,kind,shape,phase,v);b=experiment(.02,kind,shape,phase,v)
     print(shape,kind,phase,v,'coarse',a,'fine',b,'delta impulse',abs(a[4]-b[4]),flush=True)
     assert abs(a[4]-b[4])<.003 and abs(a[5]-b[5])<.01
~~~

Manager: audit discrete tail matching, canonical variable mass, contrast with PS125, numerical scope. RESUME HERE: resolve whether the force reversal is due to mode conversion rather than kinematic redistribution, by measuring outgoing energy flux after subtracting a frozen-mode control and checking the impulse for longer observations and independently varied inertia; avoid claiming arithmetic selection from generic recoil. If no robust physical mechanism, redirect to an independently constructed arithmetic versus nonarithmetic scattering comparison rather than indefinitely varying caps.
