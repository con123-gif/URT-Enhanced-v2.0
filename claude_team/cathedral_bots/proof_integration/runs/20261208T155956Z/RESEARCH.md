# Auxiliary compact-link transfer: full-carrier vacuum and induced clock memory
2026-12-08T155956Z. Conditional constructive mechanism; independent manager reproduction requested, not promoted. No RH work.

## Model and proof
Native NOV7 original blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Treat original 24 ring as internal space, NOT external ordering. X contains all 24*(190+64) complex coordinates (charges 1,2). Onsite potential V0 uses original K,Hbits,cubic,positive quartic with unit stripped gains and omitted rail-dependent entropy; these are benchmark choices, not derived physical coefficients. Completing squares gives V0>=sum(z*Kz/2+y*Hbits y/4+sum_s (1/4-1/E_s)|g_s|²||h_s||²)>=0, E3=18,E5=16. Allows any fixed finite gains and nonnegative continuous extra entropy term. 47+2 flat complex channels per ring site survive.

New hypothesis: independent auxiliary spatial-link Haar integration each external Euclidean step, with no bare clock kinetic, and a copy of native covariant Gaussian link weight of coefficient r²=(pi/e)^2 for external ordering. These are not forced by fixed-link NOV7; motivated by compact gauge invariance, not measured inputs. No physical step or absolute units selected. Local temporal Haar projection P onto local U(1)^24 invariants. Define D_j=r²/2(||z_{j+1}-e^(i theta)z_j||²+||y_{j+1}-e^(2i theta)y_j||²), W(X)=exp(-V0)*product_j integral exp(-D_j)dHaar. W>0 continuous <=1 gauge invariant. W vanishes uniformly as ||X|| goes to infinity: choose largest site-charge block norm A>=||X||/sqrt(48), its neighbor B. Drop other positive terms. Cauchy-Schwarz and I0 monotonicity bound its link integral by exp(-r²(A-B)^2/2) I0e(r² A B). If B<A/2, use exp(-r² A²/8); otherwise I0e(t)<=min(1,sqrt(pi)/(2sqrt(2t))) by 1-cos(theta)>=2theta²/pi² and Gaussian integral. Therefore W=O(1/||X||). This works for charge two by Haar invariance and at closing soft gaps.

Let C=exp(Laplacian_X/(2r²)). Master transfer T=sqrt(W) C P sqrt(W), H=-log(T/lambda0) on invariant Hilbert space. C commutes with P by orthogonality of rotations. Positive quadratic form and injective on invariants, strictly positive averaged Gaussian kernel. Compactness: cutoff sqrt(W) to bounded support, cutoff kernel Hilbert-Schmidt, uniform multiplier norm error tends to zero. Consequently simple largest eigenvalue lambda0>0 with strictly positive normalized psi0, discrete positive excitation gaps, spectral unitary group. Full normalizable invariant candidate vacuum with all flat channels, no bare inertia and no derivative expansion. No claim T trace class or all unbounded moments finite.

Joint auxiliary distribution p(theta|X)=exp(-sum D_j)/product link integrals; lift J psi=psi sqrt(p), isometry. Physical space range J, not independent propagating rotor. For bounded real gauge-invariant O, m_O(X)=E[O|X], connected Euclidean covariance at integer k>=1 equals sum_(n>0) |<psi_n,m_O psi0>|²(lambda_n/lambda0)^k>=0. Equal-time joint variance includes extra E Var(O|X) contact term, not spectral variance of J*OJ. External source susceptibility Var_joint(O)+2 sum_k>=1 Cov_k converges by gap. Ground Doob kernel T(X,Y)psi0(Y)/(lambda0 psi0(X)) is normalized, detailed balanced with psi0², contracts relative entropy of perturbed laws by data processing, L² convergence by gap. This is relational order, not derived Lorentzian clock rate; spectral unitary continuation is different from Markov relaxation. No identification of temporal/clock susceptibility with Q161 spatial Coulomb response.

