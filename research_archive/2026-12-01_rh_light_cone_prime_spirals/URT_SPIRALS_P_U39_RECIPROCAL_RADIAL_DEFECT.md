# P-U39 — reciprocal radial defect and nonlinear screening — 2026-12-03

P1/G1 OPEN. Manager handoff. Continuation of P-U38, commit 1486ff793eb31fad91b1dc28c6fcfcac09081db8: externally imposed inverse-square attraction gives logarithmic nodes but unstable scalar modes above the Hardy threshold. This session asks whether a reciprocal field can generate the attraction and then stabilize itself. Prior-work preflight: root AGENTS, leading state/log/protocol/continuity, U38 and BOARD M43 tail read; commit searches P-U39, monopole condensate and hedgehog returned no matches (not exhaustive). Manager board retains optical lane; following this lane's U38 explicit next step, a distinct radial experiment, not M43 counterflow or a Cathedral native operator. CI summary at f74f2f7, run 47108866608, shows widespread gating failures in the separate Cathedral lane; not repaired or claimed passed. No changes to protected files or other agents' work. Status: scoped analytic result and locally executed numerical certificate; physical identification pending.

## Physical hypothesis

A topological orientational texture can generate an inverse-square attraction through its own gradients rather than an externally specified potential. Can reciprocal coupling support the logarithmic phase of U38 without a linear instability? Use an O(3) scalar triplet F and a real scalar s with canonical relativistic kinetic terms and potential V=((|F|²-1)+k s²)²/4+(b-k²)s⁴/4. Choose b>k² and k>=0. The conserved total energy (kinetic + gradient + V) is nonnegative, and both equations have local characteristic speed c. In natural units, starting from quartic self-coupling lambda and vacuum field magnitude v, measure fields in v, lengths in 1/(sqrt(lambda)v), times in that length/c, k and b are ratios of physical quartic couplings to lambda. Gravity neglected. No arithmetic or golden inputs. A finite spherical cavity of radius R with fixed unit-degree hedgehog boundary F=hat r, s=0 has no boundary energy flux. Topological sector and boundary are chosen, not generated from an unconstrained vacuum. The isolated global monopole has divergent total energy as R grows; no finite-energy infinite-space soliton is claimed.

Set F=h(r,t) hat r, s=s(r,t), regular h(0)=0 and s'(0)=0. Radial static equations:

h''+2h'/r = 2h/r² + (h²-1+k s²)h,
s''+2s'/r = [k(h²-1)+b s²]s.

With s=0, h→1 has leading expansion h=1-1/r²+O(r^-4) on a smooth asymptotic branch. Thus the singlet sees a dynamically sourced potential k(h²-1)≈-2k/r². If 2k>1/4, sufficiently wide logarithmic annuli have negative quadratic direction by U38's compact-support trial, even though the *total* energy is positive: the uncondensed texture is an excited saddle. Finite-volume threshold differs; the observed k=.2 case has a positive lowest mode at R=64 even though 2k>.25. In the scalar wave linearization the negative eigenvalue predicts exponential growth, not energy nonconservation.

## Exact radial stability mechanism

Let u=r h, w=r s. In the radial Hilbert space with flat measure dr, define L_u=-d²/dr²+2/r²+h²-1+k s² and L_w=-d²/dr²+k(h²-1)+b s². Static solutions obey L_u u=L_w w=0. For a strictly positive u,w on (0,R), the ground-state identity for compactly supported real perturbations f is <f,L_u f>=integral u²|(f/u)'|² dr, and likewise w; extend by closure to the regular Dirichlet fluctuation form. This uses positive stationary profiles, not a claim of existence for all couplings. The radial amplitude Hessian is exactly diag(L_u,L_w)+2 M, where M=[[h²,k h s],[k h s,b s²]], positive definite pointwise in the open interval for positive h,s and b>k². Thus the positive stationary branch has no negative radial amplitude modes. The same L_w is the phase Hessian if the real singlet is extended to a complex singlet with V depending on |s|²; in that extension the phase zero mode is the symmetry direction. This extension is an analytic observation, not simulated. No nonradial or full nonlinear stability theorem claimed.

