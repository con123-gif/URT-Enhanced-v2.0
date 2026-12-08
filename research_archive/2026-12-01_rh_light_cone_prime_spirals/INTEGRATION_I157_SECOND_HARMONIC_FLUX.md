# I157 — Native second-harmonic radiation source and outward flux — 2026-12-08

WORK IN PROGRESS / manager audit pending; P1/G1 OPEN. Preflight AGENTS a45bff80, continuity 61459cfd, protocol ca67d897, BOARD M158 07e68e68b30c315020d4c9435e3f3cf3ce383f9d explicitly accepts I156 scoped invariant channel/finite-time signed density response and radiation kinematics, not a radiation law. I156 blob 658ea536659116e7e8459a05b34f07d689a9b0d5, commit 31b57685f3505cca58cb4e7e2f43e50be5d8d62b. Manuscript 0c49851f and obligations 7ff8021a inspected; recovered conversation current prompt and prior summaries used. Full historical transcripts, auxiliary files, unrelated Cathedral state/log/CI not retrieved. No literature novelty claim. No arithmetic targets or fitted coefficients.

## Physical model and derivation
I156 native common radial channel i u_t=K u+g(|u|²)u, K=-Delta/2, g(rho)=-h rho+rho^q, q=2, alternative q=3. In nondimensional units per-component mass M=320. Underlying closed equation conserves mass and energy. In the rotating frame u=e^(-i mu t)(f+epsilon v+epsilon² z+...), real stationary f, rho=f², L0=K+g(rho)-mu, L+=L0+2rho g', L=L0+rho g', C=rho g'. For real mode a, use v=a cos(omega t)+i b sin(omega t), b=-L+ a/omega, not merely its phase-projected value. L0 b=-omega a. The phase component of b parallel to f is necessary for expansion of the full field. Define A=(a-b)/2, B=(a+b)/2, so v=A exp(-i omega t)+B exp(i omega t). Taylor quadratic source is f g'[|v|²+(v+conj(v))v]+f³ g''(v+conj(v))²/2. Its coefficients S_+=f g'[AB+(A+B)A]+f³ g''(A+B)²/2 and S_-=f g'[AB+(A+B)B]+f³ g''(A+B)²/2. This derives the source from the native nonlinearity, not an assumed harmonic coupling. Constant harmonic omitted because the second-order equation is linear and time invariant in this frame.

For second harmonic z=U exp(-i nu t)+conj(V) exp(i nu t), nu=2 omega, impose a numerical exterior sink -i W z, W>=0 supported beyond .65R. The finite-domain response solves (nu-L+iW)U-CV=S_+, CU+(nu+L+iW)V=-S_-. Physical current time-average is Im(conj(U) grad U - conj(V) grad V); the minus sign is due to conjugated negative-frequency field. Radially integrate with 2pi r. With finite volume weighted coefficients, outward discrete current on face j is -2 K[j,j+1] Im(conj(U_j)U_(j+1)-conj(V_j)V_(j+1)). Global period-averaged action accounting is exactly loss=2 sum W(|U|²+|V|²)=2 Im(<U,S_+>-<V,S_->)+4 Im(<U,CV>) in weighted variables and Dirichlet exterior. This is an explicitly sourced/damped auxiliary linear problem, not a conservative autonomous time evolution; the budget includes linearized pair exchange with the background. Exterior free dispersion has k²=2(nu-|mu|) for positive frequency. For nu<|mu| both channels are evanescent. The formal physical second-harmonic current is epsilon^4 times the response current if the outgoing perturbative solution is valid; no uniform long-time expansion or Fermi golden rule claimed. No certified limiting absorption, exact continuum coupling, nonlinear decay or energy loss law.

## Executed local certificate
Four independent stationary solves, two absorber strengths at each of 2 frequencies, and equal positive-source-norm generic power and seeded random source controls: 24 sparse harmonic solves. Local container NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Stationary max normalized residual 1.415e-7, full mode residual 2.085e-9, response relative linear residual <=6.657e-13. All final programmed assertions passed, including source/sink action balance at absolute tolerance 1e-7 max(1,loss), native above-threshold face flux and absorber loss agreement, and below-threshold loss <1e-10. At native N=800,R=100, mu=-.17428746, omega=.13001629, positive harmonic flux at radii approximately 30,40,50 agrees to displayed precision, 27.2000910 and 27.4050645 for W peaks .4,.8. At N=1200,R=120 flux 27.2333700 and 27.2986585, respective variation .12% and .39% vs coarse. Fine below-threshold forced control .8 omega gives loss 4.1974e-21 / 8.3587e-21; coarse 1.2334e-16 / 2.4422e-16. This off-frequency control uses same quadratic source with imposed frequency, not an autonomous oscillation. Native h=1.2 above-threshold flux 39.0322876 / 38.8196996; q3 74.2517860 / 74.2670516 (nondimensional; different units of coefficient). Power/random controls at fine native, same norm of positive source only and Q=0, yield loss 2682.32698/.12506178 respectively; they are generic externally forced responses, not energy-matched autonomous perturbations. Source shapes strongly affect coupling. One seed. The first exploratory run used a projected b missing its phase component and gave spuriously large native flux around 201; it was discarded and full linear mode equation and action-balance assertions added, without relaxing existing tolerance. No independent solver, continuum outgoing limit, direct harmonic-resolved nonlinear trajectory, lab or CI. Finite absorber reflection, joint grid/domain change and unknown error on continuum coupling remain. No prime/zeta comparison since no arithmetic spectrum generated.

