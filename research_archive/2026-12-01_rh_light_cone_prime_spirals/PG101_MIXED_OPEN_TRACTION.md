# P-G101 — mixed angular exterior traction and autonomous positive radiation

2026-12-05. Exact vacuum exterior and discrete identities; finite numerical evidence for patched model, physical identification pending. P1/G1 OPEN. Manager handoff M101; no notification. Preflight read AGENTS a45bff80, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (excerpts on long files), BOARD 07282d41 (M101 tail), PRIME_GEOMETRY c633efb8 (early geometry), PG100 87d97724, PG96 exact commit ed49dff1c05c7d749f2babd83ccd5b8fcf6c4487, PG97 exact commit 528b4f0a1a4c7e5711825f8d203960e7be556122. CI summary db53d15b run 47578398570 predates this experiment. Earlier full transcripts and exhaustive historical archive not recovered. One guessed PG97 filename failed (404), corrected via commit metadata. No old files, gates, registry, workflows, schedules or other owners' notes altered.

## Exact exterior traction

Use PG96 Hessian Q,M with winding N and angular label m>=1. In vacuum f,a->0, f_x/f->-N, the Q density tends to
g_x²+(j_x+N j)²+(m²+N²)g²+m²j²+4Nm gj+h_x²+(m²+r²)h².
Set w_+=(g+j)/sqrt(2), w_-=(g-j)/sqrt(2). Integrating the 2N j j_x term gives the boundary term N[j²]. Remaining bulk is canonical vacuum: squared radial derivatives plus (m+N)² w_+²+(m-N)² w_-²+(m²+r²)h². M=r² I. Thus the two massless physical angular channels have orders l_+=m+N and l_-=|m-N|, and the scalar channel has order m and dimensionless mass 1. This is a property of the chosen action, not a prime spectrum. Frequency omega physical = c/ell times dimensionless omega.

For time convention exp(-i omega tau), omega>0, outgoing solution of each massless channel is H_l^(1)(omega r), scalar is H_m^(1)(sqrt(omega²-1) r) for omega>1 and K_m(sqrt(1-omega²)r) for omega<1, with r^(-m) at equality. Let d be the logarithmic radial derivative at R (z H'/H or z K'/K); let U have columns (1,1,0)/sqrt2,(1,-1,0)/sqrt2,(0,0,1). The traction for matching the PG96 coordinate quadratic form is
D=U diag(d_+,d_-,d_h) U^T+N diag(0,1,0).
The real boundary correction is necessary: PG96 form includes the derivative cross term. In a homogeneous vacuum exterior, integrate its weak energy over [log R,infinity] to see the inner boundary reaction is minus this D; the assembled interior equation is (K-omega² M-D_embedded)V=F. For actual background not exactly vacuum at finite R this is a patched-model approximation, not exact full-background exterior traction.

Wronskian J_l Y_l'-J_l' Y_l=2/(pi z) gives Im d=2/(pi |H_l^(1)(z)|²)>0. Evanescent and threshold scalar traction is real. For a fixed boundary amplitude, outward mean power in E0-normalized units is omega/2 times sum Im d_i |(U^T V_boundary)_i|² (common angular normalization suppressed). For l>=1 small z the coefficient behaves as 2 pi z^(2l)/(2^(2l) Gamma(l)^2), and for l=0 as pi/[2(log(z/2)+gamma_E)^2]. Hence scalar onset at omega=1 scales as (omega²-1)^m at fixed R, and the two massless channels have different infrared powers except in degenerate cases. These are generic Bessel centrifugal/dispersion laws, not a universal critical half-plane. At fixed boundary amplitude they are exact vacuum asymptotics; the driven boundary amplitude can vary with frequency, so do not infer the same exponent for every source. No zeta frequencies or amplitudes entered.

For real symmetric K,M the forced identity Im(F^*V)=sum Im d_i |(U^T V_boundary)_i|² follows by multiplying the weak equation by V*. This ensures a consistent radiation ledger even for a potentially unstable interior, but does not establish existence of stationary forced motion after arbitrary transient or linear stability. 

Autonomous free release: beyond a vacuum observation radius r_o use the canonical channel stiffness K_e and mass M_e, separately for each channel. With zero outer wall, E_e=(v_e^T M_e v_e+u_e^T K_e u_e)/2 is positive. Its time derivative equals v_e(left) dot (M_e a_e+K_e u_e)(left), since internal exterior rows obey the free equation. Midpoint update gives an exact step identity for this flux. This uses positive exterior radiation rather than a row-split signed local energy. The interior quadratic energy can be negative, so positive exterior energy can exceed the initial total perturbation quadratic energy without violating conservation; this does NOT mean excess full nonlinear physical energy.

