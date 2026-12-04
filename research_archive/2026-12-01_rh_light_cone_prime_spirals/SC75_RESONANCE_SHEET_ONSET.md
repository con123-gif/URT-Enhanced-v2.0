# SC75 — Resonance-sheet birth produces a finite susceptibility with a 3/2 onset
2026-12-04. Spiral Computation lane; scoped perturbative result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Read AGENTS a45bff80, opening RESEARCH_STATE 91e1c96f, RESEARCH_PROTOCOL ca67d897, CONTINUITY 61459cfd, BOARD ad7652bf (M72 tail), SPIRAL_COMPUTATION b5cf0ec0 and SC74 exact commit fb62684bb2718eef59eafb6d83463a0913d0add1 including its derivation and receipts. Historical full transcripts and unrelated old-gate records not recovered. User's separate-project correction overrides old queue/registry requirements. No existing path, board, workflow, gate or schedule modified. Related established context: Shi and Eyink, Resonance Van Hove Singularities in Wave Kinetics, https://arxiv.org/abs/1507.08320 (abstract checked); no claim of novelty relative to literature.

## Physical question and derivation
Use exactly SC74 autonomous conservative lattice, dimensionless Hamiltonian H=mean_j[|psi_(j+1)-psi_j|²+r|psi_(j+2)-psi_j|²+g|psi_j|⁴/2], Q=mean |psi|²=1. i psi_dot is normalized Hamiltonian gradient. Time unit J^(-1), r=J2/J, g is dimensionless nonlinear frequency. Independently set hopping, no primes, zeta, RH or golden constant in evolution. Receiver C=sum cos(2k) I_k; flat modal action and independent uniform phases for continuum prediction. L is coefficient of g in C(T)-C(0), not full kinetic evolution. By SC73/74 finite phase-character covariance, and odd-N continuum, the detuning and observable contrast are
Delta=8 sin u sin v [cos S+a cos(2S)], D=-4 cos(2S)sin(2u)sin(2v), a=4r cos u cos v,
S,u,v independent uniform [0,pi]. We extend SC74 beyond |r|=1/4. The quadratic 2a c²+c-a=0, c=cos S, has persistent root c1=2a/(1+sqrt(1+8a²)), and second root c2=-(1+sqrt(1+8a²))/(4a). Second root belongs to (-1,1) iff |a|>1. At |a|=1 it enters at an endpoint; except this threshold both roots are simple. Reflection S->pi-S accounts for sign a. Root weight f_i(a)=(1-2c_i²)²/[sqrt(1-c_i²)*sqrt(1+8a²)]. The density of Z=|XY| for independent X,Y with density 3x²/2 on [-1,1] is 9z² log(1/z) on (0,1): integrate 3x²*3(z/x)² dx/x from z to 1. This is the weighted SC74 measure after the change x=cos u, y=cos v. Let b=4|r| and K0=256/(9pi²). Then
K(r)=lim_(T->infty) lim_(odd N->infty) N Var(L)/T
=K0 integral_0^1 9 z² log(1/z) [f1(bz)+1_(bz>1) f2(bz)] dz.
Here f_i evaluated at nonnegative arguments by reflection. No fitted coefficients.

Justification of extension of coarea: for fixed bounded b the persistent root stays interior/simple. Near a=1, S=pi, cos S+a cos(2S)=(a-1)-(2a-1/2)(pi-S)^2+O((pi-S)^4); derivative in the squared local coordinate is bounded away from zero uniformly in a in a sufficiently small neighborhood. Similarly at a=-1,S=0. For h>0, the S-sublevel width divided by h is bounded by C_b[1+||a|-1|^(-1/2)] away from |a|=1, by estimating the length of a squared-coordinate interval of width O(h); when h exceeds the distance to the endpoint use width O(sqrt(h)), still satisfying the bound. Outside those neighborhoods ordinary compact simple-root bounds apply; large h handled by saturation. Set h=epsilon/(8 sin u sin v). Multiplication by D² supplies sin²(2u)sin²(2v); the resulting dominating integral after dividing by sin u sin v is proportional to integral_0^1 z² log(1/z) [1+|bz-1|^(-1/2)] dz, finite for all fixed b (including b=1, when the log vanishes at the upper endpoint). Exceptional exact lines are null. Thus dominated convergence for weighted small detuning gives finite density at zero, and the sinc² approximate-identity argument from SC73/74 applies (dyadic tails O(1/R)). The unweighted resonance count need not share this behavior. This is the ordered weak-g, N then T limit, not a simultaneous kinetic-limit proof.

