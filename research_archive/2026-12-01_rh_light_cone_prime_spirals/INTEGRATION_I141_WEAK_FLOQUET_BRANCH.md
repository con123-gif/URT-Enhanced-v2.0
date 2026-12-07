# I141 — infinite-harmonic weak Floquet continuation and a dark radiation channel (2026-12-07)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical results, author-only numerical replay, manager audit pending. P1/G1 OPEN. M142 BOARD blob e7e2607e94f9bea373814dbd0c9244e7a9faa49b ACCEPT I140 analytic finite-window results (I140 blob 9aa41f4440b83c482fa30f46b859c6db605490d9), assigns true infinite-harmonic channel constraint. I138/I139 all-amplitude finite bandwidth no-point-spectrum and I140 finite-window bound are distinct; current result is local to a static eigenbranch but imposes no Fourier bandwidth. Current conversation and previous I140 commit 25529f249be28781c2356e963625fda3ad1d1ea0 reviewed. AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; large files and historical/auxiliary records only partial, no priority claim. CI bd2478e2 unrelated PASS d560dea, gates open. No old paths or board changes.

## Exact weak continuation obstruction, including infinite Fourier support

Use uniform half-line C(g), hopping J>0 beyond first bond, receiver detuning delta, real g=g0+epsilon f(theta), g0 nonzero, theta=O_epsilon t, f bounded periodic; even f_epsilon -> f uniformly is allowed. Let b be a normalized real static bound eigenvector of C(g0), energy E_b outside [-2J,2J], receiver component b0 nonzero, b1=(E_b-delta)b0/g0. Suppose a family of normalizable Floquet modes (periodic parts normalized in L2(theta;ell2)) has quasienergy lambda_epsilon -> E_b, O_epsilon -> O>0, periodic part converging in L2 to the constant b, as epsilon->0 nonzero. Fourier convention exp(-in theta); sideband energy E_n=lambda_epsilon+n O_epsilon. If |E_b+n O|<2J and f_n !=0, then for sufficiently small epsilon the n-th bulk tail vanishes identically: oscillatory solutions to the uniform second-order recurrence cannot be ell2; recurrence gives site 1 coefficient v_n=0. Denote receiver coefficients u_n, first bulk coefficients v_n. Receiver and first bulk equations give
 (E_n-delta)u_n=epsilon (f_epsilon v)_n,
 0=g0 u_n+epsilon(f_epsilon u)_n.
Eliminate u_n and take limit, using bounded multiplication and L2 convergence:
 0=f_n [(E_b+n O-delta)b0/g0+b1]
   =f_n b0/g0 (2E_b+n O-2delta).
Thus every active in-band harmonic must satisfy E_b+n O=2delta-E_b. At most one n can satisfy this. Two distinct active in-band harmonics, or one non-dark harmonic, exclude norm-continuous continuation of the prepared static localized branch. No differentiability, perturbation series, or finite Fourier support required. No claim excluding unrelated eigenstates, weakly escaping sequences, or finite-amplitude branches. Applies also to any autonomous periodic orbit *if* its Floquet field approaches b in this topology, waveform has a normalized uniform limit and limiting frequency O>0. No proof of such orbit regularity or actual existence. If mechanical frequency or shape varies singularly, theorem does not apply.

## Independent radiation measurement

Set J=1 in units E0 and time S/E0. For static C0, V=|0><1|+|1><0|, the continuum spectral measure of Vb has density
 r(E) = [b0 (E_b+E-2delta)/g0]^2 r0(E),
 r0(E)= [g0^2 sqrt(4-E^2)/2]/[pi ((E-delta-g0^2 E/2)^2+g0^4(4-E^2)/4)], |E|<2.
