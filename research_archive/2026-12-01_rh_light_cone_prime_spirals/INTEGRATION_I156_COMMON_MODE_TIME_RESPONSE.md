# I156 — Nonlinear time-domain readout of a native stationary breathing mode — 2026-12-08

WORK IN PROGRESS / manager audit pending. P1/G1 OPEN. Preflight root AGENTS a45bff80; BOARD M157 b9bce383270fc5021ca2447a03361988eefc5ef4 explicitly accepts I155 scoped analytic linearization and scaling, not certified continuum eigenvalues or nonlinear stability. I155 blob 59a32501e8ac1806e2884ef4cb071c0c918d1c1b, commit f710ab228c2aa2b894b1d1c2739f0c2c9b05d21d. Manuscript a046f836 and obligations 64e14b04 read. Current supplied recovered arithmetic history and I145–155 summaries available, complete historical transcripts, auxiliary records, unrelated Cathedral state/log/CI not retrieved. No literature novelty claim. No primes, zeta frequencies or fitted physical constants used.

## Physical model, discriminating prediction

Use I155's two-component cross-cubic attractive, self-quintic repulsive NLS with D=1. Equal envelopes form an exact invariant common channel; evolve i u_t=-Delta u/2+(-h |u|²+b |u|^(2q))u, q=2 native and q=3 alternative power control. Per-component mass M and energy K+int(-h rho²/2+b rho^(q+1)/(q+1)) conserved. Native stationary profile f and chemical potential mu from independent fixed-mass energy minimization, common radial eigenmode a from projected symmetric linearization of I155. Launch f±epsilon a with a orthogonal to f and normalized to ||a||=||f||, then exactly renormalize mass. This deliberately excites a computed mode, not spontaneous oscillation or frequency targeting against arithmetic. A matched unperturbed stationary launch controls numerical splitting/optimizer drift. Use equal-amplitude projected tapered power and seeded random radial launches as broadband controls.

At exact stationary f, a real normal mode starts at zero imaginary perturbation, and linear density response is 2 f a cos(omega t). The opposite-sign difference divided by 2 epsilon cancels the even Taylor terms; for fixed regular finite time and smooth solution dependence the result tends to the linear prediction with O(epsilon²) error (finite-dimensional ODE rigor; continuum needs appropriate regularity). Measure projection on 2 f a in physical time. Independent frequency estimator: broad-band FFT peak without using predicted omega, followed by least squares sinusoid with constant offset near the detected bin. Fits are diagnostics, not proof of spectral discreteness in infinite space. No externally driven oscillator.

Radiation discriminator: in the co-rotating frame a far-field harmonic n omega propagates when n omega>|mu| with k_n=sqrt(2(n omega-|mu|)/D), and is evanescent below threshold. This follows from free exterior dispersion for a sufficiently localized profile; a nonlinear harmonic may couple or vanish, so kinematics alone does not prove leakage. At baseline omega=.13002, |mu|=.17429, the fundamental is subthreshold, second harmonic is open (2 omega/|mu|=1.49205), k2 approximately .414 in the D=1 units. The leading propagating harmonic could have amplitude O(epsilon²) and flux/power O(epsilon^4), conditional on nonzero quadratic overlap and absence of incoming/background contributions. Measure baseline-subtracted mass outside radius 30, even average over opposite launches, and boundary mass beyond .8R. This is an exterior-mass diagnostic, not direct harmonic-resolved outward flux: stationary and evanescent tails, redistribution and reflection may contribute. At finite aperture O(epsilon²) terms need not vanish. No Fermi golden rule or infinite-time decay inferred. Exact material scaling from I155 still prevents a universal dimensional frequency.

## Executed local certificate

18 trajectories (7+5+3+3) in four stationary model/grid cases, including separate baseline trajectories, two signed amplitude pairs at each baseline resolution, h=1.2 and q=3 pairs, and power/random initial perturbation controls. Per-component M=320, R=80, T=160, D=b=1. Coarse N=600 dt=.04, fine N=800 dt=.025 (joint refinement). Radial finite volume and symmetric nonlinear split with Crank-Nicolson kinetic step; no independent discretization or full nonradial dynamics. All assertions passed in local container, NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Max normalized stationary residual 5.6261e-7, max sampled per-component |H-H0|/M 2.2080e-8, relative mass error 1.3519e-13. Frequency measurements:

case | linear prediction | fit at eps=.01 | fit at eps=.025
coarse native | .1300138636365 | .1299910463110 | .1298724094609
fine native | .1300225187104 | .1299997819529 | .1298811700560
h=1.2 | .1719624936213 | .1719279782095 | n/a
q=3 | .1994505604671 | .1993993022285 | n/a

Fine native relative fit errors -1.74868e-4 and -1.08711e-3. Coarse-to-fine fit shifts 6.72e-5 and 6.75e-5 relative. Fine sinusoidal residual .00035977/.00224488 (norm relative to centered trace), consistent with finite-time weak amplitude response. h+20% changes measured frequency by 32.2614%; q3 changes by 53.3946% (different units for q-dependent b, nondimensional comparison only). Native power/random controls also reveal the projected line near .13007/.12988 but with residual .2767/.7181, consistent with broadband excitation overlapping the measured mode; projection selects the observable. No claim of line dominance in arbitrary observables.

