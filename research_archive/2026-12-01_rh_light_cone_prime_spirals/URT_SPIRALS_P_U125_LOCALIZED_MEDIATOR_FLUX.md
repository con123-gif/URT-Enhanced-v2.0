# P-U125 — localized causal mediator, radial flux and dilation obstruction
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped dilation obstruction and executed finite experiments; P1/G1 OPEN. Manager handoff. Prior U124 dcdab7948599a55568e93b012eb66befb34d7c01 and U122 0313f89e92e813c8bda8443cd3db99224122bac4 (latter via prior record) motivate this distinct experiment. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD a2939a99d, CI summary a91007b5 PASS unrelated 31b2f9f. Search commits P-U125 returned none; search/index and historical retrieval incomplete. Independent RH lane, not a Cathedral operator; no changes to gates or protected files.

Physical hypothesis: a vortex coupled to a finite-speed reciprocal mediator might remain localized at compressibility balance, with spontaneous scale selection. Test in 2D vacuum rather than uniform bulk. Units: screening length a, time ma²/hbar, selected density and coupling units alpha=1; all physical parameters are controls, not fundamental predictions. i psi_t=-Delta psi/2+(g rho-u)psi, u_tt=c²(Delta u-u+rho), rho=|psi|². No zeta or prime terms. Matter is nonrelativistic, so only mediator has strict finite propagation speed. E density = |grad psi|²/2 + (|grad u|²+u²+u_t²/c²)/2 + g rho²/2-u rho. Noether local energy flux J=-Re(psi_t* grad psi)-u_t grad u; mass flux j=Im(psi* grad psi). Direct differentiation yields e_t+div J=0, rho_t+div j=0. Thus for compact smooth radial weight W, d integral(W e)/dt=integral(grad W dot J); same mass identity. This is a local measurement, unlike global norm checks.

Exact dilation obstruction: on R² for a sufficiently smooth finite-energy localized stationary harmonic matter wave psi=e^(-i mu t) f(x) with static decaying mediator, u=(1-Delta)^(-1)rho. Eliminated energy E=K+g/2 integral rho²-1/2 integral |rhohat(k)|²/(1+k²) d²k/(2pi)², K=1/2 integral |grad f|². Fixed norm dilation f_lambda(x)=lambda f(lambda x) gives E(lambda)=lambda² K+lambda² g/2 integral rho² -lambda²/2 integral |rhohat(k)|²/(1+lambda² k²) d²k/(2pi)². At a constrained stationary point dE/dlambda at 1 must vanish (assuming dilation admissible). But it equals 2K+g integral rho²-integral |rhohat(k)|²/(1+k²)² d²k/(2pi)² >= 2K+(g-1) integral rho² >0 for g>=1 and nonzero localized f. Hence no nonzero localized stationary harmonic matter solution with static mediator in this regime, including arbitrary vortex winding; independent of c. This is stronger than merely positive energy, but only for this model and class. Does not establish general dispersive scattering, exclude transient localization, or cover rotating time-dependent density/mediator. g<1 not excluded. This is a model-specific obstruction, not evidence against RH itself.

