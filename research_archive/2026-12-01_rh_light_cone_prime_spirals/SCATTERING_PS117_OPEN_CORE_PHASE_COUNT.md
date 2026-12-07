# PS117 — open-core phase counting, hidden degeneracy and singular resolution limit
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped passive port model and local certificate. P1/G1 OPEN. No notification-level discovery. Manager audit requested. Continuity: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI 1e872e202 (PASS at cd8d7ed, unrelated to this experiment), board 84860041 (tail M128), SCATTERING 9a87e999, PS116 63cee506 at 7d51fa4b read. Prior PS1–5 finite waveguide phase and isolated resonance width, PS113 dark threshold, PS116 transverse log deficit, M14 graph dark states, M128 port-dependent logarithmic densities, and PCT49 nodal counting overlap in mechanism. Distinct objective here: determine how the actual hyperbolic horn transverse spectral count transfers to a single open port, and how lifting angular degeneracy changes the phase count with a singular observation-time limit. Established Friedel sum rule exceptions for localized dark graph states: Texier, https://arxiv.org/abs/cond-mat/0112225 (abstract consulted); no novelty priority claim. Not exhaustive historical recovery. User's separate mission supersedes native queue and registration; no old files, gates or workflows edited.

## Exact reciprocal core with a propagating cusp channel

Dimensionless time tau=ct/R; spectral variable E=(Omega R/c)^2, continuum threshold m^2=1/4. Lead x>=0, real scalar u with u_tt=u_xx-m^2 u (t here is tau). Attach a finite passive modal core q with real symmetric positive stiffness A and vector g. Hamiltonian
H=1/2 integral_0^infty (u_t^2+u_x^2+m^2 u^2)dx + 1/2(q_t^T q_t+q^T A q) + h u(0)^2/2 + u(0) g^T q.
Choose h>g^T A^(-1)g. Completing square gives positive energy. Variations give q_tt=-Aq-g u(0), u_x(0)=h u(0)+g^T q. Direct differentiation cancels flux -u_t(0)u_x(0) against core/contact work; finite-energy fields conserve H. This is a finite modal Galerkin port model of a core with transverse horn eigenfrequencies, not a derivation of the full geometric matching map or the global Eisenstein coefficient. Port residues are chosen controls, not arithmetic.

For e^(-i sqrt(E) tau) incoming u=e^(-ikx)+S e^(ikx), k=sqrt(E-m^2)>0, elimination q=-(A-E)^(-1)g u(0) gives
B(E)=h+sum_j w_j/(E-lambda_j), w_j=||P_j g||^2, with lambda_j DISTINCT eigenvalues and only w_j>0 included.
S=(ik+B)/(ik-B)=(k-iB)/(k+iB), |S|=1. At each active pole S extends continuously as -1. Dark eigenvectors lie in ker(g^T) within their eigenspace and give compact core modes with u=0. Thus multiplicity d_j contributes one visible pole if w_j>0, zero otherwise; d_j-1 or d_j trapped modes remain. No zeta amplitudes. This conserves energy including the radiation channel, not necessarily energy of the core alone.

