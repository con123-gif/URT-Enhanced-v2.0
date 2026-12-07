# P-Z130 — 2026-12-07 — Exact charge transport through coupled frustrated circular modes

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Hamiltonian, P1/G1 OPEN. Manager audit requested. Root AGENTS, continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897 (relevant leading excerpts), BOARD 8939bc66 (through M137), ZERO_EXCLUSION 9dcabf1b (transform and tail), and exact P-Z129 commit ba239462348235d70d5ef0ffea4534fa387f498e read. Prior P-Z129 established isolated frustration stability at fixed nonzero charge; the present result tests the proposed extension to charge exchange. No complete historical or literature retrieval; no priority claim. No changes to previous research, gates, schedules, shared board or workflows.

## Exact result
Use two copies A,B of the P-Z129 four-node unit-mass frustrated quaternionic oscillator with autonomous angle rotors, positive traps, and negative-map triangular bridge springs. Identical profiles and equilibrium angles theta_* in the strict triangle regime. Let K(theta_*)u=lambda u, ||u||=1, lambda>0 the minimum over all angles. R is block diagonal right multiplication by i; R^2=-I, R^T=-R, [R,K(theta)]=0. Each rotor inertia J>0. Allow a scalar trap shift d>=0 on all B coordinates; add corresponding-node reciprocal springs with energy g||x_A-x_B||²/2, g>=0. No applied drive. Dimensionless as P-Z129; g,d have squared-frequency units after division by reference mass. All coupling squares nonnegative. H is sum of both local Hamiltonians and bridge energy; total C=C_A+C_B with C_X=v_X^T R x_X is conserved, but local C'_A=g x_B^T R x_A, C'_B=-C'_A. This follows directly from antisymmetry and commutation, not time averaging.

At fixed equilibrium angles, x_X in span(u,Ru) is exactly invariant even with bridge: u^T K'_i u=0 by global minimum of K; (Ru)^T K'_i Ru=0 and u^T K'_i Ru=0 since K'_i commutes with R and K'_i R is antisymmetric. Thus the torque is identically zero for every linear combination, including zero displacement. With p_A=p_B=0, the full nonlinear reciprocal dynamics reduce exactly to two complex coordinates z_X (x_X=Re(z_X)u+Im(z_X)Ru), z''=-M z, M=[[lambda+g,-g],[-g,lambda+g+d]]. H and C are genuine mechanical invariants; no arithmetic spectrum has been encoded.

