# P-U132 REVIEW — coherent phase energy with competing local repulsion
2026-12-07. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact restricted energy law and finite tests. No gate closure, priority claim, or schedule change. Read U131 commit 5e8f102 and live note, AGENTS, state/log/protocol/continuity excerpts, BOARD initial sections; latest unrelated CI PASS b165924, run 47940248101. Search after execution found two concurrent U132 notes (COHERENT_PACKET_INTERFERENCE and COHERENT_PAIR_PARITY, search ref 62687564); read both initial sections. Both report phase-dependent contraction/expansion for g=0. Classify this overlapping result as independent REVIEW: agrees, extends to g=.2, with much lower discrete stationary residual and fixed-norm static phase energy law. Historical retrieval incomplete; not a native Cathedral calculation.

Hypothesis: coherent overlap and local repulsion might generate a distinct phase-selected interaction energy minimum, beyond the parity effect and distinguishable-species monotone force. Use single matter field i psi_t=-Delta psi/2+(g rho-u)psi, u_tt=c²(Delta u-u+rho), rho=|psi|². Units screening length a, time ma²/hbar; g=.2, individual mass 30, c=4, selected rather than derived. No zeta/primes/RH input. Static mediator at initial time, u=(1-Delta)^(-1)rho, u_t=0. Independently solve stationary single packet via normalized preconditioned gradient iteration; mu=-.689863255, rms radius 1.46037884, residual <1e-9 on final grids.

Exact restricted energy prediction: for any real packets a,b, with fixed target norm F, set C=cos(theta), r=a²+b², h=2ab, D=int r, B=int h, psi=sqrt(F/(D+BC))(a+exp(i theta)b). Assume D>|B| (nonproportional packets). Let kinetic energy of unnormalized pair be t0+t1 C (t0=K(a)+K(b), t1=K(a+b)-t0), and Q(x,y)=int x[g y-(1-Delta)^(-1)y]. Eliminating the static mediator gives
E(C)=F(t0+t1 C)/(D+BC)+F²[Q(r,r)+2C Q(r,h)+C² Q(h,h)]/[2(D+BC)²].
Write numerator n0+n1 C+n2 C² over (D+BC)². Then E'(C)=[n1 D-2B n0+(2 n2 D-B n1)C]/(D+BC)³. Unless exactly flat, the restricted energy can have at most one interior extremum as a function of C. If both endpoint derivatives are strictly negative the lowest energy is in-phase, not a special intermediate golden angle. This is an exact algebraic consequence of quadratic density energy, not a law of spontaneous phase relaxation: energy is conserved and the packets can deform, move and exchange population. It does not rule out spacing extrema or nonquadratic/retarded dynamical mechanisms.

Executed four separation scans (17 phases each) on N96,L24, g=.2. Direct energies agree with independently computed coefficient formula within 3.02e-14. Endpoint derivatives E'(-1),E'(+1) and relative overlap B/D:
d3: -14.20397865,-5.08405456,.3624367599
d5: -1.73939006,-1.68489704,.0765026958
d7: -.176599505,-.182858325,.0112763170
d9: -.0158620434,-.0160149735,.00140552835
The derivative numerator is affine, so every phase between the endpoints is covered for these discrete profiles, not just the 17 sampled angles. No golden minimum in this restricted family. This is a physical preparation-energy prediction, measurable as work to impose a relative phase at fixed norm and shape, not evidence of equilibrium phase selection.

