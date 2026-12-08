# Cathedral manager — coupled hidden-ray transfer and Ward-exact mixed dynamics
2026-12-08T191342Z. Conditional constructive model and independent reproduction; not promoted. No RH work.

## Provenance and dependencies
Read AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading docs/RESEARCH_STATE.md aff4ebd7e15b06b58411317ba87c669c79afe101. Materialized all seven named Dec8 packages, inspected their principal report openings and the prior manager's report. Metadata listing recovered 15 latest available lane checkpoints (including entropy); examined the report sections and matching public report/code from each lane. The newest exact-certification public run 191019Z arrived after the private checkpoint listing; its previous 180303Z private archive was recovered, its new public certificate read, but its new private checkpoint was not recovered. No full historical queue or CI replay. Native NOV7 source `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py` Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 extracted from native-computation checkpoint, verified before executing geometry prefix with Delta/eta definitions excluded. No measured/frozen target input. All changes confined to timestamped manager research, not the original action or registry.

## 1. Construction: both bright histories on the same compact spatial dimer
The native-computation worker 190522Z (report e575770f6d5f85b93390ae3bfa98441f933ec006) built a positivity-preserving transfer with one retained history ray at a time. Independently reproduce that benchmark using exact Fourier-Bessel convolution rather than angular trapezoids, then retain both rays simultaneously. This couples the hidden carriers to the *same* scalar charge-one spatial current and common Gauss constraint, a viable alternative to interpreting separate hidden covariance calculations as a population ratio.

As a declared extension only, use the worker's unit Euclidean time step, canonical complex matter hopping c=r^2, triangle Wilson weight 1/2, native bright vertex ray v=(Eglobal[:,0]+Eglobal[:,3])/sqrt(2), one aligned bright history ray for each quartet, equal unsuppressed cubic gains. Let m=v^T K v for native K=(D^2+Cbridge)|vertices, F=C Plinear, g_s=||P_s(Fv)^2||, b=(g_3^2+g_5^2)/4 and mu_3=18, mu_5=16. Local potential

  m R^2/2 + sum_s mu_s H_s^2/2 - sum_s g_s R^2 H_s cos p_s + b R^4.

Completing both squares simultaneously leaves quartic coefficient b - sum_s g_s^2/(2 mu_s)>0. Each temporal slice has two vertices with compact relative phases p_s,i=chi_s,i-2theta_i and spatial link angle A. Fourier labels n,h_3,1,h_3,2,h_5,1,h_5,2 are integers. Exact temporal gauge integration gives m_1=n-2(h_3,1+h_5,1), m_2=-n-2(h_3,2+h_5,2), hence total charge m_1+m_2+2 sum h=0 on every basis element. The history sectors are not independently neutralized. Radial measure is R dR, H dH. With Gaussian onsite and incident-link self terms factored into this measure, D is block diagonal in these Fourier labels, tensor of six positive Bessel radial kernels times (I_n(1/2)/I_0(1/2))^2. Each radial kernel I_|q|(c x y) is PSD by its nonnegative power series. W=exp[c R1 R2 cos A + sum_s,i g_s R_i^2 H_s,i cos p_s,i - b sum_i R_i^4]. Full transfer W^(1/2) D W^(1/2) is compact and positivity improving in the untruncated coordinate representation: the integrated coordinate gauge kernel is strictly positive, and 2xy<=x^2+y^2 bounds hopping factors so the completed quartic plus positive onsite mass gives the Hilbert-Schmidt bound. The unique positive leading eigenstate and gap refer to this conditional finite-cell transfer, not infinite-volume physics. The computationally convenient isospectral S=D^(1/2) W D^(1/2) has exact Fourier Toeplitz entries I_|j-k|(a) for each angular factor; no angular aliasing or finite angular grid. Radial Gauss-Laguerre and Fourier cutoffs are numerical controls. No independent native selection of this ray, coefficients of the time action, or external Q161 photon charge identification.

## 2. Exact Ward identity and low-frequency kernel (new efficient combined calculation)
Define integer diagonal phase translation generators N=(n,h_3,1-h_3,2,h_5,1-h_5,2). Their shifts leave the static spectrum unchanged because D commutes with all N and S(a)=exp(i a.N) S exp(-i a.N). The exact identity survives Fourier Galerkin truncation (unlike angular quadrature). Let p be normalized even top eigenvector, lambda the top eigenvalue, T=S/lambda on the odd sector. Write z_a=N_a p. The source insertion is i[N_a,S]p/lambda=i(I-T)z_a. For positive times C_ab(k)=u_a^T T^(k-1)u_b with u_a=(I-T)z_a. Uniform shift invariance is the exact static Ward cancellation including equal-time/contact term; it is not a vanishing dynamical susceptibility. Subtracted temporal-frequency kernel is 2 sum_(k>=1)(1-cos(k nu)) C_ab(k). Summing the geometric series yields spectral weights 2(1+t)(1-cos nu)/((1-t)(1-2t cos nu+t^2)) for each eigenvalue t of T. It is PSD for real nu. Its nu^2 coefficient is

  kappa_ab = u_a^T (1+T)(1-T)^(-3) u_b = z_a^T (1+T)(1-T)^(-1) z_b.

