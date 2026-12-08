# I150 — saturable diffraction clock and strict scale-rate drift (2026-12-08)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped continuum identities, pending manager audit; P1/G1 OPEN. Preflight AGENTS a45bff80, continuity 61459cfd, state 91e1c96f, native log 4fccb595, protocol ca67d897, separate native CI summary 3f8c04eb (2026-12-08 01:57:30Z, not I150 validation), BOARD M151 5e597627cec9835cf4045b40fb47c8002a5b2371, I149 d4ee8d2cd35ace9e810e331fe4ee8b355275eb23, PCE141 b3384e6469df150e044c040862aded2f3b4b17d5. M151 accepts I149 scoped virial/lens algebra. PCE141 already derived cubic-quintic saturation energy lower bound, initial virial crossing and continuous material covariance. Do not claim rediscovery or redo its bracket experiment. Here the distinct question is whether a genuinely bounded rational focusing constitutive law preserves an exact constant log-scale rate at marginal energy, and a nonperturbative moment-only lower bound on drift. Current conversation supplies original arithmetic geometry; historical full transcripts, auxiliary archive and native ledgers not exhaustively recovered. No physical gate or old work changed.

## Model and exact prediction

In dimensionless calibrated diffraction units take smooth decaying finite-variance solution on R²:
i u_t=-Delta u/2+f(rho)u, rho=|u|², f(rho)=-rho/(1+h rho), h>0.
M=int rho, K=int |grad u|²/2, F(rho)=(log(1+h rho)-h rho)/h², H=K+int F. M,H conserved; this is an assumed material response, not an arithmetic fit. In dimensional units coefficient D/2 of diffraction, g of low-intensity Kerr response and inverse saturation density h_phys are independently calibrated: length unit L, time L²/D, intensity D/(g L²), h=h_phys D/(g L²). h*rho dimensionless. No measured constants inserted as RH inputs.

I=int |x|² rho, I'=2 Im int x·conj(u)grad u; differentiation by the momentum balance or dilation u_lambda=lambda u(lambda x) gives I''=4K+4 int(rho f-F)=4H+4 int G(rho), G=rho f-2F. Write x=h rho and G=(2x-x²/(1+x)-2 log(1+x))/h². Its derivative w.r.t. x is x²/(h²(1+x)²) and second derivative is 2x/(h²(1+x)³). Therefore G strictly positive for rho>0, convex; no small-intensity assumption. In fact G~h rho³/3 at small h rho. By Markov's inequality the disk radius sqrt(2I/M) contains at least M/2; area B=2pi I/M. Jensen plus monotonicity gives int G>=B G(M/(2B))>0. Consequently, with b=sqrt(I/I0), tau=int_0^t b^-2 dt, z=log b,
 dz/dtau=I'/(2I0), d/dt(dz/dtau)=2(H+int G)/I0 >=2(H+B G(M/(2B)))/I0.
This is a falsifiable lower bound requiring only calibrated response, energy, total action and radius moment. For H>=0 and M>0, the rate is strictly increasing. Thus no exactly constant log-scale rate on any regular nonempty interval, even at zero energy, unlike the critical cubic I149 case. With real initial data at H=0, rate starts zero then becomes positive without curvature seed. If H=0 on global regular finite-variance trajectory, I' eventually positive: otherwise I nonincreasing, B bounded above and B G(M/(2B)) has positive lower bound (G convex, G(0)=0 implies B G(c/B) nonincreasing in B), contradicting I'<=0. For H>0, I>=I0+I'(0)t+2Ht², so total forward diffraction clock finite conditional on global regularity. H=0: no claim about finite or infinite total tau, asymptotic constant slope, recurrent internal modes, pointwise amplitudes, or other laws. H<0 not excluded. Independent energy bound F>=-rho/h implies K<=H+M/h and by integration by parts M²<=2IK, so I>=M²/[2(H+M/h)] for regular nonzero states; not a pointwise bound or proof of global existence. In limit h->0 G->0, recovering the cubic marginal law. A different focusing subcritical power f=-rho^s,s<1 also has G=(s-1)F>0; positive drift therefore not unique to saturation, let alone RH.

Bench test: calibrate D,g,h_phys and initial field independently, launch real envelopes at independently determined H=0 plus powers bracketing it and matched profile controls. Measure I(t), action, H and material intensity law, compare clock-rate slope with measured int G and lower bound. Cubic marginal comparison predicts zero slope; saturation predicts strictly positive slope, but only if energy and aperture are controlled. Clock rate is a variance diagnostic, not directly measured frequency of field oscillation. A marginal launch is deliberately chosen here, not autonomous energy selection; laboratory loss, nonlocality, aperture, uncertainty in phase and energy must be checked. No arithmetic frequencies, no physical law identification, no novelty claim for standard virial machinery.

## Executed certificate

