# P-Z134 — conservation-law flux suppresses threshold memory only by preparation-dependent powers (2026-12-07)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped continuum theorem and local numerical receipts; P1/G1 OPEN. Manager audit requested; no routine notification. No claim of literature novelty.

Continuity: root AGENTS read; leading RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 126cc3b2 (other Cathedral checks, not this certificate), BOARD e7e2607e M142 and targeted search, ZERO_EXCLUSION 9dcabf1b Z1-Z4 and targeted flux search, P-Z133 exact commit 183ec0eae722e496c02c610d446b45c924e29295. P-Z133 proved monotone horn trapping for negative defects, no point spectrum for positive defects, t^(-1/2) uniform matched receiver. Earlier P-Z4 bath edge exponents and other threshold flux studies are different systems. This run changes the observable to actual conserved outward energy flux and derives a threshold scattering discriminator, not another oscillator sweep or claim of a universal new law. Full early conversation transcripts and all auxiliary notes not recovered. No old gates, files, workflows, schedules or manager board edited.

## Exact physical mechanism

Use the ideal dimensionless one-mode lossless horn of P-Z133, x = axial coordinate/ell and t = elapsed time*c/ell, q=A'/2A. The physical field u satisfies u_tt=A^(-1)(A u_x)_x; v=sqrt(A)u obeys v_tt=-Lv, L=-d_x^2+q^2+q'. A complex v represents two real quadrature preparations, not an assumed complex physical pressure. Their summed conserved energy density is e=(|v_t|^2+|v_x-qv|^2)/2, with flux J=-Re(conj(v_t)(v_x-qv)), exactly e_t+J_x=0. Physical energy and flux carry the common dimensional energy scale and that scale times c/ell respectively. This follows directly from the real horn continuity equation and the static change of variables. There is no dissipation or source during propagation.

Uniform q=a>0 gives omega(k)=sqrt(a^2+k^2). Prepare right-going positive-frequency packets v(x,t)=int_0^infty k^m b(k) exp(ikx-i omega(k)t) dk, integer m>=0, b real smooth near zero with b(0)=1, rapidly decreasing or enough integrable derivatives and finite energy. These packets are independently specified; no prime or zeta data enter. The numerical power profile below satisfies the necessary integrability for m<=2. At x=0 define I_j(t)=int_0^infty k^j b(k) exp(-i omega t) dk. Change variable y=omega-a, k=sqrt(y(y+2a)); endpoint amplitude is 2^((j-1)/2) a^((j+1)/2) y^((j-1)/2)(1+O(y)) for even smooth b. The endpoint Fourier integral gives
I_j(t)=e^(-iat) C_j exp(-i pi(j+1)/4) t^(-(j+1)/2) [1+O(t^-1)],
C_j=(2a)^((j+1)/2) Gamma((j+1)/2)/2.
For justification insert a smooth cutoff near y=0, integrate its complement repeatedly by parts, and expand the smooth multiplier at zero; use the Abel-regularized integral of y^alpha times exp(-ity) (Gamma integral with positive regulator), with a cutoff remainder of the next endpoint order. Gaussian mixtures and the stated rational control have sufficient decay of all derivatives on the complement. The v_t leading term is -ia I_m, while v_x=i I_(m+1). Hence
J(t)= a C_m C_(m+1)/sqrt(2) * t^(-(m+3/2)) + O(t^(-(m+2))).
The transported part -Re(conj(v_t)v_x) has relative error O(1/t) for these even b. The geometric part a Re(conj(v_t)v)=a/2 d|v|^2/dt is O(t^(-(m+2))) because the leading carrier rotation cancels. The leading flux coefficient is positive. For a fixed plane x other than zero a smooth phase exp(ikx) gives the same leading coefficient but possibly O(t^-1/2) relative correction. In physical units the power law uses t=c t_phys/ell. The future net escaped energy int_T^infty J(t) dt is asymptotic to [a C_m C_(m+1)/(sqrt(2)(m+1/2))] T^(-(m+1/2)). This is a true conserved-flux observable, rather than a fitted high-pass filter on the arithmetic h. A first-order spectral zero improves its power by one; no finite m generates an exponential tail.

