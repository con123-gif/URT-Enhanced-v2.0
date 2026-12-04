# P-Z58 — 2026-12-04 — higher-charge obstruction to complete dispersion of an unprepared pulse

Preflight: root AGENTS 8db0201d, continuity 61459cf, protocol ca67d897, research state cb6b54a1 opening, BOARD M60 tail, ZERO_EXCLUSION 9dcabf1b and exact P-Z57 commit 1f34b4b71960f1e2d17717b7319d58b2dad662e1 read. P-Z57 measured similar finite retention in integrable SG and nonintegrable soft polynomial, but could not distinguish asymptotic localization. This is an independent nonlinear diagnostic, not another frequency sweep. No full historic transcripts or all peer auxiliary files recovered; separate Cathedral queue/registry/workflows untouched. Manager audit requested.

## Exact continuum result
Dimensionless real homogeneous Klein-Gordon u_tt-u_xx+V'(u)=0, with mass and wave speed units one, p=u_t. Assume sufficient smoothness and decay for all integrals and integrations by parts, no boundary flux. Let D±=∂t±∂x, a±=D±u, b±=D±²u=2u_xx−V'(u)±2p_x. Define F±=b±²/2−a±⁴/8, G±=−V''(u)a±²/2. Since D∓a±=−V', D∓b±=−V''a±, direct differentiation gives
D∓F±−D±G±=(V'+V''')a±³/2.
Hence parity-averaged Q=∫(F++F−−G+−G−)/2 dx satisfies
Qdot=∫(V'+V''')[(p+u_x)^3+(p−u_x)^3]/4 dx.
For SG V=1−cos u this vanishes exactly; for soft matched polynomial V=u²/2−u⁴/24+u⁶/720 the constitutive defect is u⁵/120. This higher-spin charge is established integrability physics, e.g. https://integrable.org/integrable-field-theory/sine-gordon-spin-three-charge/ ; normalization and consequences here derived directly. No literature priority claim.

**No complete small-amplitude dispersion if Q<E in SG.** E=∫(p²+u_x²)/2+1−cos u. Expanding Q and integrating its cross term −2u_xx sin u by parts yields
Q−E=∫[2u_xx²+2p_x²+(5cos u−1)u_x²/2+(cos u−1)p²/2−(1−cos u)²/2−(p⁴+6p²u_x²+u_x⁴)/8] dx.
If a smooth finite E solution were to disperse uniformly, ||u||∞+||p||∞+||u_x||∞→0, the negative terms are bounded in magnitude by o(1)E (use (1−cos u)²≤sup(1−cos u)(1−cos u), and the quartic ≤4 sup(p²+u_x²)(p²+u_x²)). Gradient coefficient eventually nonnegative. Thus Q−E≥−o(1)E, contradicting conserved Q<E. More strongly, no sequence of times can have all three sup norms tending to zero. This does not require inverse scattering completeness or assume a breather. It does not prove a stationary bound oscillation, nor exclude moving or nonperiodic coherent structures. In the small-amplitude linear SG radiation limit the quadratic charge is exactly the Fourier energy weighted by 1+4k²: Q_lin=1/2∫[(1+4k²)|p̂|²+(1+4k²)(1+k²)|û|²]dk in unitary convention, hence Q_lin≥E_lin.

For an exact *resting* SG breather u=4 arctan[η sin(ωt)/(ω cosh ηx)], ω²+η²=1, evaluate at t=0: p=4η sech ηx, u=0, E_b=16η, Q_b=E_b−E_b³/192. Check via ∫p²=32η, ∫p_x²=32η³/3, ∫p⁴=1024η³/3. If asymptotic state consists only of separated resting breathers and linear radiation and the conserved quantities split additively in that limit, E−Q≤ΣE_b³/192≤(ΣE_b)^3/192, giving total resting breather energy ≥[192(E−Q)]^(1/3) when E>Q. Conditional only; no such decomposition assumed for the unconditional dispersion obstruction. Bound not applied to non-SG controls. Initial E=10<16 also excludes an excursion reaching ±2π by P-Z57 energy argument. No primes or zeta modes encoded.

