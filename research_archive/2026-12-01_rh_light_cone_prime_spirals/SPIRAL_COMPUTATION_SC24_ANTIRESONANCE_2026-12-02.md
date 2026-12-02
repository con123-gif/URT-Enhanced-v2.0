# SC24 — Accidental dark port has quartic rather than quadratic release; internal flux remains linear

2026-12-02. P-M19 BOARD blob 8cca8650e457d0d9f615a705825dbad258a11c85, SC23 commit cbfb7d61c5fb4c93616d9a51b63aff9579669378, AGENTS.md and CONTINUITY_PROTOCOL.md read, main spiral record b5cf0ec045a5b69b1d94193f72665477940b01a7 read. Recent commit history checked. SC23 establishes first-order local patch and bridge interference. This is its requested second-order continuation, not a new prime spectrum claim. Full older conversation transcripts and unrelated Cathedral archives not recovered. No changes to other owners, gates, workflows or schedules. P1 OPEN.

## Exact continuum prediction

Same closed conservative two-loop graph, left length A, right B, bridge C, density 1, stiffness 1 except first left-loop eighth of length L=A/8 with stiffness 1+e. Units x=physical length/ell and tau=c*t_phys/ell. The wave energy is positive and conserved by the Kirchhoff conditions. State (u,q) uses q=stiffness*u_x/k at wavenumber k. Segment transfer for stiffness a is
M_a(L)=[[cos theta,sin theta/sqrt(a)],[-sqrt(a)sin theta,cos theta]], theta=kL/sqrt(a).
Let M=product in traversal order of the left-loop matrices (det=1), Y=2tan(kB/2), D=cos(kC)-Y sin(kC), N=sin(kC)+Y cos(kC). Assume cos(k0 B/2)!=0, k0=2pi m/A, and choose C>0 with D(k0)=0; N(k0)!=0 automatically. The three linear conditions are (M11-1)u+M12 q=0, q_b=(M22-1)q+M21 u, D q_b=N u. The characteristic equation is D(tr M-2)-N M12=0. Its k derivative at (k0,0) is -NA, nonzero, hence the eigenbranch is analytic locally. Exact normalized amplitude relation:
u = D (M22-1) q/(N-D M21).
Unperturbed q=sqrt(2/A) with positive sign. The eigenvalue derivative from the stiffness energy form is k'=k0 K/A, K=integral_0^L cos²(k0 x)dx. The total derivative of M22 at e=0 is -k0 I, I=integral_0^L sin(k0 x)cos(k0 x)dx=sin²(k0 L)/(2k0); the k-derivative of the unloaded M22 vanishes at k0. This follows directly by differentiating the segment matrices. At the antiresonance D'/N=-C-Y'/(1+Y²), Y'=B sec²(k0 B/2). Therefore
u_e(0)=b2 e²+O(e³), b2=sqrt(2/A) k0 I k' [C+Y'/(1+Y²)].
For m=1,2 the coefficient is strictly positive, no fitted inputs. The local collocated displacement compliance weight is b2² e⁴+O(e⁵); for a detuned C it is generically O(e²) with nonzero first coefficient -sqrt(2/A) k0 I D/N. Meanwhile the bridge outward normalized flux is q_b=-sqrt(2/A) k0 I e+O(e²), *even at D=0*. Thus local displacement darkness does not imply absence of interior transport amplitude. The corresponding bridge mode energy scales as e² for a fixed normalized eigenmode, not e⁴. Flux is a force-gradient observable, not net time-averaged traveling power: a real closed-graph standing mode has zero cycle-averaged net power. Mirror patch reverses the displacement sign at fixed eigenbranch phase, and symmetric split patches preserve exact odd parity (zero port) for all sufficiently small e. Degenerate eigenvalues and right-loop poles excluded; no claim of uniform expansion near them.

Physical falsification: calibrate a lossless waveguide or reciprocal elastic ring apparatus, tune the bridge length through a displacement node using independently measured B and wave speed, then sweep small measured patch stiffness e at fixed density. Compare local compliance weight (quartic), internal gradient/strain amplitude (linear), detuned port (quadratic weight), mirror sign, and symmetric patch (exact symmetry-protected port darkness). Measure internal mode to normalize excitation. Finite damping, detector loading, uncertainty in bridge length and nearby resonances limit the observable quartic interval: residual D at k0 introduces an O(e) amplitude. This is a model-specific interference law, not a new fundamental law, no arithmetic input or claim.

