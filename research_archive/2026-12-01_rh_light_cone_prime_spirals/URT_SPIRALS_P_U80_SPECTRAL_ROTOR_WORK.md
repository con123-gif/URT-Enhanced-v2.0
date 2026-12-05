# P-U80 — resolved elastic-mode work, internal harmonics and resonance controls
2026-12-05. Independent physics lane, P1/G1 open. Model-specific simulation / physical identification pending. Read U79 exact commit 3bab8e1c0a377a67c3e567741e83eaac8c354e86, AGENTS, opening sections of state/log/protocol/continuity and board. Earlier work inherited via U79; complete historical and latest CI retrieval not completed. No native Cathedral operator or gate change. No arithmetic or golden inputs.

Hypothesis: nonlinear suppression in U79 is due to resonant transfer to the free elastic rotor modes. Continue its identical Hamiltonian, equal-charge/equal-energy stripe preparations, vary elastic speed c and alternate kernel. Independent prediction: if resonance at bare elastic dispersion controls suppression, torque should be concentrated near omega_k=c|k| and transfer at the prepared modes should identify the energy flow. A free resonance is not necessarily a resonance of the nonlinear coupled spectrum.

Exact internal harmonic reduction (DFT convention p_a = sum_m y_m exp(2pi i ma/3)/sqrt(3), y_m=z_m exp(-im theta), order m=0,1,-1). Set b=y_1 conj(y_0)+y_0 conj(y_-1), d=y_-1 conj(y_1), B=b+d. Density deviation is 2 Re(B exp(2pi ia/3))/3. For real even convolution G the interaction energy is mean Re(conj(B) G B)/3. Torque tau=-2/3 Re[conj(G B)(-i b+2i d)]. This identity includes spatially nonlocal phase differences, not merely the local exp(3i theta) indicator. It equals the independently evaluated wave-charge derivative. Elastic mode energy R_k=(|P_k|²/I+I omega_k²|theta_k|²)/2, normalized DFT by N². In continuous time dR_k/dt=Re(conj(P_k/I) tau_k). For the split integrator each exact elastic subflow preserves every R_k; each kick changes R_k by (|P_new,k|²-|P_old,k|²)/(2I). Thus the cumulative kick work is exactly the rotor energy change up to floating-point error; it is a discrete identity, not a convergence proof.

Executed locally in Python/NumPy: initial 14 integrations (6 main and 8 sweep) with direct torque and energy identity; coarse sampled trapezoidal work did NOT converge sufficiently (error up to .102933), so reject sampled work values. Reran 9 integrations with exact per-kick work, all acceptance checks passed; remaining exact sweep/refinement timed out. 14 distinct parameter/seed combinations, 23 completed integrations including repeats. No tolerance relaxation. Main Dlate includes sample at t=0, giving slightly different averaging convention than U79. Results rows n,c,seed,Dlate,DeltaR, exact work in prepared pair of modes, near-bare-dispersion torque power fraction, detuned (1.7 omega) fraction:
1 2 17 .6657666 -.0189815 -.0968135 .0014163 .0044233
4 2 17 .3526580 -.0313479 -.1146176 .0050733 .0126491
1 2 23 .6755758 -.0211144 -.0999562 .0017336 .0043958
4 2 23 .3873141 -.0291834 -.1133292 .0055726 .0158516
1 2 31 .4882357 -.0216189 -.1084764 .0018906 .0089642
4 2 31 .3730900 -.0210500 -.1144832 .0034743 .0095159
1 1 17 .7154675 +.0304505 -.0210530 .0002377 .0005215
4 1 17 .4516491 +.0000518 -.0840205 .0057473 .0081138
1 4 17 .7344440 -.0601908 -.1054498 .0073841 .0092897

First-pass sweep additionally completed (no accepted exact work for following five; columns kind n c Dlate DeltaR near detuned):
screen 4 4 .7581531 -.0347841 .0022426 .0148931
power 1 2 .0000297 +.0000001 .1931672 .1207055
power 4 2 .0000358 -.0000290 .0870018 .0654587
random 1 2 .3078802 -.0209259 .0039533 .0205173
random 4 2 .5397167 -.0257119 .0012138 .0069398

