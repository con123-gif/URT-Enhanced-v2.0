# PA88 — audit of physical log-clock spectrum, resolved low-frequency sidebands and symmetry scope
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the ideal M87/M88 oscillator and receiver theorem; P1/G1 OPEN. Manager handoff, not a claim of novelty or fundamental law.

Preflight: AGENTS, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY 61459cfd, BOARD c09c9d52c32eece20573684db4e4ada1a6f2e68c (M88 tail), PA87 9d8f38e053b1f910798fbd9c323b8f39d1da2a46, AUDIT tail, OBLIGATIONS tail, CI summary 6fa26ddf (run 47509297062, unrelated pre-existing Cathedral checks). Current conversation and directory listing consulted; full earlier transcripts and all peer auxiliary files not recovered, no exhaustive historical or literature novelty claim. M87 engineered sextic clock, PA87 linear radiation instability, M88 leading physical Fourier logarithm and Mellin lattice; the resolved bounded Fourier residual below is additional within that architecture. Preserve old gates, board, workflows and other owners' files.

## Independent audit M88
Accept within ideal linkage. Let R be the M87 half-turn amplitude ratio, B=R^-2, c=T/(B-1), x=1+t/c, y=q(t)^2/A^2. Homogeneity and uniqueness give y(Bx)=y(x)/B and y'(Bx)=y'(x)/B^2. Base variation is exactly 1+1/B (one zero crossing), so the stated tail bound follows by summing complete scale intervals from the preceding scale boundary. Integration by parts with exp(-i epsilon x) gives J=-exp(-i epsilon)+i epsilon G and physical velocity F/(a A^2)=exp(i epsilon)J, signs correct. For epsilon>0 the G recurrence is valid for improper integrals by the tail bound. J is absolutely integrable, so ordinary Fourier transform continuous, no delta lines. Mellin transform of y' for Re s<2 follows by geometric series; base integral at s=2 equals -I(0), so real pole is not cancelled. The real-pole statement does not imply all nonreal poles survive. Leading logarithm is shared by monotone y=1/x. No stationary or arithmetic spectrum identification. Independent numerical test below uses a distinct Fourier-series/Gamma method, not a replay of M88 quadrature code.

## New discriminator: full bounded log-periodic residual and its asymmetric Fourier sidebands
Let L=log B, nu_n=2pi n/L, and P(v)=exp(v)y(exp(v)) periodically extended. Smooth matching to all orders follows from exact scaling and smooth ODE; hence Fourier coefficients c_n decay faster than every power, c_-n=conj(c_n), c_0=C>0. For epsilon=omega c>0, define
 G(epsilon)=int_1^infty y(x) exp(-i epsilon x) dx.
Then with Euler constant gamma_E,
 G(epsilon)=C log(1/epsilon)+K+sum_(n!=0) c_n Gamma(i nu_n) exp(pi nu_n/2) exp(-i nu_n log epsilon)+r(epsilon),
 K=-C(gamma_E+i pi/2)-sum_(n!=0)c_n/(i nu_n),
 |r(epsilon)| <= epsilon sum_n |c_n|.                                      (PA88.1)
All frequencies dimensionless (log argument epsilon), no fit, material or prime data inserted. The positive and negative n harmonic magnitudes of the complex residual satisfy, when c_n!=0,
 |sideband_-n|/|sideband_n|=exp(-pi nu_n), n>0.                              (PA88.2)
This is an asymmetry of a complex residual on the logarithm of positive physical Fourier frequency, not a violation of real-signal Fourier conjugation or physical reciprocity.

Proof: use a positive Abel regulator exp(-eta x). For z=i nu, nu!=0, integrate x^(z-1) exp(-(eta+i epsilon)x) on [1,infinity). For Re z>0 this is Gamma(z)(eta+i epsilon)^(-z)-int_0^1 x^(z-1) exp(-(eta+i epsilon)x) dx. Subtract 1 from the lower-integral exponential, leaving 1/z; both sides continue analytically to Re z>-1 except the removable z=0 combination. Principal branch at eta+i epsilon in first quadrant. Let eta->0+: integration by parts bounds the large-x tail uniformly (|x^(i nu-1)|=1/x and derivative integrable); hence the Abel limit equals the ordinary improper integral. The residual lower integral has modulus <=epsilon on Re z=0 by |exp(-i epsilon x)-1|<=epsilon x. At z=0 the cancelling expansion Gamma(z)=1/z-gamma_E+O(z) and (i epsilon)^(-z)=1-z(log epsilon+i pi/2)+O(z²) gives the constant-mode formula. Termwise summation justified at fixed epsilon by integrating the Fourier tail by parts on [1,infinity): tail function and derivative bounded by x^-1 sum |c_n| and x^-2 sum (1+|nu_n|)|c_n|, respectively. Uniform convergence of the final harmonic expansion follows from |Gamma(i nu)|²=pi/(|nu| sinh(pi |nu|)) via reflection/recurrence, and the rapid coefficient decay. This also yields (PA88.2). No analytic continuation across an unverified zeta domain is used.

