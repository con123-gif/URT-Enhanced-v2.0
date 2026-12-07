# P-U131 — causal force reversal and dispersive tail
2026-12-07. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic frozen-source model and finite numerical results only. P1/G1 remain open. U130 (31266db) live note and commit read; AGENTS, excerpts of state/log/protocol/continuity/BOARD read; unrelated latest CI PASS 7f5d41b, run 47901534958. Search "retarded" found U27, U32, PCT48 and U128, not fully audited. Historical retrieval incomplete. Independent physics lane; no native Cathedral claim or gate change. No priority claim.

Hypothesis: delayed wave mediation might provide a new source of alternating attraction/repulsion and scale selection missed by U130's monotone static force. Use U130 dimensionless Schrödinger–Klein–Gordon system i psi_j,t=-Delta psi_j/2-u psi_j; u_tt=c²(Delta u-u+rho1+rho2). Units screening length a, time ma²/hbar. All fields start at zero, not at the static solution. Distinguishable components; no zeta, primes or RH in evolution. Material parameters and preparations are selected, not derived from URT.

Exact clamped-source prediction: for fixed compact densities, the Fourier solution is u_hat(k,t)=rho_hat(k)[1-cos(sqrt(1+k²)ct)]/(1+k²). The force on the left from the right is integral rho_L partial_x u_R. For equal radial profiles with centers distance d apart, tau=ct, mass M, radial Fourier transform R(k) centered at origin, its continuum expression is
F(tau)=integral d²k/(2pi)² |R(k)|² k_x sin(k_x d) [1-cos(tau sqrt(1+k²))]/(1+k²).
Exact finite propagation for the continuum Klein–Gordon equation gives zero force for tau<d-2A when support radius A. F_static is the U130 screened attraction. Unlike that static force, the causal transient need not be attractive. In fact, for fixed d, smooth compact radial profiles and tau→infinity on R², stationary phase at k=0 gives F(tau)-F_static = M² d cos(tau)/(2pi tau²) + O(tau^-3). Derivation: real amplitude has leading M² d k_x²; phase sqrt(1+k²)=1+|k|²/2+O(k⁴). Oscillatory Gaussian moment integral of k_x² exp(i tau |k|²/2) in 2D equals -2pi/tau² (defined by Gaussian regularization). Smooth rapidly decaying amplitude away from the stationary point admits integration by parts. Minus sign from 1-cos yields stated tail. This is a conventional massive-wave dispersive effect, not an arithmetic spectrum or an RH threshold. Frozen source and receiver require external clamping; do not infer autonomous bound orbit or conservation for externally switched experiment. Physical test: measure sign of force following abrupt activation of a screened mediator; arrival scales with d/c, ring frequency tends to c/a in dimensional units and force approaches the static value algebraically.

Executed six exact-in-time spatial Fourier frozen-source traces on three grids, two distances, tau in [0,20], sample .05. A=2,M=5. Finest enlarged N320,L40 results:
d=6 static .009611564697335928, max prefront normalized leakage 1.589e-7, peak F/F_static +22.3723401964 at tau9.15, minimum -19.0161217922 at tau6.85.
d=8 static .0011111831741668471, max prefront normalized leakage 8.691e-7, peak +126.991690637 at tau10.4, minimum -144.142724216 at tau12.65.
Same dx N256,L32 extrema differ by <4e-6 in normalized units. Coarse prefront leakage 2.54e-4 and .001373 respectively. Force reversal is genuine in clamped model; not evidence of a geometric spacing. Normalization by exponentially small static force magnifies ratios. Absolute finest peak forces are ~.215 and .141; minima ~-.183 and -.160. The static noncausal preparation is the null control. Since initial density is unchanged by phase, clamped force is exactly independent of spiral phase, with no need to rerun masks.
Tail test on N1024 and 1536,L256,d6, tau=2pi*j (j=8,12,16,20), scaled transient (F-F_static) tau²/(25*6/(2pi)): coarse .9074794,.9587020,.9767349,.9851000; refined .9074828,.9587032,.9767357,.9851005. Agreement improves with time as predicted; finite-domain test only before periodic return. No fitted coefficient.

