# P-A17 — 2026-12-02 UTC — independent cusp audit and exact local threshold node

Manager handoff. Read root AGENTS.md, CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md (eb517b145b73c80b2300e113dc270b75429112ae, P-M17), AUDIT.md (e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f), AUDIT_PA14.md, SCATTERING_PS15.md (88fcf4170de9cce6d52f6533df7ad67cd3ebb893), SCATTERING_PS16.md (e8f22080dc1be754f4528bca0b904add2596ff7a). Blob identifiers, not commit IDs. Supplied conversation used; full older discussions and unrelated Cathedral queues not freshly recovered. Known modular scattering constant term independently checked against Borthwick, Spectral Theory on Hyperbolic Surfaces, slide 64: https://math.dartmouth.edu/~specgeom/Borthwick_slides.pdf#page=64 . Special height also appears in the distinct Lagarias–Suzuki constant-term zero problem: https://arxiv.org/abs/math/0412039 . No literature-priority claim. No protected files, physical gates, schedules or board edits. P1 OPEN.

## P-M17 independent audit — AGREE scoped

Let c|N, e=N/c, N squarefree, d|N. The bottom entry and top entry of first column of diag(d,1) M_c have gcd gcd(da,c)=gcd(d,c)=g by det(M_c)=1. Integer determinant-one left reduction to upper triangular yields diagonal g,d/g (choose positive g); multiplication by diag(sqrt(e),1/sqrt(e)) gives height factor eg²/d. Prime-by-prime this equals ed/gcd(e,d)², an integer. The horizontal shift does not affect averaging: an integer nonzero frequency multiple averages to zero on the normalized period. Thus the constant-term A matrices and their tensor-product factorization follow in Re s>1, then by meromorphic equality where defined, not by continuing a truncated series. The squarefree cusp labels are the standard Gamma_0(N) classification; no extension to repeated primes asserted. For Re s>1, the local primitive-bottom-row coset sum restricted to valuation at least j is geometric, with ratio (p-1)p^((j-1)(1-2s))/(p^(2s)-1), agreeing with the manager formula. On the physical line, A is invertible and D=Abar A^-1 diagonal in a fixed Hadamard basis, hence unitary. Multiplication of the entire output by a common unimodular factor leaves all simultaneous same-frequency intensity measurements invariant, including coherent input superpositions and postmixing with frequency-local passive optics. It does not leave an external reference interference term or cross-frequency phase invariant. No claim that geometry changes preserving topology preserve the scalar factor.

Independent numerical replay: direct gcd counts of all primitive residues (not totient sieve) at c<=1000,4000, 11 levels, two s: 44 comparisons. Maximum relative errors .0077716550/.0014819706 at s=1.6, .0003467334/.0000219111 at s=2+.3i. Independent slab transfer using displacement and stress (u,b u_x/k), instead of manager's four-amplitude match, at 16 labels (6 integer, 10 continuous random) and 47 k: 752 checks, max matrix error 1.3654e-15, flux defect 6.6613e-16. Slab with positive material response reproduces the relative response after common phase and output permutation. No arithmetic emergence inferred.

## PS15/16 independent sign and threshold audit — AGREE scoped

For exp(+i omega t), outward exp(-ikr), outgoing pole Im k>0 near k>0 indeed gives Im omega>0 and decay. K_(ik)(z) integral with cos(kt) is analytic in k for z>0, differentiated in z under superexponential domination; log derivative can have poles at zeros. Schur uses transpose (not adjoint) off real axis. At simple pole residue conversion Res_omega=(k_p/omega_p)Res_k is correct. Finite numerical mesh does not certify an exact continuum pole. For PS16's exp(-i omega t) retarded convention, G=(d-ik)^-1 and Im G=k/(d²+k²) for real regular d. Spectral variable lambda=omega² gives the 2/pi factor in the causal wave impulse kernel. The powers t^-1/2 and t^-3/2 follow for d0=0 and finite nonzero d0 respectively; **a singular d at threshold is a distinct case**. PS16 did not claim to cover it. Below is a new control for that case on the SAME modular geometry, with exact known scattering as an independent calibration benchmark only.

## New exact local detector-node prediction (not a new fundamental law)