Main n4 loses nearly all initially stored energy .1152 from prepared pair, while other modes gain energy (DeltaR minus prepared work). n1 also loses most of its prepared energy. Net rotor loss is NOT evidence of enhanced wave-to-rotor energy drain; these preparations initially supply rotor energy. Screened baseline near-dispersion fractions .14–.56% are smaller than detuned fractions in all six runs; simple bare-resonance concentration not observed. This comparison is diagnostic only: detuned band has different mode counts and is not a matched spectral null, finite window and temporal/spatial aliasing possible. Power control has virtually no density growth, not a growth-matched null. Random kernel reverses stripe ranking; raising c to 4 removes stripe4 late suppression in seed17. These are counterexamples to universal suppression by higher spatial wavenumber, not a general falsification of coupled resonances. No independent logarithmic spectrum, RH or golden tunnel. Parameters/preparations chosen by investigator; finite periodic nonrelativistic wave model. Independent audit pending.

Max across 23 completed runs: energy residual .00120915 normalized by max(1,|E0|); norm residual 2.408e-12; combined charge residual 1.137e-14; torque/interaction identity max 6.440e-14. Exact discrete work balance max 2.50e-14 (9 runs). No completed new temporal/spatial refinement; U79 prior refinement inherited, N64 stripe4 remains unresolved.

Replay: extract Python block from U79, retaining imports, initialization through P=I*s, conv and kick. For exact reproduction replace its run by the following equivalent consolidated script (first-pass mode omit record calls and exact assertion). Python 3 + NumPy, OPENBLAS_NUM_THREADS=1. Main and sweep rows above; refine is pending, not an executed result.