Independent global check (analytic, not a numerical time integral): total packet energy is 2pi int_0^infty omega^2 k^(2m) |b|^2 dk by spatial Plancherel, with our unnormalized inverse transform. The integrated transported flux over all time has the same value by changing frequency variable and using omega'=k/omega; the geometric flux integrates to zero since |v| tends to zero at both temporal infinities. The product for transported flux may be integrated using truncated spectra and a limit (or the endpoint estimates, which give absolute integrability of the flux itself). At m=0 v_t alone is not L2 in time; avoid asserting individual L2 Plancherel there. A direct alternative proof uses conservation on the right half-line and asymptotic velocity: for k away from zero the entire packet moves right, by nonstationary phase; approximate in conserved energy norm by smooth compact spectral supports separated from zero, yielding zero right-half energy at t->-infty and all energy at t->+infty. Thus the time-integrated J equals total energy even at m=0. The local algebraic tail is not energy loss.

## Compact positive slope defect: an additional *integer* power, not a universal exponential

Let q=a+d with d>=0 nonzero, smooth compact support. Relative stationary potential V=q^2+q'-a^2=d^2+d'+2ad. There is no bounded threshold resonance: any bounded solution f of (-d_x^2+V)f=0 is constant outside the support, so integrating by parts on an interval covering it gives
0=int (|f'-d f|^2+2ad |f|^2) dx.
No endpoint terms because f'=0 and d=0 there. The nonnegative second term implies f vanishes on an open subset, then ODE uniqueness forces f=0. Also the same form inequality excludes subthreshold eigenstates. Define outgoing Jost solutions f_+=exp(ikx) on right, f_-=exp(-ikx) on left; W=f_- f_+'-f_-' f_+ is x-independent and analytic near k=0 by finite-interval ODE parameter dependence. W(0)=0 would give a nonzero bounded solution, impossible. Transmission t_s(k)=2ik/W(k) (left incidence; W=2ik times incident coefficient in f_+). Hence |t_s(k)|/k -> 2/|W(0)|. More generally any real compact defect with W(0)=0 has at most a simple W zero by flux unitarity |t_s(k)|<=1, so transmission then has a nonzero limit. On the right the transmitted packet has amplitude k^m b(k)t_s(k) exp(ikx). Its first nonzero endpoint coefficient is (2i/W(0)) k^(m+1), so the same endpoint expansion gives leading physical flux proportional to |2/W(0)|^2 a C_(m+1) C_(m+2)/sqrt(2) times t^(-(m+5/2)); future net escaped energy exponent m+3/2. This compares a uniform resonant threshold to a strictly increasing local slope bump with the SAME asymptotic cutoff. For signed defects, resonances and trapped modes require separate treatment; no assertion about arbitrary disorder or arbitrary non-scattering initial preparations. The model is a continuum scalar waveguide approximation, not full three-dimensional electromagnetism.

## Relation to actual H

Z1-Z2 already establish H=Laplace h, exact norm 1/2, |H(iw)|^2=1/(1+w^2), and conditional equivalence of the target energy tail to RH. Our flux is not h or |h|^2; matching their observable requires an independent map. An additional exact general obstruction: for any self-adjoint wave frequency operator B with spectral gap (-a,a) for the symmetrized cosine spectrum, a nonzero finite matched correlation R(t)=<g,cos(t B)g> cannot have int_T^infty |R|^2=O(exp(-eta T)) for any eta>0. Indeed evenness gives a two-sided exponential weighted L2 norm with any smaller positive exponent. Cauchy-Schwarz then implies a Fourier transform holomorphic in an open strip; distributionally it equals the finite symmetrized spectral measure times the transform constant. Its restriction to the gap vanishes, so by analytic uniqueness the transform is identically zero, contradicting R(0)=||g||^2>0. This also works for even cross-correlations provided nonzero. It is not a theorem for arbitrary causal transfer functions, evanescent fields or quadratic flux (which has difference frequencies including zero). This narrows the class of passive receivers that could supply the arithmetic tail; no broad falsification of RH as physical law. Signed arithmetic forcing estimate remains unpaid.

## Executed receipt and falsifiable prediction

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 108 flux evaluations (three spectral shapes, three independent a values, m=0,1,2, four times) from independent real/imaginary oscillatory quadratures of v,v_t,v_x; 27 positive packet-energy quadratures; 36 Jost ODE solves (nine at threshold and 27 finite k). Initial numerical attempt with final t=1600 and a 6% asymptotic tolerance failed for Gaussian a=.25,m=2 (6.5439% discrepancy), consistent with the slower geometric correction. Extended the final sample to t=6400 rather than loosen the tolerance. Final assertions passed. Max final flux relative discrepancy .032978751419672436; sampled fluxes positive, measured final interval slopes within .2 of theory. For Gaussian a=.5, m=0,1,2 at t=6400, J=3.011912417930953e-7, 2.343010618112629e-11, 3.6479772275094315e-15; corresponding measured slopes 1.48842809,2.48534672,3.48279029. Max scattering unitarity discrepancy 2.6645352591003757e-15; max |t_s|/k discrepancy relative to 2/|W(0)| at k=1e-4: 5.4726334645094354e-6. For a=.5 and single/power/random bump W(0)=-.5294837175064546,-.6682886451029294,-.26933360371392484, and predicted |t_s|/k=3.77726440658,2.99271881193,7.42573511965. These are finite floating-point checks, not certified error bounds; transmitted time-tail asymptotic proved analytically, not independently time-propagated. No lab or independent CI validation. Random controls are single seeded profiles and all shapes/units are investigator-selected, not fitted. No arithmetic modes emerged.

Physical test: two separately calibrated ideal/quasi-1D horn configurations with same exterior logarithmic slope and sound speed; launch matched right-going wave packets with low-k amplitudes proportional to k^m, measure both quadrature pressure/velocity and integrate signed outward power across downstream section. Compare uniform vs smooth positive slope bump; measure transmission near the same cutoff and late net escaped energy, check full energy balance including reflection. Predicted unit change in decay exponent for generic positive bump and for each imposed packet zero. Finite aperture, end reflections, transverse modes, material attenuation, spectral preparation and very small near-threshold transmission limit observability; no actual hardware experiment. This is a concrete measurement-level distinction between true conserved flux and a correlation. It does not yet produce logarithmic prime spectrum.

Replay, exact final scripts (run separately):

~~~python
import numpy as np
from scipy.integrate import quad
from math import pi, gamma, sqrt
rng=np.random.default_rng(134)
w=rng.uniform(.2,1,4); w=w/w.sum(); r=rng.uniform(.5,2,4)
profiles={'gaussian':lambda k:np.exp(-k*k/2),'power':lambda k:(1+k*k)**-3,'random':lambda k:np.dot(w,np.exp(-r*k*k/2))}
print('random',w,r)
def I(a,m,b,t,j,l):
    y0=1e-4;k0=sqrt(y0*(y0+2*a))
    def near(k):
        om=np.hypot(a,k); y=k*k/(om+a)
        return k**(m+l)*b(k)*om**j*np.exp(-1j*t*y)
    def far(y):
        om=y+a;k=sqrt(y*(y+2*a));return k**(m+l-1)*b(k)*om**(j+1)
    re=quad(lambda k:near(k).real,0,k0,epsabs=2e-14)[0]+quad(far,y0,np.inf,weight='cos',wvar=t,epsabs=2e-13,limlst=300,maxp1=150)[0]
    im=quad(lambda k:near(k).imag,0,k0,epsabs=2e-14)[0]-quad(far,y0,np.inf,weight='sin',wvar=t,epsabs=2e-13,limlst=300,maxp1=150)[0]
    return re+1j*im
def C(a,m):return .5*(2*a)**((m+1)/2)*gamma((m+1)/2)
maxrel=0; n=0
for name,b in profiles.items():
 for a in [.25,.5,1.]:
  for m in [0,1,2]:
   energy=2*pi*quad(lambda k:(a*a+k*k)*k**(2*m)*b(k)**2,0,np.inf,epsabs=1e-10)[0]
   assert energy>0
   vals=[]
   for t in [100.,400.,1600.,6400.]:
    V=I(a,m,b,t,0,0); Vt=-1j*I(a,m,b,t,1,0); Vx=1j*I(a,m,b,t,0,1)
    transported=-np.real(np.conj(Vt)*Vx); reactive=a*np.real(np.conj(Vt)*V); J=transported+reactive
    pred=a*C(a,m)*C(a,m+1)/sqrt(2)*t**(-m-1.5)
    rel=abs(J/pred-1); vals.append(J); n+=1
    assert J>0
    if t==6400:
     maxrel=max(maxrel,rel); assert rel<.06,(name,a,m,J,pred,rel)
     print(name,a,m,'E',energy,'J',J,'pred',pred,'ratio',J/pred,'reactive/J',reactive/J,'slope',-np.log(J/vals[-2])/np.log(4))
   assert abs(-np.log(vals[-1]/vals[-2])/np.log(4)-(m+1.5))<.2
print('n',n,'max final rel',maxrel)
~~~

~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(134)
r=rng.uniform(.2,1,4);r/=r.sum(); c=rng.uniform(-2,2,4);l=rng.uniform(1,3,4)
profiles={'single':[(1,0,3,3)],'power':[(1,0,3,2)],'random':list(zip(r,c,l,[3]*4))}
L=6.;maxunit=0;maxasym=0;count=0
for name,parts in profiles.items():
 for a in [.25,.5,1.]:
  def V(x):
   f=df=0.
   for w,c,l,m in parts:
    y=(x-c)/l;z=max(1-y*y,0);f+=w*z**m;df+=w*(-2*m*y/l)*z**(m-1)
   q=a*(1+.3*f);return q*q-a*a+a*.3*df
  def fplus(k):
   ph=np.exp(1j*k*L); sol=solve_ivp(lambda x,y:[y[1],(V(x)-k*k)*y[0]],(L,-L),[ph,1j*k*ph],rtol=2e-11,atol=2e-12,max_step=.05)
   assert sol.success
   return sol.y[:,-1]
  f0,d0=fplus(0.);assert abs(d0)>1e-5
  for k in [1e-2,1e-3,1e-4]:
   f,d=fplus(k);A=(f+d/(1j*k))*np.exp(1j*k*L)/2; B=(f-d/(1j*k))*np.exp(-1j*k*L)/2
   t=1/A; refl=B/A;err=abs(abs(t)**2+abs(refl)**2-1);maxunit=max(maxunit,err);count+=1
   assert err<1e-8
   if k==1e-4:
    rel=abs(abs(t)/k/(2/abs(d0))-1);maxasym=max(maxasym,rel);assert rel<.001
    print(name,a,'W0',d0,'T/k',abs(t)/k,'pred',2/abs(d0),'rel',rel)
print('count',count,'maxunit',maxunit,'maxasym',maxasym)
~~~

RESUME HERE: avoid more passive gapped horn parameter sweeps. Investigate a genuinely gapless propagating channel with locally generated impedance and one-sided radiation boundary, distinguishing spontaneous logarithmic density from engineered frequency spacing. Compare actual signed causal impulse transfer (not even matched autocorrelation) with flux and spectral measure. No RH or equivalent input, no fitting. Manager: audit endpoint exponents, distinction between actual flux and matched receiver, and positive bump resonance exclusion; no user-facing substantial discovery claimed.