## Executed numerical receipt

Local Python NumPy/SciPy container, single BLAS thread. Seven patched outgoing cases, 13 frequencies each, three independent compact sources: 91 matrix solves / 273 RHS. Reused PG97 action/BVP and quadrature; N=3, lambda=.7; m=3 native at R24 dx=.0125,.00625 and R48 dx=.003125; R24 fine power and random scalar pin controls; m2 and m4 R24 fine. Frequencies .025,.05,.1,.2,.4,.7,.95,.99,1,1.01,1.05,1.2,1.5; independent Wronskian and forced work identities, all assertions passed. Maximum relative forced ledger discrepancy 3.10e-13, maximum scaled Wronskian discrepancy 1.70e-15. m3 total flux matrices (source columns g,j,h) coarse vs fine same radius relative L2 difference .00044744; coarse R24 vs fine R48 .00063467. Background at R24 f=.0072950, a=1.8944e-6; R48 f=.00091188, a=6.6851e-9. Patching truncates these nonzero tails and is an explicit model choice; no rigorous tail bound. 

Scalar-channel fractions of total h-source radiation at omega=1.01,1.05,1.2,1.5: fine m3 R24 .00087518,.07470888,.65173804,.82641713; fine R48 .00100143,.07519973,.65217073,.82662835. Power/random controls very similar at sampled frequencies. m2 .08778881,.51915721,.81754837,.77059567; m4 .0000036189,.00075014,.20604616,.69072512. At and below 1 no scalar propagating power; conversion to massless radiation is generally nonzero. Near-threshold relative radius convergence is incomplete (m3 first above threshold changes ~14% relatively despite tiny absolute difference); no asymptotic exponents inferred from this sparse frequency sample. 

Six free ringdowns of patched reciprocal model, no drive after t=0, compact mixed velocity (g,j,h) proportional to (1,.5,.8) times p, initial displacement zero, E_initial=.5 in normalized perturbation units. Vacuum patch near r24, observation near r32; outer fixed wall R128 or 160. N3 m3 native dx=.0125 dt=.05, refined dx=.00625 dt=.025, expanded domain refined; m3 power/random coarse; m2 native coarse. All assertions passed. At tau60 positive exterior energies / initial quadratic energy by channel (+,-,h):
- m3 coarse: .11436920,.50834814,.22356832 (sum .84628565)
- m3 fine: .11440547,.50837497,.22341244 (sum .84619289)
- m3 expanded: .11441071,.50840648,.22342458
- power: .11483346,.50852387,.22337464
- random: .11484011,.50859139,.22335136
- m2 coarse: .07701929,1.70008542,.17329780 (sum 1.95040251)

Maximum final channel difference coarse/fine .000155876 and expanded .000031509; earlier arrival times less converged (at tau40 scalar fraction .17667 vs .17014). Mesh changes observation/match radii slightly, so not pure discretization isolation. Max normalized total quadratic ledger discrepancy 1.94e-11, independent exterior flux/energy ledger 5.76e-14. All exterior energies positive by construction. m2 value >1 is consistent with PG96/97 negative stiffness and is not evidence of excess physical energy; this case is not independently refined. No finite-wall reflection return expected in observation interval for continuum unit speed, no strict discrete causality claim. No claim of global m3 stability, asymptotic release, laboratory or independent CI certification. 

Physical discriminator: calibrate ell,c and vacuum scalar gap independently; launch a broadband compact perturbation in multiple angular sectors; measure positive exterior energy separated into physical angular orders m+N,|m-N| and scalar m. Vary observation radius, source shape, and constitutive pinning. Measure scalar threshold and mode-conversion flux instead of attributing every spectral peak to an intrinsic arithmetic scale. The present test finds ordinary channel thresholds and mode conversion, not autonomous prime statistics or RH. 

## Replay

The following is the executed code in delta form, to avoid duplicating the PG97 source. Extract the Python block from PG97_COMPACT_QUADRUPOLE_GROWTH.md at commit 528b4f0a1a4c7e5711825f8d203960e7be556122 into replay.py; keep imports and background, form, assemble only (delete def run onward). Change both trailing slices of assemble's mat from [3:-3,3:-3] to [3:,3:] (keep outer nodes, fix inner). Add imports from scipy.special import hankel1,h1vp,kve; from scipy.sparse import csc_matrix; from scipy.sparse.linalg import spsolve. Append:

