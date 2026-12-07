# P-G126 — Three-channel angular open traction and threshold discriminator

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-annulus reciprocal scattering model and its conditional finite-radius threshold asymptotic. P1/G1 OPEN. Manager handoff, not a notification-worthy fundamental discovery.

Preflight: AGENTS a45bff80; current RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL leading sections; BOARD bc5aad6b (M126 tail assigns mixed-mode open traction); PG125 fc7bf515b4558d4520bdc374ffe93f65a025db9c principal cones; PG96 ed49dff1c05c7d749f2babd83ccd5b8fcf6c4487 actual angular form and negative direction; PG119 5ac86b104c4761464071d96122be2fbc463a8fd7 prior radial threshold law (not reused for angular orders). Existing CI 47717890428 at 06c505c predates this computation. Earlier complete transcripts and historical archives not exhaustively recovered. No changes to old queue/gates, protected files or schedule.

## Analytic result

Use PG96's actual three-field quadratic form Q and mass form M on log radius x=log(r/ell), angular parity (g cos(m phi), j sin(m phi), h cos(m phi)), j=sin(f) times phase variation. Dimensionless tau=ct_phys/ell; angular frequency omega in c/ell units. N=3 and m=2 for experiment. At infinity f,a→0 and v cos(f)/sin(f)→-N for the decaying winding background. The vacuum limiting quadratic form has derivative part g_x²+(j_x+Nj)²+h_x², angular terms (m²+N²)g²+m²j²+4Nm gj+m²h², and scalar mass r²h². Completing the square produces the total derivative N(j²)_x. The orthonormal transformation O with columns (1,1,0)/sqrt(2), (1,-1,0)/sqrt(2), (0,0,1) diagonalizes the bulk angular matrix into (N+m)²,(N-m)²,m². The first two channels are massless with radial wavenumber omega; scalar channel has q=sqrt(omega²-1). This is a winding-induced angular selection rule in this field model, not an arithmetic spectrum.

Truncate the actual coefficients at R, append exactly this vacuum continuation, and impose an inner fixed wall. For time convention exp(-i omega tau), H_i=H^(1)_{nu_i}(k_i R), F_i=H^(2)_{nu_i}(k_i R), dot denotes x derivative k_i R times argument derivative. Outgoing traction D=O diag(dot H/H) O^T+diag(0,N,0), the last term is essential because PG96 uses the unsymmetrized square (j_x+Nj)². With real symmetric FE matrices K,M, use (K-omega² M - E^T D E)U=E^T O diag(dot F-dot H F/H), E selects final three nodal components. S=diag(1/H)(O^T E U-diag(F)). For omega>1 all three open. The Hankel Wronskian yields Im(conj(H) dot H)=2/pi independent of order and wavenumber, and H dot F-dot H F=-4i/pi. Hence each coefficient is already in equal flux units, and conserved radial bilinear forms imply S†S=I and S^T=S, using conjugate and ordinary transpose Green identities respectively. This remains true even when lower-order static negative modes exist: real-frequency unitarity is not dynamical stability. Check both independently of source preparation. At any radius compare total scalar conversion P=|S_31|²+|S_32|² (sum of two separate unit incident experiments, not the probability from a single arbitrary incident state). A uniform incoherent two-channel input has mean P/2.

At fixed finite R and m≥1, if the threshold outgoing boundary problem is invertible, D has finite limit replacing scalar dot H/H by -m; all massless incident forcing remains finite. The scalar boundary value h_R converges; H_m^(1)(qR)~ -i 2^m (m-1)!/(pi(qR)^m). Thus P/q^(2m)→[pi R^m/(2^m (m-1)!)]² sum_{two incidences}|h_R(omega=1)|². For nonzero limit, flux onset P∝q^(2m)∝(omega-1)^m. This is a finite-radius conditional threshold law; the limit R→∞ may not be interchanged without separate tail estimates. It differs from the prior radial cubic law because the angular momentum order and incident states differ. Invertibility of the continuum threshold operator is not established; finite linear solves are evidence only. An experimentally falsifiable prediction in a calibrated truncated reciprocal analog is angular-channel-selective conversion at a tunable massive gap, quadratic onset in frequency detuning for m=2 if threshold coupling nonzero, and zero conversion in the vacuum control. Physical gap is c/ell, not a measured fundamental constant. External driving used for this scattering measurement, no autonomous frequency generation.