Bench discriminator: excite the native localized mode weakly, measure outer radial complex field at 2 omega independently of the density projection and compare flux/amplitude^4 with the predicted coefficient in calibrated nondimensional units; check both quadratures and phase-sensitive interference. Absorber must be calibrated independently, and distinguish background, incoming waves and transient signals. In this calculation radiation channel is nonzero for the prepared model, but not a universal arithmetic law or a proof of permanent oscillator decay.

Replay local Python (executed final version; set OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.linalg import eigh,eigh_tridiagonal
from scipy.optimize import minimize
from scipy.sparse import diags,bmat
from scipy.sparse.linalg import spsolve

def run(N,R,h=1,q=2,seed=157):
 dr=R/N;r=(np.arange(N)+.5)*dr;w=2*np.pi*r*dr;s=np.sqrt(w);M=320.;edge=np.arange(1,N)*dr
 off=-edge/(2*dr*dr*np.sqrt(r[:-1]*r[1:]));diag=np.full(N,1/dr**2);diag[-1]=(edge[-1]+2*R)/(2*r[-1]*dr**2)
 K=diags([off,diag,off],[-1,0,1],format='csc')
 def obj(y):
  norm=np.linalg.norm(y);x=np.sqrt(M)*y/norm;rho=x*x/w;g=2*(K@x+(-h*rho+rho**q)*x);H=x@(K@x)+np.sum(w*(-h*rho*rho/2+rho**(q+1)/(q+1)))
  return H,np.sqrt(M)/norm*(g-x*(x@g)/M)
 opt=minimize(obj,s*np.exp(-r*r/18),jac=True,method='L-BFGS-B',options={'maxiter':20000,'gtol':1e-10,'ftol':1e-15,'maxcor':30});x=opt.x*np.sqrt(M)/np.linalg.norm(opt.x);f=x/s;rho=f*f;g=-h*rho+rho**q;gp=-h+q*rho**(q-1);gpp=q*(q-1)*rho**(q-2);mu=x@(K@x+g*x)/M;res=np.linalg.norm(K@x+(g-mu)*x)/np.sqrt(M)
 l,U=eigh_tridiagonal(diag+g-mu,off);assert abs(l[0])<1e-5 and l[1]>0 and res<2e-6
 l=l[1:];U=U[:,1:];v=2*rho*gp;B=np.diag(l*l)+(U.T@(v[:,None]*U))*np.sqrt(l[:,None]*l[None,:]);vals,vec=eigh(B,subset_by_index=[0,0]);om=np.sqrt(vals[0]);a=U@(np.sqrt(l)*vec[:,0]);a*=np.sqrt(M)/np.linalg.norm(a);b=-(K@a+(g+2*rho*gp-mu)*a)/om; modeerr=np.linalg.norm(K@b+(g-mu)*b+om*a)/np.linalg.norm(a); assert modeerr<1e-6
 A=(a-b)/(2*s);B=(a+b)/(2*s);Sp=s*(f*gp*(A*B+(A+B)*A)+.5*f**3*gpp*(A+B)**2);Sm=s*(f*gp*(A*B+(A+B)*B)+.5*f**3*gpp*(A+B)**2)
 L=K+diags(g+rho*gp-mu);C=diags(rho*gp);rng=np.random.default_rng(seed)
 def response(nu,P,Q,absorb):
  W=absorb*np.maximum((r-.65*R)/(.35*R),0)**3;D=diags(nu+1j*W);mat=bmat([[D-L,-C],[C,D+L]],format='csc');rhs=np.r_[P,-Q];z=spsolve(mat,rhs);u,v=z[:N],z[N:];err=np.linalg.norm(mat@z-rhs)/np.linalg.norm(rhs)
  flux=-2*off*np.imag(u[:-1].conj()*u[1:]-v[:-1].conj()*v[1:]); idx=np.searchsorted(edge,[30,40,50]); loss=2*np.sum(W*(abs(u)**2+abs(v)**2));balance=2*np.imag(np.vdot(u,P)-np.vdot(v,Q))+4*np.imag(np.vdot(u,C@v)); assert abs(loss-balance)<1e-7*max(1,loss)
  return err,flux[idx],loss,balance
 print('stationary',N,R,h,q,mu,om,res,modeerr,flush=True)
 for nu in [2*om,.8*om]:
  for cap in [.4,.8]:
   e,J,loss,bal=response(nu,Sp,Sm,cap);print('native',nu,cap,e,J,loss,bal,flush=True);assert e<1e-8; assert (min(J)>1 and abs(J[-1]/loss-1)<1e-5) if nu>abs(mu) else loss<1e-10
 for label,p in [('power',s*(1+(r/3)**2)**-2),('random',s*np.exp(-r*r/70)*sum(rng.normal()*np.cos(k*r/4) for k in range(1,7)))]:
  p=p*np.linalg.norm(Sp)/np.linalg.norm(p);e,J,loss,bal=response(2*om,p,np.zeros(N),.4);print(label,e,J,loss,flush=True);assert e<1e-8
if __name__=='__main__':
 for args in [(800,100,1,2),(1200,120,1,2),(800,100,1.2,2),(800,100,1,3)]:run(*args)
~~~

RESUME HERE: independent manager audit of full-field quadratic Taylor source, phase component, conjugate current and exact discrete budget; do not promote finite absorber response to continuum radiation theorem. I107 pending. No need for further stationary common-mode sweeps as an arithmetic generator. Next distinct autonomous interacting localized oscillator model with self-generated exchange frequencies and no spectral targets; use independently chosen physical parameters, compare generic power and random controls, separate transfer itineraries from temporal frequency selection, coordinate with manager M158 and interactions lane. No old research, board, protected workflows, gates or schedules changed. No substantial fundamental discovery or broad falsification; no notification.
