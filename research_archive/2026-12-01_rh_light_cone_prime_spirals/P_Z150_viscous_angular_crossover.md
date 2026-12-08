# P-Z150 — 2026-12-08 — surface viscosity regularizes angular trapping with a logarithmic crossover

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped center-peak law, analytic proof and locally executed certificate. P1/G1 OPEN; manager audit requested. Preflight: AGENTS.md a45bff80; old RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL openings; BOARD M158 tail 07e68e68; ZERO_EXCLUSION 9dcabf1b and SCATTERING 9a87e999 tails. Read exact P-Z149 commit 68c97e2578ed405fb19fced08016cf9735f4271e and P-Z148 file at c19cb0104da6bb0fa2aba41375f70c8d41b4a901. P-Z149 established a positive-real collocated peak obstruction in the inviscid system; P-Z148 derived its radiation rate by positive Hankel polynomial. This cycle changes the material law rather than repeating that obstruction. Full prior discussions and archives not exhaustively recovered. Other specialists' native walls and rotor lanes are distinct. No novelty-priority claim.

## Independently measurable dissipation

Keep the P-Z148 exterior acoustic field, surface mass m, positive stiffness k, surface tension m v² and T=c t_phys/r0, with 0<v<1. Add a local Kelvin–Voigt surface term +nu Delta_S q_T to the membrane equation, with nu>0. This is a declared scalar viscoelastic constitutive law, not a universal constant or a fit to arithmetic. Its dimensionless coefficient is surface viscosity divided by rho*c*r0² (surface viscosity in N s/m). Energy identity from integration by parts is E'=u y -nu integral_S |grad_S q_T|², for total mechanical/acoustic energy over the full exterior. Adding accumulated heat restores total energy bookkeeping; the wave subsystem is not conservative. No thermal feedback is assumed. With mode l, L=l(l+1), K=k+m v² L, D=nu L, the outgoing mobility in exp(-ixT) convention is

Y_l(x)=1/[Z_l(x)+D+i(K/x-mx)], Z_l=i h_l^(1)(x)/h_l^(1)'(x).

Thus Re Y_l=(Re Z_l+D)|Y_l|², with separate outgoing radiation and heat powers Re Z_l |velocity|²/2 and D |velocity|²/2 per unit force amplitude. Viscosity changes no reactive-center equation K-m x²+x Im Z_l=0. At any chosen root x_l,

P_l(nu)=w_l Re Y_l(x_l)=w_l/[R_l+nu l(l+1)], R_l=Re Z_l(x_l)>0.

This is an individual weighted center contribution, not the location or value of the maximum of the full collocated transfer. P-Z148 gives x_l/l→v and log R_l/l→-I(v), I(v)=2[atanh(sqrt(1-v²))-sqrt(1-v²)]>0. Real part of each mobility remains nonnegative in the right Laplace half-plane by the energy identity. For l>=1, that identity implies Re Y_l>=D |Y_l|² so |Y_l|<=1/D. For the undamped monopole, Z_0(s)=s/(s+1) and Y_0(s)=1/[ms+k/s+s/(s+1)]; its cubic denominator m s³+(m+1)s²+k s+k has strictly negative-real-part roots by the cubic Routh criterion (m,k>0). Hence for a fixed L² collocated profile, total mobility is bounded throughout Re s>0 at every fixed nu>0. The previous unbounded-frequency obstruction no longer applies; this does NOT establish exponential impulse tails.

## Exact logarithmic crossover and weak-loss scaling

Let B=log(1/nu)→∞, and assume w_l>0 eventually with log w_l/l→-q, q>=0, and sum_l w_l finite. This covers polynomial profiles and bounded randomly perturbed polynomial profiles (q=0), and Poisson aperture w_l=(2l+1)r^(2l)/(4pi), q=-2 log r. Finite bandlimited controls separate. Define M(nu)=sup_(l>=1) P_l(nu).

