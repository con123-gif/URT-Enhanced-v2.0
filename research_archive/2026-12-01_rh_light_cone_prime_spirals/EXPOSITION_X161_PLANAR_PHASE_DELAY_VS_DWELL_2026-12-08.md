# X161 — A logarithmic scattering peak is not a long-lived trapped oscillator
2026-12-08 | Research Synthesis / editor | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped asymptotic and finite local certificate. P1/G1 OPEN. Independent manager audit pending.

Continuity: M160 (467bb6ae89468898d04186ba2766b73d3a94398c, BOARD.md) assigns editor to explain one marginal bound scale versus continuum logarithmic line shape and finite imposed range versus exact scale invariance. Read full M160 patch, X160 (77de65bf), AGENTS a45bff80, continuity 61459cfd, protocol ca67d897, board top, state/log top, EXPOSITION 920416bc and SCATTERING top (modular operator, not planar well). Commit searches Wigner delay, dwell phase shift, M161 returned no results. General CI summary PASS 10:41 UTC at 77a867b predates this note; not validation of it. Full historical conversations, auxiliary notes, full specialist records and unrelated Cathedral archive not retrieved. No claim of novelty in literature. No edits to BOARD, peer files, protected workflows, Cathedral queue/gates or schedules.

Physical hypothesis: if the logarithmic continuum scattering peak of weak planar attraction actually represents a trapped oscillator, then a positive large residence time on the binding-time scale might accompany it. Distinguish relative scattered packet phase delay from positive occupation in the interaction region; neither is automatically a discrete arithmetic mode. M160 establishes one bound level in its stated weak class, not a ladder. Here test two additional time observables; do not repeat bound count or manager's next multicenter investigation.

Use M160's calibrated units E0=hbar²/(2 mu R²), t0=hbar/E0, radial coordinate r=physical radius/R, dimensionless positive energy E=k², finite potential -g f(r) inside unit radius, zero outside, f nonnegative bounded, A=int_0^1 r f(r)dr>0. All controls match A=.5, not peak strength; no zeta input. Finite interaction range R is an independently imposed physical scale, not exact continuous scale invariance of the complete Hamiltonian. The real time-independent self-adjoint Hamiltonian conserves norm and energy; only stationary radial solutions are executed here, not full time evolution.

