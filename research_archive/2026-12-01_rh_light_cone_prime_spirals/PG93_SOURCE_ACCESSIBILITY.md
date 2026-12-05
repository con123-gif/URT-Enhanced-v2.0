# P-G93 — Distinguish spectral concentration from source accessibility

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-system projector identity and executed local model. P1/G1 OPEN. Internal manager handoff; not a fundamental discovery.

Preflight: root AGENTS, research state 91e1c96f, log 4fccb595, protocol ca67d897 and continuity 61459cfd excerpts inspected; BOARD 68e3e899 (M93) tail assigns mixed-mode free ringdown; PRIME_GEOMETRY main tail inspected. PG92 exact commit b432479580ac3b561005b936826c94aebae069bc and PG91 exact commit 50f2936ba19b8b857edf86db7d07a2ac8c90db75 retrieved, including their executed scripts. Their respective compact velocity excitation and constrained standing release are distinct preparations. Current conversation supplied the same chronology; complete historical transcripts and other auxiliary reports not recovered. No edits to old physical gates, workflows, schedules or peer files. No CI acceptance asserted.

## Exact finite-system spectral observable

Reuse PG92 mass M and symmetric K on independently solved stationary radial background, with conservative remote fixed wall. For M positive definite, choose M-orthonormal generalized eigenvectors V_j, K V_j=lambda_j M V_j. An initial velocity v with u(0)=0 and v^T M v=1 has total initial energy 1/2. Each mode initially receives fraction |V_j^T M v|^2; subsequent modal energy is conserved in the undamped linear system. This statement also holds algebraically for negative eigenvalues with indefinite potential, though then an oscillatory frequency is not defined. For nonnegative eigenvalues the normalized velocity autocorrelation is a cosine series with these nonnegative weights. An initial displacement instead has an additional lambda_j weight, so PG91's displacement-release energy distribution is not identical to the current prepared-shape velocity measurement.

Let Q be any M-orthonormal set spanning independently specified compact launch shapes. For a nonnegative spectral window f(lambda) <= 1 on the nonnegative subgap eigenvalues, zero elsewhere, the accessible spectral-energy operator is
  C=Q^T M V diag(f) V^T M Q.
The full operator V diag(f) V^T M is independent of launch; its compression depends on the allowed launch subspace. For unit a the fraction in the smooth window for v=Qa is a^T C a. Hence 0<=C<=I, maximum attainable fraction equals its largest eigenvalue, and trace is basis invariant for the chosen subspace. A large weight from a specially prepared standing shape does not imply efficient excitation by a distinct compact-source subspace. This bound is exact only for the specified source span, not all compact functions or arbitrary source control. Cross response for velocities and reciprocal readout is symmetric, with spectral matrix C recovered by weighting the resolved frequency lines; no fitted exponential or pole interpretation needed. Physical frequencies are omega*c/ell. Window width .02 in normalized omega is an investigator-selected measurement resolution, not a physical law.

## Executed certificate

Local container OPENBLAS_NUM_THREADS=1 python /tmp/pg93.py exit 0. Three PG92 backgrounds (N1 native, N3 power perturbation eta=.12, N2 seeded random lambda=1.001147341040682 eta=.10724897535734439), five wall/mesh/coupling configurations each, 15 spectra. For each spectrum four independent compact velocity profiles (two widths and two components), plus PG91 constrained shape used as a velocity source, not displacement. The latter is extended by the subgap vacuum scalar K0 tail, as in PG91. Both remote-wall coordinates fixed. Shift-invert eigsh requested int(R/pi)+24 modes nearest zero, returned eigenvalues extending outside unit absolute magnitude, sampled lowest returned eigenvalue > -1e-5; retained 19–38 nonnegative modes below unit squared-frequency gap. This is numerical selection, not certified completeness or a global positivity proof. Max M-orthogonality discrepancy 2.89e-15, max normalized eigenpair residual 2.45e-13. All programmed assertions passed. No independent time-domain replay or continuum/open pole calculation this cycle.

Gaussian frequency window exp[-(omega-omega_constrained)^2/(2*.02^2)] on subgap spectrum:
Fine R120 results (native, normalized fraction):
 N1: center .1139110678, prepared .448603496, best compact .00847548439, compact individual [.000269600927,.000380599943,.00449793299,.00733722662].
 N3: center .1149151882, prepared .97885998, best compact .00791646123, compact individual [.00223465,.00376992,.00114649,.00265696].
 N2: center .1419854181, prepared .76508247, best compact .03211299248, compact individual [.00313787,.00453532,.01399691,.02417517].
Thus the slow-release N3 preparation exhibits ~98% smooth narrow-window spectral weight while no superposition of the four chosen compact profiles can exceed ~0.8% in that same window. This is a quantitative source-span limitation, not exclusion of a long-lived mode. Across tested backgrounds, window observables (five launch weights and maximum compact weight) changed by at most .000300783 under R100->120, and .000315889 under mesh refinement at R120. Window center itself was recalibrated from each constrained preparation, including mesh and coupling changes. Thus these are not fixed-window comparisons across different media. Effective weighted line count N3 changed from 1.03882 at R64 to 1.22178 at fine R120; finite-wall discrete line counts cannot certify an isolated open eigenmode. Native vs uncoupled changes include changed prepared shape and window center; no one-factor spectral-shift inference. Control scalar/tangent decoupling modifies Hessian alone, not independently derived stationary theory. Uncoupled fine prepared weights .424295144,.692926322,.517425960 (N1,N3,N2), max compact .00463704,.00123875,.00502835. No prime statistics measured. No arithmetic input or logarithmic mode selection established, no literature-novelty claim.

## Reproduction

