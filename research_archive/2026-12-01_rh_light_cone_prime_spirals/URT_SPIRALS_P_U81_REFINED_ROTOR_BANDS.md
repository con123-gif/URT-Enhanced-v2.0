# P-U81 — refined rotor work and matched spectral flank controls
2026-12-05. Independent physics lane, model-specific simulation; P1/G1 open; physical identification pending. For RH Light Cone Manager audit. Read AGENTS, opening state/log/protocol/continuity, latest CI summary (PASS at 4786500, not a verdict on this work), BOARD opening (blob 75a45667618b9fd9f3d0d49a4c7a99db4d847e44), U80 exact commit 7e821fbc2cb6c742e48b7c27672bea0428b4d047. U80's previously incomplete spatial/temporal refinement and unmatched spectral band control are addressed here. Full historical and board-tail retrieval incomplete. No native Cathedral claims or gate changes; user-directed independent physics priority.

Hypothesis: bare elastic resonance is the mechanism behind spatial-stripe suppression of nonlinear density fluctuations. Prediction: at equal initial energy and charge, torque power should show a local enhancement around the independently known free dispersion omega=c|k|, not simply be enhanced at arbitrary frequencies. The previous detuned band control had unequal mode/bin counts. Use the same spatial Fourier modes, with nearest discrete positive-frequency bin to omega as center; fold positive and negative temporal powers, omit DC and any mode unable to support all nine bins. Compare three bins at center with three bins immediately below and above, same denominator and Hann window. This is a matched-bin local diagnostic, not a randomized significance test. Elastic and wave energy accounting unchanged.

Executed four local NumPy split integrations at T=14, L=32, c=2, I=.01, seed 17, identical U80 initial preparations. Sampling interval .0125 (twice as frequent as U80). Table columns N,dt,stripe,Dlate,Dfinal,Delta rotor energy, work in prepared pair, low/center/high spectral power fractions:
64 .00625 1 .7754834398 1.3562945558 -.05054199110 -.10306970086 .0034028683 .0007398171 .0050859546
64 .00625 4 .2593410136 .7834960787 -.05010080354 -.11514773639 .0399665199 .0465525507 .0624215496
32 .003125 1 .6655899141 1.2610753860 -.01754334402 -.09829264925 .0014657179 .0002344832 .0015421899
32 .003125 4 .3528561759 .8891372787 -.02894619903 -.11451689148 .0110617260 .0083614241 .0105108801

Equal initial total energy .86524020159 and rotor energy .1152. All four meet previous acceptance bounds mass<1e-9, charge<1e-9, normalized energy<.002, exact work balance<1e-9. Max energy deviation .0003717833920; mass 4.7459814e-12; charge 4.1642037e-15; work residual 4.12205e-14. Eligible spatial modes 4051 (N64), 979 (N32); eligible non-DC power relative to all power .935786-.965807. The center band is NOT above both neighboring bands in any of four runs. Relative to their mean the center fractions are .1743, .9095, .1559, .7752 respectively (rounded). The higher stripe reduces Dlate by 66.56% at N64 and 46.99% at finer timestep N32. U80 coarse N32 had reduction 47.03%. Temporal refinement preserves Dlate to <0.06% relative per stripe; spatial refinement changes it materially (so not spatial convergence). Higher-resolution N64 n4 prepared energy is almost entirely depleted; both preparations lose nearly equal total rotor energy despite very different density fluctuations. Thus net energy extraction and bare-resonance concentration alone are inadequate explanations in this model. Do not equate that with a general coupled-resonance falsification. The previous power-law and random kernel controls from U80 remain preserved; no new kernel or seed added here. No autonomous preparation, logarithmic eigenfrequency hierarchy, prime statistics or golden pitch measured. Parameters selected by investigator; finite periodic nonrelativistic geometry; limited frequency resolution, Hann leakage and no uncertainty across seeds; N128 not done. Independent audit pending.

