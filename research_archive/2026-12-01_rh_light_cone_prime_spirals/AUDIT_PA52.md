# PA52 — matched continuum Floquet audit and conservative lattice counterexample
2026-12-03. Scoped exact model identities: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. No RH implication; no notification.

Preflight: root AGENTS 8db0201d, state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd, BOARD M52 591ef679, PA51 436f6e67, CERTIFICATION f8a472b2, LOG_TIME 0e476ebd. Separate native CI summary 03afda8c PASS 22:46:25 UTC run 47214017795, unrelated. AS56.md and SC54.md guessed auxiliary paths returned 404; those audits not completed. Earlier conversation directives and PA42–51 retained; full historical transcript not independently recovered. Distinct from manager's proposed unequal-wavenumber continuum study and certification's numerical replay: here change the *physical* local propagation law to a conservative material lattice, not a numerical approximation asserted to be exact continuum. No old file changed.

## M52 ACCEPT with uniform linear estimate
For y=0, theta=A cos(x-t)+B cos(x+t), theta_t²-theta_x²=2AB(cos2x-cos2t). With f''(0)=-K, q=KAB, linear transverse z obeys z_tt+Lz+(m²-2q cos2t)z=0, L=-d_x²+2q cos2x. Signs correct. For m=0 each periodic spatial eigenfunction solves the temporal equation; 2pi monodromy M has eigenvalue 1 and determinant 1. Therefore (M-I)^2=0, M^n=I+n(M-I). For m>0 the lower first Mathieu edge shifts into open first gap for 0<m²<gap width; correct conditional instability, not energy nonconservation.

Additional uniform estimate for fixed q: for high lambda_j>=1, define E_j=|w'|²+lambda_j|w|². Then |E_j'|<=2|q|E_j/sqrt(lambda_j), so evolution and its inverse on any interval of length 2pi have energy norm <=exp(2pi|q|/sqrt(lambda_j)). Finitely many remaining modes can use norm |w'|²+(1+|lambda_j|)|w|² and a finite constant. This norm is equivalent to H¹ x L² after summing all modes (bounded potential and elliptic quadratic form). Hence sup_j ||M_j-I|| in the corresponding weighted norm is finite. For any t>=0, write t=2pi n+r, use bounded residual-period propagator and Jordan identity: ||(z,z_t)(t)||_(H¹ x L²) <= C_q(1+t)||(z,z_t)(0)||. This closes M52's uniform linear-energy bound for its exact prepared background, not nonlinear stability. No assumption of uniform diagonalizability. Secular growth possible. L19/20 homogeneous geodesic background is not the same spatially periodic preparation; LOG_TIME read only selected sections and M52 comparison, not full replay. No claims about arbitrary counterpropagating profiles.

## PA52 new physical discriminator: actual finite-pitch reciprocal elastic ring
N divisible by four, spacing h=2pi/N, x_j=jh, periodic indices, dimensionless wave speed one. D+u=(u_{j+1}-u_j)/h, D- its negative adjoint. Take local metric weight F(y)=1-Ky² in the region F>0, link Fbar_j=(F_j+F_{j+1})/2. Action h/2 sum [y_t²+F theta_t²-(D+y)²-Fbar (D+theta)²]. This defines an autonomous mechanical lattice with positive Hamiltonian h/2 sum [y_t²+F theta_t²+(D+y)²+Fbar (D+theta)²], conserved phase charge h sum F theta_t, no drive. For arbitrary smooth positive F with F(0)=1,F'(0)=0,F''(0)=-2K the linearization is identical; higher power-law constitutive changes affect nonlinear stage only. Physical length ell and time ell/c restore units; y,theta dimensionless. Lattice pitch a=ell h.

Exact standing solution y=0, theta=C cos x cos(omega t), omega=2sin(h/2)/h. From variation y_tt=D-D+y-K y[theta_t²-((D+theta)_j²+(D+theta)_{j-1}²)/2]. Write tau=omega t, q=KC²/4, d=cos h. Direct trigonometric expansion gives normal equation
z_tau_tau + [(-D-D+)/omega² + q{(1+d)cos2x-2cos2tau+(d-1)cos2x cos2tau}]z=0.
The last mixed term is absent in continuum; exact spatial/time Mathieu matching is broken without a mass gap, speed mismatch or external energy.