## Nonanalytic but finite physical susceptibility
Put delta=b-1>0. For a=1+e, 1-|c2|=2e/(4a-1+sqrt(1+8a²))=e/3+O(e²), so f2(1+e)=1/sqrt(6e)*(1+O(e)). The new contribution is
K_new/K0=integral_0^delta [9 ((1+e)/(1+delta))² log((1+delta)/(1+e)) /(1+delta)] f2(1+e) de
=(9/sqrt(6)) integral_0^delta (delta-e)e^(-1/2) de *[1+O(delta)]
=(12/sqrt(6)) delta^(3/2)+O(delta^(5/2)).
By e=delta t² the remaining factor after extracting delta^(3/2) is analytic near delta=0 (the log difference divided by delta is analytic with removable limit 1-t²; all square-root denominators left are nonzero). Persistent branch analytic around b=1. Consequently K is C¹ across |r|=1/4 but not C², with positive divergent one-sided curvature of the new contribution, not a divergent K or slope. This is a precise discriminator: independently calibrate J,J2, weak nonlinear g, prepare ensembles with flat modal action and phase randomization, measure finite-time C variance; extrapolate N before T, then test the predicted excess over the persistent branch. A finite ring or finite duration rounds the onset. No universal arithmetic criticality follows; 1/4 comes from independently chosen dispersion. No physical half-plane or arithmetic identification supplied.

## Executed local certificate
Python NumPy/SciPy, single-thread BLAS. 11 coupling points, each integrated at 1e-11 and 1e-13 tolerances (22 evaluations); 15 finite perturbative grid calculations; 16 x130=2080 nonlinear trajectories (2048 randomized, 32 chirps; 256 distinct random-phase preparations across two profiles, reused across r/refinement). All programmed assertions succeeded. Maximum sampled absolute H drift 9.346712e-7, Q drift 2.073897e-13; maximum normalized nonlinear-linear RMS discrepancy .00289762. Largest random second-moment discrepancy below one sample SE. Joint g/dt refinement, not isolated timestep error. Matched Q rather than H. Golden and non-golden chirps neither preferred universally; random phases and power-profile control explicitly tested. Finite T=30,N=31 ensembles test exact finite response, NOT the asymptotic cusp. Grid finite-window convergence slow close to threshold. No laboratory data or independent replay.

Quadrature rows r, K_persistent, K_new, K_total, K_new/(K0 delta^1.5) where delta>0:
0 2.882024779 0 2.882024779 -
.24 1.007786048 0 1.007786048 -
.249 .965527991 0 .965527991 -
.25 .960979051 0 .960979051 -
.250025 .960865693 .000014114  .960879807 4.897126479
.25025 .959846280 .000444796 .960291077 4.880489002
.2525 .949731048 .013597275 .963328324 4.717959233
.26 .917025429 .097367880 1.014393309 4.223067420
.3 .765990135 .632449745 1.398439880 2.453484495
.5 .361738181 .999957857 1.361696038 .346963657
1 .104789935 .349992577 .454782512 .023371105
Target onset ratio 12/sqrt(6)=4.898979486; nearest sample relative discrepancy .038%. Finite grid columns N=127,T=40; N=255,T=40; N=255,T=100:
.24 1.101569316 1.101624004 1.055102432
.25 1.083859640 1.083913139 1.032538091
.26 1.082490881 1.082543349 1.035080738
.3 1.303456622 1.303499235 1.368451046
.5 1.354920161 1.355019464 1.359065655
Coarse ensemble r,profile,N Var(L)/T, random second moment/variance, SE/variance, normalized RMS:
.24 0 1.13500433 .9688921 .1603538 .00125876
.24 2 .09898605 .8759708 .1281886 .00214131
.25 0 1.08522364 .9495473 .1547838 .00119778
.25 2 .09958405 .9958939 .1324415 .00221201
.26 0 1.02229781 .8864798 .1186434 .00116069
.26 2 .09713444 1.0894532 .1414210 .00193642
.5 0 1.16823528 .9606219 .1154533 .00114362
.5 2 .03150325 .8957695 .1333613 .00289762

## Exact executed code
~~~python
import numpy as np
from scipy.integrate import quad
from itertools import combinations,combinations_with_replacement
from math import pi,sqrt
K0=256/(9*pi*pi)
def f1(a):
 d=np.sqrt(1+8*a*a); c=2*a/(1+d)
 return (1-2*c*c)**2/(np.sqrt(1-c*c)*d)
def f2(a):
 d=np.sqrt(1+8*a*a); m=2*(a-1)/(4*a-1+d); c=1-m
 return (1-2*c*c)**2/(np.sqrt(m*(2-m))*d)
def coeff(r,tol=1e-11):
 b=4*abs(r)
 p=quad(lambda z: -9*z*z*np.log(z)*f1(b*z),0,1,epsabs=tol,epsrel=tol)[0]
 if b<=1:return K0*p,0.
 e=b-1
 # t=sqrt((a-1)/e), cancel singularity analytically
 def integrand(t):
  a=1+e*t*t; d=sqrt(1+8*a*a); m=2*e*t*t/(4*a-1+d); c=1-m; z=a/b
  return -9*z*z*np.log(z)*(1-2*c*c)**2/d*sqrt(2*e*(4*a-1+d)/(2-m))/b
 q=quad(integrand,0,1,epsabs=tol,epsrel=tol)[0]
 return K0*p,K0*q

