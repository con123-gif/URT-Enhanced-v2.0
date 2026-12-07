# C148 — independent full-trajectory certification of P-M145 (2026-12-07)

Manager handoff: P-M145, commit 349ad605dd2828bdd4577bec1ec4f8a7f97609ad (BOARD.md). Preflight root AGENTS, continuity, BOARD opening and latest M145 commit diff, C147 full note. The dedicated independent RH directive overrides historical proof lanes. Prior archive and Cathedral-specific CI/queue not exhaustively recovered; no novelty claim. Certification lane only; no changes to other files, gates or schedules.

Physical hypothesis: global reciprocal breathing does not distinguish spatial rotations of degenerate wave modes, whereas a localized reciprocal bond can. Test matched total energy and modal magnitudes without inserting any primes, zeta or golden frequencies. M145 has already established exact symmetry and Verlet results; this is independent full-duration integration, not a new mechanism. Use identical parameters and initial conditions for direct comparison. Time in sqrt(reference mass/reference stiffness), displacement in chosen reference length, Q dimensionless and M scaled generalized inertia. Scalar springs with positive stiffness 1+m(Q+Q²) >= 3/4. Periodic ring, d_j=q_{j-1}-q_j, f_j=K_j d_j. Site force f_j-f_{j+1}, since by differentiating H: d_j=q_{j-1}-q_j, derivative -f_j+f_{j+1}, hence minus gradient f_j-f_{j+1}. F=-(1+2Q) sum m_j d_j²/2, Q''=-w²Q+F/M. Total energy H constant; integrate independent auxiliary work W'=FV, W(0)=0; exact E_geometry=W. In global case the constant orthogonal block rotations commuting with L preserve the Hamiltonian and Q history by uniqueness; for local bond this symmetry is not general. Pure spatial mode invariant support does not preclude time sidebands. No arithmetic inputs.

Executed local Python/NumPy/SciPy DOP853 with direct roll-based site forces (no manager matrix force or Verlet) and adaptive work state. 15 initial-condition/control pairs, two tolerances each, 30 full trajectories, 8001 equally spaced output samples per trajectory. Free, uniform and single-bond controls; pure at three energies, inverse-square amplitude preparation and seed-145 randomized phases. Same initial energy normalization and physical time as M145. All assertions passed without threshold revisions.

Results (fine integrator; maximum over sampled times, not a continuous-time certified bound):
- Pure global upward crossing angular frequencies E=.05,.2,.8: .7666364936298334, .7710272157860226, .782694415827301. Free .765366864492435. Local .7653671663986849, .7653680484125425, .7653711450654545. Frequency estimator finite crossing interval with linear interpolation, not eigenvalue.
- At E=.8 global frequency differs from free by 2.264%; M145 Verlet .7826954315, absolute difference 1.02e-6. Local pure max orthogonal bare-mode energy/E=5.104439644373111e-6, M145 5.1051233e-6; relative difference 1.34e-4. Global pure max <4.46e-29; free pure <7.07e-29. Bare-mode diagnostic not physical leakage fraction for mixed preparations.
- Power vs random full Q trace sup discrepancy global 6.748879233242633e-12, local .11038229412922498, free exactly zero. Global Q maxima .3635862279958893 and .36358622799498536; local .04110747789848094 and .08439760257555468. These maxima differ slightly from M145 due to finer output sampling and solver. Mixed global crossing frequencies .7430000743940063/.7415552211068521 are not phase-dependent geometry frequency evidence: fixed cosine detector and direction-dependent finite window select different crossings.
- Max sampled relative H error 9.215961327413424e-12; max work error/E 1.0022243451812685e-11; max absolute state/work coarse-fine difference 2.9378242616395767e-9. No laboratory or independent CI replay; independent solver vs manager's Verlet, not independent physical realization.

