# I151 — two-component reciprocal wave expansion and nonlocking certificate
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped mathematical result, pending manager audit; P1/G1 OPEN. No routine notification.

Preflight AGENTS, CONTINUITY, BOARD M152 b8b2dcc35e1cbaef1baa0db6e8fd3b3cdfd0bb9b, I150 a6b94bbd, manuscript 91204f62, obligations 92f98bd6; M43/C50 counterflow prior, I149 scalar cubic clock, I150 saturation, PCE146 kinetic focusing (different metric). Current recovered prompts and previous run records read; full older transcripts, auxiliary files, native Cathedral state/log/CI not exhaustively retrieved. No literature novelty claimed. Dedicated independent project only.

## Exact model and prediction
Two distinguishable complex envelopes in R², equal diffraction coefficients, independently conserved masses M_j=int rho_j>0, rho_j=|u_j|². i u_j,t=-Delta u_j/2+(g_j rho_j+h rho_other)u_j with g_j,h>=0, fixed calibrated material response, no drive or arithmetic target. H=K+V, K=sum int |grad u_j|²/2, V=int (g1 rho1²+g2 rho2²+2h rho1rho2)/2 >=0; H conserved by common Hamiltonian, individual masses by independent phase symmetries. Dimensionless units length L, time L²/D, density D/(g_ref L²) where g_ref is positive reference nonlinear coefficient, g_j and h ratios to g_ref. In dimensional form rms velocity has length/time units. Assume regular finite-variance evolution on the time interval; infinite-time conclusions conditional on global regularity. I_j=int |x|² rho_j, I=sum I_j, I'=2 Im sum int x dot conj(u_j) grad u_j, I''=4H by 2D quartic dilation.

For any fixed a>0 let s=t+a. Exact nonnegative pseudoconformal invariant:
C= sum int |x u_j+i s grad u_j|² + 2s² V
 = I-s I'+2s² H = I(0)-a I'(0)+2a² H.
Indeed differentiating last time-dependent expression gives zero. For individual rms radius R_j=sqrt(I_j/M_j), S_j=R_j/s, Cauchy-Schwarz in I_j' yields
|S_j'| <= sqrt(C/M_j)/s².
Hence S_j has a limit v_j>=0 for global trajectories, with |v_j-S_j(t)|<=sqrt(C/M_j)/s. Also sum M_j v_j²=2H by exact total virial. If the initial intervals [S_j(0)-sqrt(C/M_j)/a, S_j(0)+sqrt(C/M_j)/a] are disjoint, equal terminal rms velocities are rigorously impossible, with gap at least |S_1(0)-S_2(0)|-(sqrt(C/M1)+sqrt(C/M2))/a. Strict positivity is an open sufficient condition, not necessary. The lower bound can be strengthened by using the shared C budget but not needed here. For positive v_j, t R_j'/R_j ->1, since R_j'=S_j+s S_j' and |s S_j'|<=sqrt(C/M_j)/s. Thus common logarithmic *fractional expansion exponent* 1 is compatible with permanently unequal absolute speeds; common exponent is not evidence of synchronization. Own diffraction clock integral I_j(0)/I_j(t) dt finite if v_j>0; own log-scale rate I_j'/[2I_j(0)] grows linearly with coefficient M_j v_j²/I_j(0). These are second-moment statements, not a proof of field-phase locking or a claim about spectral resonances. Radii measured about fixed origin; centered deterministic data used, random phase controls may have COM drift, so not intrinsic width about moving centroid. No claim about attractive, unequal diffraction or non-quartic media. This result needs no H=0 preparation. For equal mass Gaussian envelopes exp(-r²/(2w_j²)) normalized to mass one, common outward phase exp(i r²/(2a)), S_j(0)=w_j/a and C=2a² times envelope-only H. Choosing sufficiently distinct w_j or small a gives strictly separated intervals even at nonzero h. Prepared outward chirp is an initial condition, not a spontaneously generated clock. Experimental test: independently calibrate D,g_j,h and launch phase, measure both component action, initial energy, variance, variance derivative, total V and C; compare bound and speed intervals with separate component imaging at increasing propagation distance. Compare swapped labels, equal widths, uncoupled, stronger coupling and seeded phase/power envelopes. Loss, aperture, material nonlocality, unequal diffraction and phase measurement errors must be controlled. No arithmetic spectrum prediction or RH identification.

## Executed numerical certificate
Local container NumPy FFT split-step, both nonlinear phases computed from common density pair, both actions exactly preserved by each split step to floating error. T=1, a=2, g1=g2=1, M1=M2=1. Six profiles at L=42 (half box length), N=256/384 and dt=.01/.005: Gaussian (w1,w2,h)=(3,6,1),(6,3,1),(4,4,1),(3,6,0),(3,6,2), and (3,6,1) seeded smooth phase control. Seventh power-envelope profile (3,6,1) first failed fine edge-mass assertion at L=42 (1.70889701e-5 >1e-5), coarse completed; reran both with L=56,N=384/512, unchanged time steps/tolerances. 14 final trajectories, plus one completed coarse and one failed fine power attempt. All final programmed assertions passed. Fine maximum mass discrepancy 8.22e-14, absolute energy discrepancy 6.22e-8, C discrepancy 7.64e-6, total virial discrepancy 1.71e-6, edge mass 8.86e-7, bound violation zero. Gaussian native H=5.71257042, C=.700563484, initial S=(1.5,3), final S=(1.50486718,3.00080571), guaranteed asymptotic gap >=.663003295. Swapped labels swap speeds; equal widths remain equal by exchange symmetry and intervals overlap (gap criterion negative). h=0,2 gaps .697519433,.629855237; random phase gap .655686433; tapered power gap .624097996. The finite simulations check local moment identities and finite-time inequalities, not the infinite-time limit; exact theorem gives conditional asymptotic bound. Selected geometry, response coefficients, widths and launch chirp; one random seed, unequal H across controls, joint space/time refinement and changed aperture for power, same split solver, finite time, periodic approximation to R², no independent lab/CI/replay. No measured field frequency. No claim of new fundamental physical discovery.