Executed local container: 13 pilot trajectories (approximate energy matching via quadratic phase formula), 17 final trajectories (exact matching of discrete initial kinetic energies to +0.1 using scalar root; pilot golden initial excess was .103251 rather than .1, corrected). Each starts with norm 20, charge-one Gaussian vortex radius parameter 2; static screened initial u and zero u_t. Golden phase is regularized logarithmic spiral (r multiplies phi per turn outside core), generic log phase slope 7, power phase 1.5 r^1.4, two random phase controls; phase masks are prepared, not emergent. All final programmed numerical guards passed. Use smooth radial weight W=1 within r=5, 0 outside r=6.5, quintic transition. Measure integrated energy/mass flux independently from interior mass/energy differences. Time 5, baseline N96 L32 dt .025; refinement N160 L32 dt .0125; enlargement N144 L48 dt .025. Results columns: kind,g,c,N,L,dt,E0, weighted mass loss, weighted energy loss, final mean r², maximum local mass/energy closure errors, max absolute global energy drift. Rounded from actual output.
~~~
vortex 1 1 96 32 .025 5.87034728 4.31460132 2.16614548 22.89695394 .00597824 .00261685 .00016432
vortex 0 1 96 32 .025 1.89147370 .97177182 .36587237 13.55838871 .00163280 .00045643 .00008067
vortex 1 .25 96 32 .025 5.87034728 4.00184848 1.95816065 21.70633798 .00572226 .00256484 .00003731
vortex 1 4 96 32 .025 5.87034728 4.59096069 2.35711863 23.53598726 .00635888 .00116837 .00223227
golden 1 1 96 32 .025 5.97034728 4.31888490 2.25469713 22.94800610 .00599908 .00246036 .00012096
generic 1 1 96 32 .025 5.97034728 4.32818780 2.26379548 23.05749742 .00599324 .00274880 .00013364
power 1 1 96 32 .025 5.97034728 4.32983037 2.26769826 23.07912646 .00599390 .00276247 .00014446
random17 1 1 96 32 .025 5.97034728 4.33828021 2.25629440 23.06755294 .00600191 .00274034 .00014095
random18 1 1 96 32 .025 5.97034728 4.33903682 2.25339005 23.05735429 .00600516 .00274650 .00014132
vortex 1 1 144 48 .025 5.87034728 4.31460190 2.16614445 22.89711097 .00597827 .00261677 .00016432
vortex 1 1 160 32 .0125 5.87034728 4.31424794 2.16608005 22.89652554 .00060184 .00041883 .00004108
vortex 0 1 144 48 .025 1.89147370 .97177183 .36587237 13.55838949 .00163280 .00045643 .00008067
vortex 0 1 160 32 .0125 1.89147370 .97161133 .36587498 13.55801394 .00011920 .00008015 .00002017
golden 1 1 160 32 .0125 5.97034728 4.31851895 2.25602213 22.94710265 .00059691 .00202367 .00002863
generic 1 1 160 32 .0125 5.97034728 4.32783735 2.26372410 23.05705068 .00060389 .00043430 .00003347
power 1 1 160 32 .0125 5.97034728 4.32947954 2.26763390 23.07866116 .00060416 .00040729 .00003612
random17 1 1 160 32 .0125 5.97034728 4.33792939 2.25622817 23.06710910 .00060489 .00038580 .00003531
~~~
All norm errors <1e-8 (pilot max 4.075e-12; final guard). Refined balanced baseline loses 21.57% of total mass in weighted disk, compared with 4.86% attractive control; finite radius loss confirmed by independently integrated current. Baseline domain doubling in area more than twofold gives agreement within 1e-6 absolute weighted mass; refined baseline local mass balance error reduced ~9.9x, energy balance ~6.2x, global energy drift ~4x. Golden phase yields only ~0.45% lower weighted mass loss than random17; differences depend on preparation and do not constitute a uniquely selected golden law. Golden refined local energy closure is worse than others, so tiny energy differences unresolved. No autonomous prime or logarithmic spectrum measured. Limitations: prepared rather than equilibrium vortex, finite time, periodic square, non-dealiased pseudospectral solver, unequal higher spectral moments even after energy matching, no angular momentum conservation check here (square periodic domain), c extremes not separately refined, only two random seeds, no direct RH spiral input (avoids encoding target), no independent CI or lab validation. No general scattering claim.

## Executed final script /tmp/u125.py
~~~python
import numpy as np, json
from scipy.optimize import brentq
from scipy.fft import fft2,ifft2,fftfreq