Consider the modular even Neumann half-domain, constant cusp mode, dimensionless curvature -1 and mass cutoff m=1/2. Physical time t_phys=ell*t/c_wave. At a ring of height Y>1, the reference-normalized +i omega t reflection is R_Y(k)=Y^(-2ik) Lambda(1-2ik)/Lambda(1+2ik), Lambda(s)=pi^(-s/2)Gamma(s/2)zeta(s). This follows from the geometric Eisenstein constant term and its functional equation. We do not assume RH. For the retarded -i omega t response and ring-constant forcing normalized as in PS16, G=(d-ik)^-1. On real k the corresponding R is conjugate of R_Y. Since 1+R=-2ik G, unitarity gives the exact local spectral density

    Im G_Y(k)=|1+R_Y(k)|²/(4k).                 (PA17.1)

This is a collocated ring force/displacement observable, not reflection intensity (always one) or scattering trace. The formula remains regular at poles of the Schur chart by using the scattering expression. No nonconstant angular response is claimed; the source/readout are angular averages.

Let B(z)=z Lambda(1+z), analytic near zero with B(0)=1. Its log has real Taylor coefficients; write b_j=[z^j]log B(z). Using the Laurent convention zeta(1+z)=1/z+gamma-gamma_1*z+gamma_2*z²/2+..., one obtains
    b_1=gamma/2-log(2)-log(pi)/2,
    b_3=gamma_2/2+gamma*gamma_1+gamma³/3-7*zeta(3)/24.
The gamma-function contribution uses psi''(1/2)=-14*zeta(3). Let Y_*=exp(-2b_1)=4*pi*exp(-gamma), delta=log(Y/Y_*). Then
    R_Y(k)=-exp[-2i delta k+16i b_3 k³+O(k^5)].
Therefore for fixed delta !=0, Im G_Y=delta² k+O(k³). At the unique exact height Y_* the linear phase term vanishes and
    Im G_(Y_*)(k)=64 b_3² k^5+O(k^7).           (PA17.2)

b_3 is strictly negative. A simple rigorous bounding method uses Stieltjes constants as the limit S_N - log^(j+1)(N)/(j+1), S_N=sum_{n<=N} log^j(n)/n. For N>=exp(j), the decreasing summand bounds the limit within [S_N-integral-f(N), S_N-integral]. For zeta(3) bound tail by 1/(2N²). Executed interval arithmetic at N=1000 gives b_3 in [-.347500,-.319247], excluding zero; 55-digit evaluation gives -.3333703860771507. The intervals use mpmath.iv arithmetic for finite logs and arithmetic; this is not a formal interval-proof package validation, but the analytic remainder bounds are explicit.

At Y=1.25, d0=1/log(Y/Y_*)=-.5778125646674622, agreeing with PS16 N52 value -.5778157019 to relative 5.43e-6. This independently calibrates that FEM result without rerunning its solver. At Y_* the Schur d behaves as -1/(8 b_3 k²), so PS16's finite-d0 expansion cannot be extrapolated there. The node is a change of actual local readout position, not a mere scattering reference-plane convention: moving a phase reference without moving the force/readout would not change the observable.

For frequency omega=sqrt(k²+m²), k~sqrt(2m)*sqrt(omega-m). A smooth threshold spectral window equal to one near m, with sufficiently smooth compact support, yields for any causal drive F(m)!=0:
    Z_Y(t)~ (2/pi) C (2m)^(j/2) Gamma(1+j/2) F(m)
              exp[i(mt+pi(1+j/2)/2)] t^(-1-j/2)
where (j,C)=(1,delta²) ordinarily, (5,64 b_3²) at the node. Thus local continuum amplitude changes from t^-3/2 to t^-7/2 while geometry, positive energy, and physical cutoff are unchanged. Exact prediction for a threshold-windowed continuum diagnostic; no claim of full unfiltered late-time asymptotic or of stability under arbitrary geometry perturbations. Since the node relies on the known modular constant term, no independent arithmetic emergence. The root height is an analytic prediction, not fit, but deliberately selecting it is not physical self-selection.

**Discrete-mode control**: in a finite-area Neumann half-domain the constant zero eigenfunction has normalized squared ring coupling c/A, c=1/(2H), A=pi(1/2-1/q), for the source normalized by c. Integrating the wave equation over the domain gives q_const''=(c/A)f(t). PS16's unbalanced gamma force therefore produces a linear-in-time constant-mode displacement in the full unprojected wave, even though continuum decay was correctly isolated. To avoid this obstruction physically choose g(t)=1_(t>=0) t^9 exp(-t)/9!, f=g''. Because g(0)=g'(0)=0 and both decay, the constant response is exactly (c/A)g(t), with no residual displacement or velocity; net impulse and first temporal moment vanish. F(omega)=-omega²/(1+i omega)^10, nonzero at m. Other discrete modes, if coupled, still require independent projection/notches; the constant mode is not the only possible issue. This is a source-control prediction, not a claim of full Hecke continuum simulation.

