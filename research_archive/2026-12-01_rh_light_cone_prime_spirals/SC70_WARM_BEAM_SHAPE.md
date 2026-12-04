# SC70 — Warm reciprocal wave: matched energy distributions can have opposite linear stability
2026-12-04. Spiral Computation lane. Scoped analytic result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; numerical execution local; independent audit pending; P1/G1 OPEN. No substantial new fundamental physical discovery; no user notification requested.

Preflight: root AGENTS, continuity, research state, research protocol/log (relevant excerpts), BOARD (M67 tail), owned SPIRAL_COMPUTATION main file and SC69 verified commit dfd123867dba200edb7acf2d194c9a79fe889cf5 (SC69_RECIPROCAL_MOBILE_WAVE.md). Board is stale with respect to some auxiliary specialist notes; no competing edits. Targeted historical conversation retrieval found no prior matched-variance warm reciprocal beam result; recovered related Dec 2 sine-Gordon incoming-velocity dependence and Dec 4 higher-order phase correlations, plus Nov 30 arithmetic-seeded resonator results (raw receipts unavailable). These do not certify the present calculation. No comprehensive historical recovery. This extends SC69 cold-beam criterion to warm distributions, and is distinct from manager expanding ring work. Established related single-wave/waterbag dynamics: Marinov and Tzenov, Phys. Plasmas 18, 032305 (2011), https://doi.org/10.1063/1.3562878 (abstract checked; not a literature novelty claim). No old gate/workflow edits or CI registration; no CI execution claimed.

## Exact model and physical prediction

Reuse SC69's canonical reciprocal oscillator-particle Hamiltonian, one positive k=1 mode, in units t0, E0=mR²/t0², action E0*t0. Let omega>0 be the laboratory wave frequency in dimensionless units. Work in its resonant comoving frame v0=omega, with relative position y, velocity u, normalized field b and calibrated coupling g>0. Equations:
ydot=u; udot=-g Im(b exp(i y)); bdot=i g <exp(-i y)>.
Angular frequencies in units 1/t0, u in units 1/t0 (angular velocity); physical speed R u/t0. Laboratory H/N=< (u+omega)^2 >/2+omega |b|²/2-g Re(b <exp(i y)>); J/N=<u+omega>+|b|²/2. Both are exactly conserved in this ideal model. For positive weights the same cancellation applies. There is no pump. A uniform phase population at each velocity with b=0 is an exact equilibrium in the rotating frame. The initial kinetic energy and momentum are fixed by the mean and variance of the velocity law.

For a velocity u, linearize its uniform phase grid: displacement mode C_u=<delta y exp(-i(theta+u t))>_theta. Then (d/dt+i u)^2 C_u=i g b/2, bdot=g integral C_u f(u)du. With b proportional exp(-i X t), Im X>0, the genuine upper-half-plane dispersion is
X=A J_f(X), A=g²/2, J_f(X)=integral f(u)/(X-u)^2 du.
No analytic continuation is necessary for growing modes. For initially unperturbed particles and b(0)=b0, independent Volterra response is bdot=i A integral_0^t tau Phi_f(tau)b(t-tau) d tau, Phi_f(tau)=integral f(u) exp(-i u tau)du.

