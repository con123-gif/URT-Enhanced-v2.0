# P-G57 — 2026-12-04 — collision invariants and failure of multiplicative shell composition

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated resonant model; P1/G1 OPEN. No discovery notification. This is a narrow obstruction, not universal falsification of RH as physics.

Preflight: root AGENTS 8db0201d, continuity 61459cfd, state d5399d3e, log 65e391bc, protocol ca67d897, BOARD 10d97b0b (M57, not edited), PRIME_GEOMETRY c633efb8, ARITHMETIC_SPECTRUM e3034a7c, CRITICAL_THRESHOLD 64f1e0be, and PG56 blob 6c22cf13 at commit c38bde18ad1b6e37221570742d65d0a818289c22. The latter gives opposite-pair same-shell channels, not the cross-shell collision-invariant classification below. Recovered dated conversation summaries: earlier Dec 1/2 local interactions conserve additive mode momentum and do not generically conserve multiplicative labels; specially supplied log dispersion / six-wave resonance models had conditional exponent-charge conservation and leakage under full dynamics. Nov 23 additive splitting invalidated simple prime protection. No earlier exact rectangle-invariant classification found in these retrieved summaries; full transcripts and auxiliary archives not exhaustively recovered. The manager's separate open-channel traction lane is not overwritten; this extends PG56 within the user-assigned prime geometry question. Known background: Colliander et al., Invent. Math. 181 (2010), https://doi.org/10.1007/s00222-010-0242-2, resonant frequency transfer for cubic NLS on T². No literature-priority claim for standard collision invariants. No previous research, workflows, gates or schedules altered.

## Exact classification

Use the PG56 autonomous conservative cubic NLS, i u_t = -Delta u + g |u|²u, on a square torus (dimensionless coordinates period 2pi, frequency unit hbar (2pi/L)^2/(2m), time inverse of that unit). Its Hamiltonian is sum |k|²|a_k|² + g/2 mean |u|⁴. The weak-coupling resonant normal form in slow time s=g t retains quartets satisfying k1+k2=k3+k4 and |k1|²+|k2|²=|k3|²+|k4|². These are exactly (possibly degenerate) rectangles: k1=k, k2=k+u+v, k3=k+u, k4=k+v, u·v=0. Local nonlinearity supplies each such vertex with nonzero coefficient; primes and logarithms are absent from the dynamics.

Theorem: Every real diagonal population invariant Q_f=sum_(k in Z²) f(k)|b_k|² of this full resonant interaction, in the sense of vanishing derivative for every finitely supported initial amplitude, is exactly f(x,y)=A+B x+C y+D(x²+y²). The usual four invariants are action, two momenta and quadratic linear energy. This theorem concerns this dispersion and all lattice rectangles, not arbitrary dispersions, finite restricted resonance graphs, nondiagonal observables or all possible physical systems.

Proof: vanishing Poisson bracket as a polynomial in complex amplitudes requires f(k1)+f(k2)=f(k3)+f(k4) for each distinct resonant quartet. Necessity follows by isolating its four distinct mode amplitudes and varying their relative phase: the coefficient of the monomial b1 b2 conj(b3 b4) in the derivative is proportional to this weight difference, and other distinct monomials cannot cancel it identically. Sufficiency follows termwise by the same bracket. For axis unit rectangles this condition is the zero mixed finite difference; by telescoping on Z², f(x,y)=G(x)+H(y), taking G(x)=f(x,0), H(y)=f(0,y)-f(0,0). Now use u=(1,1), v=(1,-1), which are orthogonal. The collision equality reduces to G(x+2)-2G(x+1)+G(x)=H(y+1)-2H(y)+H(y-1) for every x,y. Since the sides depend on independent coordinates they equal a constant c. Solving both discrete second-difference recurrences gives the stated quadratic form with D=c/2. Conversely each such form satisfies every rectangle equality. No finite-grid inference, fitted coefficient or number-theoretic premise.

For physical shell n=|k|²>0, the proposed arithmetic time weight T(n)=log n, the individual exponent weight X_p(n)=v_p(n) log p, and the normalized or unnormalized cone defect are not generically collision invariants (extend any weight at k=0 separately, e.g. zero). The explicit resonance (1,1)+(2,2) -> (2,1)+(1,2) has shell labels (2,8)->(5,5). Additive shell sum is 10 on both sides, product 16 vs 25; total exponent in p=2 changes from 4 to 0, p=5 changes from 0 to 2, although energy and momentum are conserved. This is directly incompatible with a universal interpretation of these shell exponent coordinates as conserved physical momenta for this model. General rectangle: let A=n3-n1, B=n4-n1, so n2=n1+A+B; n3 n4-n1 n2=A B. Product conservation is possible only when A=0 or B=0, i.e. unchanged multiset of shell labels. Thus simultaneous additive shell conservation and multiplicative shell conservation forbids *all* genuine two-to-two shell redistribution, even when the actual local physical interaction permits it. The defect D(n) also fails: (5,18)->(13,10) is resonant, and D(18)=4 log2 log3 differs from D(10)=2 log2 log5, while 5 and 13 have zero defect. This example uses k=(1,2), u=(2,0), v=(0,1). Not a claim about prime powers of any other physical variable.