Executed 22 nonlinear coupled/self-only trajectories (11 paired tests): 5 masks on each of two resolutions plus one enlarged-domain plain pair, c=4,d=6,T=1.5. Initial u=u_t=0. Masks each add .1 kinetic energy per species except unmodulated plain. Measure mean inward momentum increment shared minus self-only. Refined N192,L32,dt=.00625:
kind | t=.25 | t=.5 | t=1.375 | t=1.5
plain | 1.416609e-6 | .000336639788 | .039274993096 | .036934226138
golden | 1.434897e-6 | .000338761725 | .039265176386 | .036920854580
power | 1.442406e-6 | .000338201168 | .039363849998 | .037007339955
random17 | 1.446007e-6 | .000335825460 | .039336472318 | .036951748966
random18 | 1.401996e-6 | .000345990313 | .039282425903 | .036964201652
At t1.375 all five differ by <.26% of plain, golden not favored. Plain enlarged N240,L40 gives .039275007510, coarse N128,L32,dt=.0125 gives .039268329311. Plain energy drift .001448 coarse vs .000362 refined (~4x reduction); largest refined momentum drift 2.031e-6 (golden), norm drift <9.3e-13. Observables sampled every .125; this is not a certified max over continuous time. At .25 a small positive increment occurs before the frozen gap time .5: Schrödinger matter has instantaneous tails, so mediator causal speed does NOT imply strict causality of the full model. No claim of faster-than-light signalling in nature. The reduced inward momentum from t1.375 to t1.5 is not by itself a force-sign measurement. No autonomous separation or stable geometric mode demonstrated.

Limitations: selected parameters, abrupt clamped switch, finite periodic domains, non-dealiased split-step, prepared compact vortices rather than equilibria, two random seeds, phase energy matched but currents not matched, distinguishable species exclude coherent cross interference, nonrelativistic matter. No direct golden tunnel or arithmetic spectrum; no independent CI/laboratory validation. No result warrants fundamental-discovery notification. Next distinct test: coherent same-field interference with independently stationary packets and matched relative phase, not another fixed-source scan. Manager audit before promotion.

