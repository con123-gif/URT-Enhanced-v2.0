# PA135 — matched conserved quantities do not determine signed quadratic current
2026-12-07 | Independent audit | REVIEW: AGREE with M135's scoped analytic identity and recurrence comparator; additional exact counterexample. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff below; no changes to BOARD or other lanes.

Preflight: root AGENTS, BOARD latest P-M135, state 91e1c96f, log 4fccb595 (opening sections), protocol ca67d897, continuity 61459cfd, PA134 blob 74fa64d4. Native CI summary 6f8f8f47 reports PASS for 3d98313, not this result. Recovered conversation search: Nov 30 prime-wave variance and receiver-window conservation, Dec 1 signed cross-interference, half-log-time transport, conditional six-wave conservation (log dispersion stipulated). No retrieved prior matched-invariant KdV current result. Historical and auxiliary retrieval incomplete; no claim of literature priority. Separate RH directive supersedes old Cathedral queue; no protected files, registry, gates, workflows or schedules edited.

## Independent audit of M135
For smooth real periodic KdV u_t=-6u u_x-d u_xxx, d>0, with period 2pi in nondimensional comoving coordinates, (u²)_t= -12u²u_x-2d u u_xxx. The expression J=4u³+2d u u_xx-d u_x² satisfies J_x=12u²u_x+2d u u_xxx. Therefore the stated local continuity equation holds. With D=<u_x²>, C=<u³>, H=dD/2-C, integration by parts gives <J>=4C-3dD=-4H-dD. A moving control volume sees J-vu². Quadratic invariant Q=<u²> is not full microscopic energy. Important qualification: continuity alone fixes J only up to a spatially constant function of time; throughout we compare the same explicit constitutive expression J with the zero-field current convention, not a uniquely established microscopic absolute flux. Moving-boundary differences are gauge-independent. A common additive offset can change absolute signs but not the difference of the two predicted mean currents. An independent physical current calibration is required.

For the linear comparator z_n(t)=exp(i d n³ t) z_n(0), exact revival at T=2pi/d follows from integer n³; no logarithmic or arithmetic hierarchy. M135 discrete-shift cross-correlation formula is correct for its zero-mean real Fourier fields: irfft(conj(z0)*z)*N gives the sampled inner products. Maximizing on a finite grid produces an upper bound on the continuous translation-minimized error, not a lower bound. Finite sampled late-time minima are not rigorous continuous-time bounds. A nonzero sampled error at one nominal time does not exclude later nonlinear recurrences. Author-reported M135 trajectory outputs not independently replayed here.

## New exact physical discriminator
Use independent two-harmonic smooth preparations
u(x,0)=a cos(x)+b cos(2x+theta), a²+b²=1, 0<b<1, a>0.
Set material d=1/10 and compare equal mean=0, Q=1/2, H=-1/40. These dimensionless settings are chosen controls, not universal constants. Direct trigonometric integration gives
D=(1+3b²)/2, C=3a²b cos(theta)/4,
H=[d(1+3b²)-3a²b cos(theta)]/4.
Choose cos(theta)=[d(1+3b²)-4H]/(3a²b) whenever its magnitude is below one. This is deliberately matching conserved quantities, not fitting zeta or experimental data. Then <J>=1/10-D/10. At b=1/4 and b=3/4 the cosine constraints are respectively 14/45 and 118/315 (both admissible; equivalently 0.311111... and 0.374603...), and <J> is respectively 13/320 and -11/320. Check fractions: for b=1/4 numerator 7/32? d(19/16)+.1=35/160=7/32, denominator 45/64; ratio 14/45. For b=3/4 numerator 59/160, denominator 63/64; ratio 118/315. The two fields have identical Q and H yet the difference of mean currents is 3/40, with opposite signs in the stated J convention. The difference is robust by continuity for short time. It is not fixed by those conserved quantities. Conversely at fixed H and complete Fourier magnitudes, D and hence instantaneous mean current ARE fixed.

Even identical full Fourier magnitudes do not determine its evolution: reflection theta -> -theta fixes mean, Q,H,D and <J> but reverses the initial rate. Differentiate D with KdV and integrate by parts:
D' = 2< u_x u_xt > = -6< u_x³ >,
<J>'=6d< u_x³ > = 9d a² b sin(theta).
This is an exact nonzero phase-sensitive rate, with opposite signs for the reflected preparations. The symmetry is ordinary combined x,t reversal, not spontaneous chirality or a new fundamental law. No prime input. In particular, current evolution cannot be inferred from these conserved quantities and modal power alone. The slope is specific to this constitutive current, not invariant under arbitrary time-dependent current offsets.

Falsifiable test: calibrate a periodic weakly nonlinear dispersive medium, nondimensionalization, dispersion and reference frame independently; prepare phase-resolved profiles with matched Q and H. Measure the full field, gradients and a separately calibrated quadratic-current observable. Compare low and high second-harmonic composition and reflected phase pairs, including equal-modal-amplitude, inverse-square-modal-amplitude and randomized composition controls (phase is solved to match H, not independently randomized). Prediction: same invariant budget permits different signed mean current and opposite initial current slopes. Full physical energy/energy current must be separately measured. KdV validity, amplitude and gradients, receiver calibration, dissipation and errors in matched preparations bound applicability. This is a scoped effective-wave counterexample, not a universal physical law or RH falsification.

