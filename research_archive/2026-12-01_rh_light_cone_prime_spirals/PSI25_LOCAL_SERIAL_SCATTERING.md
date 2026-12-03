# PSI25 — 2026-12-03 — signed cancellation in local lossless serial scattering

Preflight: AGENTS 8db0201d, continuity 61459cfd, BOARD latest P-M30 and earlier branching assignments, SPIRAL_INTERACTIONS tail PSI21, PSI24_MANY_CHANNEL_LIMIT blob b50fad9b21095f500662736c8c6bf7616aa68143, preceding commit c3d5d3037a4f2d7dbf98c67cd08e28e27d5d1c97. PSI24 completed current many-channel escape assignment; retire saddle parameter sweeps as it requests. This is a separate local 1D serial waveguide with repeated reciprocal reflection, not SC6/7 branching graph statistics, manager gauge susceptibility or hyperbolic return trace. Full old transcripts and other specialist separate files not exhaustively checked. Prior related literature: Uitham and Hoenders, Transmission coefficient of a one-dimensional layered medium from a light-path sum, DOI 10.2971/jeos.2008.08013 (abstract checked); Park et al., arXiv:2211.02532 (abstract checked, transmission statistics). No priority claim.

## Native physical model

Piecewise homogeneous lossless transmission line, with positive local inductance and capacitance per length, impedance Z=sqrt(L/C), wave speed c=1/sqrt(LC); real flux-normalized amplitudes at each ideal interface obey symmetric unitary scattering S_j=[[r_j,t_j],[t_j,-r_j]], r_j=(Z_next-Z_prev)/(Z_next+Z_prev), t_j=sqrt(1-r_j²). Sign convention for reflection fixed by this equation. Between interfaces one-way flight time tau_j>0 (distance divided by local speed). Wave equation locally conservative; energy flux continuity, static interfaces, no gain, no external time variation, no dynamic interface backreaction. Real angular frequency omega has units inverse time; omega*tau dimensionless; reflectivities dimensionless. Static structure selected independently, with matched leads if sum atanh(r_j)=0. Use fixed time unit for numbers. No arithmetic target in native PDE.

Write R_j for reflection from the substack starting at interface j and T_j for its transmitted power. With u_j=exp(2i omega tau_j) R_(j+1), R_j=(r_j+u_j)/(1+r_j u_j), T_j=(1-r_j²)T_(j+1)/|1+r_j u_j|², last R_N=r_N,T_N=1-r_N². Derivation sums repeated reflections (right-side reflection of interface j is -r_j). This is a reciprocal multiple scattering mechanism, not an incoherent cascade. For real omega, |R_j|²+T_j=1 exactly by the disk automorphism identity. In the upper half omega plane, R_j is analytic and |R_j|<=1 by backward induction; each exponential decays as exp(-2 tau_j Im omega). No pole or logarithmic branch obstruction because |r_j u_j|<=|r_j|<1.

## Exact signed broadband cancellation (no random phase assumption)

Define F_j(z)=log(1+r_j exp(2iz tau_j) R_(j+1)(z)) using the analytic logarithm defined by its power series about 1. Then log T_1(omega)=sum log(1-r_j²)-2 Re sum F_j(omega). For real omega and y>=0,
|F_j(omega+iy)| <= sum_(k>=1)|r_j|^k exp(-2 k tau_j y)/k.
Integrate F_j around the rectangle with real interval [a,a+Omega] and upper side at height H. Upper side vanishes as H->infinity for fixed Omega; vertical side absolute integral <= Li_2(|r_j|)/(2 tau_j). Cauchy's theorem, followed by real part, proves the deterministic bound

| (1/Omega) int_a^(a+Omega) log T_1(omega) d omega - sum_j log(1-r_j²) |
<= (2/Omega) sum_(j<N) Li_2(|r_j|)/tau_j.