The second equality follows from the exact commutator and commutation of all resolvent powers. It replaces three solves per source by one and holds for both rays jointly, without a static susceptibility-to-charge identification. Independent direct triple-resolvent computation checks the equality in every numerical case. The mixed 3/5 coefficient is permitted to be negative; the full matrix is PSD. This is an induced kinetic metric on internal source phase shifts, not yet the coefficient of an external electromagnetic action. The conditional one-ray worker's numerical kappa at R=1,L=1 agrees with independent exact-convolution evaluation to ~7e-15 (J diagonal), with R=2,L=1 difference ~4e-11, attributable to angular quadrature. No conclusion drawn about all worker claims.

## 3. Executed results and limits
11 local cases (5 one-ray, 5 joint including refinements, 1 zero-cubic control), dimensions 27 through 200000. Native m=3.384414077444636, c=1.3357057070547476, g^2=(.54169697,.075), b=.1541742419234328. At R=2,L=2 joint, kappa_JJ=.0001407469318354211, kappa_J3=7.744501066895417e-8, kappa_J5=1.3194131399906195e-8, kappa_35=-1.5802701780868613e-8, kappa_33=1.9720385576600752e-5, kappa_55=3.3726450846659722e-6. R=3,L=1 confirms signs and comparable values; no rigorous radial error enclosure. Zero cubic (retain both fields and quartic) eliminates the mixed responses to numerical precision. The scalar-only response is .00013790105797315143 in that control. The joint finite transfer gap at R=3,L=1 is 3.3737557248315264, not a physical photon pole; odd source poles may be different. Maximum leading-eigenvector residual 2.68e-15, resolvent agreement 4.07e-17, CG residual 9.12e-13. All programmed positivity, integer neutrality, symmetry and residual assertions passed. The two radial mean squares .1955642221728457 and .21653063199289624 are *not* occupation probabilities (nor zero-point-subtracted particle counts). There is no physical reverse amplitude or absolute charge identified. No parameters fitted, no continuum extrapolation claimed, no original file modifications. Quantization/time action, winding measure, spatial bulk, other vertex/hidden rays, external conserved charge and source mapping still require construction. No notification candidate.

## 4. Dependency graph / concrete distinct tasks
Priority 1: derive canonical constrained clock/charge transfer from native action -> dynamically prepared common neutral state -> hidden real-time conversion. Priority 2: stable interacting gauge measure -> conserved unit-charge connected response -> bulk pole. Bridge: same state/action must yield both observables, not combine unrelated scalar normalizations. Reuse existing obstructions as constraints. Joint Euclidean transfer and Lorentzian collision hypotheses are alternatives until a common quantization identifies them. Entropy lane must not substitute Doob postselection for preparation. The new exact commutator formula is available to all compact transfer lanes, so do not repeat the one-ray benchmark. Instructions are published here; live schedule/task dispatch has not been changed.

| Lane | Next distinct falsifiable deliverable |
|---|---|
| native_computation | Start from manager joint-ray transfer; enlarge to square tube and spatially varying source. Compute nonzero wavevector J response and magnetic insertion, with both rays and charge constraint. No redo of dimer. |
| proof_integration | Build a single positive time-sliced measure coupling winding-seam Mehler spectator determinant to active two-ray transfer; derive time scaling, or mark chosen canonical kinetic law. Compare explicit winding integration and fixed path. |
| hidden_selector | Apply full noncommuting coherent return kernel to moving neutral daughter-pair density with actual correlations; give trace-normalized inverse amplitude, energy-resolved and absolute (not conditional only). |
| energy_exchange | Include mixed H3+ H5- channels from latest exact certificate in the all-clock kinetic network; resolve signed charges and winding, recompute exact conservation rank and equilibrium on the same energy fiber; test kinetic-to-coherent covariance. |
| urt_control_law | Build two-sign crossed-quartic coherent contact resolvent (not independent product) with energy-conserving incoming density from energy lane; verify optical theorem and exact return kernel. |
| geometric_transfer | Find real-neutral orbit or periodic solution with outgoing/incoming radiation; derive Floquet stability including every sideband, not fixed external chirality. |
| source_interactions | Extend local Gauss-projected contact strings to dynamical closed-loop sector with native external gauge coupling; compare mixed current matrix to dimer and retain original charge. |
| continuum_metric | Couple full momentum positive transfer to source-pair sector and compare temporal/spatial Ward-normalized kernel at multiple volumes; derive rather than assign speed scale. |
| gauge_pole | Construct full compact measure around exact stationary torons and nonflat sectors, sampling all physical links; calculate conserved Wilson response and finite-size control, not just Gaussian extrema. |
| spectral_normalization | Evaluate external Q161 unit-charge connected kernel with contact term and exact toron integration, using full compact state from gauge lane; test current normalization without multiplicity divisor. |
| physical_observables | Convert constrained local equilibria into state-weighted native Q161 conserved current, test competing preparations and dark-sector weights; no selected density or charge rescale. |
| entropy_dynamics | Construct autonomous energy-conserving source preparation and complementary energy/entropy flux in both signs, distinguishing it from Doob conditioning. Publish fresh executable and stdout; last available run 164314Z. |
| exact_certification | Validate latest mixed neutral scattering and sign-resolved rank with exact support and detailed balance; then certify joint transfer charge constraint and PSD under two-ray truncations without duplicate numeric replay. |
| independent_audit | Independently implement joint-ray phase generator commutator and compare full matrix against direct temporal source response, then extend crossed quartic with Gauss law. Audit radial convergence and current convention. |
| research_manager | Combine square-tube response and integrated winding measure with independently generated incoming neutral state. Require independent physical identity, not just matching numbers, before either gate. |

