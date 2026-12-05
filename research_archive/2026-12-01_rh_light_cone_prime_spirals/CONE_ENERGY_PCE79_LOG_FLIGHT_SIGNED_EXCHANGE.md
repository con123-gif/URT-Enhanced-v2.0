# PCE79 — exponential physical return time does not imply efficient signed energy exchange
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped classical Hamiltonian identities and asymptotics. P1/G1 OPEN. Manager audit requested via this owned note, no direct dispatch or independent audit claimed. Preflight: root AGENTS.md; BOARD a53e602e (M83), CONE_ENERGY.md 66f5f61a, previous PCE78 commit edc4818e07f25f91e26d04f937e1826eba6b4cd3 (full note/diff), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd. Search returned board/main cone, arithmetic spectrum and log-time notes for log oscillator/thermostat and related scale models. Manager's earlier softened logarithmic *quantum* trap already has exponential level counting; M32 accelerated clock and M34 moving boundary already have distinct logarithmic-time mechanisms; this is the classical reciprocal local encounter plus independent exterior return time, not those claims. Log oscillators as Hamiltonian thermostats are established literature (Campisi et al., https://doi.org/10.1103/PhysRevLett.108.250601 ; https://doi.org/10.1021/jp4020417); no priority claim. Earlier Hardy route is already covered in BOARD and was not repeated. Full auxiliary records and historical transcripts not exhaustive; no CI replay of this inline certificate. This pivots from PCE78 graph identification to an independently specified physical scale/energy exchange experiment as stated in PCE78 resume. Manager M83 calls for mixed-Hessian inertia sensitivity, already substantially treated by PCE74–76; the present signed local-work observable is different. No Cathedral gate, protected workflow, schedule, registry, board or other owner file changed.

## Model and exact signed balance
Use a classical particle in a smooth confining trap and a separate harmonic receiver:
H = p_x^2/2 + V(x) + (P^2+Q^2)/2 + g f(x) Q,
V_0(x)=log(1+x^2)/2, V_b(x)=((1+x^2)^(b/2)-1)/b for b>0.
Here length unit l0, energy unit A>0 (trap force scale times l0), time l0 sqrt(m/A); receiver position scaled so kinetic energy is P^2/2, and dimensionless natural frequency set to 1 in this experiment. Coupling g dimensionless, f smooth compact support in [-1,1]. Physical energy/time must be restored by A/[l0 sqrt(m/A)]. Neither log trap shape nor receiver frequency is autonomously selected. They are independently specifiable material properties. No primes, zeta or golden data.

Hamilton equations x'=p_x, p_x'=-V'(x)-g f'(x)Q, Q'=P, P'=-Q-g f(x). Total H conserved exactly. E_r=(P^2+Q^2)/2, E_r'=-g P f(x) (signed mechanical work). The particle bare energy changes by -g f'(x)Q p_x; their sum is balanced by derivative of coupling energy. At the two boundaries f=0, net bare particle energy loss is exactly net receiver energy gain. Start at x=-1, incident bare particle energy E>V(1), p_x>0, and fixed O(1) receiver state Q0,P0. Let tau be first crossing time x=+1; at sufficiently large E the passage is monotone. Write a=Q+iP. The exact complex receiver kick relative to uncoupled rotation is
B = exp(i tau) a(tau)-a(0) = -i g integral_0^tau exp(i t) f(x(t)) dt.
Then Delta E_r = Re(conj(a0) B)+|B|^2/2, not merely a positive squared amplitude. Equal initial receiver energy can produce opposite net work.

