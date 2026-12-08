# Unit-slice connected photon and joint radial/history response
2026-12-08T193026Z, continuum_metric. Conditional constructive candidate; manager reproduction requested. No physical gate closure.

## Provenance and prior-work ledger
Read AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE aff4ebd7e15b06b58411317ba87c669c79afe101. Retrieved all seven requested Dec8 private packages, examined principal report openings and OCT28 action. Code verifies original v61 and NOV7 blobs 7d34dc24a88d2d809e2bab85c1a8073bf61ff94c, 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Prior 173208Z conditional Hamiltonian source and 183113Z full momentum transfer certificate read on GitHub; prior 183113Z private report examined. Manager 191342Z, gauge 192051Z and source 191659Z private sibling reports read. The previous single-pair projection restored stable 3D propagation but is not full Fock dynamics. Prior RPA used continuous-time susceptibility with finite-step gauge kernel. Manager requests coupled source-pair sector and Ward normalization: here integrate the *linearized radial/history* coupling, not the full source-pair contact Hilbert space. Full history retrieval incomplete. No RH work, no original changes, no experimental or frozen target inputs.

## Explicit construction and derivation
Use prior hypothesized canonical 3D graded Wilson matter H(p,h)=sum sin(p_i)Gamma_i + s h^2 Gamma_4 + r sum(1-cos p_i)Gamma_5, with two copies of the Cl5 representation per triplet (8-dimensional block); r is original R_EXACT, s each singular value of the original normalized Q161 source from NOV7 geometry. Original OCT28 P3 coefficient retained; P5 uses unit source amplitude as an explicit new rail-independent alternative to original rail-dependent coefficient, not a derived selection. Both hidden Gaussian mediators retained with masses squared 18,16. Classical potential = kappa h^2/2 + (g3^2+g5^2)h^4/4 + sum M_i y_i^2/2 - sum g_i y_i h^2. g_i native norms, kappa native stiffness. Unit canonical time and spatial gradient, unit electromagnetic probe, tau=1 and bare DEC normalization inherited hypotheses, not selected. Neutral source amplitudes are real selected rays, not full complex fields. Positive quartic after eliminating y ensures bounded uniform potential despite sea energy O(h^2). Uniform meanfield filled sea energy -4 sum E per carrier. Find stationary x=h^2>=0 by derivative roots; derivative is convex for x>0 (differentiate again), so at most two crossings and upper search bound from E>=s*x. The grid bracket is numerical, not interval-certified. Compare one-carrier control with all eight Q96 species/color carriers, charge-square sum 8/3. Anticommuting dispersion E^2=sum sin^2 + s^2 h^4 + W^2 is built into the conditional extension rather than emerging from original Q125 interaction. Its small-momentum slope in E^2 is 1, not a measured or interacting pole.

The positive transfer with prescribed real bosonic fields is the symmetric product of canonical matter exponentials and Gaussian boson kernel; tracing the matter along a fixed field path gives a time-sliced determinant. At static reference the occupied/virtual pair gap d>0 and matrix element squared W give zero-temperature Euclidean covariance W exp(-d |t|). For a piecewise-constant field over unit intervals the equal-cell integral is 2W(d-1+exp(-d))/d^2; for lag l>=1 the integral is W (1-t)^2 t^(l-1)/d^2, t=exp(-d). Hence the exact *quadratic fixed-path* induced action kernel is seagull - sum 2W/d + sum W F(d,nu), with F=2(1-t^2)(1-cos nu)/[d^2((1-t)^2+2t(1-cos nu))]. No replacement of the static seagull by its infinite-volume Ward value: finite toron mismatch explicitly reported. Real pole continuation cos nu -> cosh E valid below first nonzero coupled pair gap. Coefficient of nu^2 is W coth(d/2)/d^2, strictly larger than continuous-time 2W/d^3 since z coth z>1 for z>0. This fixes a previously inconsistent temporal discretization of this candidate. Twelve direct lag sums and nine independently noncommuting two-state transfer finite differences checked. Full 3D momentum sum at AP N=12,24,48,72, not reduced x ring. The Peierls seagull is direct expectation, transverse vertex from derivative of sin and Wilson cos. All three singulars and charge multiplicities retained. Trace weights via 8-dimensional Clifford projectors: W=2[j^2(1+u.v)-2(u.j)(v.j)]. Cross radial-transverse response is odd under reflection p_y -> -p_y for momentum along x, also cancelled by charge conjugation if paired. No local Gauss projection or temporal gauge current calculated.