Since q crosses zero but starts nonzero, P is nonconstant; some c_n !=0. Gamma has no zeros and thus some residual harmonic survives exactly. The constant power-law control y=1/x has no nonzero harmonics, although the leading logarithmic correction is identical. Other p in y=x^-p give different leading powers (M88), not this periodic residual. Random material controls vary B and all frequency spacings. The residual is an ordinary mechanical signature of discrete scaling, not the Riemann zero spectrum. Physical measured quantity is F/(a A²)=-1+i epsilon exp(i epsilon)G. Measure complex outgoing velocity spectrum, independently calibrate first half-turn T, B, time zero and a A²; form G=(F/(a A²)+1)/(i epsilon exp(i epsilon)), subtract C log(1/epsilon)+K, then compare to predicted periodic curve from a single measured half-turn. Require finite-window error control (M88 tail), detector dynamic range growing as epsilon^-1 to resolve O(epsilon) residual in F. Negative log-sideband can be extremely small; not asserted independently resolved experimentally. Monotone power control and varied material ratio are essential. No claim of prime or zeta emergence.

## Symmetry audit
Ordinary reflection q->-q can forbid an odd port displacement if port is even, so Y~q² is symmetry-compatible, but it permits quadratic positive stored energy and, for an odd spring displacement, X~q. More generally any finite-dimensional real compact linear symmetry representation admits a positive definite invariant quadratic form by group averaging a Euclidean norm. Therefore such symmetry alone cannot forbid quadratic restoring energy; the sextic leading stiffness requires an additional geometric constraint, zero mode, or constitutive mechanism. This does NOT rule out nonlinear constraints, exact translations, gauge redundancy, or higher-order mechanisms. For an unstretched Hookean central spring network along an affine displacement r_i(q)=r_i(0)+q u_i with every rest length l_e>0, a linear soft mode has r_e·u_e=0 on every edge. Then extension=sqrt(l_e²+q²||u_e||²)-l_e=q²||u_e||²/(2l_e)+O(q⁴). Total quartic coefficient sum_e K_e||u_e||⁴/(8l_e²) is positive unless every relative displacement is zero, in which case the springs are unchanged exactly along that affine path. Thus a nontrivial sextic stiffness cannot arise on a straight soft path in this positive unstretched central-force family. Curved paths with relaxed auxiliary coordinates, prestress, and singular constraint manifolds are excluded from the theorem. Next seek curved mechanisms with second-order compatibility and third-order incompatibility, plus a symmetry-even radiation port, rather than infer impossibility from the affine result.

## Executed experiment (local container Python, NumPy/SciPy, OPENBLAS_NUM_THREADS=1)
16 independent base half-turn ODE integrations (8 material profiles including 4 seeded random controls, two tolerances); 72 direct complex Fourier comparisons at three epsilon scales and three log phases. Max relative energy discrepancy 1.82076576e-14; return/c refinement 3.10862447e-15; max coefficient resolution/discarded discrete-tail metric 3.24437498e-13. Max absolute asymptotic residual 4.20103423e-4 (predicted O(epsilon), not numerical error), max ratio to analytic remainder plus cutoff bound .406126338. All programmed assertions passed. Representative D=1.4,2,2.6,3: nu1=6.78984836,4.24264069,2.64127457,1.73205081; predicted positive residual harmonic magnitudes .23284961,.28961392,.34898989,.38676692; analytic negative/positive ratios 5.44617e-10,1.62720e-6,2.49062e-4,.00433342. The four random controls give nu1 2.99314269,3.73145469,2.36878228,2.60673120. Monotone p=1 control checked at three epsilons via exponential integral. No interval-certified Fourier truncation, no independent long-duration physical integration (later periods scaled analytically), no lab, no CI replay of this certificate. Chosen linkage architecture, random controls only, not a physical law of RH. Full actual script follows.

~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import loggamma
from scipy.constants import physical_constants
rng=np.random.default_rng(88120548)
profiles=[(1.,1.,d) for d in [1.4,2.,2.6,3.]]
for _ in range(4):
 m,k=rng.uniform(.6,1.8,2);profiles.append((m,k,rng.uniform(1.6,2.9)*np.sqrt(m*k)))
