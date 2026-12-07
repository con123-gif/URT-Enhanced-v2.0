# I142 — higher-order radiation at the fixed dark frequency (2026-12-07)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic mechanism and algebraic single-harmonic counterexample; author-only interval and numerical calculations, manager audit pending. P1/G1 OPEN. M143 BOARD blob 400043ea264efc11fe8670a5c1008d25c254986d accepts I141 (314a69a2aa70a7f98ea36261c12678421af30600, commit 5803bb2109b29584ac864e7af5e4c9238b0ebbf3) only within stated weak-continuation and first-order limits, asks higher-order dark radiation. I138–I140 finite bandwidth/finite-window obstructions reviewed via manuscript; distinct from this high-frequency, one-open-channel case. Root AGENTS a45bff80, continuity 61459cfd, current conversation, board, I141, manuscript and obligation ledger read; historical and auxiliary/old Cathedral state/log/protocol retrieval incomplete in this run; no priority claim. Prior records preserved, no old paths, protected workflows, physical gates or schedules touched. No current CI replay checked.

## Exact higher-order discriminator

I141 half-line hopping J=1, receiver detuning d=2/5, static contact g=29/20, E_b=q+1/q>2, q=2/(d+sqrt(d²+4(g²-1))), b0²=(1-q²)/(1+(g²-1)q²). Prescribed real odd-harmonic modulation g+eps f(Ot), O=2(E_b-d), exactly the static first-order dark frequency, only sideband n=-1 in (-2,2), all others exterior. No zeta amplitudes, primes or golden frequencies input. Time unit inverse hopping frequency; dimensionless eps is a hopping modulation in units J. Unitary action conserved in actual prescribed real-time dynamics; drive can supply work. This is not an autonomous Hamiltonian or measured decay curve.

Let F be convolution by Fourier coefficients f_n (bounded real multiplication on periodic functions; f has only odd n), G=gI+eps F, E_n=lambda+n O. Eliminate the semi-infinite bulk in each channel with m_n=m(E_n), m(z)=(z-sqrt(z²-4))/2. For n=-1 use the outgoing analytic continuation agreeing with (E-i sqrt(4-E²))/2 on the real band interior, exterior channels use decaying root. Receiver Fourier equation A(lambda,eps)u=0, A=diag(E_n-d)-G diag(m_n) G. Normalize u_0=1. With R excluding n=0, solve u_R=-A_RR^-1 A_R0. At eps=0 the R diagonal is nonzero (no other static bound state and open imaginary part nonzero), grows like n O, inverse bounded; analytic bounded perturbation near E_b gives inverse and analytic scalar Schur function S=(Au)_0. S_lambda(E_b,0)=a'_0=b0^-2>0. Therefore analytic outgoing pole lambda(eps) exists uniquely near E_b by implicit function theorem. This also applies for any bounded odd-harmonic waveform (no need finite Fourier support for this local analytic operator argument). A real square-summable Floquet mode near E_b must have zero open bulk tail, hence zero open injection j=(G u)_(-1); it satisfies the same outgoing equation. u0 cannot be zero there, by R invertibility. Pole not on real axis excludes such an eigenstate near E_b, but not remote branches.

At real lambda, u^* A u=S, since R residual zero; Im S= -Im m_-1 |j|² exactly, nonnegative. Translation by pi in phase maps eps to -eps, giving even S/lambda and odd j. Real-axis root ell(eps) of Re S=0 exists analytically and ell=E_b+l2 eps²+O(eps^4). For m,a evaluated at E_b define a_n=E_n-d-g²m_n, m'_n=m_n²/(m_n²-1), a'_n=1-g²m'_n, B=-g(F M+M F), C=-F M F, B'=-g(F M'+M' F), M=diag m_n. Write u=e0+eps u1+eps² u2+eps³ u3+..., (uk)_0=0. For n in R, componentwise division by a_n:
u1=-B e0/a;
l2=-(B u1+C e0)_0/a'_0;
u2=-(B u1+C e0)/a;
u3=-(B u2+C u1+l2(a' u1+B' e0))/a.
At order one j1=g(u1)_-1+(F e0)_-1=0 by dark frequency; at order three j3=g(u3)_-1+(F u2)_-1. l2 real since first-order injection zero, as also follows from Im S identity. Thus Im S(ell,eps)=-Im m_-1 |j3|² eps^6+O(eps^8). Local analytic pole and positive derivative imply
 Gamma=-2 Im lambda(eps)=[-2 Im m_-1 b0² |j3|²] eps^6+O(eps^8).