Derivation: site-0 resolvent is (z-delta-g0^2 m(z))^-1, m(z)=(z-sqrt(z^2-4))/2, branch m~1/z. Stieltjes inversion gives r0. Vb=b1 e0+b0 e1 = b0/g0 (C0+E_b-2delta)e0, so polynomial spectral calculus gives r. For initial b and prescribed real f, first-order Duhamel in epsilon at fixed T gives continuum action epsilon^2 L(T)+O_T(epsilon^3), L(T)=integral_{-2}^2 r(E)|integral_0^T f(Ot) exp(i(E-E_b)t)dt|^2 dE. This is a finite-time perturbation prediction, not the true infinite-time exponential decay rate. For absolutely summable Fourier coefficients, no active band-edge resonances, the large-T coefficient L(T)/T -> 2pi sum over open n |f_n|^2 r(E_b+n O). Indeed finitely many in-band harmonics give disjoint approximate-identity peaks, cross terms vanish by splitting neighborhoods and Cauchy-Schwarz; off-band denominators bounded away from zero, hence bounded contribution by l1 summability. If a coefficient sits exactly at edge this proof does not cover it. At the isolated dark channel r(E)=0 quadratically; if all other channels are off band, L(T) is bounded uniformly by integration of r(E)/(E-E_dark)^2 and off-band bounds. Does not prove higher-order darkness or exact trapped Floquet states. Experimentally measure continuum action outside the prepared static bound subspace vs drive frequency and amplitude; dark dip at O=2(E_b-delta) for upper bound and single active negative channel, with quadratic detuning dependence at leading order if inside band. This dip depends on measured material parameters, not arithmetic; no fit to prime or zeta data. Prescribed drive supplies work, unitary action conserved; not autonomous energy conservation. Static controls and equal Fourier coefficient norm power/random controls separate waveform from channel overlap.

## Executed local numerical certificate

J=1, delta=.4, g0=1.45, A=.8, positive q=.7880978832848957, E_b=2.0569757996064935, b0=.47423560972611173; negative root outside unit disk, one static bound state. Exact tanh(A sin theta) drive has infinite odd Fourier support by I140. O=.2 active channels, dark O=3.313951599212987 (only first negative odd harmonic in band, r=0), offdark .95 O_dark. Power and seeded random odd harmonics matched coefficient norm, static zero. 768-point Gauss-Legendre theta quadrature and finite-time response; 12 DOP853 integrations at N=400, T=80, eps=.01,.005, exact tanh in ODE. Continuum action estimated by orthogonal complement of the sole static bound state in finite chain; far last-ten-site action at final time ~2e-57 (not rigorous finite-size error). Rates from on-shell formula, then L(80), then measured leakage/eps^2 at both eps:
tanh .2285892472, 17.68598560, 17.65592361, 17.67486526
power .2271020580, 17.59296675, 17.56244938, 17.58153943
random .2256599729, 17.44301128, 17.43989487, 17.44521303
dark ~7.46e-34 (exact zero), .02533293062, .02533237676, .02533271004
offdark .000386975949, .06562591867, .06562570876, .06562598702
static 0,0,5.08e-25,2.03e-24.
L(T)/T at T=40,80,160,320: tanh .21982740,.22107482,.22270167,.22576125; dark .000816414,.000316662,.000194193,.0000769143. Maximum final sampled action error 1.9509471815837287e-10; all programmed assertions passed. Relative scaled leakage vs response discrepancy for nonzero rows <.002. No time-step or size refinement, independent numerical replay, lab or CI; quadrature and Fourier series truncated numerically, not certified error. Fixed time perturbation check, selected parameters, one random seed, final-only norm/tail, externally driven not autonomous, no full energy/work ledger. The dark frequency was analytically chosen as control, not dynamically selected. No independently emergent prime frequencies or broad decisive falsification.