The locally executed script copied background, grid and assemble from PG92, omitting its unused local mat helper, using the existing full assembly as mat. It copied PG91 prepare with identical selection/normalization but omitted calculation of unused traction. The following replay loads those unchanged source definitions from the exact archived notes (run from repo root); all remaining code is the executed experiment. No execution of unrelated scripts' main functions. The extraction wrapper is supplied for replay; the local execution used copied functions instead.

~~~python
import numpy as np
from pathlib import Path
from scipy.special import kve
from scipy.sparse.linalg import eigsh
d=Path('research_archive/2026-12-01_rh_light_cone_prime_spirals')
def load(name):
    s=(d/name).read_text().split('~~~python',1)[1].split('~~~',1)[0]
    g={'__name__':'archived'};exec(s,g);return g
p=load('PG92_COMPACT_PULSE.md')
background,grid,assemble=[p[k] for k in ('background','grid','assemble')]
prep=load('PG91_FREE_RELEASE.md')['prepare']
def prepare(K,M,R):
    u,l,_=prep(K,M,R);return u,l

def run(sol,N,lam,eta,kind,R,dx,coupling):
 x=grid(R,dx);r=np.exp(x);j=np.argmin(abs(r-24));assert abs(r[j]-24)<1e-9
 KL,ML=assemble(sol,N,lam,x[:j+1],eta,kind,coupling);u0,w2=prepare(KL,ML,24);K,M=assemble(sol,N,lam,x,eta,kind,coupling);K=K[:-2,:-2].tocsc();M=M[:-2,:-2].tocsc();u=np.zeros(K.shape[0]);n=len(u0);u[:n]=u0;q=np.sqrt(1-w2);u[n+1::2]=u0[-1]*np.exp(-q*(r[j+1:-1]-24))*kve(0,q*r[j+1:-1])/kve(0,q*24)
 l,V=eigsh(K,k=int(R/np.pi)+24,M=M,sigma=0.,which='LM',tol=1e-10,v0=np.ones(K.shape[0]));assert max(abs(l))>1.;assert min(l)>-1e-5
 keep=(l>=0)&(l<1);l=l[keep];V=V[:,keep];w=np.sqrt(l);ortho=np.max(abs(V.T@(M@V)-np.eye(len(l))));res=np.linalg.norm(K@V-(M@V)*l,axis=0)/np.maximum(1,np.linalg.norm(M@V,axis=0));assert ortho<1e-7 and max(res)<1e-5
 coords=np.repeat(r,2)[1:-2];S=[]
 for channel in [0,1]:
  for width in [.7,1.1]:
   z=(coords-1.6)/width;sel=(abs(z)<1)&(np.arange(len(u))%2==channel);b=np.zeros_like(u);b[sel]=np.exp(-1/(1-z[sel]**2));S.append(b/np.sqrt(b@(M@b)))
 S.append(u/np.sqrt(u@(M@u)));S=np.array(S).T
 G=S.T@(M@S);e,U=np.linalg.eigh(G[:4,:4]);Q=S[:,:4]@(U/np.sqrt(e));A=V.T@(M@S);B=V.T@(M@Q);assert np.max(abs(Q.T@(M@Q)-np.eye(4)))<1e-10
 win=np.exp(-.5*((w-np.sqrt(w2))/.02)**2);C=B.T@(win[:,None]*B);weights=win@(A*A);opt=np.linalg.eigvalsh(C)[-1];assert min(np.linalg.eigvalsh(C))>-1e-10 and opt<=1+1e-9 and max(weights)<=1+1e-9 and opt>=max(weights[:4])-1e-9
 sub=np.sum(A*A,axis=0);assert max(sub)<1+1e-8
 a=win*A[:,-1]**2;neff=a.sum()**2/(a@a)
 print('case',N,R,dx,coupling,'w0',np.sqrt(w2),'nmodes',len(w),'window',weights,'max compact',opt,'subgap',sub,'neff',neff,'errs',ortho,max(res),flush=True)
 return np.r_[np.sqrt(w2),weights,opt,sub,neff,ortho,max(res)]
def main():
 rng=np.random.default_rng(921205);cases=[(1,1.,0.,'gaussian'),(3,1.,.12,'power'),(2,float(rng.uniform(.8,1.2)),float(rng.uniform(.03,.2)),'gaussian')];rows=[]
 for N,lam,eta,kind in cases:
  sol=background(N,lam);results=[]
  for R,dx,c in [(64,.04,1),(100,.04,1),(120,.04,1),(120,.02,1),(120,.02,0)]:results.append(run(sol,N,lam,eta,kind,R,dx,c))
  a,b,c,d,e=results;rows.append([max(abs(b[1:7]-c[1:7])),max(abs(c[1:7]-d[1:7])),max(abs(d[1:7]-e[1:7]))]);print('radius,mesh,uncoupled window changes',rows[-1],flush=True)
 print('summary 15 spectra',np.max(rows,axis=0),flush=True)
if __name__=='__main__':main()
~~~

## Manager handoff / RESUME HERE

Audit source-span compression and distinction between velocity and displacement spectral weights. A multi-source impulse measurement with conjugate readouts can estimate the accessible window operator: excite basis shapes individually and their normalized sums, extract spectral weights, diagonalize. Compare independently calibrated material profiles, larger compact-source spans, and repeated wall or genuinely outgoing measurements; vary resolution without choosing it to match arithmetic. A small four-dimensional accessible weight is not a bound on all local excitation, and a large prepared weight is not an open-boundary pole. Next concrete test: increase source support/space dimension at fixed physical resolution and independently calibrated outgoing response, or derive full nonradial Hessian for genuinely distinct symmetry representations. No universal arithmetic spectrum, fundamental discovery or decisive broad falsification; no notification. All old records and schedules preserved.