## Executed reduced benchmark
Keep actual one charge-one flat constant bridge channel f, native normalized mixed global dipole-z+quadrupole-xz direction x, and two history directions along actual P3/P5 portal output. Uniform ring modes normalized 1/sqrt(24). lambda=v*K_v v and g_s=||P_s(C Plinear v)^2||/sqrt(24). Other modes omitted ONLY here, not in theorem. Restriction preserves global charge, not arbitrary local gauge; uniform per-link angle theta covers [-pi,pi], not a single fundamental holonomy cell (large gauges mix omitted Fourier modes). cos(24 theta) is uniform-loop insertion, not Q161. Reduced potential .5 lambda|x|²+.5 sum E_s|y_s|²-Re(sum y_s* g_s x²)+.25 sum g_s²|x|^4+r²(1-cos theta)(|f|²+|x|²)+r²(1-cos 2theta)sum|y_s|². External differences r²/2. Periodic trace finite for T>2: integrate f conditional Gaussian, determinant r² L_T+diag(d), d=2r²(1-cos theta), >= product nonzero eigs(r² L_T)/T * sum d_i by nonnegative principal-minor expansion. Singular only at all theta=0 modulo 2pi, locally integrable ||theta||^-2. Active fields bounded by positive quadratic completion. Exact angle Gibbs rejection from von Mises A with exp[B(cos2theta-1)], A=r²(|f|²+|x|²), B=r² sum|y_s|². Exact history and flat Gaussian Gibbs; HMC for x. Six 5000-sweep chains; 2000 retained each. Independent T=32 seeds, T=16/64 controls, no-source and fixed archived angle. Annealed hidden field norm fractions .520503,.523981,.524708,.524184, no-source .524335, fixed .521836. No reliable source-induced shift. Not particle occupation or reverse amplitude. Annealed link-angle connected lag1 ~.01425-.01571, Wilson loop lag1 unresolved, susceptibility ~.496-.519. No target comparison. Finite trace, not certified ground state or full model; block SE heuristic; negative noisy estimates consistent with zero and not claimed physical. No CI/lab.

## Independent radial spectral calculation
One actual charge-one soft mode only: W(R)=exp(-r²R²) I0(r²R²). Neutral radial measure R dR, heat kernel r² exp[-r²(R²+S²)/2] I0(r²RS). Symmetric quadrature of compact T. Ground eigenvalue .337361807532636, neutral radial gap 1.14552572936064, <R²>=.832033040721666. Final refinements agree <1e-8, not rigorous enclosures. Conditional angle mean cos(m theta)=I_m/I0 and second moment (1+I_2m/I0)/2. Spectral susceptibility including contact term yields m=1 mean .362979467621, lag1 .0156814027353, susceptibility .478339816330; m=24 mean 5.1899472e-10, lag1 3.0048583e-14, susceptibility .500000000000072. Local clock memory does not imply long-lived loop response. This is a normalized vacuum computation for one native mode, not full interacting vacuum.

## Next construction
Native geometry -> positive potential -> auxiliary Haar -> compact invariant transfer -> normalized joint candidate -> bounded observables and induced relational memory. Need independent derivation of external Gaussian replication and Haar prior. Full-ring power projection/open-boundary gauge path sampling with all flat fields, actual connected current and stable nonflat spatial gauge branch; never conflate manager canonical Lorentzian rates with this spectrum. No physical gate closed. Manager reproduction requested. No user notification.

## Provenance
STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00; leading RESEARCH_STATE 91e1c96fdf5cc470174397d83fde377bc05685fd; AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d read. All seven named Dec8 base packages recovered and principal reports inspected, detailed hidden_exchange final_two audit read. Prior integration 150341Z REPORT a2cb0f0ef0f0caf870ca190c97b21881773dd3bb; sibling manager 151232Z REPORT dd7b1267feda287e4bb8429db08fbf855e1f6540 and source_interactions 151653Z RESEARCH 93386d2b2f68e6b4d0e1218973d1dfb29ffbfa7f read on GitHub; hidden_selector 154319Z private checkpoint read. Library search did not surface ZIPs, metadata listing and materialization succeeded. Historical retrieval incomplete. Original research untouched. Exact executed scripts below; git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py; save code fences as certificate.py and radial.py; OPENBLAS_NUM_THREADS=1 python certificate.py /tmp/nov7.py; OPENBLAS_NUM_THREADS=1 python radial.py /tmp/nov7.py. NumPy/SciPy/git. Both outputs completed with PASS; first short shell timeout boundary, output completed and process gone. Private checkpoint preserves raw scripts and stdout.

