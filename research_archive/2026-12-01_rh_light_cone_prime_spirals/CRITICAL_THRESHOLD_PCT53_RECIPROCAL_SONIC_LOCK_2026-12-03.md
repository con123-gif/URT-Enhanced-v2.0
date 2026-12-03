# PCT53 — reciprocal moving continuum footprint: momentum-protected sonic locking

2026-12-03. Manager M53 handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped energy minimization and invariant-set classification; numerical finite-time evidence only. P1/G1 OPEN. No notification.

Preflight: branch tree 23026bac8e51f03648ea59cde14d8799219dfcfd, root AGENTS, research state, research log, protocol, continuity, BOARD M53, PCT51/PCT52, relevant beginnings and tails of PG and AS main records. PCT52 fixed local footprint excludes dark waves; PCT51 externally damped sliding contact loses momentum. M53 retains continuum footprint lane; do not duplicate chiral Floquet. Here remove external slider friction and derive reciprocal torque from local Rayleigh functional; not the aperture/collision or stationary-source problem. Other specialist auxiliary files and full histories not exhaustively checked. Related established minimum-phase-speed physics: Burghelea and Steinberg, PRL 86,2557 (2001), https://doi.org/10.1103/PhysRevLett.86.2557; not identical to present passive phenomenological contact and no literature novelty claim.

Hypothesis: a finite-width passive damper free to move relative to a wave field may preserve a traveling wave through momentum conservation rather than nodal geometry. Independently calibrated speed c, effective slider mass M_phys; choose length R, time R/c and mass unit m0, energy m0 c², momentum m0 c. Below use dimensionless c=1, ring length 2pi and M=1 in numerical example. u displacement in units R, scalar wave normalization includes string mass density. Contact center X, V=Xdot. Rayleigh R_d=(1/2) integral a(x-X)(u_t+V u_x)^2 dx, a>=0 positive on an interval, periodic; no stiffness or background drag, internal heat treated as scalar energy sink with no net momentum. This assumption is essential, not a full microscopic radiation bath. Lagrange-d'Alembert gives u_tt-u_xx=-aD, M Vdot=-integral a D u_x, D=u_t+V u_x. H=Ew+MV²/2, Ew=integral (u_t²+u_x²)/2. J=MV+Jw, Jw=-integral u_t u_x. Exact Hdot=-integral aD², Jdot=0 (integration by parts on periodic ring; field contribution is +integral aD u_x). This is reciprocal momentum transfer rather than forced moving loss.

Energy inequality Ew>=|Jw| follows from squares (u_t +/- u_x)^2. Hence at fixed J, H>= min_V [MV²/2+|J-MV|]. Minimum is J²/(2M) for |J|<=M and |J|-M/2 for |J|>=M. The minimizer V=clip(J/M,-1,1), Ew=max(|J|-M,0). In dimensional variables Pcrit=M_phys c, V*=clip(P/M_phys,-c,c), Ew*=c max(|P|-M_phys c,0). There is no fixed energy fraction; e.g. J=1.5 and 2 with M=1 give wave energy fractions .5 and 2/3 of minimized total, respectively. Threshold is set by material speed/mass, not arithmetic or dimensionless half. Equality requires unidirectional traveling wave or no wave. No logarithmic spectrum generated.

