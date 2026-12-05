# C94 — ordinary unstressed central springs on an affine floppy mode give a square-root event clock, not a logarithmic clock
2026-12-05. Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped affine-mode obstruction and guided transverse spring/port realization. P1/G1 OPEN. Manager handoff: M87/M88 in BOARD.md, C93 finite-inertia result. Read AGENTS, relevant state/log/continuity/protocol excerpts and current CI summary (run 47509297062, predates C94). M87 derived logarithmic event clock from imposed cubic spring and quadratic port; C93 confirmed finite moving inertia does not change the leading clock; M88 distinguished emitted physical Fourier continuum from auxiliary log harmonics. Do not count these prior results as new. New step here is a general geometric obstruction for straight unstressed central-force modes and a concrete counter-model with exact alternative event asymptotics. Historical auxiliary records and complete Cathedral logs not exhaustively searched. No changes to gates, protected workflows, schedules or other lanes. This separate RH research is not a named native Cathedral calculation.

## Hypothesis and exact geometric discriminator
Could ordinary reflection-symmetric unstretched central springs generate the cubic restoring extension required by M87 without a shaped linkage? For an affine internal displacement r_i(q)=r_i(0)+q u_i, any bond has R(q)=R_0+q U, L=|R_0|>0, extension e=|R(q)|-L. With positive Hookean stiffness each bond contributes k_e e^2/2. Its linear extension derivative at zero is R_0 dot U/L. If total quadratic energy vanishes, each of these derivatives vanishes separately by positivity. Then exactly
 e(q)=sqrt(L^2+q^2 |U|^2)-L= q^2 |U|^2/(sqrt(L^2+q^2 |U|^2)+L).
If any active bond has U nonzero, the leading energy is q^4 sum_e k_e |U_e|^4/(8 L_e^2)>0; if all U_e vanish, every bond extension is identically zero. Thus a straight floppy mode in a network of unstretched positive central Hookean springs cannot have a nonzero sextic leading energy. There is no cancellation between positive quartic contributions. No arithmetic assumptions. This is NOT a theorem for curved relaxation paths, prestressed networks, bending forces, non-Hookean force laws or internal flexes. For curved motion second-order bond-length changes can cancel by geometric compatibility; the affine obstruction cannot be extended to that case without a new argument.

## Physical model and conservation
Two equal fixed supports at horizontal +/-L, transverse slider mass m on their perpendicular bisector, two unstretched central springs total stiffness K>0. Combined extension e=sqrt(L^2+q^2)-L. Couple their radial extension to two ideal outgoing nondispersive string ports via reciprocal massless transmission, total impedance Z>0. This is a guided model; support reactions may exchange momentum with apparatus, no free-network momentum claim. Stored energy E=m qdot^2/2+K e^2/2, reciprocal radiation P=Z edot^2. Exact motion:
 m qddot + Z q^2/(L^2+q^2) qdot + K e q/sqrt(L^2+q^2)=0.
 E'=-P; mechanical plus outgoing field energy conserved in ideal outgoing boundary model. Define k=K/(2L^2), d=Z/L^2. Force is k q^3+O(q^5); damping coefficient d q^2+O(q^4). [k]=mass/(time^2 length^2), [d]=mass/(time length^2). No tuning of K,Z,m,L or arithmetic inputs.

## Exact asymptotic event clock
For rest amplitude A>0 sufficiently small, rescale q=A Q, t=sqrt(m/k) tau/A. Limiting normalized dynamics Q''+Q^3=0; damping perturbation O(A), geometric corrections O(A^2). The negative turning point is transverse (nonzero acceleration); smooth ODE dependence and the implicit function theorem give a smooth half-return in A near zero, with no earlier turning point by continuity away from the two endpoints and the endpoint acceleration signs. Hence infinitely many alternating turns for sufficiently small A, since the return ratio is less than one by the positive dissipated work and stays near one. Let
 I=int_{-1}^1 x^2 sqrt(1-x^4) dx, J=int_{-1}^1 (1-x^4)^(-1/2) dx,
 c=d I/sqrt(2mk)>0, b=sqrt(2m/k) J>0.
In the limiting quartic orbit |qdot|=sqrt(k/(2m)) A^2 sqrt(1-(q/A)^4), hence outgoing work over half-turn is d sqrt(k/(2m)) A^5 I + O(A^6). This follows equally from the normalized smooth integral of damping times squared velocity; no singular endpoint approximation is needed. Since E(A)=k A^4/4+O(A^6), the exact half-turn map and time satisfy
 A_next=A-c A^2+O(A^3), T(A)=b/A+O(1).
Consequently 1/A_next-1/A=c+O(A); for all small A increments are bounded below by c/2 so A_j=O(1/j). Summation gives 1/A_j=c j+O(log(j+1)) and
 t_j=(bc/2) j^2+O(j log(j+1)).
The unwrapped event phase pi j is asymptotic to pi sqrt(2t_j/(bc)), not log t. Half-time ratios tend to one; amplitude ratios tend to one. Stored energy decays as j^-4 or t^-2 at turning events. The M87 logarithmic clock has fixed amplitude ratio <1 and geometrically increasing intervals. A single small-amplitude family of transverse central springs therefore provides a physical discriminator: vary release amplitude, measure per-turn amplitude loss and period independently of the calibrated m,L,K,Z. Zero-port control preserves amplitude; adding positive direct harmonic stiffness h yields limiting half-period pi sqrt(m/h), again not a logarithmic clock. Real port compliance, reflections, transverse guides and radiative bath idealization remain experimental caveats.

