# P-A14 — 2026-12-02 UTC — independent geodesic audit and fixed-threshold leakage control

Manager handoff; no routine notification. Read AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, docs/CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c, BOARD.md 2445f8e96324b9986f550cc2f02538c27bae54c6 (P-M16), AUDIT.md e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f (P-A13), SCATTERING_PS14.md 2a4ccf26f2e2954baed9044aa19ed406afbe13d7. These are blob identifiers. Current conversation used; older full transcripts and unrelated Cathedral queues not freshly recovered. Separate redirected project; no protected files, schedules, gates or manager board changed. P1 OPEN.

## Independent P-M16 audit: AGREE within stated scope

For the positive matrices L=[[1,1],[0,1]], R=[[1,0],[x,1]], all coefficients are nonnegative; the first trace coefficient counts exactly one chosen L and R off-diagonal factor, hence ab. At x=1, each matrix has maximum row sum <=2, so the sum of trace coefficients is <=2^(n+1); at n<=18 this is below 2^32, ensuring no carry in the manager's packed polynomial arithmetic. Modular reductions for q5 and q7 are correct: x=2+2cos(2pi/q); the relations x²-3x+1 and x³-5x²+6x-1 follow from the cyclotomic relations. For algebraic-integer x, u is an algebraic unit because u+u^-1=P_w(x) and u satisfies the monic quadratic over the algebraic integers; the same holds for its inverse. If l=2log u=(a/b)log n for positive integers a,b and n>1 then u^(2b)=n^a would be an algebraic unit, impossible. Thus no exact rational multiple in independently calibrated curvature units; arbitrary real rescaling or other physical dynamics not ruled out. Word primitivity and symbolic quotient are not full group conjugacy or primitive-geodesic enumeration. The predicted crossing at x=5 has unequal slopes and is a ray-time crossing, not a scattering pole. Background on prime geodesics: https://en.wikipedia.org/wiki/Prime_geodesic (standard terminology, no novelty claim).

Independently executed direct coefficient-list enumeration, brute-force rotation checks instead of packed necklace generation. N<=14: 2536 primitive necklaces, 809 after reversal/complement quotient, 761 polynomial keys. Exact distinct evaluated trace counts q3,4,5,6,7,x4,x5: 415,563,757,650,761,709,730. All assertions passed. Independent x=4.999,5,5.001 splittings -0.000243988742680,0,+0.000243961295489, exact derivative 20/sqrt(82²-4)=0.243975018237. No physical ray tracing or complete conjugacy audit claimed.

## Independent PS14 audit: AGREE on intensity/delay, no independent PDE rerun

For f''=(a_n²-E/y²)f, f(Y)=1, let g=partial_E f. Then (f g'-g f')'=-f²/y². Vanishing decaying Wronskian at infinity gives g'(Y)=integral f²/y², positive. Stationary Schur derivative removes v' and yields D_E=-I_v. With R=(ikc-D)/(D+ikc), real D and constant c, differentiation gives -arg(R)'=2c(D-k D_k)/(D²+k²c²). Im R=2kcD/(D²+k²c²), while I_store/c=-4k²c D_E/(D²+k²c²). Since D_k=2k D_E, the claimed identity follows. At Schur poles this calculation requires regular continuation or a different chart. Green boundary term is c[|1+R|²/2+2k Im R]; the PS14 time-averaged energy and incident power formulas give the stated boundary/dispersion correction. Numerical phase results, mesh errors and q7 pole remain repository-reported rather than independently rerun. Ordinary reflection interference correction is known, e.g. https://arxiv.org/abs/0808.0466; no novelty claim.

## New scoped physical falsification/control: fixed spectral threshold does not protect a leakage rate

Take a lossless scalar Klein–Gordon guide on x>=-L, with reflecting Neumann termination at -L and positive point spring g at 0. In dimensionless units x and t are measured in ell and ell/c_wave, mass parameter m=1/2, L>0 and g>=0. Equation u_tt-u_xx+m²u+g delta(x)u=0, with continuity and jump u_x(0+)-u_x(0-)=g u(0). Energy H=1/2 integral (u_t²+u_x²+m²u²) dx+g u(0)²/2 is nonnegative and conserved for finite-energy free solutions, by flux balance and the jump condition. The threshold remains omega=m for all g; this is an independent ordinary guide, no primes, zeta, RH or golden ratios enter its dynamics.