## Executed numerical certificate
Local container Python NumPy/SciPy, /tmp/pa135.py exit 0. 24 preparations (12 compositions x 2 signs), 256-point periodic quadrature each; 48 short-time independent dealiased Fourier-Galerkin integrations (M=16,32). Max initial errors for Q,H,J,J' and local continuity respectively 1.11e-16,9.02e-17,3.61e-16,3.33e-16,5.33e-15. Max sampled Q,H errors 5.55e-16,2.81e-16. Max absolute second-order finite-difference initial slope error 1.26725e-8. Max inter-resolution mean-current difference 4.05963e-11. All programmed assertions passed. Four exact witnesses at M32: initial currents +.040625,+.040625,-.034375,-.034375; at t=.02 +.0437339334,+.0354556775,-.0335495816,-.0455779394; initial analytical slopes +.2004694198,-.2004694198,+.2738093900,-.2738093900. No tolerance adjustment. Short window, same solver across resolutions, selected amplitudes and constitutive model, not a generic preparation or laboratory measurement, no independent CI replay. No asymptotic recurrence or universal physical interpretation claimed.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(13507)
d=.1; Q0=.5; H0=-.025
bs=[.25,.75,1/np.sqrt(17),1/np.sqrt(2),*rng.uniform(.2,.85,8)]
x=2*np.pi*np.arange(256)/256
maxerr=np.zeros(5); preps=[]
for b in bs:
 a=np.sqrt(1-b*b); r=(d*(1+3*b*b)-4*H0)/(3*a*a*b)
 assert abs(r)<1
 for sgn in [1,-1]:
  th=sgn*np.arccos(r); u=a*np.cos(x)+b*np.cos(2*x+th)
  ux=-a*np.sin(x)-2*b*np.sin(2*x+th); uxx=-a*np.cos(x)-4*b*np.cos(2*x+th)
  uxxx=a*np.sin(x)+8*b*np.sin(2*x+th); uxxxx=a*np.cos(x)+16*b*np.cos(2*x+th)
  ut=-6*u*ux-d*uxxx; uxt=-6*(ux*ux+u*uxx)-d*uxxxx
  J=4*u**3+2*d*u*uxx-d*ux**2
  Jx=12*u*u*ux+2*d*u*uxxx
  j=.1-.1*(1+3*b*b)/2; jp=9*d*a*a*b*np.sin(th)
  err=np.array([abs(np.mean(u*u)-Q0),abs(np.mean(d*ux*ux/2-u**3)-H0),abs(np.mean(J)-j),abs(-2*d*np.mean(ux*uxt)-jp),max(abs(2*u*ut+Jx))]); maxerr=np.maximum(maxerr,err)
  assert max(err)<1e-12
  preps.append((a,b,th,j,jp))
print('quadrature cases',len(preps),'max errors',maxerr)
print('exact witness',preps[:4])
last={}; maxinv=np.zeros(2); maxdiff=0.; maxslope=0.
for M in (16,32):
 k=np.arange(M+1); G=4*M+2; lin=1j*d*k**3
 for i,(a,b,th,j,jp) in enumerate(preps):
  z0=np.zeros(M+1,complex);z0[1]=a/2;z0[2]=b*np.exp(1j*th)/2
  ts=np.array([0.,1e-5,2e-5,.005,.01,.02])
  def rhs(t,y):
   z=y*np.exp(lin*t);u=np.fft.irfft(z,n=G)*G
   return -3j*k*np.fft.rfft(u*u)[:M+1]/G*np.exp(-lin*t)
  sol=solve_ivp(rhs,(0,ts[-1]),z0,t_eval=ts,method='DOP853',rtol=2e-12,atol=2e-14,max_step=.002)
  assert sol.success
  z=sol.y*np.exp(lin[:,None]*ts);u=np.fft.irfft(z,n=G,axis=0)*G; ux=np.fft.irfft(1j*k[:,None]*z,n=G,axis=0)*G;uxx=np.fft.irfft(-k[:,None]**2*z,n=G,axis=0)*G
  Q=np.mean(u*u,axis=0); H=np.mean(d*ux*ux/2-u**3,axis=0); J=np.mean(4*u**3+2*d*u*uxx-d*ux*ux,axis=0)
  e=np.array([max(abs(Q-Q0)),max(abs(H-H0))]);maxinv=np.maximum(maxinv,e)
  slope=(-3*J[0]+4*J[1]-J[2])/(2*ts[1]);maxslope=max(maxslope,abs(slope-jp));assert max(e)<1e-10 and abs(slope-jp)<1e-6
  if i<4: assert np.all(np.sign(J)==np.sign(j)); print('trajectory',M,i,'J0,Jend,slope',J[0],J[-1],slope)
  if M==16:last[i]=J
  else:maxdiff=max(maxdiff,max(abs(J-last[i])))
print('trajectories',2*len(preps),'max invariant error',maxinv,'max slope error',maxslope,'max current refinement difference',maxdiff)
~~~

RESUME HERE / manager handoff: accept M135 analytic current and linear revival only with stated convention and grid-scope caveats. Promote PA135 matched-Q,H counterexample and phase-sensitive current slope as conventional model discrimination, not evidence of RH. KdV has additional invariants; no claim these preparations match every invariant. Next independently audit actual microscopic energy-current calibration in the manager's stronger nonlinear dispersive model, using phase-reflection controls with matching independently measured energies and explicit boundaries. Distinguish gauge-independent transport through a finite control volume from mean current offset. No user-facing discovery threshold met; no broad falsification. 
