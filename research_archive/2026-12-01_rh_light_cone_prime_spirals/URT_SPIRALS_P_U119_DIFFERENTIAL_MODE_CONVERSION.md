# P-U119 — symmetry breaking converts relative vortex perturbations to common response
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (short-time identity and finite numerical model only). P1/G1 OPEN. Manager handoff. U118 commit 5d5061e and U116 independent review retrieved; U116 establishes common instability and exact relative Gram invariant for identical Hamiltonians, U118 retires repeated prepared spiral fidelity tests. Read AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 525ad66e M133 (retains screened nonlocal orbital rotation lane), CI d9491a05 PASS at unrelated ed082d4. Commit search U119 no matches, broader historical retrieval incomplete. This is separate physics-first lane, not a native Cathedral gate calculation; protected registry and workflows untouched.

Hypothesis: differential dispersion lets an initially relative angular disturbance excite common density instability in reciprocal two-component waves without forcing. Model i d_t psi_j=[(1 +/- eps) T - K rho]psi_j, T=-Delta/2, K=(1-Delta)^(-1), rho=sum |psi_j|². Dimensionless length L0, time m0 L0²/hbar. Conserves each component norm and total energy sum c_j <psi_j,T psi_j> - <rho,K rho>/2. All c_j positive. No primes or zeta encoded. First calculate stationary equal-mass m=1 vortex and l=2 common eigenmode. Prepare A=(z+p,z-p) and B=(z-p,z+p), normalize each component to norm squared 24. Relative seed norm 1e-4 times base norm. Each pair evolves independently under its own self-consistent potential. Define D=(A-B)/2, C=(D1+D2)/2, S=(D1-D2)/2. C(0)=0, and both initial total densities coincide exactly; hence i C'(0)=eps T S(0). The predicted slope of ||C||/||S(0)|| is |eps| ||TS(0)||/||S(0)||. This holds for arbitrary regular swapped initial preparations; not evidence of a universal exponent. At eps=0 swapping is exact symmetry; C remains zero and ||S|| constant by U116 Gram invariant. Free control K=0 has exact C(t)=-i exp(-itT) sin(eps t T) S(0); thus ||C|| <= |eps| t ||T S(0)|| and ||C||²+||S||²=||S(0)||². Violation of the free bound under interaction discriminates nonlinear amplification from bare differential dispersion, not energy creation. C,S are differences between independently prepared nonlinear trajectories, not individually conserved physical populations. Direct experiment could prepare the two swapped inputs of coupled waveguides and measure complex field difference interferometrically; calibrate dispersion mismatch and independently measure input kinetic spectrum.

Executed OPENBLAS_NUM_THREADS=1 python /tmp/u119.py in local container, all guards passed. Two radial resolutions N160/240 R20; stationary residuals 3.33e-14/9.15e-14; common unstable eigenvalues .6463853+.5034878i / .6445780+.5027158i. Eleven paired trajectories (22 actual pair evolutions), including equal and opposite mismatch, doubled mismatch, free, golden logarithmic phase, power-law phase, two random phase controls and two refinement/domain checks. Additional four paired trajectories to t=12, all in-code case guards passed. For baseline N128 L24 dt=.02, measured C/S0 at t=6:
equal mismatch zero (exact numerical cancellation), relative norm deviation <2.2e-12;
eps=.01: .1016890519; relative .9987739098; free .0752612300;
eps=-.01: identical norms; eps=.02: .2028928322.
golden phase .1702576282, power .1937127225, random0 .3313111772, random1 .2618607387. Initial slopes .03439923,.03936736,.07447078,.06204154 respectively; different kinetic moments, so no isolated geometry comparison. Common eigenmode seed slope .01263733, and its t=6 result exceeds free upper bound .07582396 by 34.1%. Golden geometry not spontaneously generated. All first-step slope ratios agree to better than .3% (guard 3%). Fine N192 L24 dt=.01 C=.1016358643; enlarged N240 L30 dt=.01 C=.1016377923, both using radial N240. Max energy error among t<=6 cases 3.342e-6, refined .3625e-6, max norm error 1.012e-11.