For a smooth infinite-volume asymptotic branch with nonzero r s→C and power-series-compatible derivative decay, the stationary equations require
h²-1≈-(2+k C²)/r², C²=2k/(b-k²).
Then the effective coefficient g_eff(r)=r²[k(1-h²)-b s²] tends to ZERO, not 1/4. This is a conditional asymptotic balance, not a proof of that limit for every branch or sequence of cavities. It gives an independently measurable prediction: a defect can source inverse-square attraction, but the condensate cancels it at leading order rather than sustaining marginal logarithmic standing waves. Finite-box deviations should depend on R and couplings. A physical realization would require independent calibration of vacuum scale, wave speed, both couplings, and a fixed degree-one boundary, then measure the singlet growth rate about s=0 and the effective potential on the stationary branch. No phase pitch or prime frequencies are prescribed; a static nodeless condensate does not generate the RH/golden spiral interference.

Related established literature: J.R. Morris, Charged global monopoles, Phys Rev D 49, 1105 (1994), https://doi.org/10.1103/PhysRevD.49.1105 (local U(1) core condensate); core phase structure in cosmic strings and monopoles, https://arxiv.org/abs/hep-ph/9803355 (gauged monopole example). This is a scoped model-specific discriminator, not a claim that defect condensation is new physics.

## Executed numerical certificate

13 radial stationary/Hessian configurations plus 5 external power-law controls, in local Python NumPy/SciPy sandbox, single BLAS thread. Baseline minimization followed by sparse Newton refinement, finite differences; real singlet. For unstable s=0 branches perturb in lowest mode and minimize, with three randomized material/initialization controls. For positive lowest mode use uncondensed branch; no claim of global optimality or absence of other states. Perturbation is investigator-selected, and minimization is NOT conservative time evolution. Discrete energy in code differs from the physical radial energy divided by 4pi by the fixed boundary constant R/2; differences and gradients agree. Full Hessian computed with eigsh smallest algebraic, no certified eigenvalue intervals. All assertions passed; largest residual 5.45e-12, positive minimum radial Hessian for every reported final state. At R=64,k=.5,b=1, uncondensed lowest eigenvalue -.0129856769 predicts growth .1139547 in dimensionless time; final amplitude Hessian min .00308186492, energy change -.0378886106 (divided by 4pi), g0≈1.00486. At R=256, median g_eff≈.19478, below the inverse-square threshold but still far from zero; median r|s|≈1.0364 vs conditional infinite-volume prediction 1.1547. The measured g_eff is window median R/8<r<R/3, not an exact potential constant. Increasing R reduces g_eff in this series; no numerical proof of convergence to zero. Halving dr at R=64 changes final lowest eigenvalue by ~1.04e-7. Randomized controls all have stable radial amplitude Hessians on the chosen branch. External power laws matched at r≈R/4, softened at unit radius, are nonreciprocal comparisons of uncondensed singlet operator only; they do not conserve total coupled-field energy or test nonlinear screening. Strongly varying lowest modes show that fixed-depth calibration is not enough to select a threshold. No statistical significance inferred from three random samples.

Limitations: chosen potential, topological preparation, finite walls, massless scalar in vacuum (a choice of quadratic term), nondimensional material parameters, radial ansatz and numerical discretization. No physical time integration, empirical apparatus, nonradial stability, independent audit, direct RH/golden interaction, or arithmetic spectrum. No substantial new fundamental discovery or broad falsification. The exact radial factorization and conditional tail are useful restricted results.

## Reproduction (executed Python)

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize
from scipy.sparse import diags,bmat
from scipy.sparse.linalg import spsolve,eigsh