err=np.zeros(5); count=0; amps=[]
for m,k,d in profiles:
 def rhs(t,s):
  q,v,W=s;return v,(-k*q**5-d*q*q*v)/m,d*q*q*v*v
 def turn(t,s):return s[1]
 turn.direction=1;turn.terminal=True
 r=np.exp(-np.pi*d/(3*np.sqrt(12*m*k-d*d)));b=r**-2;L=np.log(b)
 def solve(tol):
  s=solve_ivp(rhs,[0,100*np.sqrt(m/k)],[1.,0.,0.],events=turn,rtol=tol,atol=tol/100,dense_output=True,method='DOP853',max_step=.06*np.sqrt(m/k));assert len(s.t_events[0])==1 and s.y[0,-1]<0
  e=m*s.y[1]**2/2+k*s.y[0]**6/6+s.y[2];return s,s.t[-1]/(b-1),max(abs(e/(k/6)-1))
 s,c,e=solve(2e-12);sr,cr,ee=solve(2e-13);count+=2;err[0]=max(err[0],e,ee);err[1]=max(err[1],abs(s.y[0,-1]+r),abs(sr.y[0,-1]+r),abs(c/cr-1))
 def coeff(s,c,N):
  v=np.arange(N)*L/N;x=np.exp(v);P=x*s.sol(c*(x-1))[0]**2
  return np.fft.fft(P)/N
 cs=coeff(s,c,2048);cf=coeff(sr,cr,4096);n=np.arange(-64,65);nu=2*np.pi*n/L;mask=n!=0
 cn=cs[n];cn2=cf[n];err[2]=max(err[2],max(abs(cn-cn2)),sum(abs(cs[65:-64])))
 C=cn[64].real;freq=nu[mask];cc=cn[mask];g=np.exp(loggamma(1j*freq)+np.pi*freq/2);K=-C*(np.euler_gamma+1j*np.pi/2)-sum(cc/(1j*freq))
 def pred(eps):return C*np.log(1/eps)+K+sum(cc*g*np.exp(-1j*freq*np.log(eps)))
 def y(x):return s.sol(c*(x-1))[0]**2
 def direct(eps):
  res=0j;scale=1.;Xtarget=2e7/eps
  while scale<Xtarget:
   hi=min(b,Xtarget/scale);w=eps*scale
   if w<.1:
    re=quad(lambda x:y(x)*np.cos(w*x),1,hi,epsabs=2e-11,limit=200)[0];im=quad(lambda x:y(x)*np.sin(w*x),1,hi,epsabs=2e-11,limit=200)[0]
   else:
    re=quad(y,1,hi,weight='cos',wvar=w,epsabs=2e-11,limit=200)[0];im=quad(y,1,hi,weight='sin',wvar=w,epsabs=2e-11,limit=200)[0]
   res+=re-1j*im;scale*=b
  return res
 for eps0 in [1e-3,1e-5,1e-7]:
  for frac in [0.,.2,.6]:
   eps=eps0*np.exp(-frac*L);obs=direct(eps);p=pred(eps);delta=abs(obs-p);bound=eps*sum(abs(cn))+b*(1+(1+1/b)/(1-1/b))/2e7
   assert delta<bound+2e-8,(delta,bound,eps)
   err[3]=max(err[3],delta);err[4]=max(err[4],delta/(bound+2e-8))
 j=np.where(n==1)[0][0];A=abs(cn[j]*np.exp(loggamma(1j*nu[j])+np.pi*nu[j]/2));ratio=np.exp(-np.pi*nu[j]);amps.append((d/np.sqrt(m*k),b,nu[j],A,ratio))
 assert A>1e-4
from scipy.special import exp1
for eps in [1e-3,1e-5,1e-7]:assert abs(exp1(1j*eps)+np.euler_gamma+np.log(eps)+1j*np.pi/2)<=eps*1.00001
print('integrations',count,'direct Fourier comparisons',len(profiles)*9,'max energy, return/refinement, coeff resolution/tail, residual, bound ratio',err)
print('D, B, nu1, positive harmonic magnitude, negative/positive ratio',amps)
assert max(err[:3])<1e-8
~~~

RESUME HERE: manager can use PA88.1 to distinguish a real discrete-scale clock from monotone power-law radiation, but not to infer prime modes. Audit next independently generated curved central-force mechanism or many-mode mixing; no repeated engineered clock scans. This is supporting mathematics/physical prediction within chosen model, below the user's substantial fundamental-discovery or decisive broad-falsification notification threshold. No changes to schedules or old project.
