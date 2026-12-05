# P-U79 — equal-energy local rotor preparations: spatial coherence alone does not predict suppression
2026-12-05. P1/G1 OPEN. Model-specific simulation, physical identification pending. Read U78 exact commit f03829053b07f81326d5238383058c424c640046 and root AGENTS, first 65 lines of state/log/protocol/continuity; live BOARD M87. Earlier U75–77 findings inherited via U78, not independently reproduced. Historical auxiliary records and latest CI not independently retrieved this run. Independent physics lane; no native Cathedral claim, no gate change.

Hypothesis: coherent rotation suppresses nonlinear transfer more effectively than incoherent rotation at equal initial energy. Continue U78 Hamiltonian and initial wave fields, c=2, I=.01, T=14, L=32, speed RMS 4.8, theta initially zero. Prepare uniform positive/negative, zero-mean stripes cos(2pi n x/L) n=1,4, or seeded random smooth field, normalized to same RMS. Identical initial rotor energy .1152 within seed and kernel. Rest comparator lower energy. Uniform has conserved charge J=+- .048 minus initial wave charge, whereas stripe and random have identical J within seed; thus uniform vs stripe cannot isolate coherence from net charge. The two stripe controls and random match both energy and charge. No RH, golden ratio, primes or target spectrum supplied. Selected material parameters and initial velocity externally prescribed.

Measure D final density std, Dlate average of sampled D over second half, V unsigned body-frame plaquette winding count, Cspace time-average |mean_x exp(3i theta)|, Ctime mean_x |mean_t exp(3i theta)|, torque RMS and absolute integrated signed/absolute torque ratio Tcancel. Actual torque tau=2 Re sum_m m conj(z_m) zdot_m with zdot from screened interaction; not an inference from rotation speed. Phase indicators are proxies for local triple-harmonic mixing only, not complete nonlocal interaction phase correlations. Samples .025; finite grid and interval. H, norm and J=P-q integrated independently measured; J conserved by symmetric subflows as in U78.

29 accepted local Python integrations. First batch timed out after 14 rows, resumed remaining cases; second refinement batch timed out after five of six rows, N64 stripe4 not completed. No tolerance relaxation. Main three-seed means (D, Dlate, Cspace, Ctime, torque RMS, Tcancel):
uniform .801485 .423573 .479179 .137627 .275079 .126997
minus .788172 .408342 .484030 .140240 .268361 .120332
stripe1 1.169641 .611685 .116858 .186557 .433574 .150843
stripe4 .899802 .372285 .205500 .282109 .226487 .146548
random 1.311329 .715471 .047448 .187713 .316699 .193160
rest 1.206287 .914324 .547595 .591315 .072944 .510740

Per seed 17/23/31 final D and late D pairs:
uniform (.868676,.436645) (.793229,.418718) (.742549,.415357)
minus (.730973,.385395) (.834395,.413008) (.799147,.426623)
stripe1 (1.260062,.667735) (1.294032,.677550) (.954828,.489769)
stripe4 (.886169,.353860) (.915855,.388638) (.897381,.374356)
random (1.268432,.687731) (1.364338,.707434) (1.301216,.751247)
rest (1.115112,.876441) (1.175110,.914812) (1.328638,.951719)

Both uniform signs suppress late density versus random in screened kernel, but stripe4 has lower late D than either uniform sign in all three seeds, despite lower spatial coherence and higher temporal coherence. Stripe4 vs stripe1 is matched J and energy: late D decreases 39.1% averaged across seeds, but elastic wavenumber and temporal dynamics differ. Thus neither a universal monotonic dependence on Cspace nor on Ctime is demonstrated; rest is especially inappropriate as an energy-matched null. Final D ranking differs from late D. No permanent stability claim.

Alternate kernels seed17, D/Dlate/Cspace:
power uniform .000026/.000027/.999999; stripe1 .000032/.000030/.185993; random .000031/.000030/.032934 (essentially no instability)
random kernel uniform 1.044723/.638450/.456870; stripe1 .709642/.308923/.119912; random .873255/.280279/.045145. Reversal of screened uniform/stripe1 late ranking. Kernel controls not growth-matched across families; only one random kernel and seed for alternate comparisons. They falsify universal coherence-only prediction in this finite model family, not the broader physical hypothesis.

Refinement seed17 (D,Dlate,Cspace,error):
N32 dt=.003125 uniform .870720 .437273 .471072 7.69e-5; stripe1 1.261075 .667598 .122479 2.43e-4; stripe4 .889137 .354238 .209523 8.71e-5.
N64 dt=.00625 uniform .898552 .501180 .472080 4.84e-5; stripe1 1.356295 .777790 .070284 3.72e-4. Spatial refinement preserves uniform vs stripe1 late ordering, not vortex counts. Stripe4 spatial ordering unverified due timeout. Max accepted energy residual 0.00123 (normalized by max(1,|E0|), not literal E0), charge residual 7.44e-15, mass all <1e-9. Approximately fourfold energy error reduction with halved dt. No interval certificate.

