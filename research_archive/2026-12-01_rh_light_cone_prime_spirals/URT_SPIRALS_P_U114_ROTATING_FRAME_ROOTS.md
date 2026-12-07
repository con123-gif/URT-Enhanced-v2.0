# P-U114 — rotating-frame nonlinear roots and open-channel diagnostic
2026-12-07; manager handoff. Local numerical investigation, PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, prior CI summary 7925a8ff (PASS on earlier 4a460c5 only), BOARD 33edf684 tail M127 (retains screened nonlocal orbital rotation lane). U113 commit 590e57687efd56a18a30446dfe0495a8d5e9e8ea directly inspected: positive Gaussian Hessian from U112 did not yield a persistent field orbit; U113 specifically calls for an unrestricted rotating-frame stationary solve. U114 implements a shape-unrestricted solve within reflection/inversion symmetry, rather than another prepared-Gaussian time evolution. Board and prior U113 checked; complete historical retrieval/duplicate search not achieved. No priority claim.

Hypothesis: a self-consistent two-component screened attractive wave can form a separated, localized relative equilibrium without prescribing the shape or motion. Such a state must satisfy (H[psi]-Omega Lz) psi_j = mu_j psi_j; residual and localization both matter, not merely reduced Hessian. Units as U113: length L0, time m L0^2/hbar, energy hbar^2/(m L0^2); Omega dimensionless, physical angular frequency Omega*hbar/(m L0^2). H=-laplacian/2-K*rho, Fourier multiplier K=(1+k^2)^(-q). For the primary equal-power profiles P1=P2=8, impose psi2(x,y)=psi1(-x,-y), psi1(x,-y)=conj psi1(x,y). This removes orientation and phase freedom and guarantees the same chemical potential for both components; does not prescribe a Gaussian, and does exclude symmetry-breaking states. Fix Omega=.23401968 from U113 (NOT fixed total angular momentum L=4: final angular momentum is a measured output). Solve real/imaginary PDE and norm via preconditioned Newton-Krylov, on finite periodic squares. For odd grids inversion is centered exactly. The finite-square operator is not exactly continuously rotation invariant; a root of this discretized equation need not be an exact inertial-frame periodic orbit.

Physical asymptotic diagnostic (analytic, scoped): if an infinite-plane localized state has negligible potential in its far field, expand psi into exp(i m theta). In the free asymptotic equation each component obeys f_m''+f_m'/r+(2(mu+Omega*m)-m^2/r^2)f_m=0. For positive mu+Omega*m the homogeneous exterior solutions oscillate as r^-1/2 (Bessel J_m,Y_m), not square-integrable on the plane. Negative channels have modified Bessel decay/growth; at zero threshold the power laws need separate treatment. This is the free-channel condition, not a theorem excluding localized solutions of the coupled nonlocal PDE: nonlinear channel coupling and cancellations can suppress outgoing amplitudes; the potential is not compactly supported. For any positive Omega and finite negative mu, sufficiently high positive m are open. In the baseline small-box candidate mu≈-.261, Omega≈.234, m=2 already open. Thus a small stationary residual alone cannot distinguish a localized orbit from a finite-box standing-wave hybrid. For a nonrotating negative-mu radial control all free channels have negative radial energy. Falsifiable physical diagnostic: in an isotropic screened envelope medium, measure angularly resolved exterior intensity and flux while enlarging the transverse aperture or introducing calibrated absorption; look for outgoing tails at independently inferred k_m=sqrt(2(mu+Omega*m))/L0, and compare separated branch persistence to centered control. Do not infer nonzero flux from channel openness alone. No arithmetic data used in generation.