## Executed local certificate
OPENBLAS_NUM_THREADS=1 python /tmp/c94.py, exit 0. Python NumPy/SciPy DOP853 and independent quadratures. Eight profiles, 3 deterministic and 5 seeded random, 6 amplitudes each, 8 tighter-tolerance repeats, 8 zero-port and 8 harmonic controls, 8 sequences of 160 autonomous half-turns (segmented reflection and measured rest restart, not one uninterrupted long integration). 1352 integrations in total. I=0.47925609389423635, J=2.6220575542915143. All assertions succeeded. Maximum normalized energy plus integrated outgoing work discrepancy 3.3288927170360694e-12; max refinement discrepancy 3.0531133177191805e-13. At A/L=.0025 max relative error in c prediction .0024068715275272767 and b prediction .001212318137492785. Last-40-turn inverse-amplitude increment max relative error 6.57150690e-5 and interval weighted time coefficient error .00349053968. Finite amplitude errors are expected asymptotic corrections, not numerical precision. The refinement requested rtol 2e-14; SciPy warned it was clamped to 2.220446049250313e-14. Parameters, initial amplitudes, solver tolerances and ideal supports were investigator-selected. Work integral uses model port power, not an independent wave PDE or measured flux. No interval certification, laboratory validation, independent CI replay or claim of literature novelty. This rejects a scoped geometry hypothesis, not all mechanisms and not RH. Manager handoff: investigate curved second-order flex with actual positive masses and radiation, checking geometric compatibility instead of assuming cubic kinematic maps; avoid repeating affine-mode sweeps. No substantial new fundamental discovery or decisive broad falsification.

Replay (exact executed script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
rng=np.random.default_rng(941205)
I=quad(lambda x:x*x*np.sqrt(1-x**4),-1,1,epsabs=1e-12)[0]
J=quad(lambda x:1/np.sqrt(1-x**4),-1,1,epsabs=1e-12)[0]
profiles=[(1.,1.,2.,.5),(1.,1.,2.,1.5),(2.,.7,1.5,.8)]
profiles += [tuple(rng.uniform(.5,2,4)) for _ in range(5)]
errors=[]; refinements=[]; coeff=[]; timeerr=[]; seq=[]; n=0
# m,L,K,Z; two symmetric unstretched springs total stiffness K; total outgoing radial impedance Z.
def half(p,A,tol=2e-12,port=True,h=0):
 global n
 m,L,K,Z=p;k=K/(2*L*L);d=Z/(L*L) if port else 0
 T=np.sqrt(m/k)/A if h==0 else np.sqrt(m/h)
 def ext(q):return q*q/(np.hypot(L,q)+L)
 E0=K*ext(A)**2/2+h*A*A/2
 def rhs(t,y):
  Q,V,W=y;q=A*Q;v=A/T*V;r=np.hypot(L,q);e=ext(q);b=Z*(q/r)**2 if port else 0.
  return V,-T*T/(m*A)*(K*e*q/r+h*q+b*v),T*b*v*v/E0
 def turn(t,y):return y[1]
 turn.direction=1;turn.terminal=True
 s=solve_ivp(rhs,[0,30],[1.,0.,0.],events=turn,rtol=tol,atol=tol*.01,method='DOP853',max_step=.1)
 n+=1;assert len(s.t_events[0])==1 and s.y[0,-1]<0
 q=A*s.y[0];v=A/T*s.y[1];E=(m*v*v/2+K*ext(q)**2/2+h*q*q/2)/E0+s.y[2]
 errors.append(max(abs(E-1)));assert errors[-1]<1e-8
 return -s.y[0,-1],s.t[-1]*T
for p in profiles:
 m,L,K,Z=p;k=K/(2*L*L);d=Z/(L*L);c=d*I/np.sqrt(2*m*k);b=np.sqrt(2*m/k)*J
 As=L*np.array([.08,.04,.02,.01,.005,.0025]);r=[half(p,A) for A in As]
 loss=np.array([(1-v[0])/A for A,v in zip(As,r)]);tm=np.array([A*v[1] for A,v in zip(As,r)])
 coeff.append(abs(loss[-1]/c-1));timeerr.append(abs(tm[-1]/b-1));assert coeff[-1]<.03 and timeerr[-1]<.03
 rr=half(p,As[-1],tol=2e-14);refinements.append(max(abs(rr[0]-r[-1][0]),abs(rr[1]/r[-1][1]-1)))
 # zero-radiation and harmonic controls
 z=half(p,As[0],port=False);assert abs(z[0]-1)<1e-9
 h=.2*K;hh=half(p,As[-1],h=h);assert abs(hh[1]/(np.pi*np.sqrt(m/h))-1)<.001
 # real autonomous half-turns, exact reflection and rest restart; test event asymptotics via increments
 A=.2*L; t=0; ts=[]; aa=[]
 for j in range(160):
  ratio,dt=half(p,A,tol=2e-10); A*=ratio;t+=dt;ts.append(t);aa.append(A)
 # asymptotic increments in 1/A and half-time/A; not fit slope over early transient
 cobs=(1/aa[-1]-1/aa[-41])/40; bobs=(ts[-1]-ts[-41])/(sum(1/x for x in aa[-41:-1]));seq.append((cobs/c,bobs/b))
 assert abs(cobs/c-1)<.04 and abs(bobs/b-1)<.04
 print('profile',p,'pred c,b',c,b,'small-A rel errors',coeff[-1],timeerr[-1],'late ratios',seq[-1])
print('I,J',I,J,'N',n,'max energy',max(errors),'refinement',max(refinements),'coeff',max(coeff),'time',max(timeerr),'late',np.max(np.abs(np.array(seq)-1),axis=0))
~~~
