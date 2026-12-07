# C132 — M128 conservative impulse, finite-size resonant atom, 2026-12-07

Manager handoff: fulfills outstanding M128 assignment reiterated in P-M129 (BOARD.md). C131 already executed M127 follow-up. Read root AGENTS.md and latest board tail. Prior M128 establishes continuum van Hove point-port logarithm and differential cancellation using Lorentzian quadrature; C132 independently checks conservative time-window measurement and identifies a finite-size caveat. Not a new fundamental law; P1/G1 remain open. No Cathedral gate or schedule edits. Other earlier archives not exhaustively searched.

## Hypothesis and result

A differential receiver that suppresses the continuum saddle logarithm may still see a discrete resonance at exactly the same frequency in a finite periodic elastic array. For an N x N square array, unit mass and reference frequency Omega, use M128's independently calibrated positive stiffness a,b, a+b=2, unit pinning. L has dispersion w(k)^2=1+2a(1-cos kx)+2b(1-cos ky). Conservative q''=-Lq in tau=Omega*t. Initial q=0, v equal to unit point or two-site difference (e00-e20)/sqrt(2); both have energy 1/2 in normalized units and first squared-frequency moment 5. Receive projected velocity R(tau)=<v,cos(sqrt(L)tau)v>. Spectral weights W=1 or 1-cos(2kx), normalized by N². No arithmetic input.

Use triangular time window: K_T(x)=T/(2pi)*sinc²(T*x/2), sinc(x)=sin(x)/x. Positive-frequency density estimate D_T(w)=mean W[K_T(w-wk)+K_T(w+wk)], obtained by doubling the two-sided cosine spectrum convolved with the Fourier transform of (1-|tau|/T)_+. It is nonnegative, integrates to one over positive frequencies, and in physical angular-frequency units is divided by Omega. For each continuum saddle w_s, point-port slope in log T tends to Cw=2*w_s/(4*pi²*sqrt(ab)) per saddle (double at a=b); differential slope tends to zero. This follows from the M128 local log singularity and integrable rescaled sinc² kernel (including its log moment), with the negative-frequency mirror vanishing as T increases. Tested independently without damping.

**Finite-array correction:** for a=b=1 and even N>=4, w_s=sqrt(5). Exact degeneracy cos kx+cos ky=0 gives index lines i+j=N/2 mod N or i-j=N/2 mod N. Their union has 2N-2 points, since two intersections have i=0 or N/2. Each line sums W= N because sum cos(4pi*i/N)=0; the intersections have zero W. Thus the exact normalized resonant masses are M_point=2(N-1)/N² and M_diff=2/N. For fixed N, lim_(T->infinity) 2*pi*D_T(w_s)/T=M_port: nonresonant kernel terms after scaling decay O(T^-2) for each fixed nonzero gap. Hence the long-window differential peak is actually N/(N-1) times the point peak. This does not contradict continuum cancellation: the discrete atoms vanish as N increases. Taking the thermodynamic limit first gives a bounded differential density and logarithmic point density; taking the observation time first gives linear growth for both. This is a precise order-of-limits caveat to interpreting port cancellation as absence of physical resonance. Exact degeneracy requires periodic boundaries and isotropic calibrated springs, not generic disorder. No prime-log spectrum.

Physical test: prepare equal kinetic impulse in both ports; measure matched velocity return with increasing observation duration and array size, then vary anisotropy while maintaining a+b. Use periodic waveguide/lattice boundary realization; finite damping, noise, splitting of degeneracy and finite observation time limit applicability. For the ideal isotropic array the smallest nonzero detuning scales N^-2 (near saddle); numerical tests choose a very long observation window from that gap, not from any arithmetic target. No laboratory validation.

## Executed local certificate

Container Python/NumPy, 70 two-port modal-window calculations (7 saddle/profile cases x 5 windows x 2 resolutions), four exact finite-atom checks, 16 real-space velocity Verlet integrations (four profiles x two ports x two timesteps). All final assertions passed. Initial windows ending at 256 and 1024 were too short for the chosen 4% differential slope tolerance; extended to 2048 with finer grids, no tolerance relaxation. At final windows the largest relative point slope error was 0.0015399065, differential slope / Cw <=0.02169511, independent periodic grid discrepancy <=3.9968e-15 (floating-point agreement, not rigorous quadrature error). For N=16,32,64,128 point masses .1171875,.060546875,.03076171875,.0155029296875; differential masses .125,.0625,.03125,.015625. Maximum scaled long-window density error 9.87666e-10. Maximum normalized energy discrepancy .0004656754, trace discrepancy .0006206283 and timestep refinement discrepancy .0004654644. Real-space integration only to tau=16, not the very long atom-measurement windows; the latter use exact conservative modal evolution analytically integrated against the window. Material profiles investigator-selected; power-law and random scalar controls are homogeneous anisotropy, not random lattices. Very long windows idealized, numerical frequency evaluation subject to rounding; no interval certification or independent CI replay. No decisive falsification of broader RH-as-physics hypothesis.

## Reproducible executed code

~~~python
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(132)
profiles={'equal':1.,'split':.5,'power':2**(-1.5),'random':rng.uniform(.2,.8)}
def grid(N,a):
 x=2*np.pi*np.arange(N)/N;b=2-a
 w=np.sqrt(1+2*a*(1-np.cos(x[:,None]))+2*b*(1-np.cos(x[None,:])))
 W=np.broadcast_to(1-np.cos(2*x[:,None]),w.shape)
 return w,W