## 5. Publication audit
Fetched per-commit changed-path metadata and branch content (latest report or bundled certificate). All 15 lanes have substantive publication evidence. This is not complete historical backfill nor a full byte comparison of all certificates. New exact certification has public code only as observed; no new private output found at audit time, so cannot truthfully backfill it. Energy stdout is already embedded in public certificate, with standalone path absent; gauge toron and realspace logs standalone paths absent. Append their exact private checkpoint records below, as worker evidence, not independently executed by manager. Prior manager backfilled selected excerpts. Full historical archives and current live execution remain incompletely verified. Physical observables public audit identifies verified stdout and supersedes two transcriptions. Latest native, continuum, source, spectral and hidden runs have code/results in published commits. Integration and control have separate commits for code/stdout. No changes to sibling directories.

| lane | verified publication commit (report/code or latest substantive) |
|---|---|
| native_computation | 4a5c2ad0a5982f82157dd8ad3ac6854e4b338daa |
| physical_observables | afb06d31c510a2124abccec5cb753aae0cc4bdcd |
| energy_exchange | ec3066e98f256db99744667f528ef1d81a6b7e68 |
| proof_integration | 3e00df8e7f54902a0ff9bbc960073b81872af137 (report), 6a7832e85c1956c3294b387a4fe8b2004496d1b2 (code), 2b9101f47bb0f2514af43fd656b060ed6d459d2f (stdout) |
| independent_audit | 28c053493f6e1641fa16b778896ab005ae841940 |
| hidden_selector | d2ca52a5f56b6336d1204686cc86a30296c6e63d |
| spectral_normalization | 66be90b8a049bbcb2cb334b8349980ec0fbb6f59 |
| research_manager previous | 46471a66533257de7e995eee3fc7d53dbda8405c |
| continuum_metric | 52611c1c4c969cfbe1c566d45184db0f230786e7 |
| geometric_transfer | 69e9adf6cec6de751e2210a861d50897241a8632 |
| urt_control_law | ff58343626d5d4829af13b0f9a78c15ecfa00788 (report), 025e7da01701198df064c31cb7743113def5515b (code), d238ff71a07c1749f5644b9719960b13d2027413 (stdout) |
| gauge_pole | 1afdcdb35678ae430372a9e83a09c10fec65236a |
| source_interactions | ebc7963a23f936c5bc8f8418724fd09e164c44cb |
| exact_certification | bf36dc57f86a20be3acde1801f9b76c81dfdfff7 |
| entropy_dynamics | e07872953ca217e5aebcf5ae7c39fbb00eea00e0 |

## 6. Reproduce
From newtons-cathedral checkout, `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py`. Extract the code section below as certificate.py (Git blob 8e2865dfcd8728061debd3d39fb20da5f95844ff). `OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py > results.txt 2>&1`; `OPENBLAS_NUM_THREADS=1 python -u -c 'import sys;sys.argv=["certificate.py","nov7.py"];import certificate as m;m.run(2,2,[0,1],1);m.run(3,1,[0,1],1)' > refine.txt 2>&1`. Python NumPy SciPy, original NOV7 geometry dependencies. Captured stdout Git blobs 3d9ddfd447db28e5a5c0531f3ccc425165630baa and d4142c8b0859454d1d8a122ce1d03c249e6fbae4. Local execution only; not CI or interval certificate. Private backup includes separate code and logs. Neither gate closed. No RH work.

