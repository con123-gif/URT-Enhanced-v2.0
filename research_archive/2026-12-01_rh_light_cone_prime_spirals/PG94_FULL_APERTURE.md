# P-G94 — Full compact-source aperture and outgoing spectral weight

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-system optimum and executed radial-model comparison. P1/G1 OPEN. Internal manager handoff, not a fundamental discovery.

Preflight: root AGENTS.md, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd inspected (excerpts for large files). Existing Cathedral CI summary 3004cc4d: PASS at 16:19:48 UTC, unrelated to this certificate, no new CI claim. BOARD 4f694501 (M94) tail and PRIME_GEOMETRY c633efb8 tail read; manager requests mixed-mode open/free behavior. PG93 exact commit 9fda86e53cc7a0d11864868357c355d0625cb441 (blob 713ae605) establishes only four-profile span accessibility. PG92 ba0deec9 and PG91 c1ac4ef6 source definitions retrieved from live branch. Current conversation contains the earlier results but full historical transcripts not recovered. User's latest direction supersedes the old queue. No changes to old gates/workflows/peer files or schedules.

## Derivation: no assumed launch shapes

For conservative finite radial Hessian K, positive mass M, M-orthonormal eigenvectors V, eigenvalues lambda, velocity-only unit-energy-normalized launch v, PG93's nonnegative smooth spectral window fraction is v^T M V W V^T M v. Let J inject **every** finite element degree of freedom whose entire nodal hat support is within the prescribed physical interval. If G=J^T M J=LL^T, then any normalized compact source is v=J L^(-T) a, ||a||=1. Let Z=L^(-1) J^T M V W^(1/2). The maximum fraction is ||Z||_2^2, attained at its leading left singular vector a. This needs no arbitrary smooth test-function span, and no fitting. Nested aperture spaces imply monotonicity exactly. It is still a discrete source optimization, not a bound for all continuum sources unless a convergent and complete spectral calculation is separately established.

For a compact velocity v, real generalized force vector F=Mv, outgoing radial response U=(K-w^2 M - Z_g e_g e_g^T - Z_h e_h e_h^T)^(-1) F. Below scalar gap 1, vacuum Z_g=w R H_N^(1)'(wR)/H_N^(1)(wR) and Z_h=-R sqrt(1-w^2) K_1(R sqrt(1-w^2))/K_0(R sqrt(1-w^2)). Symmetric real interior matrices imply Im(F^T U)=Im(Z_g)|U_g(R)|^2, with positive Im(Z_g). For a stable selfadjoint infinite system in mass normalization, the spectral resolution of the resolvent gives the absolutely continuous velocity spectral measure density (2w/pi) Im(F^T U) in frequency w>0 (since d(lambda)=2w dw and Im 1/(lambda-w^2-i0)=pi delta(lambda-w^2)). This latter statement presumes the outgoing resolvent of the actual exterior, and omits point spectrum, including any embedded eigenmode not visible in outgoing flux. Here the finite matching model approximates the vacuum exterior; it is not an exact continuum completeness result. The two computations thus compare independently imposed boundary conditions, but share the same discrete interior and window; not independent laboratory data.

Physical prediction: for energy-normalized velocity launches, expanding source aperture should monotonically increase the *optimized* spectral energy fraction at fixed measurement window, not necessarily the fraction of any fixed launch. Measure velocity autocorrelation or calibrated impulse/radiation spectra and source mass inner product; use reciprocal readout. Compare optimized launch at fixed aperture with the earlier four-profile restriction, and separately with a larger aperture. Near-field preparation is distinguishable from an intrinsic radiation-free mode. Units: radius is r/ell, frequency is omega* c/ell; physical time is ell/c. The window is an investigator-specified measurement resolution .02 in normalized frequency, not a fitted physical law.

## Executed local certificate (not CI)