~~~python
U=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
def dtn(w,R,N,m):
 z=w*R;ls=[m+N,abs(m-N),m];ds=[z*h1vp(l,z)/hankel1(l,z) for l in ls[:2]]
 if w>1:
  z=R*np.sqrt(w*w-1);ds.append(z*h1vp(m,z)/hankel1(m,z))
 elif w<1:
  z=R*np.sqrt(1-w*w);ds.append(-z*(kve(m-1,z)+kve(m+1,z))/(2*kve(m,z)))
 else:ds.append(-m)
 return np.array(ds),ls
def run(m,R,dx,pin='none',lam=.7):
 N=3;inner=-8;sol=background(N,lam,inner,R);x,K,M=assemble(sol,N,lam,m,R,dx,inner,pin)
 z=(x[1:]-np.log(3))/np.log(3);p=np.maximum(0,1-z*z)**4
 P=np.zeros((len(p)*3,3))
 for j in range(3):P[j::3,j]=p
 G=P.T@(M@P);P=P@np.linalg.inv(np.linalg.cholesky(G)).T;F=M@P
 ix=np.arange(K.shape[0]-3,K.shape[0]);out=[];maxerr=0;maxwr=0
 for w in [.025,.05,.1,.2,.4,.7,.95,.99,1.,1.01,1.05,1.2,1.5]:
  ds,ls=dtn(w,R,N,m);D=U@np.diag(ds)@U.T+np.diag([0,N,0]);C=csc_matrix((D.ravel(),(np.repeat(ix,3),np.tile(ix,3))),shape=K.shape)
  V=spsolve(K-w*w*M-C,F);B=U.T@V[-3:,:];flux=np.imag(ds)[:,None]*abs(B)**2
  src=np.imag(np.sum(F.conj()*V,axis=0));err=np.max(abs(src-flux.sum(0)))/max(1e-20,np.max(abs(src)));maxerr=max(maxerr,err)
  zs=[w*R,w*R,R*np.sqrt(abs(w*w-1))];wr=np.array([2/(np.pi*abs(hankel1(l,z))**2) if i<2 or w>1 else 0 for i,(l,z) in enumerate(zip(ls,zs))]);maxwr=max(maxwr,np.max(abs(wr-ds.imag))/max(1,np.max(wr)))
  assert np.min(flux)>-1e-12 and err<2e-6 and maxwr<1e-9
  out.append(flux)
 print('case',m,R,dx,pin,lam,'bg edge',sol.sol(np.log(R)).tolist(),'ledger',maxerr,'wr',maxwr,flush=True)
 out=np.array(out);print('flux total per source',out.sum(1).tolist(),flush=True);print('scalar fractions h source',(out[:,2,2]/out[:,:,2].sum(1)).tolist(),flush=True)
 return out
if __name__=='__main__':
 cases=[(3,24,.0125,'none'),(3,24,.00625,'none'),(3,48,.003125,'none'),(3,24,.00625,'power'),(3,24,.00625,'random'),(2,24,.00625,'none'),(4,24,.00625,'none')]
 res=[run(*c) for c in cases]
 for i in [1,2]:
  a=res[0].sum(1);b=res[i].sum(1);print('comparison',i,'relative L2',np.linalg.norm(a-b)/np.linalg.norm(b),'max abs',np.max(abs(a-b)))
~~~

Second script ring.py (run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python ring.py). Delta packaging was not independently re-executed; original full scripts were executed locally.

~~~python
import replay as r
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
def ext_mats(x,N,m):
 n=len(x);d=np.diff(x);K=np.zeros((n-1,6,6));M=K.copy();L=np.diag([(m+N)**2,(m-N)**2,m*m])
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;r2=np.exp(2*xx);B=np.hstack(((1-t)*np.eye(3),t*np.eye(3)));D=np.hstack((-np.eye(3),np.eye(3)))
  A=np.broadcast_to(L,(n-1,3,3)).copy().astype(float);A[:,2,2]+=r2
  K+=((D.T@D)[None,:,:]/d[:,None,None]**2+np.einsum('ai,nab,bj->nij',B,A,B))*d[:,None,None]/2
  M+=(B.T@B)[None,:,:]*(r2*d/2)[:,None,None]
 ids=3*np.arange(n-1)[:,None]+np.arange(6)[None,:]
 def mat(A):return coo_matrix((A.ravel(),(np.repeat(ids,6,axis=1).ravel(),np.tile(ids,(1,6)).ravel())),shape=(3*n,3*n)).tocsc()[:-3,:-3]
 return mat(K),mat(M)