## Executable certificate.py
```python
"""Joint Gauss-neutral dimer, both native bright history rays. Conditional model."""
import sys,hashlib,numpy as np
from pathlib import Path
from scipy.special import roots_laguerre,iv
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator,eigsh,cg
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in src.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
v=(ns['Eglobal'][:,0]+ns['Eglobal'][:,3])/np.sqrt(2); inds=[]
for name in ns['names']:
 g=ns['geom'][name];inds+=list(range(g['offset'],g['offset']+g['V']))
D=ns['D'];K=(D@D+ns['Cbridge'])[np.ix_(inds,inds)]; F=ns['C']@ns['Plinear'];c=ns['r']**2;m=float(v@K@v)
g2=np.array([np.linalg.norm(ns[s]@(F@v)**2)**2 for s in ['P3','P5']]);b=g2.sum()/4
print('native m,c,g2,b',m,c,g2,b,flush=True)
assert b-np.sum(g2/np.array([36,32]))>0

def run(R,L,sectors,scale=1):
 # Fourier variables: n, then h_s,1, h_s,2 for each retained species.
 N=1+2*len(sectors); s=2*L+1; nf=s**N; nr=R**(N+1); dim=nf*nr
 fl=np.indices((s,)*N).reshape(N,-1).T-L;n=fl[:,0];h=fl[:,1:];m1=n-2*h[:,::2].sum(1);m2=-n-2*h[:,1::2].sum(1)
 assert np.all(m1+m2+2*h.sum(1)==0)
 u,w=roots_laguerre(R);a=np.sqrt(u/(m/2+1.5*c)); rad=[a,a];cts=[c,c];charges=[m1,m2]
 for j,sect in enumerate(sectors):
  for k in range(2):
   rad.append(np.sqrt(u/([18,16][sect]/2+c)));cts.append(c);charges.append(h[:,2*j+k])
 rr=np.stack(np.meshgrid(*rad,indexing='ij')).reshape(N+1,-1);r1,r2=rr[:2]
 def root(rad,ct,k):
  B=np.sqrt(w[:,None]*w[None,:])*iv(k,ct*rad[:,None]*rad[None,:]);e,V=eigh(B);assert e.min()>-1e-12;return (V*np.sqrt(np.maximum(e,0)))@V.T
 roots=[]
 for r,ct,q in zip(rad,cts,charges):
  A=np.array([root(r,ct,k) for k in range(int(max(abs(q)))+1)]);roots.append(A[abs(q)])
 gc=iv(abs(n),.5)/iv(0,.5)
 def ax(x,A,j):
  y=np.moveaxis(x,j+1,-1);y=np.einsum('f...i,fai->f...a',y,A,optimize=True);return np.moveaxis(y,-1,j+1)
 def rt(x):
  x=x.reshape((nf,)+(R,)*(N+1))
  for j,A in enumerate(roots):x=ax(x,A,j)
  return x.reshape(nf,nr)*gc[:,None]
 coeff=[c*r1*r2];
 for j,sect in enumerate(sectors):coeff += [scale*np.sqrt(g2[sect])*r1**2*rr[2+2*j],scale*np.sqrt(g2[sect])*r2**2*rr[3+2*j]]
 d=np.arange(s)[:,None]-np.arange(s)[None,:]; mats=[iv(abs(d)[None,:,:],q[:,None,None]) for q in coeff]
 quart=np.exp(-b*(r1**4+r2**4))
 def op(x,mult=1):
  y=rt(x).T.reshape((nr,)+(s,)*N)
  for j,A in enumerate(mats):y=ax(y,A,j)
  return rt((y.reshape(nr,nf)*(quart*mult if np.isscalar(mult) else quart*mult)[:,None]).T).ravel()
 H=LinearOperator((dim,dim),matvec=op,dtype=float);rng=np.random.default_rng(19);x=rng.normal(size=dim);y=rng.normal(size=dim)
 assert abs(x@(H@y)-y@(H@x))<1e-10*max(1,abs(x@(H@y)))
 if dim<=300:
  A=np.column_stack([op(e) for e in np.eye(dim)]);ev,V=eigh(A);assert ev.min()>-1e-11*ev.max();lam=ev[-1];p=V[:,-1]
 else:
  ev,V=eigsh(H,k=2,which='LA',v0=x,tol=1e-10);lam=ev[-1];p=V[:,-1]
 # Exact Fourier inversion parity
 def odd(x):return ((x.reshape(nf,nr)-x.reshape(nf,nr)[::-1])/2).ravel()
 p=p-odd(p);p/=np.linalg.norm(p);res=np.linalg.norm(op(p)/lam-p);assert res<1e-8
 def T(x):return odd(op(x)/lam)
 G=[n]+[h[:,2*j]-h[:,2*j+1] for j in range(len(sectors))]; z=np.array([(q[:,None]*p.reshape(nf,nr)).ravel() for q in G]); U=np.array([a-T(a) for a in z]);
 M=LinearOperator((dim,dim),matvec=lambda x:x-T(x),dtype=float);kap=[];err=0
 for a in z:
  if np.linalg.norm(a)<1e-15:kap.append(np.zeros(len(z)));continue
  w0,info=cg(M,a,rtol=1e-12,atol=0);assert info==0;err=max(err,np.linalg.norm(M@w0-a)/np.linalg.norm(a));kap.append(z@(2*w0-a))
 kap=np.array(kap).T;assert np.linalg.eigvalsh(kap).min()>-1e-11 and np.max(abs(kap-kap.T))<1e-10
 # Independent direct current triple inverse, all columns.
 direct=[]
 for a in U:
  x=a;ys=[]
  for _ in range(3):
   x,info=cg(M,x,rtol=1e-12,atol=0);assert info==0;ys.append(x)
  direct.append(U@(2*ys[2]-ys[1]))
 check=np.max(abs(kap-np.array(direct).T));assert check<1e-10
 occ=[float(p@op(p,rr[2+2*j]**2+rr[3+2*j]**2)/lam) for j in range(len(sectors))]
 print(dict(R=R,L=L,sectors=sectors,scale=scale,dim=dim,lam=lam,gap=-np.log(ev[-2]/lam),res=res,occ=occ,kappa=kap.tolist(),check=check,solve=err),flush=True)
if __name__=='__main__':
 for R,L,sectors,scale in [(1,1,[0],1),(2,1,[0],1),(3,1,[0],1),(1,1,[1],1),(2,1,[1],1),(1,1,[0,1],1),(1,2,[0,1],1),(2,1,[0,1],1),(2,1,[0,1],0)]:run(R,L,sectors,scale)
```