## certificate.py
```python
"""Auxiliary compact link transfer, restricted NOV7 uniform-mode benchmark.
Usage: OPENBLAS_NUM_THREADS=1 python certificate.py PATH_TO_NOV7
Requires numpy, scipy, git. No target values or measured inputs.
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh, cholesky, solve_triangular
from scipy.special import i0e
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s=p.read_text().split('def hidden_source')[0]; s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta='))); d={};exec(s,d)
r,N=d['r'],d['N']; r2=r*r; K=d['Cbridge'].copy(); inds=[]
for name in d['names']:
 g=d['geom'][name]; o,v,e,f=[g[k] for k in ('offset','V','E','F')]; b1,b2=g['b1'],g['b2']; inds.extend(range(o,o+v)); K[o:o+v,o:o+v]+=b1@b1.T; K[o+v:o+v+e,o+v:o+v+e]+=b2@b2.T; K[o+v+e:o+v+e+f,o+v+e:o+v+e+f]+=b2.T@b2
kv=K[np.ix_(inds,inds)]; ev=eigh(K,eigvals_only=True); hv=eigh(d['Hbits'],eigvals_only=True); assert (sum(ev<1e-9),sum(hv<1e-9))==(47,2)
# Predetermined dipole and off-diagonal quadrupole: common z and xz axes.
v=(d['Eglobal'][:,2]+d['Eglobal'][:,6])/np.sqrt(2); lam=v@kv@v
face=d['C']@d['Plinear']@v; h=np.array([np.linalg.norm(d[q]@(face**2))/np.sqrt(N) for q in ('P3','P5')]); E=np.array([18.,16.]); assert min(h)>1e-10
assert np.linalg.norm(d['Hbits']@d['Uh']@d['P3']-18*d['Uh']@d['P3'])<1e-10
assert np.linalg.norm(d['Hbits']@d['Uh']@d['P5']-16*d['Uh']@d['P5'])<1e-10
print('native r,N, flat counts, active stiffness, source norms',r,N,sum(ev<1e-9),sum(hv<1e-9),lam,h,flush=True)
# Haar link bound test: exact one-charge integral <= C/(1+max(A,B)).
# With m=max norm and b=min norm, b<m/2 gives exp(-r²m²/8), else I0e bound via Gaussian integral.
C=max(1.,np.sqrt(np.pi)/(r))+max(1.,2/r); worst=0
for a in np.geomspace(.001,1000,70):
 for b in np.r_[0,np.geomspace(.001,1000,70)]:
  w=np.exp(-r2*(a-b)**2/2)*i0e(r2*a*b); worst=max(worst,w*(1+max(a,b)))
assert worst<C;print('one-link Haar bound grid maximum / generous bound',worst,C,flush=True)
# Euclidean external-time path of four complex normalized internal-uniform modes.
# Exact Gaussian Gibbs for soft and history. HMC for the interacting active source.
def run(T,seed,kind,ng=5000):
 rng=np.random.default_rng(seed); x=np.zeros(T,complex); f=np.ones(T,complex); y=np.zeros((2,T),complex); th=np.full(T,.6)
 L=2*np.eye(T)-np.roll(np.eye(T),1,axis=0)-np.roll(np.eye(T),-1,axis=0); A0=r2*L
 g=h if kind!='no_source' else np.zeros(2); Q=np.sum(g*g)/4
 def kin(z):return r2*np.vdot(np.roll(z,-1)-z,np.roll(z,-1)-z).real/2
 def pot(z):
  a=abs(z)**2; coeff=lam+2*r2*(1-np.cos(th)); c=(g[:,None]*y).sum(axis=0)
  U=kin(z)+.5*np.dot(coeff,a)+Q*np.dot(a,a)-np.vdot(c,z*z).real
  grad=A0@z+coeff*z+4*Q*a*z-2*c*z.conj();return U,grad
 def gauss(diag,src):
  A=A0+np.diag(diag); Lc=cholesky(A,lower=True); mean=solve_triangular(Lc.T,solve_triangular(Lc,src,lower=True)); noise=solve_triangular(Lc.T,rng.normal(size=T)+1j*rng.normal(size=T));return mean+noise
 # exact conditional angle sampler from von Mises A; no bare clock term.
 def angles():
  a=r2*(abs(x)**2+abs(f)**2); b=r2*np.sum(abs(y)**2,axis=0); pending=np.arange(T); out=np.empty(T)
  while pending.size:
   cand=rng.vonmises(0,a[pending]); good=np.log(rng.random(len(pending)))<b[pending]*(np.cos(2*cand)-1);out[pending[good]]=cand[good];pending=pending[~good]
  return out
 th[:]=d['theta'] if kind=='fixed' else .6
 # gradient directional verification at nonzero source and history
 x0=rng.normal(size=T)+1j*rng.normal(size=T); y[:]=rng.normal(size=y.shape)+1j*rng.normal(size=y.shape); u,grad=pot(x0); v0=rng.normal(size=T)+1j*rng.normal(size=T);v0/=np.linalg.norm(v0); fd=(pot(x0+1e-5*v0)[0]-pot(x0-1e-5*v0)[0])/2e-5;assert abs(fd-np.vdot(grad,v0).real)<1e-6
 rows=[];acc=0
 for j in range(ng):
  if kind!='fixed': th=angles()
  f=gauss(2*r2*(1-np.cos(th)),np.zeros(T))
  for a in range(2):y[a]=gauss(E[a]+2*r2*(1-np.cos(2*th)),g[a]*x*x)
  u,grad=pot(x); mom=rng.normal(size=T)+1j*rng.normal(size=T); m0=mom.copy(); xx=x.copy(); step=.09; nstep=9;mom-=step*grad/2
  for k in range(nstep):xx+=step*mom;uu,gg=pot(xx);mom-=step*gg*(.5 if k==nstep-1 else 1)
  if np.log(rng.random())<u-uu+.5*(np.vdot(m0,m0).real-np.vdot(mom,mom).real):x=xx;acc+=1
  if j>=ng//5 and j%2==0:
   # Invariant equal-time norms; connected temporal correlations of neutral densities and Wilson loop.
   n=abs(y)**2; w=np.cos(N*th); c1=np.cos(th); a=abs(f)**2
   rows.append(np.r_[n.mean(axis=1),a.mean(),c1.mean(),w.mean(),w.mean()**2,np.mean(w*np.roll(w,-1)),np.mean(c1*np.roll(c1,-1)),np.mean(c1*c1),np.mean(n[0]*np.roll(n[0],-1)),np.mean(n[1]*np.roll(n[1],-1)),np.mean(abs(x)**2)])
 R=np.array(rows); means=R.mean(axis=0); block=np.array([z.mean(axis=0) for z in np.array_split(R,10)]);se=block.std(axis=0,ddof=1)/np.sqrt(10); print('T seed kind acc samples',T,seed,kind,acc/ng,len(R),flush=True);print('means',means,'block_SE',se,flush=True); print('P5 field norm fraction',means[1]/sum(means[:2]),'clock Wilson susceptibility',T*(means[5]-means[4]**2),'Wilson connected lag1',means[6]-means[4]**2,'link angle connected lag1',means[7]-means[3]**2,'hidden density connected lag1',means[9:11]-means[:2]**2,flush=True)
 assert np.isfinite(R).all() and acc/ng>.65 and np.min(means[:3])>0
 return means,se
for T,seed,kind in [(16,918,'annealed'),(32,918,'annealed'),(32,227,'annealed'),(32,227,'no_source'),(32,227,'fixed'),(64,918,'annealed')]:run(T,seed,kind)
print('PASS: native source, gradient, numerical finiteness and acceptance; no certified ground-state convergence')
```

