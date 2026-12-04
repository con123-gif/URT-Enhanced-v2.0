# PS59 — 2026-12-04 — nonlinear mediator threshold-crossing obstruction

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional analytic barrier and scoped numerical experiment; long-time radiation, microscopic realization and arithmetic generation OPEN. Manager independent audit requested. Read current AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md through M65, SCATTERING.md and PS58 (ac80af3bd59b22d7383da0e01ea6e586dd57fdc1). PS58 is the precise source of the model and linear threshold; PS57 treats a different capture budget. Dedicated local AGENTS.md returned 404; historical discussions and unrelated Cathedral CI/state not exhaustively recovered. No changes to old records or schedules.

## Exact nonlinear no-crossing condition

Use the PS58 reciprocal two complex half-line elastic chains with positive onsite w_j and bounded positive springs constant beyond a finite prefix, with mediator q, Omega>0, g>0 and Hamiltonian H equal to the free chain energies plus (|qdot|²+Omega²|q+g conj(a)b/Omega²|²)/2. Here a,b are surface values, masses one. The charges C1=L1-Lq,C2=L2+Lq are conserved, L_j=Im <u_j,udot_j>, Lq=Im conj(q)qdot. Set f1=nu_*, f2=nu_*+Omega using PS58's maximizer of positive gap-load product, c_*=sqrt(D1(f1)D2(f2)), Q_*=c_*/g, |f_j|<w_j. Write u_j=exp(i f_j t)U_j, q_lab=exp(i Omega t)q, v_j=dot U_j, p=dot q. Denote a=U1(0), b=U2(0), r=|q|, d_j=w_j²-f_j²>0. Exact conserved rotating-frame energy K=H-f1 C1-f2 C2:

 K = (sum_j (||v_j||²+<U_j,(Lop_j-f_j²)U_j>)+|p|²)/2
       +g Re(conj(q)conj(a)b)+g²|ab|²/(2 Omega²).

This follows by completing each inertial kinetic square; f2-f1=Omega exactly cancels the mediator quadratic potential. No prescribed forcing. Decompose U_j=A_j s_j+R_j, where s_j is the unique minimizing surface profile normalized to 1, A1=a,A2=b, R_j(0)=0. The boundary variational equation kills the cross term, so <U_j,(Lop_j-f_j²)U_j>=D_j|A_j|²+<R_j,(Lop_j-f_j²)R_j>. The residual form is >=d_j||R_j||².

At r=Q_* the boundary quadratic term is positive semidefinite by AM-GM since g r=sqrt(D1 D2). Therefore K>=0 there, and all the following estimates hold simultaneously:
 |p|, ||v_j|| <= sqrt(2K), ||R_j|| <= sqrt(2K/d_j),
 |ab| <= (Omega/g)sqrt(2K),
 D2 |b|² <= 2K+2 c_* (Omega/g)sqrt(2K).
The last estimate drops the nonnegative D1 |a|² from the boundary quadratic expression, and bounds its negative cross term by -2 c_*|ab|. Thus
 B(K)=||s2|| sqrt((2K+2c_* Omega/g sqrt(2K))/D2)+sqrt(2K/d2)
 bounds ||U2|| at a crossing. Since
 C2=Omega r²+Im(conj(q)p)+f2||U2||²+Im<U2,v2>,
 a necessary condition for reaching r=Q_* is
 C2 <= Omega Q_*²+Q_* sqrt(2K)+|f2| B(K)²+B(K)sqrt(2K).   (PS59)
For K>=0, if the conserved C2 is strictly greater than this explicit cap, and r(0)>Q_*, continuity prohibits reaching or crossing Q_* at ANY finite time of existence, regardless of nonlinear mixing or radiation into arbitrarily many half-line modes. If K<0 crossing is also impossible. Global finite-energy dynamics for this model follow from positive H controlling chain H1/discrete l² and velocities, and controlling mediator radius through the completed square and the bounded chain surface amplitudes; polynomial surface coupling is locally Lipschitz in energy variables. No assertion that mediator stays a fixed distance above Q_* as t→infinity (a uniform neighborhood version can be derived separately).

For a dark circular mediator with Q>Q_* and zero waves, K=0, C2=Omega Q². For sufficiently small localized wave perturbations (with mediator unchanged), K→0 and C2→Omega Q², so the strict cap holds by continuity. This rules out a frequently plausible saturation mechanism: a closed autonomous supercritical mediator cannot simply deplete through its own linear onset threshold when seeded sufficiently weakly. Instability can still saturate, recur or redistribute radiation while remaining above threshold; no claim of attractor or asymptotic confinement. Quartic positivity is crucial at the semidefinite boundary. Coercivity strictly below threshold alone would not establish this exact crossing exclusion.