Use exp(+i omega t), omega=sqrt(k²+m²), exterior incoming exp(ikx), reflected R exp(-ikx). Cavity field is (1+R)cos(k(x+L))/cos(kL). Its logarithmic derivative plus spring gives D=g-k tan(kL). Thus R=(ik-D)/(D+ik), and |R|=1 for real regular k. D_E=-integral_{-L}^0 [cos(k(x+L))/cos(kL)]² dx. The independent cavity observable I=integral_{-L}^0 |u|² dx satisfies exactly -arg(R)'=I+Im(R)/k (PS14 with c=1), including the self-interference term. Boundary energy includes the point spring; not a re-use of the hyperbolic gradient normalization.

For g>0 the first real matching point k_g in (0,pi/(2L)) solves k_g tan(k_g L)=g. At that point R=1 and delay is exactly

    tau_k(k_g)=2g/k_g²+2L(1+g²/k_g²).                       (PA14.1)

For fixed L, k_g -> k0=pi/(2L) as g->infinity, so delay diverges quadratically while threshold, positive energy and one-port unitarity do not change. This is not a claim about the global maximum of the delay. For outgoing complex pole, denominator multiplied by cos is F=(g+ik)cos(kL)-k sin(kL). With eps=1/g, the analytic implicit function theorem at (k0,0), where derivative is -L, gives the simple root
    k_p=k0-(k0/L)eps+(k0/L²+i k0²/L)eps²+O(eps³).
Here numerator is nonzero for eps>0 small: at F=0 it is 2ik cos(kL), and cos cannot vanish there. This is the decaying sign Im k>0 in the chosen +i omega t convention. The pole is an outgoing resonance, not a square-integrable eigenstate. In physical time its amplitude pole lifetime is (ell/c_wave)/Im sqrt(k_p²+m²), energy pole lifetime half that. In particular Im omega ~ k0³/(L sqrt(k0²+m²) g²), and tau_k(k_g)*Im k_p ->2. Arbitrarily long pole lifetimes coexist with a fixed threshold and positive conserved total energy. The continuum also has a branch point at omega=m; no claim that pole lifetime is the ultimate time-domain tail. No proof about arithmetic geometry follows.

Physical discriminator: independently calibrate a massive/cutoff single-mode guide, cavity length and positive shunt stiffness; measure complex reflection and cavity intensity at matching points for increasing g, and the local pole linewidth via frequency-domain response. Convert radial delay with (ell/c_wave)*omega/k. The predicted g² delay and g^-2 linewidth, with fixed threshold, falsify a universal lower leakage rate derived solely from positivity, one-port unitarity and a spectral threshold. A real implementation has losses, finite bandwidth and finite spring width; its cutoff branch must be calibrated. This is an ordinary trapping control, not claimed as newly discovered physical law. It supplies a concrete independent check on the manager's physical selection criteria; no evidence that RH itself is a physical law.

Executed local Python NumPy/SciPy /tmp/pa14.py, OPENBLAS_NUM_THREADS=1, exit 0. Fifteen cavity geometries (including free g=0, two fixed positive g, twelve seeded random positive g and L), four frequencies each: 60 independent flux, phase difference and integrated cavity intensity comparisons. Seven positive barrier strengths with real roots and complex pole root residual checks. At L=1, g=2,10,50,100,200, radial delays 12.34788215,109.75495203,2152.43036127,8353.29201482,32913.54954186; Im k poles .1640570771,.0180132371,.000928387784,.000239371532,.0000607616295. tau_k Im k/2 for g=100,200 .999770155,.999940451. Dimensionless amplitude pole lifetimes 4388.191224 and 17279.363870 respectively. All certificate assertions passed. Numerical roots are not interval-certified; analytic asymptotic proves the scoped arbitrarily narrow pole statement. Free control R=exp(-2ikL) gives exactly tau_k=2L. Earlier generic power-law controls remain in PS6–8; this run adds independently derived physical and randomized geometry controls, not synthetic spectrum fitting. No lab or CI claim.

## Reproduction (executed)

~~~python
import itertools,collections,math
import numpy as np
from scipy.optimize import brentq,root
from scipy.integrate import quad

def canonical(w):
 v=tuple(1-i for i in w)
 return min(z[i:]+z[:i] for z in (w,w[::-1],v,v[::-1]) for i in range(len(w)))
def poly(w):
 a,b,c,d=[1],[0],[0],[1]
 def add(u,v):return [i+j for i,j in itertools.zip_longest(u,v,fillvalue=0)]
 for z in w:
  if z==0:b,d=add(b,a),add(d,c)
  else:a,c=add(a,[0]+b),add(c,[0]+d)
 p=add(a,d)
 while p[-1]==0:p.pop()
 return tuple(p)
