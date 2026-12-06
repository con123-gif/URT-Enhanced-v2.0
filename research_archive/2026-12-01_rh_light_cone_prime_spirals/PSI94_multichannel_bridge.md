# PSI94 — many-channel interference produces a Brownian-bridge covariance spectrum
2026-12-06. Manager handoff; model-specific THEOREM / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. Continuation of PSI93 commit 8b452a58f835e7c27652af6ba3f346ce25cf391b (retrieved patch). AGENTS.md, board including M105 handoff, SPIRAL_INTERACTIONS and opening excerpts of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL read. Full historical transcripts and CI not recovered. Separate RH project only; no changes to Cathedral gates, registry, schedules, workflow or manager board.

## Physical system and exact response
Let s>=2 denote number of equal segments (not the zeta variable), h>=2 integer segment spacing, m=sh, root n=m-1, A tridiagonal with offdiagonal 1/2 and zero diagonal. Attach independent identical semi-infinite leads at positions ih, i=1,...,s-1. Use PSI93 positive stiffness block 3I+eps(A+eta V), V diagonal real, lead stiffness diagonal 3 and offdiagonal -1, coupling -sqrt(eps delta). Require eps(||A+eta V||+delta)<2; this also bounds the Schur complement at exterior band edges, excludes edge/exterior bound states. Full Hamiltonian conserved, unit time sqrt(mass/k0). Continued projected root inverse at z=3+eps y is yI-A-eta V-delta g(y)P, P projection on attached sites, g(y)=(eps*y-i sqrt(4-eps^2*y^2))/2 locally. Take theta=pi*j0/h, 1<=j0<h, a=cos(theta), D_j=sqrt(2/m) sin(theta*j), normalized dark root eigenvector. At eta=0 simple kernel follows from imaginary part forcing Pq=0 then the simple eigenvalue of A; D^T inverse derivative D=1. Local analytic pole and vector with phase fixed by D^T q positive on real eta, leading derivative.

Let U_i be sqrt(s) D restricted to segment i (excluding nodal sites), so D=U c with c=(1,...,1)/sqrt(s). B=U^T A[:,nodes]. Each column has opposite entries +/-b, b=sin(theta)/sqrt(2h), sign depends on orientation of the standing wave. With column signs chosen consistently, B=b times path incidence. Let d_i=U_i^T V U_i be signed segment detuning. Projection of first derivative onto U gives
B x=(mean(d) 1-d)/sqrt(s), x=q'_nodes.
B has full column rank, hence x=-B^+ d/sqrt(s). In the incidence sign convention, x_i=-(sum_{j<=i}(d_j-mean(d)))/(b sqrt(s)). Actual physical x differs by known node signs. The exact imaginary identity for normalized pole q is -Im y=delta*(-Im g(y))*||Pq||^2; leading coefficient delta*(-Im g(a))*||x||^2. Thus equal first-order detunings yield quartic or smaller leakage, independently of number of leads. Each lead's leading rate is proportional to |x_i|^2. Their joint pattern is cumulative signed detuning, NOT independent radiation simply because leads are independent. Phase-referenced local amplitudes test this prediction. Carrier physical energy pole rate factor sqrt(k0/mass)*eps/sqrt(3+eps*a). No claim of exact unrestricted long-time survival or escape fractions.

## Exact Gaussian covariance and noncommuting limits
For independent standard Gaussian onsite shifts, d_i are iid N(0,v0) with v0=sum_{j=1}^{h-1}(2/h sin^2(theta*j))^2. Independence is because segments have disjoint support; lead-node shifts do not enter first-order response. Gaussian stability is pointwise in small eta, not uniform. Signed x covariance Q_ij=v0/(b^2 s)*(min(i,j)-ij/s), inverse discrete Dirichlet Laplacian times v0/(b^2 s). Diagonalizing by sine vectors gives eigenvalues v0/[4 b^2 s sin^2(pi k/(2s))], k=1,...,s-1. It has full rank, with precisely s-1 independent Gaussian leakage directions. At fixed s, normalized squared response Z=b^2||x||^2/(v0*s) is weighted sum of independent chi-square(1) variables, weights lambda_k=1/[4s^2 sin^2(pi k/(2s))]. Its Laplace transform L_s(u)=product (1+2u lambda_k)^(-1/2). At fixed finite s and u→infty, L_s(u)~C_s u^(-(s-1)/2). This generalizes PSI93 and shows that the half exponent is channel-rank dependent, not universal.