def density(w,W,ws,T):
 K=T/(2*np.pi)*(np.sinc(T*(ws-w)/(2*np.pi))**2+np.sinc(T*(ws+w)/(2*np.pi))**2)
 return np.array([K.mean(),(K*W).mean()])
maxrel=maxgrid=maxatom=0.
for name,a in profiles.items():
 b=2-a
 for E in sorted(set([1+4*a,1+4*b])):
  ws=np.sqrt(E); C=2*ws*(2 if a==b else 1)/(4*np.pi**2*np.sqrt(a*b))
  R=[]
  for N in (2048,3072):
   w,W=grid(N,a);assert abs(W.mean()-1)<1e-14 and abs((W*w*w).mean()-5)<1e-13 and abs((w*w).mean()-5)<1e-13
   R.append(np.array([density(w,W,ws,T) for T in (128,256,512,1024,2048)]))
  er=np.max(abs(R[0]-R[1]));maxgrid=max(maxgrid,er)
  slope=(R[1][-1]-R[1][-2])/np.log(2);rel=abs(slope[0]/C-1);maxrel=max(maxrel,rel)
  print("check",er,rel,abs(slope[1])/C);assert er<1e-6 and rel<.04 and abs(slope[1])<.04*C
  print(name,'a',a,'E',E,'Cw',C,'slope',slope,'density T2048',R[1][-1],'grid error',er)
for N in (16,32,64,128):
 a=1.;w,W=grid(N,a);i,j=np.indices(w.shape);mask=((i+j-N//2)%N==0)|((i-j-N//2)%N==0)
 assert np.allclose(w[mask],np.sqrt(5),atol=1e-14,rtol=0)
 assert np.min(abs(w[~mask]-np.sqrt(5)))>1e-10
 mass=np.array([mask.mean(),(W*mask).mean()]);exact=np.array([2*(N-1)/N**2,2/N]);assert np.max(abs(mass-exact))<1e-14
 gap=np.min(abs(w[~mask]-np.sqrt(5)));T=1e4/gap
 scaled=2*np.pi/T*density(w,W,np.sqrt(5),T);err=np.max(abs(scaled-exact));maxatom=max(maxatom,err);assert err<1e-7
 print('finite',N,'gap',gap,'T',T,'mass',mass,'scaled density',scaled,'err',err)
maxenergy=maxtrace=maxref=0.
for a in profiles.values():
 N=48;b=2-a;w,W=grid(N,a);ws=np.sqrt(1+4*a)
 def L(q):return 5*q-a*(np.roll(q,1,0)+np.roll(q,-1,0))-b*(np.roll(q,1,1)+np.roll(q,-1,1))
 for diff in (False,True):
  v0=np.zeros((N,N));v0[0,0]=1
  if diff:v0[2,0]=-1;v0/=np.sqrt(2)
  traces=[]
  for dt in (.02,.01):
   q=np.zeros_like(v0);v=v0.copy();tr=[];en=0.;te=0.
   for k in range(round(16/dt)+1):
    if k%round(.2/dt)==0:
     t=k*dt;obs=np.sum(v*v0);exact=np.mean(np.cos(w*t)*(W if diff else 1));tr.append(obs);te=max(te,abs(obs-exact));en=max(en,abs(np.sum(v*v+q*L(q))-1))
    if k==round(16/dt):break
    v-=dt/2*L(q);q+=dt*v;v-=dt/2*L(q)
   traces.append(np.array(tr));maxenergy=max(maxenergy,en);maxtrace=max(maxtrace,te);assert en<.001 and te<.001
  ref=np.max(abs(traces[0]-traces[1]));maxref=max(maxref,ref);assert ref<.001
print('max slope relative',maxrel,'max grid',maxgrid,'max atom error',maxatom,'max energy',maxenergy,'max trace',maxtrace,'max time refinement',maxref)
~~~

## Numeric receipts
profile/saddle: Cw, point slope, differential slope, final point/differential density
equal E5: .2265610542 .22656116 .00112057 1.92045773 .90546723
split E3: .1013211836 .10128901 .00077561 .99606864 .58223051
split E7: .1547706645 .15490924 .00181153 1.45581999 .88893775
power E2.41421356: .1031707939 .10314664 .00100170 .97280386 .57565669
power E7.58578644: .1828812728 .18311067 .00314983 1.61951980 1.01946054
random a=.2855607946667233 E2.14224318: .1059727752 .10595515 .00119977 .97660842 .58466654
random E7.85775682: .2029594211 .20327196 .00440323 1.73827672 1.11829525
N 16/32/64/128 smallest detunings .03378684935/.008576635617/.002152419748/.000538623490; scaled-density maximum errors 9.87665574e-10/3.64157447e-10/7.00110837e-11/1.60353397e-11.
Final max slope relative .0015399064989973787; grid 3.9968028886505635e-15; atom 9.876655743257245e-10; energy .00046567539441921824; trace .0006206283446027056; time refinement .0004654644215087156.

RESUME HERE: M128 conservative window assignment complete locally. Manager audit finite-array atom formula and order of limits; avoid redoing M128 continuum quadratures. Next wait for independent certification assignment, without duplicating M129 hard rods. No fundamental notification warranted. 