## Exact results.txt
```text
native m,c,g2,b 3.384414077444636 1.3357057070547476 [0.54169697 0.075     ] 0.1541742419234328
{'R': 1, 'L': 1, 'sectors': [0], 'scale': 1, 'dim': 27, 'lam': np.float64(1.0886993265979892), 'gap': np.float64(6.303576147936096), 'res': np.float64(2.669989891003188e-15), 'occ': [0.19350396157611996], 'kappa': [[0.0001184414935662648, 1.4625585264665733e-08], [1.462558526466575e-08, 3.980664771763003e-06]], 'check': np.float64(1.3552527156068805e-20), 'solve': np.float64(1.1488900873507045e-15)}
{'R': 2, 'L': 1, 'sectors': [0], 'scale': 1, 'dim': 432, 'lam': np.float64(1.0693137385100102), 'gap': np.float64(3.333016590296371), 'res': np.float64(5.402681473299663e-16), 'occ': [0.19557287388630037], 'kappa': [[0.00014035361388803293, 7.70941720722218e-08], [7.709417207237304e-08, 1.965310262918894e-05]], 'check': np.float64(2.282621443952331e-19), 'solve': np.float64(1.519612223255658e-13)}
{'R': 3, 'L': 1, 'sectors': [0], 'scale': 1, 'dim': 2187, 'lam': np.float64(1.069701214040651), 'gap': np.float64(3.3758599716157476), 'res': np.float64(3.4039664037388357e-16), 'occ': [0.1955635115306687], 'kappa': [[0.0001394350233219161, 7.342570627053928e-08], [7.342570627070846e-08, 1.880007670118226e-05]], 'check': np.float64(2.991085094991748e-19), 'solve': np.float64(1.7228097302037593e-13)}
{'R': 1, 'L': 1, 'sectors': [1], 'scale': 1, 'dim': 27, 'lam': np.float64(1.088974858577383), 'gap': np.float64(6.303683314152063), 'res': np.float64(2.677724368075241e-15), 'occ': [0.21423126036295867], 'kappa': [[0.00011842955046336589, 2.4839651829620135e-09], [2.483965182962034e-09, 6.760655998509893e-07]], 'check': np.float64(2.710505431213761e-20), 'solve': np.float64(1.4123655212071104e-15)}
{'R': 2, 'L': 1, 'sectors': [1], 'scale': 1, 'dim': 432, 'lam': np.float64(1.067411532849222), 'gap': np.float64(3.340543219778083), 'res': np.float64(4.2963107953710376e-16), 'occ': [0.21653141899699704], 'kappa': [[0.0001382757450093609, 1.2856528185474635e-08], [1.2856528185764029e-08, 3.300893474816747e-06]], 'check': np.float64(3.104723167544283e-19), 'solve': np.float64(1.7477050739460927e-13)}
{'R': 1, 'L': 1, 'sectors': [0, 1], 'scale': 1, 'dim': 243, 'lam': np.float64(1.1002094977436858), 'gap': np.float64(5.38110577907519), 'res': np.float64(3.8946027442426675e-16), 'occ': [0.1935039615761194, 0.21423126036295806], 'kappa': [[0.00011844393652992103, 1.4625750858387084e-08, 2.4841372752795114e-09], [1.4625750859192307e-08, 3.983332889538283e-06, -2.664110284480395e-09], [2.4841372746264506e-09, -2.6641102844817463e-09, 6.787354756513792e-07]], 'check': np.float64(8.262194286812411e-19), 'solve': np.float64(6.555336339216442e-14)}
{'R': 1, 'L': 2, 'sectors': [0, 1], 'scale': 1, 'dim': 3125, 'lam': np.float64(1.1002094978750268), 'gap': np.float64(5.381105198427055), 'res': np.float64(3.517379010563681e-16), 'occ': [0.19350396157611938, 0.21423126036295811], 'kappa': [[0.00011844441803775078, 1.4627606197475207e-08, 2.4844522550485785e-09], [1.4627606198280519e-08, 3.9833341588704035e-06, -2.6641104874767585e-09], [2.4844522543954268e-09, -2.6641104874781113e-09, 6.787356436754242e-07]], 'check': np.float64(8.262955292975959e-19), 'solve': np.float64(6.556620362289025e-14)}
{'R': 2, 'L': 1, 'sectors': [0, 1], 'scale': 1, 'dim': 15552, 'lam': np.float64(1.0811280164789505), 'gap': np.float64(3.331630530529877), 'res': np.float64(4.749857143113385e-16), 'occ': [0.1955734568949036, 0.21653206496188643], 'kappa': [[0.00014073663179392016, 7.739492114373304e-08, 1.318597625973678e-08], [7.73949211848405e-08, 1.9719677410152595e-05, -1.580105029229973e-08], [1.3185976227112857e-08, -1.5801050292250325e-08, 3.3726199602965307e-06]], 'check': np.float64(4.0662531316991934e-17), 'solve': np.float64(9.112090278298303e-13)}
{'R': 2, 'L': 1, 'sectors': [0, 1], 'scale': 0, 'dim': 15552, 'lam': np.float64(1.0757009571507268), 'gap': np.float64(3.3419337826550275), 'res': np.float64(2.4194134834111653e-16), 'occ': [0.1951402596441398, 0.2164580536635544], 'kappa': [[0.00013790105797315143, 0.0, 0.0], [1.2867975154654064e-35, 0.0, 0.0], [1.495882870197503e-35, 0.0, 0.0]], 'check': np.float64(1.2227387481184584e-33), 'solve': np.float64(5.659308956552233e-13)}
```