## Executed continuum calculation

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. No mesh: exact segment transfers, bracketed simple roots, 32-point Gauss-Legendre mass normalization per segment. 8 geometry controls (golden, non-golden, two power-law and four seeded random), two modes, four e values, four profiles (first, mirror, even, detuned): 256 solves. All final assertions completed. At e=.00025 the largest relative coefficient error is .00045004031288586877, detuned coefficient error .0018574353107483343, k' error .0001475496651538455; maximum bridge flux coefficient error .000304548002824645 (computed separately from saved rows). Max mirror sum 1.164670302474663e-19, even amplitude 1.3124836749322476e-19 (floating point, not proof). Max exponent discrepancies from quartic and quadratic respectively .0030289401298406737 and .012359035286229503. Boundary and Kirchhoff residual checks in source. Exponents are finite differences, not fitted model constants. Root precision and asymptotic finite-e error not experimental uncertainty.

Rows (geometry, mode, analytic b2, finite quartic slope, detuned slope):
golden 1 .079557777 3.9969827 2.0086791
golden 2 .091227169 3.9989336 2.0027372
non-golden 1 .085443896 3.9970273 2.0094509
non-golden 2 .059560737 3.9990729 2.0016793
power-half 1 .085165656 3.9970254 2.0094145
power-half 2 .059964559 3.9990675 2.0016928
power-two 1 .091300000 3.9970651 2.0102180
power-two 2 .132853636 3.9991650 2.0041276
random0 1 .083068305 3.9970104 2.0091395
random0 2 .064718870 3.9990236 2.0018517
random1 1 .079133501 3.9969788 2.0086234
random1 2 .099486218 3.9989224 2.0030130
random2 1 .078357263 3.9969711 2.0085215
random2 2 .124776298 3.9989136 2.0038568
random3 1 .107676947 3.9971446 2.0123590
random3 2 .147714359 3.9992777 2.0046238

No golden specificity; C is selected by an independent ordinary interference condition, not by arithmetic targets. Golden m=1 weight 2.4702210395771244e-17 vs detuned 1.0104858021890079e-11 at smallest e. Absolute magnitude is dimensionless and difficult to observe at very small loading.

Standalone executed code (sc24.py):
~~~python
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from math import pi
import json
rng=np.random.default_rng(20261202)
phi=(1+np.sqrt(5))/2
A=3.35
geoms=[('golden',A/phi),('non-golden',A*.71),('power-half',A/np.sqrt(2)),('power-two',A/2**.4)]+[(f'random{i}',A*rng.uniform(.55,.9)) for i in range(4)]
z,w=leggauss(32)
def mat(k,L,a):
 t=k*L/np.sqrt(a); c=np.cos(t);s=np.sin(t);return np.array([[c,s/np.sqrt(a)],[-np.sqrt(a)*s,c]])
def parts(e,profile):
 if profile=='first':return [(A/8,1+e),(7*A/8,1.)]
 if profile=='mirror':return [(7*A/8,1.),(A/8,1+e)]
 return [(A/8,1+e/2),(3*A/4,1.),(A/8,1+e/2)]
def data(k,e,B,C,profile):
 M=np.eye(2)
 for L,a in parts(e,profile):M=mat(k,L,a)@M
 Y=2*np.tan(k*B/2);D=np.cos(k*C)-Y*np.sin(k*C);N=np.sin(k*C)+Y*np.cos(k*C)
 return M,D,N

