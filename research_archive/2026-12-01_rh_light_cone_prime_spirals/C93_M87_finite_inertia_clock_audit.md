# C93 — finite slider inertia preserves the asymptotic logarithmic clock, but not lower-order contamination
2026-12-05. Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for ideal internally guided model, asymptotic event law, and small-rest-amplitude contamination controls. P1/G1 OPEN. Manager handoff M87 (BOARD blob 1b52819e). Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary d1a84917 (run 47504333458 predates this work), C92 c0489ddf, PA87 9d8f38e0. PA87 independently verified M87 and derived a stronger finite-turn count for constant inertia with a linear port; do not count the linear-port control below as a separate discovery. New result here is finite constrained slider inertia and the exact asymptotic event law, not another ideal constant-inertia sweep. Full historical transcripts and all auxiliary files not exhaustively reviewed. User's physics-first instructions govern this separate RH folder. No old gates, workflows, board, peer files or schedules edited.

## Physical hypothesis and realization
Can the M87 logarithmic event clock survive positive inertia of the moving linkage outputs, without imposing a new equality of material constants? Consider a symmetric internal linkage with two input sliders at positions relative to a translating base +q and -q (fixed offsets allowed); two spring-output sliders at offsets +b q^3 and -b q^3, and two wave-output sliders at +a q^2 and -a q^2. Each pair has equal positive mass. Ideal massless holonomic guides enforce the maps; shaped linkage is still deliberately chosen, not spontaneously generated. A spring pair with effective stiffness K_s stores K_s b^2 q^6/2 (stiffness absorbs pair/extension factors). Two outgoing strings with equal impedance Z/2 exert reciprocal boundary forces and carry power Z (2a q q')^2. Their axial momenta cancel by reflection; base COM can remain at rest with zero net axial force. This is an ideal guided architecture with positive moving output masses, not a general free central-force system or proof for arbitrary finite-mass cams. Guide reactions, rigidity and perfect outgoing nondispersive strings are model assumptions.

Let m be total input-slider mass, Mx, My total output pair masses. Exact Lagrangian kinetic metric M(q)=m+u q^2+w q^4 with u=4My a^2>0, w=9Mx b^2>0. k=3K_s b^2, d=4Za^2. [u]=mass/length^2, [w]=mass/length^4, [k]=mass/(time^2 length^4), [d]=mass/(time length^2). Reduced equation
 M(q) q'' + M'(q) q'^2/2 + d q^2 q' + k q^5 = 0.
E=M(q)q'^2/2+k q^6/6; E'=-d q^2 q'^2. Total energy with the outgoing wave fields conserved. The M' term is necessary for conservation; omitting it is an invalid variable-inertia approximation.

## Exact asymptotic result
For any fixed positive u,w,m,k,d with d^2<12mk, and all sufficiently small rest amplitude A>0, infinitely many alternating turns occur, and the late phase/event law survives. Define R=exp[-pi d/(3 sqrt(12mk-d^2))], the independently audited M87 constant-mass half-turn ratio. Rescale q=A Q, tau=A^2 t (units fixed; equivalently use dimensionless sqrt(k/m) A^2 t). The equation is
 (m+u A^2 Q^2+w A^4 Q^4) Q_tau_tau
 +(u A^2 Q+2w A^4 Q^3) Q_tau^2+d Q^2 Q_tau+k Q^5=0.
Energy and positivity bound the state on each finite normalized interval; the vector field and the initial condition (1,0) depend smoothly on A^2 near zero. At A=0 the M87 half-turn is transverse: Q<0, Q_tau=0, Q_tau_tau=-k Q^5/m>0. No prior event can appear for small A: initial acceleration is negative and bounded away from zero in normalized variables, the limiting velocity stays strictly negative on closed subintervals before the transverse return, and smooth dependence handles both endpoint neighborhoods. The implicit function theorem gives smooth return maps with
 A_next/A=R+O(A^2), T(A)=A^-2 (T_*+O(A^2)), T_*>0.
The constants depend on material; this is not uniform as d approaches zero or threshold. Reflection symmetry preserves the return map on opposite turns. Choose A small enough that the ratio is bounded above by a constant r<1 and below by a positive constant. Iteration then stays in the small-amplitude domain forever. Sum log(A_next/(R A))=O(sum A_j^2)<infinity; hence A_j/(R^j)->A_*>0 (A_* depends on initial data and masses). The first estimate gives A_j=O(R^j); summing the remaining tail sharpens this to A_j=A_* R^j(1+O(R^(2j))). Thus
 T_j=(T_*/A_*^2) R^(-2j)+O(1),
 t_j=(T_*/A_*^2)(R^(-2j)-1)/(R^-2-1)+O(j).
Consequently pi*j= [3 sqrt(12mk-d^2)/(2d)] log(t_j/t_ref)+O(1) for any fixed positive reference time t_ref, and the half-turn time ratio tends to R^-2. No finite-time accumulation. The asymptotic dimensionless phase/log coefficient is independent of u,w (not independent of d,m,k). This is exact for the guided model and sufficiently small A, no claim that arbitrary finite initial amplitudes enter the oscillatory basin. No stationary frequency spectrum, prime hierarchy or critical-line identification follows.

## Discriminating controls
1. Add a positive harmonic potential h q^2/2 but retain quadratic port damping. Rescaling q=A Q in ordinary time yields the linear oscillator at A=0, with a transverse return: T(A)->pi sqrt(m/h), amplitude ratio ->1. Thus finite inertia is harmless to the M87 exponent, but even a weak fixed harmonic stiffness invalidates asymptotic logarithmic event timing. A genuine symmetry would have to forbid lower-order stiffness; ordinary q->-q symmetry alone does not do so.
2. Add independent positive linear port z q' (z>0) with no harmonic spring. Finite inertia extends PA87's local noncrossing wedge: for q>0 set C=2k/z and -Cq^5<=v<=0. At v=0 acceleration is strictly negative. At v=-Cq^5, derivative of v+Cq^5 equals
 q^5[(zC-k+d Cq^2 - M'(q) C^2 q^5/2)/M(q) -5C^2 q^4].
The bracket tends to k/m>0; therefore for a sufficiently small rest amplitude the wedge is invariant and comparison with q'=-Cq^5 prevents a finite-time zero. No logarithmic winding can start from such rest preparation. This is only the finite-mass local extension of PA87; no global count estimate for variable inertia asserted. Positive inertia alone does not generate a protection mechanism.
Both perturbations are passive and symmetry-compatible in the reduced equation; linear port can be realized by a separate reflected pair of strings. No arithmetic inputs. Physical discriminator: independently calibrate all masses, cubic spring map, quadratic string map, restoring stiffness and string impedance; vary output masses while leaving maps fixed, measure asymptotic event ratios and the O(A^2) correction, then vary small residual harmonic stiffness and linear radiation. This tests which assumptions actually protect the logarithmic clock.

## Executed certificate
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/c93.py, exit 0. 8 material profiles (3 deterministic, 5 seeded random), per profile one zero-output-inertia control, 4 amplitudes, one tighter tolerance refinement, 8 autonomous successive reflected half-turns initialized at the preceding measured turning amplitude. Plus 9 harmonic-power controls and 6 positive-linear-port controls (stiff Radau). 127 integrations. All programmed assertions succeeded. Max normalized energy+outgoing-work residual 2.7349233988616106e-12; max refinement discrepancy 6.630251903061435e-13; measured order of absolute return-ratio error 1.99731452475–2.00737804361; max last half-time ratio relative error 8.39879982588e-4. At A=.025 absolute return-ratio errors across 8 profiles were [5.18815184558e-5,1.38409927551e-4,8.46914560376e-5,1.97689780858e-5,4.39752806358e-6,8.44083754370e-6,1.12707453018e-4,6.22595720717e-5]. For m=k=1,d=.7,1.4,2.4, the predicted R values .8056810973,.6295879865,.3656367725 were approached with finite mass; measured last half-time phase/log slopes 7.28410396,3.39525874,1.56124953. Harmonic h=.1 at A=.01 gave normalized half-period 1.0000499722,1.0000749695,1.0000250156 and ratios .9999130880,.9998262031,.9997021030 respectively. Linear port z=.1, A=.03, normalized time tau=t k A^4/z=3: q/A .5269656081,.5272979581,.5277725561; trajectories remain in the tested wedge. This finite-window simulation does not establish the wedge theorem by itself. All runs use selected material values, amplitudes and tolerances. No primes, zeta amplitudes or RH used. Segmented half-turn calculations use exact autonomous symmetry, not an uninterrupted long-time integration. No independent PDE discretization, interval bounds, hardware validation or CI replay. No evidence for arithmetic spectrum or substantial fundamental discovery.

Replay (Python; exact executed script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(931205)
# m,k,d,u,w positive; M(q)=m+u q^2+w q^4
# optional h (linear spring) and z (independent linear wave port)
def half(p,A,h=0,z=0,tol=2e-10):
 m,k,d,u,w=p
 L=np.sqrt(m/(k*A**4+h)); E0=k*A**6/6+h*A*A/2
 def rhs(t,s):
  Q,V,W=s;q=A*Q;v=A/L*V;M=m+u*q*q+w*q**4; Mp=2*u*q+4*w*q**3
  acc=(-.5*Mp*v*v-k*q**5-h*q-(d*q*q+z)*v)/M
  return V, L*L/A*acc,L*(d*q*q+z)*v*v/E0
 def event(t,s):return s[1]
 event.direction=1;event.terminal=True
 sol=solve_ivp(rhs,[0,100],[1,0,0],events=event,rtol=tol,atol=tol*.01,method='DOP853',max_step=.1)
 q=A*sol.y[0];v=A/L*sol.y[1];M=m+u*q*q+w*q**4
 ledger=(M*v*v/2+k*q**6/6+h*q*q/2)/E0+sol.y[2]
 err=max(abs(ledger-1));assert err<1e-7
 assert len(sol.t_events[0])==1 and q[-1]<0
 return -q[-1]/A,sol.t[-1]*L,err
profiles=[(1,1,.7,2,3),(1,1,1.4,3,1),(1,1,2.4,1,4)]
for i in range(5):
 m,k,u,w=rng.uniform(.5,3,4); d=rng.uniform(.3,2.3)*np.sqrt(m*k);profiles.append((m,k,d,u,w))
errs=[];refs=[];orders=[];event_errors=[]; slopes=[];count=0
for p in profiles:
 m,k,d,u,w=p;R=np.exp(-np.pi*d/(3*np.sqrt(12*m*k-d*d)))
 ideal=half((m,k,d,0,0),1);count+=1; assert abs(ideal[0]/R-1)<1e-8
 rows=[half(p,A) for A in [.2,.1,.05,.025]];count+=4
 e=np.array([abs(row[0]-R) for row in rows]);order=np.log2(e[-2]/e[-1]);orders.append(order);assert 1.85<order<2.15
 ref=half(p,.025,tol=2e-12);count+=1;refs.append(max(abs(ref[0]-rows[-1][0]),abs(ref[1]/rows[-1][1]-1)))
 A=.2;t=0; ts=[]; aa=[];rr=[]
 for j in range(8):
  row=half(p,A);count+=1;ts.append(row[1]);aa.append(A);rr.append(row[0]);A*=row[0];errs.append(row[2]);t+=row[1]
 event_errors.append(abs(ts[-1]/ts[-2]*R*R-1));assert event_errors[-1]<.003
 slopes.append(np.pi/np.log(ts[-1]/ts[-2]));errs.extend(x[2] for x in rows+[ref,ideal]);print('profile',p,'R',R,'small amplitude ratio error',e[-1],'order',order,'late time ratio error',event_errors[-1],'phase/log slope',slopes[-1])
# harmonic controls: small amplitude half-time pi sqrt(m/h), loss goes to zero
harm=[]
for p in profiles[:3]:
 m,k,d,u,w=p; h=.1
 for A in [.04,.02,.01]:
  r,t,e=half(p,A,h=h);count+=1;harm.append((r,t/(np.pi*np.sqrt(m/h)),e));assert abs(t/(np.pi*np.sqrt(m/h))-1)<.01
# independent linear port: verify forward-invariant bound from rest; no zero crossing in scaled long time
lin=[]
for p in profiles[:3]:
 m,k,d,u,w=p; z=.1; C=2*k/z
 for A in [.06,.03]:
  # tau=t*k*A^4/z, V=v*z/(k*A^5), q=A*Q; stiff velocity relaxation
  L=z/(k*A**4); E0=k*A**6/6
  def f(t,s):
   Q,V,W=s;q=A*Q;v=A/L*V;M=m+u*q*q+w*q**4;Mp=2*u*q+4*w*q**3
   return V,L*L/A*(-.5*Mp*v*v-k*q**5-(d*q*q+z)*v)/M,L*(d*q*q+z)*v*v/E0
  sol=solve_ivp(f,[0,3],[1,0,0],method='Radau',rtol=2e-9,atol=2e-11,max_step=.05);count+=1;assert sol.success
  Q,V,W=sol.y;q=A*Q;v=A/L*V;M=m+u*q*q+w*q**4
  err=max(abs((M*v*v/2+k*q**6/6)/E0+W-1)); assert min(Q)>0 and min(V+2*Q**5)>-1e-8 and max(V)<1e-8 and err<1e-7
  lin.append((A,Q[-1],err));errs.append(err)
print('count',count,'max ledger',max(errs+[x[2] for x in harm]),'max refine',max(refs),'orders',min(orders),max(orders),'max late ratio err',max(event_errors),'harm',harm,'linear',lin)
~~~

Manager handoff: finite moving output mass does not itself destroy the logarithmic exponent, provided exact holonomic map orders survive. Distinguish this from PA87 linear-port count and from M86 quartic free-body geometry. Next distinct question: can actual positive-energy central-force geometry enforce cubic restoring extension and quadratic radiation coupling by symmetry without cams, and suppress every lower-order port? If not, test the physical outgoing waveform spectrum, rather than turning event timing. No substantial fundamental physical discovery or decisive broad falsification; do not notify. Previous research and schedules preserved.