## Exact refine.txt
```text
native m,c,g2,b 3.384414077444636 1.3357057070547476 [0.54169697 0.075     ] 0.1541742419234328
{'R': 2, 'L': 2, 'sectors': [0, 1], 'scale': 1, 'dim': 200000, 'lam': np.float64(1.0811280194232644), 'gap': np.float64(3.3316299718405276), 'res': np.float64(4.000549812756495e-16), 'occ': [0.19557345697357348, 0.2165320649665154], 'kappa': [[0.0001407469318354211, 7.744501066895417e-08, 1.3194131399906195e-08], [7.744501071007694e-08, 1.9720385576600752e-05, -1.5802701780868613e-08], [1.3194131367269207e-08, -1.5802701780819164e-08, 3.3726450846659722e-06]], 'check': np.float64(4.067787055427112e-17), 'solve': np.float64(9.114014339943764e-13)}
{'R': 3, 'L': 1, 'sectors': [0, 1], 'scale': 1, 'dim': 177147, 'lam': np.float64(1.0815038985329821), 'gap': np.float64(3.3737557248315264), 'res': np.float64(3.5937811392473425e-16), 'occ': [0.1955642221728457, 0.21653063199289624], 'kappa': [[0.00013980577973192479, 7.375899208707519e-08, 1.2566388626681455e-08], [7.375899212379175e-08, 1.8876066173701847e-05, -1.5109229514513683e-08], [1.2566388597465502e-08, -1.5109229514470934e-08, 3.228295451094806e-06]], 'check': np.float64(3.634806312103375e-17), 'solve': np.float64(8.449970474806941e-13)}
```

## Selected worker-output backfill

