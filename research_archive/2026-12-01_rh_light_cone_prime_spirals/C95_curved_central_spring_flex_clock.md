# C95 — curved central-spring relaxation can support a logarithmic event clock; symmetry-breaking restores quartic stiffness
2026-12-05, Exact Certification lane. C94 affine obstruction remains valid. M89 manager board assigns lower-order perturbations to M87 guided finite-inertia realization; C93, C94 and latest board tail read. AGENTS.md, relevant state/log/protocol/continuity excerpts and latest CI summary read (PASS run 47516197049, predates this note). User's RH-as-physics discovery directive takes precedence; this is not a native Cathedral operator. No change to prior files, schedules, gates, or protected workflows. Prior literature and complete history not exhaustively searched. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact static expansion and conservation; finite numerical support only for dynamic reduced limit. P1/G1 OPEN.

## Physical hypothesis
Can ordinary unstretched positive Hookean central springs, rather than prescribed nonlinear spring/port kinematics, generate the soft sextic energy and quadratic radiation coordinate needed by M87? C94 rules out straight floppy paths, not a curved relaxation in an independently moving internal coordinate. Construct a minimal two-coordinate guided system and perturb its reflection symmetry. No primes, zeta, target phase, logarithmic spacing or golden ratios in the equations. The guides are deliberately designed linear transmissions; this is not autonomous geometry formation.

## Physical model and exact static expansion
With reference length L0=1 (length unit), define two planar central bond vectors R_+=(1+x,q+a x), R_-=(L+x,q-a x), rest lengths 1,L>0, a dimensionless. q and x are two independent generalized displacements, each with positive effective inertia m,M, realized ideally by linear massless transmissions to sliders and positive independent inertias; no nonlinear kinematic constraint x=x(q). Spring energy U=k(e_+²+e_-²)/2 with e_i=|R_i|-L_i, k>0. Outgoing nondispersive wave port attached directly to x with impedance Z>0. Exact equations m qddot=-U_q, M xddot=-U_x-Z xdot. E=m qdot²/2+M xdot²/2+U, E'=-Z xdot². Full ideal outgoing field plus mechanical energy conserved; support forces may exchange momentum with the apparatus, so no free-network momentum claim. Dimensional version replaces 1 by L0 and q²/2 below by q²/(2L0); k units mass/time² and Z mass/time.

At q=x=0, U_xx=2k>0, so a unique analytic local static relaxation x_*(q) exists by IFT. For L=1, q→-q swaps the springs and leaves x fixed; x_*(q) is even. Taylor expansion of norm gives x_*=-q²/2+O(q⁴); e_±=∓a q³/2+O(q⁴). Hence U(q,x_*)=k a² q⁶/4+O(q⁸) (evenness removes odd term). This is a curved-mode counterexample to extending the C94 affine theorem to all guided central-spring networks. For a=0,L=1 there is instead an exact zero-energy mechanism x=sqrt(1-q²)-1; cubic obstruction is due to the opposite transverse shear of the bonds, not a non-Hookean spring law. For L≠1, e_i=x+q²/(2L_i)+O(q³) along the relaxed branch, so x_*=-q²(1/2+1/(2L))/2+O(q³). Exact leading energy U(q,x_*)=C4 q⁴+O(q⁵), C4=k(1/2-1/(2L))²/4>0. Reflection symmetry enforces equal lengths and hence cancels this quartic coefficient; it is not a generic disordered geometry. Arbitrarily small nonzero length asymmetry changes the asymptotic order (finite-amplitude crossovers depend on geometry). Static result exact, no claim of fully free-network construction.

## Dynamical prediction and test
On the matched slow branch x=-q²/2+O(q⁴), xdot≈-q qdot. For release q=A, the sextic scale q=A Q,t=A^-2 τ gives qdot=O(A³), xdot=O(A⁴), xddot=O(A⁶). The effective static force is 3 k a² q⁵/2; eliminating the fast coordinate to leading order by its damped force balance gives reciprocal radiation generalized force Z q² qdot. In particular U_x≈-Z xdot and U_q= dU(q,x_*(q))/dq + U_qx(x-x_*)+...; U_qx/U_xx≈q, x-x_*≈-Z xdot/(2k), so the leading additional U_q is Z q² qdot. Inertial term M xddot is higher order in this balance after fast transients. Candidate reduced equation m Q''+Z Q² Q'+(3ka²/2)Q⁵=0, with initial Q=1,Q'=0. This is a formal slow reduction, not a uniform singular-perturbation theorem for all preparations or infinitely many turns. The reduced equation itself has exactly scale-invariant half-turn ratios r and scaled durations b wherever a finite negative turning point exists; for 0<r<1 the reduced repeated event clock is logarithmic in physical time. Full dynamic simulation tests the first turn with internal coordinate initially at its static minimum, both velocities zero, not an imposed curved motion. The measured ratios depend continuously on materials, not universal arithmetic. Detuning predicts ordinary quartic half-time ∝1/A, ratio tending to 1 and eventual square-root event phase in the corresponding reduced weak-radiation dynamics. Not proved for full infinite-time trajectory. Generic power-law control is the length-detuned quartic model, plus zero-port control and three independently randomized material profiles.

