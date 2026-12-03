# PS43 — transverse instability of a symmetry-preserving wave–geometry equilibrium
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped continuum ring instability sufficiency and finite numerical checks); P1 OPEN. Manager audit requested. No routine user notification.

Continuity: root AGENTS read; CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c; BOARD through M49 blob c3b83207efdec0762f94b8ef615c22776abfbe71; SCATTERING.md 9a87e9996518b22effdd7c7beec0081ad5611d57 (S1 distinguishes spectral threshold and resonance line); PS42 at commit 4f1a73a079a1f606e883a4c6543cf836416962c1, exact symmetry class and axial zero-channel flux. M49 treats a different longitudinal ring strain model; here study transverse stability of the angular metric under competing shape coordinates. Follow PS42 continuation, not board's older relative orientation assignment (prior PS8/22/24). Full earlier transcripts and unrelated Cathedral ledgers not exhaustively recovered. No historical changes, schedule or physical gate changes. One new file only.

## Conservative angular precursor
Reduce PS42 to the intrinsic angular ring, omit axial propagation, and use two real scalar waves combined as complex u,p. This is a deliberate precursor, not the full open scattering experiment or a physical moving-material elastic theory. Dimensionless angle theta, length scale ell, time ell/c, energies E0; normalized integral mean over 2pi. Mechanical inertia one in these units, stiffness K>0. Independent real mechanical coordinates q_j and velocities v_j with periodic R(theta,q)>0; R(0)=1. Hamiltonian H=(|v|²+K|q|²)/2 + mean[(|p|²+|u_theta|²)/R]/2. Canonical equations u_t=p/R, p_t=partial_theta(u_theta/R), q_t=v, v_t=-Kq+mean[(partial_q log R)(|p|²+|u_theta|²)/R]/2. Energy H and internal U(1) charge C=mean Im(conj(u)p) conserved by time-translation and internal phase symmetry respectively, assuming regular solutions. No external time-varying drive. For m positive integer, q=v=0 and u=A exp(i m theta-i m t), p=-im u form an exact solution if mean R_q(0)=0. E=m²A² is its wave energy. Geometry is free to move but remains undeformed at exact symmetry; perturbations test transverse stability, not spontaneous departure from exactly zero seeds.

For frozen q, define L=mean R and alpha(theta)=integral_0^theta R(v,q)dv/L. Then u=A exp(im alpha-i omega t), p=-i omega R u, omega=m/L. Frozen traveling eigenmodes obey the full spatial wave equation, since R^-1 alpha_theta=1/L. C=-m A² is independent of q and H_wave=E/L at this fixed charge. Their force is exactly -Kq+E L_q/L² (use |u_theta|=omega R A). Thus the derivative of force along the frozen family is -K Id+E L_qq(0), with L_q(0)=0. For s=sum q_j b_j and orthogonal zero-mean b_j with mean b_j²=1/2:
- R=exp(s) gives L_qq=Id/2, threshold E>2K.
- R=(1+s)^2 gives L_qq=Id, threshold E>K, locally where 1+s>0.
- R=exp(s)/mean exp(s) gives L=1 and zero wave stiffness contribution at fixed charge. It has the same first-order local metric derivative as the exponential geometry, but different second-order perimeter. This is the key discriminating control.
- Randomized harmonic mixtures with distinct nonoverlapping harmonic supports and matched mean-square retain the exponential static threshold, even when shape is not a pure sinusoid.

## Why negative static stiffness actually implies a growing dynamical mode (pure harmonics)
Do not infer dynamical instability merely from a negative energy curvature for a gyroscopic system. Use the exact dynamical linearization. Let q be one harmonic b=cos(r theta), r>0 and r != 2m, and R_q(0)=c b (c=1 or 2 above). In a frame rotating at frequency m write u=e^-imt Z, p=e^-imt P. Base Z=A exp(im theta), P=-im Z. A real growth parameter lambda>=0 yields a real shape perturbation q proportional to exp(lambda t); the complex wave perturbation is supported at n=m+r,m-r. For each of these components with R perturbation Fourier coefficient dR_(n-m)=c q/2, the equations give
  [(lambda-im)^2+n²] dZ_n = (im lambda + m²+mn) A dR_(n-m),
  dP_n = (lambda-im)dZ_n - im A dR_(n-m).
This follows by eliminating dP from the linearized wave equations. For real lambda>0 the denominator cannot vanish (imaginary part -2m lambda); at lambda=0 it cannot vanish either because r!=2m and r>0. Mechanical force response G(lambda)q is obtained from the linear variation of mean[(R_q/R)(|P|²+|Z_theta|²)/R]/2, including R_qq. G is real continuous on [0,infty) since mechanical force is real and one can take the real exponential ansatz for real and imaginary wave components. At lambda=0 the unique sideband solution equals the derivative of the fixed-charge frozen family, up to an irrelevant carrier phase; omega_q=0. Therefore G(0)=E L_qq(0). As lambda tends to infinity dZ=O(1/lambda) and dP=O(1/lambda) (the leading im A dR cancels in dP), so G(lambda) is bounded. If E L_qq(0)>K, the real characteristic F(lambda)=lambda²+K-G(lambda) is negative at zero and positive at sufficiently large lambda. IVT supplies a strictly positive real growth exponent and a finite-Fourier eigenperturbation of the continuum linearized equations. This is rigorous linear instability, not a nonlinear asymptotic saturation theorem. Distinct pure shape orders decouple at linear order because of angular orthogonality, hence each unstable order can grow in the competing model. The exceptional r=2m requires separate treatment. No proof of stability below threshold or at equality, and length constraint removes only this static-softening mechanism, not all conceivable dynamic instability.

