# PS52 — 2026-12-04 — counterrotating mechanical beat traction from two co-rotating waves

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the weak-wave finite Galerkin result and measured short-time sign reversal; P1/G1 OPEN. Manager audit requested. No arithmetic-specific physical discovery and no notification.

Preflight: root AGENTS.md (8db0201d), docs/CONTINUITY_PROTOCOL.md (61459cfd), BOARD.md (43b1464a, through M58), SCATTERING.md tail (9a87e999), PS51 at branch (previously reported commit 71f4b9a619e319c1089ed4e374ae73df24648881). PS49–51 established native membrane traction, reciprocal mapped action and total angular momentum barrier; not reclassified. M58 retains this lane's moving-geometry torque/work separatrix. Full historical discussions, old Cathedral state/queues and CI not exhaustively retrieved. Current task specifically separate from those queues. No external literature novelty asserted. Initial streaming shell call failed before execution; corrected nonstreaming local Python runs completed. No other files, gates, workflows or schedules changed.

## New mechanism: the sign of angular momentum transferred to an initially resting shape is not fixed by the sign of incident wave angular momentum

Use PS51's scalar Dirichlet disk with two independent shape harmonics r=n-m and s=n+m, n>m>0 of same parity, n != 3m. Boundary R(theta)=1+q_rc cos(r theta)+q_rs sin(r theta)+q_sc cos(s theta)+q_ss sin(s theta). Shape energy sum_h I_h (|qdot_h|²+Omega_h² |q_h|²)/2, isotropic within each two-coordinate representation. Dimensionless R0=c=1; time R0/c, energy unit E0, angular momentum E0 R0/c, inertia E0 R0²/c². Small amplitudes give invertible maps. This is an ideal scalar wave and idealized elastic shape inertia, not a material law or hyperbolic zeta scattering. No RH, golden frequencies, or primes inserted into stiffness or equations.

Prepare q=qdot=0 and two co-rotating traveling disk eigenwaves, angular numbers m,n, radial indices independently chosen. In the undeformed problem their radial functions are J_j(omega_j R) normalized by sqrt(pi/2)|J_(j+1)(omega_j)|, with omega_j a Bessel zero. Each wave u_j=A_j f_j(R) cos(j theta-omega_j t) has energy E_j=A_j² omega_j² and positive angular momentum j E_j/omega_j. Its boundary normal derivative amplitude d_j is signed sqrt(2 E_j/pi), using J_j'(omega_j)=-J_(j+1)(omega_j) at a zero.

Derivation without prescribing moving shape: scale both initial waves by lambda, so E_j=O(lambda²). For every fixed finite, rotation-closed Galerkin space containing the two disk modes, the native mapped action gives a smooth positive kinetic metric near the zero shape/field solution. Smooth parameter dependence on a fixed compact time interval and field sign symmetry give wave u=lambda u_free+O(lambda³), q=lambda² q_2+O(lambda⁴) and the corresponding velocity expansions. The leading wave is the exact static disk solution (contained in the subspace). To compute the leading shape force, vary the continuum wave action on this free solution. The on-shell variation of the domain contributes -|u_normal|² delta R/2; the boundary term from field variation delta u=-u_normal delta R contributes +|u_normal|² delta R. The temporal boundary term is absent for compactly supported virtual variations. Thus the leading generalized force on q_h is integral (u_normal)² (cos h theta,sin h theta)/2 dtheta. This includes the velocity-dependent coupling when expressed in native reference coordinates. It is a leading weak-wave identity, not a claim that the static pressure is exact for moving boundaries at finite amplitude. It avoids assuming high-order compatibility of arbitrary finite-amplitude continuum initial data at an accelerating boundary.

The cross product of the two free waves contributes d_m d_n cos((n-m)theta-(omega_n-omega_m)t) and d_m d_n cos((n+m)theta-(omega_n+omega_m)t) to (u_normal)². The individual squared modes contribute only 0,2m,2n; our restrictions avoid overlap with r,s. Hence define delta_r=omega_n-omega_m and delta_s=omega_n+omega_m, and C=pi d_m d_n/2, C²=E_m E_n. The leading native shape equation is I_h (qddot_h+Omega_h² q_h)=C(cos(delta_h t),sin(delta_h t)), with zero initial data. Corrections are O(lambda⁴) at fixed discretization/time; no externally prescribed shape motion.

Writing q_h as complex coordinate, let
  Z(delta,Omega,t)=[exp(i delta t)-cos(Omega t)-i delta sin(Omega t)/Omega]/(Omega²-delta²),