def run(g=1.,c=1.,kind='vortex',N=96,L=32.,dt=.025,T=5.,seed=17):
 dx=L/N; x=(np.arange(N)-N//2)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); R=np.hypot(X,Y); th=np.arctan2(Y,X); k=2*np.pi*fftfreq(N,dx); kx=k[:,None]; ky=k[None,:]; K=kx*kx+ky*ky
 def I(a):return float(np.sum(a)*dx*dx)
 def grad(a):
  f=fft2(a);return ifft2(1j*kx*f),ifft2(1j*ky*f)
 p=(X+1j*Y)/2*np.exp(-R**2/8);p*=np.sqrt(20/I(abs(p)**2));rho=abs(p)**2
 if kind!='vortex':
  z=np.sqrt(R*R+.7**2);env=R/z*np.exp(-R**2/32)
  if kind=='golden':f=env*np.cos(th-2*np.pi/np.log((1+np.sqrt(5))/2)*np.log(z))
  elif kind=='generic':f=env*np.cos(th-7*np.log(z))
  elif kind=='power':f=env*np.cos(th-1.5*z**1.4)
  else:
   rng=np.random.default_rng(seed);f=env*sum(np.cos(th-j*z+rng.uniform(0,2*np.pi))/j for j in range(1,7))
  def KE(a):
   px,py=grad(p*np.exp(1j*a*f));return I(abs(px)**2+abs(py)**2)/2
  K0=KE(0);amp=brentq(lambda a:KE(a)-K0-.1,0,2);p*=np.exp(1j*amp*f)
 u=ifft2(fft2(rho)/(1+K)).real;v=np.zeros_like(u);om=c*np.sqrt(1+K);co=np.cos(om*dt/2);si=np.sin(om*dt/2);ph=np.exp(-1j*dt*K/4)
 q=np.clip((R-5)/1.5,0,1);W=1-10*q**3+15*q**4-6*q**5;wr=-30*q*q*(1-q)**2/1.5;wx=wr*X/np.maximum(R,1e-30);wy=wr*Y/np.maximum(R,1e-30)
 def obs():
  r=abs(p)**2;px,py=grad(p);ux,uy=grad(u);ux=ux.real;uy=uy.real
  E=(abs(px)**2+abs(py)**2)/2+(ux*ux+uy*uy+u*u+v*v/c**2)/2+g*r*r/2-u*r
  pt=-1j*(ifft2(K*fft2(p))/2+(g*r-u)*p);Jx=-(pt.conj()*px).real-v*ux;Jy=-(pt.conj()*py).real-v*uy;jx=(p.conj()*px).imag;jy=(p.conj()*py).imag
  return np.array([I(r),I(E),I(W*r),I(W*E),I(wx*jx+wy*jy),I(wx*Jx+wy*Jy),I(R*R*r)/I(r)])
 def free():
  nonlocal p,u,v
  p=ifft2(fft2(p)*ph);U=fft2(u);V=fft2(v);u=ifft2(co*U+si/om*V).real;v=ifft2(co*V-om*si*U).real
 a=obs();b=a.copy();flux=np.zeros(2);err=np.zeros(2);glob=np.zeros(2);step=round(.1/dt)
 for i in range(1,round(T/dt)+1):
  free();r=abs(p)**2;p*=np.exp(-1j*dt*(g*r-u));v+=dt*c*c*r;free()
  if i%step==0:
   d=obs();flux+=step*dt*(b[4:6]+d[4:6])/2;err=np.maximum(err,abs(d[2:4]-a[2:4]-flux));glob=np.maximum(glob,abs(d[:2]-a[:2]));b=d
 assert glob[0]<1e-8 and glob[1]<.003 and err[0]<.025 and err[1]<.03,(glob,err)
 return dict(g=g,c=c,kind=kind,N=N,L=L,dt=dt,T=T,seed=seed,initial=a.tolist(),final=b.tolist(),integrated_flux=flux.tolist(),max_local_balance_error=err.tolist(),max_global_error=glob.tolist())
if __name__=='__main__':
 cases=[dict(g=g,c=c) for g,c in [(1,1),(0,1),(1,.25),(1,4)]]+[dict(g=1,kind=k) for k in ['golden','generic','power','random']]+[dict(g=1,kind='random',seed=18),dict(g=1,N=144,L=48),dict(g=1,N=160,L=32,dt=.0125),dict(g=0,N=144,L=48),dict(g=0,N=160,L=32,dt=.0125)]
 cases += [dict(g=1,kind=k,N=160,L=32,dt=.0125) for k in ['golden','generic','power','random']]
 for case in cases:print(json.dumps(run(**case)),flush=True)
~~~
Replay OPENBLAS_NUM_THREADS=1 python u125.py. Pilot used same script without brentq import and extra four refined controls, replacing the KE/root block by:
~~~python
  fx,fy=grad(f);px,py=grad(p);A=I(rho*(fx.real**2+fy.real**2))/2;B=I((p.conj()*px).imag*fx.real+(p.conj()*py).imag*fy.real);p*=np.exp(1j*(.2/(np.sqrt(B*B+.4*A)+B))*f)
~~~
Manager / RESUME HERE: do not repeat prepared phase comparisons. The balanced static-mediator stationary vortex route is excluded on R² by dilation, not just a failure to converge. Next distinct test: in attractive regime g<1 solve localized radial stationary states and measure whether normalized dilation stiffness/normal-mode spectral spacing varies with independent mass/coupling (null generic scale selection); compare spontaneous spectrum only after equilibrium and finite domain checks. Or investigate rotating mediator relative equilibria, which the obstruction does not cover. No fundamental discovery merits notification; no schedule or gate change.