Indeed lambda-ell=-i Im S(ell,eps)/S_lambda(ell,eps)+O((Im S)^2); derivative tends to a'_0 and changes O(eps²). Gamma is outgoing pole linewidth, not a theorem of exponential time-domain survival or irreversible energy loss. I141 first-order bounded leakage and this nonzero sixth-order linewidth are consistent. For single cosine f=cos theta, finite paths of at most 3 nearest harmonic steps make j3 an explicit algebraic expression with indices -3..3; interval enclosure below excludes zero. Consequently at this exact rational material example, fixed static dark drive frequency does NOT support a localized Floquet eigenbranch near E_b for sufficiently small nonzero eps. Does not exclude amplitude-dependent retuning, other waveforms satisfying j3=0, or autonomous feedback. No broad RH falsification. Physical prediction: calibrate static E_b,d,g,J, hold drive at 2(E_b-d), measure outgoing spectral linewidth versus modulation amplitude, compare to ordinary detuned quadratic linewidth; sixth-power scaling with material-dependent prefactor. The prepared bare state's transient radiation can mask linewidth; spectral injection/long-time spectroscopy rather than total initial transient required. Detector resolution, other loss channels, finite sample and drive noise can overwhelm tiny linewidth. No laboratory test.

## Executed calculations

Local container Python NumPy/SciPy and mpmath interval. Exact rational g,d and unit cosine interval at 40 decimal digits, j3 real in [0.00012370996193515206228551945594872173580779855,0.000123709961935152062285519455948721736617188543], imaginary in [0.000602869579699324054205512516906081036955594474,0.000602869579699324054205512516906081037912939164]; assert positive lower imaginary bound passed. l2=-.008518639691660981426889907322176769302... with imaginary enclosure containing 0. Interval arithmetic conditional on library correct outward rounding; not formal proof assistant verification. No truncation error in this order for single cosine, because paths have finite length.

Real Schur root and exact outgoing injection flux at eps=.2,.1,.05, with harmonic cutoffs 34 and 46 (24 solves; no real-time integration), 4 controls matched cosine coefficient norm, single, six odd terms of phase-shifted tanh(.8 sin theta), inverse-square harmonic amplitudes, one seeded random profile. Static eps=0 no injection. E_b=2.0569757996064935, O=3.313951599212987, b0=.47423560972611173. Rows: l2, j3, predicted Gamma/eps^6, measured on-shell proxy 2 b0² Im S/(eps^6 coefficient) at three eps:
single -.00411496319273478, .00004153347140723905+.00020240299212007803i, 1.4936318770904605e-8, 1.007259744 1.001812351 1.000452927
tanh-truncated -.0041073280839233305, .00003719025245848889+.0001812374001077802i, 1.1975822872442834e-8, 1.008030848 1.002004596 1.000500954
power -.00406244136219601, .000050039091031698225+.0002438530034842948i, 2.1680332333335803e-8, 1.005906250 1.001474784 1.000368585
random -.0027020144954187655, -.00004132325286539801-.0002013785445979689i, 1.4785503301601661e-8, 1.002522263 1.000630191 1.000157525.
Max injection amplitude scaled discrepancy .004050242, max relative flux proxy discrepancy .008030848; roots and order coefficients agreed within stated 1e-12 cutoff assertions (not certified infinite-harmonic errors). Initial attempt to compute tiny imaginary pole directly in double precision failed one assertion (tanh eps=.1 ratio 1.42159, absolute residual ~1.12e-14); switched to mathematically exact real-axis flux identity, no claim of direct measured complex pole. Final assertions passed. No independent solver, lab, CI, actual temporal decay measurement, or infinite-harmonic tanh replay; selected material parameters and one seed. No arbitrary fit: eps and waveform selected as controls.

Executed interval replay (Python):
~~~python
from mpmath import iv
iv.dps=40
x=iv.mpf; g=x(29)/20;d=x(2)/5
q=2/(d+iv.sqrt(d*d+4*(g*g-1)));E=q+1/q;O=2*(E-d)
n=range(-3,4); m={};mp={};a={};ap={}
for k in n:
 e=E+k*O
 m[k]=(e-iv.j*iv.sqrt(4-e*e))/2 if k==-1 else 2/(e+(1 if k>=0 else -1)*iv.sqrt(e*e-4))
 mp[k]=m[k]*m[k]/(m[k]*m[k]-1);a[k]=e-d-g*g*m[k];ap[k]=1-g*g*mp[k]
F=lambda i,j:x(1)/2 if abs(i-j)==1 else x(0)
B=lambda i,j:-g*F(i,j)*(m[i]+m[j])
Bp=lambda i,j:-g*F(i,j)*(mp[i]+mp[j])
C=lambda i,j:-sum(F(i,k)*m[k]*F(k,j) for k in n)
u1={k:-B(k,0)/a[k] if k else x(0) for k in n}
l2=-(sum(B(0,k)*u1[k] for k in n)+C(0,0))/ap[0]
u2={k:-(sum(B(k,j)*u1[j] for j in n)+C(k,0))/a[k] if k else x(0) for k in n}
u3=-(sum(B(-1,k)*u2[k]+C(-1,k)*u1[k] for k in n)+l2*(ap[-1]*u1[-1]+Bp(-1,0)))/a[-1]
j3=g*u3+sum(F(-1,k)*u2[k] for k in n)
print('lambda2',l2,'j3',j3)
assert j3.imag.a>0
~~~

