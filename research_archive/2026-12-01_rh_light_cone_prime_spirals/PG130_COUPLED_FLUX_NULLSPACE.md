# P-G130 — Coupled exterior flux-nullspace and threshold mismatch

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional matching theorem and local finite-cutoff certificate. P1/G1 OPEN. Manager handoff only.

Preflight: live AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd leading sections; BOARD 17477847 (M130, mixed-mode open traction); existing CI 47745617056 PASS at 145c3d3, not this work. Exact PG129 42749c9c43d276ce79c240f97f6e82195d28f482, PG128 e34f6dae3452f9e34d02c383ce22d5992386f3ff, PG126 d671295285df8b6fef0548ee690c17c4624b1086 recovered. Full old transcripts and exhaustive archive not recovered. No protected changes.

## Conditional actual-exterior theorem

Use PG126 original real angular quadratic and kinetic forms, dimensionless omega=1, m=2,N=3. Let q be trace at interface R and D the outgoing exterior Dirichlet-to-traction map, traction oriented toward increasing radius. Assume the outgoing threshold problem is uniquely solvable for every q, the two outgoing massless Hankel coefficients Fq exist, the scalar threshold channel has zero asymptotic flux, and all residual tail contributions to flux vanish. The Green identities give D^T=D and (D-D†)/(2i)=G=(2/pi)F†F. Since D is symmetric, G is real symmetric PSD. If F has rank two, ker G is a real line spanned by a unit vector v. This is the actual nonradiating trace, generally not the bare scalar direction. Rank two follows if two independent unit outgoing massless solutions and one independent zero-flux scalar solution constitute a basis and their trace matrix at R is invertible; PG128 envelope alone does not establish all these assumptions at infinity.

Let Z be real symmetric interior traction, assuming no interior Dirichlet pole. Set A=Z-D=B-iG with B real symmetric. If Aq=0, imaginary quadratic identity gives Fq=0, hence q is a multiple of v. Conversely Bv=0 gives a homogeneous matched threshold solution. Thus the exact nontrapping criterion is ||Bv||>0, conditional on the above hypotheses. It does not follow just from positive flux on the complementary channels. This extends PG129 beyond a vacuum exterior and requires measurement of the *rotated* dark line. In an orthonormal real basis starting with v, write B=[[d,b^T],[b,C]], G=diag(0,G2); C-iG2 invertible and Im(d-b^T(C-iG2)^(-1)b)<0 if b!=0. Trap iff d=b=0. If g is the smaller positive eigenvalue of G, then for unit q with ||Aq||=epsilon, write q=alpha v+w, w perpendicular v: ||w||² <= epsilon/g, and ||Bv|| sqrt(max(0,1-epsilon/g)) <= epsilon+||A|| sqrt(epsilon/g). This is a quantitative necessary condition on a near-trap, useful if errors in maps and flux rank are independently bounded. Not a certified infinite-domain error estimate.

For a calibrated finite annulus, measure complex boundary traction for three independent harmonic displacement drives at the massive gap c/ell; the real zero-flux displacement is the eigenvector of the measured dissipative Hermitian part. Measure interior traction for that same displacement. A nonzero difference excludes the homogeneous trapped mode at that frequency in the ideal model. The gap, radius, coupling, inner wall and background are externally specified; no autonomous arithmetic frequency generated. Physical force units require restoring the overall action scale.

## Executed finite-cutoff native experiment

One stationary BVP, 5548 nodes, lambda=.7, outer background wall 128. Same PG126 power and seeded random pin controls and vacuum. Unlike PG129, retain actual coupled coefficients on [R,L] before appending vacuum at L. FE discrete exterior includes the correct canonical outgoing traction at L; condensed D is minus the exterior Schur complement. F computed independently from transmission at L and Hankel coefficients. Interior fixed wall exp(-7). R=12,24, L=48,96, dx=.006,.003,.0015; physical step <=8dx outside r8. 48 combinations, 96 three-column solves = 288 RHS, all assertions passed in local container Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Max of exterior reciprocity, interior reciprocity, entrywise flux identity and relative exterior solve residual 4.75122163834385e-11; maximum norm Fv 3.173293949286758e-14.

