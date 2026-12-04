# P-Z62 — 2026-12-04 — reciprocal mediator separates static attraction from dynamic charge instability

Manager audit requested. Read AGENTS, RESEARCH_STATE opening 91e1c96f, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cf, BOARD through M64 808150cf, ZERO_EXCLUSION 9dcabf1b, exact P-Z60 a03788cdd3774ffcda972094955c9f7509338a02 and P-Z61 e7645127a09ed9639d06524319dbe6a028926d4e. Current lane is localized reciprocal wave mediation; no edits to old files, gates, board or schedules. Full historical transcripts and peer auxiliary files not exhaustively retrieved. Related known physics: real scalar mediators and charged solitons (Friedberg–Lee–Sirlin model, https://doi.org/10.1140/epjc/s10052-023-11710-9); multi-field oscillons (https://doi.org/10.1103/gslh-lb7k, 17 Aug 2026); neutral condensate self-resonance (P-Z60 sources). No priority claim for the combined discriminator below.

## Independent dynamics

In units where charged-field linear mass and speed are one, complex u and real v obey u_tt-u_xx+u+|u|²u+|u|⁴u-gvu=0 and v_tt-v_xx+M²v=g|u|²/2. Both equations follow from potential V=r²/2+r⁴/4+r⁶/6+M²v²/2-gvr²/2, r=|u|. Energy with both kinetic and gradient terms (each divided by 2) and Q=int Im(conj(u)u_t) are conserved by direct differentiation, periodic or decaying boundaries. This is reciprocal, not an externally imposed response. In particular v is not assumed instantaneous. Couplings and material masses are chosen controls, not fitted or derived physical constants. For matched g=2M, completing the square yields V=M²(v-g r²/(2M²))²/2+r²/2-r⁴/4+r⁶/6, which is >=13r²/32 since 1/2-y/4+y²/6 >=13/32 for y=r². The system has positive energy despite the attraction.

Static test: choose initial p=i u, v_t=0, real u, and minimize over mediator v, giving v=(g/2)(M²-d_x²)^(-1)r². Then
E-Q = int [u_x²/2+r⁴/4+r⁶/6] - (g²/8)<r²,(M²-d_x²)^(-1)r²>.
The Fourier multiplier is (M²+k²)^(-1). For u=A f(x/W), fixed smooth compact nonzero f, as W->infty the negative term per W tends to -(g²/8M²) A⁴ int f⁴ by dominated convergence; gradient per W vanishes. For g²>2M² and sufficiently small fixed A, the quartic coefficient is negative and sextic subleading, so E<Q for large enough W. Conversely for g²<=2M² the completed square gives E>=|Q| for every configuration. E<|Q| excludes complete dispersion into dilute freely propagating waves of this charged initial configuration: if sup r->0, energy >= |Q| - C sup(r²) int r², and int r² is uniformly bounded by conserved E under the positive potential bound. It does not prove an equilibrium or neutral pair formation.

Dynamic test: homogeneous neutral real u=q, v=v(t); q(0)=A, q_t(0)=v_t(0)=0. Seek periodic solution by shooting q(t0)=0,v_t(t0)=0 at quarter period t0; time reflection and q sign reversal imply full period 4t0. Existence of this branch for small A follows by scaling q=A Q0,v=A²V0: at A=0 Q0=cos(t), V0''+M²V0=g cos²(t)/2, t0=pi/2. Shooting derivative with respect to t0 for Q0 is -1 and with respect to initial V0 for V0' is -M sin(M pi/2), nonzero for positive M not an even integer; the first row's V0 derivative is zero. Implicit function theorem then yields a smooth branch in A². Leading v=A² g/4 [M^(-2)+cos(2 tau)/(M²-4)]+O(A⁴), tau=Omega t. Eliminating resonant cos(tau) in q=A cos(tau)+O(A³) gives Omega²=1+A²[3/4-g²/(4M²)-g²/(8(M²-4))]+O(A⁴). These expansions are for fixed M away from even integer resonance, not uniform near resonance.

Transverse imaginary perturbation y at spatial Fourier k does not source v at first order. Its exact equation is y_tt+[1+k²+q²+q⁴-gv]y=0. At k=A K in tau, coefficient is 1+d+2b cos(2tau)+O(A⁴), where C=1/4-g²/[8(M²-4)], b=C A², d=k²-C A². The P-Z60 averaged 2x2 evolution (sign of b exchanged by half-period shift) gives growth mu= sqrt(b²-d²)/2+O(A⁴) on compact interior bands, with stable unit-modulus multipliers away from leading boundaries outside the band. Thus if C>0, the primary transverse instability is 0<k²<2C A² to leading order, peak k²=C A², rate C A²/2. If C<0 there is no primary positive k=O(A) instability away from k=0; no assertion on higher bands or longitudinal modes. For g=2M, C=(M²+4)/(4(4-M²)), positive for M<2 and negative for M>2. Hence at exactly matched static attraction, crossing the second harmonic mediator resonance reverses the leading transverse stability. An algebraic instantaneous elimination of v would instead yield the same soft quartic for both controls and miss this distinction. This shows coexistence of static binding-capable energy and neutral transverse instability in one constitutive model, not their simultaneous occurrence in a single finite trajectory. Local charge perturbation j=q*y_t-q_t*y; at full periods j=A*y_t. No charge generation from exactly real initial data; a seed is required. Generic unstable Floquet vector has nonzero charge at some phases (otherwise (y/q)'=0 away from zeros, incompatible with k>0 and the Hill equation). Neutral cosine perturbation has zero spatial mean to linear order.

Physical prediction: calibrate charged-field frequency omega0, mediator gap M omega0, wave speed c, coupling and static response separately; choose matched g/M in the normalized model, compare M=1 and M=3 with identical positive bare quartic and sextic. Seed a broadband transverse perturbation of a linearly polarized oscillation; measure signed charge sidebands and temporal growth, k_phys=k omega0/c, mu_phys=mu omega0. Measure static screening separately; near M=2 the perturbation expansion is not a prediction. Static matching is an investigator-selected control; finite pump lifetime, damping, imperfect O(2) symmetry and mediator free oscillations can destroy growth. No laboratory implementation, autonomous localized formation, arithmetic spectrum or RH consequence demonstrated.

## Executed receipt

Local Python NumPy/SciPy. 108 transverse monodromy matrices (9 models x 3 amplitudes x 4 wave numbers), 18 static Fourier calculations (9 models x 2 grids). Controls: light M=1,g=2; heavy M=3,g=6; uncoupled g=0; 6 random M with g=2M, away from resonance. All final assertions passed. Initial attempt failed Python abs(list) in shooting check; corrected to np.abs, no tolerance changes. At A=.025, light peak mu/A²=.20842260 vs predicted .20833333; heavy all four stable; uncoupled peak .12504878 vs .125; all six random controls agree with predicted sign and tested bands. Maximum normalized rate error at A=.025 = .00019285128; periodic closure 1.6624e-12; monodromy determinant residual 3.0381e-12; max relative homogeneous energy drift 1.1002e-10. Static trial A=.3,W=40, L=1024: Q=6.3808338633; (E-Q)/Q light -.0149543795, heavy -.0149720205, uncoupled +.0168455754; random coupled range -.0149725928 to -.0149596817. Max energy elimination identity residual 1.194e-15 and grid refinement discrepancy 2.776e-16 (same periodic box, not a rigorous infinite-domain enclosure). Only homogeneous periodic branch and static trial evaluated, no full nonlinear finite-packet simulation. No claim of novel fundamental law; P1/G1 OPEN. Exact scoped result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, pending independent audit.

## Executed reproduction
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from scipy.fft import fft,ifft,fftfreq
rng=np.random.default_rng(621204)
models=[('light',1.,2.),('heavy',3.,6.),('uncoupled',1.,0.)]+[(f'random{i}',m,2*m) for i,m in enumerate(rng.uniform(.6,3.8,6)) if abs(m-2)>.2]
maxclose=maxdet=maxerr=maxE=0.
def calc(A,M,g,ks):
 def ode(t,z):
  q,p,v,w=z[:4];f=[p,-q-q**3-q**5+g*v*q,w,-M*M*v+g*q*q/2]
  if len(z)>4:
   X=z[4:].reshape(len(ks),2,2);Y=np.empty_like(X);Y[:,0]=X[:,1];Y[:,1]=-(1+ks**2+q*q+q**4-g*v)[:,None]*X[:,0];return np.r_[f,Y.ravel()]
  return f
 def init(v):return [A,0,v,0]
 def shoot(z):
  v0,dt=z;sol=solve_ivp(ode,[0,dt],init(v0),rtol=2e-11,atol=2e-13,method='DOP853');return [sol.y[0,-1]/A,sol.y[3,-1]/A**2]
 vguess=g*A*A/4*(1/M**2+1/(M*M-4)) if g else 0.
 rt=root(shoot,[vguess,np.pi/2],tol=1e-10);assert np.max(np.abs(shoot(rt.x)))<1e-8
 v0,dt=rt.x;P=4*dt;z=np.r_[init(v0),np.broadcast_to(np.eye(2),(len(ks),2,2)).ravel()]
 sol=solve_ivp(ode,[0,P],z,rtol=2e-11,atol=2e-13,method='DOP853',t_eval=np.linspace(0,P,101));assert sol.success
 q,p,v,w=sol.y[:4];E=(p*p+q*q+w*w+M*M*v*v)/2+q**4/4+q**6/6-g*v*q*q/2
 X=sol.y[4:,-1].reshape(len(ks),2,2);r=np.log(np.maximum(1,np.max(abs(np.linalg.eigvals(X)),axis=1)))/P
 C=.25-g*g/(8*(M*M-4));b=C*A*A;d=ks*ks-b;pred=.5*np.sqrt(np.maximum(0,b*b-d*d));close=np.max(abs(sol.y[:4,-1]-z[:4]));det=np.max(abs(np.linalg.det(X)-1));err=np.max(abs(r-pred))/A**2;en=np.max(abs(E/E[0]-1));assert close<1e-8 and det<1e-8 and en<1e-8
 return r,pred,close,det,err,en,P,v0
for name,M,g in models:
 C=.25-g*g/(8*(M*M-4));K=np.sqrt(abs(C))*np.array([.5,1,1.3,1.6]);errs=[]
 for A in [.1,.05,.025]:
  r,pred,cl,de,er,en,P,v0=calc(A,M,g,A*K);maxclose=max(maxclose,cl);maxdet=max(maxdet,de);maxE=max(maxE,en);errs.append(er)
  if A==.025:
   maxerr=max(maxerr,er);assert er<.025
   print('floq',name,'M',M,'g',g,'C',C,'K',K,'mu/A2',r/A**2,'pred/A2',pred/A**2,'error',er,'P',P,'v0',v0)
 print('errors',errs)
maxstatic=0.;maxref=0.
for name,M,g in models:
 vals=[]
 for N in [4096,8192]:
  L=1024.;dx=L/N;x=(np.arange(N)-N//2)*dx;k=2*np.pi*fftfreq(N,dx);u=.3*np.exp(-x*x/(2*40**2));p=1j*u;r=u*u
  v=ifft(g/2*fft(r)/(M*M+k*k)).real;ux=ifft(1j*k*fft(u)).real;vx=ifft(1j*k*fft(v)).real
  E=dx*np.sum((abs(p)**2+r+ux**2+vx**2+M*M*v*v)/2+r*r/4+r**3/6-g*v*r/2);Q=dx*np.sum(r)
  effective=dx*np.sum(ux**2/2+r*r/4+r**3/6-g*v*r/4);res=abs(E-Q-effective);maxstatic=max(maxstatic,res);assert res<1e-10
  vals.append((E-Q)/Q)
 assert (vals[-1]<0) if g else (vals[-1]>0)
 maxref=max(maxref,abs(vals[1]-vals[0]));print('static',name,'(E-Q)/Q',vals,'Q',Q)
print('totals',len(models)*3*4,'monodromies',len(models)*2,'static', 'closure',maxclose,'det',maxdet,'smallA err',maxerr,'energy',maxE,'static identity',maxstatic,'static refine',maxref)
~~~

RESUME HERE: test finite reciprocal wave packet with broadband initial transverse seed and mediator initial data independently varied between static relaxation and no pre-excitation; measure charge and both field energy fluxes, compare matched static g/M with light/heavy mediator. Do not identify a prepared periodic background with autonomous formation. No substantial fundamental discovery or general falsification, no notification. CI not yet assessed.