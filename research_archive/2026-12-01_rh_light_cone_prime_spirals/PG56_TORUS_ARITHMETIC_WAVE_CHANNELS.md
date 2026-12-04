# P-G56 — 2026-12-04 — arithmetic of counterpropagating wave-pair channels

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite model and exact channel count; P1/G1 OPEN. No discovery notification. This is a known sum-of-two-squares and wave-resonance mechanism, not a new fundamental law.

Preflight: root AGENTS 8db0201d, continuity 61459cfd, opening research state d5399d3e, log 65e391bc, protocol opening, PRIME_GEOMETRY opening c633efb8, manager BOARD 7472afc1 (tail M56), full PG55 f1e27009 and prior commit e9af81a6d8b22c3b0dc057295431c1534e586136. Searched main geometry, arithmetic-spectrum, certification and board records for square-torus/sum-of-squares/lattice-shell mechanisms: prior geometry mentions flat torus primitive rays as orbit-count control, not this same-shell four-wave channel count. Manager C62 is 1D FPUT cyclotomic resonance, a distinct model. Auxiliary records and full historical transcripts not exhaustively recovered. Prior PG55 is an energy saddle of prepared dark supersonic states, not prime selection; no continuation of that prepared geometry. Known background: NLS rectangle resonances and anisotropic tori, https://epubs.siam.org/doi/10.1137/25M1803309 (search excerpt only); standard Gaussian-integer factorization and sum-of-two-squares theorem. No literature novelty claim. Old project, gates, schedules and protected workflows unchanged.

## Autonomous local interaction and exact channel count

A conservative complex wave envelope on a periodic 2D domain has dimensionless Hamiltonian H=sum_k omega_k |a_k|² + g/2 average(|u|⁴), u=sum_k a_k exp(i k·x), where k is an integer pair by periodicity. Dynamics i u_t=omega(-i grad)u+g|u|²u, or its orthogonal Fourier Galerkin projection. In a dilute matter-wave realization with lengths Lx,Ly, omega physical= hbar (2pi/Lx)^2/(2m) times (kx²+r ky²), r=(Lx/Ly)². Time unit is inverse of that frequency; g absorbs the independently calibrated interaction strength and density scale. No prime, log frequency or zeta input. Norm, both momenta sum k|a_k|², and H are conserved by phase, translation and time invariance. This is nonrelativistic envelope physics, not an exact relativistic causal model.

Take incoming opposite modes k,-k, outgoing l,-l with l not equal ±k, both nonzero. Momentum conservation is automatic. For omega_k=kx²+r ky² exact four-wave resonance occurs iff omega_k=omega_l. In the square r=1 geometry the physical squared-wavenumber shell label n=kx²+ky² arises from the wave equation rather than arithmetic design. The number R2(n) of ordered signed integer vectors on shell n>0 is zero if any prime q=3 mod 4 has odd exponent, and otherwise
R2(n)=4 product_(p=1 mod 4) (v_p(n)+1).
Reason: in Z[i], a Euclidean domain, rational p=1 mod4 splits into conjugate Gaussian primes, each exponent can be distributed in e+1 ways between those factors; q=3 mod4 remains prime, so its rational exponent in a norm must be even; 2 ramifies and has fixed Gaussian exponent for prescribed norm. Four unit multipliers account for the leading 4. Opposite modes form one unordered pair, no fixed points for n>0; M=R2/2 opposite-mode pairs and M(M-1)/2 possible unordered incoming/outgoing pair-channel connections (M-1 per incoming pair when M>0). Each four-wave vertex is allowed by the local cubic equation, not just an accidental linear degeneracy. This counts exact leading-order channels, not their long-time occupation or total scattering rate. In particular primes 3 mod4 have no shell, primes 1 mod4 have 4 opposite pairs, composites can have many more (65 has 8), and 9,49 have 2. The arithmetic law concerns physical squared wavevector, not prime-factor log vectors, and provides no RH implication.