Executed real-axis replay (local Python; redundant unused complex-root helper omitted):
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import solve
d=.4;g=1.45;A=.8
q=2/(d+np.sqrt(d*d+4*(g*g-1))); Eb=q+1/q; b0=np.sqrt((1-q*q)/(1+(g*g-1)*q*q)); O=2*(Eb-d)
h=np.arange(1,12,2);z=(np.arange(100000)+.5)*np.pi;D=np.hypot(z,A);r=A*A/(D+z)**2
c=np.array([np.sum(2*A*(1-r)*r**k/(z*D)) for k in range(len(h))]);rng=np.random.default_rng(142);p=h.astype(float)**-2;p*=np.linalg.norm(c)/np.linalg.norm(p);rr=rng.normal(size=len(h))/h**2;rr*=np.linalg.norm(c)/np.linalg.norm(rr);single=np.r_[np.linalg.norm(c),np.zeros(len(h)-1)]
c=c*(-1.)**np.arange(len(h))
def run(c,O,M):
 n=np.arange(-M,M+1); k=M; j=M-1; R=n!=0;E=Eb+n*O;op=abs(E)<2;assert op.sum()==1 and op[j]
 F=np.zeros((len(n),len(n)))
 for H,C in zip(h,c): F+=C/2*(np.abs(n[:,None]-n[None,:])==H)
 def surface(x):
  out=np.empty(len(x),complex);out[op]=(x[op]-1j*np.sqrt(4-x[op]**2))/2;out[~op]=2/(x[~op]+np.sign(E[~op])*np.sqrt(x[~op]**2-4));return out
 m=surface(E);mp=m*m/(m*m-1);a=E-d-g*g*m;ap=1-g*g*mp
 B=-g*(F*m[None,:]+m[:,None]*F);Bp=-g*(F*mp[None,:]+mp[:,None]*F);C=-(F*m[None,:])@F
 u1=np.zeros(len(n),complex);u1[R]=-B[R,k]/a[R];l2=-(B[k]@u1+C[k,k])/ap[k];assert abs(l2.imag)<1e-12
 u2=np.zeros_like(u1);u2[R]=-(B@u1+C[:,k])[R]/a[R]
 u3=np.zeros_like(u1);u3[R]=-(B@u2+C@u1+l2*(ap*u1+Bp[:,k]))[R]/a[R]
 j1=g*u1[j]+F[j,k];j3=g*u3[j]+F[j]@u2;rate=-2*m[j].imag*b0*b0*abs(j3)**2
 def pole(eps):
  G=g*np.eye(len(n))+eps*F
  def calc(lam):
   en=lam+n*O;mt=surface(en); H=np.diag(en-d)-(G*mt[None,:])@G
   u=np.ones(len(n),complex);u[R]=solve(H[np.ix_(R,R)],-H[R,k]);return H[k]@u,u
  lam=brentq(lambda x:calc(x)[0].real,Eb-.02,Eb+.02,xtol=5e-15);res,u=calc(lam);inj=(G@u)[j];mt=surface(lam+n*O);flux=-mt[j].imag*abs(inj)**2; assert abs(res.real)<2e-12
  assert abs(res.imag-flux)<1e-15
  return lam,inj,flux
 assert abs(j1)<1e-12
 return l2,j3,rate,pole
for name,cc in [('single',single),('tanh',c),('power',p),('random',rr)]:
 a,b,rate,fun=run(cc,O,34);aa,bb,rate2,fn=run(cc,O,46);assert abs(a-aa)<1e-12 and abs(b-bb)<1e-12
 print(name,'shift',a,'j3',b,'Gamma6',rate,'refine',abs(rate-rate2))
 assert rate>1e-10
 for eps in [.2,.1,.05]:
  lam,j,res=fun(eps);lam2,jj,res2=fn(eps);rat=2*b0*b0*res/(eps**6*rate);jr=abs(j)/(eps**3*abs(b));print('eps',eps,'real Schur root',lam,'width ratio',rat,'flux amp ratio',jr,'shift ratio',(lam.real-Eb)/(eps**2*a.real),'flux',res,'refine',abs(lam-lam2));assert abs(lam-lam2)<1e-12 and abs(rat-1)<.15 and abs(jr-1)<.1
print('Eb O b0',Eb,O,b0)
~~~

RESUME HERE: manager audit analytic operator elimination, exact positive flux identity, order-six pole width, interval single-cosine certificate, and distinction between flux proxy and direct complex-pole solve. Next if assigned: whether amplitude-dependent detuning can restore exact open-channel cancellation without external tuning, or retire this material-specific mechanism and pivot to independent scale dynamics. I107 pending. No fundamental discovery, no arithmetic emergence or decisive broad falsification. No notification.