For fixed u>=0 and s→infty after the small-eta limit, lambda_k→1/(pi k)^2. Since sin(pi k/(2s))>=k/s for 1<=k<s, lambda_k<=1/(4k^2); dominated sum of log(1+2u lambda_k) proves convergence. Euler's sinh product gives L_infty(u)=sqrt(sqrt(2u)/sinh(sqrt(2u))), value 1 at u=0. At large u this is asymptotic to sqrt(2)*(2u)^(1/4)*exp(-sqrt(2u)/2). Thus an emergent inverse-square covariance spectrum (not the physical vibration frequencies) and a stretched exponential rather than a fixed power law in the ordered many-channel limit. A standard Brownian bridge law, derived here from a specific physical interference susceptibility, not a claim of mathematical priority. No prime, phi or zeta frequencies input. Do not interchange eta, s and u limits: pole isolation can deteriorate as s grows, Gaussian distribution is unbounded, continuum branch-cut tails are omitted. No autonomous growth or prime spectrum, no RH proof or broad falsification.

## Executable laboratory discriminant
Use equal-mass grounded chain with identical independent calibrated leads; compare s=2,3,5,8,12 at fixed h and theta (the executed examples also vary h/theta as controls). Independently measure isolated segment frequency shifts; excite the dark standing mode, apply small diagonal spring perturbations and measure coherent node displacements and radiative resonance widths. Prediction: after orientation correction signed cross-covariance is triangular bridge, not diagonal; covariance inverse tridiagonal; the measured pole-width ensemble has product Laplace law with channel-rank exponent. For correlated shifts use common-mode control (zero leading leakage), equal-amplitude golden binary and shuffled controls, quadratic ramp, iid Gaussian. Calibrate lead admittance and physical units, compare integrated outgoing and stored energies; distinguish fitted resonance window from full time-domain late tails. The golden profile is not privileged; response determined entirely by segment detunings. Numerical pole calculations below are not a laboratory experiment or direct time propagation.

## Executed certificate
Local container Python NumPy/SciPy seed 9401: 75 continued pole calculations, five geometries with 1,2,4,7,11 leads, five perturbation profiles, three eta. Maximum L2 errors of q_nodes/eta vs prediction at eta .001,.0001,.00001: .009785411553664655,.000979042818003492,.00009790960209196403. Max absolute exact imaginary identity residual 2.679957767940818e-16. 500,000 Gaussian detuning samples; max relative Frobenius covariance error .007272204207254441; max absolute empirical Laplace error .0013870501283470005. At u=10 analytic finite-s L_s values for s=10,100,1000,10000: .32953691700161974,.31975993787385537,.3196614028487067,.319660417420351; limit .31966040746652125. All final assertions passed. Initial covariance assertion failed because physical standing-wave node signs were omitted from the comparison, corrected by explicit column sign conjugation without changing tolerance. No independent audit, interval certification, full-time propagation or experimental validation. Fixed geometry and disorder chosen by investigator.