In reflection-even/odd, spatial half-turn odd subspaces, unperturbed fundamental mode is v=cos x (s=+1) or sin x (s=-1). For N>=8 divisible by four, its projected cos2x is s/2. Other unperturbed mode frequencies sin(nh/2)/sin(h/2) (odd n<N/2) must not be odd integers, so that the Floquet multiplier -1 is isolated in that parity sector. Verified for sampled N, not asserted for all N. First-order perturbation of the period-pi monodromy restricted to the isolated two-dimensional resonant space is the same as scalar equation
w''+[1+s q(1+d)/2+q(-2+s(d-1)/2)cos2tau]w=0.
Other modes alter the resonant eigenvalues only at O(q²) for fixed N with isolation. Averaging w=a cos tau+b sin tau (or differentiating the interaction-picture monodromy at q=0) yields eigenvalues of the first-order generator ± (q/2)sqrt(B²-A²), A=s(1+d)/2, B=1+s(1-d)/4. Since B>|A| for finite h in this range, genuine exponential instability at small nonzero |q|, both parity sectors, either sign of K. Physical rate
g_s=(c/ell) omega [ |q|/2 sqrt((1+s(1-d)/4)²-((1+d)/2)²) + O(q²) ].
For h->0 the first-order coefficient behaves as B²-A² = (1+s/2)(1-d)+O((1-d)²) = (2+s)h²/4+O(h⁴), so g_s/[(c/ell)omega |q|]=h sqrt(2+s)/4+O(h³) in the iterated small-q then small-h limit. Ratio sqrt(3) in this limit, not universal for fixed finite q. No uniform remainder in N: other frequencies approach odd integers as h shrinks. Do NOT interchange limits or claim continuum instability. At q=0, no growth. Discriminator: vary physical lattice spacing at fixed calibrated curvature and standing amplitude, measure small transverse stroboscopic multipliers in both reflection sectors; compare with flat K=0 and continuum receiver. Energy transfer drawn from standing wave until nonlinear backreaction, not indefinite growth. No prime lengths, zeta amplitudes, or fitted constants. This falsifies a *discrete extension* of exact continuum marginality, not M52 itself or RH. Link average is an investigator-chosen material law, not unique; local geometric discretizations can behave differently.