Executed ten final nonlinear trajectories (plus five preliminary completed trajectories; a sixth preliminary trajectory interrupted by execution timeout). Same norm 60, d=5, T=2, selected parameters. Diagnostic A=int |x| rho/60, central slab |x|<1 fraction, raw centroid. A is origin-centered width, not force. Final changes in A and initial energy:
N96,L24,dt=.02:
0 plain -.196351615, -16.71944924
pi/2 plain -.08301310, -15.00626433
pi plain +.031546255,-13.26323059
0 golden -.195344101,-16.51944924
0 power -.19435883,-16.51944924
0 random17 -.19395660,-16.51944924
0 random18 -.19427137,-16.51944924
N128,L32,dt=.01: 0 -.19636894, pi/2 -.08304027, pi +.031467778. Preliminary N192,L32,dt=.01 gave 0 -.196137349, pi/2 -.08296953; pi was interrupted by timeout, not counted. Preliminary N128,L32,dt=.02 gave 0 -.196351670, pi/2 -.08301315, pi +.031546210. Thus same-dx domain extension reproduced width changes within 1.5e-7 at dt=.02, and temporal refinement reduced sampled energy drift ~4-fold. The phase sign reversal survives local repulsion. Golden mask has no special advantage in the tested central fraction: final golden .146897403, power .14691830, random17 .14650168, random18 .14666361. All masks add .2 to total initial kinetic energy, preserve initial density, but do not match currents. Final run largest sampled energy error .00303813 (absolute), x total momentum error 8.95e-6 (coarse golden), norm error 5.79e-12; all coded guards passed. Quadrature phase moves centroid .137, so raw width is not variance. Coarse controls only; no refined golden run. Preliminary fine-resolution partial run was discarded from main matched comparison, not asserted complete.

Limitations: selected model parameters, static-mediator initial preparation (not a causal switch), finite periodic boundaries, non-dealiased Fourier splitting, one x-momentum diagnostic only, two random seeds, no matched incoherent trajectory, overlapping packets are individually stationary but pair is not, different initial energies for different relative phases, no long-time binding measurement, no actual logarithmic spectrum or prime emergence, no direct golden tunnel, no independent CI/laboratory validation. Phase selection law concerns the restricted static energy landscape, not general dynamics. No fundamental discovery or decisive broad falsification. Manager audit before promotion. Next distinct experiment: asymptotic separation dependence at matched zero COM momentum and incoherent control, or symmetry-breaking collisions; avoid another routine phase scan. Existing schedules and archive untouched.

## Reproducibility
Extract fence as u132_fast.py; run OPENBLAS_NUM_THREADS=1 python u132_fast.py. Executed final trajectory block in local container; phase_energy() executed separately with fresh N96 equilibrium. Earlier slower imaginary-time preparation was replaced by preconditioned residual iteration directly from Gaussian; preliminary results above are included for provenance but not part of final script. The script below combines the executed final blocks. No CI claim.
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.optimize import brentq

