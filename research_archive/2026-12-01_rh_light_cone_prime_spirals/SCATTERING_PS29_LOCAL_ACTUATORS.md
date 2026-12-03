# PS29 extension — 2026-12-03: exact finite-strength local actuator inversion (not derivative data)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite inverse; P1 OPEN. Manager audit requested. Read AGENTS.md (8db0201d), CONTINUITY_PROTOCOL (61459cfd), BOARD (82f66b32, M34), PS27 (19065962), PS28 (commit e15a4c22), then PS29 (bbfabaa1d49c1c73ee408da6ad01ecde9b64bd6b) on encountering a create-only path collision (422). Existing PS29 already establishes inverse-Hessian tomography and six-pair derivative checks. Preserve that work; this is a complementary exact finite-strength inverse, with full measured pair reconstruction and receiver noise, explicitly addressing PS29's unexecuted full measurement inversion. No priority claim. Related scattering sensitivities: Gasparian et al., https://doi.org/10.1103/PhysRevA.54.4022. Old Cathedral logs, full historical transcripts, other specialist notes not exhaustively retrieved; dedicated AGENTS.md absent. Chose PS28 spatial-actuation handoff instead of outdated M34 rotor assignment.

## Model and derivation
Same positive energy finite scalar cavity and constant-mode cusp as PS29: E=k²+1/4, physical frequency c_wave sqrt(E)/ell; finite K>=0, M>0; energy of each positive independent local spring t_i x_i²/2, in discrete stiffness units. Static settings, no claim of energy-conserving switching. A=(K-E M)_ii, b=(K-E M)_ib, d=(K-E M)_bb-c/2, G=A^-1, v=-Gb, D=d-b^T G b. Measure R=(ikc-D)/(D+ikc) and D=ikc(1-R)/(1+R) using common calibrated reference. Exclude R=-1, singular A or perturbed A, and dark v_i=0. No zeta or primes in wave assembly.

Let a_i=v_i² and F be perturbed D minus baseline D. Woodbury gives F_i(t)=t a_i/(1+t G_ii). Two positive strengths identify a_i,G_ii via intercept and slope of t/F_i(t)=1/a_i+t G_ii/a_i. For two distinct actuators at equal strength t,
 F_ij(t)=[t(a_i+a_j)+t²(G_jj a_i+G_ii a_j-2 v_i v_j G_ij)]/[(1+t G_ii)(1+t G_jj)-t² G_ij²].
Define Y(t)=[F_ij(t)(1+t G_ii)(1+t G_jj)-t(a_i+a_j)-t²(G_jj a_i+G_ii a_j)]/t².
Then Y(t)=F_ij(t)G_ij²-2 v_i v_j G_ij.
For F_ij(t2)!=F_ij(t1), recover g²=(Y2-Y1)/(F2-F1), Z=(F1 g²-Y1)/2=v_i v_j G_ij. Hence H_ij=Z/sqrt(a_i a_j), H_ii=G_ii and H=S G S, S=diag(sign v). H^-1=S A S. Independently recovered g² checks H_ij². Unlike derivative data, this uses finite positive strengths only and exact rational identities. No K/M separation at a single E; no sign-gauge alignment across arbitrary frequencies; no continuum inverse claim. The two positive strengths can straddle poles; only finite regular measurements and nonzero algebra denominators are needed. Not all choices work.

PS28 bank with independently applied native modal springs has D(t)=a0-E m-c/2-sum g_j²/(lambda_j+t_j-E), so distinct-pair finite inclusion-exclusion of D is identically zero. Spatial local actuators generally have nonzero mixed D; reflection phase itself must not be differenced as if it were D. Bank with actuators wired as transformed spatial rank-one operators would match, so discrimination is restricted to physically distinct independently identified knobs. This is generic local interaction information, not arithmetic generation.

## Executed numerical receipts
Local OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python /tmp/ps29.py, exit 0. Five models (q=3,5,7 Hecke; q3 power-law and seeded positive random mass profiles), N=3,4 (24,40 interior), k=.8,1.6, constant trace Y=2w, 20 settings. Strengths .2,.6, all singles and all unordered pairs, each setting separately solved via sparse complex linear system, 22,420 solves. Noisy data are independent Gaussian phase draws, one seeded draw per setting and level; no repeated trials/confidence interval. No target spectrum. Strengths, mesh, frequencies and noise levels selected by investigator. Model assembly identical to PS29. Max normalized G recovery error 3.03640603e-8; A recovery 1.28065074e-8; square consistency residual 6.89395205e-8. All noiseless edges classified correctly using half smallest true edge magnitude (truth-informed evaluation, not blind estimator). Max flux defect 1.88737914e-15; linear residual 2.10681124e-14; bank baseline complex reflection discrepancy 5.93739395e-13; native bank mixed D residual 3.55271368e-15. Spatial max absolute pair mixed D across settings ranged .0219057525 to 2236.75337 (dimensionless stiffness, near Schur poles not huge amplitude).