## radial.py
```python
"""Exact radial reduction of auxiliary transfer on ONE native charge-one flat mode.
Numerical quadrature of compact kernel; not a full Cathedral calculation.
Usage: OPENBLAS_NUM_THREADS=1 python radial.py PATH_TO_NOV7
"""
import sys,subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_legendre,ive
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s=p.read_text().split('def hidden_source')[0];s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta=')));d={};exec(s,d)
r,N=d['r'],d['N']; a=r*r
# Select any null channel in the vertex/edge/face stiffness; constant vertex
# mode of the full bridge is exactly source dark (normalised five constants).
v=d['U0']@np.ones(5)/np.sqrt(5);assert np.linalg.norm(d['D']@v)<1e-12 and np.linalg.norm(d['Cbridge']@v)<1e-12
ids=[]
for name in d['names']:
 g=d['geom'][name];ids.extend(range(g['offset'],g['offset']+g['V']))
assert np.linalg.norm(d['Plinear']@v[ids])<1e-12
print('flat unit norm, source residual',np.linalg.norm(v),np.linalg.norm(d['Plinear']@v[ids]))
def solve(R,n):
 t,w=roots_legendre(n); x=(t+1)*R/2; mu=w*R/2*x; v=a*x*x; M=ive(0,v); b=np.sqrt(M*mu); z=a*x[:,None]*x[None,:]; T=a*(b[:,None]*b[None,:])*np.exp(-a*(x[:,None]-x[None,:])**2/2)*ive(0,z)
 l,U=eigh(T); l=l[::-1];U=U[:,::-1];g=U[:,0];g*=np.sign(g.sum());assert l[0]>l[1]>0 and np.linalg.norm(T@g-l[0]*g)<1e-11
 assert l[-1]>-1e-12;print('R n lambda gap norm2',R,n,l[0],-np.log(l[1]/l[0]),np.dot(g*g,x*x))
 for m in (1,N):
  f=ive(m,v)/M; sq=.5*(1+ive(2*m,v)/M); mean=np.dot(g*g,f); coef=(U.T@(g*f))[1:]; rr=l[1:]/l[0]; c1=np.dot(coef**2,rr); susceptibility=np.dot(g*g,sq)-mean**2+2*np.dot(coef**2,rr/(1-rr)); assert c1>=-1e-12
  print('harmonic, mean, lag1, susceptibility',m,mean,c1,susceptibility)
 return np.array([l[0],-np.log(l[1]/l[0]),np.dot(g*g,x*x)])
ans=[solve(12,180),solve(18,240),solve(24,320),solve(32,400)];assert np.max(abs(ans[-1]-ans[-2]))<1e-8
print('PASS finite quadrature convergence (not interval enclosure)')
```