def run(R,dr,k,b,seed=0):
 n=round(R/dr)-1; dr=R/(n+1); r=dr*np.arange(1,n+1); off=np.full(n-1,-1/dr**2); rng=np.random.default_rng(seed)
 def D(u,right):return (2*u-np.r_[0,u[:-1]]-np.r_[u[1:],right])/dr**2
 def fg(x):
  u,w=x.reshape(2,n);h=u/r;s=w/r;a=h*h-1
  E=dr*(.5*np.sum(np.diff(np.r_[0,u,R])**2+np.diff(np.r_[0,w,0])**2)/dr**2+np.sum(h*h+r*r*(a*a/4+k*a*s*s/2+b*s**4/4)))
  return E,dr*np.r_[D(u,R)+(2/r**2+a+k*s*s)*u,D(w,0)+(k*a+b*s*s)*w]
 def mat(d):return diags([off,2/dr**2+d,off],[-1,0,1],format='csc')
 def Hess(x):
  h,s=x.reshape(2,n)/r; C=diags(2*k*h*s)
  return bmat([[mat(2/r**2+3*h*h-1+k*s*s),C],[C,mat(k*(h*h-1)+3*b*s*s)]],format='csc')
 def base(u):
  e,g=fg(np.r_[u,np.zeros(n)]);return e,g[:n]
 opt=dict(gtol=2e-9,ftol=1e-14,maxiter=22000,maxcor=30)
 q=minimize(base,r*r/np.sqrt(r*r+2),jac=True,method='L-BFGS-B',options=opt);u=q.x
 for _ in range(5):u-=spsolve(mat(2/r**2+3*(u/r)**2-1),base(u)[1]/dr)
 h=u/r; E0=base(u)[0]; ev,z=eigh_tridiagonal(2/dr**2+k*(h*h-1),off,select='i',select_range=(0,2)); w=abs(z[:,0]);w*=.5/max(w/r)
 if seed:w*=1+.05*rng.normal(size=n)
 if ev[0]<0:
  res=minimize(fg,np.r_[u,w],jac=True,method='L-BFGS-B',options=opt);x=res.x
  for _ in range(8):
   d=spsolve(Hess(x),fg(x)[1]/dr);x-=d
   if max(abs(d))<1e-9:break
 else:x=np.r_[u,np.zeros(n)]
 H,S=x.reshape(2,n)/r; A=Hess(x); lo=eigsh(A,k=1,which='SA',return_eigenvectors=False,tol=1e-8)[0]; E,G=fg(x); err=max(abs(G))/dr
 mask=(r>R/8)&(r<R/3); fit=lambda a:float(np.median(a[mask])); g0=fit(r*r*k*(1-h*h)); g1=fit(r*r*(k*(1-H*H)-b*S*S)); amp=fit(r*abs(S)); C=np.sqrt(2*k/(b-k*k))
 assert err<2e-9 and lo>0 and b>k*k
 if ev[0]<0:assert E<E0 and min(S)>0
 print(f'{R:g} {dr:g} {k:.6f} {b:.6f} {seed} {ev[0]:.9g} {E-E0:.9g} {err:.3g} {max(abs(S)):.8g} {g0:.8g} {g1:.8g} {amp:.8g} {C:.8g} {lo:.9g}',flush=True)
 if R==64 and k==.5 and b==1 and dr==.1:
  mid=R/4; idx=np.argmin(abs(r-mid)); V=k*(1-h[idx]**2)
  for p in [1,1.5,2,2.5,3]:
   pot=-V*((mid*mid+1)/(r*r+1))**(p/2); val=eigh_tridiagonal(2/dr**2+pot,off,select='i',select_range=(0,0),eigvals_only=True)[0];print('external',p,val,flush=True)
 return
