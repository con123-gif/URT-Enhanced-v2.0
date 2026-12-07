# PA149 — finite-energy gravitational bending retains logarithmic phase in its frozen angle (2026-12-07)

Manager handoff; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped linear theorem. P1/G1 OPEN. Read root AGENTS a45bff80, continuity 61459cfd, BOARD 60453fca (M148/M149), AUDIT e667c91f, MANUSCRIPT ec88ea55, PA148 commit aaf8085670ba5c8babd8def010bd222291a3f78c, current conversation. M148 symmetric log chirp and M149 longitudinal cutoff are prior results; PA148 mass dependence is prior. This is a distinct transverse scattering observable, not another longitudinal threshold sweep or manager's planned triangular configuration. Full historical conversations, auxiliary files, old Cathedral state/log/CI not exhaustively retrieved; independent redirected project. No literature novelty claim, no edits to other lanes or protected workflows/gates/schedules.

## M149 adversarial audit: ACCEPT scoped linear result

Longitudinal Hessian along normalized tangent (1,-2,1)/sqrt(6) receives only the two equal nearest-neighbor distances, giving 3p(p+1)2^((p+2)/2). Constraining sphere adds pU, and division by 2U gives k=p/2+3p(p+1)/(2+2^-p). Eliminating radial speed gives f=U/(U+E exp(p z)), coefficient of first derivative 1-p f/2. Substitution y=(E/U)exp(p z), l=y^a F(-y), a=lambda/p, gives the hypergeometric equation quoted by M149; with positive a the Euler beta integral conditions hold and t^-a is an integrable dominating bound. The saturation coefficient is correct for the matched growing branch, not a generic slope at finite initial e. No extension to a nonlinear saturation law or to general initial data. Manager's physical and numerical receipts not independently replayed; the independent experiment below addresses bending instead.

## New linear prediction: logarithmic phase survives in the asymptotic *direction*

Use M148 reflection-symmetric three equal masses with pair potential -g_p/r^p, separate physical units for each p, G/m or g_p normalized to 1 and initial mass-weighted radius 1. In dimensional units e=E R0^p/U0 where U0 includes the dimensionful interaction strength in the mass-weighted coordinates; equivalently e=E/|V_collinear(R0)|. e>0 is independently prepared conserved relative energy. z=log(R/R0) is measured radius, not a postulated clock. At fixed p in (2/3,2) with positive w², define

d=1-p/2, k=p(4-2^-p)/(2(2+2^-p)), w=sqrt(k-d²/4).
f=1/(1+e exp(p z)).
Linear signed bending satisfies theta''+(1-p f/2)theta'+k f theta=0.

This follows from the M148 conserved radial/angular equations, with positive bending stiffness k (opposite sign to longitudinal defect). Put y=e exp(p z), a=(-d/2+i w)/p, b=a+1/p, c=2a+1/2+1/p. Then

g(y)=y^a F(a,b;c;-y), F=2F1.
S=lim_(y->infty) g(y)=Gamma(c)Gamma(b-a)/(Gamma(b)Gamma(c-a)).

Proof: choose real log y for y>0, analytic hypergeometric branch on negative argument, never cross its positive-real cut. Substitution gives the same hypergeometric equation as M149 with complex characteristic exponent. Re b=1/4+1/(2p)>0, Re(c-b)=3/4-1/(2p)>0, b-a=1/p>0. Euler beta integral for g has factor (y/(1+yt))^a=(t+1/y)^(-a). Since Re a<0, for y>=1 this is bounded in modulus by 2^(-Re a); the beta weight is absolutely integrable. Dominated convergence yields S, nonzero since gamma has no zeros and its arguments here avoid poles. Real/imaginary components of g are independent by their small-y oscillatory powers and Wronskian uniqueness. In particular g(e) cannot vanish and Im r cannot vanish, where r=p e g'(e)/g(e). For real initial theta0,u0 (u0=dtheta/dz), the exact linear solution is theta=Re[C g(y)/g(e)],

C=theta0+i(theta0 Re r-u0)/Im r.
theta_infty=Re[C S e^(-a)/F(a,b;c;-e)].

As e->0 with fixed initial theta0,u0, C=C0+O(e), C0=theta0-i(u0+d theta0/2)/w. Thus, for nonzero initial perturbation,

theta_infty/e^(d/(2p)) = Re[C0 S exp(-i(w/p) log e)] + O(e).