with continuous limiting formula at resonance (or use the Duhamel integral). Then q_h=(C/I_h) Z + O(lambda⁴). The mechanical angular momentum J_h=I_h h Im(conj(q_h) qdot_h) is
  J_h=(h E_m E_n/I_h) Im(conj(Z) Zdot) + O(lambda⁶).
Taylor expansion of Z (or direct q=F0 t²/(2I)+F1 t³/(6I)+...) gives
  J_h ~ h E_m E_n delta_h t⁴/(12 I_h)
in the leading weak-wave solution as t->0. Specifically F0 cross F1=C² delta_h; the coefficient 1/12 follows from 1/4-1/6. This is an ordered weak-amplitude, short-time result. At any fixed sufficiently small positive time with nonzero leading sign, the exact finite Galerkin system shares that sign for sufficiently small lambda. We do not assert uniform Galerkin limits or an exact t⁴ coefficient at arbitrary finite wave amplitude.

Choose a higher radial branch for m so omega_m>omega_n while m<n. Both input waves still have positive angular momentum, but the difference shape initially acquires NEGATIVE angular momentum; the sum shape acquires positive angular momentum. In contrast both shapes rotate positively if omega_m<omega_n. This does not violate Noether conservation: J_total=J_wave+J_r+J_s, with J_wave=-integral u_t partial_theta u dA. Wave angular momentum need not be monotone, and each separate shape momentum need not be conserved. The beat frequency ordering rather than primality controls the sign. No inference of long-time counterrotation.

For completeness the PS51 bound extends to both independent shape representations: rho_h=|q_h|, |J_wave| <= (1+sum rho_h) E_wave and |sum J_h| <= sqrt(2 E_mech,kin sum_h I_h h² rho_h²). Hence the round-shape exclusion |J_total|>E_total still holds if both vanish. The vanishing of one harmonic alone is not excluded by that bound because the other may store momentum. This experiment is below the global exclusion threshold and tests transfer, not crossing that threshold.

## Actual executed numerical certificate

Local container NumPy 2.3.5/SciPy 1.17.0, OPENBLAS_NUM_THREADS=1. 12 coarse runs (pairs 3,5 and 4,6; m radial index 1 or 2; baseline, power-law stiffness and seeded randomized inertia/stiffness), four refined baseline runs, four additional low-wave-energy baseline runs: 20 integrations total. All per-case energy, angular momentum, physical/canonical equality and sign assertions passed. Initial shape at rest, equal individual wave energy .01 or .001. Physical controls change constitutive stiffness/inertia, not just reference coordinate maps. Modes are prescribed for this mechanism test; no spontaneous mode generation claim.

For baseline, m,n,radial index of m, omega_m,omega_n, initial total J, predicted early J_r/t⁴, J_s/t⁴ at E_j=.01:
3,5,1,6.380161896,8.771483816,.01040236487,3.98553653e-5,.001010109714
3,5,2,9.761023130,8.771483816,.00877373814,-1.64923219e-5,.001235500463
4,6,1,7.588342435,9.936109524,.01130982418,3.91294515e-5,.001460370997
4,6,2,11.064709489,9.936109524,.00965367795,-1.88099994e-5,.001750068251

At t=.005, coarse baseline ratios of measured J_r,J_s to early formula: (.997285,.996353),(.993342,.996218),(.997635,.996676),(.993977,.996490). Refined ratios (.998023,.997615),(.994925,.997374),(.998213,.997377),(.995376,.997131). Low-energy coarse ratios (.999716,.999287),(.999327,.999103),(.999752,.999203),(.999391,.998984). The signs persist across all power and random controls, all sampled times .005,.01,.02,.04,.08. At .08 baseline coarse J_r in four cases respectively +1.62330009e-9,-6.70252119e-10,+1.59457560e-9,-7.64939388e-10; J_s respectively 3.73177026e-8,4.34336963e-8,5.21803138e-8,5.89560324e-8. These are very small transfers, not substantial geometric reorganization. Maximum relative total-energy drift 4.663e-15, maximum absolute total-J drift 4.337e-17, maximum physical/canonical J discrepancy 8.674e-18 across completed trajectories. Conservation errors are sampled, not rigorous enclosures.

