# SC40 — nonuniform receiver: asymptotically universal first-return law and exclusion of ballistic escape

2026-12-03, Spiral Computation lane. Continuity preflight: root AGENTS.md, continuity protocol, research state and research protocol excerpts; BOARD through M37; SPIRAL_COMPUTATION.md tail; full SC39_global_charge_transport.md at f8682209ba616a41e4511c9dd0c64a35b34ba986. SC39 excludes escape for invariant uniform receiver only. M37 assigns autonomous broadband conservative transfer. Old Cathedral queue/registry/CI and full historical transcripts not retrieved; user supersedes their assignments, no native gates or workflows edited. Background (not used as proof): https://www.damtp.cam.ac.uk/user/tong/dynamics/dynhtml/S4.html section 4.6 (ordinary adiabatic invariants); https://arxiv.org/abs/2510.09910 (quartic channel confinement; abstract). No literature priority claim.

## Exact model, observables, and predictions

Continue SC39 unchanged: nondimensional ring N>=3, c>0, k>=0 fixed, connected Laplacian L, Hamiltonian H=sum_i[(|p_i|²+r_i²)/2+|z_i|⁴/4+u_i²|z_i|²/2]+E2+c² u^T L u/2, E2=k z*Lz/2. z complex, p=z', r=u'; z''=-(|z|²+u²)z-k Lz, u''=-c²Lu-|z|²u. No time-dependent driving. Total energy E and total planar angular charge conserved. Unit inertias and couplings are model choices. Use physical nondimensional dynamical time, not log n. No primes or zeta used in evolution.

Write U=mean u, v=u-U1, q_i=|z_i|², w_i=Re(conj(z_i)p_i), e_i=(|p_i|²+u_i²q_i)/2+q_i²/4, e=sum e_i+E2. By positive energy and connectedness ||v||<=sqrt(2E/(c² lambda_2(L))); ||r||<=sqrt(2E). In a sufficiently large positive-U channel u_i>=U/2, ||z||²<=8e/U², ||p||²<=2e, sum |w_i|<=4e/U, E2=O(e/U²), and ||u''|| bounded uniformly from the equation (u_i q_i<=2e/u_i). All O constants below depend only on fixed E,N,c,k, not the trajectory or U. Global existence follows from bounded velocities on finite times and polynomial local uniqueness. Negative channel handled by u,r sign reversal.

Define corrected transverse action A and receiver momentum P:
 A=sum_i [e_i/u_i + r_i w_i/(2u_i²)] + E2/U,
 P=N U' - sum_i w_i/(2u_i).
This allows every u_i and r_i to differ. A=e/U+O(e/U²), strictly positive at large U for e>0. If e=0 at a finite time then z=p=0 forever by uniqueness. Derive exact local identities e_i'=u_i r_i q_i-k Re(conj(p_i)(Lz)_i), w_i'=2e_i-2u_i²q_i-3q_i²/2-k Re(conj(z_i)(Lz)_i), E2'=k Re(p*Lz). Consequently
 A'=sum_i[-3 r_i q_i²/(4u_i²)-k r_i Re(conj(z_i)(Lz)_i)/(2u_i²)+(u_i''/(2u_i²)-r_i²/u_i³) w_i-k(1/u_i-1/U) Re(conj(p_i)(Lz)_i)]-U'E2/U².
The common hopping work cancels exactly; only the bounded nonuniform frequency mismatch remains. Each term is O(e/U³) or smaller by the estimates above and 1/u_i-1/U=O(U^-2). Thus |A'|<=C A/U². Using N U''=-sum u_i q_i gives the other exact identity
 P'=-A+E2/U+sum_i[r_i w_i/u_i²+3q_i²/(4u_i)+k Re(conj(z_i)(Lz)_i)/(2u_i)].
Hence P'=-A+O(e/U³), P=N U'+O(e/U²). Both identities hold for arbitrary inhomogeneous dynamics, not just linearized modes.