**Physical discriminator**: construct the same modular geometry wave analogue with independently calibrated curvature ell and speed. Apply ring-uniform balanced drive and measure normalized local ring displacement at several actual heights, including Y_*≈7.05550795545 and heights offset by known log ratio. Keep curvature, bulk material, boundary conditions and frequency threshold c_wave/(2ell) unchanged. Extract low-frequency local admittance Im G versus calibrated radial k; predicted threshold slopes are 1 and 5, not inferred from a log-clock transformation. A threshold-windowed readout yields corresponding amplitude powers 3/2 and 7/2. Finite loss, imperfect ring uniformity, finite cusp truncation, height errors, phase calibration, source/readout response and bound-mode subtraction matter. For nonzero delta the eventual leading term returns to k; near node the competing terms are approximately k(-delta+8 b_3 k²)², so frequency range must be specified. A phase reference shift alone is a negative control. This is a concrete additional observable-specific falsification of a universal threshold exponent, not a falsification of RH-as-physics. No actual lab data.

## Executed independent receipts

Local Python 3, numpy/scipy/mpmath, OPENBLAS_NUM_THREADS=1, /tmp/pa17.py exit 0. Coset and transfer receipts above. Exact-phase benchmark (uses zeta only to calibrate the known modular geometry, not to generate an autonomous new model) evaluated at 5 k and 3 actual heights Y=1.25,Y_*,Y_*exp(.05). At k=.001 density/leading ratios .9999959196063,.9999952005564,1.000106680279; at .0001 .9999999591959,.9999999520054,1.000001066777. All flux/threshold assertions passed. Interval bounds gamma [ .57671558,.57771559], gamma_1 [-.07627022,-.06936246], gamma_2 [-.03355174,.01416536].
Windowed Fourier diagnostic used 301 spectral samples per height and cubic spline of density/k^j, causal balanced gamma force, C^3 polynomial taper (not a causal full output). At t=200,500,1000,2000, ordinary height ratios 1.09280-.04005i,1.02476-.00985i,1.01216-.00540i,1.00603-.00271i; node ratios -4.03714-4.37477i,.63284-1.41454i,.65860-.32001i,.85685+.02500i. Node tail is much weaker; finite window/taper and numerical accuracy limits are substantial and the early node numbers are not evidence for fitted asymptotics. Last node ratio meets pre-set .15 absolute test but does not certify numerical convergence; rely on exact endpoint derivation and density checks, not this Fourier proxy. No independent FEM rerun or CI claim. Earlier generic power/random controls retained; this adds same-geometry readout control and randomized slab replay.

## Reproduction (executed)

~~~python
import numpy as np, mpmath as mp
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.special import gamma
mp.mp.dps=55; mp.iv.dps=35
C=4000
counts=np.array([np.count_nonzero(np.gcd(np.arange(1,c+1),c)==1) for c in range(1,C+1)])
levels=[2,3,5,6,10,15,30,4,8,9,12]
def factor(n):
 for p in range(2,n+1):
  j=0
  while n%p==0:n//=p;j+=1
  if j:yield p,j
  if n==1:break
for s in [1.6,2+.3j]:
 for cut in [1000,C]:
  a=counts[:cut]*np.arange(1,cut+1,dtype=float)**(-2*s); den=a.sum();errs=[]
  for N in levels:
   direct=a[N-1::N].sum()/den
   pred=np.prod([(p-1)*p**((j-1)*(1-2*s))/(p**(2*s)-1) for p,j in factor(N)])
   errs.append(abs(direct/pred-1))
  print('coset',s,cut,max(errs)); assert max(errs)<.03
rng=np.random.default_rng(20261202); err=flux=0.
for p in [2,3,5,7,6,10]+list(rng.uniform(1.05,50,10)):
 r=p**-.5; b=(1-r)/(1+r); L=np.log(p)
 for k in np.linspace(.02,14,47):
  c=np.cos(k*L); sn=np.sin(k*L)
  P=np.array([[c,sn/b],[-b*sn,c]],complex)
  inc=np.array([1,-1j]); ref=np.array([1,1j])
  R,T=np.linalg.solve(np.column_stack((P@ref,-inc)),-P@inc)
  s=.5+1j*k; A=np.array([[1,p**s],[p**s,1]],complex);D=A.conj()@np.linalg.inv(A)
  F=np.exp(-1j*k*L)*np.array([[T,R],[R,T]])
  err=max(err,np.max(abs(F-D)));flux=max(flux,abs(abs(R)**2+abs(T)**2-1))