## Executed local numerical receipt
OPENBLAS_NUM_THREADS=1 python /tmp/c95.py exit 0. NumPy/SciPy LSODA full four-dimensional mechanics plus outgoing work accumulator; reduced DOP853 separately. 45 full integrations (20 matched amplitude sweeps, 5 refined, 5 zero-port, 15 detuned), five reduced integrations. Matched predicted half amplitude ratios 0.83921670–0.95750186; scaled half-times 3.17573302–6.42776368. At A=.02 maximum relative error across ratio, scaled time and initial energy coefficient 1.01856545e-4. Detuned at A=.0025 ratios 0.98801825–0.99125999; initial E/A^4 agrees with exact C4 within 2.264% (rounded upper bound), while scaled half-times are finite, 17.53365–27.27116. Zero-port ratios at A=.08 differ from 1 by at most 7.60e-7 (small residual internal kinetic energy, not damping). Max normalized total energy ledger discrepancy 9.117649069079192e-8, max relative numerical refinement discrepancy 1.9546107177248473e-8. All final assertions passed. Initial detuned test at A=.02 failed asymptotic accuracy criterion (first profile ratio .91296839, coefficient .00583878 vs .00694444), so detuned amplitudes were reduced, not tolerance relaxed; retained as finite-amplitude crossover evidence. No independent PDE flux check, interval certification, CI replay, arbitrary internal-state stability proof or lab validation. Solver, geometries, parameters, preparation and tolerances investigator-selected. Reduced log phase is not a measured stationary physical spectral line. No prime-statistics test is warranted until an independently predicted arithmetic readout exists.

Replay exact final script (including intermediate prints):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(951205)
profiles=[(1.,1.,1.,1.,.4),(.8,1.6,1.3,.7,.5)]
profiles += [tuple(rng.uniform([.7,.7,.7,.7,.15],[1.4,1.7,1.4,1.4,.55])) for _ in range(3)] # m,M,k,a,Z
energy=[]; refine=[]; n=0
# L1=1, L2=L; generalized displacements q,x, two affine bond vectors.
def calc(p,A,L=1.,rtol=2e-9,port=True):
 global n
 m,M,k,a,Z=p;Z=Z if port else 0.
 def forces(q,x):
  ls=np.array([1.,L]);sg=np.array([1.,-1.]);y=q+sg*a*x;u=ls+x;r=np.hypot(u,y)
  e=(2*ls*x+x*x+y*y)/(r+ls)
  return k*np.dot(e,e)/2,k*np.dot(e,y/r),k*np.dot(e,(u+sg*a*y)/r)
 x0=brentq(lambda x:forces(A,x)[2],-2*A*A,0,xtol=1e-15)
 E0=forces(A,x0)[0]; power=2 if L==1 else 1; T=A**(-power)
 def f(t,s):
  Q,X,V,W,B=s;q=A*Q;x=A*A*X;_,F,G=forces(q,x);v=A/T*V;w=A*A/T*W
  return [V,W,-T*T*F/(m*A),-T*T*(G+Z*w)/(M*A*A),T*Z*w*w/E0]
 def event(t,s):return s[2]
 event.terminal=True;event.direction=1
 sol=solve_ivp(f,(0,400),[1,x0/A**2,0,0,0],method='LSODA',rtol=rtol,atol=rtol*.025,events=event)
 n+=1;assert sol.success and len(sol.t_events[0])==1 and sol.y[0,-1]<0
 Q,X,V,W,B=sol.y
 E=np.array([forces(A*q,A*A*x)[0] for q,x in zip(Q,X)]) + m*(A/T*V)**2/2+M*(A*A/T*W)**2/2
 energy.append(np.max(abs(E/E0+B-1)))
 return np.array([-Q[-1],sol.t[-1],E0/A**(2*power+2)])
def reduced(p):
 m,M,k,a,Z=p
 def f(t,y):q,v=y;return v,-(1.5*k*a*a*q**5+Z*q*q*v)/m
 def ev(t,y):return y[1]
 ev.direction=1;ev.terminal=True
 s=solve_ivp(f,(0,400),[1.,0.],events=ev,rtol=1e-12,atol=1e-14,method='DOP853');assert len(s.t_events[0])==1 and s.y[0,-1]<0
 return np.array([-s.y[0,-1],s.t[-1],k*a*a/4])
for p in profiles:
 pred=reduced(p);Avals=[.16,.08,.04,.02];rs=np.array([calc(p,A) for A in Avals]);err=abs(rs/pred-1)
 rr=calc(p,Avals[-1],rtol=1e-10);refine.append(max(abs(rr/rs[-1]-1)))
 z=calc(p,.08,port=False);assert abs(z[0]-1)<.003 # small kinetic energy in the internal mode at turn
 # detuned spring length, generic quartic: E = C4 A^4; ratio tends to 1, A*T tends to finite value
 L=1.5;C4=p[2]/4*(.5-.5/L)**2
 ds=np.array([calc(p,A,L=L) for A in [.04,.01,.0025]])
 print("detune pre",ds,C4,flush=True)
 assert abs(ds[-1,2]/C4-1)<.04 and ds[-1,0]>.97
 assert np.max(err[-1])<.01 and np.max(err[-1])<np.max(err[0])
 print('profile',p,'reduced',pred,'errors',err.tolist(),'refine',refine[-1],'detuned',ds.tolist(),'C4',C4,'zeroport',z[0],flush=True)
print('N',n,'max energy',max(energy),'max refinement',max(refine),flush=True)
assert max(energy)<2e-5 and max(refine)<2e-5
~~~

Manager handoff: C94's straight-mode obstruction does not extend to curved relaxation; equal-length mirrored shear springs are one exact sextic static realization with positive ordinary central springs and finite moving internal mass. This is a designed linear-guide architecture, not a fundamental discovery or arithmetic law. Experimentally discriminate by controlled length mismatch and compare relaxed static energy, first-turn amplitude ratios, half-time scaling, outgoing energy. Next exact certification question: remove ideal differential transmissions in an unconstrained finite bar-and-spring framework or rigorously bound slow-fast errors under arbitrary small internal excitation. Avoid claiming universal geometry from this example. No notification warranted; preserve all previous work and schedules.
