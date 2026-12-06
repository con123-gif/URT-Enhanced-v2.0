# P-G102 — coupled exterior impedance, channel rank and patch sensitivity

2026-12-06. Exact discrete identity; finite numerical evidence; PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Manager handoff M102. No fundamental discovery notification.

Preflight: AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (excerpts for long records); BOARD 511cd52f (M102 tail); PRIME_GEOMETRY c633efb8; PG97 68481d2e and PG101 d68b4f0c read. Exact PG101 commit 870ebac0bdbe413a1493fe6275eb826f1a679b41. Cathedral CI summary debb44e1 run 47583760966 predates this experiment; no CI certification of this note. Earlier full transcripts and exhaustive archive not retrieved. Prior PG101 vacuum exterior was patched at R24; no error control for omitted coupling. This run extends it using actual background through R48/96. Separate project only; no gates, schedules, workflows, registry or prior evidence edited.

## Exact elimination and physical discriminator

Use PG97 reciprocal Hessian K,M with real symmetric coefficients, and PG101 vacuum outgoing traction D_R=U diag(d_i) U^T+N diag(0,1,0), where U maps chart to physical angular orders m+N, |m-N|, m. Match at r=24, keep the full background coefficients and scalar pinning in [24,R], patch to vacuum only at R. Let A=K_e-omega^2 M_e-D_R (last-node embedding). Partition exterior nodal unknowns into first boundary b and remaining y. For frequencies at which A_yy invertible, Y=-A_yy^{-1} A_yb, effective traction D_eff=-(A_bb+A_by Y). Coupled interior equation is (K_i-omega^2 M_i-D_eff)V=F. There is no arbitrary fit in the elimination, but the underlying material law and parameters are selected hypotheses.

For any complex b, put z=(b,Yb); Az=(-D_eff b,0). Taking the imaginary part of z*Az proves
    Im_H D_eff = B* diag(Im d_i) B, B=U^T Y_last,
where Im_H D=(D-D*)/(2i). Also D_eff=D_eff^T by complex symmetric Schur complement. Thus eliminating a reciprocal conservative exterior preserves passive radiation even when interior K is indefinite. The radiation matrix is positive semidefinite. At 0<omega<=1 there are at most two nonzero radiation eigenvalues because scalar channel is closed, above 1 at most three. A lossless coherent boundary combination exists below threshold, but need not arise from autonomous compact excitation or be frequency independent. This rank bound is exact for this patched discretization, not a statement about RH or the infinite-volume physical field. Real frequency forced balance Im(F*V)=sum_i Im(d_i)|B V_boundary|^2. This remains valid even if homogeneous interior is unstable; does not guarantee a stable forced experiment. Power in normalized units is omega/2 times this flux factor. Physical frequency omega*c/ell, scalar gap c/ell. No prime or zeta amplitudes input.

Falsifiable physical prediction: with calibrated scalar gap and angular sectors, measure the complex 3x3 traction at a fixed radius from three independent boundary drives, diagonalize its anti-Hermitian part; compare the rank and radiation channels on both sides of scalar gap. In the conservative model rank<=2 below threshold; a third independent positive channel below threshold would falsify the assumed lossless three-channel exterior (or demonstrate unmodeled material loss/extra modes). Compare scalar pin controls and vary measurement radius; distinguish a null coherent combination from an intrinsic trapped mode. This is a standard flux-congruence mechanism, no claim of novel literature priority.

## Executed receipt

Local Python NumPy/SciPy, single BLAS thread. PG97 BVP and Q/M; N=3, lambda=.7, inner=-8. Separate linear FE meshes on [inner,log24] and [log24,log R], 2-point Gauss, actual x step <= requested dx. Three mass-normalized compact sources supported 1<r<9, same profile as PG101. Thirteen frequencies .025,.05,.1,.2,.4,.7,.95,.99,1,1.01,1.05,1.2,1.5. Seven primary and three comparison cases (one repeated): 130 frequency evaluations, 390 exterior boundary RHS and 390 interior source RHS. All per-frequency assertions and supplementary comparison assertions passed. Native m3 R48 dx=.00625 patched and full; native m3 R48 dx=.003125 full, R96 dx=.0015625 full; R48 dx=.00625 full power/random pin controls; m2 R48 dx=.003125 full. Supplementary native m3 R96 dx=.003125 full, R48 dx=.003125 patched and repeated full.