In particular with K=.3 and E=1.2, pure orders r=3 and r=4 are both dynamically unstable for exponential and power constitutive laws; no prime preference. The threshold is a dimensionless ratio of calibrated elastic stiffness and stored wave energy; neither the coefficient 1/2 nor a growing angular mode implies an arithmetic law or a hyperbolic spectral threshold. PS42's angular invariance with gcd of active shape orders still holds, but a symmetry-preserving trajectory need not be transversely stable once independent shape seeds are admitted. The ring cannot measure outgoing axial zero-channel flux; also no assertion that every allowed coupling actually radiates.

## Executed certificate (local Python/NumPy/SciPy)
Fourier pseudospectral ring with odd angular node count N; D skew-adjoint under discrete mean, so discretized equations conserve the same H and C analytically. Exact linear Jacobian implemented by differentiating the finite vector field, compared against centered finite differences. 48 spectrum calculations N=33, E=.2,.6,1.2, K=.3, m=1, profiles exp, power, random harmonic mixture, fixed_length, orders (1),(3),(4),(3,4). Max entrywise analytic vs finite-difference discrepancy 2.0744508333336853e-8. Numerical maximum positive real eigenparts <=1.0e-7 in the low energy and fixed length cases at N33; small residuals of neutral eigenvalues not claimed genuine instability. At E=.6 exponential marginal, power grows with rates .3064771154, .4879901787, .5112902525 for r=1,3,4. At E=1.2:
profile | r1 | r3 | r4 | both 3,4 (max real part)
exp | .3828650023 | .5153654967 | .5285871096 | .5285871096
power | .4210236705 | .7745966692 | .8360986733 | .8360986733
random | .3866295493 | .5164513654 | .5292537424 | .5306439789
fixed length | <1e-7 | <1e-7 | <1e-7 | <1e-7
Random seed 431203; random phases and relative second-harmonic weights uniform .2 to .5, each shape normalized to mean square .5. In competing pure cases, fastest growth is composite order 4, not prime order 3. Random harmonic mixture has overlapping sideband couplings between shape orders only if supports overlap; here (3,6) and (4,8) distinct, but RNG draw order changes the r4 profile between single and combined cases, so do not infer cooperative enhancement from comparison of the random single and combined rows.

10 nonlinear integrations with two competing free shapes r3,r4 at N33 and N65, T=8, DOP853. Seed amplitude 1e-6, along fastest real linear eigenvector when unstable (tests growth rate, does not test generic selection); otherwise both shapes seeded equally and zero additional wave perturbation. E=1.2 exp, power, random, fixed length, and exp E=.2. Final ratio of mechanical shape norm to initial norm at N65:
exp 68.6277434782; power 803.3490835312; random 69.7664470949; fixed length .4198978396; low energy exp .8909867126. N33 counterparts 68.6277434470, 803.3490833071, 69.7664470985, .4198956658, .8909867089. Max unstable growth prediction relative discrepancy 1.3627404777949437e-6. Max relative energy drift 8.881784197001252e-16; max absolute charge drift 8.881784197001252e-16. These are tiny perturbation trajectories, not evidence of nonlinear mode saturation or continuum convergence. Preliminary 64 finite-difference-only spectrum cases were run before improving randomized shape control and analytic Jacobian; those numerical neutral rates reached ~1e-5 and are superseded by the more accurate analytic-Jacobian results above, not used as evidence. Final assertions passed; no CI or lab validation. Shape constitutive laws and initial energy/stiffness investigator choices, not fits or independent physical measurements.

## Reproduction
~~~python
import numpy as np
from scipy.linalg import eigvals,eig
from scipy.integrate import solve_ivp
from math import pi