Replay (executed):
~~~python
import numpy as np
from scipy.linalg import eig
rng=np.random.default_rng(9401)
phi=(1+np.sqrt(5))/2
maxerr={}; identity=0; count=0; maxcov=0; maxlap=0; ns=0; vals=[]
for s,h,j0 in [(2,4,1),(3,4,1),(5,4,2),(8,5,2),(12,3,1)]:
 m=s*h; n=m-1; nodes=np.arange(h,m,h)-1; theta=np.pi*j0/h; a=np.cos(theta); b=np.sin(theta)/np.sqrt(2*h); eps=.3; delta=.2
 A=np.diag(np.full(n-1,.5),1)+np.diag(np.full(n-1,.5),-1); D=np.sqrt(2/m)*np.sin(theta*np.arange(1,m)); P=np.diag(np.isin(np.arange(n),nodes)); w=2/h*np.sin(theta*np.arange(1,h))**2; v0=w@w
 U=np.zeros((n,s))
 for k in range(s): U[k*h:k*h+h-1,k]=np.sqrt(s)*D[k*h:k*h+h-1]
 B=U.T@A[:,nodes]; C=-np.linalg.pinv(B)/np.sqrt(s); Q=C@C.T*v0
 l=np.arange(1,s); expected=v0/(b*b*s)*(np.minimum.outer(l,l)-np.outer(l,l)/s)
 sgn=np.sign(B[np.arange(s-1),np.arange(s-1)]); assert np.max(abs(Q*np.outer(sgn,sgn)-expected))<1e-11
 lam=v0/(b*b*s)/(4*np.sin(np.pi*l/(2*s))**2)
 assert np.max(abs(np.linalg.eigvalsh(Q)[::-1]-lam))<1e-10
 v=rng.normal(size=n); idx=np.arange(1,m); gold=np.floor((idx+1)/phi)-np.floor(idx/phi)
 for x in [v,gold,rng.permutation(gold), (idx/m)**2,np.ones(n)]:
  d=(U*U).T@x; pred=C@d
  for eta in [1e-3,1e-4,1e-5]:
   y=complex(a)
   for _ in range(100):
    g=(eps*y-1j*np.sqrt(4-(eps*y)**2))/2
    H=A+eta*np.diag(x)+delta*g*P
    ev,V=eig(H); k=np.argmax(abs(D@V)); yn=ev[k]; q=V[:,k]
    if abs(yn-y)<2e-14: break
    y=yn
   else: raise AssertionError('iteration')
   assert np.linalg.norm(H@q-yn*q)<1e-11
   q=q*np.exp(-1j*np.angle(D@q)); g=(eps*yn-1j*np.sqrt(4-(eps*yn)**2))/2
   e=np.linalg.norm(q[nodes]/eta-pred);maxerr[eta]=max(maxerr.get(eta,0),e)
   identity=max(identity,abs(-yn.imag-delta*(-g.imag)*np.sum(abs(q[nodes])**2)));count+=1
   if np.all(x==1):assert np.linalg.norm(q[nodes])<1e-10
 X=rng.normal(size=(100000,s))*np.sqrt(v0); Y=X@C.T; Z=np.sum(Y*Y,axis=1)*b*b/(v0*s)
 maxcov=max(maxcov,np.linalg.norm(Y.T@Y/len(Y)-Q)/np.linalg.norm(Q)); ns+=len(X)
 for u in [1,10,100]:
  p=np.prod((1+2*u*lam*b*b/(v0*s))**(-.5)); mc=np.mean(np.exp(-u*Z)); maxlap=max(maxlap,abs(mc-p));vals.append((s,u,p,mc))
assert maxerr[1e-5]<maxerr[1e-4]<maxerr[1e-3] and maxerr[1e-5]<.01 and identity<1e-11 and maxcov<.025 and maxlap<.005
for s in [10,100,1000,10000]:
 l=np.arange(1,s); u=10.; p=np.exp(-.5*np.log1p(2*u/(4*s*s*np.sin(np.pi*l/(2*s))**2)).sum());print('limit',s,p,np.sqrt(np.sqrt(2*u)/np.sinh(np.sqrt(2*u))))
print('pole',count,'errors',maxerr,'identity',identity,'samples',ns,'cov err',maxcov,'Laplace err',maxlap,'values',vals)
~~~

RESUME HERE: Manager M105 handoff addressed as joint leading radiation-rate law, not full integrated escape. Next test independently calibrated correlated perturbations (e.g. local elastic equilibrium with conserved gradient noise) versus iid controls: determine if the bridge covariance spectrum persists or cancels, and whether any logarithmic or prime-specific spectral signature survives. No routine notification warranted. Prior research unchanged.
