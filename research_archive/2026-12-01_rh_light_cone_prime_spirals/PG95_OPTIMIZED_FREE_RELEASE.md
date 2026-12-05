# P-G95 — Autonomous release of spectrally optimized compact velocity sources

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the discrete identities and finite radial-model release comparison. P1/G1 OPEN. No fundamental discovery or decisive broad falsification; no notification.

Preflight: root AGENTS.md, CONTINUITY_PROTOCOL, BOARD (M95 latest accessible tail), PRIME_GEOMETRY (historical tail), PG94_FULL_APERTURE.md at commit 9fcd4b254de61208a2de8890b93a09a84803bc4d, PG92_COMPACT_PULSE.md source read. RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897 top excerpts read; no exhaustive older native archive or CI retrieval this run. Earlier user instructions and reported prior runs present in conversation; full dated raw transcripts not recovered. No old physical gates, workflows, or schedules changed. Manager's mixed-mode/free ringdown instruction followed on existing radial sector; distinct nonradial sector not yet derived.

## Exact discriminator

Let K,M be the real symmetric finite Hessian and positive mass matrix, assume nonnegative generalized spectrum for the particular stable system (not proved for arbitrary backgrounds), and use M-normalized eigenvectors V_j and frequencies w_j. Start u(0)=0, v(0)=v0 with v0^T M v0=1. Autonomous linear evolution gives v(t)=sum_j V_j c_j cos(w_j t), c_j=V_j^T M v0. The source autocorrelation C(t)=v0^T M v(t)=sum_j c_j^2 cos(w_j t). For any resolved subset J, |C(t)-sum_(j in J)c_j^2 cos(w_j t)|<=1-sum_(j in J)c_j^2. In implicit midpoint replace w_j by 2 atan(dt*w_j/2)/dt exactly: Cayley transform of each oscillator. Unresolved unstable modes would invalidate the bound, so assume K>=0; numerical minimum of extracted low eigenvalues is a diagnostic, not certified positivity. This positive spectral measure predicts autocorrelation, not local energy. In particular local energy contains off-diagonal V_i^T M_L V_j and V_i^T K_L V_j with sine/cosine factors and cannot be determined from squared global spectral weights alone. For compact v0 entirely in local domain, C(t)=v0_L^T M_L v_L(t) and C(t)^2<=v_L^T M_L v_L exactly by Cauchy-Schwarz, irrespective of the local potential's sign; this is a lower bound on local kinetic fraction only, not a decay law or proof of a trapped mode.

Energy check: E_L=(v_L^T M_L v_L+u_L^T K_L u_L)/2 from independently assembled elements inside R_L=24; f_L=M_L a_L+K_L u_L is the interface reaction (including consistent-mass terms). For midpoint the exact discrete identity is E_L(n+1)-E_L(n)=dt v_mid,L^T f_L, with outgoing flux integral the negative of this expression. Global midpoint energy exactly constant for symmetric K,M (even without positivity). A finite-wall calculation approximates open release only before returns; discrete consistent mass has no strict finite propagation theorem here, so compare enlarged wall positions. Units as PG92/94: normalized radius r/ell, time t*c/ell. Measurement interval, aperture and readout chosen by investigator; no prime inputs.

## Executed local certificate

Final run OPENBLAS_NUM_THREADS=1 python /tmp/pg95_final.py, exit 0. Three PG94 backgrounds, same fixed window centers and width .02, full compact support [.5,16], R=120 spectral preparation. Three velocity-only launches: spectral optimum, a fixed smooth tangent bump times cos(1.3r), and the optimum multiplied by a smooth seeded spatial modulation (four fixed wavenumbers .6,1.3,2.1,3.4 and random phases), renormalized. The last control is not an independent material ensemble and uses the optimum's envelope. All use same allowed aperture, not identical RMS radius. Six spectral calculations, 12 block midpoint integrations (36 trajectories), two resolutions dx/dt=.04/.08 and .02/.04, walls R100/120, up to t=80. All programmed final assertions passed. At t=80 fine-grid local energy fractions, ordered optimum/broadband/modulated:
- N1: .0034522620774, .0000146087713, .0001762169473. Spectral window weights .391659852, .000210369375, .00171739512.
- N3 power-profile: .9093423499830, .0072438779779, .0686557618100. Window weights .96341443, .00184102, .07168222.
- N2 seeded material: .2190422923246, .0006376394769, .0071277333957. Window weights .719640077, .000159740644, .0219530058.

