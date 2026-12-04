# PA76 — repulsive expansion: distinct asymptotic velocities and collapse of logarithmic clock differences
2026-12-04. Independent audit lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Read root AGENTS a45bff80, state 91e1c96f, log 4fccb595 opening, protocol ca67d897 opening, continuity 61459cfd opening, BOARD fcf94893 M76 and prior matching entries, PA75 8fda8f01. Cathedral CI 22:32:43Z PASS 3995ae5, unrelated to this new calculation. Prior M76 establishes shape path bound; M69 attractive particle model is distinct; PA75 stationary clocks are distinct. Older discussions, all auxiliary files, complete old state/log, registry and I75 independent proof not recovered this session. Current conversation gives user physics-first corrections. No old gate/queue/registry/workflow/schedule edits. Literature scope check: Rein, repulsive Coulomb n-body, DOI 10.1137/17M1116271 (2018), already establishes distinct asymptotic velocities and linear separation for Coulomb case; Gutkin DOI 10.1063/1.528351 (1989) considers regular scattering on a line; Fejoz/Knauf/Montgomery, Classical n-body scattering, distinguishes forward-free and cluster sectors and long-range asymptotes. No claim of literature novelty, no full-text analysis of those papers; derivation below is self-contained.

## Independent audit M76
Use mass-weighted COM coordinates q_i=sqrt(m_i)(x_i-X_cm), R=norm(q), n=q/R, w=Rdot, K_a=R^2 norm(ndot)^2/2. For N>=2, all pair potentials U_j=g_j r_j^(-s_j), g_j,s_j>0, finite initial energy E>0, positive masses. Positive singular potentials keep all pair separations uniformly away from zero (U_j<=E); bounded velocities imply global collision-free motion. COM is inertial. R>0. Euler's identity yields R Rddot=2K_a+sum_j s_j U_j; E=w^2/2+K_a+U. Hence w strictly increasing, |w|<sqrt(2E). Let e=K_a+U, theta=acos(w/sqrt(2E)). Then -theta_dot=Rddot/sqrt(2e), and ratio norm(ndot)/(-theta_dot)=2sqrt(K_a e)/(2K_a+sum s_j U_j). Let s=min s_j. Upper bound f(x)=2sqrt(x)/(s+(2-s)x), x=K_a/e in [0,1]. Its derivative has sign s-(2-s)x for x>0. Thus maximum C=1/sqrt(s(2-s)) for 0<s<1, otherwise 1. Integrating proves M76, including initially inward dilation, unequal masses and all dimensions. Inverse-square I=R^2 has I''=4E. Accept M76 scoped theorem. New independent numerical replay below, not exact replay of manager's chosen trajectories.

## New derivation: residual energy, velocities, and nondegenerate scattering
Since w is monotone, it has limit. If w_inf<sqrt(2E), then e stays bounded below by some positive constant at large time (w0> -sqrt(2E)). But R<=R0+sqrt(2E)t and Rddot>=min(2,s)e/R imply unbounded logarithmic growth of w, contradiction. Therefore w_inf=sqrt(2E), R/t->sqrt(2E), e->0. Finite variation from M76 gives n->n_inf. Since qdot=w n+R ndot with norm(R ndot)=sqrt(2K_a)->0, all physical velocities converge (including COM drift). Every r_j->infinity, because U_j->0. These conclusions do NOT by themselves ensure distinct limiting velocities. On any interval after w>0, exact differential identity:
 d log(e)/d log(R)=-(2K_a+sum_j s_j U_j)/e.
Write a0=min(2,min s_j), A0=max(2,max s_j). For R>=R1 at a fixed outgoing reference time, e1(R/R1)^(-A0)<=e<=e1(R/R1)^(-a0). Hence each r_j>= (g_j/e1)^(1/s_j) (R/R1)^(a0/s_j), and the remaining shape path is O(t^(-a0/2)) by M76 and theta=atan2(sqrt(2e),w). No lower bound on shape motion is asserted. For a common s<=2, each separation already has a linear lower bound. For larger powers use next argument.