All finite stacks, arbitrary positive propagation delays, any bandwidth location. Both sides dimensionless. This holds even when echoes are perfectly coherent and their times are commensurate. Not a statement about arithmetic zero cancellation. Physical prediction: measure single-interface power coefficients and group delays independently in ideal nondispersive lines, then broadband mean log transmitted power approaches the sum of single-interface log powers with the above guaranteed bound. No claim of a realistic infinite bandwidth, frequency-independent loss over arbitrary scales, or thermal equilibrium.

For just two interfaces, C=-2 Re log(1+r_1 r_2 exp(2i omega tau)), with exact complete-period mean zero and mean-square 2 Li_2((r_1 r_2)^2), by orthogonality of the Fourier series. For general stack, each F_j has a convergent expansion in monomials in z_l=exp(2i omega tau_l) with nonnegative integer exponents and at least one power of z_j. Indeed the recursive disk maps are analytic on the closed polydisk and, by compactness and finite recursion with denominators uniformly nonzero, on a slightly enlarged polydisk. Hence only positive sums of physical delays enter F_j. No finite-sample cancellation assumption. If all delays equal tau, every echo harmonic lies on the single additive frequency lattice in the variable omega (conjugate time lengths 2 k tau); it cannot contain both log 2 and log 3 up to one fixed positive rescaling since integer powers of 2 and 3 cannot agree. Thus local multiple reflections plus deterministic signed log cancellation do not suffice to select prime-log modes. Generic delay sums have support fixed by independently chosen geometry, not a derived arithmetic structure. A phi-spaced control is only a prepared geometry; this is not a demonstration of spontaneous phi selection.

## Executed physical-model certificate

Local Python NumPy/SciPy, /tmp/psi25.py, exit 0. Frequency-domain solutions of the exact conservative wave equation with ideal static boundary scatterers, not ODE trajectories or lab data. Four fixed 8-interface stacks with equal, golden-geometric, power-law and seeded random delays, three bandwidths (32pi,256pi,2048pi) and doubled quadrature resolution, 40 independent transfer-matrix comparisons, eight further seeded randomized matched stacks, three two-interface analytic variance comparisons. All assertions passed. Maximum flux identity error 2.88658e-15; transfer-matrix log power difference 1.55432e-15; largest mean error .00373724 across scans. At Omega=2048pi: (mean error, analytic bound, variance, variance minus uncentered sum of diagonal C_j²):
equal (7.583e-14,.000710801,1.34155636,1.06815721);
golden (2.89145e-5,.000736977,.349215665,.001302789);
power (3.70328e-5,.000744231,.345262101,-.002676773);
random (3.74142e-6,.000901561,.347789751,-.000275334).
Last quantity includes subtraction of the squared total finite-window correction mean, not pure uncentered cross term. At equal delays complete periods give zero correction mean but large coherent covariance. Equal-time log-power variance is ~3.86 times random-delay finite sample variance although mean is the same. No inference of asymptotic independence from small finite covariance. Two-interface variance measured .012820538464800253, .369714886996963, .9231759605198924, vs predicted .012820538464800173, .36971488699696314, .9231759605198935. Quad refinement at largest bandwidth max 1.543e-7 (equal); at all bandwidths up to 1.756e-5. NumPy trapz deprecation warnings only, no numerical warnings; replace with trapezoid on newer NumPy. Numerical integration errors are not certified rigorous bounds, but analytical mean bound is independent of them. No CI or lab claim.

Reproduction (same executed operations, comments shortened):
~~~python
import numpy as np
from scipy.special import spence
from math import pi
rng=np.random.default_rng(20261203)
def calc(r,tau,w):
 r=np.array(r); R=np.full_like(w,r[-1],dtype=complex); logT=np.full_like(w,np.log1p(-r[-1]**2),dtype=float)
 cs=[]
 for a,b in zip(r[-2::-1],np.array(tau)[::-1]):
  u=np.exp(2j*w*b)*R; f=np.log1p(a*u); cs.append(-2*f.real);logT+=np.log1p(-a*a)-2*f.real;R=(a+u)/(1+a*u)
 return logT,R,np.array(cs)