Maximum sampled absolute mesh/timestep difference in local fraction .0223419048 and autocorrelation .0257570146 (reoptimized discrete sources, not fixed continuum initial condition). Both wall positions gave identical sampled results to printed precision in this interval. Max global energy ledger 3.39839268e-13, local 3.30624417e-13; normalized by initial energy, exact discrete ledger not independent continuum verification. No sampled violation of resolved-autocorrelation remainder bound (max positive excess 0); optimum unresolved masses .01436232, .00167433, .00626384 respectively at fine resolution. Broad control unresolved mass ~.84-.93 so its bound is weak. The earlier attempt with independent nodal signs had strong resolution sensitivity (local discrepancy up to .2261); replaced with a fixed smooth spatial modulation because gridwise white noise changes the physical preparation with resolution. Both experiments executed, but only final smooth-control comparison used for conclusion. Attempted extended t=240, R260/300 continuation with vacuum beyond background R128; only coarse N1 completed before tool timeout, no refined long-time result used or claimed. N3 high late retention is real within tested radial discretization and window, not proof of an embedded mode or zero radiation. It is consistent with the previous narrow spectral resonance and highly selected preparation. N1 and N2 show that the same preparation strategy does not guarantee near-unity retention. No nonradial, continuum-completeness, laboratory, infinite-time, or autonomous spontaneous spectral selection result. The model material law and frequency windows are inherited investigator choices rather than fundamental parameters.

## Replay

The executed local script copied PG92's background/grid/assemble functions exactly. The following replay loads those archived definitions from repository root, then reproduces the final algorithm.

~~~python
import numpy as np
from pathlib import Path
from scipy.sparse.linalg import eigsh,splu
from scipy.linalg import cholesky,solve_triangular
d=Path('research_archive/2026-12-01_rh_light_cone_prime_spirals')
s=(d/'PG92_COMPACT_PULSE.md').read_text().split('~~~python',1)[1].split('~~~',1)[0]
g={'__name__':'archived'};exec(s,g)
background,grid,assemble=[g[k] for k in ('background','grid','assemble')]

def prepare(args,dx):
 x=grid(120,dx);r=np.exp(x);K,M=assemble(*args[:3],x,*args[3:5]);K=K[:-2,:-2];M=M[:-2,:-2];w0=args[5]
 l,V=eigsh(K,k=62,M=M,sigma=0.,which='LM',tol=1e-10,v0=np.ones(K.shape[0]));assert l.min()>-1e-5 and l.max()>1
 keep=(l>=0)&(l<1);l=l[keep];V=V[:,keep];w=np.sqrt(l);W=np.exp(-.5*((w-w0)/.02)**2);assert np.max(abs(V.T@(M@V)-np.eye(len(l))))<1e-8
 nodes=np.repeat(np.arange(len(r)),2)[1:-2];ids=np.flatnonzero((nodes>0)&(r[np.maximum(0,nodes-1)]>=.5)&(r[nodes+1]<=16.))
 B=M@V;G=M[ids,:][:,ids].toarray();L=cholesky(G,lower=True);Z=solve_triangular(L,B[ids,:],lower=True)*np.sqrt(W);u,s,_=np.linalg.svd(Z,full_matrices=False)
 opt=np.zeros(K.shape[0]);opt[ids]=solve_triangular(L.T,u[:,0],lower=False)
 z=(r[nodes]-8.25)/7.25;v=np.zeros_like(opt);m=(abs(z)<1)&(np.arange(len(v))%2==1);v[m]=np.exp(-1/(1-z[m]**2))*np.cos(1.3*r[nodes[m]])
 rng=np.random.default_rng(951205);rnd=np.zeros_like(opt);rnd[ids]=opt[ids]*sum(np.cos(k*r[nodes[ids]]+phase) for k,phase in zip([.6,1.3,2.1,3.4],rng.uniform(0,2*np.pi,4)))
 S=np.column_stack([opt,v,rnd]);S/=np.sqrt(np.sum(S*(M@S),axis=0));P=(V.T@(M@S))**2;weights=W@P
 assert abs(weights[0]-s[0]**2)<1e-10
 return S,w,P,weights