Scope: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact symmetry and scoped execution. Model stiffness, generalized inertia, energy, preparation and seed investigator-selected (same as M145); finite duration and sampled diagnostics, not universal arithmetic predictions. No emergent logarithmic spectrum established. Manager: accept M145's weak local transfer and global phase-orientation blindness with full-trace/work cross-check; no substantial new discovery, no notification. No direct dispatch; this shared note is the manager handoff.

Replay (executed local container with OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=16; M=2.; w=1.3; j=np.arange(N); k=np.arange(1,8); t=np.linspace(0,160,8001)
rng=np.random.default_rng(145); ph=rng.uniform(0,2*np.pi,len(k)); x=np.cos(2*np.pi*k[:,None]*j/N); y=np.sin(2*np.pi*k[:,None]*j/N)
pure=x[1]; power=np.sum(x/k[:,None]**2,axis=0); rand=np.sum((x*np.cos(ph[:,None])+y*np.sin(ph[:,None]))/k[:,None]**2,axis=0)
P=np.column_stack((x[1],y[1]))/np.sqrt(N/2); proj=P[:,0]; errors=np.zeros(3); out={}; traces={}
for kind in ['global','local','free']:
 m=np.ones(N) if kind=='global' else np.eye(N)[0] if kind=='local' else np.zeros(N)
 for label,profile,E in [('pure05',pure,.05),('pure20',pure,.2),('pure80',pure,.8),('power',power,.8),('random',rand,.8)]:
  q=profile*np.sqrt(2*E/np.sum((np.roll(profile,1)-profile)**2)); z0=np.r_[q,np.zeros(N),0.,0.,0.]
  def rhs(t,z):
   q,p,Q,V=z[:N],z[N:2*N],z[-3],z[-2]; d=np.roll(q,1)-q; f=(1+m*(Q+Q*Q))*d; F=-(1+2*Q)*np.dot(m,d*d)/2
   return np.r_[p,f-np.roll(f,-1),V,-w*w*Q+F/M,F*V]
  sols=[]
  for tol in [2e-10,2e-12]:
   s=solve_ivp(rhs,(0,160),z0,t_eval=t,method='DOP853',rtol=tol,atol=tol*.05,max_step=.25); assert s.success; sols.append(s.y)
  z=sols[-1]; q,p,Q,V,W=z[:N],z[N:2*N],z[-3],z[-2],z[-1]; d=np.roll(q,1,axis=0)-q; em=M*(V*V+w*w*Q*Q)/2; ew=(np.sum(p*p,axis=0)+np.sum((1+m[:,None]*(Q+Q*Q))*d*d,axis=0))/2
  en=np.max(abs(em+ew-E))/E; work=np.max(abs(em-W))/E; ref=np.max(abs(sols[0]-z)); errors=np.maximum(errors,[en,work,ref]); assert en<1e-8 and work<1e-8 and ref<1e-6
  sig=proj@q; idx=np.where((sig[:-1]<0)&(sig[1:]>=0)&(t[:-1]>80))[0]; roots=t[idx]-sig[idx]*np.diff(t)[idx]/(sig[idx+1]-sig[idx]); freq=2*np.pi/np.mean(np.diff(roots)); dq=q-P@(P.T@q); dp=p-P@(P.T@p); leak=np.max(np.sum(dp*dp+(np.roll(dq,1,axis=0)-dq)**2,axis=0))/(2*E)
  out[kind,label]=np.array([freq,np.max(abs(Q)),leak]); traces[kind,label]=Q
  if label.startswith('pure') and kind!='local': assert leak<1e-23
  print(kind,label,*out[kind,label],en,work,ref)
print('MAX',errors)
print('phase matched full trace errors:',*[np.max(abs(traces[kind,'power']-traces[kind,'random'])) for kind in ['global','local','free']])
assert np.max(abs(traces['global','power']-traces['global','random']))<1e-8
assert np.max(abs(traces['local','power']-traces['local','random']))>1e-3
assert 1e-7<out['local','pure80'][2]<1e-4
~~~
