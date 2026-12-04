# PS68 — outgoing nonlinear conversion has perturbative onset, not a finite input threshold
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped finite-grid onset law; continuum scattering interpretation OPEN. Manager audit requested. No arithmetic-specific discovery.

Preflight: current root AGENTS.md; nested AGENTS absent (404); docs/CONTINUITY_PROTOCOL.md blob 61459cfddab270c187cf628ed60b84749d290a0c; BOARD.md first 6500 characters; SCATTERING.md blob 9a87e9996518b22effdd7c7beec0081ad5611d57 first 11000 characters; full PS67 at branch head (prior commit 04935f36fac73bbdf1449226ca2f1fb527cbca20). PS67 used a closed cavity and derived local m=2 acceleration. New delta: finite-energy open-lead radiation, independent Born-order prediction and energy flux budget; tests of input-amplitude threshold. Full historical conversations, unrelated Cathedral queue and CI not checked. No old records modified.

## Model and prediction

Dimensionless longitudinal optical coordinate z in (-infinity,T], T=log 4; periodic y in [0,2pi), time t=c0*t_phys/b. Use the scalar transformed horn action of PS67 for z>0 with a=exp(z), and a constant-coefficient straight lead a=1 for z<0. Match f and f_z at z=0, Dirichlet at T. The autonomous equation is
f_tt=f_zz+a(z)^2 f_yy-f/4-G(z) f^3.
G is nonnegative, zero on the lead, tapered on the horn: G=sin²(pi z/T)*exp(z) for the horn experiment. This is a selected taper, not a fundamental law. It corresponds to a physically tapered quartic coefficient in the horn. Constant lead mass term 1/4 is deliberately imposed, not an emergent threshold. Energy integral of [f_t²+f_z²+a² f_y²+f²/4]/2+G f^4/4 is positive and conserved by integration by parts. No external forcing after preparation.

Initial f=A B(z)(.5+.4 cos y), f_t=0, B=exp(1-1/(1-r²)) for |r|<1, zero otherwise, r=(z-.35)/.30. Chosen, not fitted. Linear solution is A(v0+v1 cos y). Each v_m solves v_tt=v_zz-(a²m²+1/4)v. Odd amplitude symmetry and finite-time smooth dependence give f=A v + A³ w+O(A⁵) (exact finite-dimensional semidiscrete system; continuum expansion requires suitable smooth solution theory). The second cosine coefficient of v³ is (3/2)v0 v1². Hence the independent first Born prediction
w2_tt=w2_zz-(4a²+1/4)w2-(3/2)G v0 v1², w2(0)=w2_t(0)=0.
The converted m=2 field is A³w2+O(A⁵). Energy in the left lead to a fixed cut z_c<0 is
E2=pi/2 integral_{-infinity}^{z_c}(C2_t²+C2_z²+(17/4)C2²)dz.
Thus E2=A⁶ E_B+O(A⁸) for fixed finite time (semidiscrete version). Initial total energy is O(A²), so converted fraction starts at O(A⁴), not a finite-amplitude bifurcation. E2'=pi C2_t C2_z at the cut, positive for purely left-traveling massless waves, signed in general. The lead propagation threshold omega=sqrt(17)/2 (dimensionful c0/b times this value) is different from an input energy threshold; finite-window Fourier peaks are not resonance poles. The physical measurement is outgoing converted angular energy versus initial amplitude at fixed observation time, with independently measured G. No arithmetic frequencies were encoded.

For the finite spatial grid the Born field is rigorously not identically zero in time at a lead site: let i0 be the leftmost initially nonzero source site, where -(3/2)G v0 v1²<0. For a site j<i0 in the linear lead, at distance d=i0-j, the first nonzero Taylor term of w2_j is source(i0)*h^(-2d)*t^(2d+2)/(2d+2)!. To see this, the second derivative at i0 is the nonzero source. Each nearest-neighbor step contributes two time derivatives and h^-2; local potentials do not shorten the path. Caveat: source at earlier sites with B=0 but G nonzero can become nonzero after linear propagation; both fundamental fields then start at order t^(2 distance), so their cubic source is higher order than the direct converted propagation and cannot cancel the stated leading term. This proves absence of a positive amplitude threshold for nonzero finite-grid lead response at some finite observation time; it is not a lower bound uniform in grid refinement or a proof of asymptotic continuum radiation.

## Executed experiment