Replay (executed, final profiles; for reproducing failed power attempt use L=42,N=256/384; local OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from numpy.fft import fft2,ifft2,fftfreq
rng=np.random.default_rng(151); phases=rng.uniform(0,2*np.pi,(2,3))
def run(N,dt,widths,h,profile,L):
 dx=2*L/N; x=np.arange(N)*dx-L; X,Y=np.meshgrid(x,x,indexing='ij'); r2=X*X+Y*Y; k=2*np.pi*fftfreq(N,dx); kx=k[:,None];ky=k[None,:];k2=kx*kx+ky*ky; a=2.; T=1.; steps=round(T/dt);dt=T/steps
 u=[]
 for j,w in enumerate(widths):
  v=np.exp(-r2/(2*w*w)) if profile!='power' else (1+r2/(12*w*w))**-6*np.exp(-r2/(12*w*w))
  v=v.astype(complex)*np.exp(1j*r2/(2*a))
  if profile=='random':v*=np.exp(.12j*sum(np.cos((m*X+n*Y)/w+p) for (m,n),p in zip([(1,0),(0,1),(1,1)],phases[j])))
  v/=np.sqrt(dx*dx*np.sum(abs(v)**2));u.append(v)
 u=np.array(u); lin=np.exp(-.5j*k2*dt)
 def obs(t):
  r=abs(u)**2; M=dx*dx*np.sum(r,axis=(1,2)); I=dx*dx*np.sum(r*r2,axis=(1,2)); f=fft2(u,axes=(-2,-1)); gx=ifft2(1j*kx*f,axes=(-2,-1));gy=ifft2(1j*ky*f,axes=(-2,-1)); V=dx*dx*np.sum((r[0]**2+r[1]**2)/2+h*r[0]*r[1]);K=dx*dx*np.sum(abs(gx)**2+abs(gy)**2)/2
  D=2*dx*dx*np.imag(np.sum(np.conj(u)*(X*gx+Y*gy),axis=(1,2))); C=dx*dx*np.sum(abs(X*u+1j*(t+a)*gx)**2+abs(Y*u+1j*(t+a)*gy)**2)+2*(t+a)**2*V
  R=np.sqrt(I/M); speed=R/(t+a); slope=(D/(2*M*R)*(t+a)-R)/(t+a)**2; edge=dx*dx*np.sum(r*(r2>(.8*L)**2));return M,I,D,K+V,C,speed,slope,edge
 M,I,D,H,C,S,_,_=obs(0); err=np.zeros(6); last=None
 for i in range(steps+1):
  t=i*dt
  if i%20==0 or i==steps:
   m,I1,D1,e,c,s,v,edge=obs(t); upper=np.sqrt(C/M)/(t+a)**2; integrated=np.sqrt(C/M)*(1/a-1/(t+a));err=np.maximum(err,[max(abs(m-M)),abs(e-H),abs(c-C),abs(sum(I1)-sum(I)-sum(D)*t-2*H*t*t),edge,max(0,max(abs(v)-upper),max(abs(s-S)-integrated))]);last=s
  if i==steps:break
  r=abs(u)**2;u*=np.exp(-.5j*dt*(r+h*r[::-1]));u=ifft2(lin*fft2(u,axes=(-2,-1)),axes=(-2,-1));r=abs(u)**2;u*=np.exp(-.5j*dt*(r+h*r[::-1]))
 gap=abs(S[0]-S[1])-np.sum(np.sqrt(C/M))/a
 assert err[0]<1e-10 and err[1]<2e-5 and err[2]<.02 and err[3]<.02 and err[4]<1e-5 and err[5]<1e-6, (N,widths,h,profile,err)
 return np.r_[H,C,S,last,gap,err]
profiles=[((3,6),1,'gauss'),((6,3),1,'gauss'),((4,4),1,'gauss'),((3,6),0,'gauss'),((3,6),2,'gauss'),((3,6),1,'random'),((3,6),1,'power')]
for p in profiles:
 L,N1,N2=(56.,384,512) if p[2]=='power' else (42.,256,384)
 a=run(N1,.01,*p,L);b=run(N2,.005,*p,L);assert max(abs(a[2:7]-b[2:7]))<.015,(p,a,b);print(p,repr(b),flush=True)
~~~

RESUME HERE: audit pseudoconformal sign and factors, interval argument, fixed-origin vs centroid scope and positive-speed implication. I107 pending. Next distinct test: reciprocal attractive/repulsive mixture with nonnegative total energy but indefinite interaction, where C is not positive and this component bound fails; identify component-bound channels without assuming preformed profiles. Check existing soliton/cluster evidence first. No notification.
