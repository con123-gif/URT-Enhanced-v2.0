# P-U133 — coherent exchange versus screened attraction: competing tail lengths
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite static variational calculations; asymptotic formula conditional on a smooth exponentially localized positive radial continuum stationary packet. No RH proof, gate closure, novelty or laboratory claim. Read AGENTS, continuity, protocol, initial state/log and BOARD, U132 live note (8c4cb070897e604ba7b8053a7b8a1665f0201253); checked recent folder commits through b81c67d. U130 established direct screened force for distinguishable components, U132 exact restricted phase law and short phase-dependent trajectories. Here test the distinct asymptotic separation mechanism and whether it picks geometry autonomously. Dedicated lane note only, no modification of manager-owned BOARD, previous archives or schedules. Historical retrieval incomplete; independent CI not checked for this new calculation.

## Hypothesis and prediction
Same model as U132: i psi_t=-Delta psi/2+(g rho-u)psi, u_tt=c²(Delta u-u+rho), rho=|psi|², screening length and ma²/hbar as units. Static u=G*rho, G=K0(r)/(2pi), g=.2. Independently solve stationary packet p>0 with chemical potential mu<0 and mass M. Write kappa=sqrt(-2mu), V=g p²-G*p². Distinct physical lengths are mediator screening length 1 and matter decay length 1/kappa. No primes/zeta/golden parameters in dynamics. The hypothesis is that their competition could generate a spontaneous preferred separation, not an arithmetic proof.

For a radial exponentially localized solution, (-Delta+kappa²)p=-2Vp. The 2D Green function and directional far-field asymptotic give p(r)~A K0(kappa r), A=-(1/pi) int exp(kappa x) Vp. This assumes decay and integrability of the directional moment (true for a sufficiently regular localized packet with the stated tails); not an existence proof. For translates a,b separated by d, Q(f,h)=int f(g h-G*h), the distinguishable/incoherent direct cross-energy is D(d)=Q(a²,b²)~ -J² K0(d)/(2pi), J=int exp(x)p², provided 2kappa>1. The local overlap contribution decays faster. This follows from the Yukawa convolution far-field with radial density and finite directional moment. Both leading constants are computed from the single independent stationary packet, not fitted to pair data.

For the coherent fixed-norm family psi=sqrt(2M/int|a+exp(i theta)b|²)(a+exp(i theta)b), let S=int ab, C=cos(theta). Kinetic cross coefficient is 2mu S-2 int V_a ab by the stationary equation. Density cross coefficient linear in C is 4 int V_a ab by reflection. Normalization subtracts 2mu S to leading order, so the residual odd term is 2C int V_a ab. By the same Green tail, int V_a ab ~ -pi A² K0(kappa d). Thus E(0)-E(pi)~ -4pi A² K0(kappa d). Remaining odd terms include products of S with direct cross energy or higher powers of overlap and are lower order. The phase-even normalization and density-overlap corrections decay with rate 2kappa up to polynomial factors; for 2kappa>1 these are o(K0(d)). These asymptotics are conditional continuum predictions, not rigorous numerical certification of tail limits. Compare half splitting/direct ratio R~4pi² A²/J² * K0(kappa d)/K0(d). It grows exponentially for 1/2<kappa<1 and decreases for kappa>1; equality of lengths is a crossover, not a universal energy or RH threshold. Antiphase energy can approach zero from above for kappa<1 or below for kappa>1; finite-distance repulsion with asymptotic attraction can yield a restricted energy minimum. The phase is prepared, and a variational minimum along separation is not a stable full PDE equilibrium. No dynamical force or finite-speed propagation was measured in this run.

