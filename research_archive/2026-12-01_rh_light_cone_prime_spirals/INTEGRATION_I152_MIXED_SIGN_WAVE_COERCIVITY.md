# I152 — mixed-sign reciprocal waves: coercivity prevents localized scale selection
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result; manager audit requested. P1/G1 OPEN.

Preflight: root AGENTS and CONTINUITY (61459cfd), BOARD 2e3d347d38b446a00fbde6a0922dcdc308e01112, MANUSCRIPT 62e9e7cf426ff73ddbf43a1817b30d5b864e1aa5, OBLIGATIONS 2d26af26bdc2116550d907f6f820f64b2181e570, I151 50c7405d760addc71ee1728a5ba91c858f9901c2. M9 soliton collision, M152 prepared binary clock, I149 scalar critical clock, I150 saturation, I151 nonnegative vector expansion and M153 audit reviewed by record/search. Distinct extension: signed interaction energy, not another prepared cluster. Earlier full transcripts, auxiliary specialist notes, unrelated Cathedral state/log/CI not comprehensively retrieved; no literature novelty asserted. No primes or zeta inputs.

## Model and exact discriminator
Same autonomous two-envelope R² NLS as I151, i u_j,t=-Delta u_j/2+(g_j rho_j+h rho_other)u_j, rho_j=|u_j|², but arbitrary real self and reciprocal cross coefficients. Same independently calibrated length L, time L²/D, density D/(g_ref L²) units; g_j,h dimensionless ratios. Masses M_j>0 and H=K+V conserved; K=sum ||grad u_j||²/2, V=int (g1 rho1²+g2 rho2²+2h rho1rho2)/2 can be negative. For finite variance regular solutions, I=sum int r² rho_j, I''=4H and for s=t+a>0, C=I-sI'+2s²H=sum Q_j+2s²V, Q_j=||x u_j+i s grad u_j||². Unlike I151, Q_j<=C does not follow from this identity alone.

