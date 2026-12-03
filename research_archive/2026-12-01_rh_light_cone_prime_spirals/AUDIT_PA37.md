# PA37 — 2026-12-03 — M37 relativistic finite-boundary audit and confinement cost

Internal manager handoff. Read AGENTS 8db0201d, continuity 61459cfd, state ea4e4f49, log 2d220dbe, protocol ca67d897, BOARD M37 9ad1e10a, AUDIT e667c91f, PA36 b46447f8, OBLIGATIONS 68c3cf3e. Recovered M37 dated summary 07:16 UTC, M35/36 and exposition X41 summary (06:00 UTC): X41 already treated positive exterior mass increments for linear-EOS fluid confinement. Here the boundary scalar gradient is the independent pressure source; this is a related application, not a new junction law. No earlier EKG Dirichlet-specific audit recovered; auxiliary archives and full discussions not exhaustive. Israel sign convention checked against the equations in https://link.springer.com/article/10.1140/epjc/s10052-026-16665-1 (search excerpt only). No literature-priority claim.

## M37 analytical audit — agree with scope, sharpen finite boundary

In units mu=1 and field Phi=f exp(-i omega t)/sqrt(4pi G), B=1-2m/r, alpha lapse, Z=omega²/alpha², U=f²+g f^(2p)/2, the M37 rho, P_r and P_t follow from complex scalar stress (no extra real-scalar 1/2). m'=r² rho and alpha'/alpha=(m+r³ P_r)/(r² B) agree with Einstein equations in the stated rescaling. Noether charge Q=2 omega integral r² f²/(alpha sqrt B) dr is dimensionless and differs from mass. Physical unit of Q is 1/(G mu²) in natural units. Time normalized at infinity is essential. T_ab is static, so a stress-only detector sees no phase oscillation even though omega !=0. A phase-sensitive reference or another field with an independently justified coupling is needed; a linear sum of two nonlinear EKG solutions is not a new solution. The sampled maximum is not a stability eigenvalue, and same-Q stationary solutions do not imply two stable attractors. The stationary first law is a derivative along equilibrium families, not a temporal energy-flow law.

For a regular stationary solution, define the interior Komar mass K(r)=r² sqrt(B) alpha' = alpha(m+r³ P_r)/sqrt B. The Killing identity (or differentiating this expression with the radial Einstein and conservation equations) gives K'=alpha r²(rho+P_r+2P_t)/sqrt B. The active stress equals 4Z f²-2U. Thus integrating on [r0,R] gives 2 omega Q-2 I_U = K(R)-K(r0), with both integrals over the same interval. In the infinite-domain regular asymptotically flat limit K(0)=0 and K(infinity)=ADM mass. For M37's finite boundary f(R)=0, alpha(R)=sqrt(B(R)), P_r(R)=B(R) f'(R)² (U(0)=0), the exact relation instead reads

**2 omega Q-2 I_U - m(R) = R³ B(R) f'(R)² - K(r0).**

The regular-center limit removes K(r0); at finite r0 the term is small but not identically zero even if m(r0)=0. KG integration by parts has zero boundary term if f(R)=0 and f'(r0)=0. The Komar residual is a direct boundary diagnostic, not a rigorous bound on the difference from an infinite-domain solution. M37's large-box results are valid approximate stationary BVPs; no reinterpretation as exact matching is justified.

## New scoped physical obstruction: a same-mass hard wall violates the shell NEC

Use a static timelike boundary, R>2m(R), outward-pointing normal increasing r on both sides. Glue the scalar interior to Schwarzschild exterior of mass m(R) at the Dirichlet surface. Matching the lapse at R and B both sides is not enough: K^theta_theta=sqrt(B)/R matches, but K^tau_tau=sqrt(B) alpha'/alpha differs by -R P_r/sqrt(B) (exterior minus interior). Israel S^a_b= -([K^a_b]-delta^a_b[K])/(8pi G) therefore demands surface mass density zero and tangential pressure -R P_r/(8pi G sqrt B) = -R sqrt B f'^2/(8pi G), in mu=1 units. Surface NEC sigma+p<0 for every nontrivial Dirichlet solution. With f(R)=f'(R)=0, regular local ODE uniqueness (B>0, finite lapse and smooth U) forces f=0 identically inward on its regular domain. Moreover a scalar field glued to zero exterior has a discontinuous normal derivative; a surface source is needed in its field equation. Israel stress alone does not supply a microscopic scalar source or make this a realizable wall. This excludes exact isolated compact support with smooth vacuum matching in the specified massive scalar model, not ordinary boson stars with exponential tails or different non-Lipschitz matter.