Executed replay (local Python, NumPy/SciPy):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
J=1.;d=.4;g=1.45;A=.8
q=2/(d+np.sqrt(d*d+4*(g*g-1))); Eb=q+1/q; b0=np.sqrt((1-q*q)/(1+(g*g-1)*q*q)); dark=2*(Eb-d)
print('q Eb b0 dark',q,Eb,b0,dark)
h=np.arange(1,32,2); z=(np.arange(100000)+.5)*np.pi; D=np.hypot(z,A); r=A*A/(D+z)**2
c=np.array([np.sum(2*A*(1-r)*r**k/(z*D)) for k in range(len(h))]); rng=np.random.default_rng(141);p=h.astype(float)**-2;p*=np.linalg.norm(c)/np.linalg.norm(p);rr=rng.normal(size=len(h))/h**2;rr*=np.linalg.norm(c)/np.linalg.norm(rr)
rho=lambda E: (b0/g*(Eb+E-2*d))**2*(g*g*np.sqrt(np.maximum(0,4-E*E))/2)/(np.pi*((E-d-g*g*E/2)**2+g**4*(4-E*E)/4))
z,w=leggauss(768); th=(z+1)*np.pi/2; E=2*np.cos(th); W=w*np.pi/2*2*np.sin(th)*rho(E)
def response(T,O,c):
 a=E[:,None]-Eb; hh=h[None,:]*O
 def I(x):return T*np.exp(1j*x*T/2)*np.sinc(x*T/(2*np.pi))
 F=(I(a+hh)-I(a-hh))@c/(2j)
 return np.dot(W,abs(F)**2)
def rate(O,c):
 ep=Eb-h*O; mask=abs(ep)<2
 return 2*np.pi*np.sum(c[mask]**2/4*rho(ep[mask]))
profiles=[('tanh',.2,c),('power',.2,p),('random',.2,rr),('dark',dark,c),('offdark',.95*dark,c),('static',.2,np.zeros_like(c))]
for name,O,cc in profiles:
 print(name,'rate',rate(O,cc),'L/T',[(T,response(T,O,cc)/T) for T in [40,80,160,320]])
assert rate(.2,c)>0 and rate(dark,c)<1e-28 and rate(.95*dark,c)>0
N=400; diag=np.r_[d,np.zeros(N-1)]; off=np.r_[g,np.ones(N-2)]; eig,U=eigh_tridiagonal(diag,off); b=U[:,-1];assert abs(eig[-1]-Eb)<1e-12 and eig[0]>-2
T=80.; mx=0.; results={}
for name,O,cc in profiles:
 for eps in [.01,.005]:
  def fun(t,a):
   f=np.tanh(A*np.sin(O*t)) if name in ('tanh','dark','offdark') else cc@np.sin(h*O*t)
   link=g+eps*f; out=np.zeros_like(a);out[:-1]+=a[1:];out[1:]+=a[:-1];out[0]=d*a[0]+link*a[1];out[1]+=(link-1)*a[0];return -1j*out
  s=solve_ivp(fun,(0,T),b.astype(complex),method='DOP853',rtol=1e-10,atol=1e-12,max_step=.15,t_eval=[T]);assert s.success
  a=s.y[:,-1];norm=np.vdot(a,a).real;leak=np.linalg.norm(a-b*np.vdot(b,a))**2;pred=response(T,O,cc);err=abs(norm-1);mx=max(mx,err);assert err<1e-7
  results[name,eps]=leak/eps**2
  print('ODE',name,eps,'scaled',leak/eps**2,'linear',pred,'far',np.sum(abs(a[-10:])**2),'normerr',err)
  assert np.sum(abs(a[-10:])**2)<1e-12
  assert abs(leak/eps**2-pred)<.025*max(pred,.001)
print('max action drift',mx)
~~~

RESUME HERE: manager audit exact open-channel elimination, weak norm-continuity assumptions, r(E) via spectral calculus, order of limits, and dark bounded first-order response. Next if assigned: genuinely higher-order dark-channel leakage or autonomous periodic mechanics with regularity, not another generic sweep. I107 pending. No notification.