## Executed certificate and receipts

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Three complete executions of /tmp/pg126.py, /tmp/pg126_extra.py, /tmp/pg126_zero.py. Three stationary BVP solves; 72 three-column scattering systems and 3 two-column zero-threshold systems (222 RHS solutions), all assertions passed. Native N=3 lambda=.7 background, outer background wall 128, inner FE wall exp(-7); power/random control adds a scalar pinning energy .12/2 int p(r)(a-a_bg)^2 d²x as in PG96, p=(1+r²/4)^-2 and random multiplier exp(A sin x+B cos2x), A,B from uniform[-.25,.25], seed 126. This preserves the chosen background but changes the Hessian; controls are selected not fitted. Also vacuum control with rotating tangent frame and no couplings. No primes or zeta encoded.

First sweep: R=12,24 and log steps .006,.003 (three grid choices), four profiles, q=.05,.1,.2,.4, 48 solves. Maximum [relative linear residual, infinity norm unitarity error, max reciprocity error, max net boundary flux] = [2.22512886e-13,4.11780151e-13,2.55091734e-13,8.58847041e-14]. Vacuum conversion below 1e-20 for all sampled points. Native R24 dx=.003 P=[6.11823123e-5,.000683553968,.00382306514,.02996788917]; massless cross conversion around .27. Generic pinning controls produce similar P, not unique arithmetic signature. R12/R24 relative P discrepancies 124%,156%,223%,18%; mesh refinement at R24 below .181%. Thus flux conservation and discretization agreement do NOT ensure exterior-amplitude convergence.

Second sweep: hybrid mesh with inner log dx .003 to r8 and physical dr≤.035 beyond r8, native R24,48,96; q=.005,.01,.02,.05,.1,.2,.4; 21 solves. Max same four errors [6.84138214e-13,6.79726446e-13,4.77673905e-13,1.60609542e-13]. P/q^4 at R24 [11.0580,11.0175,10.8567,9.79166,6.83699,2.38984,1.17038]; R48 [3.30802,3.30867,3.31032,3.28740,2.98757,2.17095,1.19736]; R96 [3.01806,3.03608,3.10072,3.29717,2.98621,2.14765,1.19513]. Independent direct threshold boundary solves plus q=.0025 comparison on same hybrid grids, third execution:
R24 direct coefficient 11.071553637858191, q=.0025 11.068172834199741, relative .00030536;
R48 3.3077820968890808 vs 3.3078432800568933, relative .00001850;
R96 3.011875203658978 vs 3.013428454783135, relative .00051571.
Threshold linear residuals ≤1.745e-13. Finite cutoff coefficient drops by factor ~3.68 between R24 and R96; the actual infinite-plane coefficient is not established. R96 remains below the background wall; near threshold tail and finite background require independent certification. No interval error, independent replay, CI registration or laboratory verification. No unstable transient control, autonomous spectrum, RH law, or claim of novelty.

## Replay

The following consolidates the three locally executed scripts. The combined wrapper itself was not separately executed; the identical assembly and solve functions and both mesh constructions were executed.

~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit,hankel1,hankel2,h1vp,h2vp
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
N=3; lam=.7; m=2
O=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
orders=np.array([N+m,abs(N-m),m])
a0,b0=np.random.default_rng(126).uniform(-.25,.25,2)
def core():
 x=np.linspace(-9,np.log(128),1000)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(-2*a);s=np.sin(f);c=np.cos(f);k=lam*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return [l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]]
 u=x-np.log(lam**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*u));a=.7*expit(-2*u);b=-1.4*expit(2*u)*expit(-2*u)
 z=solve_bvp(fun,bc,x,np.array([f,-N*np.sin(f),a,b]),tol=1e-9,max_nodes=30000);assert z.success,z.message;return z