Additional t=12 exploratory cases (same baseline grid, not independently refined at this duration): eps=.001 interacting C=.1854441420, relative .9997687783, free C=.01512416974, bound .01516479211. eps=.002 interacting .3708604018, free .03020995426. Both approximately 12.26-fold over free; doubling mismatch doubles response to within .01%. Additional max energy error 3.618e-6, norm error 5.99e-12. No independent projection onto the unstable eigenbranch or fitted exponential rate in these runs; amplification alone does not establish the specific eigenbranch. The mismatched initial vortex is not stationary and can breathe radially; swapped subtraction removes the common unperturbed background but not its influence on angular linearization. The free reference is not a matched confined background, merely a rigorous kinematic bound for uncoupled propagation. Periodic boundary, instantaneous screening, chosen norm/parameters/phase seeds, finite time and resolution. No independent CI/laboratory replay. No autonomous arithmetic frequencies, universal energy threshold or new fundamental law. No notification.

## Executed replay
Run OPENBLAS_NUM_THREADS=1 python u119.py. The supplementary run imported case and radial from this script, as shown after the main block.
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal,eig
from scipy.fft import fft2,ifft2,fftfreq
from scipy.optimize import root

def radial(N=160,R=20,P=24):
 h=R/N;r=(np.arange(N)+.5)*h;w=np.sqrt(2*np.pi*r*h)
 d=np.full(N,2/h**2);d[-1]+=R/(r[-1]*h*h);e=-np.arange(1,N)/(h*np.sqrt(r[:-1]*r[1:]))
 def K(l):
  s,U=eigh_tridiagonal(d+l*l/r**2,e);return (U/(1+s))@U.T
 K0=K(0);D=d+1/r**2;x=w*r*np.exp(-r*r/8);x*=np.sqrt(P)/np.linalg.norm(x)
 def V(x):return -(K0@(2*x*x/w))/w
 def op(x):
  y=(D/2+V(x))*x;y[:-1]+=e*x[1:]/2;y[1:]+=e*x[:-1]/2;return y
 for _ in range(400):
  _,z=eigh_tridiagonal(D/2+V(x),e/2,select='i',select_range=(0,0));z=z[:,0]*np.sqrt(P);z*=np.sign(z@x);x=.6*x+.4*z
 mu=x@op(x)/P
 def fun(v):return np.r_[op(v[:-1])-v[-1]*v[:-1],(v[:-1]@v[:-1]-P)/np.sqrt(P)]
 sol=root(fun,np.r_[x,mu],tol=1e-10);x,mu=sol.x[:-1],sol.x[-1];res=np.linalg.norm(fun(sol.x));assert res<1e-7
 def mat(l):return np.diag((d+l*l/r**2)/2+V(x)-mu)+np.diag(e/2,1)+np.diag(e/2,-1)
 f=x/w;C=2*f[:,None]*K(2)*f[None,:];A,B=mat(3),mat(-1)
 lam,U=eig(np.block([[A-C,-C],[C,-B+C]]));j=lam.imag.argmax();assert lam[j].imag>.4
 print('radial',N,'mu',mu,'res',res,'mode',lam[j],flush=True)
 return r,f,U[:N,j]/w,U[N:,j]/w