Local container, numpy, FFT angular differentiation, finite differences longitudinally, velocity Verlet. Left truncation at -8 cannot be reached in continuum by time 4 from initial support (.05,.65); lattice has small noncausal discretization tails. Horn end reflects as specified. Uniform, power-law (1+z)^2 and fixed seeded random eight-block G normalized to identical initial quartic energy; all share identical linear geometry and initial fields. Linear control has G=0. Independent Born system integrates v0,v1,w2, not extracted from nonlinear output. Cut at grid bond near -.5. Discrete left energy includes half the cut bond; its exact semidiscrete derivative is pi times average velocity across bond times bond gradient. Integrate this flux separately. Columns N Ny kind A, E2, E2/A^6, E_B, max relative energy drift, absolute flux discrepancy, finite-window peak angular frequency, initial total energy.

Initial run with dt<=.075h failed the preselected 2e-4 energy error requirement (2.0899865e-4). Reduced dt to <=.035h without relaxing assertion. Rerun printed the following 10 completed cases before tool timeout; assertions for these rows passed, but the entire script did NOT exit successfully. Remaining fine-grid controls not executed to completion. No claim of full-suite pass.
```
240 24 horn 0.25 1.7883237368993603e-08 7.32497402633978e-05 7.346818545084612e-05 5.0101422856885236e-05 5.474453168110591e-13 3.141592653589793 0.6447848172454916
240 24 horn 0.5 1.1343776026597393e-06 7.260016657022332e-05 7.346818545084612e-05 5.00843090813774e-05 3.472309452513246e-11 3.141592653589793 2.581560228553033
240 24 horn 1.0 7.008633334277913e-05 7.008633334277913e-05 7.346818545084612e-05 5.0017158832016406e-05 2.143614598204709e-09 3.141592653589793 10.364976267349197
240 24 uniform 0.25 1.290439383198906e-08 5.285639713582719e-05 5.298004095136847e-05 5.0100043631262636e-05 3.092958797465287e-13 3.141592653589793 0.6447848172454916
240 24 power 0.25 1.9835714687119666e-08 8.124708735844215e-05 8.150982126327816e-05 5.010184809661755e-05 6.410167253893453e-13 3.141592653589793 0.6447848172454916
240 24 random 0.25 1.3103366178939609e-08 5.367138786893664e-05 5.379889674988624e-05 5.009991812732206e-05 2.968068551603776e-13 3.141592653589793 0.6447848172454916
240 24 linear 0.25 2.5806104551145423e-30 1.0570180424149165e-26 0.0 5.010715706599278e-05 2.11740359473437e-30 1.5707963267948966 0.6445830706145693
480 32 horn 0.25 1.8042498254765392e-08 7.390207285151905e-05 7.409310337251827e-05 1.7440279800884362e-05 1.403180008497746e-13 3.141592653589793 0.6624598853398816
480 32 horn 0.5 1.1458394589823754e-06 7.333372537487202e-05 7.409310337251827e-05 1.7429837568472273e-05 8.930525285994441e-12 3.141592653589793 2.6522605064454114
480 32 horn 1.0 7.112904775764197e-05 7.112904775764197e-05 7.409310337251827e-05 1.7388205443169547e-05 5.591226750795326e-10 3.141592653589793 10.647777467155807
```
Weak horn response agrees with Born to about 0.3%, and normalized converted energy differs by about 0.9% between grids for A=.25. All nonzero nonlinear coarse controls convert, the power-law control exceeds horn, and all nonlinear cases share the same coarse spectral peak bin (resolution pi/2); this is not a discriminating arithmetic signature. Linear numerical noise peak is meaningless. Maximum observed drift 5.011e-5; max absolute flux discrepancy 2.144e-9. Initial energy differs ~2.7% between grids, indicating incomplete spatial resolution of the bump. No interval certification, dealiased continuum convergence proof, complete fine controls, asymptotic radiation measurement, laboratory validation or independent audit. No fundamental RH conclusion. 