OPENBLAS_NUM_THREADS=1 python /tmp/pg94.py, exit 0. Reused PG92 background/grid/assemble, copied locally without its unused helper. Same three PG93 media, N1 baseline, N3 power eta=.12, N2 seeded random lambda=1.001147341040682 eta=.10724897535734439. Window centers frozen at previous fine PG93 values .1139110678,.1149151882,.1419854181; no recalibration with mesh/radius. Gaussian window exp[-(w-w0)^2/(2*.02^2)] on 0<=w<1. Four nested supports [.5,b] with b=2.7,4,8,16, requiring entire hat support within interval. Both channels included. Nine finite spectra: R100 dx.04, R120 dx.04, R120 dx.02 each medium. Computed 36 optima, nine outgoing sweeps for the four fine R120 optimal launch shapes in each medium, 6328 frequency samples total (N1 508+508+1016, N3 510+510+1020, N2 564+564+1128), four RHS each. All programmed assertions passed. Max normalized eigenpair residual 2.4497240111e-13; every returned eigenpair set met orthogonality assertion 1e-8; completeness not certified. Max finite-wall change 4.8047228662e-5, max coarse-to-fine change .014069983214, mostly due to support discretization and/or solution mesh. Max matching-radius change .0003538469083, quadrature change .00006571145663, max flux-identity discrepancy 3.3216511053e-11 under normalization max(1e-12,max flux). Max absolute fine wall minus fine outgoing weight .0000157505517. These comparisons are observations, not rigorous error bounds.

Fine R120 discrete maximum fractions, apertures 2.7,4,8,16:
- N1: .0112504365931, .0362587801948, .162914671906, .391659851804.
- N3: .0137138354781, .120441279931, .788439088169, .963414433469.
- N2: .0440159932591, .156526961626, .492577325346, .719640077072.

R48 outgoing dx.02, dw=.00025 integrated weight for SAME chosen source, not an independently optimized outgoing source:
- N1: approximately .01125057, .03625925, .16291777, .39167560.
- N3: .01371375, .12044056, .78843434, .96340848.
- N2: .04401607, .15652725, .49257828, .71964039.

The earlier N3 four-profile maximum .00791646 is genuinely source-span dependent: all compact hat profiles in the same largest interval reach .01371384, and enlarging the interval to 8 reaches .78844. That large window weight survives outgoing matching; it need not be a trapped mode and does not establish a lifetime. Across media the aperture dependence differs markedly. No prime-log modes or universal critical law found. No laboratory test, independent audit, open spectral completeness, certified continuum eigenvalue bound, time-domain release, or exact low-frequency/tail quadrature bound. The source optimization uses knowledge of the model spectrum, so is not spontaneous mode selection. Random medium control is one seeded sample, not a statistical ensemble. The radial sector is inherited; nonradial sectors remain untested.

## Replay

Locally copied the PG92 three functions verbatim (omitting unused helper only); replay below loads the archived definitions from repository root without executing their main. All remaining algorithm is the executed code; local version used np.trapz (deprecated but executed), retained below.

~~~python
import numpy as np
from pathlib import Path
from scipy.special import hankel1,h1vp,kve
from scipy.sparse.linalg import eigsh,splu
from scipy.linalg import cholesky,solve_triangular
d=Path('research_archive/2026-12-01_rh_light_cone_prime_spirals')
s=(d/'PG92_COMPACT_PULSE.md').read_text().split('~~~python',1)[1].split('~~~',1)[0]
g={'__name__':'archived'};exec(s,g)
background,grid,assemble=[g[k] for k in ('background','grid','assemble')]

def window(w,w0):return np.exp(-.5*((w-w0)/.02)**2)