For irrational positive r, equality requires kx²=lx² and ky²=ly² separately; independent integer coefficients cannot cancel. Generic nonzero components have exactly two opposite pairs (one partner, obtained by sign flip), and axial vectors only one (no partner). Thus the rich square-shell arithmetic is lost under generic anisotropy. A radial isotropic power-law control omega_k=|k|^alpha, alpha>0, has exactly the same pair degeneracies by strict monotonicity, although the frequency scaling changes. Arithmetic of these channels is therefore determined by global geometry, not a unique frequency law. This also distinguishes the sign flip protected by coordinate reflections from the rotated/nontrivially represented square-shell degeneracy.

## Quantitative physical response

Initialize a_k=a_-k=A, a_l=B, a_-l=0, A,B positive real, k,l noncollinear. In interaction coordinates b_j=e^(i omega_j t) a_j, the only initial cubic contributions to -l are the two permutations of k,-k with conjugate l. For fixed time T and finite projection containing the three prepared modes and target, regular dependence on g gives
b_-l(T) = -i 2g A²B T exp(-i Delta T/2) sinc(Delta T/2) + O_T(g²),
Delta=2(omega_k-omega_l), sinc(x)=sin(x)/x.
(The same formula follows from Duhamel under sufficient regularity, but no uniform infinite-mode estimate is claimed here.) A measurable normalized signal is |a_-l|²/(4 g² A⁴ B² T²), tending to sinc²(Delta T/2) at fixed T as g→0. Square shell and sign-flip controls tend to one, detuned controls generally below one; exact resonance is not necessary for finite-T transfer. The first-order response is not a proof of sustained resonant energy exchange, stability or spontaneous occupation. For an experiment, calibrate dispersion and g separately, prepare the three coherent waves in a periodic box or ring-network approximation with measured momentum labels, resolve the fourth via momentum-space imaging or coherent demodulation, vary aspect ratio and hold prepared modal amplitudes fixed. Compare rotated, sign-flip, off-shell and composite-shell controls. Vary T and g independently to test weak-coupling approximation, monitor losses and boundary breaking. No fit to prime data. Real laboratory periodic conditions and isotropy remain untested.

## Executed local certificate

Python/NumPy on local sandbox, OPENBLAS_NUM_THREADS=1. Exhaustive integer-shell count through 20,000: 5,258 represented. All 20,000 exact factorization/count assertions passed. R2 examples 3:0,5:8,9:4,13:8,25:12,49:4,65:16,325:24,1105:32. Executed 81 autonomous nonlinear Galerkin trajectories (9 mode pairs incl 3 seeded random noncollinear off-shell pairs, three dispersions, two couplings and timestep refinement). Cutoff K=10, FFT grid 48; cubic aliasing into retained band excluded because 48>4K. T=1, A=.7, B=.4, g=.002,.001; dt=.005 and .0025. Max absolute conservation drift over norm, two momenta and H: 4.41389147454e-11; max refined complex b_-l/g change 8.52743745330e-9; max complex scaled first-order discrepancy at g=.001: .000745112291, g=.002: .001489706571. At square n=65 (k=(1,8),l=(4,7)), |b_-l|/g=.3919786885, at r=sqrt(2) .00443667868, and at isotropic alpha=1.5 .3918965727 (prediction .392 for both isotropic cases, .00441165455 anisotropic). Sign-flip case (1,2)->(1,-2) stayed .39194 under anisotropy. n=25 square (3,4)->(0,5) .3919786885, anisotropic .05820861234. All assertions passed. No fitted parameters; material and initial conditions investigator-selected. Timestep convergence tested, no independent UV/continuum convergence or long-time weak-nonlinearity limit. No rigorous roundoff bound. Power-law model is a dispersion control, not a local quadratic microscopic kinetic Hamiltonian. No prime-log law, RH-related critical exponent or spontaneous geometry selection. Independent audit and laboratory validation outstanding.

Exact executed reproduction (save as pg56.py):
~~~python
import numpy as np
from collections import Counter
from math import isqrt
rng=np.random.default_rng(561204)
def factors(n):
 d=2;f={}
 while d*d<=n:
  while n%d==0:f[d]=f.get(d,0)+1;n//=d
  d+=1
 if n>1:f[n]=f.get(n,0)+1
 return f
