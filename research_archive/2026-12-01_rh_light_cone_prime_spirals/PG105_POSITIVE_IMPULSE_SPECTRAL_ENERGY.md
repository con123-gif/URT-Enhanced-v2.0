# P-G105 — Positive spectral-energy decomposition explains dark-source escape

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite computations and exact spectral inequalities; P1/G1 OPEN. Manager handoff M105. Internal checkpoint only.

Preflight: root AGENTS a45bff80, state 91e1c96f, research log 4fccb595, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8, BOARD 33ac32df (M105 tail), prior PG104 exact commit 0a7b9bc6c14f205e631a57a76ac270201a2460fb and PG97 exact commit 528b4f0a1a4c7e5711825f8d203960e7be556122. CI summary c7365c0d run 47601002185 03:20:35 UTC predates this calculation; not its certification. Separate project AGENTS path returned 404. Full historical transcripts and exhaustive archive not recovered. No old research, board, gates, registry, workflow or schedule changes.

## Physical question and exact discriminator
PG104 showed that the spatial profile selected for low trace-normalized forced radiation over .2<=omega<=.9 has nearly no autonomous local storage at tau80. Here test whether it has very little actual initial energy in that band, with positive spectral weights rather than signed spatial energy. Use the exact fixed PG104 optimized coefficients without further training, original PG97 m=N=3 Hessian, lambda=.7, inner log radius -8; fixed exterior wall and no forcing. Dimensionless omega=physical angular frequency times ell/c and tau=ct/ell.

For M,K positive definite, L=M^(-1/2) K M^(-1/2), v0 initial velocity and u0=0, b=M^(1/2)v0 with ||b||=1. Let mu(B)=||1_B(sqrt(L))b||². Each orthogonal frequency projection conserves its own positive energy, E_B=mu(B)/2. In generalized eigenvectors W with W^T M W=I, mu(B)=sum_(omega_j in B)|(W^T M v0)_j|². This is not the Fourier spectrum of a local probe or net outward flux. It is the conserved modal fraction of initial energy on the finite conservative wall model.

A second diagnostic does not require recovering any eigenvectors: for any positive cutoff a and integer j>=1, pointwise 1_[0,a](omega) <= [2/(1+omega²/a²)]^j. Therefore
mu([0,a]) <= min(1, 2^j b^T (I+L/a²)^(-j) b).
Implement by repeatedly solving (M+K/a²) y_new=M y_old, starting y=v0, then contracting v0^T M y. This upper bound is exact for the assumed positive matrices; numerical evaluation is not interval-certified. It is also independent of the completeness of a numerical low-mode eigensolver. The positive energy bound explains why a driven band-specific darkness diagnostic need not have any bearing on the energy of a free impulse. A falsifiable physical test would prepare the fixed spatial velocity profile, turn off forcing, reconstruct normal-mode energies with calibrated displacement/velocity probes, compare the sub-.9 fraction and the >1.5 fraction against the equal kinetic energy controls. Changing exterior radius tests finite-box effects. No zeta, prime frequencies, or golden inputs.

## Executed numerical result
Local Python/NumPy/SciPy container, OPENBLAS_NUM_THREADS=1. Seven configurations; 1,304 computed eigenpairs (136+136+168+168+168+232+296), 49 normalized initial states, and six resolvent iterations for each configuration's seven RHS columns (294 RHS). All positivity, eigen residual, orthogonality, partial weight normalization, and bound consistency assertions passed. Block Cholesky pivots check finite stiffness positive; this is floating-point evidence, not interval or continuum certification. Computed lowest k eigenvalues with zero shift and eigsh, all returned frequencies positive and uppermost >1.5. No independent inertia count at the band edges; hence partial projected weight and inferred tail assume eigsh returned the requested lowest modes. Max normalized generalized eigen residual 5.40e-12; max M-orthogonality error 1.34e-15. Resolvent upper bound supplies a separate test without this completeness assumption.