Theorem 1 (scoped obstruction). Any solution with U tending to infinity and integral from late time to infinity of U(t)^(-2) dt finite has z=p=0. Otherwise Gronwall gives A(t)>=A(t0) exp(-C integral U^-2)>0 uniformly, contradicting A=O(E/U). Excludes nonzero transverse excitation with ballistic escape or any escape eventually U>=a t^b with a>0,b>1/2. In positive channel U''<=0, so an escaping trajectory eventually has U'>=0 and a finite asymptotic speed; theorem excludes positive limiting speed. Does NOT exclude sufficiently slow unbounded escape or arbitrarily large recurring excursions. Flat transverse state is an exact escape control even with nonuniform u: u solves the free ring wave equation, mean U=U0+R0 t. This is not a claim that conservation alone confines every trajectory.

Theorem 2 (controlled first-return prediction). Consider a family of initial conditions U(0)=U0 -> infinity, mean velocity R0>0 fixed, transverse energy e(0)=e0>0 fixed, total energy uniformly bounded, fixed connected ring. At scaled time tau=t/U0, uniformly over bounded tau intervals on which U>=U0/2, integrate |A'|<=C A/U² to obtain A=A(0)[1+O(U0^-1)] and A(0)=e0/U0+O(U0^-2). Integrating P' then gives U'=R0-(e0/N)tau+O(U0^-1) and U/U0=1+R0 tau-e0 tau²/(2N)+O(U0^-1). Constants uniform over all preparations of those fixed energy bounds. Choose tau interval [0,NR0/e0+delta] with 0<delta<NR0/e0; parabola is >=1 there, so continuity bootstraps U>=U0/2 throughout for sufficiently large U0. As U''<=0 there, first velocity zero occurs at tau=NR0/e0+O(U0^-1), and maximum U/U0=1+NR0²/(2e0)+O(U0^-1). Strictly decreasing mean velocity through any interval follows because vanishing z over an interval implies z=p=0. No asymptotic statement about repeated returns. This measurable prediction concerns energy-dependent restoring force from adiabatically rising transverse frequency: effective constant inward acceleration on the scaled channel, not a special golden angle or arithmetic mode. It does not tune to zeta.

## Executed certificate

Local Python/NumPy/Numba: 24 distinct excited preparations (4 U0 x 6 patterns), each with two timesteps, 48 trajectories. N=12, c=1,k=.7, e0=3,R0=1, same nonuniform receiver and exact transverse energy across controls. Total charge zero initially; local charge can be exchanged. Shared temporal phases; golden vs scrambled spatial phases retain amplitude envelope. Other controls: non-golden, power, seeded random amplitude/phase and flat phase. This is broadband (not a two-mode ansatz); no prime inputs. Couplings, seed, energy, geometry investigator choices; no calibration or fits. Expected limiting turn time/U0=4 and displacement/U0=3. Fine dt=.03/(3 U0), coarse twice. Simulated to t=5U0; first turn linearly interpolated; maxima sampled each integration step. Energy/action/trajectory errors sampled every 20 steps and final step. At U0=4,8,16,32 respectively maximum fine relative energy drift 1.00773e-4,1.00872e-4,1.04009e-4,1.06953e-4; maximum relative corrected-action variation .0395261,.0106733,.00275145,.000713744; maximum displacement ratios 3.116247,3.0354788,3.0117406,3.0043086; maximum turn ratios 4.2202977,4.0685043,4.0227764,4.0084318; maximum scaled trajectory error .16928788,.053660347,.018002198,.006638966. At largest U0, gold displacement/turn=3.0032225/4.0061879; scrambled=3.0030816/4.0059607; nongold=3.003399/4.0065972; power=3.0043086/4.0084318; random=3.0005126/4.0008822; flatphase=3.0011731/4.0021748. Fine charge drift <=3.085e-15. Maximum coarse/fine differences in displacement ratio, turn ratio, scaled trajectory error were .000376103,.001208505,.000595191. These are numerical comparisons, not certified integration errors. Observed faster action improvement than worst-case theorem is not an asserted asymptotic rate. All final assertions succeeded. No independent audit, CI, experimental validation or significance claim. One random seed, no statistical population estimate; fixed lattice, classical mechanics, not a continuum gauge derivation. Independent derivative finite differences on 100 random arbitrary nonuniform states agreed with A',P' to max abs discrepancies 7.26525404e-10 and 1.51911483e-9 (h=1e-6).