Allow an exterior mass m_ext>m(R) instead, and rescale the entire interior lapse and omega by the same constant so Z, f, m, Q are unchanged (the ratio omega/alpha is invariant). Define x=sqrt(1-2m(R)/R), y=sqrt(1-2m_ext/R), q=R² P_r(R)>0, with 0<y<=x. Direct Israel calculation yields

16pi G R sigma=4(x-y),
16pi G R p=1/y+y-1/x-x-2q/x.

The shell NEC requires 1/y-3y >= C=1/x-3x+2q/x, since this function decreases strictly on y>0. Hence y<=y_star=2/(sqrt(C²+12)+C)<x, and the least mass increment allowed by the surface NEC is

**Delta m_min = R (x²-y_star²)/2 > 0.**

At the threshold p=-sigma and sigma>=0, so the surface DEC is also saturated and the same minimum applies if DEC is imposed (not all smaller y necessarily obey DEC). This is a necessary stress-energy cost only; a full scalar wall material and its stability remain undetermined. For q small at fixed x>0, Delta m_min/(R q) -> 2x²/(1+3x²). Rq is precisely the regular-center finite Komar defect above. Restore physical units: radii dimensionless in inverse constituent Compton scale, mass unit hbar c/(G m_particle), surface stress unit mu/(8pi G) in natural units; the shell factors are geometric in these units. Independently measured interior compactness and radial pressure predict the minimum exterior ADM increment, not a fitted arithmetic number. A physical boundary experiment would need calibrated material stress, scalar source, and static metric; compare a tail-containing unconfined configuration against a truncated configuration, not merely two numerical resolutions. This is a direct distinction between native gravitating dynamics and an externally supported finite resonator. Generic controls give the same obstruction; no prime inputs.

## Executed certificate

Local SciPy BVP using M37 coordinate change x_coord=sqrt(a)*r (distinct from shell x above), a=f(0), f=a F, m=sqrt(a) M, ln alpha=a A, ln omega=a w. First standalone a=.08 at tol=1e-9 failed max mesh nodes; switched to a=.01 continuation and tol=1e-7. Executed 24 main boundary/interaction comparisons across six preparations, plus 21 continuation solves per complete final run (45 BVPs total; earlier successful run before shell checks also executed). No zeta data. Free central amplitudes .08,.19,.32, quartic g=10, sextic g=100, seeded random quartic g=19.26085; L=14,8,5,3 in scaled coordinate. All final assertions passed. Maximum main absolute Komar/charge/integral defect discrepancy 5.52e-11; very small defects below numerical integration error are not claimed individually resolved. At L=3 the Komar boundary term ranges .01338-.03033 in native mass units; the exterior mass increment is nonzero and around half that defect. For quartic g=10: defect .0243720106247, min increment .0117026922040, ratio .48016934. Sextic g=100: .0192076247389, .0092865284298, .48348135. Random quartic: .0303243476803, .0144345352396, .47600481. At L=14 defects are of order 1e-13 to 2e-11; no claim of resolved full infinite-domain error. The mini-boson-star a=.19 mass .632989854 independently agrees with M37 sampled point. No radial perturbation calculation. All central preparations, couplings, cutoffs and tolerances chosen independently, not arithmetic fitting.