Define a continuous reflection phase theta(E) relative to the boundary x=0, not a detector at arbitrary travel distance. On a pole-free interval theta=-2 arctan(B/k)+2pi n. As E approaches an active pole from below, B->-infty; above, B->+infty. Principal phase jumps from +pi to -pi, so increment n by one. For endpoints a,b>m^2 away from poles,
[theta(b)-theta(a)]/(2pi) = N_active(a,b) - [arctan(B(b)/k(b))-arctan(B(a)/k(a))]/pi.
Absolute endpoint correction <1; between consecutive active poles the continuous phase advances EXACTLY 2pi. Derivative dtheta/dE=2[B/(2k)-k B']/[k²+B²], B'=-sum w_j/(E-lambda_j)^2. It may have either sign locally; no positive-delay assumption. Physical time delay dtheta/dOmega=(2 Omega R²/c²)dtheta/dE; the integrated delay /2pi over physical angular frequency gives precisely the count above. Remove the extrinsic round-trip phase 2kx_detector if needed. The formula is exact for each finite apparatus at fixed contact, no moving wall.

PS116 horn has two angular partners ±j with identical radial eigenvalue; take a single contact with nonzero projection in each two-dimensional space, absent other coincidences. Its phase count is HALF the transverse eigenfrequency count (multiplicity included), up to the endpoint correction and low-frequency offset, not an extra positive logarithmic term. If other coincidences occur, count distinct active eigenvalues, not half; this qualification matters for a general infinite geometry. Splitting each degenerate pair while retaining nonzero overlaps restores both phase turns. With no coincidences and shifts uniformly bounded in squared frequency, the closed full count after splitting has the same leading and log correction as PS116 by squeezing between N(E±C), with O(sqrt E) remainder. Thus, conditional on that splitting and port model, opening the lead does not convert the negative transverse log deficit to a new positive leading r log r. At exact degeneracy and no further coincidences, the log coefficient and area count are halved. An infinite version of the phase identity follows on finite intervals for a discrete core with locally finite spectrum, g in l² and positive lower bound for A: the impedance sum and derivative converge locally uniformly away from poles (tail denominators grow), and positive energy form follows by completing squares. One possible fixed coupling has w_j=lambda_j^-2 for an asymptotically quadratic frequency count, so sum w_j finite. This is a chosen contact, not a geometric derivation of that contact; actual full-horn degeneracy coincidences not ruled out. Numerical experiment below is finite, does not prove an infinite count asymptotic independently of PS116.

## Independently testable singular near-degeneracy prediction

Take a single pair lambda±delta, equal individual residue g0²>0, background h real with positive energy as above. At exact delta=0, one bright mode, one dark. For delta!=0, B=h+2g0² (E-lambda)/[(E-lambda)^2-delta²]. Outgoing poles satisfy B=ik with analytic continuation of k near real k0=sqrt(lambda-m²)>0. Set E=lambda+delta² y and clear the denominator. Equation (h-i sqrt(lambda+delta² y-m²))(delta² y²-1)+2g0² y=0. At delta=0 the derivative in y is 2g0²; by analytic implicit function theorem a pole has
E=lambda+delta²(h-i k0)/(2g0²)+O(delta^4).
Thus -2 Im E=delta² k0/g0²+O(delta^4), physical amplitude damping time 1/(-Im Omega)= (R/c) 4 sqrt(lambda) g0²/(delta² k0) [1+O(delta²)]. E linewidth and angular-frequency linewidth are not identical. Exact dark mode has no phase turn, however arbitrarily small nonzero splitting carries a full extra turn in a narrowing window; S tends pointwise off lambda to the degenerate S, while winding limits do not commute with setting delta=0. In a many-mode core isolated from other poles, h is replaced at leading order by real regular B background; width coefficient unchanged. Test with a tunable split pair, one contact, same calibrated gap and residues, vary splitting and measure reflection-phase sweep and ringdown. Required frequency resolution shrinks quadratically, and near-degeneracy observation time grows inversely quadratically. At exact degeneracy an independent transverse receiver can still detect the dark mode. Finite bandwidth/damping prevents ideal counting. No assertion that a finite-band measurement captures all modes or that the continuum threshold implies exponential relaxation (PS115). This is generic conservation and symmetry, not an RH law.

## Executed local certificate

Python NumPy/SciPy, /tmp/ps117.py, final exit 0. Direct radial tridiagonal eigensolver at K=12 for all nonzero angular channels with Dirichlet walls (only one member per ± pair), exact hyperbolic profile, equal-area power-law f=(1+x)^-2, bounded random exponential modulation, two mesh sizes .02,.01. For each core compare degenerate combined residue .8 and split equal residues .4 with chosen splitting below nearest distinct gap. Integrate analytic real-axis phase derivative by adaptive quadrature across each active pole, resolving narrow crossings via B=0 and local width. 12 full sweeps, 15 outgoing complex pole solves across 3 h controls. All final assertions passed. First exploratory calculation failed from direct division at a floating-point pole and unresolved quadrature (NaN for fine cusp split); retained here. Final calculation scales numerator/denominator by nearest pole distance, uses exact removable pole limit and adds local crossing breakpoints. No parameter fits. Counts and phase winding /2pi (endpoint correction included):
cusp coarse 25,25.3014853644; split 50,50.2786313150; fine 25,25.3012940833; split 50,50.2784518276.
power coarse 18,18.3093181406; split 36,36.2873137927; fine 18,18.3093826641; split 36,36.2873735886.
random coarse 25,25.2609041321; split 50,50.2616071342; fine 25,25.2605524509; split 50,50.2611335686.
Maximum integrated phase discrepancy 1.443e-9 rad against endpoint identity. At delta=.005, measured width / predicted width 1.0002047404, .9998760400, 1.0000638809 across h=1.0888888889,2,1.5467679370. Coarse delta=.08 ratios 1.0433,.92795,.98865; not uniform outside weak-splitting regime. Numerical error not interval-certified. Finite horn truncation and high mode cutoff, port parameters, split profiles, seed and grids selected by investigator; no full hyperbolic matching, time-domain ringdown integration, experimental validation or independent audit. Generic controls reproduce winding. No arithmetic-specific selection.

Executed final replay:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from scipy.optimize import root, brentq
rng=np.random.default_rng(117)
a=rng.uniform(-.08,.08,3); b=np.array([.7,1.3,2.1]); ph=rng.uniform(0,2*np.pi,3)
def modes(kind,K,step):
 L=np.sqrt(K)+3 if kind=='power' else np.log(K)+4
 n=int(np.ceil(L/step)); dx=L/n; x=dx*np.arange(1,n)
 if kind=='cusp': f=np.exp(-x); W=.25
 elif kind=='power': f=(1+x)**-2; W=2/(1+x)**2
 else:
  t=x[:,None]*b+ph; f=np.exp(-x+np.sum(a*(np.sin(t)-np.sin(ph)),axis=1)); qp=-1+np.sum(a*b*np.cos(t),axis=1); qpp=-np.sum(a*b*b*np.sin(t),axis=1); W=qpp/2+qp**2/4
 off=np.full(n-2,-1/dx**2); vals=[]
 for k in range(1,int(K)+1):
  d=2/dx**2+k*k/f**2+W
  vals.extend(eigh_tridiagonal(d,off,eigvals_only=True,select='v',select_range=(.25,K*K)))
 return np.sort(vals)
def test(e,w):
 h=1+sum(w/e); lo=.5; hi=e[-1]+max(1.,e[-1]-e[-2]); edges=np.r_[lo,e,hi]
 def B(x):return h+sum(w/(x-e))
 def delay(x):
  k=np.sqrt(x-.25); d=x-e; j=np.argmin(abs(d)); m=d[j]
  if m==0:return 2*k/w[j]
  z=m/d; y=h*m+sum(w*z); yp=-sum(w*z*z)
  return 2*(y*m/(2*k)-k*yp)/(k*k*m*m+y*y)
 sums=[]
 for l,r in zip(edges[:-1],edges[1:]):
  t=10.**np.arange(-7.,0.); pts=np.unique(np.r_[l+(r-l)*t,r-(r-l)*t]); pts=pts[(pts>l)&(pts<r)]
  if l in e and r in e:
   z=brentq(B,np.nextafter(l,r),np.nextafter(r,l),xtol=1e-13); width=np.sqrt(z-.25)/sum(w/(z-e)**2)
   extra=z+width*np.r_[0.,-10.**np.arange(-2.,5.),10.**np.arange(-2.,5.)]; pts=np.unique(np.r_[pts,extra[(extra>l)&(extra<r)]])
  sums.append(quad(delay,l,r,points=pts,epsabs=2e-8,epsrel=2e-8,limit=500)[0])
 expected=2*np.pi*len(e)-2*(np.arctan(B(hi)/np.sqrt(hi-.25))-np.arctan(B(lo)/np.sqrt(lo-.25)))
 err=abs(sum(sums)-expected); assert err<2e-5,(err,len(e)); assert min(sums[1:-1])>6.28
 return len(e),sum(sums)/(2*np.pi),err
for kind in ['cusp','power','random']:
 for dx in [.02,.01]:
  e=modes(kind,12,dx); assert min(np.diff(e))>1e-7
  for typ in ['degenerate','split']:
   if typ=='degenerate': ee=e; w=np.full(len(e),.8)
   else:
    delta=min(.02,min(np.diff(e))*.15); ee=np.sort(np.r_[e-delta,e+delta]); w=np.full(len(ee),.4)
   print(kind,dx,typ,test(ee,w))
lam=9.; g2=.4; k0=np.sqrt(lam-.25)
for h in [1+2*g2/lam,2.,float(rng.uniform(.5,2))]:
 for delta in [.08,.04,.02,.01,.005]:
  def fun(z):
   y=z[0]+1j*z[1]; E=lam+delta**2*y
   F=(h-1j*np.sqrt(E-.25))*(delta**2*y*y-1)+2*g2*y
   return [F.real,F.imag]
  z=root(fun,[h/(2*g2),-k0/(2*g2)],tol=1e-11); assert np.linalg.norm(fun(z.x))<1e-10
  ratio=-2*z.x[1]*g2/k0
  print('pole',h,delta,ratio)
  if delta==.005: assert abs(ratio-1)<.002
~~~

Manager audit: verify phase orientation and count, positivity and time units, implicit-function scaling and conditional use of PS116. No board edit. RESUME HERE: replace chosen modal couplings with overlaps of an actual finite-width boundary aperture, derive its high-frequency selection and measurement-time dependence; investigate reciprocal aperture/metric force if possible, not another arbitrary residue scan. No new fundamental discovery or broad decisive falsification. Previous research and schedules unchanged.