This is an infinite sequence of alternating *energy-domain* signs, not an infinite temporal oscillation at positive energy. With fixed nonzero C0, continuity and opposite signs at successive asymptotic extrema imply zeros between them; not a claim about exact zero spacing for finite e. The asymptotic energy reduction factor for sign reversal is exp(-pi p/w). For Newtonian p=1, w=sqrt(255)/20, factor .019551891120059926, amplitude exponent 1/4 in e. Both change under inverse-power controls. The quarter exponent is ordinary Newtonian shape damping, not RH's half-plane threshold. At fixed positive E the ultimate angle freezes, but varying independently prepared E scans the remnant of the log chirp. The observable is an asymptotic direction relative to the original symmetry axis (or a sufficiently late finite-radius measurement), not a clock Fourier spectrum. No arithmetic entered the equations.

Scope: linear variation on the symmetric invariant submanifold; e->0 asymptotic taken for the linear coefficient, not an assertion of uniform nonlinear validity at fixed perturbation or in unrestricted planar three-body dynamics. Longitudinal instability from M149 remains. To measure, vary energy by independently calibrated radial launch speed while holding initial shape and dimensionless slope fixed; measure late signed bending and normalized amplitude versus log e. Compare different pair laws and randomized initial phases; do not infer universal criticality from the quarter exponent or log periodicity. Point particles, selected power laws, energy preparation and exact symmetry, no prime or zeta generation.

## Executed numerical certificate

Container /tmp/pa149.py (NumPy, SciPy DOP853/RK45, mpmath 40 digits). 18 profiles (12 deterministic p=.75,1,1.5 and e=1e-2..1e-8; six seeded random Newtonian energies and initial phases), each one linear scale ODE and two nonlinear symmetric scale ODEs to y=1e8; 6 independent physical-time mass-weighted Cartesian integrations to y=1e4. Five exact linear energy-ratio evaluations. All final assertions passed. Max linear finite-y discrepancy from asymptotic angle normalized by |C S/g(e)|: 8.9667754666e-6; nonlinear 9.0044045380e-6; refinement 1.4775877181e-9. Direct physical-time energy discrepancy normalized by U0: 5.4327285325e-13; max physical angle discrepancy against finite-y linear prediction normalized by same scale: 3.7565829493e-6. Newtonian energy ratios from e0=1e-5 give scaled angles [-5.73360232754e-5,+5.73361528713e-5,-5.73361554052e-5,+5.73361554547e-5,-5.73361554557e-5]. Initial physical endpoint test wrongly compared y=1e4 with infinity (failed at p=1.5); corrected to exact finite-y prediction, with stricter 2e-5 threshold, retaining the separate y=1e8 asymptotic test. Not a failed physics prediction concealed by tolerance relaxation. Scale ODE enforces energy, hence independent conservation is checked only in Cartesian experiment. No independent CI/lab or interval bounds. Large radii and small energy are idealizations. One seed; not a distribution claim.

Replay (equivalent formatting of executed code):

~~~python
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp
mp.mp.dps=40
rng=np.random.default_rng(149)
def pars(p):
 d=1-p/2; k=p*(4-2**(-p))/(2*(2+2**(-p))); w=np.sqrt(k-d*d/4); a=(-d/2+1j*w)/p; b=a+1/p; c=2*a+.5+1/p
 return d,k,w,a,b,c
def coeff(p,e,theta,u):
 d,k,w,a,b,c=pars(p); F=mp.hyp2f1(a,b,c,-e); r=complex(p*(a-e*a*b/c*mp.hyp2f1(a+1,b+1,c+1,-e)/F)); C=theta+1j*(theta*r.real-u)/r.imag; S=mp.gamma(c)*mp.gamma(b-a)/(mp.gamma(b)*mp.gamma(c-a)); Z=complex(S*mp.power(e,-a)/F)
 return C,Z,complex(S)
def U(th,p):
 c=np.cos(th);s=np.sin(th);h=c*c+3*s*s;A=2**(-p/2)*c**(-p);B=2*2**(p/2)*h**(-p/2)
 return A+B,p*A*np.tan(th)-2*p*B*s*c/h