At uniform stationary h=sqrt x and y_i=g_i x/M_i, the scalar/history 3x3 inverse kernel has diagonals (kappa+3 sum g^2 x-2 g.y + lattice Laplacian + scalar seagull and pair polarization, M_i+lattice Laplacian), offdiagonal -2h g_i, and unit canonical time Laplacian on each component. It is the joint *quadratic* dynamical block, not adiabatic substitution of y. At zero frequency its Schur complement gives the eliminated potential curvature; at nonzero frequency the mediator poles are retained. Positive static matrix and positive spectral increments F for real Euclidean nu imply positivity over the full temporal frequency range at each tested spatial k. The code checks the smallest static eigenvalue, and finds the lowest real continued root of the block below coupled threshold for massive case. At h=0 the radial pair vertex is zero, and the radial pole is decoupled. Stability only at sampled axis wavevectors, not global full vacuum.

## Executed results
Local script completed all assertions: 12 lag sum identities, 9 finite-difference transfer product checks, eight N/carrier combinations. Native kappa 3.9223913735088987, s=(.37642318,.28533172,.09109146), g=(.81898887,.47284344), r=.355508034923519, combined quartic .19796227342861436. At 72^3 the eight-carrier branch x=55.29085377275295, masses (20.81275885,15.77623446,5.0365244), scalar static minimum 14.693872124875814, joint neutral pole 2.8101661712544903. Transverse photon E/k=.9729668496160419 with Z_time=1.061302960051209, B/k^2=1.0053015746073768. Continuous-time substitution gives Z_time=1.009393457404577, close to apparent common metric, but exact unit slices do not. One-carrier symmetric control photon E/k=.8973232348404236 at 72^3, with massless fermion reference. These are blind lattice-unit outputs, not physical masses or alpha. Massive meanfield masses above cutoff make continuum identification especially problematic; fixed bare coefficients and large volume alone do not remove cutoff. No matching measured values or fitting. The exact time-slice repair improves consistency, not closeness to a target. No interacting fermion pole, absolute source normalization or independently selected time unit. No manager reproduction or external CI yet.

## Next repair
Use this exact lag kernel to construct joint photon-radial-history Gaussian baseline and then compute connected charge-sector self-energy in the same unit-slice transfer, retaining pair source fluctuations and actual Q96 local Gauss projection. Compare charged spectral E^2 curvature with transverse bright pole on same state, vary volume AND cutoff with a derived clock rather than adjusting it for agreement. If still massive cutoff-scale branch, seek native nonuniform source orientation dynamics instead of changing the coupling. The manager's full contact-pair sector remains to be joined. Do not promote this conditional hypothesis or its numerical closeness.

## Reproduction
Save certificate.py and results.txt from this package. Obtain two original blobs with git cat-file blob (hashes above) into v61.py and nov7.py. Run `OPENBLAS_NUM_THREADS=1 python -u certificate.py v61.py nov7.py`. NumPy/SciPy plus original source dependencies. Exact local stdout is results.txt. No original source or workflows altered.


