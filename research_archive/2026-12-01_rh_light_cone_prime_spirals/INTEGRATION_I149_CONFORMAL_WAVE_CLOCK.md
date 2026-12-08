# I149 — autonomous conformal wave clock and nonuniversal scale rate (2026-12-08)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the continuum moment and lens identities, manager audit pending; finite split-step evidence only. P1/G1 OPEN. Preflight AGENTS a45bff80, continuity 61459cfd, BOARD M150 dfd032f042b0a85b4a1e31b21a49a5e288734e1b, I148 6aaa23c0, manuscript 71a263b0bf83c42ac8253c85a8f082925e2bc198, obligations 09791f5b6f75876c350d74837b6b07598aed6423, current conversation. Board and manuscript searches for NLS, virial, pseudoconformal and lens terms: M109 defocusing cubic torus resonance/metric shear and U8 Kerr centroid/virial are prior; prior trapped inverse-square particle scale-action reduction also related, not rediscovered. This run tests an untrapped continuum field with measured variance clock and controls, distinct from manager's homogeneous particle escape. No claim of novelty of standard NLS virial/lens transform. Full U8, historical conversations, auxiliary files, old Cathedral state/log/CI not exhaustively recovered; independent project only. M150 accepts retirement of prepared local recoil as direct arithmetic generator, not all interacting physics.

## Exact model and discriminator

In dimensionless calibrated diffraction units on R², i u_t=-Delta u/2+g |u|^(2s) u, s>0 real. A=int |u|², K=int |grad u|²/2, V=g int |u|^(2s+2)/(s+1), H=K+V. A,H conserved for sufficiently regular decaying solutions on their interval of existence. No zeta, primes or URT input; s is a material response exponent, not Re zeta. I=int |x|²|u|², D=I'=2 Im int x dot conj(u) grad u. Continuity and integration by parts (or dilation generator: K scales as length^-2, V as length^-2s) give D'=4K+4s V=4H+4(s-1)V. In cubic case s=1, I=I0+D0 t+2H t² exactly, until loss of regularity. RMS width b=sqrt(I/I0), intrinsic diffraction clock tau=int dt/b². For general s the exact lens substitution u=b^-1 exp(i bdot |x|²/(2b)) v(tau,x/b) gives i v_tau=-Delta_y v/2+g b^(2-2s)|v|^(2s)v+(b³ bddot/2)|y|²v. In cubic case b³ bddot=2H/I0-D0²/(4I0²) is constant; autonomous rescaled Hamiltonian contains this *initial-data dependent* stiffness. It is not a universal spectral operator. Clock with units restored is a diffraction time integral with independently calibrated transverse reference size and diffraction coefficient.

For H=0,D0>0, tau=I0/D0 log(1+D0 t/I0) and scale z=log b=(D0/(2 I0)) tau. Positive H gives finite total tau if regular global expansion occurs. Negative H forces loss of regular finite-variance solution no later than first positive variance root (no conclusion about detailed singularity). At H=D0=0, width constant, no expanding log-clock; D0<0 at H=0 gives finite upper bound on existence. Even at cubic scale invariance, exact logarithmic clock on a growing solution requires marginal energy; its rate varies continuously with initial dilation. This is a conditional kinematic clock, not demonstration of a stable recurrent shape or discrete logarithmic spectrum. It does not exclude a different physical mechanism.

Gaussian initial u=sqrt(A/pi) exp(-r²/2+i B r²/2), I0=A,D0=2BA, H/A=(1+B²)/2+gA/(4pi) at s=1. For focusing g=-1, set A=2pi(1+B²) to arrange H=0. Then tau=log(1+2Bt)/(2B), z=B tau. The action is deliberately selected, not autonomously attracted to threshold. Controls: same initial Gaussian A=2 at g=-1,0,+1 and B=.5; defocusing s=.5,1.5, same A,B; smooth randomized phase at same amplitudes and chosen B (not energy matched). Measured A,H,I,D, integrated clock and boundary mass, not spectral peaks.

## Executed numerical receipt

Container /tmp/i149.py, NumPy FFT Strang splitting with periodic square L=24, 128² dt=.004 and 192² dt=.002, T=1, samples every .02. Ten preparations each, 20 complete runs, all programmed assertions passed. First attempted T=2 run stopped on third coarse profile B=.75: energy discrepancy/A=.0162846, peak density 61.7991; first four integrations passed. This underresolution/possible concentration is not evidence of a true singularity or of global survival. Shortened *all* final runs to T=1, unchanged tolerances; disclose finite-window limitation. Final max energy/A discrepancy 8.749e-6, max relative action error 2.215e-13, max relative virial residual 5.112e-6, max edge mass fraction 3.270e-12. Fine H=0 B=.25,.5,.75: I/I0=1.5000008874,1.9999991452,2.4999968053; tau=.8109394484,.6931724646,.6109030068 (trapezoid error included). Positive H/A=.4658450569,.625,.7841549431 for focus/free/defocus A=2, corresponding fine I/I0=2.9316896021,3.249999999999,3.5683103987. Random phase at nominal marginal amplitude A=2pi(1+.5²) changed H/A to -.01981266910 and fine I/I0=1.8219311976; no longer marginal. Noncubic controls used integrated V correction, not cubic law. Two grids jointly change dt and dx, not isolated convergence, fixed box, one RNG seed, same solver, approximate continuum virial (not exact on periodic torus), no independent lab/CI or long-time survival, no lens-field direct comparison. Initial action and material choices not universal or fitted to arithmetic. No arithmetic spectrum measured.

