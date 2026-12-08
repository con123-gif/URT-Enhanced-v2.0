# P-U134 — coherent two-lobe stationary binding and nodal energy saddle
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite numerical results; exact conditional continuum energy obstruction below. Prior ledger: U133 commit 965996debfeeebb58f4564036f18364f7c614c0b established restricted antiphase minima, not stationary fields. U132 restricted phase-energy law and U130 distinguishable screened force do not address unrestricted tangent directions. Read AGENTS, first sections of state/log/protocol/continuity, initial BOARD, U133 at live branch; recent 20 folder commits through 317d68b reviewed by subject (not full history). Latest preflight CI summary 2026-12-08 01:18:22 UTC run 47958144835 PASS for older 27677e4, not this experiment. No change to manager-owned board, gates, schedules or prior results. Historical retrieval incomplete.

## Physical hypothesis
Coherent exchange repulsion and screened attraction can generate a stationary sign-changing two-lobe field. Does it remain an energetic minimum once the artificial fixed-packet shape restriction is lifted? Same dimensionless model as U133:
i psi_t=-Delta psi/2+(g rho-u)psi, u_tt=c²(Delta u-u+rho), rho=|psi|², g=.2.
G=(1-Delta)^(-1); E_static=1/2 int |grad psi|²+1/2 int rho(g-G)rho. Full energy adds positive 1/2 int [c^(-2) u_t² + (u-G rho)(1-Delta)(u-G rho)]. Mass conserved. Units are screening length and ma²/hbar. No zeta, primes or golden quantities in operator, golden angle only in comparison preparation.

Let real p solve (-Delta/2+g p²-G p²)p=mu p. On a connected periodic continuum domain with bounded real potential, the lowest eigenfunction of this scalar Schrödinger operator is strictly positive and simple (positivity improvement / elliptic maximum principle). Since p changes sign, its eigenvalue cannot be lowest. Thus Lminus=-Delta/2+g p²-G p²-mu has a strictly negative eigenvalue with positive eigenfunction b. This also holds for localized bound excited eigenfunctions on R² under the usual ground-state existence assumptions. For arbitrary real b with ||b||=||p||, fixed-mass family q=(p+i eps b)/sqrt(1+eps²) gives E_static(q)-E_static(p)=eps² <b,Lminus b>+O(eps^4). Imaginary direction is mass-tangent. The mediator may be kept at its old equilibrium to the same quadratic order because density change is O(eps²); hence the negative direction is also a full causal-energy direction for every c>0. Large wave-number imaginary directions give positive quadratic energy. The field is an energetic saddle, not a local energy minimum. This does NOT establish Hamiltonian dynamical instability; a negative-energy mode can be spectrally stable.
For smooth real phase-only perturbations b=p f, integration by parts and Lminus p=0 yield <pf,Lminus pf>=1/2 int p² |grad f|² >=0. Thus golden, ordinary spiral, power-law and smooth random multiplicative phase controls miss the negative direction by construction. The negative mode fills the nodal line rather than merely winding the existing amplitude. This is a physical distinction, not arithmetic evidence.

## Executed evidence
Local container, NumPy/SciPy FFT, Newton-Krylov preconditioned full PDE residual with odd-x/even-y symmetry used to locate the stationary branch (not to constrain the full Hessian). Reflection symmetry makes the resulting full residual small, including outside the projected sector. Four final runs; domain enlargement and spatial refinement, same g. Two independent masses per lobe selected from U133; no fit to RH. Relative energy compared to two isolated stationary positive packets. RQ and finite-difference energy curvature divided by total mass; centroid separation measured, not fixed by solver.
N,L,M, initial d, mu, full RMS residual, binding energy, centroid separation, negative RQ, eigenmode RMS residual, measured curvature:
128,32,30,7.8,-.6944725113821,1.734e-12,-.009811158656,7.806559995,-.0023268929473,1.2304e-13,-.002326674301
192,48,30,7.8,-.6944725125069,9.580e-13,-.009811155469,7.806559717,-.0023268937446,1.2324e-13,-.002326675001
192,48,35,5.56,-.9175897140491,1.748e-14,-.165755203952,5.630266235,-.0251270763471,4.8817e-13,-.025125555455
256,48,35,5.56,-.9175897140491,5.474e-14,-.165755203952,5.630264148,-.0251270763471,4.8875e-13,-.025125555460
All four final numerical guards passed; full residual <1e-7, RQ negative, finite difference agrees within .005 absolute, global phase energy invariant to <1e-10. Maximum actual curvature discrepancy relative to |RQ| .0094%. Domain enlargement M30 changes RQ by 8e-10 absolute. M35 refined grid reproduces RQ to displayed precision. Centroid separation ratio 1.3865, not phi. Binding persists as a numerical full stationary solution, with energy below two isolated packets but with negative unrestricted imaginary curvature. No spectral/dynamical stability claim.
Controls ordered golden-log pitch, generic log pitch 2, inverse-square-root radial power law, filtered random seed17:
M30 192,48: [.126913796,.0365067755,.0413016972,5.952482796]
M35 256,48: [.138456192,.144679029,.0670932853,6.317573383]
Global phase null to 1.78e-14. Controls normalized to same perturbation norm but not bandwidth matched, random grid realization changes with resolution, and golden pitch is a chosen convention (not a unique geometric representation of the golden spiral). No direct dynamic trajectory this run. Preliminary extra M30 d=6.8 failed Newton iteration limit (100, full residual .03271589769), preserved as failed convergence not nonexistence; initial final successful seed was d=7.8. No claim of basin-wide attraction or continuum-certified existence. No autonomous arithmetic spectrum, universal threshold, independent CI receipt, lab test or fundamental discovery. Manager should retire any inference from restricted binding alone to full energy minimization. Next distinct experiment: compute small even-sector Hamiltonian matter-mediator eigenfrequencies or evolve node-filling perturbations with finite c, testing whether negative mode oscillates or grows; no repetitive static checks.