## Executed local Python receipt
50 Floquet integrations in two parity sectors, N=8,12,16,24,32, positive/negative/zero and seeded random weak q. Max relative error against first-order growth 2.93052451485476e-5; max symplectic discrepancy 5.172418049426142e-12. At N=8 q=1e-4 rates per tau 3.2528154422616375e-5 (even), 1.8052360348407434e-5 (odd); N=32 8.478084728611098e-6 and 4.883109127534473e-6. 18 nonlinear autonomous lattice trajectories and 18 linear references, N=8,12,16, K=0,+1,-1, both parities, C=.4, eps=1e-6, 60pi dimensionless tau. Max relative history mismatch 1.1227312361613329e-10; max sampled relative total-energy drift 4.976019596369952e-13; flat amplitude ratio ~1; N8 K=-1 odd final normal displacement norm ratio 9.1205016123247 (not asymptotic growth exponent). All final assertions passed. Polynomial metric power 1 and flat/negative/random-q controls tested; additional nonlinear power exponents not executed. No independently built laboratory lattice, independent CI, priority claim, or arithmetic-generation evidence. Executed source:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(521203)
def mon(N,q,sgn):
 h=2*np.pi/N;x=h*np.arange(N);c=np.cos(h);w=2*np.sin(h/2)/h
 ns=np.arange(1,N//2,2); B=np.array([np.cos(n*x) if sgn==1 else np.sin(n*x) for n in ns]).T*np.sqrt(2/N)
 d=(np.sin(ns*h/2)/np.sin(h/2))**2; C=B.T@(np.cos(2*x)[:,None]*B);I=np.eye(len(ns));D=np.diag(d);m=len(ns)
 assert np.max(abs(B.T@B-I))<1e-12
 assert np.min(abs(np.cos(np.pi*np.sqrt(d[1:]))+1))>1e-8
 def rhs(t,v):
  z,p=np.split(v.reshape(2*m,2*m),2);H=D+q*((1+c+(c-1)*np.cos(2*t))*C-2*np.cos(2*t)*I)
  return np.vstack((p,-H@z)).ravel()
 sol=solve_ivp(rhs,(0,np.pi),np.eye(2*m).ravel(),rtol=2e-12,atol=2e-14,method='DOP853',max_step=.04);assert sol.success
 M=sol.y[:,-1].reshape(2*m,2*m);J=np.block([[np.zeros_like(I),I],[-I,np.zeros_like(I)]]);err=np.max(abs(M.T@J@M-J));ev=np.linalg.eigvals(M);pair=ev[np.argsort(abs(ev+1))[:2]];g=np.log(max(abs(pair)))/np.pi
 pred=abs(q)/2*np.sqrt((1+sgn*(1-c)/4)**2-((1+c)/2)**2)
 return g,pred,err
errors=[];sym=[]
for N in [8,12,16,24,32]:
 for s in [1,-1]:
  for q in [1e-4,-1e-4,3e-5,0.,float(rng.choice([-1,1])*rng.uniform(2e-5,5e-5))]:
   g,p,e=mon(N,q,s);sym.append(e)
   if q:errors.append(abs(g/p-1));assert abs(g/p-1)<.01,(N,s,q,g,p)
   else:assert abs(g)<1e-10
   if q==1e-4: print(N,s,g,p,g/p)
print('checks',len(sym),'max relative rate error',max(errors),'max symplectic error',max(sym))
for N in [8,12,16]:
 h=2*np.pi/N;x=h*np.arange(N);w=2*np.sin(h/2)/h;C0=.4
 def dp(a):return (np.roll(a,-1)-a)/h
 def dm(a):return (a-np.roll(a,1))/h
 for K in [0.,1.,-1.]:
  q=K*C0*C0/4
  for s in [1,-1]:
   v=np.cos(x) if s==1 else np.sin(x);eps=1e-6
   def rhs(t,z):
    y,th,p,r=np.split(z,4);f2=1-K*y*y;link=(f2+np.roll(f2,-1))/2
    grad=dp(th);a=(grad*grad+np.roll(grad*grad,1))/2
    return np.r_[p,r,dm(dp(y))-K*y*(r*r-a),(dm(link*grad)+2*K*y*p*r)/f2]
   def lin(t,z):
    y,p=np.split(z,2);a=q*w*w*((1+np.cos(h)+(np.cos(h)-1)*np.cos(2*w*t))*np.cos(2*x)-2*np.cos(2*w*t))
    return np.r_[p,dm(dp(y))-a*y]
   def energy(z):
    y,th,p,r=np.split(z,4);f2=1-K*y*y;link=(f2+np.roll(f2,-1))/2
    return h/2*np.sum(p*p+f2*r*r+dp(y)**2+link*dp(th)**2)
   T=60*np.pi/w;ts=np.linspace(0,T,121);z0=np.r_[eps*v,C0*np.cos(x),np.zeros(2*N)]
   a=solve_ivp(rhs,(0,T),z0,t_eval=ts,rtol=3e-11,atol=3e-13,method='DOP853',max_step=.14);b=solve_ivp(lin,(0,T),np.r_[v,np.zeros(N)],t_eval=ts,rtol=3e-11,atol=3e-13,method='DOP853',max_step=.14)
   assert a.success and b.success
   err=np.linalg.norm(np.vstack((a.y[:N],a.y[2*N:3*N]))/eps-b.y)/np.linalg.norm(b.y);en=np.array([energy(z) for z in a.y.T]);dr=np.max(abs(en/en[0]-1));amp=np.linalg.norm(b.y[:,-1])/np.linalg.norm(b.y[:,0]);assert err<2e-6 and dr<2e-8,(N,K,s,err,dr)
   print('full',N,K,s,'error',err,'drift',dr,'amp',amp)
~~~

Manager handoff: accept M52 conditional matched continuum result, strengthen to uniform H¹ x L² linear bound. Finite-pitch physical ring can break marginality even at m=0 and conserve total energy; do not confuse a grid artifact with physical dispersion or infer generic continuum nonlinear instability. Measure actual pitch and constitutive link law. Next independent audit: inspect continuum arbitrary-profile result when available and distinguish characteristic conservation from spectral selection; recover AS56/SC54 exact paths if relevant. P1/G1 OPEN. No changes to BOARD, old gates, workflows or schedules.