def case(mode,eps,N=128,L=24,dt=.02,T=6,kind='mode',strength=1,seed=0,amp=1e-4):
 r,f,u,v=mode;h=L/N;x=(np.arange(N)-N//2)*h;X,Y=np.meshgrid(x,x);R=np.hypot(X,Y);th=np.arctan2(Y,X)
 def interp(z):return np.interp(R,np.r_[0,r],np.r_[0,z.real],right=0)+1j*np.interp(R,np.r_[0,r],np.r_[0,z.imag],right=0)
 def norm(z):return h*np.linalg.norm(z)
 z=interp(f)*np.exp(1j*th);z*=np.sqrt(24)/norm(z)
 if kind=='mode':p=interp(u)*np.exp(3j*th)+interp(v).conj()*np.exp(-1j*th)
 else:
  q=np.log(np.sqrt(R*R+.25));phi=(1+np.sqrt(5))/2
  phase={'gold':np.pi*q/(2*np.log(phi)),'power':R**1.5,'random':sum(np.sin(j*q+b) for j,b in enumerate(np.random.default_rng(seed).uniform(0,2*np.pi,4),1))}[kind]
  p=z*np.cos(2*th-phase)*R**2/(1+R**2)
 p*=amp*np.sqrt(24)/norm(p)
 def prep(x):return x*np.sqrt(24)/norm(x)
 a,b=prep(z+p),prep(z-p);s=np.array([[a,b],[b,a]]) # two independent opposite relative seeds
 k=2*np.pi*fftfreq(N,h);kin=(k[:,None]**2+k[None,:]**2)/2;K=strength/(1+2*kin);c=np.array([1+eps,1-eps])[None,:,None,None];D=np.exp(-.5j*dt*c*kin)
 def pot(s):return -ifft2(K*fft2(np.sum(abs(s)**2,axis=1))).real
 def energy(s):return h*h/N**2*np.sum(c*kin*abs(fft2(s))**2,axis=(1,2,3))+.5*h*h*np.sum(np.sum(abs(s)**2,axis=1)*pot(s),axis=(1,2))
 def modes(s):
  d=(s[0]-s[1])/2;return (d[0]+d[1])/2,(d[0]-d[1])/2
 _,p0=modes(s);n0=norm(p0);slope=abs(eps)*norm(ifft2(kin*fft2(p0)))/n0
 E0=energy(s);ed=nd=0;out=[]
 for j in range(round(T/dt)+1):
  if j in [1,round(2/dt),round(4/dt),round(T/dt)]:
   a,b=modes(s);out.append((j*dt,norm(a)/n0,norm(b)/n0))
  if j%round(.2/dt)==0:
   ed=max(ed,max(abs(energy(s)-E0)));nd=max(nd,np.max(abs(h*h*np.sum(abs(s)**2,axis=(-2,-1))-24)))
  if j==round(T/dt):break
  s=ifft2(D*fft2(s));s*=np.exp(-1j*dt*pot(s)[:,None]);s=ifft2(D*fft2(s))
 assert nd<1e-7 and ed<.01
 if eps==0:assert max(a for t,a,b in out)<1e-8 and max(abs(b-1) for t,a,b in out)<1e-8
 else:assert abs(out[0][1]/(dt*slope)-1)<.03
 print(kind,seed,eps,strength,N,L,dt,'slope',slope,'out',out,'energy',ed,'norm',nd,flush=True)
 return np.array(out)
if __name__=='__main__':
 m=radial();a=case(m,0);b=case(m,.01);c=case(m,-.01);d=case(m,.02);e=case(m,.01,strength=0)
 assert np.max(abs(b[:,1:]-c[:,1:]))<1e-7
 for k in ['gold','power','random']:case(m,.01,kind=k)
 case(m,.01,kind='random',seed=1)
 f=case(radial(240),.01,N=192,dt=.01);g=case(radial(240),.01,N=240,L=30,dt=.01)
 assert abs(f[-1,1]/g[-1,1]-1)<.03 and abs(b[-1,1]/f[-1,1]-1)<.05
 print('all assertions passed')
~~~
Supplementary execution:
~~~python
from u119 import *
m=radial(160)
for eps in [.001,.002]:
 for strength in [1,0]:case(m,eps,T=12,strength=strength)
~~~

Manager handoff / RESUME HERE: independently compute mismatched two-profile radial equilibrium and project relative-to-common conversion onto biorthogonal unstable eigenvectors (or compare full linear tangent propagation with paired nonlinear simulations). Test predicted growth rate, not merely amplitude enhancement. Avoid another prepared spiral fidelity sweep. Do not promote a conventional instability mechanism as RH physics or treat the selected pitch as generated. Existing schedules and prior evidence unchanged.