Then
lim_(nu downarrow 0) log M(nu)/log(1/nu) = max(0,1-q/I(v)).

Proof: write -log R_l=I l+o(l), log w_l=-q l+o(l), log D=-B+o(l). For q<I, take l=floor(B/I) to get log P_l=(1-q/I)B+o(B), giving lower bound. For any q>=I, one fixed nonzero mode gives a constant positive lower bound for M. Upper bound when q=0: P_l<=||f||²/(2nu). For q>0 take 0<eps<q and large l, so w_l<=exp(-(q-eps)l), R_l>=exp(-(I+eps)l). Since L>=1, P_l<=min(exp((I-q+2eps)l), exp(B-(q-eps)l)). If I-q+2eps<=0 the tail is bounded; otherwise the two lines intersect at l=B/(I+eps), yielding exponent (I-q+2eps)/(I+eps). Finitely many small l bounded independently of nu; send eps→0. For q>I the inviscid center contributions already have finite supremum. For q=I the limit exponent is zero, not a proof of boundedness.

The ratio of radiative to viscous resistance on sequences l/B→a>0 satisfies log(R_l/(nu L))/B→1-I a. Thus the crossover order is asymptotically B/I; no equality at the exact discrete crossover or uniqueness needed. In physical units the center crossover frequency omega_phys~(c/r0) v B/I. For q<I, any fixed nu>0 gives P_l→0 as l→∞, whereas taking nu→0 first yields P_l(0)→∞. These limits do not commute. All scaling concerns individual center gains, not poles, bandwidth or an asserted universal free decay rate. The log spectrum here is a logarithmic dependence on viscosity, not a sequence of prime logarithms. No zeta input.

## Executed numerical certificate

Local Python NumPy/SciPy. 9 material configurations (3 uniform, 3 paired material power sequences, 3 seeded random); 7,848 reactive centers with stable log radiation computation, 180 finite center-gain maxima across 5 profiles (power, randomized power and 3 Poisson rates), 405 force/power identity evaluations with moderate viscosity. All assertions passed. Max relative power identity discrepancy 4.440892098500626e-16, max absolute weak-loss log slope discrepancy .021973644577533036, max fractional crossover-order discrepancy .06467124967242266 at B=240. For v=.6,m=k=1, power, randomized power, q/I=.25,.75,1.25 slopes .980166,.981819,.747543,.252418,0 versus limiting 1,1,.75,.25,0. Corresponding highest-gain orders at B=240: 386,389,381,378,7. Finite cutoff chosen using the derived rate; maxima interior to cutoff, not an independently certified infinite numerical supremum. Extreme viscosity exp(-240) used only to probe asymptotics in log arithmetic, not claimed to be experimentally available. Tolerances are finite test criteria, not rigorous numerical error bounds. No failed assertions in executed script.

Replay (executed):
~~~python
import numpy as np
from scipy.special import gammaln,logsumexp
from scipy.optimize import brentq
rng=np.random.default_rng(150)
def imp(l,x):
 j=np.arange(l+1,dtype=float)
 w=gammaln(2*j+1)-2*gammaln(j+1)-2*j*np.log(2)+gammaln(l+j+1)-gammaln(l-j+1)-2*j*np.log(x)
 L=logsumexp(w); a=-(1+j@np.exp(w-L))/x; b=np.exp(-L); d=a*a+b*b
 return -L-np.log(d),a/d
def center(l,m,v,k):
 K=k+m*v*v*l*(l+1)
 f=lambda x:K-m*x*x+x*imp(l,x)[1]
 x=brentq(f,np.sqrt(K/(m+1)),np.sqrt(K/m),xtol=1e-11)
 assert abs(f(x))/K<2e-10
 return x,imp(l,x)[0]
def rate(v):
 a=np.sqrt(1-v*v);return 2*(np.arctanh(a)-a)