def run(args,dx,dt,R,S,w,P):
 x=grid(R,dx);r=np.exp(x);K,M=assemble(*args[:3],x,*args[3:5]);K=K[:-2,:-2].tocsc();M=M[:-2,:-2].tocsc();S=S[:K.shape[0]];j=np.argmin(abs(r-24));assert abs(r[j]-24)<1e-9
 KL,ML=assemble(*args[:3],x[:j+1],*args[3:5]);n=KL.shape[0];U=np.zeros_like(S);V=S.copy();E=lambda u,v,k,m: np.sum(u*(k@u)+v*(m@v),axis=0)
 assert max(abs(E(U,V,K,M)-1))<1e-10 and max(abs(E(U[:n],V[:n],KL,ML)-1))<1e-10
 lu=splu((M+dt*dt/4*K).tocsc());ledger=0.;flux=np.zeros(3);local=[];aut=[];maxbound=0.;err=0.
 for i in range(round(80/dt)):
  mid=lu.solve(M@V-dt/2*(K@U));un=U+dt*mid;vn=2*mid-V
  force=ML@((vn[:n]-V[:n])/dt)+KL@((U[:n]+un[:n])/2);flux-=2*dt*np.sum(mid[:n]*force,axis=0)
  el=E(un[:n],vn[:n],KL,ML);ledger=max(ledger,np.max(abs(el+flux-1)));err=max(err,np.max(abs(E(un,vn,K,M)-1)))
  U,V=un,vn
  if (i+1)%round(10/dt)==0:
   t=(i+1)*dt;C=np.sum(S*(M@V),axis=0);pred=np.cos(2*np.arctan(dt*w/2)*t/dt)@P
   maxbound=max(maxbound,np.max(abs(C-pred)-(1-P.sum(0))))
   local.append(el);aut.append(C)
 assert ledger<1e-7 and err<1e-7 and maxbound<2e-5,(ledger,err,maxbound)
 return np.array(local),np.array(aut),err,ledger,maxbound

def main():
 rng=np.random.default_rng(921205);cases=[(1,1.,0.,'gaussian',.1139110678),(3,1.,.12,'power',.1149151882),(2,float(rng.uniform(.8,1.2)),float(rng.uniform(.03,.2)),'gaussian',.1419854181)]
 for N,lam,eta,kind,w0 in cases:
  sol=background(N,lam);a=(sol,N,lam,eta,kind,w0);out=[]
  for dx,dt in [(.04,.08),(.02,.04)]:
   S,w,P,weight=prepare(a,dx);r1=run(a,dx,dt,100,S,w,P);r2=run(a,dx,dt,120,S,w,P)
   rad=max(np.max(abs(r1[0]-r2[0])),np.max(abs(r1[1]-r2[1])));assert rad<1e-5,rad
   print('N',N,'dx',dx,'weights',weight,'unresolved',1-P.sum(0),'local',r2[0].tolist(),'aut',r2[1].tolist(),'radius',rad,'ledgers',r2[2:],flush=True);out.append(r2)
  print('mesh absolute maximum',N,np.max(abs(out[0][0]-out[1][0])),np.max(abs(out[0][1]-out[1][1])),flush=True)
if __name__=='__main__':main()
~~~

## Manager handoff / RESUME HERE

Audit local versus global spectral measure distinction, midpoint reaction ledger and Cauchy-Schwarz bound. PG94 high aperture concentration can indeed correlate with prolonged finite-time retention (N3) but no intrinsic nonradiating eigenmode follows. Next derive independently the full nonradial perturbation quadratic form with azimuthal sidebands around the stationary texture, including phase component and translational Goldstone modes, before additional simulations. Avoid more radial source optimization. If the exact native action cannot be retrieved, explicitly mark missing derivation rather than assuming radial Hessian extrapolates. Alternatively finish longer N3 open ringdown using controlled exterior continuation and resolve a converged pole linewidth, without claiming infinite-time stability. Previous evidence and schedules preserved.