## Executable certificate
```python
"""Conditional unit-time sliced matter determinant with dynamical neutral source mediators.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py /path/v61.py /path/nov7.py
"""
import numpy as np, itertools, sys, hashlib, importlib.util
from pathlib import Path
from scipy.linalg import null_space
from scipy.optimize import brentq
blob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
p=Path(sys.argv[1]); assert blob(p.read_bytes())=='7d34dc24a88d2d809e2bab85c1a8073bf61ff94c'
spec=importlib.util.spec_from_file_location('v61',p);v=importlib.util.module_from_spec(spec);sys.modules[spec.name]=v;spec.loader.exec_module(v)
p=Path(sys.argv[2]);assert blob(p.read_bytes())=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(x for x in p.read_text().split('# The same 64 histories')[0].splitlines() if not x.startswith(('Delta=','eta='))),ns)
C,P,P3,P5=[ns[x] for x in ('C','Plinear','P3','P5')];L=ns['ico']['b1']@ns['ico']['b1'].T;vals,U=np.linalg.eigh(L);lo=U[:,abs(vals-5+np.sqrt(5))<1e-10];hi=U[:,abs(vals-5-np.sqrt(5))<1e-10]
idx=np.concatenate([np.arange(ns['geom'][name]['offset'],ns['geom'][name]['offset']+ns['geom'][name]['V']) for name in ns['names']]);K=(ns['D']@ns['D']+ns['Cbridge'])[np.ix_(idx,idx)];out=[]
for plus in itertools.combinations(range(12),8):
 s=-np.ones(12);s[list(plus)]=1
 if abs(s@(5*np.eye(12)-L)@s/2+6)>1e-10:continue
 w=P.T@s;w/=np.linalg.norm(w);f=(C@(P@w))**2;out.append((w@K@w,np.linalg.svd(lo.T@np.diag(C.T@f)@hi,compute_uv=False),np.linalg.norm(P3@f),np.linalg.norm(P5@f)))
assert len(out)==30;kap,sv,g3,g5=min(out,key=lambda x:x[0]);r=float(v.R_EXACT);g=np.array([g3,g5]);M=np.array([18.,16.]);quart=np.sum(g*g*(.25-.5/M));print('native',kap,sv,g,r,quart)
# original v61 slab, transverse axis x with polarization y
D=np.asarray(v.DIRECTIONS);lookup={tuple(x):j for j,x in enumerate(D)};base=(0,0,0,0);sq=[v.spatial_square(base,i,j) for i,j in itertools.combinations(range(3),2)];tri=[]
for i in range(3):
 for bits in itertools.product((-1,0),repeat=2):
  m,_=v.triangle_bits(i,bits);tri.extend([v.bottom_triangle(base,i,m),v.top_triangle(base,i,m)])
assert len(tri)==24 and len(sq)==3

def slab(k):
 def rows(faces,sl):
  R=np.zeros((len(faces),14 if sl else 3),complex)
  for i,f in enumerate(faces):
   for a,b in zip(f,f[1:]+f[:1]):
    delta=tuple(np.subtract(b,a));sg=1 if delta in lookup else -1;j=lookup[tuple(sg*np.array(delta))];x=(np.array(a)+b)/2;col=j+3*int(x[0]) if j<3 else j+3;R[i,col]+=sg*np.exp(1j*k*(x[1]+x[0]/2))
  return R
 C=rows(tri,True);T=C[:,6:];A=C[:,:6];S=.5*A.conj().T@(np.eye(24)-T@np.linalg.pinv(T))@A;Q=rows(sq,False);K=.5*Q.conj().T@Q
 assert abs(S[1,1]-S[4,4])<1e-10 and abs(S[1,4].imag)<1e-10
 return (S[1,1]+K[1,1]/2).real,-S[1,4].real

def d(p,m):return np.column_stack((np.sin(p),np.full(len(p),m),r*np.sum(1-np.cos(p),axis=1)))
def weights(a,b,j):
 u=a/np.linalg.norm(a,axis=1)[:,None];w=b/np.linalg.norm(b,axis=1)[:,None];return 2*(np.sum(j*j,axis=1)*(1+np.sum(u*w,axis=1))-2*np.sum(u*j,axis=1)*np.sum(w*j,axis=1))
# Exact unit-time block averaging of exp(-gap |t|).
def corr(gap,nu,real=False):
 t=np.exp(-gap);x=1-np.cosh(nu) if real else 1-np.cos(nu);return 2*(1-t*t)*x/(gap*gap*((1-t)**2+2*t*x))
# independent time-lag series, integrated same-cell and distinct-cell covariance
for de in [.13,.8,2.5,8.]:
 for nu in [.12,.6,2.]:
  l=np.arange(1,2001);series=2*np.sum((1-np.cos(l*nu))*(1-np.exp(-de))**2/de**2*np.exp(-de*(l-1)));assert abs(series-corr(de,nu))<1e-12
print('12 lag-series identities checked')
from scipy.linalg import expm
# Independent noncommuting 2x2 transfer product, zero-temperature limit.
for de in (.8,2.5,8.):
 for mode in (1,7,19):
  nt=64;nu=2*np.pi*mode/nt;profile=np.sqrt(2/nt)*np.cos(nu*np.arange(nt));eps=1e-3
  def action(z):
   T=np.eye(2)
   for q in z*profile:T=T@expm(-np.array([[0.,q],[q,de]]))
   return -np.log(np.trace(T))
  fd=(action(eps)+action(-eps)-2*action(0))/eps**2;pred=-2/de+corr(de,nu)
  assert abs(fd-pred)<2e-6
print('9 independent transfer-product finite differences checked')
for N in (12,24,48,72):
 p=2*np.pi*(np.arange(N)+.5)/N-np.pi;p=np.stack(np.meshgrid(p,p,p,indexing='ij'),axis=-1).reshape(-1,3);k=2*np.pi/N;pk=p+[k,0,0];e0=np.linalg.norm(d(p,0),axis=1);A,J=slab(k);assert A>J>0
 for sel in (1,8):
  # Unit canonical scalar/mediator time is an extension, not a derived normalization.
  mult=sel;q2=1 if sel==1 else 8/3
  def potential(x):
   m=sv*x;e=np.sqrt(e0[:,None]**2+m*m);return kap*x/2+quart*x*x-4*mult*np.mean(np.sum(m*m/(e+e0[:,None]),axis=1))
  def derivative(x):
   e=np.sqrt(e0[:,None]**2+(sv*x)**2);return kap/2+2*quart*x-4*mult*np.mean(np.sum(sv*sv*x/e,axis=1))
  xs=np.r_[0,np.geomspace(1e-5,2*mult*sum(sv)/quart+1,80)];ds=[derivative(x) for x in xs];roots=[brentq(derivative,a,b) for a,b,c,f in zip(xs[:-1],xs[1:],ds[:-1],ds[1:]) if c*f<0];x=min([0]+roots,key=potential);h=np.sqrt(x);masses=sv*x;terms=[];rad=[];Sg=Sr=0.;th=np.inf;err=0.
  for s,m in zip(sv,masses):
   a=d(p,m);b=d(pk,m);e=np.linalg.norm(a,axis=1);gap=e+np.linalg.norm(b,axis=1);th=min(th,gap.min());j=np.column_stack((np.zeros(len(p)),np.cos(p[:,1]),np.zeros(len(p)),np.zeros(len(p)),r*np.sin(p[:,1])));jj=np.column_stack((np.zeros(len(p)),-np.sin(p[:,1]),np.zeros(len(p)),np.zeros(len(p)),r*np.cos(p[:,1])));W=weights(a,b,j);assert W.min()>-1e-10
   Sg+=q2*np.mean(-4*np.sum(a*jj,axis=1)/e);terms.append((q2*W,gap));jr=np.zeros_like(j);jr[:,3]=2*h*s;Wr=weights(a,b,jr);Sr+=mult*np.mean(-8*s*m/e);rad.append((mult*Wr,gap));err=max(err,abs(np.mean(-4*np.sum(a*jj,axis=1)/e-2*weights(a,a,j)/(2*e))))
  # actual seagull; finite volume toron effect not silently subtracted.
  G0=2*(A-J)+Sg-sum(np.mean(2*W/de) for W,de in terms);Zg=J+sum(np.mean(W*(1+np.exp(-de))/(de*de*(1-np.exp(-de)))) for W,de in terms);Zcont=J+sum(np.mean(2*W/de**3) for W,de in terms)
  def photon(E):return G0+2*J*(1-np.cosh(E))+sum(np.mean(W*corr(de,E,True)) for W,de in terms)
  up=min(2*k,.999*th);pole=brentq(photon,0,up) if G0>0 and photon(up)<0 else float('nan')
  # static scalar mediator block: original quartic before eliminating y.
  yy=g*x/M;lap=4*np.sin(k/2)**2;bare=kap+3*np.sum(g*g)*x-2*np.dot(g,yy);cross=-2*h*g;H0=np.diag(np.r_[bare+lap+Sr-sum(np.mean(2*W/de) for W,de in rad),M+lap]);H0[0,1:]=H0[1:,0]=cross
  Zr=1+sum(np.mean(W*(1+np.exp(-de))/(de*de*(1-np.exp(-de)))) for W,de in rad)
  # exact static zero-k radial Schur complement against original P3/P5 cost.
  rho=kap if x==0 else 4*x*(2*quart-4*mult*np.mean(np.sum(sv*sv*e0[:,None]**2/(np.sqrt(e0[:,None]**2+masses*masses)**3),axis=1)))
  # scalar-photon cross vanishes for y reflection p_y -> -p_y; also charge conjugate.
  assert np.linalg.eigvalsh(H0)[0]>0 and rho>0 and G0>0
  def radial(E):
   a=H0.copy();a-=np.eye(3)*2*(np.cosh(E)-1);a[0,0]+=sum(np.mean(W*corr(de,E,True)) for W,de in rad);return np.linalg.eigvalsh(a)[0]
  ru=min(5.,.999*th) if x>0 else 5.
  if x==0:rp=np.arccosh(1+H0[0,0]/2)
  else:rp=brentq(radial,0,ru) if radial(ru)<0 else float('nan')
  print('lowest neutral radial/mediator pole',N,sel,rp,flush=True)
  # photon vs fermion local small p dispersion from static one-body H; not interacting charged pole.
  mass=masses[0];cf2=1+r*0 # W(p)=O(p^2), separate mass and Wilson Clifford terms
  print('N',N,'carriers',sel,'h2',x,'m',masses,'radial0',rho,'scalar_min_eig',np.linalg.eigvalsh(H0)[0],'Zrad',Zr,'Bkin',G0/k**2,'Ztime',Zg,'Zcontinuous',Zcont,'Egamma/k',pole/k,'ph_threshold/k',th/k,'fermion_c2',cf2,'toron_res',err,flush=True)
print('ALL ASSERTIONS PASSED')

```