Fine baseline even exterior mass excess normalized by M (maximum absolute over sampled times): 8.7070644e-8 at .01; 3.3540575e-6 at .025. Ratio 38.52 compared to amplitude-fourth ratio 39.0625 (two-point effective exponent about 3.98; not asymptotic proof). Coarse values 8.6967117e-8 / 3.3504854e-6. Power and random coarse control maximum exterior excess .00023928/.00018407. Fine maximum outer boundary-region mass/M for the excited pair 1.1467660e-8 / 5.1546044e-7, baseline 1.1109308e-14. These small absolute numbers do not rule out reflection relative to tiny emitted mass. No flux-frequency measurement; finite T and aperture; no radiation lifetime fitted. Late/early raw trace norms differ with phase and window coverage and are NOT decay estimates. Same selected initial amplitude and mass, energy not matched between models or control shapes. One seed, only common radial mode, not the I155 relative dipole; no full nonlinear stability or certified continuum bound state. No independent lab, CI or solver replication. No substantial fundamental discovery, no notification.

Bench: measure density breathing after weak calibrated mass-preserving radial pulse and compare angular frequency against independently computed small-oscillation eigenmode and radiation threshold from chemical potential; vary h at matched action, and distinguish field harmonics in outer annulus with spatial phase-sensitive measurement and net outgoing flux. At fixed geometry, test amplitude fourth-power exterior signal only after controlling stationary/evanescent tails and boundary return. Material sensitivity is incompatible with universal dimensional frequency in this model, not a broad falsification of the RH-physical-law hypothesis. No arithmetic spectrum emerged.

