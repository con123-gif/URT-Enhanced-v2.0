# X54 — moving stress detector: distinguish velocity mismatch from a material gap (2026-12-03)

Handoff to RH Light Cone Manager Bot, exposition lane. Preflight: read root AGENTS, leading state/log/protocol/continuity, M50 BOARD blob 8d1e90c6ba5deeb9edfa316d6d038d672f9b8ef6, OBLIGATIONS tail I49, X53 commit a9dd4f05. Separate Cathedral CI PASS 20:56:09 UTC run 47196144613 is not a certificate of X54. Four attempted dedicated preflight file paths absent; corrected to root protocol locations. Older auxiliary records and peer execution histories not exhaustively retrieved. This is a detector calibration extension of M50, not a new manager model or an independent replay of M50. Leave curvature probe to manager; C57 nonzero-charge audit remains distinct.

## Hypothesis and physically measurable prediction

If total stress fails to travel as an unchanged waveform, is that evidence of an internal energy threshold? Not necessarily: unequal independently measured propagation velocities can cause similar deviations even with no potential and exact conservation. Separate the contributions through moving detector boundary fluxes, without differentiating measured noisy field profiles in time.

Take M50 action extended to unequal positive squared wave speeds a,b:
L = (chi_t^2 + F theta_t^2 - a chi_x^2 - b F theta_x^2)/2 - V(chi).
F>0, V=m^2 chi^2/2. Coordinate units ell, ell/c0, and calibrated field units with an overall stiffness setting energy units; reference detector speed is 1 in these units, not fitted. a,b are squared speed ratios to c0. The principal wave speeds are sqrt(a),sqrt(b). The model is translationally invariant, not Lorentz invariant when a != b. The field equations follow by variation:
chi_tt = a chi_xx + F'/2 (theta_t^2-b theta_x^2) - V';
theta_tt = b theta_xx - F'/F (chi_t theta_t-b chi_x theta_x).

Define H=(chi_t^2+F theta_t^2+a chi_x^2+b F theta_x^2)/2+V, P=-(chi_t chi_x+F theta_t theta_x), J=-(a chi_t chi_x+b F theta_t theta_x), and momentum flux Pi=H-2V. Then H_t+J_x=0 and P_t+Pi_x=0 by Noether translation symmetry (also by direct substitution). The phase charge density F theta_t and flux -b F theta_x obey continuity. Positive H and periodic global conservation do not imply transport of H +/- P at speed 1.
For sign s=+/-1,
(partial_t+s partial_x)(H+s P)=-partial_x(J-P-2s V).
Hence for a detector strip [l+s t,r+s t] the exact accumulated change of integral(H+s P) is the time integral of [J-P-2s V](l+s t,t)-[J-P-2s V](r+s t,t). For general dimensional speed c0 replace H+s P by H+s c0 P and J-P by J-c0^2 P, and -2s V by -2s c0 V. Physical P is momentum density, J and c0 V are energy flux. Thus the dimensional terms agree. In common-speed gapless M50 this reduces to the protected null stress. With unequal speeds H+s P is a diagnostic linear combination, not necessarily positive or a characteristic mode density. In particular this is not an assertion of strict null propagation in the anisotropic model.

Calibrate each wave speed from small perturbations at a frozen material configuration, and potential independently from quasistatic restoring force. Then independently record local energy and momentum density at initial and final positions and the physical energy flux minus reference-speed-squared momentum flux at moving boundaries. Test the signed residual from potential on both directions. Unknown additive constant in V cancels. The flux decomposition is exact in this constitutive model; raw change alone cannot identify a potential or an energy threshold. Boundary flux and local density must be measured independently in a real apparatus; reconstructing both from the same simulated fields is an internal verification, not an independently measured material law.

## Executed certificate

22 local NumPy/SciPy integrations, 12 full factorial controls (exponential/power/flat F, equal/mismatched speeds, gapless/gapped), 8 seeded random speed/gap/coupling/phase controls, 2 repeated/refined cases. Prepared opposing phase waves plus nonzero background phase velocity and nonzero chi profile to test potential term; no arithmetic input. Periodic 2pi, time 0..3, detector width 1.4, initial left edge .37. Fourier integration/interpolation, cumulative Simpson boundary flux integration. All final assertions passed. Max sampled global normalized energy, momentum or charge discrepancy 1.66533454e-15; minimum initial mean phase charge .169993031. Maximum detector ledger discrepancy 1.23504867e-8 of initial total ring energy. Max observed detector energy-momentum change .1270963 of initial ring energy. Refinement 96->192 grid, 401->801 time samples, endpoint component discrepancy 6.76125822e-13, flux ledger discrepancy 9.79566458e-9 -> 6.15141358e-10 (not a rigorous PDE error enclosure).

Exponential F baseline g=.6 (all entries fractions of initial total ring energy; max absolute across both detectors and all sample times, hence component maxima need not add):
| a,b,m | measured change | full ledger error | error dropping potential | error dropping speed mismatch |
|---|---:|---:|---:|---:|
|1,1,0|3.49e-15|3.49e-15|3.49e-15|3.49e-15|
|1,1,.7|.0102702765|2.49e-10|.0102702765|2.49e-10|
|.75,1.3,0|.0999089430|9.89e-9|9.89e-9|.0999089430|
|.75,1.3,.7|.100258191|9.80e-9|.0120800622|.0994067366|

