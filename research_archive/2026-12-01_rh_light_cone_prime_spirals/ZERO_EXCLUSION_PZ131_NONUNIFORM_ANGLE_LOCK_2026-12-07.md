# P-Z131 — 2026-12-07 — Nonuniform angular locking as a cluster empties

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped obstruction; P1/G1 OPEN. Request independent manager audit. Root AGENTS, leading state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD through M137, ZERO_EXCLUSION 9dcabf1b and exact P-Z130 commit fcbc16a10cec65a54fd1cb188287065e09a04af2 retrieved. Current CI summary 3b53f997 PASS for unrelated 52dddc4, run 47813251063, not for this experiment. Complete historical transcript and auxiliary record search not done; no literature priority claim. This is the separate RH physics lane, not a Cathedral operator. No changes to prior notes, board, physical gates, registry, workflows or schedules.

## Exact obstruction and proof
Continue P-Z130 with two identical frustrated quaternionic clusters (K(theta)>=lambda I>0; symmetric signed triangle; positive traps), bridge g||x_A-x_B||²/2 and optionally scalar B detuning d>=0 fixed. R is a common orthogonal complex structure commuting with every stiffness. Fix a ground vector u and equilibrium angles theta*. The exact conserved quantities are total H and C=sum_X v_X^T R x_X. Initial data x_A=u, x_B=0, v_X=(sqrt(M))_{XA} R u with M=[[lambda+g,-g],[-g,lambda+g+d]], rotor angles theta*, A rotor momenta zero, B rotor momentum J delta e_1. Here delta>0 is an initial angular speed and J>0 fixed inertia, in the same nondimensional units as P-Z130. The unperturbed trajectory has all angles fixed; perturbation only the initially empty B rotor velocity. We show that for g=delta³>0 the relative B angle changes by 1+O(delta²) radians at t=1/delta, although initial perturbation tends to zero and H-sqrt(lambda) C tends to zero. This falsifies uniform-in-weak-bridge locking based on global excess energy, not stability at a fixed positive g.

Proof: all K and their first angle derivatives are uniformly bounded, K>=lambda I, and H is positive uniformly bounded for small delta. Thus ||x_A|| is bounded by a fixed constant. Define E_B=(||v_B||²+x_B^T(K_B+g I)x_B+||p_B||²/J)/2; K_B includes detuning d. Its exact derivative is g v_B·x_A, because internal rotor torque cancels the angle derivative of potential. Hence sqrt(E_B(t))<=sqrt(E_B(0))+c g t, by integrating the inequality (or regularizing sqrt near zero). Initially ||v_B||=O(g) by smoothness of the positive matrix square root and vanishing off-diagonal entry at g=0; E_B(0)=O(delta²+g²). Thus ||p_B||/J<=c(delta+g(1+t))=O(delta) uniformly for 0<=t<=1/delta and g=delta³. Set e_B=E_B-||p_B||²/(2J), the receiver oscillator energy with bridge self-term. Its derivative is g v_B·x_A + x_B^T (dK_B/dt) x_B/2. Therefore (sqrt(e_B))'<=c g+c delta sqrt(e_B), since x_B and v_B are bounded by constants times sqrt(e_B). Gronwall on this time interval gives sqrt(e_B)<=c g(1+t) and e_B=O(g²/delta²)=O(delta^4). Torque ||p'_B||<=c||x_B||²<=c g²(1+t)². Twice integrating yields ||theta_B(t)-theta*-delta t e_1||<=c g²(1+t)^4=O(delta²) at t=1/delta. In particular theta_B1-theta_B2 changes by 1+O(delta²), not a common-angle gauge rotation. The limiting angular displacement is a physical relative rotor coordinate. Existence on finite intervals follows smooth Hamilton equations and uniform velocity/energy bounds. Finally initial H-sqrt(lambda)C=O(g+delta²) by smoothness of sqrt(M), the unchanged nonzero A circular motion at g=0, and additional J delta²/2. This excess is nonnegative by completion of squares. QED. No inference about full beat cycles, parametric growth or fixed-g Lyapunov instability; this is a singular joint limit and the drift occurs before appreciable transfer. It does not show a universal instability of all coupled geometries.

