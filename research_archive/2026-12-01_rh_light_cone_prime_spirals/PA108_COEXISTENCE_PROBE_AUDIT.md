# PA108 — independent audit of M108 and coexistence/probe separation
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped mechanical identity, variational limit, finite numerical certificate). P1/G1 OPEN. No arithmetic inputs. Manager handoff at end.

Sources: AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, BOARD 4501623528257f7539a8c3471c4ee9f94d5c2d51 (M107–108, latest handoffs), AUDIT e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f (headings and keyword scan), OBLIGATIONS f1b44be5ee2c7b0fa229a4c16d5741637a84dc4b (including earlier frozen/relaxed branch and separately imposed probe impedance), state 91e1c96fdf5cc470174397d83fde377bc05685fd, log 4fccb5959a7b8a8a482b6f90877883780556aa2b, protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461, continuity 61459cfddab270c187cf628ed60b84749d290a0c (relevant excerpts). Conversation recovery included Dec 1 arithmetic cone/echo and Dec 4–6 coarsening reports; no prior exact coexistence/probe calculation recovered. Full historical/auxiliary files and current CI unchecked. This is an audit of an inherited nondimensional constitutive law, not a native Cathedral operator; old gates, queue, workflows and schedules untouched. Earlier frozen probe distinctions are not claimed novel. Exact-certification lane owns discrete wall-bound correction; no duplicate trajectory or wall-grid sweep.

## 1. Audit M108
For 0<b<1/4, m=sqrt(b), A=b+z², U=(z²-z+b)²/(2A), direct expansion yields V-mr+b/2=A(r-m/A)²/2+U. z roots lo,hi=(1±sqrt(1-4b))/2; A=z at either root, and r=m/z. r roots multiply to 1 and sum to 1/m, confirming M108 coexistence strains and lever fraction. Positive gradient energy gives K z_x²/2+U >= sqrt(2KU)|z_x|; every disjoint traversal from .2 to .8 costs at least sqrt(K) integral_.2^.8 sqrt(2U) dz, with an even count on a periodic continuous configuration. At b=1/16,K=1 independently integrated full J=.21007919375623346, partial=.1789011937317438. Excess homogeneous density S=1,z=.5 is 1/16; zero-mean rms .01 strain perturbation adds .5*.3125*.0001=.000015625. Correct. Does not certify count of discrete sampled crossings, kinetic relaxation, or continuum convergence of M108 trajectories; did not rerun them. Inspected staggered forces: summation by parts cancels wave stress work and mediator force work, and telescoping strain difference conserves mean r in continuous-time discrete equations. Finite Verlet drift is not exact discrete-time conservation.

## 2. Exact relaxed versus clamped response (new scoped discriminator relative to M108)
Hold an arbitrary periodic z(x) fixed. Under mean strain S, minimizing integral A r²/2 gives constant stress tau=S/B with B=mean(1/A), r=tau/A. This follows directly from weighted Cauchy-Schwarz; the exact residual of the completed square is L(S-mB)²/(2B). The clamped incremental modulus is C_f=1/B>0. No independent impedance law is introduced.

For S strictly between r_- and r_+, consider two plateaus at the two z roots joined by two reversed fixed-width linear ramps of width w=sqrt(K) in the inherited nondimensional units. Let Bwall be the integral of 1/A on one ramp. Choose low-z plateau length ell=(L*S/m-2 Bwall-(L-2w)/A(hi))/(1/A(lo)-1/A(hi)). For sufficiently large L at fixed interior S both plateau lengths are positive. Then B=S/m exactly, r=m/A has mean S, and energy per length is mS-b/2+C/L, where C=2[K(hi-lo)²/(2w)+w integral_0^1 U(lo+(hi-lo)t)dt] is independent of S and L. The global lower bound is mS-b/2. Thus thermodynamic infimum energy density equals the affine supporting line throughout coexistence; its equilibrium relaxed modulus is zero in the open interval, while the frozen ramp branch has modulus m/S>0. Finite-L ground-state derivatives are not inferred from uniform energy convergence; finite-strain secants converge to m for fixed increment within the interval, with error at most 2C/(L|increment|). The ramp is an admissible trial preparation, not claimed to be an exact stationary mediator profile. A finite dynamic experiment can exhibit pinning, hysteresis and inertia, so relaxed ground state is not an assertion about autonomous convergence.

For a frozen periodic chain of N springs with stiffnesses A_j>0, unit masses and spacing, potential sum A_j |v_(j+1)-v_j|²/2, Bloch twist theta, D_theta the forward difference with v_N=e^(i theta)v_0. H=D*diag(A)D is Hermitian nonnegative; physical time evolution conserves kinetic plus quadratic potential energy for the corresponding real lattice. At theta=0 constant vector is the simple null mode. Gauge transform to uniform link phase theta/N; analytic perturbation at the simple eigenvalue shows first-order minimizing link differences have sum i theta times the constant amplitude. Minimizing sum A_j |d_j|² at fixed sum by weighted Cauchy-Schwarz gives d_j proportional to 1/A_j and all such corrections are realizable via periodic first-order displacement. Thus omega_1²=(theta/N)²/B+o(theta²), where B=mean(1/A_j). The frozen long-wave speed is sqrt(C_f) at unit density, or sqrt(C_f/rho) with continuum mass density rho and physical modulus. This is a clamped or separated-scale probe, not a high-frequency limit at arbitrary wavelengths and not the coupled moving-wall response.