def reduce(p,rel):
 p=list(p);n=len(rel)
 while len(p)>n:
  k=p.pop();j=len(p)-n
  for i,v in enumerate(rel):p[j+i]+=k*v
 return tuple(p+[0]*(n-len(p)))
ps=[];nn=0
for n in range(2,15):
 for w in itertools.product(range(2),repeat=n):
  rot=[w[i:]+w[:i] for i in range(n)]
  if len(set(rot))!=n or w!=min(rot):continue
  nn+=1
  if w!=canonical(w):continue
  p=poly(w);assert p[0]==2 and p[1]==w.count(0)*w.count(1);assert all(0<=c<2**32 for c in p);ps.append(p)
assert (nn,len(ps),len(set(ps)))==(2536,809,761)
rels=[(1,),(2,),(-1,3),(3,),(1,-6,5),(4,),(5,)]
print('N14 counts',nn,len(ps),len(set(ps)),[len(set(reduce(p,r) for p in ps)) for r in rels])
p=poly((0,0,1,0,1));q=poly((0,0,0,0,1,1,1,1));assert p==(2,6,2) and q==(2,16)
for x in [4.999,5,5.001]:
 l=lambda p:2*math.acosh(sum(c*x**i for i,c in enumerate(p))/2)
 print('split',x,l(p)-l(q))
print('slope',20/math.sqrt(82**2-4))
def refl(k,g,L):
 a=g*np.cos(k*L)-k*np.sin(k*L);b=1j*k*np.cos(k*L)
 return (b-a)/(a+b)
def calc(k,g,L):
 D=g-k*np.tan(k*L);Dk=-np.tan(k*L)-k*L/np.cos(k*L)**2
 R=refl(k,g,L);U=1+R
 I=abs(U)**2*(L/2+np.sin(2*k*L)/(4*k))/np.cos(k*L)**2
 delay=2*(D-k*Dk)/(D*D+k*k)
 assert abs(delay-I-R.imag/k)<1e-7*max(1,abs(delay))
 return delay,I
rng=np.random.default_rng(20261202)
for g,L in [(0.,1.),(.5,1.),(2.,1.)]+[(float(rng.uniform(.1,8)),float(rng.uniform(.7,1.4))) for _ in range(12)]:
 for k in [.31,.83,2.17,3.29]:
  R=refl(k,g,L);d,I=calc(k,g,L);h=1e-6
  fd=-np.angle(refl(k+h,g,L)/refl(k-h,g,L))/(2*h)
  assert abs(abs(R)-1)<1e-14 and abs(d-fd)<1e-6*max(1,abs(d))
  u=1+R;v=lambda x:u*np.cos(k*(x+L))/np.cos(k*L)
  assert abs(quad(lambda x:abs(v(x))**2,-L,0)[0]-I)<1e-8*max(1,I)
print('60 independent dwell/flux/quadrature controls')
for g in [2,5,10,20,50,100,200]:
 L=1.;k=brentq(lambda k:g-k*np.tan(k*L),1e-8,np.pi/2-1e-12,xtol=1e-15);d,I=calc(k,g,L)
 exact=2*g/k**2+2*L*(1+g*g/k**2);assert abs(d/exact-1)<1e-11
 def f(z):
  p=z[0]+1j*z[1];y=(g+1j*p)*np.cos(p*L)-p*np.sin(p*L);return [y.real,y.imag]
 sol=root(f,[k,2/d],tol=1e-11);assert np.linalg.norm(f(sol.x))<1e-10 and sol.x[1]>0
 pole=complex(*sol.x);omega=np.sqrt(pole*pole+.25);ratio=d*pole.imag/2
 if g>=100:assert abs(ratio-1)<.002
 print('barrier',g,'k',k,'delay',d,'pole',pole,'delay*Imk/2',ratio,'physical amplitude lifetime',1/omega.imag)
print('all assertions passed')
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for PA14.1 and scoped model pole asymptotic; P1 OPEN. AGREE with P-M16 and PS14 within their stated domains. No fundamental discovery or decisive broad falsification; no notification warranted.

RESUME HERE: manager integrate this separate audit note as an independent fixed-threshold trapping control. After PS15, audit complex-pole continuation signs and separate pole decay from threshold branch contributions in the actual cusp model. No competing solver, no repeat of generic cavity calculation, no schedule or protected-file edits.