### energy_exchange — Cathedral_worker_energy_exchange_20261208T185223Z.zip, results.txt
Worker output, not manager execution.
```text
G [[[1.88089170e-03 1.12339812e+00]
  [1.12339812e+00 1.65363088e-02]]

 [[1.62398809e-01 7.54990791e-04]
  [7.54990791e-04 3.40158002e-06]]] mass ranges [1.41511781 1.54383021 4.24384598 4.00127839] [2.70929224 2.77868993 4.8303824  4.61872213]
elastic Grams {(0, 0): array([[4.18472411e-07, 5.89844788e-06],
       [5.89844788e-06, 2.93192094e-03]]), (0, 1): array([[1.40300083e-01, 1.88551565e-05],
       [1.88551565e-05, 6.60580450e-08]]), (1, 0): array([[1.40300083e-01, 1.88551565e-05],
       [1.88551565e-05, 6.60580450e-08]]), (1, 1): array([[4.27554170e-05, 6.57889795e-09],
       [6.57889795e-09, 1.29438435e-12]])}
elastic quadrature 0 0 0.01781291941368099 0.017812919047464317 0.017812919047464317 relative refinement 2.0559048777766104e-08
elastic quadrature 0 1 0.8407560599811962 0.8407560529240177 0.8407560529240184 relative refinement 8.393847993953733e-09
elastic quadrature 1 1 0.0002560012714599844 0.0002560012688392333 0.0002560012688392333 relative refinement 1.0237258070204978e-08
grid 1.0 elastic False bins 499 isolated 94 channel counts [24588  2112     0] coefficient sums [5.44236773e+00 1.15524407e-04 0.00000000e+00]
rank estimate, exact modular lower bound, n 404 404 405
equilibrium 0.3210325547881222 [1.44959221e-02 7.35236474e-03 9.41758831e-06 1.14043829e-05] p5 0.547709089152139 drift 2.2982982355940673e-24
linear eig endpoints -0.0209871663703178 [-2.01972781e-07 -4.89261759e-13 -4.35270349e-14 -2.65311594e-16
 -4.91100297e-19]
noise covariance residual 4.099520149932082e-15 hidden covariance -1.1609572820670548e-08
grid 1.0 elastic True bins 499 isolated 0 channel counts [24588  2112 16965] coefficient sums [5.44236773e+00 1.15524407e-04 1.12394314e-01]
rank estimate, exact modular lower bound, n 498 498 499
equilibrium 0.32103159934837766 [1.44957137e-02 7.35226805e-03 9.41714246e-06 1.14038444e-05] p5 0.5477091197906914 drift 1.4909591488134124e-24
linear eig endpoints -0.020987165470218838 [-1.09870241e-13 -1.09821637e-13 -1.09215599e-13 -2.72146554e-16
 -8.41567713e-19]
noise covariance residual 5.953400222191652e-15 hidden covariance -1.1607985868550528e-08
initial 0 start/end p5 0.5468430185799382 0.5477091197907243 energy err 1.73451530915969e-13 entropy gain 0.004550000124892567 max relative final difference 3.0172309095632954e-11 nfev 1688
initial 1 start/end p5 0.01154541998381826 0.5477091197906934 energy err 2.2225277174214852e-14 entropy gain 0.010688614223816645 max relative final difference 8.696376951888851e-13 nfev 1931
initial 2 start/end p5 0.9916760067123506 0.547709119790676 energy err 3.391731340229853e-14 entropy gain 0.0052578425508462145 max relative final difference 1.2189360631964519e-11 nfev 1427
grid 0.5 elastic True bins 946 isolated 0 channel counts [83296  8120 35943] coefficient sums [4.59638281e+00 5.60755743e-05 3.14840042e-02]
rank estimate, exact modular lower bound, n 945 945 946
equilibrium 0.3257606780451225 [1.49532040e-02 6.48209879e-03 1.36743535e-05 2.10993396e-05] p5 0.606761540929562 drift 2.4533360528605245e-24
linear eig endpoints -0.016321280836424805 [-2.39716580e-15 -2.39553898e-15 -1.81440062e-15 -6.20680561e-16
 -1.98386327e-19]
noise covariance residual 9.185872939845498e-15 hidden covariance -2.7694005643654667e-08
ALL PROGRAMMED ASSERTIONS PASSED
```

### gauge_pole — Cathedral_worker_gauge_pole_20261208T181642Z.zip, gauge_run/realspace.log
Worker output, not manager execution.
```text
direct action/gradient/gauge -100212.10543323333 5.091258208267391 5.091257747854957 -2.9103830456733704e-11 1.3575936350020028e-11
nonlinear FD 0.01 3860.697872878518 3860.775986792898
nonlinear FD 0.003 3860.7689558476623 3860.775986792898
nonlinear FD 0.001 3860.775235807523 3860.775986792898
unrestricted {'E': -100212.1054245301, 'norm_grad': 0.000670514493002668, 'iterations': 68, 'success': True, 'E_minus_uniform': 8.703224011696875e-06, 'max_gradient': 8.891713842729132e-05}
unrestricted {'E': -100212.10543319432, 'norm_grad': 0.0006327861353986744, 'iterations': 169, 'success': True, 'E_minus_uniform': 3.901368472725153e-08, 'max_gradient': 0.0001343001138280897}
native charge diagonal static inverse 2627.2137286741836
```