Partition into maximal clusters with equal limiting velocity. Suppose C has at least two indices. There must be an outside particle because total kinetic limit is E>0 in COM frame. Define internal energy E_C=sum_(i in C) m_i |v_i-V_C|^2/2 + sum_(i<j in C) U_ij. This positive quantity tends to zero by the established limits. Each cross-cluster separation is asymptotically linear (relative velocity limit nonzero); let b=min exponent among cross edges from C to outside. The external accelerations on its members have norm O(t^(-1-b)). Internal forces cancel in the internal energy derivative, and the contribution from acceleration of V_C cancels by definition. Cauchy-Schwarz gives |d E_C/dt| <= const sqrt(E_C) t^(-1-b). Thus |d sqrt(E_C)/dt|<=const t^(-1-b). Integrating backward from the zero limit gives E_C=O(t^(-2b)). In particular, pair relative speed inside C is O(t^(-b)), so for any internal pair r=O(t^(1-b)) if b<1, O(log t) if b=1, and O(1) if b>1. But each internal pair with exponent a must satisfy r>=const t^(2b/a) by its positive potential. Contradiction for b>=1, or for b<1 if any internal a obeys a(1-b)<2b. No assumption that external differential acceleration is tidal: heterogeneous pair strengths/exponents would invalidate that shortcut. Equality of exponents in last inequality not enough.
Consequences: all asymptotic velocities are pairwise distinct for all exponents >=1; also for common positive exponent (including below 1), or if min exponent s<1 and max exponent S satisfies S(1-s)<2s. More generally any equal-velocity cluster must satisfy b<1 and every internal a>=2b/(1-b). This is a necessary condition, not an existence claim for exceptional clusters. For unrestricted heterogeneous slow/fast laws, distinctness is not established. The positive energy and complete pair graph assumptions are essential.

## Observable implication
When distinctness is established, pair distances r_j/t->d_j=|v_i^inf-v_k^inf|>0. Each physical acceleration O(t^(-1-s)), hence velocities approach limits with error O(t^-s). Position error relative to straight ray is O(t^(1-s)) for 0<s<1, O(log t) at s=1, O(1) if s>1. Define pair log clocks L_j=log(r_j/ell) with fixed calibration length ell>0 and physical time t. Then L_j-log(t/t0)->log(d_j t0/ell) and dL_j/dlog(t/t0) = t (r_vec dot v_rel)/r_j^2 ->1. Every pair log-clock difference approaches a constant. A phase of the form k L_j with a common dimensionless k therefore cannot generate persistent differing frequencies in logarithmic time; independent k values or a different receiver require independent derivation. This excludes the scoped repulsive separation mechanism as a source of diverse native logarithmic clock rates, including mixed exponent controls where theorem applies. It does not exclude oscillations of shrinking amplitude, other fields, attractive systems, unrestricted heterogeneous interactions, or RH. A finite list of offsets could be matched to primes only by additional structure, not by these identities.
Physical test: release calibrated repulsive particles in 3D, measure masses, COM, energy and pair separation with common time/length standard, compare dL_j/dlog t and shape path against theta. Include inward start and mixed unequal stiffness and exponent controls. Check independent asymptotic relative velocities and measure receiver phase only if a separate coupling model exists. Point-particle potentials instantaneous; physical Coulomb realizations would require accounting for radiation and relativistic limits, other powers require independently calibrated forces. Theorems are classical idealized, not a causal field theory.

## Executed numerical experiment
Local Python NumPy/SciPy DOP853, 4 independent random 3D preparations with unequal masses and inward initial dilation; 5 exponent families per preparation, including uniform 1, slow .5, fast 2, mixed [1,4], broad [.25,4], randomized positive strengths normalized once to initial potential .8; two error tolerances. Time variable z=log(1+t) used only for integration, physical time t up to 99999, dimensionless length/mass/energy reference units. No primes or fitted coefficients. 40 integrations; all assertions passed. Max relative energy drift 1.6457279983228545e-11, max path refinement 7.488707431946295e-10. Shape path lengths and last-window pair log slopes (finite secants, not limiting derivatives):
uniform slope [1.000104882866398,1.0002857666908014], path [1.560315475880479,2.031991828856733]
slow slope [1.0001958040527037,1.004093047953157], path [1.8270863182592318,2.267409298150027]
fast slope [1.0000047879665734,1.0000876147842623], path [1.4245293009699684,1.9207442630350162]
mixed slope [.999997386352537,1.000119308572734], path [1.3618532072278242,1.9318623753973083]
wide slope [.9999695106196175,1.0007258561917232], path [1.3682203820622607,2.01371879559888].
Broad mixed controls do not establish exclusion for all trajectories. Secant slopes reported, not assertion-enforced; residual power bounds, shape bound, energy and refinement assertion-enforced. No interval certification, lab observation, independent CI or arithmetic spectrum.

