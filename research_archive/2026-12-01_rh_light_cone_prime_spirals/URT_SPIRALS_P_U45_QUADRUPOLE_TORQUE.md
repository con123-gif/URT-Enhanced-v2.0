# P-U45 — quadrupole torque calibration and free wave evolution — 2026-12-03
Manager handoff, P1/G1 OPEN. Prior ledger: U43 relative orbit and U44 force/pitch (7d94b0512ba5eb2dec9dafb6663756edcfc752f4) established that deformation causes noncentral forces and a constant pitch requires both a force and velocity condition. U44 explicitly requested the present independent deformation calibration. Read root AGENTS, leading state/log/protocol/continuity and BOARD M51 tail: URT Spirals assigned screened optical relative motion, independently measured force, no prescribed pitch. U45 not listed in archive at preflight. Separate Cathedral CI PASS 6311576 / run 47201036885, not validation of this independent calculation. Archive search incomplete; no changes to board, queue, native gates or schedules.

## Prediction and scope
Hypothesis: a small beam quadrupole can produce the noncentral force needed for a logarithmic orbit, without requiring an arithmetic input. Isolate its physical effect rather than fit an orbit. Same dimensionless conservative paraxial PDE as U44 with self strength h and reciprocal cross strength g. For Gaussian densities of equal power P and covariances S1,S2, write B=S1+S2=bI+D with tr D=0. For radial response K, cross-overlap C(R) has Fourier transform P² Khat exp(-k^T B k/2). Thus to first order in D, C=C0+ (D:Hess C0)/2, where C0 is the overlap of isotropic Gaussian densities with summed covariance bI. For R=r u, t perpendicular to u, the independently derived leading transverse force on beam 1 is
F_theta = g (C0''-C0'/r) (t^T D u)/r + O(||D||²).
This is the angular derivative of the overlap at fixed covariances, not a force fit to the orbit. For a Gaussian response of variance s² the exact plane Gaussian result is C=P² exp(-R^T M^-1 R/2)/(2pi sqrt(det M)), M=B+s²I; F=-g C M^-1 R. Reflection of both initial ellipses about the radial axis reverses the transverse force; circular initial profiles give zero; no cross coupling gives zero. The response and orientation determine torque continuously, not a universal pitch. On the plane total orbital torque R x F is offset by internal torque from rotational invariance; the numerical square periodic domain is not rotationally invariant, so no exact angular momentum conservation assertion is made for it. The linear formula assumes Gaussian densities, small D, fixed B for partial derivative and radial response; for nonGaussian freely evolved profiles it is a closure test rather than an identity. Direct actual force uses density overlap with independently evaluated material gradient. No arithmetic spectrum, imposed golden pitch or zeta input.

## Executed evidence
Local container NumPy/SciPy split-step Fourier PDE; ten configurations, all assertions passed. Each starts with two freely evolving elliptic Gaussian beams, not stationary solutions. Initial separation 6, opposite transverse tilts ±.08, power 10 each; material scale 1.5; default g=.2, h=1; z in [0,12]. Actual transverse force vs linear covariance closure and exact Gaussian closure; circular closure predicts zero transverse force up to periodic anisotropy. RMS errors normalized by peak total force on beam 1 over each run, not by transverse force. Early z<=2 and late z>=6. Signed initial force, peak transverse force, RMS values in following table. Baseline material Gaussian; power-law Fourier response (spatial exponential) and randomized mixture controls; no coupling, no self focusing, reflected and circular controls. No golden values used.
~~~
case                 initial Ftheta   initial linear   early linear RMS   late linear RMS   late full Gaussian RMS   late isotropic RMS   peak |Ftheta|    peak |F|
96 .04 baseline       .0016796634     .0015675889       .0028629106        .0092493489        .0036696341              .0745537450          .0027363354      .0298318872
128 .02 refined       .0016796634     .0015675889       .0028629065        .0092494886        .0036697263              .0745542291          .0027363286      .0298318018
eps .04               .0008088830     .0007782499       .0007461372        .0022969727        .0014076734              .0422675393          .0015201045      .0305185405
eps .02               .0003964034     .0003884284       .0001912672        .0015995597        .0015586339              .0253621425          .0008581939      .0308612762
eps 0                 0               0                 .0000789942        .0033695491        .0032291740              .0086290101          .0003727996      .0312015800
theta -.65           -.0016796634    -.0015675889       .0022488501        .0078400879        .0139012159              .0865830712          .0033845387      .0311639216
g 0                   0               0                 0                  0                  0                        0                   0                0
power-law Fourier     .0012503879     .0011958412       .0015392549        .0021378557        .0007026740              .0459247884          .0016653270      .0270900577
random mixture        .0014419534     .0013522242       .0024652750        .0055403153        .0016380093              .0633732845          .0022544990      .0278798783
h 0                   .0016796634     .0015675889       .0027554883        .0007198931        .0012121985              .0316459077          .0018080414      .0317215856
~~~
The initial exact Gaussian closure equals measured force to displayed 10 decimals for all controls. Gaussian plane closed form agrees to asserted 1e-8 in initial full vector. Initial linear absolute discrepancy declines by factors 3.66 and 3.84 on successive halving of eps, consistent with quadratic correction. Reflected initial sign changes exactly, not entire trajectory (tilts not reflected). Refined Gaussian late anisotropic full closure reduces RMS error ~20.3 fold versus circular control, but reflected case is worse (.01390 normalized) than baseline and worse than its linear closure, showing limits of the Gaussian ansatz; not exact closure of later nonGaussian shape. Circular initial profiles develop nonzero force from induced anisotropy. Max normalized energy deviation 6.23501e-5 across runs (normalization max(1,abs(H0))); baseline refined 1.54855e-5. Action reaction and power errors rounded zero at 10 decimals; assertions <1e-8. Largest edge fraction .00812614 for no self focusing, so late covariance/centroid data there particularly susceptible to periodic-domain bias; baseline refined .00042096. No full-plane error bound. These results are ordinary nonlocal wave deformation/torque, not a new fundamental law, arithmetic selector or general falsification. Investigator chose model, profiles, amplitudes, widths, tilts, kernels, seed, windows and resolution; randomized response is one seeded mixture, not ensemble; no direct RH/golden spiral test, causal material dynamics or empirical measurement. No independent CI audit.

## Reproduction
Save as u45.py; OPENBLAS_NUM_THREADS=1 python u45.py. Executed final script verbatim:
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq

def run(N=96,dt=.04,eps=.08,theta=.65,g=.2,kind=0,selfg=1.,seed=42,T=12):
 L=40.;d=L/N;P=10.;x=(np.arange(N)-N//2)*d;X,Y=np.meshgrid(x,x,indexing='ij');k=2*np.pi*fftfreq(N,d);kx,ky=np.meshgrid(k,k,indexing='ij');k2=kx*kx+ky*ky
 rng=np.random.default_rng(seed);s=1.5
 if kind==0: K=np.exp(-s*s*k2/2)
 elif kind==1: K=(1+s*s*k2)**(-1.5)
 else:
  a=rng.uniform(.2,.8);s1,s2=rng.uniform(.7,1.3,2)*s;K=a*np.exp(-s1*s1*k2/2)+(1-a)*(1+s2*s2*k2)**(-1.5)
 Q=np.array([[np.cos(2*theta),np.sin(2*theta)],[np.sin(2*theta),-np.cos(2*theta)]])
 S=1.25*(np.eye(2)*np.cosh(2*eps)+Q*np.sinh(2*eps));I=np.linalg.inv(S)
 def beam(c,v):
  u=X-c;w=Y;p=np.exp(-(I[0,0]*u*u+2*I[0,1]*u*w+I[1,1]*w*w)/4+1j*v*Y);return p*np.sqrt(P/(d*d*np.sum(abs(p)**2)))
 A=np.stack([beam(3,.08),beam(-3,-.08)]);kin=np.exp(-.5j*dt*k2)
 def fields():
  rho=abs(A)**2;F=fft2(rho);C=ifft2(K*F).real;return rho,F,C,selfg*C+g*C[::-1]
 def observe(t):
  rho,F,C,V=fields();FA=fft2(A);ux=ifft2(1j*kx*FA);uy=ifft2(1j*ky*FA)
  energy=d*d*(.5*np.sum(abs(ux)**2+abs(uy)**2)-.5*selfg*np.sum(rho*C)-g*np.sum(rho[0]*C[1]));gx=ifft2(1j*kx*K*F).real;gy=ifft2(1j*ky*K*F).real
  f=g*d*d*np.array([[np.sum(rho[0]*gx[1]),np.sum(rho[0]*gy[1])],[np.sum(rho[1]*gx[0]),np.sum(rho[1]*gy[0])]])
  c=np.array([[d*d*np.sum(r*Z)/P for Z in [X,Y]] for r in rho]);R=c[0]-c[1];r=np.linalg.norm(R);u=R/r;w=np.array([-u[1],u[0]])
  cov=[]
  for j in range(2):
   xx=X-c[j,0];yy=Y-c[j,1];cov.append(d*d/P*np.array([[np.sum(rho[j]*xx*xx),np.sum(rho[j]*xx*yy)],[np.sum(rho[j]*xx*yy),np.sum(rho[j]*yy*yy)]]))
  B=cov[0]+cov[1];b=np.trace(B)/2;D=B-b*np.eye(2);q=D[0,0]*kx*kx+2*D[0,1]*kx*ky+D[1,1]*ky*ky
  base=K*np.exp(-b*k2/2+1j*(kx*R[0]+ky*R[1])); pref=g*P*P/L**2
  def calc(F):return pref*np.array([np.real(np.sum(1j*kx*F)),np.real(np.sum(1j*ky*F))])
  lin=calc(base*(1-q/2));exact=calc(base*np.exp(-q/2));iso=calc(base)
  # independently derived Gaussian closed form on the plane
  M=B+s*s*np.eye(2);G=np.linalg.inv(M);closed=-g*P*P/(2*np.pi*np.sqrt(np.linalg.det(M)))*np.exp(-R@G@R/2)*(G@R)
  edge=d*d*np.sum(rho[:,(abs(X)>L/2-3)|(abs(Y)>L/2-3)])/(2*P)
  return np.array([t,r,w@f[0],w@lin,w@exact,w@iso,energy,np.max(abs(f.sum(axis=0))),np.max(abs(d*d*rho.sum(axis=(1,2))/P-1)),edge,np.linalg.norm(D)/b,np.linalg.norm(exact-closed),np.linalg.norm(f[0])])
 rec=[observe(0)];_,_,_,V=fields()
 for i in range(1,round(T/dt)+1):
  A*=np.exp(.5j*dt*V);A=ifft2(kin*fft2(A));_,_,_,V=fields();A*=np.exp(.5j*dt*V)
  if i%round(.2/dt)==0:rec.append(observe(i*dt))
 z=np.array(rec);t=z[:,0];a=z[:,2];lin=z[:,3];ex=z[:,4];scale=max(np.max(z[:,12]),1e-15);rel=lambda x,y,mask:np.sqrt(np.mean((x[mask]-y[mask])**2))/scale
 o=dict(N=N,dt=dt,eps=eps,theta=theta,g=g,kind=kind,selfg=selfg,seed=seed,initial_actual=a[0],initial_lin=lin[0],initial_exact=ex[0],early_lin_err=rel(a,lin,t<=2),late_lin_err=rel(a,lin,t>=6),early_full_err=rel(a,ex,t<=2),late_full_err=rel(a,ex,t>=6),late_null_err=rel(a,z[:,5],t>=6),peak_tan=max(abs(a)),peak_force=scale,anisotropy_max=max(z[:,10]),energyerr=max(abs(z[:,6]-z[0,6]))/max(abs(z[0,6]),1),actionreaction=max(z[:,7]),powererr=max(z[:,8]),edge=max(z[:,9]),initial_closed_err=z[0,11])
 print({k:round(float(v),10) for k,v in o.items()},flush=True)
 assert o['energyerr']<.002 and o['actionreaction']<1e-8 and o['powererr']<1e-8
 if kind==0:assert o['initial_closed_err']<1e-8
 assert abs(a[0]-ex[0])<1e-7
 return o
if __name__=='__main__':
 for params in [dict(),dict(N=128,dt=.02),dict(eps=.04),dict(eps=.02),dict(eps=0),dict(theta=-.65),dict(g=0),dict(kind=1),dict(kind=2),dict(selfg=0)]:run(**params)
~~~

RESUME HERE: U45 shows induced orientation-dependent noncentral forces, but no autonomous selection of pitch. Manager audit Fourier derivative sign, fixed-covariance derivative and normalization, compare reflected and circular controls. Next distinct experiment: derive and test the independently measured evolution equation of beam quadrupole (second moment and phase-current tensor), including cross-field work and tidal tensor; determine whether a closed angular libration can arise without a prescribed angle. No user-facing discovery notification. Previous evidence preserved.