### gauge_pole — Cathedral_worker_gauge_pole_20261208T181642Z.zip, gauge_run/toron.log
Worker output, not manager execution.
```text
{"nt": 6, "n": 2, "E": -100133.2655141167, "sign": [-1, -1, -1, -1], "grad": 1.1456110738695644e-12, "energy_spread": 0.04426826201961376, "flat": -38749.059277284745, "full": {"min": 0.03313593323255404, "worst": [0, 0, 0, 0], "negative": 0, "extra_zero": 0, "ward": 1.9428153119137067e-16, "toron_eigenvalues": [0.03313593323255404, 46.254736319250405, 46.254736319250824, 53.88810279062549, 74.51247051294096, 91.91290680720199, 91.91290680720253, 109.9413345460834, 5976.456009741534, 5976.456009741537, 10905.871113258285], "static": []}, "toron": [0.03313593323255404, 46.254736319250405, 46.254736319250824, 53.88810279062549, 74.51247051294096, 91.91290680720199, 91.91290680720253, 109.9413345460834, 5976.456009741534, 5976.456009741537, 10905.871113258285], "static": []}
{"nt": 6, "n": 4, "E": -87562.59826353705, "sign": [-1, -1, -1, -1], "grad": 1.7209340453279366e-12, "energy_spread": 0.025803828873904422, "flat": -84876.12906217229, "full": {"min": 0.035927272460043014, "worst": [0, 0, 0, 0], "negative": 0, "extra_zero": 0, "ward": 1.9188001265725042e-16, "toron_eigenvalues": [0.035927272460043014, 98.74903944939892, 100.96625572754041, 100.96625572754046, 192.37194670979275, 194.011212113842, 194.01121211384222, 239.84688844312728, 1873.1468107994367, 1873.1468107994392, 2327.572149011796], "static": []}, "toron": [0.035927272460043014, 98.74903944939892, 100.96625572754041, 100.96625572754046, 192.37194670979275, 194.011212113842, 194.01121211384222, 239.84688844312728, 1873.1468107994367, 1873.1468107994392, 2327.572149011796], "static": []}
{"nt": 8, "n": 4, "E": -87562.58244796174, "sign": [-1, -1, -1, 1], "grad": 6.677289976206115e-13, "energy_spread": 0.008421048376476392, "flat": -84876.11333151728, "full": {"min": 0.015402344705726618, "worst": [0, 0, 0, 0], "negative": 0, "extra_zero": 0, "ward": 6.588268136534802e-16, "toron_eigenvalues": [0.015402344705726618, 98.76176736207765, 100.96259804365104, 100.96259804365114, 192.36146863394168, 194.01055274805222, 194.01055274805245, 239.83873070794255, 1873.2757431317361, 1873.2757431317382, 2327.5311286571023], "static": [{"mode": [1, 1, 0, 0], "alpha_inv_Gaussian": 6152.339458718743}, {"mode": [2, 2, 0, 0], "alpha_inv_Gaussian": 5108.095131657719}, {"mode": [3, 3, 0, 0], "alpha_inv_Gaussian": 6362.968529350012}]}, "toron": [0.015402344705726618, 98.76176736207765, 100.96259804365104, 100.96259804365114, 192.36146863394168, 194.01055274805222, 194.01055274805245, 239.83873070794255, 1873.2757431317361, 1873.2757431317382, 2327.5311286571023], "static": [{"k": 1.5707963267948966, "min": 128.88460976376103, "inv": 6152.339458718743}, {"k": 3.141592653589793, "min": 250.70331522415273, "inv": 5108.095131657719}]}
{"nt": 12, "n": 6, "E": -86895.29640950126, "sign": [-1, -1, -1, 1], "grad": 2.423616842413647e-12, "energy_spread": 1.1708587408065796e-05, "flat": -86683.03363942562, "toron": [5.081010686678594e-05, 63.21801649669916, 63.218016496700805, 64.75757320222377, 212.3732260962298, 212.46295052043104, 212.46295052043152, 257.76278755882214, 698.3107791038134, 698.3107791038219, 731.4618726996935], "static": [{"k": 1.0471975511965976, "min": 76.11028893873547, "inv": 7478.223803121117}, {"k": 2.0943951023931953, "min": 202.1704243996795, "inv": 6177.874391254603}]}
{"nt": 16, "n": 8, "E": -86840.44256356929, "sign": [-1, -1, -1, 1], "grad": 3.1871418163874002e-12, "energy_spread": 2.0721927285194397e-08, "flat": -86817.86095209117, "toron": [1.721511182181734e-07, 18.641122616913016, 18.641122616915546, 19.07389960782792, 215.0034272243284, 215.0038756433348, 215.00387564333556, 259.96280352221845, 482.54895415686525, 482.5489541568723, 484.69687402599135], "static": [{"k": 0.7853981633974483, "min": 47.23056009033055, "inv": 8001.940271634716}, {"k": 1.5707963267948966, "min": 143.57458314694145, "inv": 6853.414029143105}]}
{"nt": 24, "n": 12, "E": -86833.89301488941, "sign": [-1, -1, 1, -1], "grad": 2.1893049175015698e-12, "energy_spread": 2.9103830456733704e-11, "flat": -86833.43030270012, "toron": [3.326030060682201e-13, 0.965256150991736, 0.9652561509950314, 0.9805807481568322, 215.3357548900529, 215.3357548900548, 215.33592133305146, 260.2503622559484, 438.1299802905009, 438.1299802905057, 438.1517050657606], "static": [{"k": 0.5235987755982988, "min": 22.445835300379528, "inv": 8373.388582848787}, {"k": 1.0471975511965976, "min": 77.6957322923697, "inv": 7634.001187770261}]}
```