## Executed numerical evidence
Local container, NumPy/SciPy FFT, periodic grids N,L=(192,48),(256,64),(320,64), eight separations d=6,8,...,20, three independently solved masses 20,25,30, 72 pair calculations (each direct and two coherent energies). Additional preliminary 256,48 grid had rounded off-grid separations mislabeled by requested d; excluded from quantitative comparisons, retained here as disclosed failure. Five preliminary mass scans, four additional minimum scans and 256 seeded random relative-phase evaluations at four distances. All actual equilibrium residuals <2.0e-11; asserted <1e-8. Exact U132 rational fixed-norm energy difference evaluated in cancellation-reduced form and compared with direct FFT energies, absolute tolerance 1e-9. All guards passed in completed runs. N320,L64 and N256,L64 matched essentially to displayed precision. At d20, finest-grid values:
M=20 kappa=.803231146712441 A=5.924700928622 J=52.823052243598: D=-2.5492677405e-7, splitting=-1.4441415405e-5, R=28.32463451; ratios to independent K0 predictions .9998682952 and .9999995070. R at d6=2.05922310.
M=25 kappa=1.000118975544862 A=10.275895520289 J=49.837025733154: D=-2.2694980706e-7, splitting=-7.5996867137e-7, R=1.67431002; ratios .9999998110 and .9999996847. R at d6=1.57916433. Near crossover, not exact equality.
M=30 kappa=1.174617602224569 A=16.185860693940 J=52.108391641251: D=-2.4810813551e-7, splitting=-5.3114791162e-8, R=.10703960; ratios .9999999990 and .9999997310. R at d6=1.11334999. Worst d20 relative discrepancy against predicted tails .01318%; no fit. L48 at d20 had noticeable periodic image correction (e.g. M20 splitting ratio 1.00137), hence use L64.
Antiphase fixed-shape energy relative to separated pair at d6,8,10:
M20: .4320124,.10656596,.02316866
M25: .25569915,.03664973,.00468584
M30: .05367834,-.009532145,-.00298606.
Continuous Fourier-translated restricted minimization on [3,14] (N256,L64): M20 and M25 optimizer approached upper boundary (not global nonexistence claim); M30 minimum d=7.79891179, E=-.00972970908; M35 minimum d=5.56121800, E=-.16330018985. Ratio of these distances 1.4024, not golden; no reason for universal separation. Local numerical minima only, no force or dynamical stability claim. Real in/antiphase preparations have zero initial matter current and static mediator has zero momentum. Incoherent density control above isolates screened interaction; phase controls at M30,d8: golden angle 2pi/phi² E=-.02354909, quadrature E=-.06310663, 64 uniform random phases seed17 mean=-.05623025 SD=.03897973, range [-.11721642,-.00955288]; in-phase E=-.11722179. Golden angle is not selected. This is a relative-phase control, not a genuine golden spiral or power-law spatial control; U132 ran those earlier, not repeated here. Random phase controls are not a test of a hierarchy. Material mass and g chosen, no parameter-free physical identification. No zeta frequencies measured. No fundamental discovery or decisive broad falsification. Manager audit before promotion.

## Reproducibility
Save first block as u133.py, execute OPENBLAS_NUM_THREADS=1 python u133.py; second block as u133_min.py and run similarly. The final code combines executed blocks (off-grid preliminary excluded). No CI receipt for this note. Next distinct task: test whether the antiphase restricted minimum persists as a genuine two-lobe stationary saddle/minimum after unconstrained relaxation and linear perturbation, or disappears; do not conflate restricted preparation energy with stable matter.

~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.special import k0

