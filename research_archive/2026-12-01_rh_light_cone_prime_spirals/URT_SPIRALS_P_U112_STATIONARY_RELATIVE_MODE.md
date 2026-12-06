# P-U112 — stationary self-bound envelope, relative-mode spectroscopy
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped symmetry and linearization; numerical experiment, P1/G1 OPEN. Manager handoff. Preflight root AGENTS a45bff80, state/log/protocol/continuity, latest CI summary PASS 1f004b1 (not this experiment), board M124, main URT_SPIRALS U1–U8, prior U111 ce1f5fc. M124 retains screened nonlocal orbital lane. Follow U111's proposed independently calibrated stationary internal modes before orbital recurrence: coincident self-bound envelopes, not a rotating relative equilibrium. Older auxiliary and conversation history not exhaustively retrieved; no priority claim. No Cathedral gate or workflow changes.

Hypothesis: independent conservative internal relative oscillations of self-bound waves could select characteristic spectral lines, and golden population balance might affect those lines. Use U111 with equal self/cross couplings g=1 and total density rho=|psi1|²+|psi2|². i psi_t=(-Delta/2-K*rho)psi, two-component column, units length L0, time m L0²/hbar. Energy H=integral sum|grad psi_j|²/2 - rho(K*rho)/2, norms individually conserved, as is total energy; kernel real even, positive Fourier multiplier. Quasistatic screened medium, not causal relativistic transport. Stationary scalar profile u solves (-Delta/2-K*u²)u=mu*u, norm squared P. For constant real orthonormal vectors c=(a,b), d=(b,-a), a²+b²=1, stationary two-component state exp(-i mu t)c u. First-order perturbation exp(-i mu t)d v has zero first-order total density; i v_t=(H0-mu)v, H0=-Delta/2-K*u². Relative modes are therefore linear self-adjoint eigenvalue gaps of the self-generated potential. In the infinite plane for a localized decaying profile with mu<0, the continuous spectrum begins at -mu; a discrete H0 eigenvalue E<0 is below this threshold. This is material/power dependent, not universal. Not a claim of full nonlinear stability (common-density sector not tested). Exact constant U(2) symmetry: any constant component rotation commutes with the full evolution, preserves total density and energy; changing population ratio by rotating BOTH background and perturbation cannot select distinct intrinsic frequencies. Component-resolved intensities differ. To first order for a,b>0 and real odd f normalized to one, prepare c u+eps sqrt(P)d f. Relative x centroid = 2 eps/(ab sqrt(P)) integral x u f times cos((E-mu)t); common centroid stationary at linear order. Compare frequency at equal total norm rather than changing total power as in U111. Physical discriminator: matched two-polarization beams with independently calibrated identical self/cross index response, fixed total input power, prepare opposite dipolar perturbations, measure polarization-resolved centroids. Frequency changes under population rotation would falsify the equal-coupling model or matching assumptions, not establish arithmetic. No golden spiral geometry built; population-ratio null only.

Local execution: 13 stationary/eigenvalue calculations including 4 rotated repetitions, 9 full nonlinear trajectories in final run (3 predicted periods each); earlier 9/5 run also executed. Periodic square L=32, N80 and 112, dt .08 and .04. Stationarity residual <=1.97e-9; max stationary edge norm fraction 6.76e-8. P=16 q=1 fine mu=-.5398580840, lowest odd gap .4740788630, measured .4739987146, relative error .000169061; coarse .4740788631 and .4737414849. First gap lies below continuum threshold .539858 (plane limit not certified); second and third computed odd eigenvalues above it and not asserted as bound modes. P=12 gap .2485453764 measured .2484656594; P=24 gap .9696619336 measured .9678539328. Generic power-law multiplier exponents q=.5 and 2 give gaps 1.7073561653 and .1794191702 respectively (static only, unequal resolutions). Random positive mixtures of four screened kernels (seeds 112/113/114) gaps .3739140735/.4325557263/.4111060211; seed112 nonlinear measurement .3737335185. At fixed P=16 and q=1, coarse equal, phi, sqrt2, 2, random ratio 2.4046760484 measured frequencies all .47374148489 within 4e-12; same preparation related by exact rotation, not independent arbitrary initial shapes. Max frequency mismatch .001865, max sampled energy drift/P 9.740e-6, norm relative drift 2.25e-13. All programmed assertions passed. Fit restricted to ±10% predicted frequency and measures prepared mode, not blind discovery or recurrence hierarchy. Stationary positive profile numerically solved, not proven unique/global minimizer. No eigenvalue enclosure, finite-volume or independently varied timestep/grid study, no independent CI or lab. Eigensolver parity restriction odd x, periodic domain, not infinite-plane proof. No long-term orbit or logarithmic line population. Selected parameters and seeded nulls. No new fundamental law, no autonomous arithmetic spectrum, no RH inference. No promotion.

## Executed reproduction
OPENBLAS_NUM_THREADS=1 python u112.py
~~~python
import numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.optimize import minimize_scalar