## Measurable slow-time transfer

A four-vertex rectangle is closed under the resonant cubic equation: any three distinct vertices making a right angle give the remaining corner; repeated vertices give trivial interactions. In the isolated resonant quartet the ODE is i db_i/ds=(2J-|b_i|²)b_i+2 b_k b_l conj(b_j) where j is the same-diagonal partner and k,l are opposite diagonal; J=sum |b_i|². With b4(0)=0, a nonzero three-mode preparation generates b4 and has exact equal population transfer I(s)=|b4|², with changes (-I,-I,+I,+I) relative to the initial state. Therefore the measurable log-shell observable changes by I log(n3 n4/(n1 n2)), even though action, momentum and quadratic energy are preserved. For sufficiently small s, I=4 |b1(0)b2(0)b3(0)|² s²+O(s³), independently of prime labels. Finite Galerkin averaging at fixed slow time: the interaction-coordinate ODE is a finite sum of resonant polynomial terms and exp(i Delta s/g) times nonresonant ones; integrate the latter by parts (finite nonzero detunings, bounded amplitudes and slow derivatives on fixed interval from action conservation), then Gronwall gives O(g) difference in amplitudes. Constants depend on cutoff, detunings and slow-time horizon; no uniform PDE limit claimed.

Experiment: calibrate periodic matter-wave geometry, mass, coupling and dispersion, prepare the three distinct Fourier modes, resolve all momentum occupations, and measure log-shell and energy changes independently. Vary g and observation time at fixed slow time, independently vary anisotropy and dispersion. For the rectangle aligned to axes, quadratic anisotropy preserves the resonance; for tilted rectangles generic anisotropy removes it. For nonquadratic radial power controls detuning is nonzero in the tested cases, but other resonant leakage can occur; finite-time transfer does not require exact resonance. Neither prime population nor logarithmic spectrum was selected. The log observable is an observer-defined diagnostic, not the actual energy. This is nonrelativistic envelope dynamics, not a causal spacetime reconstruction. No laboratory measurement.

## Executed local certificate

Python/NumPy/SciPy local sandbox, OPENBLAS_NUM_THREADS=1. Five rectangles (three specified and two seeded randomized geometries deliberately selected to have nonzero shells and unequal products); randomized initial phases, not an unbiased survey or phase ensemble. Four dispersions: quadratic isotropic, quadratic anisotropic r=sqrt(2), isotropic alpha=1.5 and 1.0. Finite Galerkin K=5, FFT grid 24>4K (no cubic alias into retained band), slow time .3, g=.1,.05, dt=.01 and refined .005. 60 full Galerkin trajectories plus five resonant-reference integrations. Initial exploratory alpha=3 control failed the conservation assertion at chosen timestep; replaced with alpha=1, not claiming a result for alpha=3. All final assertions passed. Max absolute drift across action, momenta and Hamiltonian 1.950350991819505e-10; max fine-step difference in occupations, leakage or log diagnostic 1.212807632100521e-11; max discrepancy from resonant quartet at g=.05 across those exact-resonance cases (occupation or log change) .0009623238189653549. Reference I=.01016981282744 for common amplitudes (.7,.6,.4,0). For (2,8)->(5,5), reference delta log=.00453865630103, measured .00410993682476, target occupancy .00920948763714 (g=.05); nonrectangle leakage .00006484791931. Tilted (5,17)->(13,9): isotropic target .00966380733792, anisotropic target .000416023722875 (detuning -.828427124746), reference .01016981282744. At (2,8)->(5,5), alpha=1.5 target .00592819055398, log change .00076080131004, leakage .00605779425377; alpha=1 target .00630584915607, log change -.000458364077117, leakage .0324839124855. Power controls show finite-time leakage can dominate the log diagnostic; no universal suppression claimed. No UV convergence, rigorous roundoff enclosure, laboratory validation, full PDE averaging or independent replay. Prepared rectangle geometry, control parameters and finite cutoff are investigator choices. No fitted constants.