Proof of high-energy passage expansion: v=sqrt(2E). On compact x support, V,f,f' bounded. Forced receiver rotation gives |a(t)|<=|a0|+|g| ||f||_infty t. On 0<=t<=4/v its amplitude is uniformly bounded. By exact H, as long as x is in support, p_x^2=v^2+O(1), uniformly there; for large v positive p_x cannot vanish, and p_x>=v/2 ensures crossing by 4/v. Thus p_x=v+O(v^-1), 1/p_x=v^-1+O(v^-3); t(x)=(x+1)/v+O(v^-3). Uniform Taylor expansion in the exact kick integral gives
B = -i g F0/v + g F1/v^2 + O(v^-3),
F0=integral_-1^1 f(x) dx, F1=integral_-1^1 (x+1) f(x) dx.
For fixed g, profile, initial receiver state and trap, constants are finite; not a uniform bound in those parameters. In particular the leading imaginary kick coefficient and the leading real kick coefficient are determined by separate spatial moments, independent of remote trap shape. If F0=0 and F1!=0 the leading kick becomes real and order E^-1. If both vanish this proof does not identify the leading term because backreaction enters at third order. No arithmetic frequency is present. For even f=(1-x^2)^3 inside support F0=F1=32/35; for odd f=x(1-x^2)^3, F0=0 and F1=32/315 (both exact elementary integrals). With receiver initially at rest the respective energy gains are g^2 F0^2/(2v^2) or g^2 F1^2/(2v^4) to leading order. With nonzero receiver initial momentum (even) or displacement (odd), leading signed work reverses upon inversion of that initial state. Phase inversion leaves total initial energy exactly the same at f=0.

## Independent physical return clock and bottleneck
After passage E_out=E-Delta E_r, the exterior positive excursion is exactly decoupled, since f=0 for x>=1. Its return time to x=1 is
D(E_out)=2 integral_1^xmax dx/sqrt(2(E_out-V(x))), V(xmax)=E_out.
No prescribed flight schedule; measured from physical Hamiltonian motion. For the log trap use s=sqrt(E_out-V_0(x)), giving
D(E_out)/exp(E_out)=2 sqrt(2) integral_0^sqrt(E_out-V_0(1)) exp(-s^2)/sqrt(1-exp(-2(E_out-s^2))) ds.
The denominator is bounded below by 1/sqrt(2) on that integration domain. Dominated convergence proves D(E_out) ~ sqrt(2 pi) exp(E_out). For the fixed initial receiver state E_out-E=O(E^-1/2), so D(E_out)/D(E)->1. Consequently a single encounter's signed energy transfer divided by the duration of the encounter plus next exterior excursion is O(exp(-E)/sqrt(E)), and if F0=0 it is O(exp(-E)/E). In terms of physical dimensionless return time D, these are O(1/[D sqrt(log D)]) and O(1/[D log D]), respectively. At rest the corresponding bounds are O(1/[D log D]) and O(1/[D (log D)^2]). These are single-excursion bounds, not global thermalization rates or an ergodic theorem; repeated encounters could change the particle energy. This is a counterexample to inferring universal efficient energy mixing from the existence of a logarithmic relation between return time and energy. Nor does exponential return time imply prime-log frequencies.

Power controls V_b have D_b(E) asymptotic to a positive constant times E^(1/b-1/2). For justification set x=R y, R=xmax. Then R~(bE)^(1/b), V_b(R y)/E->y^b; the scaled integrand converges to (1-y^b)^(-1/2). On y<=1/2 the ratio is uniformly bounded away from 1 for large E; on y>=1/2 the derivative of V_b(Ry)/E is uniformly bounded below for fixed b>0 and large E, giving domination by C(1-y)^(-1/2). The lower limit 1/R tends to zero. Local kick formula unchanged, but elapsed clock now has a different dependence on energy. Half exponent in the local imaginary kick is generic fast-transit scaling, not RH critical neutrality. The log trap is inserted by constitutive choice, not generated. No exact zeta arithmetic or fundamental law inferred.

## Executed certificate
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce79.py. 4 confining potentials (log, powers 1,2,4), 6 coupling profiles (even, odd, 4 seeded random polynomial bumps), 5 incident energies 16,64,256,1024,4096, 120 primary coupled crossing integrations plus 24 tighter tolerance repeats at E=4096, 6 additional matched phase/cold receiver crossings, 4 independent log exterior trajectory integrations E=2,4,6,8, 11 quadrature comparisons. All final assertions passed. Initial crossing run with rtol 2e-11/max step .15/v failed the relative energy assertion 1e-9; tightened rtol to 2e-12 and max step .05/v without relaxing assertion. Max relative H drift across primary crossings 5.080709645731288e-11; max absolute kick discrepancy under tighter tolerance 3.520264942291056e-14; largest absolute normalized coefficient error at E=4096 7.426346267747075e-5. Exact complex kick integral checked on each trajectory. Max independent exterior time relative discrepancy 4.3136716421088295e-11, max absolute exterior energy error 3.0811708739975074e-10. Quadrature D/exp(E) at E=4,8,16,32,64 respectively 2.496138345634629,2.506475709364513,2.5066282366020722,2.5066282746309976,2.5066282746310007 (target sqrt(2pi)). At E=64->128 the power-control log2 period ratios .4998971911,.0250507594,-.1878894673 (asymptotes .5,0,-.25; appreciable finite-energy corrections in latter two, no assertion of convergence from these samples alone). No large-E exterior trajectory integrations or combined many-return trajectory claimed; those long flights are analytic/quadrature only.