Reproduce with OPENBLAS_NUM_THREADS=1 python ps68.py; allow enough time for all 14 cases. Exact executed script below.
```python
import numpy as np
T=np.log(4.); end=4.; L=8.
def run(N,Ny,amp,kind):
 h=(L+T)/(N+1); z=-L+h*np.arange(1,N+1); y=2*np.pi*np.arange(Ny)/Ny; dy=2*np.pi/Ny
 q=np.fft.rfftfreq(Ny,1/Ny); a=np.exp(np.maximum(z,0)); r=(z-.35)/.30
 B=np.zeros(N); sel=abs(r)<1; B[sel]=np.exp(1-1/(1-r[sel]**2))
 zz=np.clip(z,0,T); taper=np.sin(np.pi*zz/T)**2
 raw={'horn':np.exp(zz),'uniform':np.ones(N),'power':(1+zz)**2,'random':np.exp(T*(np.random.default_rng(6801).permutation(8)[np.minimum((8*zz/T).astype(int),7)]+.5)/8),'linear':np.zeros(N)}[kind]
 G=taper*raw
 if kind not in ('horn','linear'): G*=np.dot(taper*np.exp(zz),B**4)/np.dot(G,B**4)
 u=amp*B[:,None]*(.5+.4*np.cos(y))[None,:]; p=np.zeros_like(u)
 v=np.stack([.5*B,.4*B,np.zeros(N)],axis=1); w=np.zeros_like(v)
 def lap(f):
  pad=np.pad(f,((1,1),(0,0)));return (pad[2:]-2*f+pad[:-2])/h**2
 def acc(u):return lap(u)+a[:,None]**2*np.fft.irfft(-q**2*np.fft.rfft(u,axis=1),n=Ny,axis=1)-.25*u-G[:,None]*u**3
 def ba(v):
  f=lap(v)-(a[:,None]**2*np.arange(3)[None,:]**2+.25)*v
  f[:,2]-=1.5*G*v[:,0]*v[:,1]**2
  return f
 def energy(u,p):
  d=np.diff(np.pad(u,((1,1),(0,0))),axis=0)/h
  yy=np.fft.irfft(-q**2*np.fft.rfft(u,axis=1),n=Ny,axis=1)
  return h*dy*(.5*(np.sum(p*p-a[:,None]**2*u*yy+.25*u*u)+np.sum(d*d))+.25*np.sum(G[:,None]*u**4))
 def c2(f):return 2*np.mean(f*np.cos(2*y),axis=1)
 j=np.searchsorted(z,-.5)-1; sl=slice(0,j+1)
 def left(c,d):
  grad=np.diff(np.r_[0.,c[:j+2]])/h
  return np.pi*h/2*(np.sum(d[sl]**2+4.25*c[sl]**2)+np.sum(grad[:-1]**2)+.5*grad[-1]**2)
 e0=energy(u,p); drift=0.; flux=0.; trace=[]; n=int(np.ceil(end/(.035*h))); dt=end/n
 A=acc(u); D=ba(v)
 for k in range(n):
  p+=.5*dt*A; u+=dt*p; A=acc(u);p+=.5*dt*A
  w+=.5*dt*D; v+=dt*w; D=ba(v);w+=.5*dt*D
  c=c2(u); d=c2(p); trace.append(.5*(c[j]+c[j+1]))
  if k==0: old=0.
  cur=np.pi*(d[j]+d[j+1])/2*(c[j+1]-c[j])/h
  flux+=dt*(old+cur)/2;old=cur
  if k%100==0 or k==n-1:drift=max(drift,abs(energy(u,p)/e0-1))
 E=left(c,d); EB=left(v[:,2],w[:,2]); ratio=E/amp**6
 spec=abs(np.fft.rfft(np.asarray(trace)*np.hanning(n)))**2
 freq=2*np.pi*np.fft.rfftfreq(n,dt); peak=freq[np.argmax(spec[1:])+1]
 return np.array([E,ratio,EB,drift,abs(flux-E),peak,e0])
if __name__=='__main__':
 for N,Ny in [(240,24),(480,32)]:
  out={}
  for kind,amp in [('horn',.25),('horn',.5),('horn',1.),('uniform',.25),('power',.25),('random',.25),('linear',.25)]:
   R=run(N,Ny,amp,kind);out[kind,amp]=R;print(N,Ny,kind,amp,*R,flush=True)
   assert R[3]<2e-4 and R[4]<max(1e-12, .01*R[0])
   if kind!='linear' and amp==.25:assert abs(R[1]/R[2]-1)<.1
  assert out['linear',.25][0]<1e-25
  assert out['horn',.25][0]>0 and abs(out['horn',.25][1]/out['horn',.5][1]-1)<.1
```

## RESUME HERE
Manager: generic quartic interaction generates perturbative outgoing conversion, not a distinctive amplitude threshold. Finite-grid result and incomplete numerical test only. Next: complete fine controls with a faster Born-only integrator, then if warranted test whether independently generated multi-channel dispersion has a nontrivial spectral counting law different from generic geometry. Do not infer arithmetic from harmonic generation. Preserve all old gates, shared board, schedules and prior records.