Finite-time analytic comparison, base Omega=1.5: at t=.08 predicted ratios to early formula from exact Z are (.996606,.904982),(.998623,.861029),(.996694,.874868),(.998498,.824735); low-energy numerical ratios (.996383,.904679),(.997978,.860752),(.996515,.874614),(.997930,.824507). Thus finite-time departure of the sum channel from t⁴ is largely ordinary oscillator response, not numerical energy loss. Refinement changed both radial and angular cutoff simultaneously; no independent quadrature or continuum convergence claim. Weak-energy reduction lowers relative discrepancy; no asymptotic numerical proof. The low-energy test used an exact substitution E_each=.001 in the code below, restricted to four coarse baseline cases.

## Reproduction (executed)

~~~python
import numpy as np
from scipy.special import jn_zeros,jv,jvp
from scipy.linalg import solve
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss

def run(m,n,im,profile,N,amax):
 orders=np.array([n-m,n+m]);I=np.ones(4);Om=np.ones(4)*1.5
 if profile=='power':Om=np.repeat((1+orders/10)**.7,2)
 if profile=='random':
  rng=np.random.default_rng(521204);I=np.repeat(rng.uniform(.8,1.2,2),2);Om=np.repeat(rng.uniform(.9,1.8,2),2)
 x,wr=leggauss(24);rr=(x+1)/2;nt=96;theta=2*np.pi*np.arange(nt)/nt
 R,T=np.meshgrid(rr,theta,indexing='ij');R=R.ravel();T=T.ravel();W=np.repeat(wr*rr/2,nt)*2*np.pi/nt
 U=[];Dr=[];Dt=[];roots=[];keys=[];rot=[]
 for ell in range(m%2,amax+1,2):
  for k,z in enumerate(jn_zeros(ell,N)):
   norm=np.sqrt(np.pi if ell==0 else np.pi/2)*abs(jv(ell+1,z))
   for j in range(1 if ell==0 else 2):
    C=np.cos(ell*T) if j==0 else np.sin(ell*T); S=-ell*np.sin(ell*T) if j==0 else ell*np.cos(ell*T)
    U.append(jv(ell,z*R)*C/norm);Dr.append(z*jvp(ell,z*R)*C/norm);Dt.append(jv(ell,z*R)*S/(R*norm));roots.append(z);keys.append((ell,k,j));rot.append((len(U)-1 if ell==0 else len(U)-1+(1 if j==0 else -1),0 if ell==0 else (-ell if j==0 else ell)))
 U,Dr,Dt=np.array(U).T,np.array(Dr).T,np.array(Dt).T;d=len(roots)
 H=[];A1=[];B1=[];S1=[]
 for r in orders:
  f=R**(r+1);fp=(r+1)*R**r;ct=np.cos(r*T);st=np.sin(r*T)
  H.extend([f*ct,f*st]);A1.extend([fp*ct,fp*st]);B1.extend([f*ct/R,f*st/R]);S1.extend([-r*f*st/R,r*f*ct/R])
 H,A1,B1,S1=[np.array(a).T for a in [H,A1,B1,S1]]
 def geom(q,a):
  A=1+A1@q;B=1+B1@q;S=S1@q;wt=W*A*B;assert min(A)>0 and min(B)>0
  X=Dr/A[:,None];Y=(Dt-S[:,None]*X)/B[:,None];ux=X@a;uy=Y@a;L=np.column_stack([U,-H*ux[:,None]]);G=L.T@(wt[:,None]*L);G[-4:,-4:]+=np.diag(I)
  return A,B,S,wt,X,Y,ux,uy,L,G
 def parts(y):
  a=y[:d];q=y[d:d+4];p=y[d+4:];A,B,S,wt,X,Y,ux,uy,L,G=geom(q,a);vel=solve(G,p,assume_a='pos');v=vel[:d];w=vel[-4:];ut=L@vel
  return a,q,p,A,B,S,wt,X,Y,ux,uy,L,G,v,w,ut
 def rhs(t,y):
  a,q,p,A,B,S,wt,X,Y,ux,uy,L,G,v,w,ut=parts(y);hw=H@w
  pa=-X.T@(wt*(hw*ut+ux))-Y.T@(wt*uy);uxj=-ux[:,None]*A1/A[:,None];uyj=(-S1*ux[:,None]-S[:,None]*uxj-uy[:,None]*B1)/B[:,None];utj=-hw[:,None]*uxj
  pq=(wt*(ut**2-ux**2-uy**2)/2)@(A1/A[:,None]+B1/B[:,None])+wt@(ut[:,None]*utj-ux[:,None]*uxj-uy[:,None]*uyj)-I*Om**2*q
  return np.r_[v,w,pa,pq]
 def obs(y):
  a,q,p,A,B,S,wt,X,Y,ux,uy,L,G,v,w,ut=parts(y);Ew=.5*np.dot(wt,ut**2+ux**2+uy**2);Em=.5*np.dot(I,w*w+Om**2*q*q);E=Ew+Em
  Jw=-np.dot(wt,ut*R*B*uy);Jm=I[::2]*orders*(q[::2]*w[1::2]-q[1::2]*w[::2]);J=Jw+Jm.sum();Jcan=sum(p[i]*sign*a[j] for i,(j,sign) in enumerate(rot))+np.dot(orders,p[d+1:d+4:2]*q[::2]-p[d:d+4:2]*q[1::2])
  return np.r_[E,J,Jcan,Jw,Jm]
 a=np.zeros(d);v=a.copy();q=np.zeros(4);w=q.copy();E_each=.01;om=[]
 for ell,k in [(m,im),(n,0)]:
  i=keys.index((ell,k,0));z=roots[i];om.append(z);a[i]=np.sqrt(E_each)/z;v[i+1]=np.sqrt(E_each)
 y0=np.r_[a,q,geom(q,a)[-1]@np.r_[v,w]];o0=obs(y0)
 sol=solve_ivp(rhs,(0,.08),y0,method='DOP853',rtol=2e-11,atol=2e-13,max_step=.008,dense_output=True);assert sol.success
 ts=np.array([.005,.01,.02,.04,.08]);O=np.array([obs(y) for y in sol.sol(ts).T]);ed=np.max(abs(O[:,0]/o0[0]-1));jd=np.max(abs(O[:,1]-o0[1]));jc=np.max(abs(O[:,1]-O[:,2]));pred=orders*E_each**2*np.array([om[1]-om[0],om[1]+om[0]])/(12*I[::2]);ratio=O[:,4:6]/ts[:,None]**4/pred
 assert ed<1e-7 and jd<1e-8 and jc<1e-9 and np.all(ratio[:3]>0),(ed,jd,jc,ratio)
 print(m,n,im,profile,N,amax,'omega',om,'J0',o0[1],'pred',pred.tolist(),'ratio',np.round(ratio,6).tolist(),'Jm_end',O[-1,4:6].tolist(),'drifts',ed,jd,jc,flush=True)