Elementary self-contained 2D inequality: for smooth compactly supported w, f=|w|², f(x,y)<=1/2 int |f_x(x',y)|dx' and similarly in y (total variation along line at least twice f). Multiplying and integrating gives int f² <= (int |f_x|)(int |f_y|)/4 <= ||w||² ||w_x|| ||w_y|| <= M ||grad w||²/2. Extend to H¹ by approximation. For w_j=e^(-i r²/(2s))u_j, Q_j=s²||grad w_j||² and |w_j|=|u_j|. Thus int rho_j²<=M_j Q_j/(2s²) and int rho1 rho2<=sqrt(M1 M2 Q1 Q2)/(2s²).

Write c^- = max(-c,0), B_11=g1^- M1/2, B_22=g2^- M2/2, B_12=B_21=h^- sqrt(M1 M2)/2, A=Id-B, y_j=sqrt(Q_j). Dropping repulsive terms and using the preceding inequalities gives C>= y^T A y. If A is positive definite, C>=0 and the dual-metric Cauchy bound gives Q_j<=C(A^-1)_jj. Same inequality without phase gives 2H>=z^T A z for z_j=||grad u_j||; H controls kinetic energy. This is a sufficient low-mass/weak-attraction condition, not the sharp collapse threshold. Do not infer anything about binding or collapse when it fails. Infinite-time assertions below conditional on global regularity (no imported PDE well-posedness theorem needed).

For R_j=sqrt(I_j/M_j) and S_j=R_j/s, I151 real-part identity implies |S_j'|<=d_j/s², d_j=sqrt(C(A^-1)_jj/M_j). Hence v_j=lim S_j>=0, |v_j-S_j(t)|<=d_j/s and sum M_j v_j²=2H. Positive v_j gives t R_j'/R_j->1 and finite own diffraction clock. Disjoint initial speed intervals imply no common terminal speed: gap >= |S1(0)-S2(0)|-(d1+d2)/a. Most importantly, a separate consequence excludes any persistent nonzero localized action in a fixed-size disk, even one following a moving center: for any radius R and center b(t), int_{|x-b(t)|<=R} rho_j <= sqrt(pi R² int rho_j²) <= R sqrt(pi M_j C(A^-1)_jj/2)/s. This holds for every regular time and for arbitrary center, not merely for fixed-origin moments. In particular any fixed positive bound mass fraction must spread to radius growing at least linearly for global solutions under this sufficient condition. This does not forbid transient focusing, a vanishing localized fraction, or a bound channel beyond the coercive regime. The attraction sign alone is insufficient for autonomous localization or selection of a permanent logarithmic oscillator.

Bench prediction: independently measure diffraction and nonlinear self/cross coefficients, component masses, initial phase gradients and variance, calculate A and C (both dimensionless); track separated rms expansions, and integrate each component's action in a fixed physical aperture tracked with any putative localized peak. Under A>0 the upper aperture-action envelope falls as 1/(t+a); measured nonvanishing fraction persisting beyond the bound would falsify the ideal calibrated model. Compare free propagation, sign-reversed cross coupling, label swap, equal widths, smooth random phase, tapered power-law envelope. No H=0 preparation or preformed bound soliton. Launch chirp and widths are selected initial conditions. Loss, aperture clipping, material saturation, unequal diffraction, dimensional calibration and finite propagation distance limit the comparison. Not a prediction of prime statistics or RH. No measured spectrum or experimental validation.

## Executed local certificate
NumPy FFT split step, periodic square approximation. T=.8,a=2,M_j=1. Profiles (w1,w2;g1,g2;h): (3,6;-1,.2;-.5), swapped, (4,4;-1,-1;-.25), (3,6;-1,.2;+.5), (3,6;0,0;0), native seeded phase control, native tapered power envelope. First 256/384 grid pair failed inter-resolution gap comparison (.0181746>.015), although per-run assertions passed. Increased to 384/512 at L=42 and 512/640 at L=56 for power, unchanged thresholds. Process timed out after five complete pairs; separately reran final two profiles without changes. 14 final completed trajectories, all local assertions and paired comparisons passed. Fine max mass error 5.062617e-14, H error 2.877131e-8, C error 5.033982e-8, virial error 2.666911e-7, edge mass 1.131891e-7, no sampled matrix/individual-speed bound violations. Native H=5.68250782, C=.460062590, initial V=-.0119366207 (negative at all sampled times, max=-.00607643318), S(0)=(1.5,3), S(.8)=(1.50250161,3.00031297), guaranteed limiting gap .624713716. Random .603846365, power .590655555, sign-reversed cross .632350476, free .754644008; symmetric equal widths remain equal and gap criterion negative. No direct disk-action observation in this run; aperture inequality is analytic prediction, not measured. Finite trajectories do not validate infinite-time limits. One seed, material parameters and prepared launch, unequal H, simultaneous spatial/time refinement, same solver, boundary approximation, no independent replay/CI/lab.

Replay (executed final script; OPENBLAS_NUM_THREADS=1; for remaining pair run profiles[5:]):
~~~python
import numpy as np
from numpy.fft import fft2,ifft2,fftfreq
rng=np.random.default_rng(152); phases=rng.uniform(0,2*np.pi,(2,3))
def run(N,dt,widths,g,h,profile,L):
 dx=2*L/N;x=np.arange(N)*dx-L;X,Y=np.meshgrid(x,x,indexing='ij');r2=X*X+Y*Y;k=2*np.pi*fftfreq(N,dx);kx=k[:,None];ky=k[None,:];a=2.;T=.8;steps=round(T/dt);dt=T/steps
 u=[]
 for j,w in enumerate(widths):
  v=np.exp(-r2/(2*w*w)) if profile!='power' else (1+r2/(12*w*w))**-6*np.exp(-r2/(12*w*w))
  v=v.astype(complex)*np.exp(1j*r2/(2*a))
  if profile=='random':v*=np.exp(.12j*sum(np.cos((m*X+n*Y)/w+p) for (m,n),p in zip([(1,0),(0,1),(1,1)],phases[j])))
  v/=np.sqrt(dx*dx*np.sum(abs(v)**2));u.append(v)
 u=np.array(u);g=np.array(g);lin=np.exp(-.5j*(kx*kx+ky*ky)*dt)
 def obs(t):
  r=abs(u)**2;M=dx*dx*np.sum(r,axis=(1,2));I=dx*dx*np.sum(r*r2,axis=(1,2));f=fft2(u,axes=(-2,-1));gx=ifft2(1j*kx*f,axes=(-2,-1));gy=ifft2(1j*ky*f,axes=(-2,-1));V=dx*dx*np.sum((g[0]*r[0]**2+g[1]*r[1]**2)/2+h*r[0]*r[1]);K=dx*dx*np.sum(abs(gx)**2+abs(gy)**2)/2
  D=2*dx*dx*np.imag(np.sum(np.conj(u)*(X*gx+Y*gy),axis=(1,2)));s=t+a;Q=dx*dx*np.sum(abs(X*u+1j*s*gx)**2+abs(Y*u+1j*s*gy)**2,axis=(1,2));C=sum(Q)+2*s*s*V
  R=np.sqrt(I/M);S=R/s;Sp=(D/(2*M*R)*s-R)/s**2;edge=dx*dx*np.sum(r*(r2>(.8*L)**2));return M,I,D,K+V,C,Q,S,Sp,edge,V
 M,I,D,H,C,Q,S,_,_,V0=obs(0);B=np.diag(np.maximum(-g,0)*M/2);B[0,1]=B[1,0]=max(-h,0)*np.sqrt(np.prod(M))/2;A=np.eye(2)-B;assert np.linalg.eigvalsh(A)[0]>0;d=np.sqrt(C*np.diag(np.linalg.inv(A))/M);err=np.zeros(7);last=None;vmax=V0
 for i in range(steps+1):
  t=i*dt;s=t+a
  if i%20==0 or i==steps:
   m,I1,D1,e,c,q,z,sp,edge,V=obs(t);y=np.sqrt(q);err=np.maximum(err,[max(abs(m-M)),abs(e-H),abs(c-C),abs(sum(I1)-sum(I)-sum(D)*t-2*H*t*t),edge,max(0,y@A@y-c,max(q-C*np.diag(np.linalg.inv(A)))),max(0,max(abs(sp)-d/s**2),max(abs(z-S)-d*(1/a-1/s)))]);last=z;vmax=max(vmax,V)
  if i==steps:break
  r=abs(u)**2;u*=np.exp(-.5j*dt*(g[:,None,None]*r+h*r[::-1]));u=ifft2(lin*fft2(u,axes=(-2,-1)),axes=(-2,-1));r=abs(u)**2;u*=np.exp(-.5j*dt*(g[:,None,None]*r+h*r[::-1]))
 gap=abs(S[0]-S[1])-sum(d)/a
 assert np.all(err<np.array([1e-10,2e-5,.02,.02,1e-5,1e-6,1e-6])),(N,widths,g,h,profile,err)
 return np.r_[H,C,V0,vmax,S,last,gap,err]
profiles=[((3,6),(-1,.2),-.5,'gauss'),((6,3),(.2,-1),-.5,'gauss'),((4,4),(-1,-1),-.25,'gauss'),((3,6),(-1,.2),.5,'gauss'),((3,6),(0,0),0,'gauss'),((3,6),(-1,.2),-.5,'random'),((3,6),(-1,.2),-.5,'power')]
for p in profiles:
 L,N1,N2=(56.,512,640) if p[3]=='power' else (42.,384,512)
 a=run(N1,.01,*p,L);b=run(N2,.005,*p,L);assert max(abs(a[4:9]-b[4:9]))<.015,(p,a,b);print(p,repr(b),flush=True)
~~~

RESUME HERE: manager audit elementary inequality factor, phase transform sign, positive-definite matrix, aperture bound independent of center, global-regularity conditional and unchanged physical status. I107 pending. Next genuinely distinct physical discriminator: cross-attractive super-threshold but scale-stabilized (noncubic) medium, test whether persistent localized action is possible without prepared soliton and whether independent material scales, rather than arithmetic, determine emergent frequencies. Check prior cluster and saturation records first. No routine notification.