Local container NumPy/SciPy periodic split-step, 21 profiles x two resolutions = 42 completed paired trajectories, T=.8, L=18, N=128/192 and dt=.004/.002. First process timed out after 17 complete pairs; reran remaining four pairs separately with same parameters, no relaxed tolerances. No failed assertions in completed pairs; not claiming first interrupted trajectory completed. All 21 completed pairs passed programmed energy, mass, edge, integrated virial and coarse/fine comparisons, and saturation Jensen bound at sampled times. Fine max normalized virial residual 3.294e-8, H/M discrepancy 1.983e-8, relative action discrepancy 1.826e-13, edge mass fraction 9.516e-9. Gaussian h=.1, marginal M=6.42512485, I/I0=1.00089168, rate=.00113124804; h=.4 M=6.88046090, rate=.00433034600. Power envelope h=.1/.4 marginal rates .00433025170/.0158346022; seeded random amplitude modulation .00130365502/.00497407262. Cubic marginal rates numerically zero, free Gaussian .05, subcritical power Gaussian .0125154270. Gaussian h=.1 mass .8 and 1.2 times marginal H/M=.0245582847 and -.0243447125; rates .0105474867 and -.00810938890 respectively. Different laws/profiles not energy-and-action matched simultaneously (marginal cases H=0 only; free not marginal). Saturation root is investigator-selected launch mass, not fitted arithmetic or spontaneous selection. Fixed box, joint grid/time refinement, one RNG seed, random amplitude not random phase, same solver, short windows, integrated rather than direct derivative readout, no independent laboratory or new CI validation. Periodic-domain numerics approximate R² moment identity. No spectrum measured.

Replay (same equations, assertions and profiles; run as a whole or split profiles[:17] and profiles[17:] to avoid per-process timeout):
~~~python
import numpy as np
from numpy.fft import fft2,ifft2,fftfreq
from scipy.optimize import brentq
from scipy.integrate import cumulative_trapezoid as ct
rng=np.random.default_rng(150); ph=rng.uniform(0,2*np.pi,4)
def run(N,dt,profile,law,h,mult):
 L=18.;dx=2*L/N;x=np.arange(N)*dx-L;X,Y=np.meshgrid(x,x,indexing='ij');r2=X*X+Y*Y;k=2*np.pi*fftfreq(N,dx);k2=k[:,None]**2+k[None,:]**2
 integ=lambda a: dx*dx*np.sum(a)
 u=np.exp(-r2/8) if profile!='power' else (1+r2/16)**-4
 if profile=='random':u=u*(1+.08*sum(np.cos(a*X/2+b*Y/2+p) for (a,b),p in zip([(1,0),(0,1),(1,1),(2,-1)],ph)))
 u=u/np.sqrt(integ(u*u));u=u.astype(complex)
 def fg(r):
  if law=='sat':
   F=(np.log1p(h*r)-h*r)/h**2;f=-r/(1+h*r)
  elif law=='cubic':F=-r*r/2;f=-r
  elif law=='power':F=-r**1.75/1.75;f=-r**.75
  else:F=np.zeros_like(r);f=F
  return F,f,r*f-2*F
 def obs(u):
  rho=abs(u)**2;F,f,G=fg(rho);K=dx*dx*np.sum(k2*abs(fft2(u))**2)/N**2
  return integ(rho),integ(r2*rho),K/2+integ(F),integ(G),integ(rho*(r2>(.8*L)**2))
 root=brentq(lambda M:obs(np.sqrt(M)*u)[2]/M,.001,100) if law!='free' else 10.
 u*=np.sqrt(root*mult);M,I,H,G,_=obs(u);T=.8;steps=round(T/dt);d=T/steps;lin=np.exp(-.5j*k2*d);ts=[];Is=[];Gs=[];errs=[];edges=[];mass=[]
 for j in range(steps+1):
  if j%4==0 or j==steps:
   m,i,e,g,edge=obs(u);ts.append(j*d);Is.append(i);Gs.append(g);errs.append(abs(e-H)/M);edges.append(edge/M);mass.append(abs(m-M)/M)
  if j==steps:break
  u*=np.exp(-.5j*d*fg(abs(u)**2)[1]);u=ifft2(lin*fft2(u));u*=np.exp(-.5j*d*fg(abs(u)**2)[1])
 ts=np.array(ts);Is=np.array(Is);Gs=np.array(Gs);rate=ct(4*(H+Gs),ts,initial=0)/(2*I);pred=I+ct(2*I*rate,ts,initial=0);err=max(abs(Is-pred))/I;clock=ct(I/Is,ts,initial=0)[-1]
 assert max(errs)<2e-5 and max(mass)<1e-10 and max(edges)<2e-5 and err<2e-4,(profile,law,h,mult,err,max(errs),max(edges))
 if law=='sat':
  a=2*np.pi*Is/M;rho=M/(2*a);lower=a*fg(rho)[2];assert min(Gs-lower)>-1e-8
  if mult==1:assert abs(H/M)<1e-10 and rate[-1]>0 and Is[-1]>I
 if law=='cubic' and mult==1:assert abs(H/M)<1e-10 and abs(Is[-1]/I-1)<2e-4
 return np.array([M,H/M,Is[-1]/I,rate[-1],clock,err,max(errs),max(mass),max(edges)])
profiles=[(p,'sat',h,m) for p in ['gauss','power','random'] for h,m in [(.1,.8),(.1,1),(.1,1.2),(.4,1)]]+[(p,l,.1,1) for p in ['gauss','power','random'] for l in ['cubic','power','free']]
rows=[]
for pr in profiles:
 a=run(128,.004,*pr);b=run(192,.002,*pr);assert max(abs(a[2:5]-b[2:5]))<.002,(pr,a,b);rows.append(b);print(pr, b,flush=True)
print('MAX ERRORS',np.max(np.array(rows)[:,5:],axis=0))
~~~

RESUME HERE: manager audit exact G derivatives, Jensen lower bound, late expansion implication and limited clock scope. I107 pending. Next distinct investigation: autonomous two-component wave medium with independently conserved component actions and cross-coupling, test whether component scale rates can lock while total scale drifts, without preparing exact H=0; compare scalar and decoupled controls; check prior coupled wave work first. No routine notification.