rows=[('uniform',1.,v,1.) for v in [.35,.6,.8]]
rows += [('power',m,v,k) for m,v,k in zip([.5,1,2],[.4,.6,.75],[.5,1,2])]
rows += [('random',rng.uniform(.5,2),rng.uniform(.35,.8),rng.uniform(.5,2)) for _ in range(3)]
maxerr=0.;maxcross=0.;ncent=0;ntest=0;nflux=0;maxflux=0.
for label,m,v,k in rows:
 I=rate(v); l=np.arange(1,int(1.5*240/I)+30); vals=np.array([center(int(n),m,v,k) for n in l]); ncent+=len(l)
 logR=vals[:,1]; logD=np.log(l*(l+1.)); random=np.log(rng.uniform(.5,1.5,len(l))**2)
 profiles=[('power',-2*np.log(l+1.),0.),('random',-2*np.log(l+1.)+random,0.)]
 for q in [.25*I,.75*I,1.25*I]:profiles.append(('Poisson',np.log((2*l+1)/(4*np.pi))-q*l,q))
 Ls=np.array([60.,120.,180.,240.]); cross=[]
 for B in Ls:
  ratio=logR-(logD-B); j=np.argmin(abs(ratio));cross.append(l[j]*I/B)
 maxcross=max(maxcross,abs(cross[-1]-1)); assert abs(cross[-1]-1)<.08
 for name,w,q in profiles:
  peaks=[]; orders=[]
  for B in Ls:
   bound=w-np.logaddexp(logR,logD-B); j=np.argmax(bound); peaks.append(bound[j]);orders.append(l[j]);ntest+=1
   assert j<len(l)-1
  slope=(peaks[-1]-peaks[-2])/60;pred=max(0,1-q/I);err=abs(slope-pred);maxerr=max(maxerr,err)
  assert err<.05,(label,name,v,q,err)
  print(label,round(v,4),name,round(q/I,2),'slope',round(slope,6),'expected',pred,'peak_order',orders[-1])
 for n in [1,3,7,15,31]:
  x0=vals[n-1,0];K=k+m*v*v*n*(n+1)
  for nu in [1e-6,1e-3,.1]:
   D=nu*n*(n+1)
   for x in [x0*.97,x0,x0*1.03]:
    logz,im=imp(n,x);R=np.exp(logz);Y=1/(R+D+1j*(im+K/x-m*x))
    e=abs(Y.real/((R+D)*abs(Y)**2)-1);maxflux=max(maxflux,e);nflux+=1
    assert e<1e-12
print('configurations',len(rows),'centers',ncent,'maxima',ntest,'power checks',nflux,'max relative power residual',maxflux,'max slope discrepancy',maxerr,'max crossover fractional discrepancy',maxcross)
~~~

Physical discriminator: independently calibrate surface tension, mass, viscosity, fluid density, sound speed and radius; excite individual angular harmonics and measure velocity, applied force, radiated power and internal mechanical loss. Vary viscosity in a material family while recalibrating v; compare crossover against I(v) and spatial weighting independently. Actual viscosity and tension may be frequency-dependent, shell thickness and angular resolution impose cutoffs, and thermal fluctuations, fluid damping and finite drive time alter the ideal response. All material/control choices investigator-selected; no laboratory, independent CI, pole computation or free time-domain test. No arithmetic spectrum or RH tail bound emerged. This restricted model shows that logarithmic crossover and weak-loss power exponents are generic, material-dependent effects, not evidence of fundamental arithmetic physics.

RESUME HERE: retire repeated spherical center sweeps; if pursuing this model at all, calculate genuine pole motion or time-domain tail under independently calibrated dissipation, not peak proxies. Consider a physical selector for logarithmic return times rather than logarithmic dependence on an adjustable loss. P1/G1 remain OPEN. Manager audit requested of constitutive units, upper/lower asymptotic proof and distinction between center gains and full response. No user notification warranted. Prior research, board, other files, gates, workflows and schedules untouched.
