# P-U47 — self-bound optical waves: quadrupole peak versus radiation — 2026-12-03

Manager handoff: P1/G1 OPEN. Resume U46 (0704578975fea6b1148a2d903cc9a40e0ca979a7), moment closure deteriorates for freely evolving prepared Gaussians. Read root AGENTS, leading state/log/protocol/continuity, BOARD M53 tail, U46. Separate Cathedral CI PASS bf1c872 run 47220673712, not a test of this lane. Broader archive search incomplete. No protected files, schedules, queue, board or prior evidence changed.

## Hypothesis and independently derived observable
Can a self-bound beam supply a persistent quadrupole frequency that could synchronize relative orbital phase, instead of merely responding to a prepared ellipse? Same nondimensional conservative nonlocal paraxial wave equation i A_z = -laplacian(A)/2 - (K*|A|²+Vext)A, power 10. Propagation distance z is not laboratory time. Compute stationary beam A=e^(-i mu z)u, real u, by normalized preconditioned descent. No arithmetic or golden geometry input. Apply weak quadrupole phase kick and compare its finite-window spectrum to driven response. A prescribed rotating tide Vext=eps Re[(Q+iU)exp(-i omega z)] tests susceptibility, NOT a reciprocal autonomous orbit. Q=(x²-y²)exp(-r²/18), U=2xy exp(-r²/18). Drive pattern rotates at omega/2. Observable q=<Q+iU>. Exact power conservation and work equation E'=-integral rho partial_z Vext; E includes external potential. For a localized solitary beam on the infinite plane, the far-field linearized rotating-frame equation is i eta_z=(-laplacian/2-mu)eta (conjugate branch has opposite frequency); the radiation continuum starts at |mu| when mu<0. A finite-box free-response peak above this threshold is not evidence of a discrete internal mode; embedded modes are not excluded by this argument. A true isolated internal mode should have box-independent frequency and a persistent local response after radiation leaves. This is a physical discriminant, not an RH equivalent.

## Executed local Python certificate
Four self-consistent stationary preparations; 19 completed primary time evolutions (last random no-drive control timed out), plus three separate free-kick box-size evolutions. All completed coded assertions passed. Largest stationary residual 2.00e-9; largest completed normalized energy-minus-work deviation 3.74e-7. The stationary descent is not physical time evolution. Results (coherent response mean |<q exp(-i omega z)>| over z=40..60; units nondimensional):

| N,dt,material | mu | free peak omega (0..120) | drive .75 omega | drive omega | drive 1.25 omega | no drive |
|---|---:|---:|---:|---:|---:|---:|
|96,.05,Gaussian|-.09253836914|.233512735|.18696455|.11360630|.08366791|7.08e-16|
|128,.025,Gaussian|-.09253836914|.233514079|.18696584|.11360784|.08366943|2.08e-15|
|96,.05,power-law Fourier|-.03759398124|.171342163|.20913212|.13236136|.09050165|2.39e-15|
|96,.05,random mix|-.09568208337|.236851207|.18211052|.11173459|.08355136|not completed|

The lower detuned response exceeds response at the nominal peak by 1.646x for refined Gaussian. All measured full-window peak estimates exceed infinite-plane radiation threshold; peak variation with material is large. Fixed box refinement alone misleadingly stabilizes nominal peak. Stronger test: maintain grid spacing .375, change square side L=36,48,60, dt=.06, observation interval .18. Hanning windowed dominant local frequency measured separately in first and second 60 units. Results:
|L|mu|early peak|late peak|early rms|late rms|
|---|---:|---:|---:|---:|---:|
|36|-.09253836914|.146778652|.174585722|.03594549|.03650529|
|48|-.09254172323|.094832016|.228237002|.03341742|.02386190|
|60|-.09254174680|.087415185|.300882219|.03284590|.01637038|

Max energy drift for box study 2.494e-8. Largest box shows late local RMS 50.2% lower than early. The weak residual of the stationary beam and fixed-box refinement are NOT a certificate of a persistent quadrupole frequency; time-window and cavity variation dominate. The very early L60 frequency is below threshold but finite-window resolution is coarse (~.1047 angular units); cannot exclude a separate weak bound mode. The measured peaks are estimator-dependent finite-window peaks, not eigenvalues. No autonomous angular lock tested. Retire this particular optical peak as an arithmetic/spiral selector: no resonant enhancement at nominal peak and no robust box/window frequency. Not a proof against all optical internal modes or all physical RH hypotheses.

Limitations/decisions: investigator selected constitutive response, power, weak kick, tide profile, drive frequencies relative to measured peak, seed, box sizes, and windowing. A 200s primary batch timed out before final random no-drive result; not counted. No continuum radiation boundary, independent replay, actual two-soliton orbital backreaction, direct interacting RH/golden spiral or laboratory validation. Free full-window estimator subtracts real mean via view; does not affect frequency or drive result, but reported free peak amplitude (not used here) is demeaned. No claim of novelty or new fundamental law. No user notification warranted.

## Reproduction
Save as u47.py; OPENBLAS_NUM_THREADS=1 python u47.py (allow more than 200 seconds or split cases). Local NumPy/SciPy. For box study call boxstudy(). Code reproduces original executed routines including separate box wrapper.
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq,rfft,rfftfreq
from scipy.optimize import minimize_scalar