def grid(N,L):
 dx=L/N;x=(np.arange(N)-N//2)*dx;X,Y=np.meshgrid(x,x,indexing='ij');k=2*np.pi*fftfreq(N,dx);K=k[:,None]**2+k[None,:]**2
 I=lambda f:np.sum(f)*dx**2
 filt=lambda r:ifft2(fft2(r)/(1+K)).real
 kin=lambda p:float(I(abs(fft2(p))**2*K)/(2*N*N))
 return dx,X,Y,K,I,filt,kin

def eq(N,L,M,g=.2):
 dx,X,Y,K,I,filt,kin=grid(N,L);p=np.exp(-(X*X+Y*Y)/8);p*=np.sqrt(M/I(p*p))
 for j in range(15000):
  V=g*p*p-filt(p*p);h=ifft2(fft2(p)*K/2).real+V*p;mu=I(p*h)/M;res=np.sqrt(I((h-mu*p)**2)/M)
  if res<2e-11:break
  p-=.15*ifft2(fft2(h-mu*p)/(1+K/2)).real;p*=np.sqrt(M/I(p*p))
 print('eq',N,L,M,mu,res,j,flush=True);assert res<1e-8
 return p,mu

def scan(N,L,M,g=.2):
 dx,X,Y,K,I,filt,kin=grid(N,L);p,mu=eq(N,L,M,g);V=g*p*p-filt(p*p);kap=np.sqrt(-2*mu);A=-I(np.exp(kap*X)*V*p)/np.pi;J=I(np.exp(X)*p*p);Q=lambda a,b:I(a*(g*b-filt(b)));E0=kin(p)+Q(p*p,p*p)/2
 print('tail',kap,A,J,E0,flush=True)
 for d in range(6,21,2):
  a=np.roll(p,-round(d/2/dx),0);b=np.roll(p,round(d/2/dx),0);r=a*a+b*b;h=2*a*b;D=2*M;B=I(h);t0=2*kin(p);t1=2*mu*I(a*b)-2*I(np.roll(V,-round(d/2/dx),0)*a*b);q0=Q(r,r);q1=2*Q(r,h);q2=Q(h,h);F=D
  n0=F*t0*D+F**2*q0/2;n1=F*(t0*B+t1*D)+F**2*q1/2;n2=F*t1*B+F**2*q2/2
  dif=(2*n1*(D*D+B*B)-4*D*B*(n0+n2))/(D*D-B*B)**2
  direct=Q(a*a,b*b);pred0=-J*J/(2*np.pi)*k0(d);pred1=-4*np.pi*A*A*k0(kap*d)
  vals=[]
  for sign in [1,-1]:
   z=a+sign*b;z*=np.sqrt(F/I(z*z));vals.append(kin(z)+Q(z*z,z*z)/2-2*E0)
  assert abs(vals[0]-vals[1]-dif)<1e-9
  print(d,'dir',direct,'phase',dif,'ratios',direct/pred0,dif/pred1,'pi',vals[1],'0',vals[0],'exchange/direct',abs(dif/(2*direct)),flush=True)
 return kap
if __name__=='__main__':
 for N,L in [(192,48),(256,64),(320,64)]:
  for M in [20,25,30]:scan(N,L,M)
~~~
~~~python
from u133 import *
from scipy.optimize import minimize_scalar
for M in [20,25,30,35]:
 N,L=256,64;dx,X,Y,K,I,filt,kin=grid(N,L);p,mu=eq(N,L,M);Q=lambda a,b:I(a*(.2*b-filt(b)));E=kin(p)+Q(p*p,p*p)/2
 P=fft2(p);kx=2*np.pi*fftfreq(N,dx)[:,None]
 def pair(d,th):
  a=ifft2(P*np.exp(1j*kx*d/2)).real;b=ifft2(P*np.exp(-1j*kx*d/2)).real;z=a+np.exp(1j*th)*b;z*=np.sqrt(2*M/I(abs(z)**2));r=abs(z)**2;return kin(z)+Q(r,r)/2-2*E
 z=minimize_scalar(lambda d:pair(d,np.pi),bounds=(3,14),method='bounded',options={'xatol':1e-5});print('minimum',M,z.x,z.fun,'endpoints',pair(3,np.pi),pair(14,np.pi),flush=True)
 if M==30:
  for d in [6,8,10,16]:
   rng=np.random.default_rng(17);v=np.array([pair(d,t) for t in rng.uniform(0,2*np.pi,64)]);print('phasecontrol',d,pair(d,2*np.pi/((1+np.sqrt(5))/2)**2),pair(d,np.pi/2),np.mean(v),np.std(v),min(v),max(v),flush=True)
~~~