Executed reproduction:
~~~python
import numpy as np
from numba import njit
N=12; c=1.; k=.7; e0=N*.25; R0=1.; phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(40); j=np.arange(N); eta=rng.uniform(0,2*np.pi,N)
v=.3*np.cos(2*np.pi*j/N)+.15*np.sin(6*np.pi*j/N)
r=R0+.2*np.sin(4*np.pi*j/N)+.1*np.cos(6*np.pi*j/N)
patterns={'gold':(phi**(-j/(N-1)),2*np.pi*j/phi**2),'scramble':(phi**(-j/(N-1)),rng.permutation(2*np.pi*j/phi**2)),'nongold':(1.7**(-j/(N-1)),2*np.pi*j/1.7**2),'power':((1+j/N)**(-1),2*np.pi*j/3),'random':(rng.uniform(.7,1.3,N),rng.uniform(0,2*np.pi,N)),'flatphase':(np.ones(N),np.zeros(N))}
@njit
def lap(x):return 2*x-np.roll(x,1)-np.roll(x,-1)
@njit
def force(z,u):return -(np.abs(z)**2+u*u)*z-k*lap(z),-c*c*lap(u)-np.abs(z)**2*u
@njit
def obs(z,p,u,r):
 q=np.abs(z)**2; ei=(np.abs(p)**2+u*u*q)/2+q*q/4
 E2=k/2*np.sum(np.abs(np.roll(z,-1)-z)**2); U=np.mean(u)
 E=np.sum(ei)+E2+np.sum(r*r+c*c*(np.roll(u,-1)-u)**2)/2
 w=np.real(np.conj(z)*p); A=np.sum(ei/u+r*w/(2*u*u))+E2/U
 P=N*np.mean(r)-np.sum(w/(2*u))
 return E,A,P,np.sum(np.imag(np.conj(z)*p)),np.sum(ei)+E2
@njit
def run(z,p,u,r,dt,T):
 z=z.copy();p=p.copy();u=u.copy();r=r.copy();U0=np.mean(u); h0,a0,P0,j0,_=obs(z,p,u,r)
 drift=0.; ad=0.; jd=0.; mx=U0; turn=-1.; prev=np.mean(r); pred=0.; pdev=0.; minU=U0
 for it in range(round(T/dt)):
  f,g=force(z,u);p+=dt/2*f;r+=dt/2*g;z+=dt*p;u+=dt*r;f,g=force(z,u);p+=dt/2*f;r+=dt/2*g
  t=(it+1)*dt; m=np.mean(u); vel=np.mean(r)
  if prev>0 and vel<=0 and turn<0: turn=t-dt+dt*prev/(prev-vel)
  prev=vel;mx=max(mx,m);minU=min(minU,m)
  if it%20==0 or it==round(T/dt)-1:
   h,a,P,j,_=obs(z,p,u,r);drift=max(drift,abs(h/h0-1));ad=max(ad,abs(a/a0-1));jd=max(jd,abs(j-j0));tau=t/U0
   pred=max(pred,abs(m/U0-(1+R0*tau-e0/(2*N)*tau*tau)));pdev=max(pdev,abs(P-(P0-a0*t))/N)
 return np.array([drift,ad,jd,mx/U0,turn/U0,pred,pdev,minU/U0])

def init(U0,a,phase):
 u=U0+v; a=a/np.linalg.norm(a); direction=np.exp(1j*phase); z=a*np.cos(eta)*direction/u;p=a*np.sin(eta)*direction
 q=np.abs(z)**2; h2=np.sum((np.abs(p)**2+u*u*q)/2)+k/2*np.sum(np.abs(np.roll(z,-1)-z)**2);h4=np.sum(q*q)/4
 x=2*e0/(h2+np.sqrt(h2*h2+4*h4*e0));z*=np.sqrt(x);p*=np.sqrt(x)
 assert abs(obs(z,p,u,r)[4]-e0)<1e-12
 return z,p,u,r