Physical discriminator: calibrate both clusters, prepare A circular mode and initially near-empty B with the known small B velocity; perturb first B rotor speed independently. Use fixed reference scales to nondimensionalize (time tau=t_phys*omega_ref, g=K_bridge/(m omega_ref²), delta=physical rotor speed/omega_ref). Choose g=delta³, measure unwrapped B relative angle after dimensionless time 1/delta, B oscillator energy, H and C. Isolated g=0 and detuned B controls; g=delta stronger bridge is a comparison outside the asymptotic bound. Predict relative angle excursion near 1 rad as perturbation and excess tend to zero, and receiver oscillator energy O(delta^4). Laboratory damping, residual occupancy and bearing friction may dominate the small perturbation; require measurement of those effects and sufficiently long coherence. No arithmetic inputs, no fitted constants, but model, profiles and preparation selected by investigator. No independently generated prime spectrum or critical RH energy threshold.

## Executed local certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pz131.py in container, exit 0. 36 76-dimensional nonlinear Hamiltonian simulations, 401 samples per trajectory, three stiffness profiles, three perturbation sizes, four bridge settings. All assertions passed. Max sampled absolute H/C range 1.6428751692387777e-9; max weak/detuned endpoint angular-vector error versus (1,0,0) 1.181507505809698e-5 rad. All isolated angles exactly follow free rotor to numerical precision. Weak matched relative-angle change (flat/power/random):
delta=.1: .999984648/.999982834/.999982957; .05: .999997697/.999997389/.999997578; .025: .999999497/.999999470/.999999544.
Weak matched B peak oscillator energies:
delta=.1: 2.48509670e-5/2.48285237e-5/2.48413796e-5;
.05: 1.52718959e-6/1.52181713e-6/1.52378879e-6;
.025: 9.48024211e-8/9.45554405e-8/9.48147458e-8.
Weak excess at delta=.025 about .00022656254. Strong matched g=delta relative angle at delta=.025 .141303856/.143147688/.250760794, B peak oscillator energy .232595567/.232289506/.232309174. Strong outcomes are finite-time measurements, not a general theorem. Random seed 130 reuses P-Z130 profiles; one modest randomized profile, no independent laboratory or CI verification, no continuous-time numerical error certification. Analytical bound does not depend on these samples.