Finest grid L=96 native:
R12 v=(.00377934,-.00376314,.99998578), positive flux eigenvalues 10.9243404,11.9527171; parallel mismatch 4.29255683247, orthogonal .13680706848, total 4.29473635209, min singular value 4.29275488736.
R24 v=(.000141201933,-.000140648694,.99999998), positive flux eigenvalues 23.4800612,23.9843427; parallel mismatch 4.01942200709, orthogonal .05747985784, total 4.01983298224, min singular value 4.01935034095.
L48 native total mismatch 4.29473362704 and 4.01982906509 at R12,24 respectively. At L96 power totals 4.30039997540,4.02175936272; random 4.29971960422,4.02204406201. Vacuum total tends to 4=2m and v=e3. All sampled mismatch and min singular values exceeded 1 (asserted), no threshold trap at these cutoffs. Controls show generic mechanism, not arithmetic specificity. Finite domain, stationary numerical background, inner fixed wall, truncation of material at L, finite precision and investigator-selected grid, profiles and couplings. No independent replay, new CI or lab. No uniform infinite-domain certificate, continuum stability or fundamental RH law.

## Reproduction

Use exact PG126 replay at commit d671295285df8b6fef0548ee690c17c4624b1086, core(), form(), constants and imports, plus from scipy.sparse.linalg import splu. In assemble replace signature by assemble(sol,x,kind), remove all mesh-generation lines (start at n=len(x)), change mat return to full matrix (remove [3:,3:]), return mat(K-M). This reproduces the assembly used locally; the following compact reconstruction of the wrapper is not separately executed.

~~~python
def test(sol,R,L,dx,kind):
 x=np.unique(np.r_[np.linspace(-7,np.log(8),int(np.ceil((7+np.log(8))/dx))+1),np.log(np.linspace(8,R,int(np.ceil((R-8)/(8*dx)))+1))])
 A=assemble(sol,x,kind)[3:,3:]
 B=A[:-3,-3:].toarray();U=splu(A[:-3,:-3]).solve(-B)
 Z=A[-3:,-3:].toarray()+B.T@U
 x=np.log(np.linspace(R,L,int(np.ceil((L-R)/(8*dx)))+1))
 C=assemble(sol,x,kind).astype(complex)
 H=hankel1([N+m,N-m],L);Hp=L*h1vp([N+m,N-m],L)
 D0=O@np.diag(np.r_[Hp/H,-m])@O.T+np.diag([0,N,0])
 idx=np.arange(C.shape[0]-3,C.shape[0])
 C-=coo_matrix((D0.ravel(),(np.repeat(idx,3),np.tile(idx,3))),shape=C.shape).tocsc()
 B=C[3:,:3].toarray();Y=splu(C[3:,3:]).solve(-B)
 D=-(C[:3,:3].toarray()+B.T@Y)
 F=(O.T@Y[-3:])[:2]/H[:,None];G=(2/np.pi)*F.conj().T@F
 err=max(np.max(abs(D-D.T)),np.max(abs(Z-Z.T)),np.max(abs(D.imag-G)),np.linalg.norm(C[3:,3:]@Y+B)/np.linalg.norm(B))
 assert err<1e-7
 ev,V=np.linalg.eigh(D.imag);v=V[:,0];v*=np.sign(v[2])
 assert abs(ev[0])<1e-7 and ev[1]>1e-3
 leak=np.linalg.norm(F@v);A=Z-D;mis=np.linalg.norm(A@v)
 par=float(v@A.real@v);orth=np.linalg.norm(A.real@v-par*v)
 sing=np.linalg.svd(A,compute_uv=False)[-1]
 assert leak<1e-7 and mis>1 and sing>1
 if kind=='vacuum':assert abs(par-2*m)<1e-4 and np.linalg.norm(v[:2])<1e-7
 print(kind,R,L,dx,v,ev,leak,par,orth,mis,sing,err)
 return np.r_[v,par,orth,mis,sing,err,leak]
sol=core();print('nodes',len(sol.x));results={}
for kind in ['native','power','random','vacuum']:
 for R in [12.,24.]:
  for L in [48.,96.]:
   for dx in [.006,.003,.0015]:results[kind,R,L,dx]=test(sol,R,L,dx,kind)
print('count',len(results),'maxerr',max(x[-2] for x in results.values()),'maxleak',max(x[-1] for x in results.values()))
~~~

RESUME HERE: manager audit rank and flux hypotheses, especially existence of three asymptotic basis solutions rather than assuming PG128 proves them. Next derive the actual decaying scalar solution and its coupled outgoing massless tail by a backward Volterra estimate; use it to bound the dark-line trace error and test the native nonzero traction mismatch rather than repeat radius sweeps. No notification-worthy fundamental discovery. Prior evidence and schedules unchanged.