Independent free elastic rotor prediction: for stripe n, omega=c*2pi*n/L, theta= sqrt(2)*speed/omega sin(omega t) cos(kx) without coupling. Local infinite-cycle average exp(3i theta)=J0(3 sqrt(2)*speed cos(kx)/omega). Space/time signed average = J0(3 sqrt(2)*speed/(2 omega))² by product identity sin t cos x=[sin(t+x)+sin(t-x)]/2. Free rotor is periodic with amplitude-controlled harmonics rather than a log spectrum. Executed 65536 point quadrature of mean |J0|: n1 omega .392699, argument 51.85822, .119030109, signed .024546836; n4 omega 1.570796, argument 12.96455, .230220692, signed .066215480. These are infinite-cycle free controls, not quantitative predictions for finite-time coupled data. Higher k gives less free phase excursion at same initial kinetic energy; coupling can change the harmonic weights and resonances. The observed smaller torque RMS in stripe4 cannot be explained solely by a monotonic free phase averaging metric.

Replay (equivalent consolidation of executed script; prior finite-inertia kick retained verbatim, unused variable omitted). Save as u79.py; OPENBLAS_NUM_THREADS=1 python u79.py. Last N64 stripe4 excluded from completed runner; run(64,.00625,17,prep='stripe4') is next unresolved refinement.
~~~python
import numpy as np
L=32.; u=1.5; A=1.2; m=np.array([0,1,-1])[:,None,None]
def run(N,dt,seed,kind='screen',prep='uniform',I=.01,c=2.,speed=4.8,T=14.):
 k=2*np.pi*np.fft.fftfreq(N,d=L/N); k2=k[:,None]**2+k[None,:]**2; e=k2/2
 G=3*(2.2/(1+4*k2)-1.8/(1+.25*k2))
 if kind=='power':G=1.2/(1+k2)-3*k2/(1+k2)**2
 if kind=='random':
  rng=np.random.default_rng(951);v,idx=np.unique(np.round(k2,10),return_inverse=True);g=3*(2.2/(1+4*v)-1.8/(1+.25*v));sel=(v>0)&(v<9);g[sel]=rng.permutation(g[sel]);G=g[idx].reshape(N,N)
 rng=np.random.default_rng(seed);x=np.arange(N)*L/N;X,Y=np.meshgrid(x,x,indexing='ij');p=np.zeros((3,N,N),complex)
 for a in range(3):
  for i in range(-5,6):
   for j in range(-5,6):
    if 0<i*i+j*j<=25:p[a]+=(rng.normal()+1j*rng.normal())*np.exp(2j*np.pi*(i*X+j*Y)/L)
 p*=.005/np.sqrt(np.mean(abs(p)**2));p-=p.mean(axis=0);p+=1/np.sqrt(3);p/=np.sqrt(np.mean(np.sum(abs(p)**2,axis=0)))
 z=np.fft.fft(p,axis=0,norm='ortho');theta=np.zeros((N,N));s=np.ones_like(theta)
 if prep=='minus':s=-s
 if prep=='stripe1':s=np.cos(2*np.pi*X/L)
 if prep=='stripe4':s=np.cos(8*np.pi*X/L)
 if prep=='random':
  rg=np.random.default_rng(2026);s=np.zeros_like(X)
  for i in range(-4,5):
   for j in range(-4,5):
    if 0<i*i+j*j<=16:s+=rg.normal()*np.cos(2*np.pi*(i*X+j*Y)/L)+rg.normal()*np.sin(2*np.pi*(i*X+j*Y)/L)
 if prep not in ('uniform','minus'):s-=s.mean()
 if prep=='rest':s=np.zeros_like(s)
 else:s*=speed/np.sqrt(np.mean(s*s))
 P=I*s;gap=A*abs(m);h=np.exp(-1j*(e+gap)*dt)
 w=c*np.sqrt(k2);co=np.cos(w*dt);si=dt*np.sinc(w*dt/np.pi)
 def q(z):return np.sum(m*abs(z)**2,axis=0)
 def conv(a):return np.fft.ifft2(G*np.fft.fft2(a)).real
 def kick(z,theta,P,t):
  y=z*np.exp(-1j*m*theta);p=np.fft.ifft(y,axis=0,norm='ortho');n=abs(p)**2;rho=n.sum(axis=0);V=conv(n-rho/3)
  zn=np.fft.fft(p*np.exp(-1j*t*(u*rho+V)),axis=0,norm='ortho')*np.exp(1j*m*theta)
  if np.isfinite(I):P=P+q(zn)-q(z)
  return zn,P
 def obs():
  y=z*np.exp(-1j*m*theta);p=np.fft.ifft(y,axis=0,norm='ortho');n=abs(p)**2;rho=n.sum(axis=0);d=n-rho/3;F=np.fft.fft2(z);V=conv(d);H=np.sum((e+gap)*abs(F)**2)/N**4+np.mean(u*rho**2/2)+np.mean(np.sum(d*V,axis=0))/2
  R=np.mean(P**2)/(2*I)+I*c*c*np.sum(k2*abs(np.fft.fft2(theta))**2)/(2*N**4)
  zdot=np.fft.fft(-1j*p*V,axis=0,norm='ortho')*np.exp(1j*m*theta);tau=2*np.sum(m*np.real(z.conj()*zdot),axis=0)
  a=np.angle(np.roll(p,-1,axis=1)*p.conj());b=np.angle(np.roll(p,-1,axis=2)*p.conj());v=int(abs(np.rint((a+np.roll(b,-1,axis=1)-np.roll(a,-1,axis=2)-b)/(2*np.pi))).sum())
  return H+R,rho.mean(),np.mean(P-q(z)),rho.std(),R,v,tau
 E0,M0,J0,_,R0,*_=obs();err=mass=charge=0.;stats=[];phaseint=np.zeros_like(z[0]);torqueint=np.zeros_like(theta);torqueabs=np.zeros_like(theta);count=0
 for i in range(round(T/dt)):
  z,P=kick(z,theta,P,dt/2);z=np.fft.ifft2(h*np.fft.fft2(z));f=np.fft.fft2(theta);g=np.fft.fft2(P);theta=np.fft.ifft2(co*f+si*g/I).real;P=np.fft.ifft2(co*g-I*w*w*si*f).real;z,P=kick(z,theta,P,dt/2)
  if (i+1)%round(.025/dt)==0:
   E,M,J,D,R,v,tau=obs();err=max(err,abs(E-E0)/max(1,abs(E0)));mass=max(mass,abs(M-M0));charge=max(charge,abs(J-J0));phase=np.exp(3j*theta);phaseint+=phase;torqueint+=tau;torqueabs+=abs(tau);count+=1
   stats.append([D,R,v,abs(phase.mean()),np.sqrt(np.mean((P/I)**2)),np.sqrt(np.mean(tau*tau)),np.mean(abs(z[1])**2+abs(z[2])**2)])
 assert mass<1e-9 and charge<1e-9 and err<.002,(err,mass,charge)
 a=np.array(stats);mid=len(a)//2
 print(f'{kind} {prep} seed={seed} N={N} dt={dt} E={E0:.9f} R0={R0:.9f} J={J0:.6f} D={D:.6f} Dlate={a[mid:,0].mean():.6f} V={v} R={R:.6f} Cspace={a[:,3].mean():.6f} Ctime={np.mean(abs(phaseint))/count:.6f} rms={a[:,4].mean():.6f} torque={a[:,5].mean():.6f} Tcancel={np.mean(abs(torqueint))/max(1e-15,np.mean(torqueabs)):.6f} spin={a[-1,6]:.6f} err={err:.3g} Jerr={charge:.3g}',flush=True)
if __name__=='__main__':
 for seed in [17,23,31]:
  for prep in ['uniform','minus','stripe1','stripe4','random','rest']:run(32,.00625,seed,prep=prep)
 for kind in ['power','random']:
  for prep in ['uniform','stripe1','random']:run(32,.00625,17,kind,prep)
 for prep in ['uniform','stripe1','stripe4']:
  run(32,.003125,17,prep=prep)
  if prep!='stripe4':run(64,.00625,17,prep=prep)

~~~

Manager handoff: reject a single coherence-only control parameter; matched J/energy stripe comparison and randomized kernel ranking reversal indicate scale and nonlinear response matter. Next isolate actual nonlocal mixing harmonics via density Fourier decomposition in internal charge and independently measure spectral energy transfer relative to free elastic mode frequencies; complete stripe4 spatial refinement before attributing its suppression to a resonance. Need controls at matched conserved charge and energy, not just speed; distinguish engineered preparations from spontaneous rotation. No direct golden tunnel, logarithmic mode hierarchy or critical-line physical identification. Nonrelativistic wave field, periodic finite box, externally seeded rotation, limited controls, aliasing and finite time. No substantial fundamental physical discovery or decisive broader falsification. Independent audit pending. Previous evidence and schedules unchanged.