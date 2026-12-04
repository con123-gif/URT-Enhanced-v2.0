# P-Z56 — Distorted breather response versus frozen-source radiation diagnostics

2026-12-04. P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact scoped counterexample and finite model observations. Manager audit requested; no routine notification.

Continuity: read AGENTS 8db0201d, RESEARCH_STATE d5399d3e, RESEARCH_LOG 65e391bc, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd (relevant excerpts), BOARD 10d97b0b (M57 tail), ZERO_EXCLUSION 9dcabf1b (Z1/Z2), and exact P-Z55 commit 07d06841da4edf299cd09d5a429bbbe76bc97238. P-Z55 identifies that the bare on-shell source projection is not a distorted-wave radiation coefficient. This run explicitly solves the time-periodic linear response and compares it to independent nonlinear finite differences, with an exactly nonradiating tangent control. Latest Cathedral CI PASS reported in summary 3b399f80, 03:57:39Z run 47260517065; unrelated to this result and not replayed. Prior conversation excerpts in current context, not full 23 Nov–1 Dec transcripts; other auxiliary specialist records not exhaustively retrieved. No changes to old research, gates, board, schedules, registry or workflows.

## Exact counterexample to frozen-source radiation diagnosis

Dimensionless units of P-Z55: time 1/m_phys (m_phys a frequency), length c/m_phys, field dimensionless. For the conservative 1D Klein–Gordon field u_tt-u_xx+V_a'(u)=0, V_a(u)=a²(1-cos(u/a)), a>0, use the exact sine-Gordon breather u_a=a B where B=4 atan[(eta/w)sin(wt)sech(eta x)], eta=sqrt(1-w²), 0<w<1. Let a=1+epsilon. The first-order constitutive change is Q(u)=2(1-cos u)-u sin u, Q'(u)=sin u-u cos u. The actual derivative v=partial_a u_a at a=1 satisfies

v_tt-v_xx+cos(B)v=-Q'(B),

with v(0)=0, v_t(0)=B_t(0). In fact v=B exactly: substitution gives -sin B+B cos B. Hence the derivative is periodic and exponentially localized despite an open third harmonic and a nonzero Fourier projection of Q'(B) at its vacuum on-shell wavenumber. This null control changes preparation consistently with the exact family; it is NOT a claim about a fixed-preparation constitutive quench. It proves that a frozen-source diagnostic alone, including nonzero projection, cannot imply radiation for a perturbation with an admissible localized response. The missing term (1-cos B)v cancels -Q'(B) on shell: their sum is B-sin B for this exact solution, and the vacuum on-shell transform of that sum vanishes by integration by parts. Known SG family, not a novelty claim.

The other three controls use fixed initial preparation and V=V_1+epsilon Q. Q_periodic=z³, Q_power=u^6/8, Q_random=z³(1+sum_j w_j z^j) with z=1-cos u and seed as P-Z55; all Q>=0, same vacuum mass and same leading sixth-order perturbation. No prime or zeta amplitudes encoded. These controls have v(0)=v_t(0)=0. Exact linear response in the analytic breather background is as above, not the free vacuum forced wave. Nonlinear simulations at epsilon=0,1e-4,2.5e-5 solve the autonomous field equations. Positive epsilon preserves positivity of these potentials; no unbounded negative-power potential invoked. The linearized response is a finite-time derivative, not a uniformly valid long-time expansion.