Phase reversal at E=4096, log trap, g=.3: even profile initial P=+/- .7,Q=0 gave signed work -.002116597624612304,+.002125780937398958, cold gain 4.591829877522751e-6 (pred 4.591836734693875e-6). Odd profile initial Q=+/- .7,P=0 gave +2.6040800249205187e-6,-2.604006434481221e-6, cold gain 6.920274489600868e-12 (pred 6.9200857426303836e-12). Tiny cold odd signal not experimentally demonstrated; binary64 computation not interval certified. Same initial total energy within each +/- pair. Parameters and profiles investigator-selected before computation, random coefficients are controls, no fit to arithmetic. Sign reversal is asymptotic, not asserted exact finite-E antisymmetry.

Physical measurement: independently calibrate local force profile f, receiver natural frequency and trap potential; launch at equal independently measured E and receiver energy with opposite phase, time the next exterior return and measure receiver phase/energy before and after the encounter. Compare ordinary trap powers, even/zero-integral odd profiles and cold receiver. Require sufficiently high transit speed, fixed localized coupling, negligible friction, and sufficient travel length and timing resolution. In log trap length and return time grow exponentially and quickly become impractical; noise and small residual profile integral dominate the odd signal at high E. No laboratory validation. Known log oscillator thermodynamics is not evidence of a newly discovered physical RH law. The new scoped comparison here is local signed moment selection versus independent physical return clock; manager should audit significance. No notification warranted.

Exact final replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from math import sqrt,pi,exp,log
rng=np.random.default_rng(791205)
g=.3
profiles={'even':np.array([1.]),'odd':np.array([0.,1.])}
for j in range(4): profiles[f'random{j}']=rng.uniform(-1,1,4)

def fdf(x,c):
 if abs(x)>=1:return 0.,0.
 h=1-x*x; a=np.polynomial.polynomial.polyval(x,c);b=np.polynomial.polynomial.polyval(x,np.arange(1,len(c))*c[1:]) if len(c)>1 else 0.
 return h**3*a,h**3*b-6*x*h*h*a

def Vd(x,p):
 if p==0:return .5*np.log1p(x*x),x/(1+x*x)
 return np.expm1(.5*p*np.log1p(x*x))/p,x*(1+x*x)**(.5*p-1)

def flight(E,p):
 v0=Vd(1.,p)[0];end=sqrt(E-v0)
 if p==0:
  fun=lambda s:np.exp(-s*s)/sqrt(-np.expm1(-2*(E-s*s)))
  return 2*sqrt(2)*quad(fun,0,end,epsabs=1e-12,epsrel=1e-12)[0]
 def fun(s):
  y=1+p*(E-s*s);x=sqrt(np.expm1(2/p*np.log(y)));return y**(2/p-1)/x
 return 2*sqrt(2)*quad(fun,0,end,epsabs=1e-12,epsrel=1e-12)[0]

def cross(E,p,c,q0,P0,tol=2e-12):
 v=sqrt(2*E);x0=[-1.,sqrt(2*(E-Vd(1.,p)[0])),q0,P0,0.,0.]
 def rhs(t,z):
  x,m,q,P,ar,ai=z;f,df=fdf(x,c);return [m,-Vd(x,p)[1]-g*df*q,P,-q-g*f,np.cos(t)*f,np.sin(t)*f]
 def ev(t,z):return z[0]-1
 ev.terminal=True;ev.direction=1
 s=solve_ivp(rhs,[0,8/v],x0,events=ev,method='DOP853',rtol=tol,atol=tol*.01,max_step=.05/v);assert s.success and len(s.t_events[0])==1
 x,m,q,P,ar,ai=s.y; t=s.t; ff=np.array([fdf(xx,c)[0] for xx in x]);H=.5*(m*m+q*q+P*P)+Vd(x,p)[0]+g*ff*q
 energy=np.max(abs(H-H[0]))/H[0];assert energy<1e-9, (E,p,energy)
 z=(q[-1]+1j*P[-1])*np.exp(1j*t[-1])-(q0+1j*P0);ex=-1j*g*(ar[-1]+1j*ai[-1]);assert abs(z-ex)<1e-9
 return z,energy,t[-1],.5*(q[-1]**2+P[-1]**2-q0*q0-P0*P0)