def form(x,bg,Y,kind):
 g,gx,j,jx,h,hx=Y;r2=np.exp(2*x)
 if kind=='vacuum':
  Q=gx*gx+(jx+N*j)**2+(m*m+N*N)*g*g+m*m*j*j+4*N*m*g*j+hx*hx+(m*m+r2)*h*h
  return Q,r2*(g*g+j*j+h*h)
 f,v,a,b=bg;s=np.sin(f);c=np.cos(f);e=np.exp(-2*a);d=jx-v*c/s*j;z=N*s*gx+m*v*j
 Q=e*(gx*gx+m*m*g*g+d*d+m*m*j*j+4*N*c*m*g*j+N*N*np.cos(2*f)*g*g-4*h*(v*gx+N*N*s*c*g+N*s*m*j)+2*h*h*(v*v+N*N*s*s))
 Q+=hx*hx+(m*m+r2)*h*h+lam/r2*(z*z+2*N*v*m*s*(gx*j+g*d)+4*c*g*N*v*z+np.cos(2*f)*g*g*N*N*v*v)
 if kind!='native':
  p=(1+r2/4)**-2
  if kind=='random':p*=np.exp(a0*np.sin(x)+b0*np.cos(2*x))
  Q+=.12*r2*p*h*h
 M=(r2*e+lam*N*N*s*s)*g*g+(r2*e+lam*v*v)*j*j+r2*h*h
 return Q,M
def assemble(sol,R,dx,kind,hybrid=False):
 if hybrid:
  x=np.unique(np.r_[np.linspace(-7,np.log(8),int(np.ceil((7+np.log(8))/dx))+1),np.log(np.linspace(8,R,int(np.ceil((R-8)/.035))+1))])
 else:
  x=np.linspace(-7,np.log(R),int(np.ceil((7+np.log(R))/dx))+1)
 n=len(x);d=np.diff(x);K=np.zeros((n-1,6,6));M=K.copy()
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;bg=sol.sol(xx);L=np.zeros((6,6,n-1))
  for k in range(3):
   L[2*k,k]=1-t;L[2*k,k+3]=t;L[2*k+1,k]=-1/d;L[2*k+1,k+3]=1/d
  q=[];mass=[]
  for k in range(6):
   a,b=form(xx,bg,L[:,k],kind);q.append(a);mass.append(b);K[:,k,k]+=d*a/2;M[:,k,k]+=d*b/2
  for i in range(6):
   for j in range(i):
    a,b=form(xx,bg,L[:,i]+L[:,j],kind);K[:,i,j]+=d*(a-q[i]-q[j])/4;M[:,i,j]+=d*(b-mass[i]-mass[j])/4;K[:,j,i]=K[:,i,j];M[:,j,i]=M[:,i,j]
 ids=3*np.arange(n-1)[:,None]+np.arange(6)[None,:]
 def mat(A):return coo_matrix((A.ravel(),(np.repeat(ids,6,axis=1).ravel(),np.tile(ids,(1,6)).ravel())),shape=(3*n,3*n)).tocsc()[3:,3:]
 return mat(K),mat(M)
def scatter(K,M,R,q):
 w=np.sqrt(1+q*q);z=R*np.array([w,w,q]);H=hankel1(orders,z);Hp=z*h1vp(orders,z);Hi=hankel2(orders,z);Hip=z*h2vp(orders,z)
 D=O@np.diag(Hp/H)@O.T+np.diag([0,N,0]);A=(K-w*w*M).astype(complex);n=K.shape[0];idx=np.arange(n-3,n);A-=coo_matrix((D.ravel(),(np.repeat(idx,3),np.tile(idx,3))),shape=A.shape).tocsc()
 b=np.zeros((n,3),complex);b[-3:]=O@np.diag(Hip-Hp/H*Hi)
 u=spsolve(A,b);res=np.linalg.norm(A@u-b)/np.linalg.norm(b)
 S=(O.T@u[-3:]-np.diag(Hi))/H[:,None]
 tr=(K-w*w*M)@u;flux=np.imag(np.sum(u[-3:].conj()*tr[-3:],axis=0));unit=np.linalg.norm(S.conj().T@S-np.eye(3),ord=np.inf);rec=np.max(abs(S-S.T));assert max(res,unit,rec,np.max(abs(flux)))<2e-7
 return S,np.array([res,unit,rec,np.max(abs(flux))])