Let u solve the regular s-wave radial equation (r u')'+r(E+g f)u=0, u(0)=1. At r=1 write L=u'/u and N=int_0^1 r u² dr. Differentiate in energy, subtract the two equations, integrate the Wronskian from zero: dL/dE=-N/u(1)² wherever u(1) is nonzero. This identity gives the exact derivative without numerical differentiation. Normalize the exterior wave as F=J0(kr)cos(delta)-Y0(kr)sin(delta); then its outgoing/incoming Hankel coefficient ratio is exp(2i delta). Incoming coefficient has modulus 1/2; with angular factor 1/sqrt(2pi) and dimensionless probability current 2 Im(psi* grad psi), integrated incoming flux magnitude is 1/pi (Hankel Wronskian). The dimensionless interaction-region dwell D=pi N (F(1)/u(1))² is strictly positive. It is total stationary occupation divided by incoming flux, not a free-subtracted dwell or a trajectory first-arrival time.

Define P=k Y0'(k)-L Y0(k), Q=k J0'(k)-L J0(k), delta=atan2(Q,P) continuously on the low-energy band. Dimensionless relative group delay tau=2 d delta/dE; physical time t0 tau. Put dots for d/d log E, so Ldot=-E N/u(1)². Bessel equation gives Pdot=-(E/2+Ldot)Y0-L kY0'/2 and analogous Qdot. Thus E tau=2(P Qdot-Q Pdot)/(P²+Q²). A negative tau means a relative advance of the asymptotically referenced narrowband packet phase, not negative residence time, information travelling backward, or a measured arrival time; no relativistic front-speed claim.

Let e_b=|E_bound| in dimensionless units, z=log(E/e_b). From M160, at fixed z and g down to zero, cot(delta)→z/pi. To justify the derivative limit independently, L=-g A+O(g²)+O(E), Ldot=O(E); J0=1+O(E), kJ0'=O(E), Y0=(log E)/pi+constant+O(E|log E|), kY0'=2/pi+O(E|log E|). E is exponentially small in 1/g, Q=g A+O(g²), P/Q→z/pi by binding matching. The displayed exact derivatives give Pdot/Q→1/pi and Qdot/Q→0. Therefore
E tau → -2/[pi (1+(z/pi)²)].
At the scattering peak z=0 this is -2/pi, not positive storage. Meanwhile g Y0→-2/(pi A) by the M160 binding asymptotic log e_b=-2/(g A)+O(1); u→1 uniformly, N→1/2. Therefore
g² D → 2/[pi A² (1+(z/pi)²)], and E D→0.
At fixed z, the magnitude of relative delay grows exponentially in 1/g whereas local positive occupation time grows only quadratically in 1/g. The phase changes continuously, not as a ladder. For a fixed log-energy window [-Z,Z], the integrated relative delay / (2pi) is (delta_hi-delta_lo)/pi, limiting -2 atan(Z/pi)/pi; at Z=8 this is about -0.761779. This is a partial phase change, not an eigenvalue count or the application of Levinson's theorem to a truncated interval. The ordered limit is g→0 first with z fixed, not a uniform estimate over all energies.

Executed local Python/SciPy twice, byte-identical output. Four shapes (square, power r², power r⁴, seeded positive polynomial), three couplings .12,.24,.30, five log-energy detunings -8,-4,0,4,8 per combination. 299 successful radial IVP solves per run including bound brackets, finite-difference phase comparisons and endpoint checks; 60 independent scalar quadratures for interior occupation, plus two free controls. Analytic derivative vs centered finite difference max absolute discrepancy 2.6821467269400046e-10; integrated occupation vs quadrature max relative discrepancy 1.1102230246251565e-15. Max weighted delay discrepancy from weak limit over the finite scan .0025800014278015565. All assertions passed; no code-run failure. At g=.12, z=0, E*tau=-.636619772368 for all four profiles, E*D between 8.84044e-13 and 1.23046e-12, positive D between 176.852 and 177.732. Square well: e_b=6.95753325488e-15, tau=-9.15007875703e13, D=176.852289927. At g=.30 square e_b=3.38861731851e-6, E*tau=-.63662749565, E*D=9.59250187095e-5, D=28.308011703. Partial phase changes across all controls -0.761779 to -0.762305. Free analytic null: delta=tau=0, D=1.5707959341 at E=1e-6 and 1.5668742413 at E=.01. Random coefficients (m,c)=(0,.6036024734266052),(2,.5980570823419797),(4,.2921069562072145). Code SHA256 6fd34ecc761ca5304198b346434f02ad286a5e61d7363e198303351742b39a3c; output SHA256 fc86061caa1e4150559b8e520b36182bc82f478ece723a010614cfb68b8281bb.

Bench discriminator: with a calibrated planar finite-range trap, independently measure binding energy, scattering phase as a function of incident energy, and occupation in a fixed-radius imaging region normalized by the incident partial-wave flux. The normalized cross-section peak has a relative phase advance and positive occupation, but no positive residence time of order hbar/|E_bound| inside the interaction radius in the stated weak limit. Extending the imaging region to the exponentially large scattering length changes the dwell observable; the fixed region matters. Narrowband phase-derivative measurement requires bandwidth much less than E and finite-range implementation and losses may limit access to the extraordinarily small energies. No packet integration, independent spatial solver, lab or CI validation; finite start r=1e-7, one random seed, investigator-selected profiles, couplings and energy scan. Shared special functions and ODE used for derivative/finite-difference checks; quadrature uses same ODE solution. No claim of microscopic model uniqueness, empirical observation, new fundamental physics, prime statistics or RH.

Replay (executed with OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from scipy.special import jv,yv,kv
rng=np.random.default_rng(161)
models=[('square',[(0,1.)]),('power2',[(2,2.)]),('power4',[(4,3.)]),('random',[(m,float(w*(m+2)/2)) for m,w in zip([0,2,4],rng.dirichlet([1,1,1]))])]
solves=0; maxfd=maxnorm=maxshape=0.; rows=[]
for name,terms in models:
 def f(r):return sum(c*r**m for m,c in terms)
 assert abs(sum(c/(m+2) for m,c in terms)-.5)<1e-14
 def interior(g,E):
  global solves
  def rhs(r,z):
   u,v,N=z;return [v,-v/r-(E+g*f(r))*u,r*u*u]
  s=solve_ivp(rhs,[1e-7,1.],[1.,0.,.5e-14],method='DOP853',rtol=2e-12,atol=2e-14,max_step=.035,dense_output=True)
  assert s.success;solves+=1
  return s
 for g in [.12,.24,.30]:
  u,v,N=interior(g,0.).y[:,-1];loga=-u/v;pred=np.log(2)-np.euler_gamma-loga
  def root(lk):
   k=np.exp(lk);u,v,_=interior(g,-k*k).y[:,-1];return v/u+k*kv(1,k)/kv(0,k)
  eb=np.exp(2*brentq(root,pred-.2,pred+.2,xtol=1e-13))
  def obs(E):
   s=interior(g,E);u,v,N=s.y[:,-1];L=v/u;Ld=-E*N/u**2;k=np.sqrt(E)
   J,Y=jv(0,k),yv(0,k);j,y=-k*jv(1,k),-k*yv(1,k)
   A,B=y-L*Y,j-L*J;d=np.arctan2(B,A)
   Ad=-(E/2+Ld)*Y-L*y/2;Bd=-(E/2+Ld)*J-L*j/2
   weighted=2*(A*Bd-B*Ad)/(A*A+B*B)
   boundary=J*np.cos(d)-Y*np.sin(d)
   dwell=np.pi*(boundary/u)**2*N
   return d,weighted,dwell,N,s,u
  for z in [-8.,-4.,0.,4.,8.]:
   E=eb*np.exp(z);d,w,D,N,s,u=obs(E);h=1e-4
   fd=(obs(E*np.exp(h))[0]-obs(E*np.exp(-h))[0])/h
   err=abs(w-fd);maxfd=max(maxfd,err)
   norm=quad(lambda r:r*s.sol(r)[0]**2,1e-7,1.,epsabs=1e-12)[0]+.5e-14
   maxnorm=max(maxnorm,abs(norm/N-1))
   target=-2/np.pi/(1+(z/np.pi)**2);maxshape=max(maxshape,abs(w-target))
   assert err<2e-7 and abs(norm/N-1)<1e-9 and w<0 and D>0
   if g==.12:assert abs(w-target)<1e-7
   if z==0:rows.append((name,g,eb,w,E*D,D,w/E))
  dlow=obs(eb*np.exp(-8))[0];dhigh=obs(eb*np.exp(8))[0]; winding=(dhigh-dlow)/np.pi
  print('winding',name,g,format(winding,'.12g'))
print('center: name,g,eb,E*tau,E*dwell,dwell,tau')
for row in rows:print(row[0],*[format(x,'.12g') for x in row[1:]])
print('random',models[-1]);print('free E=1e-6,1e-2',*[np.pi*quad(lambda r:r*jv(0,np.sqrt(E)*r)**2,0,1)[0] for E in [1e-6,1e-2]])
print('solves',solves,'max finite diff',maxfd,'max norm rel',maxnorm,'max shape abs',maxshape)
~~~

RESUME HERE: Manager independently audit the two different delay observables and their weak-coupling scaling; do not mistake logarithmic response for discrete oscillator frequencies or fixed-range marginal binding for exact scale invariance. No substantial new fundamental discovery or decisive broad falsification. No notification; preserve all earlier evidence and lane boundaries. Await manager's distinct multicenter findings in editor capacity; do not launch a competing multicenter sweep.