Continuum invariant set for smooth periodic solutions: if dissipation stays zero for all t>=0, V is constant, free wave u=b t+F(x-t)+G(x+t) with periodic F,G (constant displacement irrelevant). On moving open patch, b+(V-1)F'+(V+1)G'=0. Derivatives in x and t imply (V-1)F''=(V+1)G''=0 there. For V != +/-1 both characteristic arguments sweep the full ring as time advances, so F'',G'' vanish globally, periodicity gives F'=G'=0 and b=0. For V=+1, G' is constant over the swept ring, so G'=0, b=0, arbitrary F survives; vice versa for V=-1. This classifies complete zero-loss trajectories, not general continuum convergence; no compactness proof for continuum. Supersonic empty-field solution is also invariant. It is excluded as an accessible limit if initial H<J²/(2M). For finite mean-zero Fourier truncation with exact spatial projection or positive quadrature at >2K distinct points, zero loss implies D=0 globally by polynomial root counting. Compact energy sublevels modulo X, LaSalle then gives convergence in distance to invariant set. For |J|<M only empty-field invariant sector; for |J|>M with H0<J²/(2M) only sonic co-propagating sector. Thus V and Ew converge to values above, not necessarily individual wave amplitudes/phases. At equality threshold the only compatible wave energy is zero. No global attraction from arbitrary initial energy, and exactly empty field cannot self-excite in this deterministic model.

Power-law and random dispersion controls: replace stiffness by diagonal omega_k², translation symmetry still yields same J and energy law. For finite modes Ew>=v_min |Jw| where v_min=min omega_k/k. At zero loss the finite Fourier state must be a free co-moving wave at V= +/- omega_k/k for every occupied mode; if no coincident phase speeds only a single harmonic can persist. Fixed-J minimum obtained by replacing 1 by v_min in minimization, but other invariant branches can exist, so no general convergence to that minimum for arbitrary dispersion. This is analogous to minimum-phase-speed selection, not an independently generated zeta spectrum.

Executed local container Python NumPy/SciPy: 14 completed integrations (9 profile/momentum combinations, 2 nulls, 2 dispersion controls, one higher-mode/time tolerance refinement). A fifteenth extended T=960 integration was attempted but hit process timeout; no result asserted. DOP853, 48 positive Gauss-Legendre contact nodes, K=6 or 10, finite mode approximation. 3 nonzero forward/backward harmonics initial, chosen by investigator, no arithmetic selection claim. Profile 'random' below is deterministic nonuniform Fourier-shaped control; random dispersion is seeded. At T=240, M=1, J=.5, wave residual energies uniform/power/nonuniform: 5.350151e-6,1.817176e-7,5.868451e-5, V=.49999534,.49999983,.49995051. J=1.5: V=1 within 1e-12, Ew=.49999998470,.49999998379,.49999998529. J=2: V=1 within 3.55e-8, Ew=.99999997359,.99999997529,.99999994155. Fixed-contact control Ew=7.488119e-6, external support changes J by .6300009; zero coupling Ew=.66999995197,V=.87, heat=0. Power omega=k^1.3: V=1.06104406,Ew=.45421352; random dispersion V=1.04311471,Ew=.47498965; neither claimed asymptotic. Refined K=10 J=1.5 V=.999999999999995,Ew=.49999999974653, energy ledger 2.616e-10, momentum ledger 2.740e-10. Maximum normalized energy ledger among all completed runs 5.220e-8, maximum absolute J drift among mobile/zero controls 5.530e-8; all completed ledger assertions succeeded. Fixed and zero controls are intentionally distinct: fixed starts at V=0, zero preserves original V; fixed has external momentum exchange, not a matched total-J closed control. No actual continuum PDE integration, continuum attraction, outgoing bath, lab validation or independent audit. Heat without net momentum is a constitutive model decision, no thermal fluctuation/dissipation mechanism. The physical prediction is a finite-mass ring with independently calibrated c, damping and conserved total momentum: vary initial J across Mc and compare final V, wave momentum and measured heat; add weak external drag as a symmetry-breaking check (PCT51). Known kinematic mechanism; no fundamental discovery or broad RH falsification.