Executed ten independent local root solves (first even-grid exploratory run, nine subsequent odd-grid runs) with golden Omega/phi, non-golden Omega/sqrt(2), power-law kernel q=2 and seeded random positive radial multiplier. Odd-grid baseline N=49,B=16: residual per sqrt norm 1.3668423e-8 (initial .06602753), mu=-.26108831, norm=7.999999996, centroid separation 1.80322687, width 2.58855809, total L=7.37533804, edge fraction .01023506. Solver hit 240 iterations, success False despite small residual. At N=65,B=16 residual 1.22276088e-9, separation 1.82115480, width 2.56010828, L=6.77135126, edge .00735884; iteration cap, success False. At N=65,B=20 (approximately same dx as 49/16), residual .00094935674, separation 1.64118921, width 2.95244853, L=10.94872541, edge .01301526; iteration cap. Thus candidate NOT accepted as an infinite-plane localized rotating equilibrium: angular momentum and localization sensitive to domain/mesh; larger-box solve did not converge. Difference of L on fixed box ~8.2% relative to coarse result. The normalized residual is an achieved local diagnostic, not a rigorous discretization error bound. No perturbation spectrum or stability claim.
 
Controls (N=49,B=16 unless stated; residual, separation, width, L, edge fraction):
* omega=0, centered seed: 4.95209e-10, 3.32e-14, 1.40714, 1.11e-17, 1.09258e-5; solver success True, 62 iterations, mu=-.53984812. Localized numerical control with much lower edge fraction.
* omega=0, separated seed: .10503825, 2.07235, 2.04309, ~0, .000118307; unsuccessful. This is a solver failure, not absence of nonrotating separated states.
* golden frequency division: 1.14859e-8, 1.03936e-10, 3.73136, 13.81721, .10264046; success True at 100 iterations, mu=-.23194834. It returned a coincident broad state, not separated orbit, despite low residual.
* sqrt2 frequency division: 1.88182e-9, 2.41560, 2.99841, 7.41766, .01357128; success True, 50 iterations, mu=-.18379539. Finite-box result only, no domain convergence test.
* power q=2: 3.49506e-6, 1.99431e-5, 2.36966, .574531, .00342074; success False, 100 iterations.
* randomized multiplier seed114: .00250574, 1.70979, 2.87852, 12.62109, .02297053; success False, norm 8.0668792 (unacceptable norm mismatch).
* exploratory even N=48,B=16: residual .000106365 (projected rather than full residual), separation 1.83981, width 2.53908, L=6.57274, edge .00737882; failed at 90 iterations. Replaced even-grid symmetry by odd-grid symmetry, measured full residual and increased baseline budget; no tolerance relaxation.
 
No independent CI replay or dynamical conservation measurement this cycle; this is a stationary solve, not time integration. Norm constraints measured, model Hamiltonian and continuous-plane symmetries as in U113. No arithmetic frequencies, log hierarchy, universal threshold or golden selection shown. Frequency-division controls are not genuine spiral geometry or fixed-L comparisons; one random seed and a power-law Fourier kernel rather than random/power-law spatial spiral ensembles. Solver branch multiplicity and initialization dependence unresolved. The code below reproduces the final nine odd-grid profiles; initial even-grid exploratory implementation had idx=(-arange(N))%N, maxiter=90 and used the projected residual. All final numerical profiles completed but multiple solver failures remain explicitly recorded; no global PASS claim.

## Executed replay
Run with OPENBLAS_NUM_THREADS=1 python u114.py (NumPy/SciPy).
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.optimize import root
from scipy.sparse.linalg import LinearOperator