def matrix(r,tau,w):
 M=np.eye(2,dtype=complex)
 for j,a in enumerate(r):
  M=M@np.array([[1,a],[a,1]])/np.sqrt(1-a*a)
  if j<len(tau):M=M@np.diag([np.exp(-1j*w*tau[j]),np.exp(1j*w*tau[j])])
 return -2*np.log(abs(M[0,0]))
N=8
h=np.array([.32,-.32,.22,-.22,.41,-.41,.27,-.27]);r=np.tanh(h)
phi=(1+np.sqrt(5))/2
cases=[('equal',np.ones(7)),('golden',phi**np.linspace(-1,1,7)),('power',np.linspace(.7,1.4,7)**2),('random',rng.uniform(.45,1.8,7))]
mxflux=mxmat=mxmean=0
for name,tau in cases:
 for W in [32*pi,256*pi,2048*pi]:
  n=2**int(np.ceil(np.log2(W/.025)));w=np.linspace(0,W,n+1)
  L,R,C=calc(r,tau,w);flux=np.max(abs(np.exp(L)+abs(R)**2-1));mxflux=max(mxflux,flux)
  target=np.log1p(-r*r).sum();mean=np.trapz(L,w)/W;coarse=np.trapz(L[::2],w[::2])/W;err=abs(mean-target);bound=2*np.sum(spence(1-abs(r[:-1]))/tau)/W
  assert err<bound+2*abs(mean-coarse)+1e-10; assert flux<1e-11
  v=np.trapz((L-mean)**2,w)/W;cv=np.sum(np.trapz(C*C,w,axis=1)/W);mxmean=max(mxmean,err)
  print(name,round(W,3),'mean_err',err,'bound',bound,'quad',abs(mean-coarse),'variance',v,'diag',cv,'cross',v-cv)
 for w0 in rng.uniform(0,30,10):
  L0,_,_=calc(r,tau,np.array([w0]));e=abs(L0[0]-matrix(r,tau,w0));mxmat=max(mxmat,e);assert e<1e-11
for a,b in [(0.2,0.4),(.6,-.7),(.8,.8)]:
 w=np.linspace(0,pi,32769);L,R,C=calc([a,b],[1.],w);v=np.trapz(C[0]**2,w)/pi;target=2*spence(1-(a*b)**2);assert abs(v-target)<1e-12;print('two',a,b,v,target)
for j in range(8):
 h=rng.uniform(-.45,.45,8);h-=h.mean();r=np.tanh(h);tau=rng.uniform(.4,2,7);W=512*pi;w=np.linspace(0,W,131073);L,R,C=calc(r,tau,w);e=abs(np.trapz(L,w)/W-np.log1p(-r*r).sum());bound=2*np.sum(spence(1-abs(r[:-1]))/tau)/W;assert e<bound+1e-7;mxflux=max(mxflux,np.max(abs(np.exp(L)+abs(R)**2-1)));print('random_stack',j,e,bound)
print('maxflux',mxflux,'maxmatrix',mxmat,'maxmean',mxmean)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this bounded analytic cancellation result and exact two-interface variance; independent audit pending. Established optical interference framework, no new fundamental law claimed. P1 OPEN. No notification warranted. Manager handoff: exact broadband additivity can occur with enormous *noncanceling second moments*, including in equal delay stack that cannot support both log2 and log3. It is physically measurable and does not use a random phase axiom, but is not an RH-specific selection mechanism. No more static stack parameter sweeps. Next subject to BOARD: look at actual reciprocal dynamic boundary motion, whether conserved momentum/energy gives a new inelastic frequency-mixing selection rule rather than a predetermined additive echo lattice; no fitted target spectra. Previous archive, shared board, protected workflows and schedules unchanged.