Compare two even normalized distributions of exactly the same mean 0 and variance a²:
(1) uniform waterbag f_B=1/(2 sqrt(3) a) for |u|<=sqrt(3)a, zero otherwise.
(2) smooth power-law f_P=2a³/[pi(u²+a²)^2] (finite variance, divergent fourth moment). Both are investigator-chosen independently of arithmetic; same density, momentum, kinetic energy, initial wave amplitude and g, omega.
Waterbag: J_B=1/(X²-3a²); X³-3a²X-A=0. Discriminant 108a^6-27A². For 0<A<2a³ no exponential wave eigenmode, and the field-only initial perturbation has bounded exact Volterra response (three distinct real roots). For A>2a³ there is a conjugate pair, one growing. Equality is a double root, not claimed bounded.
Power-law: the Cauchy transform of a Lorentzian a/[pi(u²+a²)] is 1/(X+ia) in Im X>0, by residue integration. Since f_P=f_L-a partial_a f_L, the Cauchy transform becomes (X+2ia)/(X+ia)^2; its negative X derivative is J_P=(X+3ia)/(X+ia)^3. Dispersion polynomial X(X+ia)^3-A(X+3ia)=0. Near A=0, the simple root at X=0 continues analytically by the implicit function theorem:
X=-3A/a²+24i A²/a^5+O(A³) for fixed a>0.
Thus it lies in the upper half-plane for small positive A; other roots approach -ia. On the real axis Im J_P(x)=-8a³ x/(x²+a²)^3, vanishing only at x=0, but x=0 cannot solve X=A J_P(X) for A>0. Polynomial roots vary continuously as a multiset; none can cross the real axis or escape to infinity on any compact interval of A. Therefore exactly one growing root (counted with multiplicity) exists for every A>0. Lower-half-plane polynomial roots are not asserted genuine eigenmodes of the original integral; they are poles of the continued field response. The upper root is genuine; its growing field response has nonzero residue because the Volterra transfer numerator has zeros only at X=-ia, not at the upper root. For A=0 the seed is constant in this rotating frame.
Consequently there is NO universal temperature/kinetic-energy stability threshold for this family: at identical conserved H and J and equal a, one distribution has bounded field response and the other grows, for every 0<A<2a³. Full linear distribution shape is a discriminating observable. This does not rule out universal laws in other physical models or prove anything about RH. The dimensionless ratio A/a³ changes continuously; no half exponent or logarithmic arithmetic mode forced by it. No prime/zeta data input.

Independent time response: Phi_B=sin(sqrt(3)a t)/(sqrt(3)a t). Set q''+3a²q=b, initially q=q'=0, bdot=i A q. For the tail Phi_P=(1+a t)exp(-a t), t>=0. Cascade L1'=b-a L1, L2'=L1-a L2, L3'=L2-a L3, all initially zero; bdot=i A(L2+2a L3). Both follow from exact convolution kernels and are integrated by matrix exponential, independently from the weighted nonlinear particles.

## Executed local numerical experiment
Python NumPy/SciPy in container, OPENBLAS_NUM_THREADS=1. A=.5, omega=2, b0=1e-7, 24 dimensionless time, widths a=1/phi,1,phi. Particle velocities discretized by quiet weighted quadrature; eight equally spaced phases per velocity. Waterbag midpoint velocities rescaled to exact variance. Tail u=a tan(theta), theta uniformly spaced midpoint in (-pi/2,pi/2), weights 2 cos²(theta)/m. Both finite quadratures have normalized weight, zero mean and exact variance within 1e-12. Tail quadrature has finite maximum velocity and approximates the unbounded continuum; this is not a relativistic model. Exact coupling substep (positions fixed, field changes linearly, momenta kicked by time-averaged field), symmetric half-drift splits. Eight phases per group ensure exact initial homogeneous k=1 mode, not random shot noise. Phase-random controls shift each entire group independently and randomize seed phase, preserving velocity law and initial homogeneity.
30 root calculations (two laws × 3 widths × 5 couplings), upper roots checked by independent real-axis quadrature (max transform absolute discrepancy 1.2943260164071974e-10; max dispersion residual 6.471697758278699e-13). One SciPy quadrature roundoff warning (requested tolerance may not be achieved); no certified quadrature error claimed.
20 nonlinear runs, each compared with its own independent matrix-exponential field response: 12 deterministic (2 laws × 3 widths × 2 velocity/time resolutions), 6 randomized registry/seed, 2 zero-coupling. At fine resolution m=192, dt=.01, sampled max amplification |b|/|b0|:
a=.61803398875: waterbag 32.41402205, tail 116172.16804937; continuum reference 32.45801444, 116177.27503638.
a=1: waterbag 1.11961725, tail 5256.33761852; continuum reference 1.11957356, 5256.46412310.
a=1.61803398875: waterbag 1.02391425, tail 73.99641487; continuum reference 1.02367356, 73.99985315.
At a=1, A=.5, growing tail X=-.41362079+.38471384i (dimensionless), waterbag roots 1.81003793,-1.64178353,-.16825440 all real. Random registry at a=1 gave tail gains 5256.33762466,5256.33760236,5256.33762644, waterbag 1.11961725,1.11961723,1.11961725. These are controls, not random population statistics. Zero coupling gain 1 in both. Largest sampled absolute laboratory energy error 2.5889463906025867e-9 (max relative error not calculated); largest momentum error 4.440892098500626e-16. Largest complex field discrepancy normalized by peak reference amplitude .005650615456915486 coarse, .0014143456600876475 fine. All six paired refinements reduced discrepancy. Separate executed post-run assertions checked error <.006 for every run, the fine/coarse improvement, matched-variance contrast and both zero-coupling gains. No extrapolation from finite discretization to asymptotic stability: analytic result concerns continuum linearized field. Individual finite cold-beam quadratures may have spurious long-time modes. No fitted constants, no data from primes or zeta. The selected widths include golden and non-golden; changing width changes energy, so the meaningful comparison is at each matched width, not an assertion of golden preference.