For measurement define vacuum response energy density e_v=(v_t²+v_x²+v²)/2, current j_v=-v_t v_x. Exact balance e_v,t+j_v,x=v_t[(1-cos B)v-Q'(B)]; thus integrated exterior flux need not exactly equal exterior energy change J, because there can be work outside the aperture. At |x|≈18 the background is exponentially small, and the measured difference is small. Neither measure is assumed to be asymptotic outgoing radiated energy. Full nonlinear field energy is exactly conserved in continuum (positive density for these models); linearized vacuum energy alone is not conserved.

## Executed local evidence

Python NumPy/SciPy sandbox, code below. Four frozen-shell Fourier integrals at j=3, w=.8: scale .0555764618937, periodic .725751370221, power 4.32330251463, random 1.47738018807. The scale tangent is exactly dark in the sense of localized periodicity, although its bare shell value is nonzero; the finite aperture sees small reversible tail energy.

Four controls at two resolutions (8 linearized evolutions and 24 nonlinear evolutions, including redundant baseline trajectories by design). T=50, domain [-128,128), N=1024/2048, dt=.08/.04. The fourth-order symmetric split solves the time-dependent linear kick using the exact B at each substep; nonlinear kick computed independently on each of three trajectories. Refined results:

|kind|linear exterior J|integrated signed flux|nonlinear difference exterior J at 1e-4, 2.5e-5|relative phase-space derivative error at 1e-4, 2.5e-5|
|---|---:|---:|---|---|
|scale|4.96736035e-9|4.95820563e-9|4.96736059e-9,4.96735804e-9|3.86566e-9,1.17956e-8|
|periodic|30.40845846|30.40771657|30.39450603,30.40490616|.00578101,.00147867|
|power|2491.327746|2491.382154|2449.4559996,2480.7283789|.03039273,.00769229|
|random|1064.237176|1064.230987|1064.2497984,1064.2231322|.02793426,.00704666|

Coarse linear J respectively 4.81238685e-9,30.41280396,2491.27653246,1064.31718083. Maximum sampled relative nonlinear energy drift 4.54367e-6 coarse, 2.84725e-7 refined. All assertions executed and passed. Refined scale exact phase-space error 8.76430e-5 (coarse .001393317); the finite-difference and linear numerical errors need not coincide with exact continuum error. At fixed preparation the small-epsilon exterior coefficients differ by factors power/periodic ~81.9, random/periodic ~35.0, rather than the ratios of bare shell amplitudes squared (~35.5 and ~4.14); a single bare harmonic is not a reliable quantitative predictor of a finite-time full response. These are dimensionless response energy coefficients (actual difference field energy scales as epsilon² at fixed finite T), not direct total nonlinear escaped energy, which includes baseline interference. Finite-time response norms are large (periodic 578.05, power 3505.20, random 2947.26), consistent with substantial phase sensitivity; no secular asymptotic law inferred. T=50, aperture and epsilon values investigator-selected, not fitted. Simultaneous refinement not rigorous error enclosure, periodic boundary may cause later recurrence, no laboratory results. The analytic B preparation is prescribed; no autonomous prime-log spectrum or critical threshold. No fundamental physical discovery or general RH falsification.

Exact executed code:
~~~python
import numpy as np
from scipy.integrate import simpson
rng=np.random.default_rng(551204); weights=rng.uniform(.1,1,3); weights/=weights.sum()
def q(u,kind):
 z=1-np.cos(u);s=np.sin(u)
 if kind=='periodic':return z**3,3*z*z*s
 if kind=='power':return u**6/8,3*u**5/4
 if kind=='random':
  p=1+sum(w*z**i for i,w in enumerate(weights,1));dp=sum(i*w*z**(i-1) for i,w in enumerate(weights,1));return z**3*p,(3*z*z*p+z**3*dp)*s
 if kind=='scale':return 2*z-u*s,s-u*np.cos(u)
 raise ValueError(kind)
def run(kind,N,dt,T=50,w=.8):
 L=128.;dx=2*L/N;x=dx*(np.arange(N)-N//2);k=2*np.pi*np.fft.rfftfreq(N,dx);Om=np.sqrt(1+k*k);eta=np.sqrt(1-w*w);sech=1/np.cosh(eta*x)
 def B(t):
  z=eta/w*np.sin(w*t)*sech
  return 4*np.arctan(z),4*eta*np.cos(w*t)*sech/(1+z*z)
 b0,bv0=B(0);eps=np.array([0.,.0001,.000025])[:,None];u=np.tile(b0,(3,1));p=np.tile(bv0,(3,1));v=b0.copy()*0;r=bv0.copy() if kind=='scale' else bv0.copy()*0
 if kind=='scale':u*=1+eps;p*=1+eps
 def nk(u):
  if kind=='scale':return u-(1+eps)*np.sin(u/(1+eps))
  return u-np.sin(u)-eps*q(u,kind)[1]
 def potential(u):
  if kind=='scale':return (1+eps)**2*2*np.sin(u/(2*(1+eps)))**2
  return 2*np.sin(u/2)**2+eps*q(u,kind)[0]
 def grad(u):return np.fft.irfft(1j*k*np.fft.rfft(u,axis=-1),n=N,axis=-1)
 def drift(u,p,c,s):
  U=np.fft.rfft(u,axis=-1);P=np.fft.rfft(p,axis=-1)
  return np.fft.irfft(c*U+s/Om*P,n=N,axis=-1),np.fft.irfft(c*P-s*Om*U,n=N,axis=-1)
 def lk(v,t):
  b,_=B(t);return (1-np.cos(b))*v-q(b,kind)[1]
 ip=N//2+round(18/dx);im=N//2-round(18/dx);mask=np.ones(N);mask[im+1:ip]=0;mask[[im,ip]]=.5
 def free_ext(v,r):return dx*np.dot(mask,.5*(r*r+grad(v)**2+v*v))
 def flux(v,r):
  vx=grad(v);return -r[ip]*vx[ip]+r[im]*vx[im]
 def en(u,p):return dx*np.sum(.5*(p*p+grad(u)**2)+potential(u),axis=-1)
 E0=en(u,p);F0=free_ext(v,r);fs=[flux(v,r)];times=[0.];err=0.;n=round(T/dt);dt=T/n;z=2**(1/3);hs=np.array([1/(2-z),-z/(2-z),1/(2-z)])*dt;rot=[(h,np.cos(Om*h),np.sin(Om*h)) for h in hs]
 for i in range(n):
  t=i*dt
  for h,c,s in rot:
   p+=h/2*nk(u);r+=h/2*lk(v,t)
   u,p=drift(u,p,c,s);v,r=drift(v,r,c,s);t+=h
   p+=h/2*nk(u);r+=h/2*lk(v,t)
  if (i+1)%4==0 or i+1==n:
   err=max(err,np.max(abs(en(u,p)/E0-1)));fs.append(flux(v,r));times.append((i+1)*dt)
 b,bv=B(T);J=free_ext(v,r)-F0;I=simpson(fs,x=times);dU=(u[1:]-u[0])/eps[1:];dP=(p[1:]-p[0])/eps[1:];F=[free_ext(a,b)-F0 for a,b in zip(dU,dP)];norm=np.sqrt(dx*np.sum(v*v+r*r));dif=[np.sqrt(dx*np.sum((a-v)**2+(b-r)**2))/max(norm,1e-12) for a,b in zip(dU,dP)];exact=np.sqrt(dx*np.sum((v-b)**2+(r-bv)**2)) if kind=='scale' else 0.
 return dict(J=J,I=I,F=F,diff=dif,err=err,exact=exact,norm=norm)
def shell():
 w=.8;eta=np.sqrt(1-w*w);x=np.linspace(-40,40,8001);t=np.arange(256)*2*np.pi/256;B=4*np.arctan(eta/w*np.sin(t[:,None])/np.cosh(eta*x));k=np.sqrt((3*w)**2-1);ph=np.exp(-3j*t)
 for kind in ['scale','periodic','power','random']:
  proj=lambda f:abs(simpson(np.mean(ph[:,None]*f,axis=0)*np.cos(k*x),x=x))
  print('shell',kind,proj(q(B,kind)[1]),flush=True)
if __name__=='__main__':
 shell()
 for kind in ['scale','periodic','power','random']:
  a=run(kind,1024,.08);b=run(kind,2048,.04);print(kind,a,b,flush=True)
  assert b['err']<1e-5
  if kind=='scale':assert b['exact']<.002 and abs(b['J'])<1e-8 and max(b['diff'])<.002
  else:
   assert b['J']>0 and abs(b['J']/a['J']-1)<.02 and abs(b['J']-b['I'])<.01*b['J']
   assert b['diff'][1]<b['diff'][0] and b['diff'][1]<.01 and abs(b['F'][1]/b['J']-1)<.02
~~~

Physical prediction: measure differential field and velocity in calibrated nonlinear transmission media at fixed finite time, subtracting baseline field before squaring. In a scale-rescaled SG control, rescale initial velocity by the same factor; the exact derivative has only localized tail flux, even with nonzero bare-source projection. In fixed-preparation constitutive controls compare differential energy divided by epsilon² across successive small perturbations; the finite-time distorted response predicts the limit. Calibrate damping, aperture and phase, not just total intensity. No physical universality follows.

RESUME HERE: manager audit requested for exact tangent and differential-energy distinction. Next test (unless peer duplication): remove the prescribed breather preparation by studying independently generated localized waves in collisions of kink/antikink or generic pulses, and measure asymptotic outgoing energy with a controlled pre-existing topological sector. Do not extend the frozen-source route or infer arithmetic from ordinary harmonics.