Primary maximum relative forced ledger discrepancy 2.193e-12, traction congruence discrepancy 2.361e-13, transpose symmetry discrepancy 4.419e-14, smallest radiative eigenvalue no lower than -8.52e-18 (roundoff). At R48 background f=.0009118824,a=6.685e-9; at R96 f=.0001139853,a=2.555e-11. Coupling tails still nonzero; no exact infinity claim.

Fixed dx=.00625 R48, replacing R24 vacuum patch by actual coupled shell changes total flux matrices by relative Frobenius 3.3933e-5; at dx=.003125 difference 3.3242e-5. Power/random controls change it by .001414/.001600 respectively at dx=.00625. R48 dx=.00625 to .003125 native full relative change .0003333; R48 dx=.003125 to R96 same requested dx relative change .0004332. Both below 1% guard; latter mixes far-zone mesh phase error with physical tail sensitivity. The R96 dx=.0015625 vs R48 dx=.00625 relative difference .0004341. No rigorous uniform or near-resonance estimate. Fine scalar h-source fraction at omega=1.01: R24 patch (R48 outer) .0008754854; coupled R48 .0010014320; coupled R96 same dx .0009953342; coupled R96 finer .0009944266. Thus omitting the coupled shell changes this small scalar fraction by ~14.4% relative to patch even as integrated sampled total-flux matrix changes by ~0.0033%. The observable matters; total-flux agreement is insufficient for weak mode-conversion accuracy. At omega<=1 scalar propagation identically zero, but conversion into massless waves remains. Fine R96 scalar fractions at omega=1.05,1.2,1.5: .07519004,.65212714,.82673239. m2 R48 fine: .08875126,.51922731,.81813580,.77078402 at 1.01,1.05,1.2,1.5. These are driven linear response numbers, not spontaneous modes; no new free ringdown, no nonlinear/lab validation. Tail cutoff not eliminated at infinity; no analytic remainder or continuum certification. No autonomous arithmetic spectrum established.

## Replay (delta; original standalone script executed locally)

Extract PG97_COMPACT_QUADRUPOLE_GROWTH.md (commit 528b4f0a1a4c7e5711825f8d203960e7be556122) Python block through assemble, delete def run onward. Keep background and form unchanged. In assemble replace signature by (sol,N,lam,m,x,pin,patch=None), remove construction of x (keep n=len(x) onward), return mat(K),mat(M), remove [3:-3,3:-3] slice from mat. Replace ff's body by:

~~~python
   q,mass=form(N,lam,xx,bg,m,Y);q=q+pp*Y[4]**2
   if patch is not None:
    g,gx,j,jx,h,hx=Y;r2=np.exp(2*xx)
    vac=gx*gx+(jx+N*j)**2+(m*m+N*N)*g*g+m*m*j*j+4*N*m*g*j+hx*hx+(m*m+r2)*h*h
    q=np.where(xx<patch,q,vac);mass=np.where(xx<patch,mass,r2*(g*g+j*j+h*h))
   return q,mass
~~~

Append imports and following (same code as executed, supplementary cases appended; delta package not separately rerun):

~~~python
from scipy.special import hankel1,h1vp,kve
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import spsolve
U=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
def dtn(w,R,N,m):
 z=w*R;ls=[m+N,abs(m-N),m];ds=[z*h1vp(l,z)/hankel1(l,z) for l in ls[:2]]
 if w>1:
  z=R*np.sqrt(w*w-1);ds.append(z*h1vp(m,z)/hankel1(m,z))
 elif w<1:
  z=R*np.sqrt(1-w*w);ds.append(-z*(kve(m-1,z)+kve(m+1,z))/(2*kve(m,z)))
 else:ds.append(-m)
 return np.array(ds)