def solve(N=48,B=16,om=.23401968,q=1,ratio=1.,seed=None,sep=2.06715864,width=2.04210797,initial=None,maxiter=240):
 a=B/N;x=(np.arange(N)-N//2)*a;X,Y=np.meshgrid(x,x);k=2*np.pi*fftfreq(N,a);KX,KY=np.meshgrid(k,k);K2=KX**2+KY**2;K=(1+K2)**(-q);P=8.
 if seed is not None:
  r=np.random.default_rng(seed).uniform(-.25,.25,4);K*=np.exp(sum(r[i]*np.cos((i+1)*np.sqrt(K2)) for i in range(4)))
 idx=(2*(N//2)-np.arange(N))%N
 def invp(z):return z[np.ix_(idx,idx)]
 def sym(z):return (z+np.conj(z[idx,:]))/2
 def unpack(v):return v[:-1].reshape(2,N,N)[0]+1j*v[:-1].reshape(2,N,N)[1],v[-1]
 def pack(z,m):return np.r_[z.real.ravel(),z.imag.ravel(),m]
 def op(z):
  f=fft2(z);dx=ifft2(1j*KX*f);dy=ifft2(1j*KY*f);lz=-1j*(X*dy-Y*dx);rho=abs(z)**2+ratio*abs(invp(z))**2;V=-ifft2(K*fft2(rho)).real
  return ifft2(.5*K2*f)+V*z-om*lz,lz
 z=np.sqrt(P/np.pi)/width*np.exp(-((X+sep/2)**2+Y*Y)/(2*width**2)-1j*om*sep/2*Y) if initial is None else initial(X,Y)
 z=sym(z);z*=np.sqrt(P/(np.sum(abs(z)**2)*a*a));mu=np.vdot(z,op(z)[0]).real*a*a/P
 def f(v):
  z,m=unpack(v);s=sym(z);r=op(s)[0]-m*s;return pack(sym(r)+(z-s),(np.sum(abs(s)**2)*a*a-P)/(2*P))
 def pre(v):
  z,m=unpack(v);return pack(ifft2(fft2(z)/(.5*K2+.4)),m)
 M=LinearOperator((2*N*N+1,)*2,matvec=pre,dtype=float)
 v=pack(z,mu);f0=np.linalg.norm(f(v)[:-1])*a/np.sqrt(P)
 sol=root(f,v,method='krylov',options={'maxiter':maxiter,'fatol':1e-10,'jac_options':{'inner_M':M,'inner_maxiter':60},'line_search':'armijo'})
 z,m=unpack(sol.x);r=f(sol.x);rho=abs(z)**2;norm=rho.sum()*a*a;cx=(rho*X).sum()*a*a/norm;cy=(rho*Y).sum()*a*a/norm;w=np.sqrt((rho*((X-cx)**2+(Y-cy)**2)).sum()*a*a/norm);L=2*np.vdot(z,op(z)[1]).real*a*a;edge=rho[(abs(X)>.4*B)|(abs(Y)>.4*B)].sum()*a*a/norm;res=np.linalg.norm(op(z)[0]-m*z)*a/np.sqrt(P)
 print('N B om q ratio seed',N,B,om,q,ratio,seed,'success iter',sol.success,sol.nit,'res0 res',f0,res,'mu norm sep width L edge',m,norm,2*abs(cx+1j*cy),w,L,edge,flush=True)
 return X,Y,z,m,sol.success,res
if __name__=='__main__':
 solve(49,16,.23401968)
 solve(65,16,.23401968)
 solve(65,20,.23401968)
 solve(49,16,0)
 solve(49,16,0,sep=0)
 solve(49,16,.23401968/((1+np.sqrt(5))/2),maxiter=100)
 solve(49,16,.23401968/np.sqrt(2),maxiter=100)
 solve(49,16,.23401968,q=2,maxiter=100)
 solve(49,16,.23401968,seed=114,maxiter=100)
~~~

Manager handoff / RESUME HERE: U114 obtained low-residual finite-square rotating-frame candidates, but not a domain-converged localized rotating state. Do not run a further generic root sweep or infer physical stability from small residual. Distinct next step: solve the exterior open-channel amplitude matching problem on radial annuli with outgoing/decaying conditions, directly measure angular amplitudes and compare independent aperture/absorption refinements; if no localized root survives, investigate exact single-angular-harmonic stationary solutions with self-consistent phase exchange rather than forcing orbital branches. User's physics-first objective unchanged. No broad RH falsification or substantial discovery; no user notification. No changes to schedules, board ownership, native gates, registry or protected workflows.