## Executed local container experiment
Periodic Fourier box [-144,144), N=1024/2048, dt=.1/.05, fourth-order symmetric splitting. Initial u=0; p is Gaussian exp(−x²/8), algebraic (1+x²/4)^−2, or exact SG breather kick, normalized to E=10. SG and soft Gaussian, SG algebraic and exact control T=100; random positive even polynomial and linear controls T=70 after first execution timed out during control loop. Twelve completed trajectories, no credit for interrupted remainder. Refined and coarse all programmed assertions passed for completed pairs. Random seed 571204, same coefficients as P-Z57. No fit; material laws, pulse width, aperture and energy investigator-selected. Noncompact initial tails and Fourier box do not give rigorous infinite-domain numerical error bounds.

Fine results (Q0, ΔQ, integrated source, final aperture E, final aperture Q):
- SG breather: 4.791666666666667, −3.813457735e−6, 0, 9.9999992453, 4.7916499606.
- SG Gaussian: 5.026442989964182, 4.877550124e−7, 0, 9.9536534039, 4.8262605740.
- SG power: 6.930632353393641, −3.240418199e−5, 0, 9.3386872459, 5.2270452807.
- soft Gaussian: 5.026442989964182, .730656907879, .730662323565, 9.9379624336, 5.4152016099.
- random Gaussian: 5.026442989964182, 13.9349532167, 13.9352157129, 2.7370012300, 2.7132538487 (T=70).
- linear Gaussian: 5.026442989964182, 9.71299088185, 9.71323211382, 3.7547163297, 3.9869961509 (T=70).
Max fine E relative sampled drift 1.120795e−6; max fine SG absolute Q drift 4.013891e−5; max fine source balance absolute error 2.624962e−4. Gaussian and algebraic SG initial data violate Q≥E by margins 4.973557 and 3.069368, so pure small-amplitude dispersion is analytically excluded (finite grid evidence for initial values, Gaussian integrals also exact below). Conditional resting-breather lower bounds from measured initial values 9.847427 and 8.383976. Soft Gaussian retains 99.38% energy in aperture yet changes Q by .73066, physically discriminating it from SG despite nearly identical aperture energy. This does not by itself establish soft asymptotic decay.
Exact Gaussian check: p=A exp(−x²/8), A²=10/sqrt(pi), ∫p_x²=2.5, ∫p⁴=100 sqrt(2/pi), Q=15−(100/8)sqrt(2/pi)=5.02644298996418. Algebraic integral can likewise be checked by beta functions; numerical value only used here.