def solve(k0,e,B,C,profile):
 def fun(k):
  M,D,N=data(k,e,B,C,profile);return D*(np.trace(M)-2)-N*M[0,1]
 k=brentq(fun,k0-.002,k0+.002,xtol=1e-14)
 M,D,N=data(k,e,B,C,profile)
 # first-loop initial q=u_x/k (weighted by stiffness), fix q=1
 u=D*(M[1,1]-1)/(N-D*M[1,0]); qb=(M[1,1]-1)+M[1,0]*u
 assert abs((M[0,0]-1)*u+M[0,1])<1e-11 and abs(D*qb-N*u)<1e-11
 state=np.array([u,1.]); mass=0.
 for L,a in parts(e,profile):
  x=(z+1)*L/2;t=k*x/np.sqrt(a);v=state[0]*np.cos(t)+state[1]/np.sqrt(a)*np.sin(t)
  mass+=L/2*(w@v**2);state=mat(k,L,a)@state
 x=(z+1)*C/2;v=u*np.cos(k*x)+qb*np.sin(k*x);mass+=C/2*(w@v**2)
 end=u*np.cos(k*C)+qb*np.sin(k*C);x=(z+1)*B/2;v=end*np.cos(k*(x-B/2))/np.cos(k*B/2);mass+=B/2*(w@v**2)
 return k,u/np.sqrt(mass),qb/np.sqrt(mass)
rows=[]
for name,B in geoms:
 for m in [1,2]:
  k0=2*pi*m/A; Y=2*np.tan(k0*B/2);C=np.arctan2(1.,Y)/k0;N=np.sin(k0*C)+Y*np.cos(k0*C)
  if abs(np.cos(k0*B/2))<.01:raise ValueError('near right-loop pole')
  ell=A/8;I=np.sin(k0*ell)**2/(2*k0);K=ell/2+np.sin(2*k0*ell)/(4*k0);kp=k0*K/A
  DpN=-C-B/np.cos(k0*B/2)**2/(1+Y*Y)
  coeff=-np.sqrt(2/A)*k0*I*kp*DpN
  es=np.array([.002,.001,.0005,.00025]);sol=np.array([solve(k0,e,B,C,'first') for e in es]);mirror=np.array([solve(k0,e,B,C,'mirror') for e in es]);even=np.array([solve(k0,e,B,C,'even') for e in es]);det=np.array([solve(k0,e,B,C+.035,'first') for e in es])
  _,D0,N0=data(k0,0,B,C+.035,'first');first=-np.sqrt(2/A)*k0*I*D0/N0
  slope=np.log((sol[0,1]/sol[-1,1])**2)/np.log(es[0]/es[-1]);ds=np.log((det[0,1]/det[-1,1])**2)/np.log(es[0]/es[-1]);err=abs(sol[-1,1]/es[-1]**2/coeff-1);derr=abs(det[-1,1]/es[-1]/first-1);kerr=abs((sol[-1,0]-k0)/es[-1]/kp-1)
  row=dict(name=name,m=m,B=B,C=C,coeff=coeff,measured=sol[-1,1]/es[-1]**2,quartic_slope=slope,detuned_slope=ds,rel_error=err,detuned_error=derr,kprime_error=kerr,mirror_sum=float(np.max(abs(sol[:,1]+mirror[:,1]))),even=float(np.max(abs(even[:,1]))),min_e_residue=sol[-1,1]**2,detuned_residue=det[-1,1]**2,bridge_flux_coeff=sol[-1,2]/es[-1],bridge_flux_exact=-np.sqrt(2/A)*k0*I)
  rows.append(row)
  assert err<.005 and derr<.02 and kerr<.002 and abs(slope-4)<.02 and abs(ds-2)<.05 and row['mirror_sum']<1e-10 and row['even']<1e-12, row
print(json.dumps({'count':len(rows),'root_solves':len(rows)*16,'maxima':{k:max(r[k] for r in rows) for k in ['rel_error','detuned_error','kprime_error','mirror_sum','even']},'max_quartic_slope_error':max(abs(r['quartic_slope']-4) for r in rows),'max_detuned_slope_error':max(abs(r['detuned_slope']-2) for r in rows),'rows':rows},indent=2))
~~~

RESUME HERE / manager handoff: SC24 resolves SC23's second-order question exactly in its stated nondegenerate geometry. The linear internal strain and quartic displacement weight distinguish accidental node from symmetry-protected darkness. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped mathematics and local numerical certificate, not independent audit or physical validation. Retire two-loop linear architecture as arithmetic-spectrum candidate; next independently specified dynamical scale/dispersion model with conserved energy and untuned inputs, coordinate to avoid overlap. P1 OPEN. No routine notification; ordinary interference does not establish or decisively falsify RH as a physical law. No CI assertion. No old files changed.