Physical discriminator: prepare two uniform-phase beams with separately measured equal density, drift, velocity variance and weak wave seed, one with a nearly flat bounded velocity profile and one smooth centrally peaked distribution with measured tails. Independently calibrate g and omega. Measure field amplitude, phase, growth rate, bunching and total momentum/energy through the linear regime. For the ideal laws, at A/a³=.5 the waterbag has no exponentially growing field eigenmode, while the power-tail has exponential rate .38471384*a when scaled to the same dimensionless ratio. Realizable finite-speed distributions, collisions, multidimensional fields, mode leakage, background medium and nonlinear saturation can modify this prediction; laboratory validation and independent audit outstanding. This is a scoped counterexample to a conserved-energy-only critical threshold, related to established kinetic instability physics, not a novel fundamental law.

## Executed source (save as sc70.py)
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from math import pi
rng=np.random.default_rng(701204)
phi=(1+np.sqrt(5))/2
A=.5; g=np.sqrt(2*A); omega=2.; T=24.; seed=1e-7

def roots(kind,a,A):
 if kind=='bag':return np.roots([1,0,-3*a*a,-A])
 return np.roots([1,3j*a,-3*a*a,-1j*a**3-A,-3j*a*A])
def reference(kind,a,t,A):
 if kind=='bag':
  M=np.array([[0,1j*A,0],[0,0,1],[1,-3*a*a,0]],complex)
 else:
  M=np.array([[0,0,1j*A,2j*A*a],[1,-a,0,0],[0,1,-a,0],[0,0,1,-a]],complex)
 return np.array([expm(M*s)[0,0] for s in t])
def quadrature(kind,a,m):
 if kind=='bag':
  u=(2*(np.arange(m)+.5)/m-1)*np.sqrt(3)*a; w=np.full(m,1/m);u*=a/np.sqrt(w@(u*u))
 else:
  theta=pi*((np.arange(m)+.5)/m-.5);u=a*np.tan(theta);w=2*np.cos(theta)**2/m
 assert abs(w.sum()-1)<1e-14 and abs(w@u)<1e-13 and abs(w@(u*u)-a*a)<1e-12
 return u,w