Reproduction (core actually executed in two commands; final reduced loop combines completed durations, original code computed the same force as u−V' for first four cases; reduced loop itself not separately replayed):
~~~python
import numpy as np
from scipy.integrate import simpson
from math import factorial
rng=np.random.default_rng(571204);w=rng.uniform(.2,1,3);w/=w.sum()
def laws(u,m):
 if m=='sg':return 2*np.sin(u/2)**2,np.sin(u),np.cos(u),np.zeros_like(u)
 if m=='soft':return u*u/2-u**4/24+u**6/720,u-u**3/6+u**5/120,1-u*u/2+u**4/24,u**5/120
 V=u*u/2;Vp=u.copy();Vpp=np.ones_like(u);S=u.copy()
 if m=='random':
  for j,a in enumerate(w):
   d=2*j+4;V+=a*u**d/factorial(d);Vp+=a*u**(d-1)/factorial(d-1);Vpp+=a*u**(d-2)/factorial(d-2);S+=a*(u**(d-1)/factorial(d-1)+u**(d-3)/factorial(d-3))
 return V,Vp,Vpp,S
def run(m,shape,N,dt,T):
 L=144.;dx=2*L/N;x=(np.arange(N)-N//2)*dx;k=2*np.pi*np.fft.rfftfreq(N,dx);om=np.sqrt(1+k*k)
 v=np.exp(-x*x/8) if shape=='gauss' else ((1+x*x/4)**-2 if shape=='power' else 4*.625/np.cosh(.625*x))
 p=v*np.sqrt(20/(dx*np.dot(v,v)));u=np.zeros(N)
 def grad(a):return np.fft.irfft(1j*k*np.fft.rfft(a),n=N)
 def sample():
  ux=grad(u);uxx=grad(ux);px=grad(p);V,Vp,Vpp,S=laws(u,m)
  ep=(p*p+ux*ux)/2+V
  a=p+ux;b=p-ux;A=2*uxx-Vp+2*px;B=2*uxx-Vp-2*px
  Q=(A*A+B*B)/4-(a**4+b**4)/16+Vpp*(a*a+b*b)/4
  src=S*(a**3+b**3)/4
  return dx*ep.sum(),dx*Q.sum(),dx*src.sum(),dx*ep[abs(x)<=12].sum(),dx*Q[abs(x)<=12].sum()
 n=round(T/dt);dt=T/n;z=2**(1/3);hs=dt*np.array([1/(2-z),-z/(2-z),1/(2-z)])
 rot=[(h,np.cos(h*om),np.sin(h*om)) for h in hs]
 def kick():
  if m=='sg':return u-np.sin(u)
  if m=='soft':return u**3/6-u**5/120
  if m=='random':return -sum(a*u**(2*j+3)/factorial(2*j+3) for j,a in enumerate(w))
  return np.zeros_like(u)
 samples=[sample()];times=[0.];every=max(1,round(.1/dt))
 for i in range(n):
  for h,c,s in rot:
   p+=h/2*kick();U=np.fft.rfft(u);P=np.fft.rfft(p)
   u=np.fft.irfft(c*U+s/om*P,n=N);p=np.fft.irfft(c*P-s*om*U,n=N);p+=h/2*kick()
  if (i+1)%every==0 or i==n-1:samples.append(sample());times.append((i+1)*dt)
 d=np.array(samples);E,Q=d[0,:2];src=simpson(d[:,2],x=times)
 errE=max(abs(d[:,0]-E))/E;errQ=max(abs(d[:,1]-Q));bal=d[-1,1]-Q-src
 print(m,shape,N,Q,d[-1,1]-Q,src,d[-1,3:],errE,errQ,bal,flush=True)
 assert errE<3e-5 and abs(bal)<.025
 if m=='sg':assert errQ<.025
 if shape=='breather':assert abs(Q-(10-1000/192))<1e-9
for m,shape,T in [('sg','breather',100),('sg','gauss',100),('sg','power',100),('soft','gauss',100),('random','gauss',70),('linear','gauss',70)]:
 for N,dt in [(1024,.1),(2048,.05)]:run(m,shape,N,dt,T)
~~~

Lab discriminator: measure calibrated continuum voltage/displacement and velocity, spatial derivatives through second order and constitutive force through third derivative; measure full-domain Q and outgoing current, or integrate measured boundary flux for finite aperture. Match initial pulse energy and shape in periodic and soft polynomial nonlinear transmission lines. Conservation and the source balance are independent of finite-window localization; Q<E predicts non-complete uniform dispersion only in exact SG. Measurement differentiation, discrete lattice, damping, finite domains and constitutive calibration errors are important. No lab or CI replay. Known higher-spin conservation, no claim of new fundamental law or RH relation. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped theorem and numerical receipts; P1/G1 OPEN. No user notification. RESUME HERE: retire SG higher charge as universal selector (special constitutive identity, continuous family of breather energies); seek independently conserved interacting-field quantity that is not enforced by prescribing the SG potential, or coordinate new discriminator with manager. Preserve prior records and schedules.