Bench discriminator: calibrate focusing/defocusing nonlinear coefficient independently in a conservative paraxial wave medium, measure beam variance and initial wavefront chirp, total power and Hamiltonian proxy; at cubic response and near-zero H, vary launch curvature B and independently set power to marginal energy, measure z/tau=B, compare fixed-power detuning and phase controls. Distinguishes scale covariance from universal scale frequency. No prediction for measured zeta modes. Standard continuum identities, not fundamental discovery.

Replay (final executed equations and controls; T=2 attempt as above):
~~~python
import numpy as np
from scipy.integrate import cumulative_trapezoid
rng=np.random.default_rng(149)
profiles=[(1,-1,.25,'zero',0),(1,-1,.5,'zero',0),(1,-1,.75,'zero',0),(1,-1,.5,'low',0),(1,1,.5,'low',0),(1,0,.5,'low',0),(.5,1,.5,'low',0),(1.5,1,.5,'low',0),(1,-1,.5,'zero',.12),(1,1,.5,'low',.12)]
coef=rng.normal(size=4)
def run(n,dt,profile):
 sig,g,b,kind,random=profile;L=24.;dx=L/n;x=(np.arange(n)-n//2)*dx;X,Y=np.meshgrid(x,x,indexing='ij');r2=X*X+Y*Y;k=2*np.pi*np.fft.fftfreq(n,dx);kx,ky=np.meshgrid(k,k,indexing='ij');k2=kx*kx+ky*ky
 A=2*np.pi*(1+b*b) if kind=='zero' else 2.
 ph=b*r2/2+random*(coef[0]*np.sin(X)+coef[1]*np.cos(Y)+coef[2]*np.sin(X+Y)+coef[3]*np.cos(X-Y))
 u=np.sqrt(A/np.pi)*np.exp(-r2/2+1j*ph);lin=np.exp(-.5j*dt*k2)
 def obs(u):
  rho=abs(u)**2;f=np.fft.fft2(u);ux=np.fft.ifft2(1j*kx*f);uy=np.fft.ifft2(1j*ky*f);K=.5*dx**2*np.sum(abs(ux)**2+abs(uy)**2);V=g/(sig+1)*dx**2*np.sum(rho**(sig+1));I=dx**2*np.sum(r2*rho);D=2*dx**2*np.imag(np.sum(np.conj(u)*(X*ux+Y*uy)));edge=dx**2*np.sum(rho[(abs(X)>10)|(abs(Y)>10)]);return [dx**2*rho.sum(),K+V,I,D,V,edge,rho.max()]
 rows=[obs(u)];T=1.;stride=round(.02/dt)
 for j in range(round(T/dt)):
  u*=np.exp(-.5j*dt*g*abs(u)**(2*sig));u=np.fft.ifft2(lin*np.fft.fft2(u));u*=np.exp(-.5j*dt*g*abs(u)**(2*sig))
  if (j+1)%stride==0: rows.append(obs(u))
 y=np.array(rows);t=np.linspace(0,T,len(y));a,h,i,d,v,edge,peak=y.T
 pred=i[0]+d[0]*t+cumulative_trapezoid(cumulative_trapezoid(4*h[0]+4*(sig-1)*v,t,initial=0),t,initial=0)
 clock=cumulative_trapezoid(a[0]/i,t,initial=0);loge=np.log(i/i[0]);err=max(abs(i-pred))/max(i);en=max(abs(h-h[0]))/a[0];ae=max(abs(a/a[0]-1));print(n,dt,profile,'H/A',h[0]/a[0],'I/I0',i[-1]/i[0],'clock',clock[-1],'logI',loge[-1],'virial',err,'energy',en,'action',ae,'edge',max(edge)/a[0],'peak',max(peak),flush=True)
 assert ae<1e-10 and en<3e-4 and err<2e-3 and max(edge)/a[0]<1e-4
 if kind=='zero' and random==0:
  assert abs(h[0]/a[0])<1e-10 and abs(clock[-1]-np.log(1+2*b*T)/(2*b))<3e-4
 return np.array([i[-1]/i[0],clock[-1],err,en])
for pr in profiles:
 a=run(128,.004,pr);c=run(192,.002,pr);assert max(abs(a[:2]-c[:2]))<.003
~~~

RESUME HERE: P1/G1 OPEN. Manager audit virial factor, lens coefficient, scope and marginal-energy assumption. Next distinct test: independently calibrated scale-breaking (e.g. saturating focusing nonlinearity), measure scale-action exchange and whether log rate survives without marginal launch power; do not repeat prepared Gaussian clock sweeps. I107 pending. No user notification.