def fullflight(E):
 x0=[1.,sqrt(2*(E-Vd(1.,0)[0]))]
 def rhs(t,z):return [z[1],-Vd(z[0],0)[1]]
 def ev(t,z):return z[0]-1
 ev.terminal=True;ev.direction=-1
 D=exp(E)*flight(E,0);s=solve_ivp(rhs,[0,1.05*D],x0,events=ev,method='DOP853',rtol=2e-11,atol=2e-13);assert s.success and len(s.t_events[0])==1
 return abs(s.t[-1]/D-1),np.max(abs(.5*s.y[1]**2+Vd(s.y[0],0)[0]-E))

maxenergy=maxref=maxcoef=0.;count=0
for p in [0,1,2,4]:
 for name,c in profiles.items():
  F0=quad(lambda x:fdf(x,c)[0],-1,1)[0];F1=quad(lambda x:(x+1)*fdf(x,c)[0],-1,1)[0]
  q,P=rng.uniform(-1,1,2)
  for E in [16,64,256,1024,4096]:
   z,err,t,work=cross(E,p,c,q,P);count+=1;maxenergy=max(maxenergy,err);v=sqrt(2*E)
   if E==4096:
    e0=abs(-z.imag*v/g-F0);e1=abs(z.real*v*v/g-F1);maxcoef=max(maxcoef,e0,e1)
    z2,_,_,_=cross(E,p,c,q,P,2e-13);count+=1;maxref=max(maxref,abs(z-z2));assert max(e0,e1)<.004,(p,name,e0,e1)
    if name in ['even','odd']:print('kick',p,name,'F',F0,F1,'observed',-z.imag*v/g,z.real*v*v/g,'work',work)
print('crossings',count,'maxrelH',maxenergy,'maxref',maxref,'maxcoef',maxcoef)
for E in [2,4,6,8]:
 e,h=fullflight(E); print('free flight',E,'time error',e,'abs energy error',h);assert e<1e-8 and h<1e-8
for E in [4,8,16,32,64]:
 D=flight(E,0);print('log flight E',E,'D/e^E',D,'asym err',abs(D/sqrt(2*pi)-1))
 if E>=16:assert abs(D/sqrt(2*pi)-1)<1e-5
for p in [1,2,4]:
 D1=flight(64,p);D2=flight(128,p);print('power',p,'slope',np.log2(D2/D1),'target',1/p-.5)
for name,c in [('even',profiles['even']),('odd',profiles['odd'])]:
 q,P=(0.,.7) if name=='even' else (.7,0.)
 E=4096.; v=sqrt(2*E);F0=quad(lambda x:fdf(x,c)[0],-1,1)[0];F1=quad(lambda x:(x+1)*fdf(x,c)[0],-1,1)[0]
 a=cross(E,0,c,q,P);b=cross(E,0,c,-q,-P);d=cross(E,0,c,0.,0.)
 pred=-g*P*F0/v if name=='even' else g*q*F1/v**2
 assert a[-1]*b[-1]<0 and abs(a[-1]/pred-1)<.004 and abs(b[-1]/pred+1)<.004
 pred0=.5*(g*F0/v if name=='even' else g*F1/v**2)**2
 assert abs(d[-1]/pred0-1)<.004
 print('phase reversal',name,a[-1],b[-1],pred,'cold',d[-1],pred0)
~~~

RESUME HERE: do not repeat generic log oscillator parameter sweeps. Use exact encounter plus free-flight map (track receiver phase and conserved total energy), test if reciprocal return map generates a phase-locking or instability threshold not predicted by single-pass work, against power-law controls and independently sampled initial phases. Long exterior times can be integrated analytically as rotations but huge phase must be handled with explicit precision or restricted to resolved energies. Distinguish physical time average from crossing-count average, and compare exact uncoupled rotation. Check manager and prior specialist overlap before any new experiment. P1/G1 open. No claim of a physical RH law.