def finite(sol,N,lam,eta,kind,w0,R,dx):
 x=grid(R,dx);r=np.exp(x);K,M=assemble(sol,N,lam,x,eta,kind);K=K[:-2,:-2].tocsc();M=M[:-2,:-2].tocsc()
 l,V=eigsh(K,k=int(R/np.pi)+24,M=M,sigma=0.,which='LM',tol=1e-10,v0=np.ones(K.shape[0]));assert max(abs(l))>1 and min(l)>-1e-5
 keep=(l>=0)&(l<1);l=l[keep];V=V[:,keep];w=np.sqrt(l)
 res=np.linalg.norm(K@V-(M@V)*l,axis=0)/np.maximum(1,np.linalg.norm(M@V,axis=0));orth=np.max(abs(V.T@(M@V)-np.eye(len(l))));assert max(res)<1e-6 and orth<1e-8
 nodes=np.repeat(np.arange(len(r)),2)[1:-2];B=M@V;out=[];vs=[]
 for upper in [2.7,4.,8.,16.]:
  ids=np.flatnonzero((nodes>0)&(r[np.maximum(0,nodes-1)]>=.5)&(r[nodes+1]<=upper));G=M[ids,:][:,ids].toarray();L=cholesky(G,lower=True)
  Z=solve_triangular(L,B[ids,:],lower=True)*np.sqrt(window(w,w0));u,s,_=np.linalg.svd(Z,full_matrices=False);v=np.zeros(K.shape[0]);v[ids]=solve_triangular(L.T,u[:,0],lower=False);weight=window(w,w0)@((V.T@(M@v))**2)
  assert abs(v@(M@v)-1)<1e-10 and abs(weight-s[0]**2)<1e-10 and weight<=1+1e-10
  out.append(weight);vs.append(v)
 assert np.min(np.diff(out))>=-1e-10
 print('finite',N,R,dx,'w0',w0,'weights',out,'res',max(res),flush=True)
 return np.array(out),vs

def outgoing(sol,N,lam,eta,kind,w0,dx,vs,R,h):
 x=grid(R,dx);K,M=assemble(sol,N,lam,x,eta,kind);S=np.zeros((K.shape[0],len(vs)))
 for i,v in enumerate(vs):S[:,i]=v[:K.shape[0]];assert abs(S[:,i]@(M@S[:,i])-1)<1e-10
 F=M@S;D=(K.astype(complex)).tocsc();ws=np.arange(h, min(.999,w0+.14)+h/2,h);Y=[];err=0
 for w in ws:
  z=w*R*h1vp(N,w*R)/hankel1(N,w*R);q=R*np.sqrt(1-w*w);za=-q*kve(1,q)/kve(0,q)
  A=(D-w*w*M).tolil();A[-2,-2]-=z;A[-1,-1]-=za;U=splu(A.tocsc()).solve(F.astype(complex));flux=z.imag*abs(U[-2,:])**2;im=np.imag(np.sum(F*U,axis=0));err=max(err,np.max(abs(im-flux))/max(1e-12,np.max(flux)));Y.append(2*w/np.pi*window(w,w0)*flux)
 out=np.trapz(np.vstack([np.zeros(len(vs)),Y]),np.r_[0.,ws],axis=0);assert err<1e-5 and np.max(out)<1.01
 print('open',N,R,dx,h,'points',len(ws),'weights',out,'flux err',err,flush=True);return out

def main():
 rng=np.random.default_rng(921205);cases=[(1,1.,0.,'gaussian',.1139110678),(3,1.,.12,'power',.1149151882),(2,float(rng.uniform(.8,1.2)),float(rng.uniform(.03,.2)),'gaussian',.1419854181)]
 for N,lam,eta,kind,w0 in cases:
  sol=background(N,lam);a=(sol,N,lam,eta,kind,w0)
  f1,_=finite(*a,100,.04);f2,_=finite(*a,120,.04);f3,vs=finite(*a,120,.02)
  o1=outgoing(*a,.02,vs,24,.0005);o2=outgoing(*a,.02,vs,48,.0005);o3=outgoing(*a,.02,vs,48,.00025)
  print('diff',N,'wall',max(abs(f1-f2)),'mesh',max(abs(f2-f3)),'aperture',max(abs(o1-o2)),'quad',max(abs(o2-o3)),'wall-open',f3-o3,flush=True)
if __name__=='__main__':main()
~~~

## Manager handoff / RESUME HERE

Audit the spectral-measure factor 2w/pi and point-spectrum limitation. Distinguish optimized initial source bandwidth from intrinsic trapping. Next: use the exact full nonradial quadratic energy Hessian about the stationary texture (distinct angular representations), or a matched autonomous release of the optimal compact source and broadband reference; verify whether late energy retention is predicted by the outgoing spectrum. No claim of a fundamental discovery or decisive broad falsification. No notification. Previous evidence/schedules preserved.