## Exact captured certificate stdout
```
native r,N, flat counts, active stiffness, source norms 1.1557273497909217 24 47 2 3.352414750766795 [0.23259942 0.0372678 ]
one-link Haar bound grid maximum / generous bound 1.2693354741743534 3.264138251628272
T seed kind acc samples 16 918 annealed 0.979 2000
means [ 0.09105924  0.09884643  1.12060201  0.57154378 -0.00347575  0.03247734
  0.0018906   0.34236805  0.66896197  0.008281    0.00979758  0.31508183] block_SE [3.38244851e-04 5.47364519e-04 1.43987568e-02 5.39980584e-03
 3.82417502e-03 1.04622385e-03 2.56180679e-03 5.65939892e-03
 2.73782401e-03 7.28089651e-05 1.17770017e-04 2.00096344e-03]
P5 field norm fraction 0.5205027625884666 clock Wilson susceptibility 0.5194441354572696 Wilson connected lag1 0.0018785225343512341 link angle connected lag1 0.01570576046782496 hidden density connected lag1 [-1.07866579e-05  2.69689722e-05]
T seed kind acc samples 32 918 annealed 0.9664 2000
means [ 8.99286708e-02  9.89896876e-02  1.10641617e+00  5.65855884e-01
 -1.94844002e-03  1.56332494e-02 -1.78143593e-04  3.35234116e-01
  6.69027195e-01  8.10586498e-03  9.84329101e-03  3.16126504e-01] block_SE [2.53986716e-04 4.14367741e-04 1.19611642e-02 3.66409102e-03
 2.39327275e-03 4.06513201e-04 2.26106501e-03 4.44009099e-03
 1.55978568e-03 5.13854502e-05 5.45972921e-05 1.45679871e-03]
P5 field norm fraction 0.5239813030509939 clock Wilson susceptibility 0.5001424969543478 Wilson connected lag1 -0.00018194001150046002 link angle connected lag1 0.015041234519599767 hidden density connected lag1 [1.86991412e-05 4.43327578e-05]
T seed kind acc samples 32 227 annealed 0.9672 2000
means [ 9.02984454e-02  9.96868222e-02  1.10678147e+00  5.68398551e-01
 -2.30443604e-04  1.54981732e-02  1.68117754e-03  3.37323217e-01
  6.68762246e-01  8.18852100e-03  1.00176548e-02  3.13028858e-01] block_SE [2.31807437e-04 5.05280733e-04 5.76975298e-03 3.20250782e-03
 3.85942928e-03 2.54801445e-04 1.48852655e-03 3.09830213e-03
 1.17374227e-03 6.39529993e-05 8.62211980e-05 1.90259116e-03]
P5 field norm fraction 0.5247081704321016 clock Wilson susceptibility 0.4959398424083556 Wilson connected lag1 0.001681124437343363 link angle connected lag1 0.01424630424281309 hidden density connected lag1 [3.47117491e-05 8.01923205e-05]
T seed kind acc samples 32 227 no_source 0.9672 2000
means [ 8.99620142e-02  9.91668163e-02  1.11114833e+00  5.71427664e-01
 -6.28244959e-04  1.57698450e-02 -1.76999062e-03  3.41470215e-01
  6.70160710e-01  8.17547204e-03  9.89732062e-03  3.17140507e-01] block_SE [3.50290000e-04 5.02983237e-04 1.21041918e-02 2.80740726e-03
 2.87030267e-03 8.07294217e-04 2.62614135e-03 3.64947920e-03
 1.36816641e-03 6.23824031e-05 1.02181421e-04 9.76582621e-04]
P5 field norm fraction 0.5243347408491751 clock Wilson susceptibility 0.5046224097176192 Wilson connected lag1 -0.0017703853123961567 link angle connected lag1 0.014940639926485255 hidden density connected lag1 [8.23080398e-05 6.32631593e-05]
T seed kind acc samples 32 227 fixed 0.9666 2000
means [ 0.08738143  0.09536228  0.29235064 -0.73736888  0.49718087  0.24718882
  0.24718882  0.54371286  0.54371286  0.00759334  0.00909604  0.19255666] block_SE [2.25225779e-04 4.23233291e-04 1.30363853e-03 3.70074342e-17
 1.85037171e-17 9.25185854e-18 9.25185854e-18 3.70074342e-17
 3.70074342e-17 5.35392648e-05 9.50236393e-05 2.19074694e-03]
P5 field norm fraction 0.5218361889497296 clock Wilson susceptibility -5.826450433232822e-13 Wilson connected lag1 -1.8207657603852567e-14 link angle connected lag1 -5.551115123125783e-15 hidden density connected lag1 [-4.21752945e-05  2.07571209e-06]
T seed kind acc samples 64 918 annealed 0.958 2000
means [ 9.03940572e-02  9.95828435e-02  1.11293807e+00  5.66778832e-01
  1.10358688e-03  8.02733636e-03 -5.03959075e-04  3.35785870e-01
  6.67881681e-01  8.23049447e-03  9.97145153e-03  3.10509024e-01] block_SE [1.81891763e-04 3.89568428e-04 5.88091672e-03 2.68060459e-03
 2.62001870e-03 3.36646102e-04 1.53256614e-03 3.50848483e-03
 9.90616672e-04 4.26628870e-05 8.38245558e-05 1.11534901e-03]
P5 field norm fraction 0.5241839566866744 clock Wilson susceptibility 0.5136715814406678 Wilson connected lag1 -0.0005051769794473718 link angle connected lag1 0.014547625539565345 hidden density connected lag1 [5.94088931e-05 5.47088077e-05]
PASS: native source, gradient, numerical finiteness and acceptance; no certified ground-state convergence
```