Executed replay:
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(130); E=np.eye(16); J=.7
R=np.kron(np.eye(4),np.array([[0,-1,0,0],[1,0,0,0],[0,0,0,1],[0,0,-1,0]]))
U=np.array([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
V=np.array([[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]])
def build(th,k,b,e=.8):
 K=np.diag(np.repeat(b,4)); P=[]
 for i,t in enumerate(th):
  Q=np.cos(t)*U+np.sin(t)*V; Qp=-np.sin(t)*U+np.cos(t)*V
  D=E[:4]-Q@E[4*(i+1):4*(i+2)]; Dp=-Qp@E[4*(i+1):4*(i+2)]
  K+=k[i]*D.T@D; P.append(k[i]*(Dp.T@D+D.T@Dp))
 for i in range(1,4):
  for j in range(i+1,4):
   D=E[4*i:4*i+4]+E[4*j:4*j+4];K+=e*D.T@D
 return K,np.array(P)
def prep(k,b):
 m=b[1:]+k+.8;d0=b[0]+sum(k)
 l=brentq(lambda l:d0-l-sum(k*k/(m-l)),0,min(m)-1e-10)
 w=k/(m-l);assert 2*max(w)<sum(w)
 a=np.arccos((w[2]**2-w[0]**2-w[1]**2)/(2*w[0]*w[1]));th=np.array([0.,a,np.angle(-(w[0]+w[1]*np.exp(1j*a)))])
 K,P=build(th,k,b);ev,Q=np.linalg.eigh(K);assert abs(ev[0]-l)<1e-10
 u=Q[:,0];return l,th,u
maxdrift=0.; maxweakerr=0.
for name,k,b in [('flat',np.ones(3),np.ones(4)),('power',(1+np.arange(3))**(-.2),np.ones(4)),('random',rng.uniform(.85,1.15,3),rng.uniform(.9,1.1,4))]:
 l,th,u=prep(k,b)
 for delta in [.1,.05,.025]:
  for mode,g,d in [('isolated',0.,0.),('weak',delta**3,0.),('detuned',delta**3,.3),('strong',delta,0.)]:
   M=np.array([[l+g,-g],[-g,l+g+d]]);ev,S=np.linalg.eigh(M);om=(S*np.sqrt(ev))@S.T
   z0=np.r_[u,np.zeros(16),om[0,0]*R@u,om[1,0]*R@u,th,th,np.zeros(3),J*delta,0.,0.]
   def rhs(t,z):
    a,bx,v,y,ta,tb,pa,pb=np.split(z,[16,32,48,64,67,70,73]);Ka,Pa=build(ta,k,b);Kb,Pb=build(tb,k,b+d)
    return np.r_[v,y,-Ka@a-g*(a-bx),-Kb@bx-g*(bx-a),pa/J,pb/J,-.5*np.einsum('i,kij,j->k',a,Pa,a),-.5*np.einsum('i,kij,j->k',bx,Pb,bx)]
   ts=np.linspace(0,1/delta,401);sol=solve_ivp(rhs,(0,ts[-1]),z0,t_eval=ts,rtol=1e-10,atol=1e-12,method='DOP853');assert sol.success
   h=[];eb=[]
   for z in sol.y.T:
    a,bx,v,vy,ta,tb,pa,pb=np.split(z,[16,32,48,64,67,70,73]);Ka,_=build(ta,k,b);Kb,_=build(tb,k,b+d)
    h.append(.5*(v@v+vy@vy+a@Ka@a+bx@Kb@bx+g*np.sum((a-bx)**2)+(pa@pa+pb@pb)/J));eb.append(.5*(vy@vy+bx@Kb@bx+g*bx@bx))
   y=sol.y;C=np.sum(y[32:48]*(R@y[:16])+y[48:64]*(R@y[16:32]),axis=0);drift=max(np.ptp(h),np.ptp(C));maxdrift=max(maxdrift,drift);assert drift<1e-7
   angle=y[67:70,-1]-th; err=np.max(np.abs(angle-[1,0,0])); rel=angle[0]-angle[1]; excess=h[0]-np.sqrt(l)*C[0]
   if mode in ['weak','detuned']:
    maxweakerr=max(maxweakerr,err);assert err<.01 and abs(rel-1)<.02
   if mode=='isolated':assert err<1e-10
   print(name,delta,mode,'relative angle',f'{rel:.9g}','err',f'{err:.9g}','Bpeak',f'{max(eb):.9g}','excess',f'{excess:.9g}','drift',f'{drift:.3g}',flush=True)
print('maxdrift',maxdrift,'maxweakerr',maxweakerr,'all assertions passed')
~~~

RESUME HERE: Manager audit the exact joint-limit energy estimate and distinguish it from fixed-bridge Floquet stability. No fundamental discovery, no arithmetic spectrum and no progress on unconditional transfer-tail exponent beyond ZERO_EXCLUSION. Do not notify on this scoped result. Retire local charge-protected geometric lock as a uniform weak-coupling mechanism; next physically meaningful step is to test fixed-bridge transverse Floquet stability in a rotating frame of the exact P-Z130 beat trajectory, before generalizing to a network. Preserve existing schedules.