Replay (executed local script; OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.linalg import eigh,eigh_tridiagonal,solve_banded
from scipy.optimize import minimize,minimize_scalar

def run(h=1,b=1,q=2,M=320,R=80,N=600,dt=.04,Tend=160,amps=(.01,.025),control=False):
 dr=R/N;r=(np.arange(N)+.5)*dr;w=2*np.pi*r*dr;s=np.sqrt(w);edge=np.arange(1,N)*dr
 off=-edge/(2*dr*dr*np.sqrt(r[:-1]*r[1:]));diag=np.full(N,1/dr**2);diag[-1]=(edge[-1]+2*R)/(2*r[-1]*dr**2)
 def K(x):return diag*x+np.concatenate((off*x[...,1:],np.zeros((*x.shape[:-1],1))),axis=-1)+np.concatenate((np.zeros((*x.shape[:-1],1)),off*x[...,:-1]),axis=-1)
 def obj(y):
  norm=np.linalg.norm(y);x=np.sqrt(M)*y/norm;rho=x*x/w;g=2*(K(x)+(-h*rho+b*rho**q)*x);H=x@K(x)+np.sum(w*(-h*rho*rho/2+b*rho**(q+1)/(q+1)))
  return H,np.sqrt(M)/norm*(g-x*(x@g)/M)
 opt=minimize(obj,s*np.exp(-r*r/18),jac=True,method='L-BFGS-B',options={'maxiter':20000,'gtol':1e-10,'ftol':1e-15,'maxcor':30});x=opt.x*np.sqrt(M)/np.linalg.norm(opt.x);rho=x*x/w;mu=x@(K(x)+(-h*rho+b*rho**q)*x)/M;res=np.linalg.norm(K(x)+(-h*rho+b*rho**q-mu)*x)/np.sqrt(M)
 l,U=eigh_tridiagonal(diag-h*rho+b*rho**q-mu,off);assert abs(l[0])<1e-5 and l[1]>0 and res<2e-6
 l=l[1:];U=U[:,1:];v=-2*h*rho+2*q*b*rho**q;B=np.diag(l*l)+(U.T@(v[:,None]*U))*np.sqrt(l[:,None]*l[None,:]);vals,vec=eigh(B,subset_by_index=[0,2]);omega=np.sqrt(vals[0]);a=U@(np.sqrt(l)*vec[:,0]);a-=x*(x@a)/M;a*=np.sqrt(M)/np.linalg.norm(a)
 print('stationary',h,b,q,R,N,dt,'res mu omega',res,mu,omega,'2omega threshold',2*omega/abs(mu),flush=True)
 ab=np.zeros((3,N),complex);ab[0,1:]=1j*dt/2*off;ab[1]=1+1j*dt/2*diag;ab[2,:-1]=1j*dt/2*off
 def step(y):
  z=abs(y)**2/w;y=y*np.exp(-.5j*dt*(-h*z+b*z**q));y=solve_banded((1,1),ab,(y-.5j*dt*K(y)).T,check_finite=False).T;z=abs(y)**2/w;return y*np.exp(-.5j*dt*(-h*z+b*z**q))
 def energy(y):
  z=abs(y)**2/w;return np.real(np.sum(y.conj()*K(y),axis=-1))+np.sum(w*(-h*z*z/2+b*z**(q+1)/(q+1)),axis=-1)
 rng=np.random.default_rng(156); p=s*(1+(r/3)**2)**-1.5*np.exp(-(r/R)**8*20);p-=x*(x@p)/M;p*=np.sqrt(M)/np.linalg.norm(p); rand=s*np.exp(-r*r/70)*sum(rng.normal()*np.cos(k*r/4) for k in range(1,7));rand-=x*(x@rand)/M;rand*=np.sqrt(M)/np.linalg.norm(rand)
 inputs=[('base',0,x)]+[(f'mode{sgn:+d}',amp,x+sgn*amp*a) for amp in amps for sgn in [1,-1]]
 if control:inputs += [('power',amps[0],x+amps[0]*p),('random',amps[0],x+amps[0]*rand)]
 y=np.array([z*np.sqrt(M)/np.linalg.norm(z) for _,_,z in inputs],complex);E0=energy(y);masserr=Herr=0.;ts=[];tr=[];outer=[];edge=[];shape=2*x*a;den=shape@shape
 for j in range(round(Tend/dt)+1):
  if j%5==0:
   d=abs(y)**2; ts.append(j*dt);tr.append((d-d[0])@shape/den);outer.append(np.sum(d[:,r>30],axis=1)-np.sum(d[0,r>30]));edge.append(np.sum(d[:,r>.8*R],axis=1));masserr=max(masserr,np.max(abs(np.sum(d,axis=1)-M))/M);Herr=max(Herr,np.max(abs(energy(y)-E0))/M)
  if j<round(Tend/dt):y=step(y)
 ts=np.array(ts);tr=np.array(tr);outer=np.array(outer);edge=np.array(edge)
 def freq(z):
  win=np.hanning(len(z));ff=np.fft.rfftfreq(len(z),ts[1]-ts[0])*2*np.pi;pw=abs(np.fft.rfft((z-z.mean())*win));valid=(ff>.025)&(ff<.6);peak=ff[valid][np.argmax(pw[valid])];df=ff[1]
  def cost(om):
   A=np.stack([np.ones_like(ts),np.cos(om*ts),np.sin(om*ts)],1);coef=np.linalg.lstsq(A,z,rcond=None)[0];return np.linalg.norm(z-A@coef)/np.linalg.norm(z-z.mean())
  sol=minimize_scalar(cost,bounds=(max(.01,peak-df*.9),peak+df*.9),method='bounded',options={'xatol':1e-10});return sol.x,sol.fun,peak
 out=[]
 for i,amp in enumerate(amps):
  ip=1+2*i;im=ip+1;odd=(tr[:,ip]-tr[:,im])/(2*amp);even=(tr[:,ip]+tr[:,im])/2;f,e,pk=freq(odd);early=np.linalg.norm(odd[:len(odd)//3]);late=np.linalg.norm(odd[-len(odd)//3:]);oe=np.max(np.abs((outer[:,ip]+outer[:,im])/2));ee=np.max(edge[:,[ip,im]])/M
  print('mode',amp,'omega fit',f,'rel err',f/omega-1,'fit residual',e,'FFT bin',pk,'outer even/M',oe/M,'edge/M',ee,'even amplitude',max(abs(even)),'late/early',late/early,flush=True);out.append((f,e,oe/M,ee))
 if control:
  for k in [-2,-1]:print('control',inputs[k][0],freq(tr[:,k]),'outer/M',max(abs(outer[:,k]))/M,flush=True)
 print('conservation H/M mass',Herr,masserr,'baseline edge/M',max(edge[:,0])/M,flush=True)
 assert Herr<3e-6 and masserr<1e-9
 assert all(abs(f/omega-1)<.025 for f,e,o,ee in out)
 return omega,np.array(out),Herr,masserr
if __name__=='__main__':
 a=run(control=True);c=run(N=800,dt=.025,amps=(.01,.025));d=run(h=1.2,N=600,amps=(.01,));p=run(q=3,N=600,amps=(.01,));print('refine omega fit rel',c[1][:,0]/a[1][:,0]-1,'material ratios',d[1][0,0]/a[1][0,0],p[1][0,0]/a[1][0,0]);assert max(abs(c[1][:,0]/a[1][:,0]-1))<.01;assert abs(d[1][0,0]/a[1][0,0]-1)>.15
~~~

RESUME HERE: manager audit finite-time density projection, exact parity expansion scope, radiation kinematics vs measured mass distinction; do not promote leakage exponent as established. I107 pending. Retire repeated stationary and common-mode parameter sweeps as direct arithmetic generators. Next distinct hypothesis: nonlinear second-harmonic outgoing field measurement with flux and phase controls only if needed to settle localization/oscillator status; otherwise explore interacting localized oscillators with independently calibrated natural frequencies and a genuinely new arithmetic discriminator. No old project, gates, protected workflows or schedules changed.