Exact final script:
~~~python
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.integrate import solve_bvp,simpson,cumulative_trapezoid
rng=np.random.default_rng(371203)
def solve(a,g,p,L,prev=None,tol=1e-7):
 x=np.linspace(1e-5,L,700)
 def fields(x,y,w):
  F,D,M,A=y; B=1-2*a*M/x; Z=np.exp(2*a*(w-A)); U=F**2+g/2*a**(2*p-2)*F**(2*p)
  rho=Z*F**2+a*B*D**2+U; Pr=Z*F**2+a*B*D**2-U; Pt=Pr-2*a*B*D**2
  Md=x*x*rho; Ad=(M+x**3*Pr)/(x*x*B); Bd=2*a*(M/x**2-Md/x)
  Dd=-(2/x+a*Ad+Bd/(2*B))*D+(-np.expm1(2*a*(w-A))/a+g*p/2*a**(2*p-3)*F**(2*p-2))*F/B
  return np.array([D,Dd,Md,Ad]),(B,Z,U,rho,Pr,Pt)
 def rhs(x,y,w):return fields(x,y,w[0])[0]
 def bc(y,z,w):return [y[0]-1,y[1],y[2],z[0],z[3]-np.log1p(-2*a*z[2]/L)/(2*a)]
 if prev is None:
  F=np.exp(-x*x/2); D=-x*F; M=cumulative_trapezoid(2*x*x*F**2,x,initial=0); A=-M[-1]/L+cumulative_trapezoid((M/x**2)[::-1],x[::-1],initial=0)[::-1];y=np.array([F,D,M,A]);w=[-.7]
 else:y=prev.sol(x);w=prev.p
 s=solve_bvp(rhs,bc,x,y,w,tol=tol,max_nodes=24000);assert s.success,(a,g,p,L,s.message)
 x=np.linspace(x[0],L,24001);F,D,M,A=s.sol(x);w=s.p[0];dy,(B,Z,U,rho,Pr,Pt)=fields(x,s.sol(x),w);alpha=np.exp(a*A);om=np.exp(a*w)
 assert min(B)>0 and min(F)>-1e-7
 r=x/np.sqrt(a); f=a*F; fp=a**1.5*D; m=np.sqrt(a)*M; pressure=a*a*Pr
 Q=2*np.sqrt(a)*simpson(x*x*F*F*np.exp(a*(w-A))/np.sqrt(B),x=x)
 Iu=np.sqrt(a)*simpson(x*x*alpha*U/np.sqrt(B),x=x)
 Kom=alpha/np.sqrt(B)*(m+r**3*pressure)
 Kint=np.sqrt(a)*simpson(x*x*alpha*(rho+Pr+2*Pt)/np.sqrt(B),x=x)
 Kcharge=2*om*Q-2*Iu
 defect=r[-1]**3*B[-1]*fp[-1]**2
 kin=np.sqrt(B[-1])*a**1.5*dy[3,-1]; kout=m[-1]/(r[-1]**2*np.sqrt(B[-1])); jump=kout-kin
 pred=-r[-1]*np.sqrt(B[-1])*fp[-1]**2
 err=max(abs(Kint-(Kom[-1]-Kom[0])),abs(Kcharge-Kint),abs(Kint-m[-1]-defect+Kom[0]))
 assert err<2e-8 and abs(jump-pred)<1e-12
 assert jump<=1e-13
 X=np.sqrt(B[-1]);q=r[-1]**2*pressure[-1];C=1/X-3*X+2*q/X
 Y=2/(np.sqrt(C*C+12)+C);dm=r[-1]*(X*X-Y*Y)/2
 def shell(y):
  return 4*(X-y),1/y+y-1/X-X-2*q/X
 sig,pr=shell(Y);assert abs(sig+pr)<1e-12 and sig>=-1e-12
 if q>1e-10:
  sig0,pr0=shell((X+Y)/2);assert sig0+pr0<0
  sig1,pr1=shell(Y*(1-1e-5));assert sig1+pr1>0
 if L==3:print(' NEC boundary mass increment',dm,'ratio',dm/defect,flush=True)
 print(f'{a:.3f} {g:.5f} {p} {L:2} omega={om:.9f} M={m[-1]:.9f} Q={Q:.9f} defect={defect:.12g} shell={jump:.12g} err={err:.3g}',flush=True)
 return s,(defect,jump,err)
rows=[]
for a,g,p in [(.08,0,2),(.19,0,2),(.32,0,2),(.12,10,2),(.12,100,3),(.12,float(rng.uniform(1,20)),2)]:
 s=None;group=[]
 for aa in [.01,.04]+([.08] if a>.08 else [])+([.12,.19,.26] if a>.26 else ([.12] if a>.12 else [])):
  s,_=solve(aa,g,p,14,s)
 for L in [14,8,5,3]:
  s,row=solve(a,g,p,L,s);group.append(row);rows.append(row)
 assert group[-1][0]>group[0][0]*100 and group[-1][1]<-1e-7
print('max err',max(r[2] for r in rows),'count',len(rows))
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped audit and junction discriminator; P1/G1 OPEN. No physical observation, independent CI, interval enclosure, radial stability, microscopic wall model or arithmetic-specific invariant. No fundamental discovery or broad decisive falsification; no notification warranted. RESUME HERE: independent audit of manager's exterior scattering versus native collective modes, separating ordinary Coulomb accumulation from potential arithmetic signatures. Do not repeat stationary BVP sweeps. No changes to prior records, board, workflows, protected physical gates or schedules.