Let M=S diag(w_1²,w_2²) S^T, w_1<=w_2 positive. Prepare z(0)=(1,0), z'(0)=i sqrt(M)(1,0), so B has zero initial displacement and charge but generally nonzero velocity. This is a selected positive-frequency preparation, not spontaneous locking. z(t)=S diag(exp(i w_j t)) S^T (1,0). Write c²=S[0,0]², s²=S[0,1]². Total C=c² w_1+s² w_2. Orthogonality yields
C_B(t)=c²s²(w_1+w_2)(1-cos((w_2-w_1)t)).
The bridge current is exactly Im(conj(z_B) z'_B)' = g Im(conj(z_B)z_A), consistent with the real-space formula. At g>0,d=0, c²=s²=1/2 and C_B/C=sin²((sqrt(lambda+2g)-sqrt(lambda))t/2). Complete transfer of local charge at t_b=pi/(sqrt(lambda+2g)-sqrt(lambda)) occurs without any angle motion. Charge, not total local mechanical energy, is transferred completely; A can still have nonzero velocity when its displacement vanishes. At g=0 local charges are individually conserved. With detuning, peak charge fraction is 2c²s²(w_1+w_2)/(c² w_1+s² w_2); no assumption that arbitrary local signed charge is a probability. In the weak-bridge limit d=r g with fixed r>=0, 4c²s²=4/(4+r²), hence peak fraction tends to 4/(4+r²). At equal traps t_b~pi sqrt(lambda)/g, not a universal recurrence.

There is also a uniform-global-energy obstruction to inferring local charge protection: K_total(theta_A,theta_B)>=lambda I for identical traps, with equality at symmetric ground states, so H-sqrt(lambda) C>=0. On the matched prepared trajectory the excess equals (1/2) w_2(w_2-w_1), tending to zero as g->0 while the entire local charge still transfers at t_b. Thus there is no positive lower bound on initially occupied cluster charge uniform over arbitrarily weak bridges and arbitrarily long times based solely on a small global conserved excess. Does not contradict isolated-cluster stability or prove that geometry unlocks in the coupled system: angles are fixed on these exact orbits, and no perturbative long-time instability is asserted. The construction falsifies the specific extension of separate charge conservation to weakly coupled clusters, not a broad physical RH hypothesis. It is a conventional normal-mode beating mechanism and does not independently create prime-logarithmic modes.

Physical discriminator: independently calibrate matched frustrated clusters, attach weak corresponding-node springs, initialize measured circular modes using the stated sqrt(M) velocity (including the B velocity), measure signed local rotational charge and bridge current, rotor angles and total H,C. Isolated control g=0; detuned control shift all B traps. Peak charge fraction and beat time predicted before trajectory measurement. Matched arbitrary stiffness profiles preserve transfer; random independent mismatch beyond scalar detuning not covered. Laboratory damping, calibration, finite precision and symmetry-breaking could spoil invariant plane. No fitted constants, zeta amplitudes or RH premise; geometry and numerical parameters investigator-selected.

## Executed local certificate
Container NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pz130.py, exit 0. 15 full 76-dimensional Hamiltonian integrations (three profiles times five cases), 1201 samples per interval, compared independently to complex two-mode solution. All assertions passed. Max state discrepancy 1.50194104e-9; total charge range 2.57891464e-9; energy range 3.22825100e-9; angle drift 5.28466160e-14 rad; sampled trapezoid-integrated current ledger discrepancy 7.47502966e-7 (not rigorous quadrature error bound). Matched g=.15 peak fraction 0.9999999999 across all profiles; g=.04 0.9999999995; isolated 0. Detuning d=.15 at g=.15 gives .8171375949,.8171840092,.8173684940; d=.6 gives .2161905932,.2162322151,.2163975476. Matched beat time at g=.15 27.417282,27.379444,27.230537; g=.04 99.554314,99.408024,98.832212. Matched excess at g=.15 .0782823958,.0782914747,.0783275712; g=.04 .0202489543,.0202496875,.0202526055. Random seed 130, selected moderate profiles, no independent CI or laboratory validation. The full transfer formula is analytical; finite trajectories are checks. Arithmetic tail estimate remains unpaid.

Executed code:
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp,cumulative_trapezoid
rng=np.random.default_rng(130)
I=np.eye(4); E=np.eye(16)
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
 u=Q[:,0];assert np.max(abs(np.einsum('i,kij,j->k',u,P,u)))<1e-10
 return l,th,u
maxima=np.zeros(5)
for name,k,b in [('flat',np.ones(3),np.ones(4)),('power',(1+np.arange(3))**(-.2),np.ones(4)),('random',rng.uniform(.85,1.15,3),rng.uniform(.9,1.1,4))]:
 l,th,u=prep(k,b)
 for g,d in [(0.,0.),(.15,0.),(.15,.15),(.15,.6),(.04,0.)]:
  M=np.array([[l+g,-g],[-g,l+g+d]])
  ev,S=np.linalg.eigh(M);w=np.sqrt(ev);om=(S*w)@S.T
  tmax=np.pi/(w[1]-w[0]) if g else 25.
  ts=np.linspace(0,tmax,1201)
  z0=np.r_[u,np.zeros(16),om[0,0]*R@u,om[1,0]*R@u,th,th,np.zeros(6)]
  def rhs(t,z):
   a,bx,v,y,ta,tb,pa,pb=np.split(z,[16,32,48,64,67,70,73]);Ka,Pa=build(ta,k,b);Kb,Pb=build(tb,k,b+d)
   return np.r_[v,y,-Ka@a-g*(a-bx),-Kb@bx-g*(bx-a),pa/.7,pb/.7,-.5*np.einsum('i,kij,j->k',a,Pa,a),-.5*np.einsum('i,kij,j->k',bx,Pb,bx)]
  # Exact complex positive-frequency reduced solution, real map 1->u,i->Ru.
  coeff=S[:,0,None]*0 # unused, construct independently below
  zz=S@(S[0,:,None]*np.exp(1j*w[:,None]*ts));dz=S@(1j*w[:,None]*S[0,:,None]*np.exp(1j*w[:,None]*ts))
  ref=np.vstack([zz[0].real*u[:,None]+zz[0].imag*(R@u)[:,None],zz[1].real*u[:,None]+zz[1].imag*(R@u)[:,None],dz[0].real*u[:,None]+dz[0].imag*(R@u)[:,None],dz[1].real*u[:,None]+dz[1].imag*(R@u)[:,None]])
  sol=solve_ivp(rhs,(0,tmax),z0,t_eval=ts,rtol=2e-10,atol=2e-12,method='DOP853');assert sol.success
  y=sol.y;A,B,VA,VB=y[:16],y[16:32],y[32:48],y[48:64]
  ca=np.sum(VA*(R@A),axis=0);cb=np.sum(VB*(R@B),axis=0);ct=ca+cb
  j=g*np.sum(A*(R@B),axis=0) # derivative C_B
  led=max(abs(cb-cb[0]-cumulative_trapezoid(j,ts,initial=0)))
  h=[]
  for z in y.T:
   a,bx,v,vy,ta,tb,pa,pb=np.split(z,[16,32,48,64,67,70,73]);Ka,_=build(ta,k,b);Kb,_=build(tb,k,b+d)
   h.append(.5*(v@v+vy@vy+a@Ka@a+bx@Kb@bx+g*np.sum((a-bx)**2)+(pa@pa+pb@pb)/.7))
  pred=2*S[0,0]**2*S[0,1]**2*sum(w)/om[0,0] if g else 0.
  errs=np.array([max(abs(y[:64]-ref).ravel()),np.ptp(ct),np.ptp(h),max(abs(y[64:70]-np.r_[th,th][:,None]).ravel()),led]);maxima=np.maximum(maxima,errs)
  assert max(errs[:4])<1e-7 and led<1e-5 and abs(cb[-1]/ct[0]-pred)<1e-7
  print(name,g,d,'t',round(tmax,6),'transfer',round(cb[-1]/ct[0],10),'pred',round(pred,10),'excess',round(h[0]-w[0]*ct[0],10),'errors',errs,flush=True)
print('max',maxima,'all assertions passed')
~~~

RESUME HERE: Manager independently audit scope and charge-transfer algebra. Next test stability transverse to the exact plane at recurrent zero-amplitude events, with independently perturbed rotor initial data, matched isolated and detuned controls. Do not confuse charge transfer with energy transfer or claim it implies arithmetic. This is a scoped conventional mechanical calculation, no user notification recommended absent substantial discovery. Previous schedules preserved.