def zero(K,M,R):
 H=hankel1(orders[:2],R);Hp=R*h1vp(orders[:2],R);Hi=hankel2(orders[:2],R);Hip=R*h2vp(orders[:2],R)
 D=O@np.diag(np.r_[Hp/H,-m])@O.T+np.diag([0,N,0]);A=(K-M).astype(complex);idx=np.arange(K.shape[0]-3,K.shape[0]);A-=coo_matrix((D.ravel(),(np.repeat(idx,3),np.tile(idx,3))),shape=A.shape).tocsc()
 b=np.zeros((K.shape[0],2),complex);b[-3:]=O[:,:2]@np.diag(Hip-Hp/H*Hi);u=spsolve(A,b);res=np.linalg.norm(A@u-b)/np.linalg.norm(b);pred=np.sum(abs(u[-1])**2)*(np.pi*R**2/4)**2
 S,e=scatter(K,M,R,.0025);val=np.sum(abs(S[2,:2])**2)/.0025**4
 print(R,pred,val,abs(val/pred-1),res);assert abs(val/pred-1)<.01 and res<1e-8
if __name__=='__main__':
 sol=core();qs=[.05,.1,.2,.4];errors=np.zeros(4);data={};count=0
 for R,dx in [(12,.006),(24,.006),(24,.003)]:
  for kind in ['vacuum','native','power','random']:
   K,M=assemble(sol,R,dx,kind);out=[]
   for q in qs:
    S,err=scatter(K,M,R,q);count+=1;errors=np.maximum(errors,err);out.append(S);P=np.sum(abs(S[2,:2])**2);print(R,dx,kind,q,'P',P,'P/q^4',P/q**4,'massless conversion',abs(S[1,0])**2,flush=True)
    if kind=='vacuum':assert P<1e-20
   data[R,dx,kind]=np.array(out)
 for kind in ['native','power','random']:
  p=lambda k:np.sum(abs(data[k][:,2,:2])**2,axis=1)
  A=p((12,.006,kind));B=p((24,.006,kind));C=p((24,.003,kind));print('CONVERGENCE',kind,'radius relative',abs(A/B-1),'mesh relative',abs(B/C-1),'lowq exponent',np.log(C[1]/C[0])/np.log(2),flush=True)
 print('count max errors',count,errors)
 sol=core();errmax=np.zeros(4);count=0
 for R in [24,48,96]:
  K,M=assemble(sol,R,.003,'native',True)
  for q in [.005,.01,.02,.05,.1,.2,.4]:
   S,e=scatter(K,M,R,q);P=np.sum(abs(S[2,:2])**2);errmax=np.maximum(errmax,e);count+=1
   print(R,q,P,P/q**4,flush=True)
 print('count',count,'errors',errmax)
 sol=core()
 for R in [24,48,96]:
  K,M=assemble(sol,R,.003,'native',True);zero(K,M,R)
~~~

RESUME HERE: manager audit angular vacuum transformation, boundary derivative term, flux normalization, finite R threshold asymptotic. Next single obligation: independently bound the actual nonradial threshold exterior correction (oscillatory massless incoming/outgoing tail and massive r^-m response); avoid another finite radius sweep. Large coefficient sensitivity despite unitarity is the principal warning. No evidence of autonomous arithmetic mode measure, no fundamental physical discovery or decisive broad falsification; no notification. Previous research/schedules preserved.