Exact executed final script (save as pg57.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(571204)
# Mode labels generated by wavevectors; no arithmetic used in dynamics.
rects=[((1,1),(1,0),(0,1)),((1,2),(2,0),(0,1)),((2,1),(1,1),(1,-1))]
for _ in range(2):
 while True:
  k=tuple(rng.integers(-2,3,2)); u=tuple(rng.integers(-1,2,2));v=(-u[1],u[0])
  if u==(0,0):continue
  p=np.array([k,np.add(np.add(k,u),v),np.add(k,u),np.add(k,v)]);n=np.sum(p*p,axis=1)
  if min(n)>0 and n[0]*n[1]!=n[2]*n[3] and np.max(abs(p))<=4:break
 rects.append((k,u,v))

def reference(a0,S=.3):
 def rhs(t,a):
  w=abs(a)**2; out=(2*w.sum()-w)*a
  for i,j,k,l in [(0,1,2,3),(1,0,2,3),(2,3,0,1),(3,2,0,1)]:out[i]+=2*a[k]*a[l]*a[j].conj()
  return -1j*out
 return solve_ivp(rhs,(0,S),a0,rtol=1e-11,atol=1e-13).y[:,-1]

def trial(p,a0,ratio,alpha,g,dt,K=5,S=.3):
 N=4*K+4;j=np.fft.fftfreq(N)*N;x,y=np.meshgrid(j,j,indexing='ij');mask=(abs(x)<=K)&(abs(y)<=K)
 n=x*x+y*y; wlog=np.log(np.maximum(n,1));om=(x*x+ratio*y*y)**(alpha/2)
 idx=tuple((p%N).T);a=np.zeros((N,N),complex);a[idx]=a0
 def phys(a):return np.fft.ifft2(a)*N*N
 def obs(a):
  w=abs(a)**2;return np.array([w.sum(),(w*x).sum(),(w*y).sum(),(w*om).sum()+g/2*np.mean(abs(phys(a))**4),(w*wlog).sum()])
 def rhs(a,t):
  z=phys(a*np.exp(-1j*om*t));return -1j*g*np.exp(1j*om*t)*mask*np.fft.fft2(abs(z)**2*z)/(N*N)
 ini=obs(a);err=0.;T=S/g;steps=round(T/dt);dt=T/steps
 for i in range(steps):
  t=i*dt;b=rhs(a,t);c=rhs(a+dt*b/2,t+dt/2);d=rhs(a+dt*c/2,t+dt/2);e=rhs(a+dt*d,t+dt);a+=dt*(b+2*c+2*d+e)/6
  if i%20==0 or i==steps-1:err=max(err,np.max(abs(obs(a*np.exp(-1j*om*(t+dt)))[:4]-ini[:4])))
 w=abs(a)**2;quad=w[idx];leak=max(0,w.sum()-quad.sum());delta=obs(a*np.exp(-1j*om*T))[4]-ini[4]
 return quad,leak,delta,err
maxcons=0.;maxref=0.;maxerr=0.;rows=[]
for case,(k,u,v) in enumerate(rects):
 p=np.array([k,np.add(np.add(k,u),v),np.add(k,u),np.add(k,v)]);n=np.sum(p*p,axis=1)
 assert n[0]+n[1]==n[2]+n[3] and n[0]*n[1]!=n[2]*n[3]
 a0=np.array([.7,.6,.4,0.],complex)*np.exp(1j*rng.uniform(0,2*np.pi,4)); ar=reference(a0);wr=abs(ar)**2;w0=abs(a0)**2;I=wr[3];dlog=np.log(n[2]*n[3]/(n[0]*n[1]));assert np.max(abs(wr-w0-I*np.array([-1,-1,1,1])))<1e-10
 for ratio,alpha in [(1.,2.),(np.sqrt(2),2.),(1.,1.5),(1.,1.)]:
  q,l,d,e=trial(p,a0,ratio,alpha,.1,.01);q2,l2,d2,e2=trial(p,a0,ratio,alpha,.05,.01);q3,l3,d3,e3=trial(p,a0,ratio,alpha,.05,.005)
  maxcons=max(maxcons,e,e2,e3);maxref=max(maxref,np.max(abs(q2-q3)),abs(d2-d3),abs(l2-l3));assert max(e,e2,e3)<3e-6, (case,ratio,alpha,e,e2,e3)
  om=(p[:,0]**2+ratio*p[:,1]**2)**(alpha/2);det=om[0]+om[1]-om[2]-om[3]
  if abs(det)<1e-10:
   maxerr=max(maxerr,np.max(abs(q3-wr)),abs(d3-I*dlog));assert abs(d3-I*dlog)<.02 and abs(q3[3]-I)<.01
  rows.append((case,n.tolist(),ratio,alpha,det,I,I*dlog,q[3],q3[3],d3,l3))
for row in rows:print(row)
print('trajectories',len(rows)*3,'max conservation drift',maxcons,'max refinement discrepancy',maxref,'max resonant population/log discrepancy',maxerr)
assert maxref<3e-6
print('PASS')
~~~

## Manager handoff / RESUME HERE

PG56 same-shell channel degeneracies do not produce a multiplicative conserved geometry; PG57 gives a complete diagonal-invariant classification for the actual cross-shell quadratic resonant dynamics, and a measured finite-Galerkin transfer counterexample. No major new physical discovery or broad decisive falsification. Independently audit the polynomial necessity and lattice difference argument, retain known NLS background. Next investigate a genuinely different microscopic conserved quantity or dynamic geometry, e.g. a local field with intrinsic multiplicative composition of winding or transfer maps, first check overlap with earlier six-wave, braid, geodesic and holonomy notes. Do not return to imposed log dispersion or repeat generic rectangle scans. No CI replay or separate registry change; user-directed separate project. No routine notification.