Additional bound valid at all r: the boundary quadratic plus quartic is >=(sqrt(D1)|a|-sqrt(D2)|b|)²/2 - Omega²(max(r-Q_*,0))²/2 by minimizing the polynomial in |ab|>=0. Hence K+Omega²(max(r-Q_*,0))²/2 bounds the sum of residual and kinetic energies and squared imbalance. This ties radiative/near-field residual energy to excess radius but is not a decay law.

## Executed physical-model checks

Local Python NumPy/SciPy, same PS58 dimensionless parameters and finite spring prefixes, generic first-channel localized displacement only, no prescribed mode frequency. Rotating coordinates are a change of variables, not an external drive. Initial q=Q, p=0 in rotating coordinates. Twelve integrations: three profiles (uniform, power-law, seeded random), for each 5% supercritical Q with seed .001 at N=192 and 256 (refinement), seed .01 at N=192, and 5% subcritical Q with .001. All to t=90. Analytic threshold computed using infinite chain loads, not estimated from runs. For the chosen preparation K0=.5*(w1²-f1²+k1,0)*seed², C2=Omega Q². Initial C2 minus cap for seed .001 is 2.3881369507, 2.3796040689, 2.4147062797 respectively; for .01 it is 2.2604247629, 2.2520045299, 2.2896960456. All positive. Sampled min r/Q_* in supercritical cases is 1.0479517651 to 1.0484532452; initial ratio 1.05, so only modest mediator depletion. Maximum wave norm ranges 1.08902408 to 1.09239000 (nonlinear-scale growth from small seed); subcritical max norm <=.001358149. Remote field energy at final time (sites >=32, excluding crossing bond), seed .001, N=192: .00079008861, .00063530167, .00085323097; seed .01: .00117012294, .00080724835, .00125215997. Subcritical remote energies 2.603324e-6,1.327812e-6,1.797547e-6, not energy matched to above-threshold pump. Nonzero remote energy is not an asymptotic outgoing-flux certificate. Maximum absolute sampled drift over H,C1,C2,K=8.75801e-12. Refinement assertions on entire sampled radius/wave norm/remote energy traces (<2e-5) passed, all other assertions passed. Maximum far-end norm <7.38e-42, so no evident reflected signal in this time window, not a strict finite propagation theorem. No CI replay, interval maximizer, laboratory test or literature novelty claim. Bound is analytic independent of floating point estimates. The finite-box test is only an approximation of the infinite-chain theorem (end load differs); it does not certify its hypotheses numerically for arbitrary material.

Reproduction, executed local /tmp/ps59.py (OPENBLAS_NUM_THREADS=1 python /tmp/ps59.py):
~~~python
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import solve_ivp
w=np.array([2.,3.]);k=np.array([3.,4.]);Om=1.5;g=2.;M=12
rand=np.random.default_rng(541204).uniform(.75,1.25,(2,M))
def bonds(name):
 f=np.ones((2,M))
 if name=='power':f[:]=(1+np.arange(M)/5)**(-.4)
 if name=='random':f[:]=rand
 return k[:,None]*f
def profiles(nu,b):
 z=w*w-np.array([nu,nu+Om])**2; Y=(z+np.sqrt(z*z+4*k*z))/2;r=k/(k+Y)
 ys=np.zeros((2,M+1));ys[:,-1]=Y
 for j in range(M-1,-1,-1):ys[:,j]=z+b[:,j]*ys[:,j+1]/(b[:,j]+ys[:,j+1])
 s=np.ones((2,M+1))
 for j in range(M):s[:,j+1]=s[:,j]*b[:,j]/(b[:,j]+ys[:,j+1])
 sn=np.sqrt(np.sum(s[:,:M]**2,axis=1)+s[:,-1]**2/(1-r*r))
 return ys[:,0],sn