Phase error 1e-10 rad: worst G=.00271327, A=.00115403, edge errors 0. At 1e-8 rad: G=.0432399, A=.222401, up to 69 edge errors. At 1e-6 rad: one rejected negative inferred a_i; surviving worst G=10.5464, A=.134993, up to 115 edge errors. Different noise draws and exclusion mean not monotone. Thus inversion is strongly noise-sensitive, even though finite-strength noiseless reconstruction works. No blind topology classifier, no high-precision physical tomography claim, no lab, CI, full angular DtN, interval arithmetic or continuum convergence. Coarse meshes chosen to allow full pair scans. Controls all show nonadditivity: no evidence of arithmetic-specific physics. Physical test: calibrated local spring/shunt pair actuation and coherent reflected phase measurement, measure loss and actuator cross-talk, reject near-singular/near-dark frequencies and compare independently measured dynamic stiffness. Continuum finite-area patches need not be rank one. No notification warranted.

## Reproduction
Same executed logic; model assembly reused verbatim from PS29 (equivalent row/column index ordering), compact imports/printing.
~~~python
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
from scipy.linalg import solve,eigh
from itertools import combinations
rng=np.random.default_rng(20261203); abc=rng.uniform(-.5,.5,3)
def model(q,N,profile):
 w=2*np.cos(np.pi/q);a=w/2;Y=2*w;c=a/Y;nx=N;ny=2*N
 x=np.linspace(0,a,nx+1);y0=np.sqrt(1-x*x);y=y0[None,:]+np.linspace(0,1,ny+1)[:,None]*(Y-y0)[None,:]
 pts=np.c_[np.tile(x,ny+1),y.ravel()];ix=(np.arange(ny)[:,None]*(nx+1)+np.arange(nx)).ravel()
 tri=np.r_[np.c_[ix,ix+1,ix+nx+2],np.c_[ix,ix+nx+2,ix+nx+1]]
 P=pts[tri];jac=np.stack((P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=-1);area=np.linalg.det(jac)/2
 grad=np.einsum('ij,tjk->tik',np.array([[-1,-1],[1,0],[0,1]]),np.linalg.inv(jac));K=area[:,None,None]*np.einsum('tik,tjk->tij',grad,grad)
 b=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
 xx=P[:,:,0]@b.T;yy=P[:,:,1]@b.T;z=xx/a;env=np.maximum(0,1-((yy/w-.82)/.28)**2)**2
 density={'base':np.ones_like(yy),'power':1+env*(yy/w)**1.5,'random':np.exp(env*(abc[0]*np.cos(2*np.pi*z)+abc[1]*np.sin(2*np.pi*z)+abc[2]*np.cos(4*np.pi*z)))}[profile]
 M=area[:,None,None]/3*np.einsum('ai,ta,aj->tij',b,density/yy**2,b)
 ni=len(pts)-nx-1;ids=np.minimum(np.arange(len(pts)),ni);rows=ids[np.repeat(tri,3,axis=1).ravel()];cols=ids[np.tile(tri,(1,3)).ravel()]
 def mat(v):return coo_matrix((v.ravel(),(rows,cols)),shape=(ni+1,ni+1)).tocsc()
 return mat(K),mat(M),c

def run(q,N,profile,k):
 K,M,c=model(q,N,profile); E=.25+k*k; C=K-E*M; A=C[:-1,:-1].toarray(); b=C[:-1,-1].toarray().ravel(); n=len(b); G=np.linalg.inv(A); v=-G@b; sg=np.sign(v); target=sg[:,None]*G*sg[None,:]; targetA=sg[:,None]*A*sg[None,:]
 assert np.max(abs(K@np.ones(n+1)))<1e-12
 B=C.astype(complex)+diags(np.r_[np.zeros(n),1j*k*c-c/2]); f=np.r_[np.zeros(n),2j*k*c]; strengths=np.array([.2,.6]); pairs=np.array(list(combinations(range(n),2))); ii,jj=pairs.T
 unit=0.; res=0.; calls=0
 def measure(i=None,j=None,t=0):
  nonlocal unit,res,calls
  d=np.zeros(n+1)
  if i is not None:d[i]=t
  if j is not None:d[j]=t
  mat=B+diags(d); u=spsolve(mat,f); R=u[-1]-1; calls+=1
  unit=max(unit,abs(abs(R)-1));res=max(res,np.linalg.norm(mat@u-f)/np.linalg.norm(f));return R
 R0=measure(); Ri=np.array([[measure(i,t=t) for i in range(n)] for t in strengths]); Rij=np.array([[measure(i,j,t) for i,j in pairs] for t in strengths])
 def reconstruct(noise):
  def d(R):
   if noise:R=R*np.exp(1j*noise*rng.normal(size=np.shape(R)))
   return (1j*k*c*(1-R)/(1+R)).real
  D0=d(R0); Fi=d(Ri)-D0; Fij=d(Rij)-D0; t1,t2=strengths
  slope=(t2/Fi[1]-t1/Fi[0])/(t2-t1); intercept=t1/Fi[0]-t1*slope; a=1/intercept; diag=slope*a
  ti=strengths[:,None]; num=ti*(a[ii]+a[jj])+ti**2*(diag[jj]*a[ii]+diag[ii]*a[jj]); rhs=(Fij*(1+ti*diag[ii])*(1+ti*diag[jj])-num)/ti**2
  sq=(rhs[1]-rhs[0])/(Fij[1]-Fij[0]); z=(Fij[0]*sq-rhs[0])/2
  if np.any(a<=0):return (np.nan,np.nan,np.nan,np.nan)
  gh=z/np.sqrt(a[ii]*a[jj]); H=np.diag(diag);H[ii,jj]=gh;H[jj,ii]=gh; AH=np.linalg.inv(H)
  gerr=np.linalg.norm(H-target)/np.linalg.norm(target); aerr=np.linalg.norm(AH-targetA)/np.linalg.norm(A)
  edge=np.triu(abs(A)>1e-10,1); cut=.5*np.min(abs(A[edge])); recovered=np.triu(abs(AH)>cut,1); errors=np.count_nonzero(edge!=recovered)
  consistency=np.linalg.norm(sq-gh**2)/(1+np.linalg.norm(sq))
  return (gerr,aerr,errors,consistency)
 exact=reconstruct(0); noisy=[reconstruct(e) for e in [1e-10,1e-8,1e-6]]
 Kd=K.toarray(); Md=M.toarray(); mi=Md[:-1,:-1]; w=np.r_[-solve(mi,Md[:-1,-1],assume_a='pos'),1.]; lam,Q=eigh(Kd[:-1,:-1],mi); gg=Q.T@(Kd@w)[:-1]; m=w@Md@w; a0=w@Kd@w
 def bank(change):return a0-E*m-np.sum(gg**2/(lam+change-E))-c/2
 z=np.zeros(n); p=z.copy();p[0]=.2;r=z.copy();r[1]=.6; db=bank(z); Rb=(1j*k*c-db)/(db+1j*k*c); bankmix=abs(bank(p+r)-bank(p)-bank(r)+db)
 D0=(1j*k*c*(1-R0)/(1+R0)).real; native=np.max(abs((1j*k*c*(1-Rij[0])/(1+Rij[0])).real-(1j*k*c*(1-Ri[0,ii])/(1+Ri[0,ii])).real-(1j*k*c*(1-Ri[0,jj])/(1+Ri[0,jj])).real+D0))
 assert abs(Rb-R0)<1e-9 and bankmix<1e-10 and unit<1e-11 and res<1e-9
 return dict(q=q,N=N,profile=profile,k=k,n=n,calls=calls,minv=min(abs(v)),cond=np.linalg.cond(A),unit=unit,res=res,exact=exact,noisy=noisy,bankerr=abs(Rb-R0),bankmix=bankmix,native=native)
rows=[]
for q,profile in [(3,'base'),(5,'base'),(7,'base'),(3,'power'),(3,'random')]:
 for N in [3,4]:
  for k in [.8,1.6]:
   row=run(q,N,profile,k);rows.append(row);print(row,flush=True)
print('total',sum(r['calls'] for r in rows),'max errors',np.max([r['exact'] for r in rows],axis=0),'max noise',np.nanmax([r['noisy'] for r in rows],axis=0),'min max mixed',min(r['native'] for r in rows),max(r['native'] for r in rows))
print('max unit,res,bankerr,bankmix',*[max(r[k] for r in rows) for k in ['unit','res','bankerr','bankmix']]); print('noise failures',np.sum(~np.isfinite(np.array([r['noisy'] for r in rows])[:,:,0]),axis=0))
assert max(r['exact'][0] for r in rows)<1e-3 and max(r['exact'][1] for r in rows)<1e-2
~~~

RESUME HERE: PS29 and this extension now settle the finite inverse scope; no more finite one-port identification sweeps. Next only a distinct scale-dependent local two-point propagation/return observable with independent physical calibration, not another fitted arithmetic receiver. Manager audit finite-strength identities, restricted native modal control, noise limitations. P1/G1 open; no old files, board, physical gates, workflows or schedules altered.