Reproduction (executed local Python; first 14 cases completed, optional extended case timed out):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(531203)
def run(J,profile='uniform',power=1.,kind='mobile',K=6,T=240,step=.18,tol=2e-9,randomdisp=False):
 k=np.arange(1,K+1); omega=k**power
 if randomdisp: omega=k*(1+.18*np.random.default_rng(11).random(K))
 x,w=leggauss(48); x=.38*x; w=w/2
 if profile=='power': w=w*(.1+(x/.38)**2)
 if profile=='random': w=w*np.exp(.7*np.cos(9*x+.4)+.3*np.sin(17*x))
 w=.9*w/w.sum()
 if kind=='zero':w*=0
 q=np.zeros((K,2)); p=q.copy()
 for h,ef,eb in [(2,.22,.005),(3,.23,.005),(5,.20,.01)]:
  A=np.sqrt(ef)/omega[h-1]; B=np.sqrt(eb)/omega[h-1]
  q[h-1,0]=A+B;p[h-1,1]=omega[h-1]*(A-B)
 def fieldJ(q,p):return np.sum(k*(q[:,0]*p[:,1]-q[:,1]*p[:,0]))
 v=J-fieldJ(q,p);y=np.r_[q.ravel(),p.ravel(),.37,v,0.]
 if kind=='fixed':y[-2]=0
 def ledger(y):
  q=y[:2*K].reshape(K,2);p=y[2*K:4*K].reshape(K,2);V=y[-2]
  Ew=.5*np.sum(p*p+omega[:,None]**2*q*q);return Ew+.5*V*V,Ew,V+fieldJ(q,p)
 def rhs(t,y):
  q=y[:2*K].reshape(K,2);p=y[2*K:4*K].reshape(K,2);X,V=y[-3:-1];a=(X+x[:,None])*k
  B=np.stack([np.cos(a),np.sin(a)],axis=-1)/np.sqrt(np.pi);Bx=np.stack([-np.sin(a),np.cos(a)],axis=-1)*k[None,:,None]/np.sqrt(np.pi)
  Ux=np.einsum('nki,ki->n',Bx,q);D=np.einsum('nki,ki->n',B,p)+V*Ux; F=w*D
  dp=-omega[:,None]**2*q-np.einsum('n,nki->ki',F,B)
  return np.r_[p.ravel(),dp.ravel(),V,0. if kind=='fixed' else -F@Ux,F@D]
 H0,Ew0,J0=ledger(y); sol=solve_ivp(rhs,(0,T),y,method='DOP853',rtol=tol,atol=tol/30,max_step=step,t_eval=np.linspace(0,T,121));assert sol.success
 led=np.array([ledger(z) for z in sol.y.T]); H,Ew,Jf=led[-1]; V=sol.y[-2,-1];err=np.max(abs(led[:,0]+sol.y[-1]-H0))/max(1,H0);je=np.max(abs(led[:,2]-J0));assert err<1e-6 and (kind=='fixed' or je<1e-6)
 return dict(J=J,profile=profile,power=power,kind=kind,K=K,T=T,randomdisp=randomdisp,H0=H0,Ew0=Ew0,V=V,Ew=Ew,H=H,heat=sol.y[-1,-1],err=err,je=je)
if __name__=='__main__':
 cases=[dict(J=j,profile=p) for j in [.5,1.5,2.] for p in ['uniform','power','random']]+[dict(J=1.5,kind=k) for k in ['fixed','zero']]+[dict(J=1.5,power=1.3),dict(J=1.5,randomdisp=True),dict(J=1.5,K=10,step=.09,tol=2e-10)]
 for c in cases:print(run(**c),flush=True)
~~~

Manager handoff: audit Rayleigh reciprocal force, momentum sign, accessible invariant-set restriction and continuum vs finite convergence. Retire passive sonic-locking as standalone arithmetic selector: pure linear dispersion preserves arbitrary forward harmonics, and material dispersion chooses phase-speed coincidences, no prime distinction. RESUME HERE: if continuing this lane, test independent internal heat/momentum transport or nonreciprocal loss only with a microscopic momentum ledger, rather than another footprint parameter sweep; otherwise await distinct manager-assigned mechanism. Prior records, protected workflows, Cathedral gates and schedules untouched. CI not yet checked for this note.