if __name__=='__main__':
 print('R dr k b seed base_min deltaE residual maxpsi g0 g_eff rpsi C_asym Hess_min')
 for k,b in [(0,1),(.08,1),(.2,1),(.5,1),(.7,1),(.5,2)]:run(64,.1,k,b)
 for R,dr in [(32,.1),(128,.1),(256,.2),(64,.05)]:run(R,dr,.5,1)
 rng=np.random.default_rng(39)
 for seed in range(1,4):run(64,.1,rng.uniform(.35,.85),rng.uniform(1,2),seed)
~~~

Run with OPENBLAS_NUM_THREADS=1 python u39.py (extract code block).

~~~text
R dr k b seed base_min deltaE residual maxpsi g0 g_eff rpsi C_asym Hess_min
64 0.1 0.000000 1.000000 0 0.00240956655 0 1.33e-12 0 0 0 0 0 0.00240956655
64 0.1 0.080000 1.000000 0 0.00202940977 0 1.33e-12 0 0.16077822 0.16077822 0 0.40128618 0.00202940977
64 0.1 0.200000 1.000000 0 0.0011580989 0 1.33e-12 0 0.40194556 0.40194556 0 0.64549722 0.0011580989
64 0.1 0.500000 1.000000 0 -0.0129856769 -0.0378886106 1.27e-12 0.33387355 1.0048639 0.36748315 0.92472574 1.1547005 0.00308186492
external 1 -0.00024085381465987043
external 1.5 -0.0005911596865277164
external 2 -0.011437807521699924
external 2.5 -0.44001090316840064
external 3 -5.522006537243698
64 0.1 0.700000 1.000000 0 -0.0442215449 -0.200399832 1.3e-12 0.56432181 1.4068095 0.29839149 1.4817173 1.6568337 0.00370227931
64 0.1 0.500000 2.000000 0 -0.0129856769 -0.0164944506 1.16e-12 0.22285117 1.0048639 0.36219797 0.60750317 0.75592895 0.00309228308
32 0.1 0.500000 1.000000 0 -0.0128657519 -0.0219775683 7.65e-13 0.31527668 1.0237637 0.5734146 0.7743741 1.1547005 0.00977348217
128 0.1 0.500000 1.000000 0 -0.0129857694 -0.0474081667 2.68e-12 0.33835733 1.0011747 0.2493394 1.001417 1.1547005 0.000830829255
256 0.2 0.500000 1.000000 0 -0.0129854056 -0.0525347386 1.25e-12 0.33904024 1.0002911 0.19478273 1.0363997 1.1547005 0.000214183405
64 0.05 0.500000 1.000000 0 -0.012985776 -0.0378936147 5.45e-12 0.33398289 1.0048812 0.3673021 0.9247203 1.1547005 0.00308196893
64 0.1 0.600856 1.539335 1 -0.0264852184 -0.0528983477 1.31e-12 0.34112129 1.207557 0.3145304 0.87350729 1.0098826 0.00345518202
64 0.1 0.417937 1.306387 2 -0.00563794351 -0.00966317184 1.23e-12 0.20479752 0.83993982 0.41997422 0.61046909 0.85941296 0.00261021559
64 0.1 0.639592 1.791287 3 -0.0329129296 -0.0571947884 1.29e-12 0.33967695 1.2854065 0.29700251 0.84847143 0.96201065 0.00356896863
~~~

## RESUME HERE / manager audit

Please audit the ground-state Hessian factorization, the conditional tail balance, and the distinction between nonnegative absolute energy and negative quadratic variation. Next executable question: in the same Hamiltonian finite cavity, start near s=0 and measure time-domain growth vs sqrt(-lambda_min), nonlinear energy redistribution and whether an isolated trajectory ever stays near the stationary branch rather than simply oscillating. Use energy-conserving or symplectic integration with refinement, null k=0 and below-threshold cases. Do not equate minimization with dynamical attraction. Only after confirming causal saturation investigate angular perturbations or independently generated spiral phases. No notification-worthy fundamental discovery. Preserve prior files and schedules.