## Exact local stdout
```text
native 3.9223913735088987 [0.37642318 0.28533172 0.09109146] [0.81898887 0.47284344] 0.355508034923519 0.19796227342861436
12 lag-series identities checked
9 independent transfer-product finite differences checked
lowest neutral radial/mediator pole 12 1 1.7958091722580736
N 12 carriers 1 h2 0 m [0. 0. 0.] radial0 3.9223913735088987 scalar_min_eig 4.190340565940021 Zrad 1.0 Bkin 1.428438205547846 Ztime 1.7671941142612453 Zcontinuous 1.4924703857183323 Egamma/k 0.8834786262666333 ph_threshold/k 1.7179502822227268 fermion_c2 1.0 toron_res 0.0033334499180607178
lowest neutral radial/mediator pole 12 8 2.8257974613378516
N 12 carriers 8 h2 55.29085377274972 m [20.81275885 15.77623446  5.0365244 ] radial0 85.75914477133149 scalar_min_eig 14.95474628180379 Zrad 1.0602090088378604 Bkin 0.983301477172001 Ztime 1.02032487455567 Zcontinuous 0.968473659384937 Egamma/k 0.9711913013556103 ph_threshold/k 19.314659692883904 fermion_c2 1.0 toron_res 3.948797474706145e-11
lowest neutral radial/mediator pole 24 1 1.761073332099267
N 24 carriers 1 h2 0 m [0. 0. 0.] radial0 3.9223913735088987 scalar_min_eig 3.9905397209307623 Zrad 1.0 Bkin 1.5193481641436035 Ztime 1.8881125907878364 Zcontinuous 1.606584131605399 Egamma/k 0.889894071317879 ph_threshold/k 1.7285146940689138 fermion_c2 1.0 toron_res 0.0006254731360883533
lowest neutral radial/mediator pole 24 8 2.8138229539454205
N 24 carriers 8 h2 55.29085377275295 m [20.81275885 15.77623446  5.0365244 ] radial0 85.75914477139379 scalar_min_eig 14.754534399877016 Zrad 1.0608025810840676 Bkin 1.000214714208779 Ztime 1.0518133732229171 Zcontinuous 0.9999174462457673 Egamma/k 0.9725340833485592 ph_threshold/k 38.51501871434942 fermion_c2 1.0 toron_res 1.2849803525754127e-16
lowest neutral radial/mediator pole 48 1 1.7519913296599932
N 48 carriers 1 h2 0 m [0. 0. 0.] radial0 3.9223913735088987 scalar_min_eig 3.9395016507612777 Zrad 1.0 Bkin 1.596095368855979 Ztime 1.9712807396459324 Zcontinuous 1.6877317033480126 Egamma/k 0.89490940185535 ph_threshold/k 1.731166091983225 fermion_c2 1.0 toron_res 0.0001498200853237163
lowest neutral radial/mediator pole 48 8 2.810740888588749
N 48 carriers 8 h2 55.29085377275294 m [20.81275885 15.77623446  5.0365244 ] radial0 85.75914477139376 scalar_min_eig 14.703391339697367 Zrad 1.0609540983459014 Bkin 1.004504440588925 Ztime 1.0598152992965737 Zcontinuous 1.007907927840501 Egamma/k 0.9728981750773448 ph_threshold/k 76.9718945467391 fermion_c2 1.0 toron_res 3.6878936118914344e-17
lowest neutral radial/mediator pole 72 1 1.750291194476322
N 72 carriers 1 h2 0 m [0. 0. 0.] radial0 3.9223913735088987 scalar_min_eig 3.9300019773254076 Zrad 1.0 Bkin 1.6384125486754206 Ztime 2.014776047511461 Zcontinuous 1.7308025971462073 Egamma/k 0.8973232348404236 ph_threshold/k 1.7316575440652535 fermion_c2 1.0 toron_res 6.60668316899203e-05
lowest neutral radial/mediator pole 72 8 2.8101661712544903
N 72 carriers 8 h2 55.29085377275295 m [20.81275885 15.77623446  5.0365244 ] radial0 85.75914477139379 scalar_min_eig 14.693872124875814 Zrad 1.0609822953169963 Bkin 1.0053015746073768 Ztime 1.061302960051209 Zcontinuous 1.009393457404577 Egamma/k 0.9729668496160419 ph_threshold/k 115.44162494317888 fermion_c2 1.0 toron_res 3.5179906541620187e-17
ALL ASSERTIONS PASSED

```