## Reproducibility
Extract fenced Python as u131.py. Executed in Python sandbox, code below consolidates the executed cells and adds guard checks for reruns. No CI claim.
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.optimize import brentq
def setup(N,L,d):
 dx=L/N;x=(np.arange(N)-N//2)*dx;X,Y=np.meshgrid(x,x,indexing='ij');k=2*np.pi*fftfreq(N,dx);kx=k[:,None];ky=k[None,:];K=kx*kx+ky*ky
 def I(a):return np.sum(a)*dx**2
 def grad(p):f=fft2(p);return ifft2(1j*kx*f),ifft2(1j*ky*f)
 def profile(s,kind):
  xx=X-s*d/2;r=np.hypot(xx,Y);z=np.minimum((r/2)**2,1);p=(xx+1j*s*Y)/2*np.exp(-z/np.maximum(1-z,1e-100));p*=np.sqrt(5/I(abs(p)**2))
  if kind!='plain':
   h=np.sqrt(r*r+.2**2);th=np.arctan2(Y,xx);env=r/h
   if kind=='golden':f=env*np.cos(th-2*np.pi/np.log((1+np.sqrt(5))/2)*np.log(h))
   elif kind=='power':f=env*np.cos(th-h**1.4)
   else:
    rng=np.random.default_rng(int(kind[6:]));f=env*sum(np.cos(th-j*h+rng.uniform(0,2*np.pi))/j for j in range(1,6))
   def ke(q):a,b=grad(q);return I(abs(a)**2+abs(b)**2)/2
   e=ke(p);a=brentq(lambda a:ke(p*np.exp(1j*a*f))-e-.1,0,4);p*=np.exp(1j*a*f)
  return p
 return dx,kx,ky,K,I,grad,profile
def frozen(N,L,d):
 dx,kx,ky,K,I,grad,p=setup(N,L,d);a=abs(p(-1,'plain'))**2;b=abs(p(1,'plain'))**2
 w=(fft2(a).conj()*fft2(b)*1j*kx/(1+K)).real*dx**2/N**2
 om=np.sqrt(1+K);static=w.sum();times=np.arange(0,20.0001,.05)
 f=np.array([np.sum(w*(1-np.cos(om*t))) for t in times])/static
 pre=np.max(abs(f[times<=d-4]));j=np.argmax(f);jmin=np.argmin(f)
 print(N,L,d,static,pre,times[j],f[j],times[jmin],f[jmin],[(t,round(f[round(t/.05)],6)) for t in [2,3,4,5,6,7,8,10,12,15,20]])
 return pre,f
def dynamic(N,L,d,c,dt,kind,cross):
 dx,kx,ky,K,I,grad,profile=setup(N,L,d);p=np.array([profile(-1,kind),profile(1,kind)])
 source=lambda r:np.sum(r,axis=0,keepdims=True) if cross else r
 u=np.zeros_like(source(abs(p)**2));v=u.copy();om=c*np.sqrt(1+K);co=np.cos(om*dt/2);si=np.sin(om*dt/2);ph=np.exp(-1j*dt*K/4)
 def obs():
  r=abs(p)**2;px,py=grad(p);ux,uy=grad(u)
  P=np.array([I((p[j].conj()*px[j]).imag) for j in range(2)])
  E=I(np.sum(abs(px)**2+abs(py)**2,axis=0)/2)+I(np.sum((abs(ux)**2+abs(uy)**2+u*u+v*v/c**2)/2,axis=0))-I(np.sum(u*r,axis=0))
  Ptot=P.sum()-I(np.sum(v*ux.real,axis=0))/c**2
  return P,E,Ptot,np.array([I(a) for a in r])
 def free():
  nonlocal p,u,v
  p=ifft2(fft2(p)*ph);U=fft2(u);V=fft2(v);u=ifft2(co*U+si/om*V).real;v=ifft2(co*V-om*si*U).real
 p0,e0,pt0,m0=obs();out={};em=pm=mm=0.;T=1.5
 for j in range(round(T/dt)):
  free();r=abs(p)**2;p*=np.exp(1j*dt*u);v+=dt*c*c*source(r);free()
  if (j+1)%round(.125/dt)==0:
   pp,ee,pt,mmass=obs();out[round((j+1)*dt,6)]=(pp-p0).tolist();em=max(em,abs(ee-e0));pm=max(pm,abs(pt-pt0));mm=max(mm,max(abs(mmass-m0)))
 return out,em,pm,mm
def pair(N,L,dt,kind,c=4):
 a=dynamic(N,L,6,c,dt,kind,True);b=dynamic(N,L,6,c,dt,kind,False)
 out={t:float(np.mean((np.array(a[0][t])-np.array(b[0][t]))*[1,-1])) for t in a[0]}
 print('dynamic',N,L,dt,kind,c,out,'errors',a[1:],b[1:],flush=True)
 return out,a[1:],b[1:]
def tail(N,L,d):
 dx,kx,ky,K,I,grad,p=setup(N,L,d);a=abs(p(-1,'plain'))**2;b=abs(p(1,'plain'))**2
 w=(fft2(a).conj()*fft2(b)*1j*kx/(1+K)).real*dx**2/N**2
 om=np.sqrt(1+K);static=w.sum()
 for j in [8,12,16,20]:
  t=2*np.pi*j
  f=-np.sum(w*np.cos(om*t))
  print(N,L,d,t,f*t*t/(25*d/(2*np.pi)))
if __name__=='__main__':
 for N,L in [(128,32),(256,32),(320,40)]:
  for d in [6.,8.]:
   pre,f=frozen(N,L,d)
   assert pre<.003 and f.min()<-10 and f.max()>10
 for N,L,dt in [(128,32,.0125),(192,32,.00625),(240,40,.00625)]:
  for kind in (['plain','golden','power','random17','random18'] if N!=240 else ['plain']):
   out,a,b=pair(N,L,dt,kind)
   assert max(a[0],b[0])<.002 and max(a[1],b[1])<.001 and max(a[2],b[2])<1e-9
 tail(1024,256,6.)
 tail(1536,256,6.)
~~~