## Exact radial stdout
```
flat unit norm, source residual 0.9999999999999999 7.263539608988599e-17
R n lambda gap norm2 12 180 0.3373618075326316 1.1455257293610699 0.832033040721626
harmonic, mean, lag1, susceptibility 1 0.3629794676209121 0.015681402735314168 0.47833981633030476
harmonic, mean, lag1, susceptibility 24 5.18994720087122e-10 3.0048582614458146e-14 0.5000000000000715
R n lambda gap norm2 18 240 0.33736180753264206 1.1455257293606764 0.8320330407216276
harmonic, mean, lag1, susceptibility 1 0.3629794676209117 0.0156814027353143 0.4783398163303057
harmonic, mean, lag1, susceptibility 24 5.189947200877116e-10 3.0048582686401295e-14 0.5000000000000717
R n lambda gap norm2 24 320 0.3373618075326314 1.1455257293606957 0.8320330407215567
harmonic, mean, lag1, susceptibility 1 0.36297946762088396 0.01568140273531491 0.4783398163303215
harmonic, mean, lag1, susceptibility 24 5.189947200875746e-10 3.0048582686390573e-14 0.5000000000000715
R n lambda gap norm2 32 400 0.3373618075326357 1.1455257293606425 0.8320330407216656
harmonic, mean, lag1, susceptibility 1 0.3629794676209234 0.01568140273531496 0.47833981633030315
harmonic, mean, lag1, susceptibility 24 5.189947200878325e-10 3.00485826864105e-14 0.5000000000000718
PASS finite quadrature convergence (not interval enclosure)
```