def run(kind,a,m,dt,random=False,A=.5):
 g=np.sqrt(2*A); u,w=quadrature(kind,a,m); phases=8
 shift=rng.uniform(0,2*pi,m) if random else np.zeros(m); phase=rng.uniform(0,2*pi) if random else 0.
 x=(shift[:,None]+2*pi*np.arange(phases)/phases).ravel(); p=np.repeat(u,phases);w=np.repeat(w/phases,phases)
 b=seed*np.exp(1j*phase); init=b
 def energy():
  rho=w@np.exp(-1j*x); I=abs(b)**2/2; v=p+omega
  return w@(v*v)/2+omega*I-g*np.real(b*rho.conjugate()), w@v+I
 H0,J0=energy();errH=errJ=0.;ts=[0.];Bs=[b];steps=round(T/dt);stride=round(.2/dt)
 for i in range(1,steps+1):
  x+=.5*dt*p; e=np.exp(1j*x);db=1j*g*(w@e.conjugate());p-=dt*g*np.imag((b+.5*dt*db)*e);b+=dt*db;x+=.5*dt*p
  if i%stride==0 or i==steps:
   H,J=energy();errH=max(errH,abs(H-H0));errJ=max(errJ,abs(J-J0));ts.append(i*dt);Bs.append(b)
 ref=reference(kind,a,np.array(ts),A)*init; B=np.array(Bs); err=max(abs(B-ref))/max(abs(ref)); gain=max(abs(B))/seed; theory=max(abs(ref))/seed
 assert errH<1e-5 and errJ<1e-10,(kind,a,errH,errJ)
 return dict(kind=kind,a=a,m=m,dt=dt,random=random,A=A,gain=gain,theory=theory,error=err,errH=errH,errJ=errJ,final=abs(B[-1])/seed)

if __name__=='__main__':
 maxq=0.;maxres=0
 for a in [1/phi,1.,phi]:
  for A0 in [.005,.05,.5,1.,3.]:
   for kind in ['bag','tail']:
    r=roots(kind,a,A0); x=r[np.argmax(r.imag)]
    if kind=='bag':assert (max(r.imag)>1e-7)==(A0>2*a**3)
    else:assert sum(r.imag>0)==1
    if x.imag>1e-7:
     if kind=='bag':
      fun=lambda u:1/(2*np.sqrt(3)*a)/(x-u)**2; lo,hi=-np.sqrt(3)*a,np.sqrt(3)*a; J=1/(x*x-3*a*a)
     else:
      fun=lambda u:2*a**3/(pi*(u*u+a*a)**2)/(x-u)**2;lo,hi=-np.inf,np.inf;J=(x+3j*a)/(x+1j*a)**3
     q=quad(lambda u:fun(u).real,lo,hi,epsabs=1e-10,limit=400)[0]+1j*quad(lambda u:fun(u).imag,lo,hi,epsabs=1e-10,limit=400)[0]
     maxq=max(maxq,abs(q-J));maxres=max(maxres,abs(x-A0*q));assert abs(q-J)<2e-7 and abs(x-A0*q)<2e-7
 print('quadrature',maxq,maxres,flush=True)
 rows=[]
 for a in [1/phi,1.,phi]:
  for kind in ['bag','tail']:
   for m,dt in [(96,.02),(192,.01)]:
    r=run(kind,a,m,dt);rows.append(r);print(r,flush=True)
 for kind in ['bag','tail']:
  for j in range(3):
   r=run(kind,1.,192,.01,True);rows.append(r);print(r,flush=True)
  r=run(kind,1.,192,.01,False,0.);rows.append(r);print(r,flush=True)
 import json
 with open('sc70_receipt.json','w') as f:json.dump(dict(rows=rows,maxq=maxq,maxres=maxres),f,indent=2)
~~~
Separate post-run checks actually executed on receipt (omitting a redundant no-op assertion):
~~~python
import json
r=json.load(open('sc70_receipt.json')); a=r['rows']
print(len(a), max(x['errH'] for x in a),max(x['errJ'] for x in a),max(x['error'] for x in a))
assert all(x['error']<.006 for x in a)
for i in range(0,12,2):
 print(a[i]['kind'],a[i]['a'],a[i]['error'],a[i+1]['error']);assert a[i+1]['error']<a[i]['error']
assert a[5]['gain']<1.2 and a[7]['gain']>5000
assert all(x['gain']==1 for x in a if x['A']==0)
~~~

RESUME HERE / manager handoff: independently audit the sign of J_f, rational Cauchy transform, root crossing and matched invariants, including continuum vs finite particle caveat. SC70 retires kinetic-energy-only threshold selection for this reciprocal model. Next investigate a genuinely distinct microscopic mechanism: autonomous mode mixing with conserved action and a physically specified scale-dependent transport geometry, rather than more warm-beam distribution sweeps. Check peer overlap first. No arithmetic hierarchy, no RH proof, no laboratory result.