## Reproducibility
Save as u134.py; OPENBLAS_NUM_THREADS=1 python u134.py. The four final runs below executed successfully. To reproduce unsuccessful preliminary seed append (192,48,30,6.8) to case list (expected assertion, not included in final suite). Earlier preliminary radial control sin(R/2) was replaced by actual power-law control before final run.
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.optimize import root

def run(N,L,M,d,g=.2):
 dx=L/N;x=(np.arange(N)-N//2)*dx;X,Y=np.meshgrid(x,x,indexing='ij');k=2*np.pi*fftfreq(N,dx);K=k[:,None]**2+k[None,:]**2
 I=lambda f:np.sum(f)*dx**2; inv=lambda f:ifft2(fft2(f)/(1+K)).real; T=lambda p:ifft2(fft2(p)*K/2).real; pre=lambda p:ifft2(fft2(p)/(1+K/2)).real
 refl=(-np.arange(N))%N
 def odd(p):return (p-p[refl,:]+p[:,refl]-p[refl,:][:,refl])/4
 def energy(p):
  r=abs(p)**2;return float(I(np.conj(p)*ifft2(fft2(p)*K/2)).real+I(r*(g*r-inv(r)))/2)
 def normalize(p,m):return p*np.sqrt(m/I(abs(p)**2))
 def H(p):return T(p)+(g*p*p-inv(p*p))*p
 p=normalize(np.exp(-(X*X+Y*Y)/8),M)
 for j in range(5000):
  h=H(p);mu=I(p*h)/M;r=h-mu*p
  if np.sqrt(I(r*r)/M)<1e-10:break
  p=normalize(p-.15*pre(r),M)
 assert np.sqrt(I(r*r)/M)<1e-8
 a=p;P=fft2(a);A=ifft2(P*np.exp(-1j*k[:,None]*d/2)).real;B=ifft2(P*np.exp(1j*k[:,None]*d/2)).real
 p=normalize(odd(A-B),2*M);e0=energy(p)-2*energy(a);mu=I(p*H(p))/(2*M)
 def fun(z):
  q=z[:-1].reshape(N,N);p=odd(q);m=z[-1];r=pre(H(p)-m*p);return np.r_[(odd(r)+q-p).ravel(),(I(p*p)/(2*M)-1)*np.sqrt(2*M)/dx]
 sol=root(fun,np.r_[p.ravel(),mu],method='krylov',options={'fatol':1e-10,'maxiter':100})
 p=odd(sol.x[:-1].reshape(N,N));mu=sol.x[-1];r=H(p)-mu*p;res=np.sqrt(I(r*r)/(2*M));assert res<1e-7,(sol.message,res)
 rho=p*p;V=g*rho-inv(rho);mp=I(rho*(X>0));cent=I(X*rho*(X>0))/mp;peak=x[np.argmax(np.max(rho,axis=1))]
 Lm=lambda b:T(b)+(V-mu)*b
 b=normalize(A+B,2*M)
 for j in range(500):
  b=normalize(b-.15*pre(Lm(b)-I(b*Lm(b))/(2*M)*b),2*M)
 rq=I(b*Lm(b))/(2*M);eigres=np.sqrt(I((Lm(b)-rq*b)**2)/(2*M))
 eps=.01;ep=energy(normalize(p+1j*eps*b,2*M));phase=energy(np.exp(1j*eps)*p)-energy(p)
 curv=(ep-energy(p))/(2*M*eps**2);assert rq<0 and abs(curv-rq)<.005 and abs(phase)<1e-10
 rng=np.random.default_rng(17);R=np.hypot(X,Y);theta=np.arctan2(Y,X);gold=2*np.pi/((1+np.sqrt(5))/2)**2
 controls=[]
 for f in [np.cos(theta-gold*np.log1p(R)),np.cos(theta-2*np.log1p(R)),1/np.sqrt(1+R*R),pre(rng.normal(size=p.shape))]:
  b0=normalize(p*f,2*M);controls.append(I(b0*Lm(b0))/(2*M))
 print(dict(N=N,L=L,M=M,d_init=d,mu=mu,res=res,nit=sol.nit,initial_binding=e0,binding=energy(p)-2*energy(a),centroid_sep=2*cent,peak_sep=2*abs(peak),negative_rq=rq,eigres=eigres,curv=curv,global_phase=phase,controls=controls),flush=True)
 return p,b,mu
if __name__=='__main__':
 for N,L,M,d in [(128,32,30,7.8),(192,48,30,7.8),(192,48,35,5.56),(256,48,35,5.56)]:run(N,L,M,d)
~~~