if __name__=='__main__':
 results=[]
 for U0 in [4.,8.,16.,32.]:
  for name,(a,phase) in patterns.items():
   args=init(U0,a,phase); row=run(*args,.06/(3*U0),5*U0); fine=run(*args,.03/(3*U0),5*U0)
   assert fine[0]<.001 and fine[2]<1e-10 and fine[4]>0 and fine[7]>.5
   results.append((U0,name,row,fine));print(U0,name,','.join('%.8g'%x for x in fine),flush=True)
 for U0 in [4.,8.,16.,32.]:
  a=np.array([f for U,n,r,f in results if U==U0]); print('summary',U0,'max',a.max(0),'min',a.min(0),flush=True)
 print('refinement',np.max(np.array([abs(r-f) for U,n,r,f in results]),axis=0),flush=True)
 assert max(f[5] for U,n,r,f in results if U==32)<.025
 assert max(abs(f[3]-3) for U,n,r,f in results if U==32)<.025
 assert max(abs(f[4]-4) for U,n,r,f in results if U==32)<.05
~~~

Independent derivative check:
~~~python
import numpy as np
rng=np.random.default_rng(401);N=12;k=.7;c=1.;errs=[]
for _ in range(100):
 U=rng.uniform(4,32); u=U+rng.uniform(-.3,.3,N);r=rng.normal(size=N);z=(rng.normal(size=N)+1j*rng.normal(size=N))/U;p=rng.normal(size=N)+1j*rng.normal(size=N)
 L=lambda x:2*x-np.roll(x,1)-np.roll(x,-1)
 f=-(abs(z)**2+u*u)*z-k*L(z);g=-c*c*L(u)-abs(z)**2*u
 def obs(z,p,u,r):
  q=abs(z)**2;ei=(abs(p)**2+u*u*q)/2+q*q/4;w=np.real(z.conj()*p);E2=k/2*np.sum(abs(np.roll(z,-1)-z)**2);U=u.mean()
  return np.array([np.sum(ei/u+r*w/(2*u*u))+E2/U,N*r.mean()-np.sum(w/(2*u))])
 q=abs(z)**2;w=np.real(z.conj()*p);U=u.mean();E2=k/2*np.sum(abs(np.roll(z,-1)-z)**2);A,P=obs(z,p,u,r)
 lz=L(z);rz=np.real(z.conj()*lz);rp=np.real(p.conj()*lz)
 ap=np.sum(-3*r*q*q/(4*u*u)-k*r*rz/(2*u*u)+(g/(2*u*u)-r*r/u**3)*w-k*(1/u-1/U)*rp)-r.mean()*E2/U**2
 pp=-A+E2/U+np.sum(r*w/u**2+3*q*q/(4*u)+k*rz/(2*u))
 h=1e-6;fd=(obs(z+h*p,p+h*f,u+h*r,r+h*g)-obs(z-h*p,p-h*f,u-h*r,r-h*g))/(2*h)
 errs.append(abs(fd-np.array([ap,pp])))
print('max directional finite difference errors',np.max(errs,axis=0));assert np.max(errs)<1e-7
~~~

## Manager handoff / RESUME HERE

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the two scoped analytic results and local numerical certificate, independent audit requested. The exact result extends SC39 to nonuniform receiver and removes a possible ballistic leakage mechanism; it does not solve slow escape or establish any arithmetic-specific physical behavior. The first-return experiment has a generic action-based explanation with quantitatively convergent nongolden controls. No new fundamental law or RH proof, P1/G1 open. Retire this channel as a sufficient arithmetic-frequency selector unless a genuinely new observable is proposed. Next concrete task: use the time-resolved receiver and transverse phase observables to test whether repeated conservative channel returns have a reproducible log-spaced return spectrum independent of initial energy partition; compare a matched linear restoring control, generic scaling and phase permutations, no tuning to zeta. If this is only a kinematic time rescaling, redirect to a different independently motivated physical mechanism. No more amplitude sweeps of first-turn law. Do not infer RH from finite evidence. No notification warranted; previous archives, other lanes, workflows, gates and schedules unchanged.