maxlin=maxnon=maxcons=maxref=0.
profiles=[(p,e,1e-4,-(1-p/2)/2*1e-4) for p in [.75,1,1.5] for e in [1e-2,1e-4,1e-6,1e-8]]
profiles += [(1,10**rng.uniform(-8,-2),1e-4*rng.uniform(-1,1),1e-4*rng.uniform(-1,1)) for _ in range(6)]
for p,e,th,u in profiles:
 d,k,w,a,b,c=pars(p); C,Z,S=coeff(p,e,th,u);pred=(C*Z).real;scale=abs(C*Z);zmax=np.log(1e8/e)/p;U0=U(0,p)[0]; E=e*U0
 def linear(z,h):
  f=1/(1+e*np.exp(p*z));return [h[1],-k*f*h[0]-(1-p*f/2)*h[1]]
 def nonlinear(z,h):
  V,Vp=U(h[0],p);D=V+E*np.exp(p*z);return [h[1],(1+h[1]**2)*(Vp/(2*D)-(1-p*V/(2*D))*h[1])]
 l=solve_ivp(linear,[0,zmax],[th,u],method='DOP853',rtol=2e-12,atol=2e-16,max_step=.2);assert l.success
 n=solve_ivp(nonlinear,[0,zmax],[th,u],method='DOP853',rtol=2e-12,atol=2e-16,max_step=.2);assert n.success
 nr=solve_ivp(nonlinear,[0,zmax],[th,u],method='RK45',rtol=2e-11,atol=2e-16,max_step=.1);assert nr.success
 el=abs(l.y[0,-1]-pred)/scale;en=abs(n.y[0,-1]-pred)/scale;er=abs(n.y[0,-1]-nr.y[0,-1])/scale
 assert el<2e-5 and en<2e-5 and er<2e-7
 maxlin=max(maxlin,el);maxnon=max(maxnon,en);maxref=max(maxref,er)
 print('case',p,e,th,u,pred,n.y[0,-1],el,en,er)
for p in [.75,1,1.5]:
 for e in [.01,.0001]:
  th=1e-3;u=-(1-p/2)/2*th;U0=U(0,p)[0];E=e*U0;rad=np.sqrt(2*(E+U(th,p)[0])/(1+u*u));q=np.array([np.cos(th),np.sin(th)]);v=rad*(q+u*np.array([-q[1],q[0]]));zt=np.log(1e4/e)/p;target=np.exp(zt)
  def rhs(t,h):
   x,y,vx,vy=h;a=x/np.sqrt(2);b=y/np.sqrt(6);r=np.hypot(a,3*b)
   ax=-p*(2*a)**(-p-1)*np.sqrt(2)-np.sqrt(2)*p*a/r**(p+2);ay=-18*p*b/np.sqrt(6)/r**(p+2)
   return vx,vy,ax,ay
  def event(t,h):return np.hypot(*h[:2])-target
  event.terminal=True;event.direction=1
  s=solve_ivp(rhs,[0,2*target/np.sqrt(2*E)],np.r_[q,v],events=event,method='DOP853',rtol=2e-12,atol=2e-15);assert s.status==1
  x,y,vx,vy=s.y;a=x/np.sqrt(2);b=y/np.sqrt(6);H=(vx*vx+vy*vy)/2-(2*a)**(-p)-2*np.hypot(a,3*b)**(-p);err=max(abs(H-E))/U0;maxcons=max(maxcons,err)
  C,Z,S=coeff(p,e,th,u);_,_,_,aa,bb,cc=pars(p);F=mp.hyp2f1(aa,bb,cc,-e);pred=(C*complex(mp.power(1e4/e,aa)*mp.hyp2f1(aa,bb,cc,-1e4)/F)).real;scale=abs(C*Z);meas=np.arctan2(y[-1],x[-1]);errth=abs(meas-pred)/scale
  assert err<1e-9 and errth<2e-5
  print('physical',p,e,meas,pred,err,errth)
p=1;d,k,w,a,b,c=pars(p);ratio=np.exp(-np.pi*p/w);e0=1e-5;vals=[]
for j in range(5):
 e=e0*ratio**j;C,Z,S=coeff(p,e,1e-4,-d/2*1e-4);vals.append((C*Z).real/e**(d/(2*p)))
assert max(abs(vals[j+1]+vals[j]) for j in range(4))<1e-8
print('ratio',ratio,'scaled alternating angles',vals)
print('MAX',maxlin,maxnon,maxref,maxcons,'all assertions passed')
~~~

RESUME HERE: Manager may use energy-domain freeze phase as a discriminating observable, not a temporal spectrum. Do not retire all gravitational scale mechanisms on this restricted example. Next audit the manager's stable triangular scale geometry for rotation modes, zero eigenvalues, physical phase and perturbation scope. Seek an independently observable distinction between conserved scale dynamics and a fitted/arithmetic spectral match. No broad physical RH discovery or decisive falsification; no notification.