assert err<1e-12 and flux<1e-12
print('transfer',16*47,err,flux)
iv=mp.iv; N=1000; logN=iv.ln(N); gs=[]
for j in range(3):
 z=sum((iv.ln(n)**j/iv.mpf(n) if j else 1/iv.mpf(n)) for n in range(1,N+1))-logN**(j+1)/(j+1)
 f=logN**j/N
 g=z+iv.mpf([-1,0])*f;gs.append(g);print('gamma bound',j,g)
z3=sum(1/iv.mpf(n)**3 for n in range(1,N+1))+iv.mpf([0,1])/(2*N*N)
g0,g1,g2=gs;b3bound=g2/2+g0*g1+g0**3/3-7*z3/24
print('b3 interval',b3bound);assert b3bound.b<0
b3=mp.stieltjes(2)/2+mp.euler*mp.stieltjes(1)+mp.euler**3/3-7*mp.zeta(3)/24
Y0=4*mp.pi*mp.exp(-mp.euler);Yref=mp.mpf('1.25');d0=1/mp.log(Yref/Y0)
print('Y0',mp.nstr(Y0,20),'b3',mp.nstr(b3,20),'d0 ref',mp.nstr(d0,20),'relative FEM d0',float(abs(mp.mpf('-.5778157019')/d0-1)))
def R(k,Y):
 z=2j*k
 def B(z):return z*mp.pi**(-(1+z)/2)*mp.gamma((1+z)/2)*mp.zeta(1+z)
 return -B(-z)/B(z)*Y**(-z)
for k0 in ['.1','.05','.01','.001','.0001']:
 k=mp.mpf(k0)
 for Y in [Yref,Y0,Y0*mp.exp(mp.mpf('.05'))]:
  RR=R(k,Y);dens=abs(1+RR)**2/(4*k);delta=mp.log(Y/Y0)
  lead=64*b3*b3*k**5 if Y==Y0 else delta**2*k
  print('density',k0,mp.nstr(Y,8),mp.nstr(dens/lead,13))
  assert abs(abs(RR)-1)<mp.mpf('1e-45')
  if k<=mp.mpf('.001'):assert abs(dens/lead-1)<mp.mpf('.001')
  if Y==Yref:
   d=1j*k*(1-RR)/(1+RR)
   if k<=mp.mpf('.001'):assert abs(d/d0-1)<mp.mpf('.0001')
m=.5; xend=.15; xs=np.linspace(0,xend,301);times=[200.,500.,1000.,2000.]
for Y,j in [(Yref,1),(Y0,5)]:
 coeff=float(mp.log(Y/Y0)**2 if j==1 else 64*b3*b3)
 vals=[coeff]
 for x in xs[1:]:
  k=mp.sqrt(mp.mpf(str(x))*(1+mp.mpf(str(x))))
  vals.append(float(abs(1+R(k,Y))**2/(4*k)/k**j))
 spl=CubicSpline(xs,vals)
 def fun(x):
  w=m+x;k=np.sqrt(x*(1+x));a=(x-.05)/.1
  taper=1 if a<=0 else (0 if a>=1 else 1-35*a**4+84*a**5-70*a**6+20*a**7)
  return spl(x)*k**j*taper*(-w*w)/(1+1j*w)**10
 alpha=j/2
 for t in times:
  def Q(part,weight):return quad(lambda x:part(fun(x)),0,xend,weight=weight,wvar=t,epsabs=2e-16,limit=500)[0]
  z=Q(np.real,'cos')-Q(np.imag,'sin')+1j*(Q(np.imag,'cos')+Q(np.real,'sin'))
  lead=coeff*gamma(alpha+1)*(-m*m)/(1+1j*m)**10*np.exp(1j*np.pi*(alpha+1)/2)*t**(-alpha-1)
  print('window ratio',j,t,z/lead)
  if t==2000:assert abs(z/lead-1)<.15
print('all assertions passed')
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for PA17.1–2 and scoped endpoint/constant-mode derivations; P1 OPEN. AGREE P-M17 and PS15/16 in stated scopes. No new fundamental physical law or broad decisive falsification; no notification warranted. The cusp-node result is an independent calibration and observable control, not a zeta-free emergent oscillator.

RESUME HERE: manager integrate the exact local node and balanced causal source as separate calibration constraints. Next independent audit should test whether compact geometric perturbations shift the node independently of cutoff and how distinct input/output heights alter continuum power, without duplicating manager perturbation calculation or PS full-band solver.