R=20000; r=Counter(x*x+y*y for x in range(-isqrt(R),isqrt(R)+1) for y in range(-isqrt(R),isqrt(R)+1) if 0<x*x+y*y<=R)
for n in range(1,R+1):
 f=factors(n);p=0 if any(q%4==3 and e%2 for q,e in f.items()) else 4*np.prod([e+1 for q,e in f.items() if q%4==1],dtype=int)
 assert r[n]==p
print('shells',R,'representable',sum(v>0 for v in r.values()),'examples',[(n,r[n]) for n in [3,5,9,13,25,49,65,325,1105]])

def trial(k,l,ratio,alpha,g,dt,K=10,T=1.):
 N=4*K+8;j=np.fft.fftfreq(N)*N; x,y=np.meshgrid(j,j,indexing='ij');mask=(abs(x)<=K)&(abs(y)<=K)
 om=(x*x+ratio*y*y)**(alpha/2);a=np.zeros((N,N),complex);idx=lambda p:tuple(int(q)%N for q in p);neg=lambda p:tuple(-q for q in p)
 a[idx(k)]=.7;a[idx(neg(k))]=.7;a[idx(l)]=.4;target=idx(neg(l));assert a[target]==0
 def phys(a):return np.fft.ifft2(a)*N*N
 def obs(a):
  w=abs(a)**2;return np.array([w.sum(),(w*x).sum(),(w*y).sum(),(w*om).sum()+g/2*np.mean(abs(phys(a))**4)])
 def rhs(a,t):
  z=phys(a*np.exp(-1j*om*t));return -1j*g*np.exp(1j*om*t)*mask*np.fft.fft2(abs(z)**2*z)/(N*N)
 initial=obs(a);err=0.
 for i in range(round(T/dt)):
  t=i*dt;b=rhs(a,t);c=rhs(a+dt*b/2,t+dt/2);d=rhs(a+dt*c/2,t+dt/2);e=rhs(a+dt*d,t+dt);a+=dt*(b+2*c+2*d+e)/6
  err=max(err,np.max(abs(obs(a*np.exp(-1j*om*(t+dt)))-initial)))
 delta=2*(om[idx(k)]-om[idx(l)]);pred=-1j*2*.7**2*.4*T*np.exp(-1j*delta*T/2)*np.sinc(delta*T/(2*np.pi));z=a[target]/g
 return z,pred,err
cases=[((1,2),(2,1)),((1,2),(1,-2)),((1,8),(4,7)),((3,4),(0,5)),((2,3),(3,2)),((1,2),(2,3))]
for _ in range(3):
 while True:
  k,l=rng.integers(1,5,(2,2))
  if k[0]*l[1]!=k[1]*l[0] and k@k!=l@l:break
 cases.append((tuple(k),tuple(l)))
maxcons=0.;maxref=0.;maxweak=0.;maxcoarse=0.;rows=[]
for k,l in cases:
 for ratio,alpha in [(1.,2.),(np.sqrt(2),2.),(1.,1.5)]:
  z0,p,e0=trial(k,l,ratio,alpha,.002,.005);z,p,e=trial(k,l,ratio,alpha,.001,.005);zr,_,er=trial(k,l,ratio,alpha,.001,.0025)
  maxcons=max(maxcons,e0,e,er);maxref=max(maxref,abs(z-zr));maxweak=max(maxweak,abs(zr-p));maxcoarse=max(maxcoarse,abs(z0-p));rows.append((k,l,ratio,alpha,abs(zr),abs(p)))
  assert abs(zr-p)<.003 and abs(z-zr)<.0004 and max(e0,e,er)<1e-8
print('trajectories',len(rows)*3,'max conservation drift',maxcons,'max step difference scaled',maxref,'max first order error fine g',maxweak,'coarse g',maxcoarse)
for row in rows:print(row)
print('PASS')
~~~

## Manager handoff / RESUME HERE

This is physically generated integer arithmetic (Gaussian norm) and an independently measurable nonlinear vertex, but known geometry-dependent resonance physics. Do not promote to a prime-log law. Exact result is channel count, not dynamically selected prime population. Next distinct question: whether a finite-wave-network model with local interactions can dynamically select a multiplicative composition of mode labels rather than merely reflecting an imposed lattice. Avoid duplicating C62 and prior topology/phase-slip work. If none emerges, test a precise candidate against a generic geometry without arithmetic encoding. No notification; prior work untouched.