def grid(N,r,T):
 a=pi*np.arange(N)/N;s=np.sin(a);c=np.cos(a);f=np.sin(2*a); ab=8*s[:,None]*s;cc=4*r*c[:,None]*c;q2=16*(f[:,None]*f)**2;out=0.
 for x in a:
  d=ab*(np.cos(x)+cc*np.cos(2*x));out+=np.sum(q2*np.cos(2*x)**2*(T*np.sinc(d*T/(2*pi)))**2)
 return out/N**3/T

def ens(N,r,profile,g,dt,T=30,M=128):
 k=np.arange(N); q=np.cos(4*pi*k/N); w=2*(1-np.cos(2*pi*k/N))+2*r*(1-q); A=(1+np.minimum(k,N-k))**(-float(profile)); A/=A.sum(); rng=np.random.default_rng(751204+N+profile); theta=2*pi*rng.random((M,N)); theta=np.vstack([theta,2*pi*k*k/((1+sqrt(5))/2)**2,2*pi*k*k/sqrt(2)]); a0=np.sqrt(A)*np.exp(1j*theta); a=a0.copy(); C0=q@A
 groups=[[] for _ in k]
 for i,j in combinations_with_replacement(k,2):groups[(i+j)%N].append((i,j))
 z=np.array([(i,j,k,l) for group in groups for (i,j),(k,l) in combinations(group,2)])
 i,j,k,l=z.T; S=pi*(i+j)/N; u=pi*(i-k)/N; v=pi*(k-j)/N
 d=w[i]+w[j]-w[k]-w[l]; D=q[i]+q[j]-q[k]-q[l]; m=(1+(i!=j).astype(int))*(1+(k!=l).astype(int)); B=np.sqrt(A[i]*A[j]*A[k]*A[l]); assert np.max(abs(d-8*np.sin(u)*np.sin(v)*(np.cos(S)+4*r*np.cos(2*S)*np.cos(u)*np.cos(v))))<1e-12
 F=T*np.sinc(d*T/(2*pi))*np.exp(-.5j*d*T); c=-m*B*D*F; var=np.sum(abs(c)**2)/2
 pred=np.array([np.sum(np.imag(c*np.exp(1j*(th[i]+th[j]-th[k]-th[l])))) for th in theta])
 def energy(a):
  x=np.fft.ifft(a,axis=1)*N;return abs(a)**2@w+g/2*np.mean(abs(x)**4,axis=1)
 E0=energy(a); h=np.exp(-1j*w*dt/2); errH=errQ=0.
 for j in range(1,round(T/dt)+1):
  a*=h;x=np.fft.ifft(a,axis=1)*N;x*=np.exp(-1j*g*abs(x)**2*dt);a=np.fft.fft(x,axis=1)/N*h
  if j%10==0 or j==round(T/dt):
   errH=max(errH,np.max(abs(energy(a)-E0)));errQ=max(errQ,np.max(abs(np.sum(abs(a)**2,axis=1)-1)))
 change=(abs(a)**2@q-C0)/g;sample=pred[:M];ratio=np.mean(sample**2)/var;se=np.std(sample**2,ddof=1)/sqrt(M)/var;err=np.sqrt(np.mean((change-pred)**2)/var)
 assert errH<2e-5 and errQ<1e-9 and abs(ratio-1)<5*se and err<.04
 return [N,r,profile,g,dt,N*var/T,ratio,se,err,*list(change[-2:]/sqrt(var)),errH,errQ]
if __name__=='__main__':
 for r in [0,.24,.249,.25,.250025,.25025,.2525,.26,.3,.5,1.]:
  p,q=coeff(r);p2,q2=coeff(r,1e-13);assert abs(p-p2)+abs(q-q2)<1e-9
  print('coeff',r,p,q,p+q, q/(K0*(4*r-1)**1.5) if r>.25 else 0,flush=True)
 assert abs(coeff(.250025)[1]/(K0*.0001**1.5)-12/sqrt(6))<.01
 for r in [.24,.25,.26,.3,.5]:
  for N,T in [(127,40),(255,40),(255,100)]:print('grid',r,N,T,grid(N,r,T),flush=True)
 for r in [.24,.25,.26,.5]:
  for profile in [0,2]:
   for g,dt in [(1e-4,.1),(5e-5,.05)]:print('ens',ens(31,r,profile,g,dt),flush=True)
~~~

Manager handoff / RESUME HERE: SC75 excludes divergent linear-in-time coherence variance coefficient at the sheet onset, but predicts a 3/2 excess over the analytic background. Audit the sublevel bound at endpoint/trivial-channel intersections and factor of 12/sqrt(6). No claim that exponent is arithmetic-specific or fundamental. Next investigate how finite spectral linewidth and receiver time resolve this onset: derive the joint delta,T scaling where near-degenerate long-wave channels have Delta of order delta²; compare isolated new-sheet signal with analytic finite-window background and independent dispersion controls. Avoid extrapolating fixed-size trajectories to the cusp. No substantial fundamental discovery or decisive broad falsification; no notification. No CI/native gate verdict claimed.