def run(dx,dt,pin,m=3,R=128,T=60):
 N=3;lam=.7;inner=-8;sol=r.background(N,lam,inner,24)
 xx=np.linspace(inner,np.log(R),int(np.ceil((np.log(R)-inner)/dx))+1);match=xx[np.argmin(abs(xx-np.log(24)))];edge=xx[np.argmin(abs(xx-np.log(32)))];base=r.form
 def form(N,lam,x,bg,m,Y):
  g,gx,j,jx,h,hx=Y;mask=x<match
  safe=sol.sol(np.minimum(x,match));q,mass=base(N,lam,x,safe,m,Y)
  vac=gx*gx+(jx+N*j)**2+(m*m+N*N)*g*g+m*m*j*j+4*N*m*g*j+hx*hx+(m*m+np.exp(2*x))*h*h
  return np.where(mask,q,vac),np.where(mask,mass,np.exp(2*x)*(g*g+j*j+h*h))
 def patch(N,lam,x,bg,m,Y):
  q,ma=form(N,lam,x,bg,m,Y);pp=.12*np.exp(2*x)*(1+(np.exp(x)/2)**2)**-2
  if pin=='random':
   a,b=np.random.default_rng(961205).uniform(-.25,.25,2);pp*=np.exp(a*np.sin(x)+b*np.cos(2*x))
  if pin!='none':q+=np.where(x<match,pp*Y[4]**2,0)
  return q,ma
 class Safe:
  def sol(self,x):return sol.sol(np.minimum(x,match))
 r.form=patch
 try:x,K,M=r.assemble(Safe(),N,lam,m,R,dx,inner,'none')
 finally:r.form=base
 K=K[:-3,:-3];M=M[:-3,:-3];j=np.argmin(abs(x-edge));Ke,Me=ext_mats(x[j:],N,m);start=3*(j-1)
 z=(x[1:-1]-np.log(3))/np.log(3);p=np.maximum(0,1-z*z)**4
 v=np.column_stack((p,.5*p,.8*p)).ravel();v/=np.sqrt(v@(M@v));u=np.zeros_like(v);E0=.5
 A=splu(M+dt*dt/4*K);B=M-dt*dt/4*K
 def tr(y):return (y[start:].reshape(-1,3)@r.U).ravel()
 def ext(u,v):
  a,b=tr(u),tr(v);return np.array([.5*(a[k::3]@(Ke@a)[k::3]+b[k::3]@(Me@b)[k::3]) for k in range(3)])
 flux=np.zeros(3);maxerr=maxledger=0.;at={}
 for k in range(round(T/dt)):
  vn=A.solve(B@v-dt*(K@u));vm=(v+vn)/2;un=u+dt*vm;um=(u+un)/2;acc=(vn-v)/dt
  flux+=dt*tr(vm)[:3]*(Me@tr(acc)+Ke@tr(um))[:3]
  u,v=un,vn
  if (k+1)%round(10/dt)==0:
   err=abs(.5*(u@(K@u)+v@(M@v))/E0-1);ee=ext(u,v);maxerr=max(maxerr,err);maxledger=max(maxledger,np.max(abs(ee-flux))/E0);at[round((k+1)*dt)]=(ee/E0).tolist()
 assert maxerr<1e-7 and maxledger<1e-7
 print('ring',dx,dt,pin,m,R,'match',np.exp(match),'observer',np.exp(edge),'energy',maxerr,'fluxledger',maxledger,'fractions',at,flush=True)
 return np.array(at[T])
if __name__=='__main__':
 a=run(.0125,.05,'none');b=run(.00625,.025,'none');c=run(.00625,.025,'none',R=160);d=run(.0125,.05,'power');e=run(.0125,.05,'random');f=run(.0125,.05,'none',m=2)
 print('mesh max discrepancy',np.max(abs(a-b)),'domain max discrepancy',np.max(abs(b-c)));assert np.max(abs(a-b))<.03 and np.max(abs(b-c))<.01
~~~

## RESUME HERE — manager handoff

M101's homogeneous mixed exterior traction/free release obligation is met for a finite vacuum-patched linear model, not the true coupled exterior or full nonlinear equations. Next: eliminate arbitrary vacuum patch by integrating the actual exterior coupled impedance from larger radii, retaining the chart traction correction and independent positive far-zone flux; compare fixed inner source and cutoff at equal grid accuracy. Refine m2 positive radiated energy excess as a signed-quadratic-energy effect, and distinguish from full nonlinear energy transfer before suggesting any physical identification. No fundamental discovery or decisive broad falsification; no user notification.