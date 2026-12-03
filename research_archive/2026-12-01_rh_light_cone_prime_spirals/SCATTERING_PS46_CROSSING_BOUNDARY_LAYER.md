# PS46 — 2026-12-03: autonomous avoided-crossing boundary layer
Status: finite model exact conservation and compact scaled-time averaging derivation; numerical extended-window certificate executed locally; physical identification pending, independent audit requested. P1 OPEN. No RH or new fundamental law.

Continuity: root AGENTS, continuity protocol 61459cfd, current Cathedral state 88bfe9fe, log b8574ef0, protocol ca67d897 (old project untouched), SCATTERING 9a87e999, BOARD through M52, and PS45 at 6e4adfcb43af94821bfbc0ec74eaaa0dc720c756 read. Dedicated AGENTS absent (404). PS45 established exact polarization conservation at zero coupling, first-turn difference and nonuniform gap criterion; this extends its specific RESUME HERE and manager's orientation/action lane, not the standing-wave or moving-string lanes. Full historical transcripts and unrelated auxiliary archives not exhaustively retrieved. Source for the standard infinite-time Landau-Zener law: https://appquantmech.quantumtinkerer.tudelft.nl/adiabatic_landau_zener/ (section 6.3.2, convention with diagonal difference vt and coupling Delta). Not a novelty claim.

## Autonomous boundary layer
Translate PS45's crossing to q=0. Set I=e^(-2), qdot=e v, w=sqrt(2), K=w² Id+V(q), V=b f(q) sigma_z+d h(q) sigma_x, b=.6, d=D sqrt(e). The profiles have f(0)=0, f'(0)=-1, h(0)=1; no zeta inputs. Hamiltonian H=v²/2+(p²+u^T K u)/2; udot=p, pdot=-Ku, vdot=e F, F=-u^T K' u/2. Exactly H conserved and d(v²/2)/dt=e v F. K uniformly positive in the tested neighborhood. Units: time t0, energy E0, inertia E0 t0²; w,d,b in dimensionless inverse time and inverse time squared respectively, q dimensionless, qdot in inverse time. All constants chosen for a controllable toy resonator, not fitted.

At crossing time tc, tau=sqrt(e)(t-tc), Q=q/sqrt(e). For bounded tau and bounded energy, |F| bounded independently of e by uniform positivity and bounded K'. Then dv/dtau=sqrt(e)F, dQ/dtau=v; hence Q=v_c tau+O(sqrt(e)) on any fixed compact tau interval, with uniform constants if |v_c| is bounded. Define exact complex carrier amplitude a=exp(i w t)(w u+i p)/sqrt(2w). Direct differentiation gives i da/dt=V(q)/(2w) [a+exp(2iwt) conjugate(a)]. Thus on a fixed scaled interval
i da/dtau=M(tau)a+exp(2iwt)M(tau)conjugate(a)+O(sqrt(e)) times bounded amplitudes,
M=[[-b v_c tau,D],[D,b v_c tau]]/(2w).
The rapidly oscillatory term has integrated size O(sqrt(e)) on fixed tau intervals: integrate by parts in exp(2iw tau/sqrt(e)); M and a and their first tau derivatives are bounded there by energy and the exact amplitude equation, even though the phase derivative is large. Duhamel and Gronwall give O(sqrt(e)) difference from the unitary two-level equation i da_red/dtau=M a_red with matched initial data, for each fixed compact interval. This is NOT a uniform bound as interval length tends to infinity. Relative carrier action norm is asymptotically conserved on the compact interval. Ordered modal action is J_j=(p_j²+omega_j² u_j²)/(2 omega_j), and differs from carrier amplitude norm in that eigenvector by O(sqrt(e)) there.