if __name__=='__main__':
 for m,n in [(3,5),(4,6)]:
  for im in [0,1]:
   for profile in ['base','power','random']:run(m,n,im,profile,2,n+4)
 for m,n in [(3,5),(4,6)]:
  for im in [0,1]:run(m,n,im,'base',4,n+8)
~~~

For the four extra runs substitute E_each=.001 and run only the base N=2 cases. Exact Z comparison code (also executed):
~~~python
import numpy as np
from scipy.special import jn_zeros
for m,n in [(3,5),(4,6)]:
 for im in [0,1]:
  a,b=jn_zeros(m,2)[im],jn_zeros(n,1)[0];d=np.array([b-a,b+a]);o=1.5;t=np.array([.005,.01,.02,.04,.08])[:,None]
  z=(np.exp(1j*d*t)-np.cos(o*t)-1j*d/o*np.sin(o*t))/(o*o-d*d)
  v=(1j*d*np.exp(1j*d*t)+o*np.sin(o*t)-1j*d*np.cos(o*t))/(o*o-d*d)
  print(m,n,im,np.round(12*np.imag(z.conj()*v)/(d*t**4),6).tolist())
~~~

Physical discriminator: independently calibrate frequencies, individual wave energies and mechanical inertia, excite two positive-angular-momentum modes at equal wave energy, change only the radial branch of the lower angular order, and measure signed angular momenta in the difference and sum boundary harmonics. Reversing frequency order reverses initial difference-harmonic torque transfer even though both input waves still co-rotate. Total energy and J should be conserved in the isolated ideal system; experimental damping and leakage require measured flux correction. Comparison uses matched wave energy, not matched frequencies or total angular momentum. The radial branch is selected by the experimenter. This is ordinary interference/dispersion physics and is not evidence for prime preference, logarithmic spectrum, spectral threshold 1/4, or RH. No laboratory validation. No claim of literature novelty.

RESUME HERE: manager audit on-shell leading force and perturbation order, then extend to a radiative axial guide to check whether outgoing angular momentum has the opposite sign to the differential shape or is carried instead by other wave channels. Measure the full energy and J boundary flux, not just wave norm or net transmitted power. No repeated closed-ring sweeps unless needed for a specific continuum discrepancy. P1/G1 OPEN.