def anti(A):return (A-A.conj().T)/(2j)
def grid(a,b,dx):return np.linspace(a,b,int(np.ceil((b-a)/dx))+1)
W=[.025,.05,.1,.2,.4,.7,.95,.99,1.,1.01,1.05,1.2,1.5]
def run(m,R,dx,pin='none',patched=False):
 N=3;lam=.7;inner=-8;match=np.log(24);sol=background(N,lam,inner,R);xi=grid(inner,match,dx);xe=grid(match,np.log(R),dx)
 Ki,Mi=assemble(sol,N,lam,m,xi,pin);Ki=Ki[3:,3:];Mi=Mi[3:,3:];Ke,Me=assemble(sol,N,lam,m,xe,pin,match if patched else None)
 z=(xi[1:]-np.log(3))/np.log(3);p=np.maximum(0,1-z*z)**4;P=np.zeros((len(p)*3,3))
 for j in range(3):P[j::3,j]=p
 G=P.T@(Mi@P);P=P@np.linalg.inv(np.linalg.cholesky(G)).T;F=Mi@P
 ii=np.arange(Ki.shape[0]-3,Ki.shape[0]);ee=np.arange(Ke.shape[0]-3,Ke.shape[0]);res=[];err=0.;defect=0.;sym=0.;minrad=0.
 for w in W:
  ds=dtn(w,R,N,m);D=U@np.diag(ds)@U.T+np.diag([0,N,0])
  C=csc_matrix((D.ravel(),(np.repeat(ee,3),np.tile(ee,3))),shape=Ke.shape);A=Ke-w*w*Me-C
  Y=spsolve(A[3:,3:],-A[3:,:3].toarray());S=A[:3,:3].toarray()+A[:3,3:]@Y;De=-S;B=U.T@Y[-3:,:];Q=B.conj().T@np.diag(ds.imag)@B
  defect=max(defect,np.linalg.norm(anti(De)-Q)/max(1,np.linalg.norm(Q)))
  sym=max(sym,np.linalg.norm(De-De.T)/max(1,np.linalg.norm(De)));minrad=min(minrad,np.linalg.eigvalsh(anti(De)).min());assert defect<1e-7 and sym<1e-9 and minrad>-1e-7
  C=csc_matrix((De.ravel(),(np.repeat(ii,3),np.tile(ii,3))),shape=Ki.shape);V=spsolve(Ki-w*w*Mi-C,F);far=B@V[-3:,:]
  flux=ds.imag[:,None]*abs(far)**2;src=np.imag(np.sum(F.conj()*V,axis=0));err=max(err,np.max(abs(src-flux.sum(0)))/max(1e-20,np.max(abs(src))));assert err<1e-6
  dv=U@np.diag(dtn(w,24,N,m))@U.T+np.diag([0,N,0]);res.append([np.linalg.norm(De-dv)/max(1,np.linalg.norm(dv)),*flux.sum(0),flux[2,2]/flux[:,2].sum(),np.linalg.norm(anti(De)),np.linalg.norm(Q)])
 print('case',m,R,dx,pin,patched,'bg edge',sol.sol(np.log(R)).tolist(),'ledger',err,defect,sym,minrad,flush=True);print(np.array(res).tolist(),flush=True);return np.array(res)
if __name__=='__main__':
 cases=[(3,48,.00625,'none',True),(3,48,.00625,'none',False),(3,48,.003125,'none',False),(3,96,.0015625,'none',False),(3,48,.00625,'power',False),(3,48,.00625,'random',False),(2,48,.003125,'none',False)]
 a=[run(*c) for c in cases]
 for i in range(1,6):
  j=1 if i!=1 else 0;print('compare',i,j,'flux rel L2',np.linalg.norm(a[i][:,1:4]-a[j][:,1:4])/np.linalg.norm(a[j][:,1:4]),'scalar max abs',np.max(abs(a[i][:,4]-a[j][:,4])),flush=True)
 A=run(3,96,.003125,'none',False);B=run(3,48,.003125,'none',True);C=run(3,48,.003125,'none',False)
 for name,X,Y in [('fixed dx radius',A,C),('fixed dx patch',B,C)]:
  print(name,'flux rel',np.linalg.norm(X[:,1:4]-Y[:,1:4])/np.linalg.norm(Y[:,1:4]),'scalar max abs',np.max(abs(X[:,4]-Y[:,4])),'scalar 1.01',X[9,4],Y[9,4]);assert np.linalg.norm(X[:,1:4]-Y[:,1:4])/np.linalg.norm(Y[:,1:4])<.01
~~~

## RESUME HERE — manager handoff

PG101 patch sensitivity now bounded empirically on sampled frequencies only; flux-congruence/rank law exact for lossless finite elimination. Next test whether the below-gap null radiation direction can be excited autonomously by a fixed compact source across a nonzero frequency interval, versus frequency-specific optimized preparation, or derive an obstruction via analytic transfer. Do not infer universal trapping from rank loss. No user notification: scoped numerical refinement and standard structural law, no fundamental discovery.