def grid(N,L):
 dx=L/N;x=(np.arange(N)-N//2)*dx;X,Y=np.meshgrid(x,x,indexing='ij');kx=2*np.pi*fftfreq(N,dx)[:,None];ky=kx.T;K=kx*kx+ky*ky
 I=lambda f:np.sum(f)*dx**2
 filt=lambda r:ifft2(fft2(r)/(1+K)).real
 kin=lambda p:float(I((fft2(p).conj()*fft2(p)).real*K)/(2*N*N))
 return dx,X,Y,kx,ky,K,I,filt,kin

def equilibrium(N,L,M=30,g=.2):
 dx,X,Y,kx,ky,K,I,filt,kin=grid(N,L);p=np.exp(-(X*X+Y*Y)/8);p*=np.sqrt(M/I(p*p));
 for j in range(4000):
  h=ifft2(fft2(p)*K/2).real+(g*p*p-filt(p*p))*p;mu=I(p*h)/M;res=np.sqrt(I((h-mu*p)**2)/M)
  if res<1e-9:break
  p-=.15*ifft2(fft2(h-mu*p)/(1+K/2)).real;p*=np.sqrt(M/I(p*p))
 assert res<1e-7
 print('equilibrium',N,L,mu,res,np.sqrt(I((X*X+Y*Y)*p*p)/M),flush=True)
 return p

def run(N,L,d,dt,theta,kind='plain',c=4,g=.2,T=2):
 dx,X,Y,kx,ky,K,I,filt,kin=grid(N,L);a=np.roll(cache[N,L],-round(d/2/dx),axis=0);b=np.roll(cache[N,L],round(d/2/dx),axis=0)
 p=a+np.exp(1j*theta)*b;p*=np.sqrt(60/I(abs(p)**2))
 if kind!='plain':
  R=np.hypot(X,Y);h=np.sqrt(R*R+.4**2);ang=np.arctan2(Y,X);env=R/h
  if kind=='golden': f=env*np.cos(ang-2*np.pi/np.log((1+np.sqrt(5))/2)*np.log(h))
  elif kind=='power':f=env*np.cos(ang-h**1.4)
  else:
   rng=np.random.default_rng(int(kind[6:]));f=env*sum(np.cos(ang-j*h+rng.uniform(0,2*np.pi))/j for j in range(1,6))
  e=kin(p);amp=brentq(lambda t:kin(p*np.exp(1j*t*f))-e-.2,0,8);p*=np.exp(1j*amp*f)
 r=abs(p)**2;u=filt(r);v=np.zeros_like(u);om=c*np.sqrt(1+K);co=np.cos(om*dt/2);si=np.sin(om*dt/2);ph=np.exp(-1j*dt*K/4)
 def obs():
  r=abs(p)**2;px=ifft2(1j*kx*fft2(p));ux=ifft2(1j*kx*fft2(u)).real;uy=ifft2(1j*ky*fft2(u)).real
  E=kin(p)+I(g*r*r/2+(ux*ux+uy*uy+u*u+v*v/c**2)/2-u*r);P=I((p.conj()*px).imag-v*ux/c**2)
  return np.array([I(r),E,P,I(r*abs(X))/60,I(r*(abs(X)<1))/60,I(r*X)/60])
 def free():
  nonlocal p,u,v
  p=ifft2(fft2(p)*ph);U=fft2(u);V=fft2(v);u=ifft2(co*U+si/om*V).real;v=ifft2(co*V-om*si*U).real
 o=obs();err=np.zeros(3)
 for j in range(round(T/dt)):
  free();r=abs(p)**2;p*=np.exp(1j*dt*(u-g*r));v+=dt*c*c*r;free()
  if (j+1)%round(.2/dt)==0:err=np.maximum(err,abs(obs()[:3]-o[:3]))
 q=obs();print('run',N,L,d,dt,theta,kind,'E',o[1],'initial',o[3:],'final',q[3:],'change',q[3:]-o[3:],'err',err,flush=True);assert err[0]<1e-8 and err[1]<.02 and err[2]<.005
 return q[3:]-o[3:]
cache={}
if __name__=='__main__':
 for N,L,dt in [(96,24,.02),(128,32,.01)]:
  cache[N,L]=equilibrium(N,L)
  for th in [0,np.pi/2,np.pi]:run(N,L,5,dt,th)
  if N==96:
   for kind in ['golden','power','random17','random18']:run(N,L,5,dt,0,kind)
def phase_energy(N=96,L=24):
 dx,X,Y,kx,ky,K,I,filt,kin=grid(N,L);p=cache.get((N,L));p=equilibrium(N,L) if p is None else p
 for d in [3.,5.,7.,9.]:
  a=np.roll(p,-round(d/2/dx),0);b=np.roll(p,round(d/2/dx),0);r=a*a+b*b;h=2*a*b;D=I(r);B=I(h);Q=lambda x,y:I(x*(.2*y-filt(y)));t0=kin(a)+kin(b);t1=kin(a+b)-t0;F=60.;q0=Q(r,r);q1=2*Q(r,h);q2=Q(h,h);n=np.array([F*t0*D+F*F*q0/2,F*(t0*B+t1*D)+F*F*q1/2,F*t1*B+F*F*q2/2]);m0=n[1]*D-2*B*n[0];m1=2*n[2]*D-B*n[1];errs=[]
  for th in np.linspace(0,np.pi,17):
   C=np.cos(th);z=a+np.exp(1j*th)*b;z*=np.sqrt(F/I(abs(z)**2));rr=abs(z)**2;e=kin(z)+Q(rr,rr)/2;pred=np.polynomial.polynomial.polyval(C,n)/(D+B*C)**2;errs.append(abs(e-pred))
  print('energy',d,'S/M',B/D,'derivative endpoints', (m0-m1)/(D-B)**3,(m0+m1)/(D+B)**3,'error',max(errs),flush=True);assert max(errs)<1e-10
if __name__=='__main__':phase_energy()
~~~