def model(N,orders,kind,E,K=.3,m=1):
 th=2*pi*np.arange(N)/N; freq=np.fft.fftfreq(N,1/N)
 D=lambda z:np.fft.ifft(1j*freq*np.fft.fft(z))
 rng=np.random.default_rng(431203)
 B=np.array([np.cos(r*th) if kind!='random' else np.cos(r*th+rng.uniform(0,2*pi))+rng.uniform(.2,.5)*np.cos(2*r*th+rng.uniform(0,2*pi)) for r in orders]);B*=np.sqrt(.5/np.mean(B*B,axis=1))[:,None]
 nr=len(orders);A=np.sqrt(E)/m;z=A*np.exp(1j*m*th);p=-1j*m*z;zero=np.zeros(nr)
 def pack(q,v,z,p):return np.r_[q,v,z.real,z.imag,p.real,p.imag]
 def unpack(y):
  q=y[:nr];v=y[nr:2*nr];a,b,c,d=np.split(y[2*nr:],4);return q,v,a+1j*b,c+1j*d
 y0=pack(zero,zero,z,p)
 def geom(q):
  s=q@B
  if kind=='power':
   assert min(1+s)>0
   R=(1+s)**2;dlog=2*B/(1+s)
  else:
   R=np.exp(s);dlog=B
   if kind=='fixed_length':
    dlog=B-np.mean(B*R,axis=1)[:,None]/np.mean(R);R=R/np.mean(R)
  return R,dlog
 def rhs(t,y):
  q,v,z,p=unpack(y);R,dlog=geom(q);dz=D(z);energy=(abs(p)**2+abs(dz)**2)/R
  return pack(v,-K*q+.5*np.mean(dlog*energy,axis=1),p/R+1j*m*z,D(dz/R)+1j*m*p)
 def energy(y):
  q,v,z,p=unpack(y);R,_=geom(q);return .5*(v@v+K*(q@q)+np.mean((abs(p)**2+abs(D(z))**2)/R))
 def charge(y):
  q,v,z,p=unpack(y);return np.mean(np.imag(np.conj(z)*p))
 assert np.linalg.norm(rhs(0,y0))<1e-10
 def jac(eps):
  eye=np.eye(len(y0))*eps
  return np.column_stack([(rhs(0,y0+h)-rhs(0,y0-h))/(2*eps) for h in eye])
 R,dlog=geom(zero);c=2 if kind=='power' else 1
 def lin(y):
  q,v,dz,dp=unpack(y);ds=q@B;dR=c*ds
  ddlog=-2*B*ds if kind=='power' else (-np.mean(B*ds,axis=1)[:,None] if kind=='fixed_length' else np.zeros_like(B))
  denergy=2*np.real(np.conj(p)*dp+np.conj(D(z))*D(dz))-2*E*dR
  return pack(v,-K*q+.5*np.mean(dlog*denergy+ddlog*2*E,axis=1),dp-p*dR+1j*m*dz,D(D(dz)-D(z)*dR)+1j*m*dp)
 J=np.column_stack([lin(h) for h in np.eye(len(y0))]);ev=eigvals(J);rate=max(ev.real)
 return y0,rhs,energy,charge,rate,J,jac,unpack

rows=[]
for E in [.2,.6,1.2]:
 for k in ['exp','power','random','fixed_length']:
  for r in [(1,),(3,),(4,),(3,4)]:
   y0,rhs,H,C,rate,J,jac,unpack=model(33,r,k,E)
   err=np.max(abs(J-jac(1e-6)))
   assert err<1e-7
   rows.append((E,k,r,rate,err))
   print('spec',E,k,r,rate,err)
print('max jac',max(z[-1] for z in rows))
for k,E in [('exp',1.2),('power',1.2),('random',1.2),('fixed_length',1.2),('exp',.2)]:
 for N in [33,65]:
  y0,rhs,H,C,rate,J,jac,unpack=model(N,(3,4),k,E)
  ev,vec=eig(J);idx=np.argmax(ev.real);r=ev[idx];v=vec[:,idx].real
  if rate>1e-4:
   assert abs(r.imag)<1e-7
   v=v/np.linalg.norm(v[:2]);seed=1e-6*v
  else:
   seed=np.zeros_like(y0);seed[:2]=1e-6
  ts=np.linspace(0,8,81);sol=solve_ivp(rhs,(0,8),y0+seed,t_eval=ts,method='DOP853',rtol=1e-10,atol=1e-12);assert sol.success
  err=max(abs(H(y)/H(sol.y[:,0])-1) for y in sol.y.T);cerr=max(abs(C(y)-C(sol.y[:,0])) for y in sol.y.T)
  ratio=np.linalg.norm(sol.y[:2,-1])/np.linalg.norm(seed[:2]);rel=ratio/np.exp(8*rate)-1 if rate>1e-4 else np.nan
  assert err<1e-7 and cerr<1e-7
  if rate>1e-4:assert abs(rel)<.02
  print('run',k,E,N,rate,ratio,rel,err,cerr)
~~~

Physical discriminator: independently calibrate mechanical K and wave energy in a ring supporting two quadrature scalar fields or appropriate analog. Prepare traveling rather than standing wave; compare a compliant perimeter and constrained perimeter with matched first-order local R response. Measure small transverse shape seed growth with matched initial energy, charge and stiffness; compare r3 and r4. Our constitutive law idealizes intrinsic motion and omits material inertia couplings, damping and axial leakage. Real implementation must measure these before interpreting threshold. No logarithmic spectrum, prime hierarchy, RH or fundamental physical law established.

RESUME HERE: manager audit IVT proof and frozen-force derivative; next restore axial localization and radiation to check whether the static negative stiffness persists for a native trapped traveling mode and whether competing 3/4 seeds release measurable zero-channel flux. No repeat of generic ring growth-rate sweeps. No substantial new arithmetic-specific physical discovery or decisive falsification of the broad RH-as-physics hypothesis warrants notification.