Rows: (R, dx, pin; # modes <.2,<.9,<1,<1.5; optimized initial energy fraction .2-.9; >1.5 inferred; raw optimized min resolvent bound for <=.9; RMS angular frequency):
- 48,.025,none; 3,24,28,57; 6.22477804e-9; .9981784300; .00132138743; 2.28234966.
- 48,.0125,none; 3,26,28,58; 3.41914922e-10; .9975069437; .00132013348; 2.28245651.
- 64,.0125,none; 5,34,38,78; 3.42669626e-10; .9982132367; .00132013350; 2.28245651.
- 64,.0125,power; 5,34,38,78; 2.27678158e-7; .9982968225; .00129721044; 2.28625303.
- 64,.0125,random; 5,34,38,78; 2.47066875e-7; .9983011424; .00129653852; 2.28630589.
- 96,.0125,none; 9,52,58,118; 3.44754707e-10; .9980708117; .00132013306; 2.28245655.
- 128,.00625,none; 13,70,78,161; 2.28576067e-11; .9979336233; .00131984293; 2.28248321.

Finest grid all seven source columns (optimized, g-only, h-only, four Gaussian compact controls):
- fraction below .2: [2.41475883e-12,.103875763,.000104825,.003135955,.001186801,.005080705,.004580743]
- .2-.9: [2.28576067e-11,.569379577,.040461408,.174986328,.119471277,.538963265,.046840810]
- .9-1: [9.63060695e-10,.050094983,.004797442,.003916180,.025021027,.039570962,.020269475]
- 1-1.5: [.002066376,.173375847,.118503551,.081951526,.415487584,.188349224,.072034366]
- inferred >=1.5: [.997933623,.103273830,.836132775,.736010011,.438833311,.228035844,.856274607].
- raw minimum of six resolvent upper bounds for <=.9: [.001319843,1.379359394,.237832931,.351888339,.501347097,.986545166,.207600380]. Values above 1 are uninformative; cap at 1.
- RMS frequencies [2.282483214,.934319525,1.784750440,2.259979232,1.968349360,1.255182868,2.481627428].

Across all grids even the independent resolvent upper bound leaves at least 99.8678% of optimized energy above .9. Thus the PG104 free release did not primarily excite the band in which the PG103 forced preparation was dark. Projected fractions suggest >99.75% above 1.5 across all sampled cases, not a continuum-certified exact fraction. Fine .2-.9 fraction is tiny and mesh-sensitive; pinning changes it by orders of magnitude, so do not claim a precise zero. Generic control profiles were independently mass-orthonormalized in each grid, not the exact frozen Gaussian coefficients of PG104; optimized coefficients and deterministic single bumps are identical. The normal-mode count below 1.5 grows 58,78,118,161 for walls 48,64,96,128 (last also finer mesh), consistent with ordinary extended wave states rather than a fixed cavity-independent count; this is not a statistical test of logarithmic or prime spacing, not a continuum Weyl-law derivation. No claim that the escaping flux itself is all above 1.5: separate open-exterior spectral flux remains unmeasured. No new laboratory evidence, no nonlinear dynamics, no broad falsification or fundamental RH law. The material choices and test band inherited from PG104; pinning and random profiles are controls, not fitted physical constants. No notification.

## Replay
Use PG97 Python block from exact commit above through assemble (omit run/main). Change assemble return to x[1:-1],mat(K),mat(M); all other equations unchanged. Add below; same executed algorithm, compacted formatting. Last case was executed in a separate invocation. Combined replay not independently rerun.

~~~python
A=np.array([-.08656704249635863,.1370835349332997,-.3466794732310964,.10481146561446943,-.5657232607703436,1.1978110742921413,.06528162564862915,.5184172137149177,-.8349736396502756])
def basis(x):
 z=(x-np.log(3))/np.log(3);p=np.maximum(0,1-z*z)**4;P=np.zeros((len(x)*3,9))
 for k in range(3):
  for j in range(3):P[j::3,3*k+j]=p*z**k
 return P
def run(R,dx,pin):
 x,K,M=assemble(background(3,.7,-8,R),3,.7,3,R,dx,-8,pin);P=basis(x)
 C=np.linalg.inv(np.linalg.cholesky(P.T@(M@P))).T
 rng=np.random.default_rng(104);V=P@np.column_stack([A,np.eye(9)[:,0],np.eye(9)[:,2],C@rng.normal(size=(9,4))]);V/=np.sqrt(np.sum(V*(M@V),axis=0));F=M@V
 Kc=K.tocsr();D=Kc[:3,:3].toarray();np.linalg.cholesky(D)
 for j in range(3,K.shape[0],3):
  B=Kc[j:j+3,j-3:j].toarray();D=Kc[j:j+3,j:j+3].toarray()-B@np.linalg.solve(D,B.T);D=(D+D.T)/2;np.linalg.cholesky(D)
 k=int(2*R+40);ev,W=eigsh(K,k=k,M=M,sigma=0,which='LM',tol=1e-10,v0=np.ones(K.shape[0]));freq=np.sqrt(ev);assert np.min(ev)>0 and freq[-1]>1.5
 err=np.linalg.norm(K@W-(M@W)*ev,axis=0)/np.linalg.norm(M@W,axis=0);orth=np.max(abs(W.T@(M@W)-np.eye(k)));assert max(err)<1e-6 and orth<1e-7
 mass=(W.T@F)**2;assert np.max(mass.sum(axis=0))<1+1e-8
 bands=np.array([mass[(freq>=lo)&(freq<hi)].sum(axis=0) for lo,hi in [(0,.2),(.2,.9),(.9,1),(1,1.5)]]);tail=1-bands.sum(axis=0)
 fac=splu(M+K/.9**2);Y=V.copy();bounds=[]
 for j in range(1,7):
  Y=fac.solve(M@Y);bounds.append(2**j*np.sum(F*Y,axis=0))
 ub=np.min(bounds,axis=0);assert np.all(bands[:2].sum(axis=0)<=ub+1e-8)
 print('CASE',R,dx,pin,'k',k,'last',freq[-1],'res',max(err),'orth',orth,'counts',[sum(freq<t) for t in [.2,.9,1,1.5]],'bands',bands.tolist(),'tail',tail.tolist(),'upper',ub.tolist(),flush=True)
 print('RAYLEIGH',np.sqrt(np.sum(V*(K@V),axis=0)).tolist(),flush=True)
if __name__=='__main__':
 for R,dx,pin in [(48,.025,'none'),(48,.0125,'none'),(64,.0125,'none'),(64,.0125,'power'),(64,.0125,'random'),(96,.0125,'none'),(128,.00625,'none')]:run(R,dx,pin)
~~~

## RESUME HERE / manager handoff
Accept positive spectral weight and independent resolvent bound on actual PG104 preparation. This explains the narrow-band darkness versus free escape mismatch, not spontaneous selection. Next: compute full unnormalized retarded open-boundary response of the same fixed impulse over .05..6 and extend adaptively, separate scalar and two massless channel flux, compare integrated positive flux with unit initial energy and the finite-box spectral distribution. No new source optimization. Only after flux closure investigate independently generated spectral counting/spacing against conventional continuum and generic random/power controls. P1/G1 remain open.