The same compliance and mass imply equal asymptotic speed but not identical finite-frequency dispersion. Test with an actual clamped spring chain using native A=b+z² for sharp-phase samples, compared to shuffled, interleaved, power-law and uniform matched-compliance springs. Sharp samples are a probe idealization, not zero-cost continuum wall states. The power/uniform controls are generic imposed elastic materials, not necessarily reachable phase configurations. Equal compliance and density, not equal underlying mediator/gradient energies. All material parameters are deliberate controls, not fitted constants or universal claims.

## 3. Executed local certificate
Python numpy/scipy, OPENBLAS_NUM_THREADS=1. 3000 randomly sampled square identities; 81 continuum ramp configurations (3 b, 3 K, 3 L, 3 compositions); 75 Bloch eigenvalue evaluations (3 b, 5 stiffness patterns, 5 twist angles). All programmed assertions passed. Max square identity residual 3.55e-15; max direct integrated trial energy residual 2.22e-16; max compliance identity residual 5.55e-17. J matches manager exactly to printed precision. At b=.0625, matched modulus .2204634925988029; speed at theta=.02 for block/interleaved .4695328257/.4695353856; at theta=pi .3503369762/.4690753314 (about 25% lower for block); random .4394739674, power .4157540205, uniform .4694882614. All 15 cases meet relative small-twist speed tolerance 2e-4; block/interleaved differences exceed 1% of limiting speed at pi for every b. No independent resolution sweep or time-domain/experimental probe; test is an eigenvalue calculation. Known conventional elastic homogenization, not a claim to new fundamental physics. No evidence of autonomous arithmetic spectrum or universal RH law.

Replay:
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from math import sqrt
rng=np.random.default_rng(108)
max_square=max_wall=max_mod=0.; records=[]
for b in [1/64,1/16,1/8]:
 m=sqrt(b); lo=(1-sqrt(1-4*b))/2; hi=1-lo
 A=lambda z:b+z*z
 U=lambda z:(z*z-z+b)**2/(2*A(z))
 z=rng.uniform(-2,2,1000);r=rng.uniform(-3,3,1000)
 V=((b+z*z)*r*r+(z-1)**2)/2
 max_square=max(max_square,np.max(abs(V-m*r+b/2-(A(z)*(r-m/A(z))**2/2+U(z)))))
 J=quad(lambda z:sqrt(2*U(z)),lo,hi,epsabs=1e-13)[0]
 if b==1/16: print('M108 J, partial',J,quad(lambda z:sqrt(2*U(z)),.2,.8)[0])
 for K in [.25,1,4]:
  w=sqrt(K); d=hi-lo
  Bwall=quad(lambda t:1/A(lo+d*t),0,1)[0]*w
  C=2*(K*d*d/(2*w)+w*quad(lambda t:U(lo+d*t),0,1)[0])
  assert C>=2*sqrt(K)*J
  for L in [32,64,128]:
   for f in [.2,.5,.8]:
    S=m*((1-f)/A(hi)+f/A(lo))
    ell=(L*S/m-2*Bwall-(L-2*w)/A(hi))/(1/A(lo)-1/A(hi))
    assert 0<ell<L-2*w
    B=(ell/A(lo)+(L-2*w-ell)/A(hi)+2*Bwall)/L
    e=m*S-b/2+C/L
    V0=lambda z:((b+z*z)*(m/A(z))**2+(z-1)**2)/2
    en=(ell*V0(lo)+(L-2*w-ell)*V0(hi)+2*w*quad(lambda t:V0(lo+d*t),0,1)[0]+K*d*d/w)/L
    max_wall=max(max_wall,abs(en-e));max_mod=max(max_mod,abs(1/B-m/S))
    assert abs(en-e)<1e-11 and abs(1/B-m/S)<1e-11
for b in [1/64,1/16,1/8]:
 lo=(1-sqrt(1-4*b))/2;hi=1-lo; N=64
 A0,A1=b+lo*lo,b+hi*hi
 base=np.array([A0]*16+[A1]*48); eff=1/np.mean(1/base)
 patterns={'block':base,'interleave':np.tile([A0,A1,A1,A1],16),'random':rng.permutation(base),
 'power':(np.arange(1,N+1,dtype=float)/N)**.5,'uniform':np.full(N,eff)}
 patterns['power']*=eff*np.mean(1/patterns['power'])
 for kind,A in patterns.items():
  assert abs(1/np.mean(1/A)-eff)<1e-12
  speeds=[]
  for theta in [.02,.04,.2,1.,np.pi]:
   D=np.eye(N,dtype=complex)*-1
   for j in range(N-1):D[j,j+1]=1
   D[-1,0]=np.exp(1j*theta)
   H=D.conj().T@(A[:,None]*D)
   vals=eigh(H,eigvals_only=True,subset_by_index=[0,1]);assert vals[0]>0
   speeds.append(sqrt(vals[0])/(theta/N))
  assert abs(speeds[0]/sqrt(eff)-1)<2e-4
  records.append((b,kind,eff,*speeds))
for row in records:print(','.join(str(x) for x in row))
print('max square, energy, modulus residuals',max_square,max_wall,max_mod)
assert max_square<1e-11
for b in [1/64,1/16,1/8]:
 r={x[1]:x for x in records if x[0]==b}; assert abs(r['block'][-1]-r['interleave'][-1])/sqrt(r['block'][2])>.01
print('ALL ASSERTIONS PASSED; continuum trials=81, Bloch eigenvalue evaluations=75')
~~~

RESUME HERE / manager handoff: Accept M108 exact continuum landscape and wall bound as scoped; no promotion of discrete convergence. Coexistence and matched-compliance dispersion reinforce decision to retire this strain family as an arithmetic generator absent a new observable. Manager's M108 next experiment on local reversible mode multiplication should distinguish genuine temporal recurrence from folded acoustic bands and independently vary microscopic time units. No direct live dispatch; this note is the handoff. No fundamental discovery warranting notification.