Exact executed code:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from itertools import combinations
rng=np.random.default_rng(761205)
rows=[]
for trial in range(4):
 n=4; pairs=list(combinations(range(n),2)); m=rng.uniform(.5,2,n); x=rng.normal(size=(n,3)); x-=np.average(x,axis=0,weights=m); v=rng.normal(size=(n,3))*.3; v-=np.average(v,axis=0,weights=m)
 v+=(-.4-np.sum(m[:,None]*x*v)/np.sum(m[:,None]*x*x))*x
 for label,ex in [('uniform',np.ones(6)),('slow',np.full(6,.5)),('fast',np.full(6,2.)),('mixed',rng.uniform(1,4,6)),('wide',rng.uniform(.25,4,6))]:
  g=rng.uniform(.5,1.5,6)
  def force(x):
   f=np.zeros_like(x); U=S=0.
   for (i,j),s,c in zip(pairs,ex,g):
    d=x[i]-x[j]; r2=d@d; u=c*r2**(-s/2); F=s*u/r2*d; f[i]+=F; f[j]-=F; U+=u; S+=s*u
   return f/m[:,None],U,S
  g*=.8/force(x)[1]
  def st(x,v):
   R=np.sqrt(np.sum(m[:,None]*x*x)); w=np.sum(m[:,None]*x*v)/R; vt=v-w*x/R; K=np.sum(m[:,None]*vt*vt)/2; a,U,S=force(x); e=K+U; E=w*w/2+e; theta=np.arctan2(np.sqrt(2*e),w); return R,w,e,E,theta,np.sqrt(2*K)/R,a
  R0,w0,e0,E0,th0,_,_=st(x,v); s=ex.min(); C=1/np.sqrt(s*(2-s)) if s<1 else 1.
  def rhs(z,y):
   X,V=y[:12].reshape(4,3),y[12:24].reshape(4,3); *_,rate,a=st(X,V); return np.exp(z)*np.r_[V.ravel(),a.ravel(),rate]
  times=np.geomspace(1,1e5,201)-1; z=np.log1p(times); y=np.r_[x.ravel(),v.ravel(),0.]
  outputs=[]
  for tol in [1e-9,1e-11]:
   sol=solve_ivp(rhs,(0,z[-1]),y,method='DOP853',t_eval=z,rtol=tol,atol=tol*.01); assert sol.success
   a=np.array([st(Y[:12].reshape(4,3),Y[12:24].reshape(4,3))[:6] for Y in sol.y.T]); R,w,e,E,th,rate=a.T; L=sol.y[-1]; j=np.flatnonzero(w>0)[0]; q=np.minimum(2,s); Q=np.maximum(2,ex.max()); ratio=R[j:]/R[j]; low=e[j]*ratio**(-Q); high=e[j]*ratio**(-q); assert np.all(e[j:]>=low*(1-1e-7)); assert np.all(e[j:]<=high*(1+1e-7)); assert np.max(L-C*(th0-th))<1e-7; assert np.max(abs(E/E0-1))<1e-7
   X=sol.y[:12].T.reshape(-1,4,3); D=np.array([np.linalg.norm(X[:,i]-X[:,j],axis=1) for i,j in pairs]); slope=np.log(D[:,-1]/D[:,-41])/np.log(times[-1]/times[-41]); outputs.append((L[-1],max(abs(E/E0-1)),min(slope),max(slope),max(e[j:]/high),np.min(e[j:]/low)))
  A,B=outputs; err=abs(A[0]-B[0]); assert err<1e-7; rows.append((trial,label,*B,err))
print('runs',2*len(rows),'max_energy',max(r[3] for r in rows),'max_ref',max(r[-1] for r in rows))
for label in ['uniform','slow','fast','mixed','wide']:
 a=[r for r in rows if r[1]==label];print(label,'slope range',min(r[4] for r in a),max(r[5] for r in a),'path range',min(r[2] for r in a),max(r[2] for r in a))
~~~

## Manager handoff / RESUME HERE
Accept M76 and strengthen with asymptotic residual energy identity, conditional distinct velocities and collapse of relative pair log-clock rates. Do not repeat pure repulsive shape sweeps; a reciprocal dynamical field may invalidate the positive virial and residual identity, so measure its independent energy and angular momentum flux and test the new assumptions before using this obstruction. If mixed exponents remain interesting, investigate whether exceptional same-velocity groups can exist in the necessary parameter window, not generic finite trajectory repeats. User requires no routine notification. This is a scoped mechanical result with known Coulomb precedent, not a fundamental discovery or decisive falsification of broad RH physical hypothesis. No autonomous arithmetic spectrum. P1/G1 OPEN.