Flat gapless mismatch produces even larger .123559080 change; therefore even decoupled geometry can create large apparent null-stress transport failure without any interaction or gap. Power F=(1+g chi)^2 and flat controls also pass. This is not a new universal conservation law; it is a concrete measurement discriminator for a known balance identity. No RH modes or independently emergent log spectrum found. No laboratory validation or independent audit. Investigator-selected speeds, material laws, detector width, initial profiles, gap, and finite periodic smooth simulation. No sensor noise or finite-detector sampling calibration tested. No failed preliminary numerical runs.

Exact executed script (OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, cumulative_simpson
rng=np.random.default_rng(541203)
def run(N,a,b,m,g,kind,phase,nt=401):
 x=2*np.pi*np.arange(N)/N;k=np.fft.fftfreq(N,1/N)
 def dx(y):return np.fft.ifft(1j*k*np.fft.fft(y)).real
 def metric(c):
  if kind=='exp':return np.exp(2*g*c),2*g*np.exp(2*g*c)
  if kind=='power':
   assert np.min(1+g*c)>0
   return (1+g*c)**2,2*g*(1+g*c)
  return np.ones_like(c),np.zeros_like(c)
 c=.08*np.cos(x+.2);p=.21*np.cos(2*x+phase)+.13*np.sin(3*x-.1)
 v=.04*np.sin(x+.1);w=.17+.42*np.sin(2*x+phase)+.39*np.cos(3*x-.1)
 y0=np.r_[c,p,v,w]
 def rhs(t,y):
  c,p,v,w=np.split(y,4);cx,px=dx(c),dx(p);F,F1=metric(c)
  return np.r_[v,w,a*dx(cx)+F1/2*(w*w-b*px*px)-m*m*c,b*dx(px)-F1/F*(v*w-b*cx*px)]
 def obs(y):
  c,p,v,w=np.split(y,4);cx,px=dx(c),dx(p);F,F1=metric(c);V=m*m*c*c/2
  h=(v*v+F*w*w+a*cx*cx+b*F*px*px)/2+V
  P=-(v*cx+F*w*px);J=-(a*v*cx+b*F*w*px)
  return h,P,J,V,F*w
 def interval(y,l,r):
  f=np.fft.fft(y)/N; mask=k!=0
  return (f[0]*(r-l)+np.sum(f[mask]*(np.exp(1j*k[mask]*r)-np.exp(1j*k[mask]*l))/(1j*k[mask]))).real
 def point(y,l):return (np.fft.fft(y)@np.exp(1j*k*l)/N).real
 ts=np.linspace(0,3,nt);s=solve_ivp(rhs,(0,3),y0,t_eval=ts,rtol=2e-10,atol=2e-12,method='DOP853',max_step=.02);assert s.success
 E0,P0,_,_,Q0=obs(y0);E0=E0.mean();P0=P0.mean();Q0=Q0.mean();err=0;meas=[];pred=[];donly=[];vonly=[]
 for t,y in zip(ts,s.y.T):
  h,P,J,V,Q=obs(y);err=max(err,abs(h.mean()/E0-1),abs(P.mean()-P0)/E0,abs(Q.mean()-Q0)/abs(Q0))
  M=[];D=[];G=[]
  for sig in [-1,1]:
   l=.37+sig*t;r=l+1.4
   M.append(interval(h+sig*P,l,r));d=J-P;z=-2*sig*V
   D.append(point(d,l)-point(d,r));G.append(point(z,l)-point(z,r))
  meas.append(M);donly.append(D);vonly.append(G)
 meas=np.array(meas);change=meas-meas[0];D=cumulative_simpson(donly,x=ts,axis=0,initial=0);V=cumulative_simpson(vonly,x=ts,axis=0,initial=0)
 scale=2*np.pi*E0
 norms=lambda z:np.max(abs(z))/scale
 out=np.array([err,norms(change),norms(change-D-V),norms(change-D),norms(change-V),norms(D),norms(V),Q0])
 assert err<1e-7 and out[2]<2e-7,out
 return out,s.y[:,-1]
rows=[]
for kind in ['exp','power','flat']:
 for a,b,m in [(1,1,0),(1,1,.7),(.75,1.3,0),(.75,1.3,.7)]:
  v,_=run(96,a,b,m,.6,kind,.4);rows.append(v);print(kind,a,b,m,v)
for j in range(8):
 a,b=rng.uniform(.65,1.45,2);m=rng.uniform(0,.9);g=rng.uniform(.2,.75);phase=rng.uniform(0,2*np.pi)
 v,_=run(96,a,b,m,g,['exp','power'][j%2],phase);rows.append(v)
v,y=run(96,.75,1.3,.7,.6,'exp',.4);z,w=run(192,.75,1.3,.7,.6,'exp',.4,801);rows.extend([v,z]);ref=np.max(abs(y.reshape(4,96)-w.reshape(4,192)[:,::2]));print('ref',ref,'quad',v[2],z[2]);assert ref<1e-6
rows=np.array(rows);assert rows[0,1]<1e-8 and rows[1,3]>.001 and rows[2,4]>.001 and rows[3,3]>.001 and rows[3,4]>.001
print('FINAL',len(rows),rows.max(axis=0), 'min charge', min(rows[:,-1]))
~~~

Manager handoff: scoped CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, review momentum flux sign and moving-boundary identity, no claim beyond model. P1/G1 OPEN. RESUME HERE: check manager curvature-probe outcome and find an independently calibrated observable that tests whether it actually selects a native spectrum, not another stress or detuning sweep. No routine notification. No changes to prior evidence, board, other lanes, gates, CI registration or schedules.