def setup(N=96,kind=0,L=36.):
 d=L/N;P=10.;x=(np.arange(N)-N//2)*d;X,Y=np.meshgrid(x,x,indexing='ij');r2=X*X+Y*Y;k=2*np.pi*fftfreq(N,d);k2=k[:,None]**2+k[None,:]**2;s=1.5
 rng=np.random.default_rng(4703);a=rng.uniform(.2,.8);s1,s2=rng.uniform(.7,1.3,2)*s
 if kind==0:K=np.exp(-s*s*k2/2)
 elif kind==1:K=(1+s*s*k2)**(-1.5)
 else:K=a*np.exp(-s1*s1*k2/2)+(1-a)*(1+s2*s2*k2)**(-1.5)
 def V(A):return ifft2(K*fft2(abs(A)**2)).real
 def norm(A):return A*np.sqrt(P/(d*d*np.sum(abs(A)**2)))
 A=norm(np.exp(-r2/5))
 for j in range(2500):
  H=ifft2(.5*k2*fft2(A)).real-V(A)*A;mu=d*d*np.sum(A*H)/P;res=np.sqrt(d*d*np.sum((H-mu*A)**2)/P)
  if res<2e-9:break
  A=norm(A-.6*ifft2(fft2(H-mu*A)/(1+.5*k2)).real)
 print('stationary',N,kind,j,mu,res,'rms radius',np.sqrt(d*d*np.sum(r2*A*A)/P),flush=True);assert res<1e-7 and mu<0
 Q=(X*X-Y*Y)*np.exp(-r2/18);U=2*X*Y*np.exp(-r2/18);obs=Q+1j*U
 def run(dt,T,omega=0,eps=0,kick=0):
  B=A*np.exp(1j*kick*Q);kin=np.exp(-.5j*dt*k2);step=round(.2/dt);rec=[];E=[];mass=[];work=0.;Wprev=0.
  def field(t):return eps*(Q*np.cos(omega*t)+U*np.sin(omega*t))
  def rate(t):return eps*omega*(-Q*np.sin(omega*t)+U*np.cos(omega*t))
  def sample(t):
   rho=abs(B)**2;f=fft2(B);energy=d*d*(.5*np.sum(k2*abs(f)**2)/N**2-.5*np.sum(rho*V(B))-np.sum(rho*field(t)))
   rec.append(d*d*np.sum(rho*obs)/P);E.append(energy);mass.append(d*d*np.sum(rho));return -d*d*np.sum(rho*rate(t))
  Wprev=sample(0);worklist=[0.];v=V(B)
  for i in range(1,round(T/dt)+1):
   t=(i-.5)*dt;ext=field(t);B*=np.exp(.5j*dt*(v+ext));B=ifft2(kin*fft2(B));v=V(B);B*=np.exp(.5j*dt*(v+ext))
   if i%step==0:
    W=sample(i*dt);work+=(W+Wprev)*step*dt/2;Wprev=W;worklist.append(work)
  q=np.array(rec);E=np.array(E);err=max(abs(E-E[0]-worklist))/max(1,abs(E[0]));assert max(abs(np.array(mass)-P))<1e-8 and err<.003
  return q,err
 return run

def experiment(N,kind,dt):
 run=setup(N,kind);q,e=run(dt,120,kick=.006);t=np.arange(len(q))*.2;v=q.real;v-=v.mean();w=np.hanning(len(v));f=2*np.pi*rfftfreq(len(v),.2);y=abs(rfft(v*w));i=np.argmax(y[1:])+1
 def score(o):return abs(np.sum(v*w*np.exp(-1j*o*t)))
 om=minimize_scalar(lambda o:-score(o),bounds=(max(.001,f[i]-.06),f[i]+.06),method='bounded').x
 print('free',N,kind,dt,'omega',om,'energy',e,'peak',max(abs(q)),flush=True)
 for ratio,amp in [(0.75,.001),(1,.001),(1.25,.001),(1,0)]:
  z,er=run(dt,60,omega=om*ratio,eps=amp);ts=np.arange(len(z))*.2;late=ts>=40;resp=abs(np.mean(z[late]*np.exp(-1j*om*ratio*ts[late])));rms=np.sqrt(np.mean(abs(z[late])**2))
  print('drive',N,kind,dt,ratio,amp,'coherent',resp,'rms',rms,'work error',er,flush=True)

def boxstudy():
 for L,N in [(36,96),(48,128),(60,160)]:
  run=setup(N,0,L);q,e=run(.06,120,kick=.006);t=np.arange(len(q))*.18
  for lo,hi in [(0,60),(60,120)]:
   m=(t>=lo)&(t<=hi);v=q.real[m].copy();v-=v.mean();w=np.hanning(len(v));f=2*np.pi*rfftfreq(len(v),.18);i=np.argmax(abs(rfft(v*w))[1:])+1
   om=minimize_scalar(lambda o:-abs(np.sum(v*w*np.exp(-1j*o*t[m]))),bounds=(max(.001,f[i]-.1),f[i]+.1),method='bounded').x
   print('window',L,lo,hi,om,np.sqrt(np.mean(v*v)),e,flush=True)

if __name__=='__main__':
 for N,kind,dt in [(96,0,.05),(128,0,.025),(96,1,.05),(96,2,.05)]:experiment(N,kind,dt)
~~~

RESUME HERE: do not repeat optical peak matching as universal spiral evidence. Next distinct lane test: locally conserved wave propagation on a self-generated geometry with two interacting angular/radial channels, seeking independently generated multiplicative spacing; contrast real physical length and log coordinate with scale-free and random controls. Alternatively establish a genuine isolated mode via linearized spectral calculation and open boundary before any optical claim. Manager audit scope of radiation threshold and finite-window estimator, not a new fundamental result.