Replay equivalent consolidated U80 code below, retaining its additional torque identity and legacy diagnostics; the executed local variant omitted those already-checked diagnostics, and used only the matched flank calculation and exact work, which are the same algebraic operations. Run OPENBLAS_NUM_THREADS=1 python replay.py 64 .00625 and OPENBLAS_NUM_THREADS=1 python replay.py 32 .003125. No claim of CI execution of the replay.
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
 stride=round(.0125/dt)
 for i in range(round(T/dt)+1):
  if i%stride==0:
   E,M,J,D,R,f,v,te,ee,tr=obs();err=max(err,abs(E-E0)/max(1,abs(E0)));mass=max(mass,abs(M-M0));charge=max(charge,abs(J-J0));ident=max(ident,te,ee);stats.append([D,R,tr]);fs.append(f);vs.append(v)
  if i==round(T/dt):break
  old=P;z,P=kick(z,theta,P,dt/2);record(old,P);z=np.fft.ifft2(h*np.fft.fft2(z));f=np.fft.fft2(theta);g=np.fft.fft2(P);theta=np.fft.ifft2(co*f+si*g/I).real;P=np.fft.ifft2(co*g-I*w*w*si*f).real;old=P;z,P=kick(z,theta,P,dt/2);record(old,P)
 a=np.array(stats);fs=np.array(fs);vs=np.array(vs);sdt=stride*dt;work=np.trapz((fs*vs.conj()).real,dx=sdt,axis=0);signed=work.sum();peak=work[nstripe,0]+work[-nstripe,0];delta=a[-1,1]-R0
 ft=np.fft.fft(fs*np.hanning(len(fs))[:,None,None],axis=0);om=2*np.pi*np.fft.fftfreq(len(fs),sdt);dw=2*np.pi/(len(fs)*sdt);mask=(abs(abs(om[:,None,None])-w)<dw)&(w>0)&(w<np.pi/sdt);powr=abs(ft)**2;sel=(w>0)&(w<np.pi/sdt);frac=powr[mask].sum()/max(1e-30,powr[:,sel].sum());off=(abs(abs(om[:,None,None])-1.7*w)<dw)&sel;null=powr[off].sum()/max(1e-30,powr[:,sel].sum())
 # Fold positive and negative frequencies; compare adjacent bands of equal bin count.
 nt=len(fs);fold=powr[1:(nt+1)//2]+powr[-1:-(nt+1)//2:-1]
 center=np.rint(w/dw).astype(int)-1;valid=(center>=3)&(center+3<fold.shape[0])
 ii,jj=np.where(valid);idx=center[ii,jj];den=fold[:,ii,jj].sum()
 bands=[float(sum(fold[idx+shift+off,ii,jj].sum() for off in [-1,0,1])/den) for shift in [-3,0,3]]
 out=dict(bandfractions=bands,eligible_modes=int(valid.sum()),eligible_power=float(den/powr.sum()),N=N,dt=dt,seed=seed,kind=kind,n=nstripe,c=c,E0=E0,J0=J0,R0=R0,Dlate=a[len(a)//2:,0].mean(),Dfinal=a[-1,0],Rdelta=delta,work=signed,workerr=abs(signed-delta),modework=peak,exactwork=W.sum(),exactmodework=W[nstripe,0]+W[-nstripe,0],exactworkerr=abs(W.sum()-delta),torque=a[:,2].mean(),resfrac=frac,offfrac=null,energyerr=err,masserr=mass,chargeerr=charge,identityerr=ident)
 print(json.dumps(out),flush=True)
 assert mass<1e-9 and charge<1e-9 and err<.002 and ident<1e-10 and (not exact or abs(W.sum()-delta)<1e-9),out
if __name__=='__main__':
 for n in [1,4]:run(int(sys.argv[1]),float(sys.argv[2]),17,nstripe=n)

~~~

Manager handoff / RESUME HERE: the repeated externally prepared rotor branch has produced a robust qualitative stripe effect but no independent arithmetic signature. Do not spend the next cycle repeating the bare resonance test. If continuing this mechanism, use coupled normal-mode dispersion and an independently prepared zero-rotation perturbation, with randomized power-law controls and spectral nulls; otherwise prioritize a physical wave spectrum emerging from a scale-free local geometry, separating coordinate logarithms from actual frequency hierarchy. No substantial fundamental discovery; preserve earlier work and schedules.