def run(P,q,N,dt,seed,dynamic,ratio=1.):
 L=32.;dx=L/N;x=(np.arange(N)-N//2)*dx;X,Y=np.meshgrid(x,x,indexing='ij');k=2*np.pi*np.fft.fftfreq(N,dx);K=k[:,None]**2+k[None,:]**2
 ker=(1+K)**(-q)
 if seed:
  r=np.random.default_rng(seed);a=r.uniform(.5,2,4);w=r.dirichlet(np.ones(4));ker=sum(wi/(1+ai*K) for ai,wi in zip(a,w))
 def pot(r):return np.fft.ifft2(ker*np.fft.fft2(r)).real
 def norm(u):return np.sqrt(dx*dx*np.sum(abs(u)**2))
 def kin(u):return np.fft.ifft2(.5*K*np.fft.fft2(u)).real
 u=np.exp(-(X*X+Y*Y)/12);u*=np.sqrt(P)/norm(u)
 for j in range(12000):
  V=pot(u*u);Hu=kin(u)-V*u;mu=dx*dx*np.sum(u*Hu)/P;r=Hu-mu*u;res=norm(r)/np.sqrt(P)
  if res<2e-9:break
  v=u-.35*np.fft.ifft2(np.fft.fft2(r)/(1+.5*K)).real;u=v*np.sqrt(P)/norm(v)
 assert res<2e-8,(res,j)
 M=N//2;shape=(M-1,N)
 def extend(v):
  a=np.zeros((N,N));a[M+1:]=v.reshape(shape);a[1:M]=-a[M+1:][::-1];return a
 def op(v):
  a=extend(v);return (kin(a)-V*a)[M+1:].ravel()
 H=LinearOperator((np.prod(shape),)*2,matvec=op,dtype=float)
 vals,vec=eigsh(H,k=3,which='SA',tol=1e-9,v0=(X*u)[M+1:].ravel());freq=vals-mu;f=extend(vec[:,0]);f/=norm(f);osc=abs(dx*dx*np.sum(X*u*f))**2/P
 edge=dx*dx*np.sum(u[(abs(X)>14)|(abs(Y)>14)]**2)/P
 print('STATIC',P,q,N,seed,mu,res,*freq,osc,edge,j,flush=True)
 assert freq[0]>0 and edge<1e-5
 if not dynamic:return
 D=np.exp(-.5j*dt*K);eps=.01;a=1/np.sqrt(1+ratio);b=np.sqrt(ratio)*a;U=np.array([a*u+b*eps*np.sqrt(P)*f,b*u-a*eps*np.sqrt(P)*f],complex)
 def obs(U):
  rho=abs(U)**2;m=dx*dx*rho.sum(axis=(1,2));r=rho.sum(axis=0);h=.5*dx*dx*(np.sum(K*abs(np.fft.fft2(U))**2)/N**2-np.sum(r*pot(r)));c=dx*dx*np.sum(X*rho,axis=(1,2))/m;return m,h,c
 t=[];c=[];he=me=0.;m0,h0,c0=obs(U);steps=round(3*2*np.pi/freq[0]/dt)
 for n in range(steps+1):
  if n%4==0 or n==steps:
   m,h,a=obs(U);he=max(he,abs(h-h0)/P);me=max(me,max(abs(m/m0-1)));t.append(n*dt);c.append(a[0]-a[1])
  if n==steps:break
  U*=np.exp(.5j*dt*pot(np.sum(abs(U)**2,axis=0)));U=np.fft.ifft2(D*np.fft.fft2(U));U*=np.exp(.5j*dt*pot(np.sum(abs(U)**2,axis=0)))
 t=np.array(t);c=np.array(c)
 def err(w):
  B=np.stack([np.cos(w*t),np.sin(w*t),np.ones_like(t)],axis=1);return np.linalg.norm(c-B@np.linalg.lstsq(B,c,rcond=None)[0])/np.linalg.norm(c)
 fit=minimize_scalar(err,bounds=(.9*freq[0],1.1*freq[0]),method='bounded',options={'xatol':1e-10});print('DYNAMIC',P,q,N,seed,ratio,fit.x,abs(fit.x/freq[0]-1),fit.fun,he,me,steps,flush=True)
 assert abs(fit.x/freq[0]-1)<.015 and he<1e-4 and me<1e-9
if __name__=='__main__':
 for a in [(16,1,80,.08,0,True),(16,1,112,.04,0,True),(12,1,80,.08,0,True),(24,1,80,.08,0,True),(16,.5,112,.08,0,False),(16,2,80,.08,0,False),(16,1,80,.08,112,True),(16,1,80,.08,113,False),(16,1,80,.08,114,False)]:run(*a)
 for r in [(1+np.sqrt(5))/2,np.sqrt(2),2.,np.random.default_rng(115).uniform(1,3)]:run(16,1,80,.08,0,True,r)
~~~

Manager handoff: audit relative-sector linearization and U(2) rotation (all component populations fixed only within each trajectory; rotated input populations slightly differ from background ratio at order eps²). No promotion. Next distinct action: test whether breaking equality of self/cross couplings produces a soft relative mode or physical threshold, with stationary profiles and a common-density stability control; not merely another population sweep. Check board for overlap first. Keep existing schedules and prior records.