Standard infinite-time linear Landau-Zener model predicts upper ordered-action fraction exp(-pi g²/s), g=D/(2w), s=b |v_c|/(2w). In original variables exponent is -pi d² h(0)²/(2w b |f'(0) qdot_c|); dimensionless also in physical units. This is a candidate for the extended autonomous crossing, NOT a theorem of full expanding-window convergence: fixed compact limit first, then linear-model infinite-time limit, may not be interchanged. No fitted coefficient. Exact d=0 invariant polarization predicts upper fraction one after crossing. At finite gap and fixed e the outcome is continuous, not a discrete arithmetic selection.

## Executed experiment
Local Python NumPy/SciPy, 38 autonomous mechanical integrations and matched finite-window linear envelope integrations. Initial q=-a0, final q=+a0, a0=.8 e^(.25); initial v=1, lower mode energy 1, pure displacement. Positive crossing required. Endpoints approach crossing in q but move to infinity in tau in the asymptotic design. e=1/64,1/256,1/1024,1/4096 and D=.35,.8,1.5, baseline/polynomial-in-trig and one seeded randomized smooth material profile (all share local slope and coupling). Measured actual crossing speed used to evaluate the finite-window and infinite-time predictions; this is a conditional observable, not an independently predicted rotor speed. Use actual upper action fraction, not energy fraction or physical displacement label. No external prescribed motion in full system.

At finest e, baseline actual upper fractions .793798462,.294880399,.011381551 for D=.35,.8,1.5; finite-window .793815138,.295132889,.011457719; infinite-time .794344501,.300840425,.014822914. Power control actual .793756882,.294802129,.011404613; random .793885862,.295073981,.011376985. Mean absolute actual vs infinite-time differences at finest e .003315809,.003341563,.003258686 (base,power,random). Finite-window comparison at finest e has max absolute discrepancy .000317656; coarse e can disagree with infinite-time law by ~.12 (finite-window effect). Errors need not decrease monotonically at each step. d=0 control upper fraction 1 exactly in calculation. Tightening tolerance at base e=1/1024 D=.8 changed fraction by 1.873e-11. Max absolute H drift 7.0177461619636e-9, max work-ledger discrepancy 9.239831122442865e-14, all energy/work and event assertions passed. Work integral uses same RHS, not independent measurement. Finite-window solver uses actual measured crossing time and end times. Only one randomized profile; no global power-law axial geometry. Finite two-mode model, not continuum, no radiation, no physical validation.

Falsifiable lab test: tune an isolated mechanical mode doublet's minimum coupling and inertia while calibrating local stiffness slope, launch lower mode through the crossing with measured qdot. Plot upper action fraction against d²/|qdot_c|, distinguish finite endpoint interference from infinite-time limit, and independently measure torque and rotor kinetic energy. Three profiles with same local slope should collapse in narrow crossing limit; different local slopes should rescale the exponent, not select primes. Ordinary crossing dynamics explains the effect in this model.

## Executed reproduction
~~~python
import numpy as np
from scipy.integrate import solve_ivp
b=.6; w=np.sqrt(2.); rng=np.random.default_rng(461203); ph=rng.uniform(0,2*np.pi)
def profile(q,kind):
 s,c=np.sin(q),np.cos(q)
 if kind=='base':return -s,-c,c,-s
 if kind=='power':return -s*(1+.2*s*s),-c*(1+.6*s*s),c*(1+.15*s*s),-s*(1+.15*s*s)+.3*c*c*s
 h=np.cos(3*q+ph);hp=-3*np.sin(3*q+ph)
 return -s+.12*s*s*h,-c+.12*(2*s*c*h+s*s*hp),c*(1+.1*s*s*h),-s*(1+.1*s*s*h)+.1*c*(2*s*c*h+s*s*hp)
def matrices(q,d,kind):
 f,fp,h,hp=profile(q,kind)
 return np.array([[2+b*f,d*h],[d*h,2-b*f]]),np.array([[b*fp,d*hp],[d*hp,-b*fp]])
def run(e,D,kind,tol=2e-10):
 a=.8*e**.25; d=D*np.sqrt(e); I=e**-2
 K,_=matrices(-a,d,kind);lam,V=np.linalg.eigh(K);u=np.sqrt(2/lam[0])*V[:,0];p=np.zeros(2);y0=np.r_[-a,1.,u,p,0.]
 def rhs(t,y):
  q,v=y[:2];u=y[2:4];p=y[4:6];K,Kp=matrices(q,d,kind);F=-u@Kp@u/2
  return np.r_[e*v,e*F,p,-K@u,e*v*F]
 def end(t,y):return y[0]-a
 def center(t,y):return y[0]
 end.terminal=True;end.direction=1;center.direction=1
 sol=solve_ivp(rhs,(0,5*a/e),y0,events=(end,center),rtol=tol,atol=tol*.01,method='DOP853',max_step=.35,dense_output=True)
 assert sol.success and len(sol.t_events[0])==len(sol.t_events[1])==1
 tmid=sol.t_events[1][0];v=sol.y_events[1][0,1];y=sol.y[:,-1];K,_=matrices(y[0],d,kind);l,V=np.linalg.eigh(K);J=((V.T@y[4:6])**2+l*(V.T@y[2:4])**2)/(2*np.sqrt(l));upper=J[1]/sum(J)
 slope=b*abs(profile(0,kind)[1])*v/(2*w);g=D*profile(0,kind)[2]/(2*w)
 tau0=-tmid*np.sqrt(e);tau1=(sol.t[-1]-tmid)*np.sqrt(e)
 def M(tau):return np.array([[-slope*tau,g],[g,slope*tau]])
 _,U=np.linalg.eigh(M(tau0));z0=U[:,0].astype(complex)
 env=solve_ivp(lambda t,z:-1j*M(t)@z,(tau0,tau1),z0,rtol=1e-11,atol=1e-13,method='DOP853',max_step=.15);assert env.success
 _,U=np.linalg.eigh(M(tau1));finite=abs(U[:,1]@env.y[:,-1])**2;asym=np.exp(-np.pi*g*g/slope)
 err=0;ledger=0
 for z in sol.sol(np.linspace(0,sol.t[-1],301)).T:
  K,_=matrices(z[0],d,kind); H=z[1]**2/2+(z[4:6]@z[4:6]+z[2:4]@K@z[2:4])/2;err=max(err,abs(H-1.5));ledger=max(ledger,abs(z[1]**2/2-.5-z[-1]))
 assert err<2e-6 and ledger<2e-7
 print(kind,e,D,'actual,finite,LZ,v,energy,work',upper,finite,asym,v,err,ledger,flush=True)
 return upper,finite,asym,err,ledger
if __name__=='__main__':
 rows=[]
 for kind in ['base','power','random']:
  for e in [1/64,1/256,1/1024,1/4096]:
   for D in [.35,.8,1.5]:rows.append(run(e,D,kind))
 rows.append(run(1/1024,0,'base')); rows.append(run(1/1024,.8,'base',tol=2e-12))
 print('max',len(rows),np.max(np.array(rows)[:,3:],axis=0));print('finest means',[(k,np.mean([abs(r[0]-r[2]) for r in rows[k*12+9:k*12+12]])) for k in range(3)])
~~~

RESUME HERE: manager audit compact averaging vs expanding-window claim (only former derived), dimensions and action projection. Next: either establish uniform crossing matching with adiabatic outer regions or use independently calibrated native cavity doublet, avoiding another prescribed-gap sweep. No substantial arithmetic-specific discovery; no routine notification. No other lane, board, gate, workflow or schedule changed.