~~~python
import numpy as np,json,sys
L=32.;u=1.5;A=1.2;m=np.array([0,1,-1])[:,None,None]
def run(N,dt,seed,kind='screen',nstripe=1,I=.01,c=2.,speed=4.8,T=14.,exact=True):
 k=2*np.pi*np.fft.fftfreq(N,d=L/N);k2=k[:,None]**2+k[None,:]**2;e=k2/2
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
 z=np.fft.fft(p,axis=0,norm='ortho');theta=np.zeros((N,N));P=I*speed*np.sqrt(2)*np.cos(2*np.pi*nstripe*X/L);gap=A*abs(m);h=np.exp(-1j*(e+gap)*dt)
 w=c*np.sqrt(k2);co=np.cos(w*dt);si=dt*np.sinc(w*dt/np.pi)
 def q(z):return np.sum(m*abs(z)**2,axis=0)
 def conv(a):return np.fft.ifft2(G*np.fft.fft2(a))
 def kick(z,theta,P,t):
  y=z*np.exp(-1j*m*theta);p=np.fft.ifft(y,axis=0,norm='ortho');n=abs(p)**2;rho=n.sum(axis=0);V=conv(n-rho/3).real
  zn=np.fft.fft(p*np.exp(-1j*t*(u*rho+V)),axis=0,norm='ortho')*np.exp(1j*m*theta)
  return zn,P+q(zn)-q(z)
 def obs():
  y=z*np.exp(-1j*m*theta);p=np.fft.ifft(y,axis=0,norm='ortho');n=abs(p)**2;rho=n.sum(axis=0);d=n-rho/3;F=np.fft.fft2(z);V=conv(d).real;H=np.sum((e+gap)*abs(F)**2)/N**4+np.mean(u*rho**2/2)+np.mean(np.sum(d*V,axis=0))/2
  R=np.mean(P**2)/(2*I)+I*c*c*np.sum(k2*abs(np.fft.fft2(theta))**2)/(2*N**4)
  zdot=np.fft.fft(-1j*p*V,axis=0,norm='ortho')*np.exp(1j*m*theta);tau=2*np.sum(m*np.real(z.conj()*zdot),axis=0)
  b=y[1]*y[0].conj()+y[0]*y[2].conj();d2=y[2]*y[1].conj();B=b+d2;GB=conv(B)
  tb=-(2/3)*np.real(GB.conj()*(-1j*b));td=-(2/3)*np.real(GB.conj()*(2j*d2))
  f=np.fft.fft2(tau)/N**2;v=np.fft.fft2(P/I)/N**2
  a=np.mean(np.sum(d*V,axis=0))/2;ae=np.mean((B.conj()*GB).real)/3
  return H+R,rho.mean(),np.mean(P-q(z)),rho.std(),R,f,v,np.max(abs(tau-tb-td)),abs(a-ae),np.sqrt(np.mean(tau*tau))
 W=np.zeros_like(theta)
 def record(Pold,Pnew):
  if exact:W[:]+=(abs(np.fft.fft2(Pnew))**2-abs(np.fft.fft2(Pold))**2)/(2*I*N**4)
 E0,M0,J0,_,R0,*_=obs();err=mass=charge=ident=0.;stats=[];fs=[];vs=[]
 stride=round(.025/dt)
 for i in range(round(T/dt)+1):
  if i%stride==0:
   E,M,J,D,R,f,v,te,ee,tr=obs();err=max(err,abs(E-E0)/max(1,abs(E0)));mass=max(mass,abs(M-M0));charge=max(charge,abs(J-J0));ident=max(ident,te,ee);stats.append([D,R,tr]);fs.append(f);vs.append(v)
  if i==round(T/dt):break
  old=P;z,P=kick(z,theta,P,dt/2);record(old,P);z=np.fft.ifft2(h*np.fft.fft2(z));f=np.fft.fft2(theta);g=np.fft.fft2(P);theta=np.fft.ifft2(co*f+si*g/I).real;P=np.fft.ifft2(co*g-I*w*w*si*f).real;old=P;z,P=kick(z,theta,P,dt/2);record(old,P)
 a=np.array(stats);fs=np.array(fs);vs=np.array(vs);sdt=stride*dt;work=np.trapz((fs*vs.conj()).real,dx=sdt,axis=0);signed=work.sum();peak=work[nstripe,0]+work[-nstripe,0];delta=a[-1,1]-R0
 ft=np.fft.fft(fs*np.hanning(len(fs))[:,None,None],axis=0);om=2*np.pi*np.fft.fftfreq(len(fs),sdt);dw=2*np.pi/(len(fs)*sdt);mask=(abs(abs(om[:,None,None])-w)<dw)&(w>0)&(w<np.pi/sdt);powr=abs(ft)**2;sel=(w>0)&(w<np.pi/sdt);frac=powr[mask].sum()/max(1e-30,powr[:,sel].sum());off=(abs(abs(om[:,None,None])-1.7*w)<dw)&sel;null=powr[off].sum()/max(1e-30,powr[:,sel].sum())
 out=dict(N=N,dt=dt,seed=seed,kind=kind,n=nstripe,c=c,E0=E0,J0=J0,R0=R0,Dlate=a[len(a)//2:,0].mean(),Dfinal=a[-1,0],Rdelta=delta,work=signed,workerr=abs(signed-delta),modework=peak,exactwork=W.sum(),exactmodework=W[nstripe,0]+W[-nstripe,0],exactworkerr=abs(W.sum()-delta),torque=a[:,2].mean(),resfrac=frac,offfrac=null,energyerr=err,masserr=mass,chargeerr=charge,identityerr=ident)
 print(json.dumps(out),flush=True)
 assert mass<1e-9 and charge<1e-9 and err<.002 and ident<1e-10 and (not exact or abs(W.sum()-delta)<1e-9),out
if __name__=='__main__':
 mode=sys.argv[1] if len(sys.argv)>1 else 'main'
 exact='first' not in sys.argv
 if mode=='main':
  for seed in [17,23,31]:
   for n in [1,4]:run(32,.00625,seed,nstripe=n,exact=exact)
 elif mode=='sweep':
  for c in [1.,4.]:
   for n in [1,4]:run(32,.00625,17,nstripe=n,c=c,exact=exact)
  for kind in ['power','random']:
   for n in [1,4]:run(32,.00625,17,kind=kind,nstripe=n,exact=exact)
 elif mode=='refine':
  for n in [1,4]:run(32,.003125,17,nstripe=n)
  run(64,.00625,17,nstripe=4)
~~~

Manager handoff / RESUME HERE: first complete run(64,.00625,17,nstripe=4) separately (not after a long batch), then finer temporal torque sampling and matched-band spectral null (per-mode frequency shuffle) before any resonance claim. Exact work certificate removes sampled power quadrature failure. The primary discovery question remains whether an autonomous physical spectrum with logarithmic hierarchy appears without encoding it; these prepared wave states are not that evidence. Preserve previous evidence and schedules. No substantial fundamental discovery or decisive general falsification.