def run(name,rel,seed,N,T=90,tol=1e-9):
 b=bonds(name);opt=minimize_scalar(lambda x:-np.prod(profiles(x,b)[0]),bounds=(-2+1e-10,1.5-1e-10),method='bounded',options={'xatol':1e-13});nu=opt.x;D,sn=profiles(nu,b);cs=np.sqrt(np.prod(D));qs=cs/g;Q=qs*(1+rel);f=np.array([nu,nu+Om]);spr=np.c_[b,np.broadcast_to(k[:,None],(2,N-1-M))]
 u=np.zeros((2,N),complex);u[0,0]=seed;v=np.zeros_like(u);z=np.r_[u.ravel(),v.ravel(),Q+0j,0j]
 def unpack(z):return z[:2*N].reshape(2,N),z[2*N:4*N].reshape(2,N),z[-2],z[-1]
 def rhs(t,z):
  u,v,q,p=unpack(z);a,B=u[:,0];df=np.diff(u);F=-(w*w-f*f)[:,None]*u-2j*f[:,None]*v
  F[:,:-1]+=spr*df;F[:,1:]-=spr*df
  F[0,0]-=g*q.conjugate()*B+g*g/Om**2*abs(B)**2*a;F[1,0]-=g*q*a+g*g/Om**2*abs(a)**2*B
  return np.r_[v.ravel(),F.ravel(),p,-2j*Om*p-g*a.conjugate()*B]
 def obs(z):
  u,v,q,p=unpack(z);vv=v+1j*f[:,None]*u;pp=p+1j*Om*q
  E=.5*(np.sum(abs(vv)**2+w[:,None]**2*abs(u)**2)+np.sum(spr*abs(np.diff(u))**2)+abs(pp)**2+Om**2*abs(q+g*u[0,0].conjugate()*u[1,0]/Om**2)**2)
  L=np.imag(np.sum(u.conjugate()*vv,axis=1));Lq=np.imag(q.conjugate()*pp)
  C=np.array([L[0]-Lq,L[1]+Lq]);K=.5*(np.sum(abs(v)**2+(w*w-f*f)[:,None]*abs(u)**2)+np.sum(spr*abs(np.diff(u))**2)+abs(p)**2)+g*np.real(q.conjugate()*u[0,0].conjugate()*u[1,0])+g*g/(2*Om**2)*abs(u[0,0]*u[1,0])**2
  R=.5*(np.sum(abs(vv[:,32:])**2+w[:,None]**2*abs(u[:,32:])**2)+np.sum(spr[:,32:]*abs(np.diff(u[:,32:]))**2))
  return np.r_[E,C,K,abs(q),np.linalg.norm(u),R,np.linalg.norm(u[:,-8:])]
 K0=.5*(w[0]**2-f[0]**2+b[0,0])*seed**2
 B=sn[1]*np.sqrt((2*K0+2*cs*Om/g*np.sqrt(2*K0))/D[1])+np.sqrt(2*K0/(w[1]**2-f[1]**2))
 cap=Om*qs**2+qs*np.sqrt(2*K0)+abs(f[1])*B**2+B*np.sqrt(2*K0)
 C2=Om*Q**2; margin=C2-cap
 ts=np.linspace(0,T,901);sol=solve_ivp(rhs,(0,T),z,t_eval=ts,rtol=tol,atol=tol*1e-5,max_step=.12,method='DOP853');assert sol.success
 oo=np.array([obs(zz) for zz in sol.y.T]);dr=np.max(abs(oo[:,:4]-oo[0,:4]),axis=0);assert max(dr)<1e-6
 assert abs(oo[0,3]-K0)<1e-13
 if margin>0 and rel>0: assert min(oo[:,4])>qs
 print(name,rel,seed,N,'qs',qs,'margin',margin,'min_q/qs',min(oo[:,4])/qs,'maxwave',max(oo[:,5]),'remote E',oo[-1,6],'tail',max(oo[:,7]),'drift',dr,flush=True)
 return oo
if __name__=='__main__':
 for name in ['base','power','random']:
  a=run(name,.05,.001,192);b=run(name,.05,.001,256,tol=1e-11);assert np.max(abs(a[:,4:7]-b[:,4:7]))<2e-5
  run(name,.05,.01,192);run(name,-.05,.001,192)
~~~

Physical prediction: after independent load and coupling calibration, launch a free mediator above onset with a small localized wave disturbance. Record both conserved charges, total H, and radius through nonlinear growth. If measured K and C2 satisfy PS59's strict inequality, radius cannot pass the calibrated onset; passage would falsify this particular reciprocal Hamiltonian or indicate unaccounted loss/external torque. Compare uniform/modulated/random spring media and subcritical controls. No arithmetic amplitudes, zeta frequencies or prime indexing in model; generic conservation obstruction is not a fundamental physical discovery or decisive falsification of RH-as-physics. Chosen lattice is not native hyperbolic geometry; no natural material identification. Numerical coefficients dimensionless unit-mass model.

RESUME HERE: determine whether persistent emission is compatible with the strict barrier by deriving a sharp bound on cumulative outgoing energy from both conserved charges and the rotating-frame K, then test with sideband-resolved flux rather than remote energy snapshot. No indefinite trapping inference. Request manager audit of boundary quartic cap and continuity argument. P1/G1 remain OPEN; no user notification.
