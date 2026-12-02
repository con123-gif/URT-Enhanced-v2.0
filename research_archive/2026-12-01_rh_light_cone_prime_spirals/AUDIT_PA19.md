# P-A19 — independent P-M19 collar audit and sharp resistance-controlled oscillator
2026-12-02 UTC. Manager handoff, no routine notification. Read root AGENTS.md (8db0201d), CONTINUITY_PROTOCOL (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md (8cca8650e457d0d9f615a705825dbad258a11c85, P-M19), AUDIT.md (e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f), AUDIT_PA17.md and AUDIT_PA18.md (55c00e7e07159056f147c51c3abaab8517f13ca1). Prior PA18 already audited P-M18. Older full conversations and unrelated Cathedral queues not freshly retrieved; separate project instructions apply. Collar lemma cross-check: https://link.springer.com/article/10.1007/s10711-025-01041-2 section 2 (standard width). No literature priority claim, no protected edits, schedules or gate changes.

## AGREE P-M19, scoped to variational upper bound
For length l, standard collar cosh(width)=coth(l/2)>1/l (indeed tanh(l/2)<l/2). Thus w=arcosh(1/l) fits. With angular period 1, circumference a(r)=l cosh r; area integral is 2l sinh w, and equal-area pants outside half collars make the odd trial orthogonal to the constant. C=1/R with R=integral dr/a=2 arctan(sinh w)/l. Trial v=arctan(sinh r)/arctan(sinh w), plus constants outside, is H^1, need not be in operator domain. Norm N=4pi-2 integral_0^w a(1-v^2)dr and energy 4C. For r>=0, 1-v<=2 exp(-r)/arctan(sinh w), hence norm deficit <=8lw/arctan(sinh w) (using cosh r <= exp(r)). All constants consistent. The normalized spectral measure is a displacement measure, mean lambda=B=4C/N, not an energy measure. Markov yields weight on (0,1/4) >=1-4B; the exact zero weight vanishes. It says nothing about corresponding energy fraction: e.g. masses 1-epsilon at lambda=epsilon^2 and epsilon at lambda=1 have mean O(epsilon) but nearly all energy in the latter. Causal transit 2w is a metric minimum, not necessarily a detected arrival time for any specified drive; finite propagation gives no earlier arrival for localized sources with zero initial field. In physical units lambda is dimensionless, frequencies multiply c/R0. No lower bound on full surface lambda1 claimed here. Fixed curvature/area/cusp count does not force universal lowest nonzero frequency; known pinching phenomenon, no arithmetic conclusion.

## New independent model prediction: sharp static-to-dynamic link in conservative collar string
Unlike the full surface, the one-dimensional surrogate admits a rigorous matching lower bound. String coordinate r in [-w,w], positive cross section a(r), distributed mass a(r) dr and endpoint point masses M_L,M_R>0. Set total mass M_tot=4pi, spring form E(u)=integral a |u'|^2 dr. Assume real u (complex follows by real/imaginary parts); mean zero with respect to all mass including endpoints. Let R=integral dr/a, C=1/R. Then for all x,y, |u(x)-u(y)|^2<=R E(u). Variance of a bounded real variable is at most one quarter of the squared range: from (u-min)(max-u)>=0, E_mass u^2<= (mean-min)(max-mean)+mean^2. Consequently ||u||^2<=M_tot R E(u)/4. The first nonconstant generalized eigenvalue obeys the **two-sided** estimate
    4C/M_tot <= lambda_1 <= 4C/N,       (PA19.1)
where upper trial u=2x-1 in resistance coordinate x=R^-1 integral_{-w}^r dr/a and N=||u||^2, for reflection-symmetric area and equal endpoint masses. Lower bound does not need symmetry. Endpoint kinetic energies are included; variational operator gives free dynamic endpoint masses, not fixed displacement boundaries. Positive conserved wave energy is (||u_tau||^2+E(u))/2. No primes or zeta enter.

For the hyperbolic a=l cosh r with exterior masses M_L=M_R=2pi-area/2, N tends to 4pi by P-M19. Thus lambda1~C/pi~l/pi^2, a matching equivalent for the string ONLY. Static response C and the fundamental frequency are independent measurements; in physical units omega1=(c/R0)sqrt(lambda1). Let D=2w be the dimensionless causal length; then omega1 R0/c ~ sqrt(2)/pi exp(-D/4). This is not a decay law in physical time: it is a geometry-dependent family of frequencies. Flat, bounded power-law and bounded random cross sections at matched length and area have R comparable to D^2/area, so their fundamental frequencies scale as 1/D when the area tends to 2 and exterior masses stay positive (upper N>=M_L+M_R). This excludes attributing an exponential frequency-versus-transit relation to conservation or causal distance alone.

There is also a controlled dynamical consequence, not merely an eigenvalue comparison. Prepare the normalized resistance-linear trial v with zero initial velocity. Its collocated displacement autocorrelation A(tau)=integral cos(sqrt(lambda) tau) dmu_v. On the full surface or string, A>=1-B tau^2/2 follows from cos z>=1-z^2/2 and mean B. In the string, let z=lambda/(C/pi). The spectral measure is supported on z>=1 and has mean M_tot/N ->1. Markov on z-1 gives mu(z>1+eta)<= (M_tot/N-1)/eta. In rescaled time tau=t/sqrt(C/pi), the autocorrelation converges to cos(t) uniformly for bounded t: on [1,1+eta] use |cos(t sqrt(z))-cos(t)|<=|t|eta/2, and use the tail bound times 2 elsewhere, then eta->0. This proves emergence of a single frequency in the *prepared/readout spectral measure* asymptotically; it does not prove all other modes disappear, a single eigenstate carries exactly all mass, or that a nonlinear attractor exists. No full-surface lower bound is inferred from the string proof.

Physical discriminator: measure quasistatic end flux C at prescribed displacement difference, causal onset using a separate localized pulse, and normalized collocated oscillation after prepared resistance-linear displacement with zero velocity. Match total inertial mass and radial length across hyperbolic, flat, bounded power and mirrored random cross sections; independently calibrate material wave speed, endpoint masses, and curvature scale if applicable. The ratio pi lambda1/C approaches one in the hyperbolic string, and the rescaled autocorrelation tends to cos(t). The frequency-versus-transit exponential contrasts with the bounded-profile controls, without inserting a logarithmic clock in the time evolution. Finite losses, preparation error, endpoint mass model and transverse modes are limitations. No laboratory data. Ordinary mechanics, not a fundamental law or prime statistics, and not a decisive broad falsification of RH-as-physics.

## Executed independent experiment
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pa19.py, exit 0 on final run. Initial run exposed a closure variable name collision in controls; corrected and reran all cases. Independent continuous quadrature in resistance coordinate and consistent-mass Galerkin (manager used radial midpoint lumped masses). 14 hyperbolic eigensystems (64/160 elements), 21 matched control eigensystems (96 elements plus material interfaces), 105 modal autocorrelation evaluations. All assertions passed. Resistance-coordinate stiffness exact for linear elements; distributed mass by 12-point Gauss, endpoint masses exact. Finite model, not PDE computation of entire pants. No CI claim.
At l=.5: C=.238732414637843, full-surface B=.0820326059234557, string lower=.0759908877317533, 160-mesh lambda1=.0819834658524322. At l=.001: C=.000318512657673210, B=.000101513744464982, lower=.000101385727812056, lambda1=.000101512220773001 (ratio 1.0012476407). Prepared first-mode numerical weight .999999997490606. Collocated correlations at tau=(.25,1,2)/sqrt(B): (.96891288,.54030862,-.41613319); scale differs from analytic limit normalization by sqrt(B/(C/pi))->1. Matched controls at l=.001: flat lambda=.00307958020698721, bounded quadratic=.00211591243467679, mirrored random=.00232282421416484. Random control is one seeded draw per size, not statistical universality. Near-zero eigenvalue numerical error was not used to infer continuum behavior.

Reproduction (executed):
```python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
from math import pi
rng=np.random.default_rng(20261202)
z,wq=leggauss(12)
def calc(l,n,kind):
 W=np.arccosh(1/l);area=2*l*np.sinh(W);M=2*pi-area/2
 if kind=='hyp':
  A=np.arctan(np.sinh(W));R=2*A/l
  def density(x):return R*l*l/(np.cos(A*(2*x-1))**2)
 else:
  nr=32;rr=(np.arange(nr)+.5)*2*W/nr-W
  if kind=='flat': a=np.ones(nr)
  elif kind=='power': a=.2+(rr/W)**2
  else:
   half=rng.uniform(.25,1.75,nr//2);a=np.r_[half,half[::-1]]
  a*=area/(2*W/nr*a.sum());res=(2*W/nr)/a;R=res.sum();ce=np.r_[0,np.cumsum(res)/R];ce[-1]=1; aa=a.copy()
  def density(x):return R*aa[np.minimum(np.searchsorted(ce,x,side='right')-1,nr-1)]**2
 t=np.linspace(0,1,n+1);edges=np.unique(np.r_[.5*(1-np.cos(pi*t)),ce] if kind!='hyp' else .5*(1-np.cos(pi*t)))
 edges=edges[np.r_[True,np.diff(edges)>1e-12]];edges[-1]=1
 N=len(edges);K=np.zeros((N,N));B=K.copy()
 for i,(a,b) in enumerate(zip(edges[:-1],edges[1:])):
  h=b-a;x=a+h*(z+1)/2;f=np.vstack(((1-z)/2,(1+z)/2));K[i:i+2,i:i+2]+=np.array([[1,-1],[-1,1]])/(R*h);B[i:i+2,i:i+2]+=(f*(wq*h/2*density(x)))@f.T
 B[0,0]+=M;B[-1,-1]+=M
 v=2*edges-1;one=np.ones(N);mass=one@B@one;norm=v@B@v;C=1/R;E=4*C;lam,U=eigh(K,B,driver='gvd');q=(U.T@B@v)**2/norm
 assert abs(mass-4*pi)<2e-6 and abs(one@B@v)<2e-7
 assert abs(v@K@v-E)<2e-7 and abs(q.sum()-1)<1e-9 and abs(lam@q-E/norm)<2e-6
 lo=4*C/mass;hi=E/norm;assert lo-2e-7<=lam[1]<=hi+2e-7 and lam[1]>0
 tau=np.array([.25,1.,2.])/np.sqrt(hi);corr=np.cos(np.sqrt(np.maximum(lam,0))[None,:]*tau[:,None])@q
 assert np.all(corr>=1-tau*tau*hi/2-1e-6)
 return C,lo,hi,lam[1],q[1],corr
for l in [.5,.2,.08,.03,.01,.003,.001]:
 W=np.arccosh(1/l);A=np.arctan(np.sinh(W));C=l/(2*A)
 norm=4*pi-2*l*np.sinh(W)+quad(lambda x:(2*x-1)**2*(2*A/l)*l*l/np.cos(A*(2*x-1))**2,0,1,epsabs=1e-10)[0]
 hi=4*C/norm
 assert np.cosh(W)<1/np.tanh(l/2)
 print('l',l,'width',W,'C',C,'upper',hi,'lower1D',C/pi)
 for n in [64,160]:
  out=calc(l,n,'hyp');assert abs(out[2]/hi-1)<2e-6
  print('mesh',n,'lambda',out[3],'lambda/low',out[3]/out[1],'weight',out[4],'corr',out[5])
 for kind in ['flat','power','random']:
  out=calc(l,96,kind);print('control',kind,'C',out[0],'lambda',out[3],'weight',out[4])
print('all assertions passed')
```
Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for PA19.1, autocorrelation limit and scoped P-M19 audit. P1 OPEN. No user notification: useful internal physical control, not new fundamental physics or decisive new broad falsification. Manager: integrate full-surface upper bound separately from surrogate matching lower and dynamical scaling. Do not turn variation of geometry into a time-dependent evolution law.

RESUME HERE: next audit primitive return-time phase statistics under curvature-preserving moduli if available, or independently test transverse leakage from the narrow-neck preparation; avoid duplicating manager orbit calculation. No schedule changes.
