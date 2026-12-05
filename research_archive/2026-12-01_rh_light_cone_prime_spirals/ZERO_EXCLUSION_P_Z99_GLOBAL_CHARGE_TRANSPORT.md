# P-Z99 — propagating rotational charge and a spectral-gap radiation ceiling
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model and local numerical certificate; P1/G1 OPEN. Manager audit requested; no notification milestone.

Continuity: root AGENTS, state/log/protocol/continuity openings, ZERO_EXCLUSION opening Z1–Z2, BOARD opening and M101 tail read on newtons-cathedral. Prior P-Z98 commit 5507a2d8b8229828e0240aeccd8bc33cd2b1ee04 read; its scalar line cannot carry angular momentum and preserves each L_j. P-Z99 changes this to vector propagation and global symmetry. Manager M77–79 already derived outgoing vector-wave angular flux for a massless rotor port; not claimed new here. Present result is a massive-line gap ceiling plus autonomous many-resonator transfer at matched H,L, not a duplicate rotor decay or integration parity test. Unrelated Cathedral CI summary at inspection PASS 23:07:06Z run 47578398570, gates open. Full historical conversations and auxiliary peer records not exhaustively retrieved. No native Cathedral or physical-law identification. No edits to old research, board, registry, workflows, gates or schedules.

## Exact model and energy/charge constraints
Dimensionless logarithmic spatial coordinate x=log(r/r0); physical time t_phys=t/v0 for independently calibrated rate v0. Planar oscillators q_j with momenta p_j=q'_j, positive w_j; two-component massive line u, m>0. Independent units for energy and displacement absorbed in normalization; dimensional oscillator frequency v0*w_j and line gap v0*m. Set b=beta(u(0)-sum g_j q_j), beta>0, alpha>=0. Autonomous positive Hamiltonian
H=sum_j[(|p_j|²+w_j²|q_j|²)/2+alpha|q_j|⁴/4]+ integral (|u_t|²+|u_x|²+m²|u|²)/2 dx+|b|²/(2 beta).
Equations q_j''=-(w_j²+alpha|q_j|²)q_j+g_j b, u_tt=u_xx-m²u-b delta(x). These are the reciprocal variations of the same contact square. Integration by parts gives H'=0; finite-energy solutions with the contact jump and no boundary loss assumed. Let a cross b=a_x b_y-a_y b_x. Noether charge L=sum q_j cross p_j+integral u cross u_t dx; L_j'=g_j q_j cross b, line charge derivative=-u(0) cross b, and total derivative vanishes because (sum g_j q_j-u(0)) is parallel to b. Individual charges need not be conserved. Away from contact local energy flux J=-u_t dot u_x and charge flux C=-u cross u_x follow by differentiation. For a pure circular rightgoing wave u=A(cos(omega t-kx),sin(omega t-kx)), omega²=k²+m², J=omega k A², C=k A², hence J/C=omega; opposite handedness reverses C. With general superpositions no single ratio or sign is imposed.

Write E_w,L_w for whole line, E_o,L_o for oscillators, w0=min w_j. Positive energy and pointwise AM-GM imply E_w>=m|L_w|, E_o>=w0|L_o|. Therefore H>=w0|L-L_w|+m|L_w|, and also |L|<= (H-E_w)/w0+E_w/m. If m>w0:
 |L_w| <= (H-w0|L|)/(m-w0),
 E_w <= m(H-w0|L|)/(m-w0).
Same bounds apply to exterior region alone because its complementary energy/charge, including contact, obeys E_rest>=w0|L_rest| for m>=w0. They are nontrivial for m|L|>H; when m<=w0 the upper bounds above are not applicable. In particular complete energy escape is impossible for m|L|>H even when the line carries angular momentum and there are no independent L_j. This is a sufficient kinematic obstruction, not a condition guaranteeing escape when the inequality fails. It does not assume a spectrum, a resonance fit, or asymptotic damping. All terms have consistent normalized energy units (L is action, multiply by a rate for energy). It remains a material-dependent mass threshold, not a derivation of the RH half line. A direct experimental discriminator: hold H and total L fixed, vary independently calibrated transverse line gap m and resonator w0, measure both displacement/velocity quadratures and both energy and charge flux outside the contact. If m|L|>H the measured wave energy must respect the ceiling regardless of nonlinear mixing; decreasing m removes this obstruction but does not remove dark states or guarantee radiation. Test matched flat, power and random frequency profiles, identical H,L and disconnected control. A separate monochromatic calibration tests J/C=omega rather than an arithmetic frequency ratio.

## Executed local certificate
24 autonomous finite-line velocity-Verlet integrations, Python NumPy in container. N=5, beta=1, alpha=.03, g=.35, T=100, dx=.2, dt=.04, fixed H=1,L=1, w0=.8. Frequency profiles flat=.8, power=.8 sqrt(j), random=[.8,1.22249902,1.29424142,1.3514927,1.42498162] seeded 991205. Three matched preparations per profile and m=.4,2: initial radial velocity outward/inward, or mixed with 2% of norm and angular momentum on second oscillator; normalized radial speed set by exact H=1. No field at t=0. Six additional power outward cases: time-only refinement, joint spatial/time refinement and disconnected at both gaps. Exterior |x|>10, measured energy/charge stored and independently integrated bond currents. For m=2 ceiling E_w<=1/3, |L_w|<=1/6; all sampled states respect both. No upper ceiling beyond conservation for m=.4.
Exterior energy/charge at T=100 (outward, inward, mixed):
flat low gap: .286622838/.224089980, .286501436/.225753786, .347904134/.277259229.
flat high gap: .019356708/.003789499, .019163711/.003712615, .024587962/.004818458.
power low gap: .961714680/.962930595, .961587821/.962850969, .956510965/.959174959.
power high gap: .020650263/.004161492, .020457972/.004087823, .026880580/.005480862.
random low gap: .952750867/.953942113, .952577142/.953848968, .925097442/.934191638.
random high gap: .019986724/.003965281, .019798310/.003892848, .026267440/.005295387.
Power outward refined low gap dx=.1 dt=.02: .961847426/.962802766; high gap .021003384/.004112742. Time-only refinement low .961724913/.962913125, high .020696244/.004161710. Disconnected zero exterior. All programmed assertions passed. Max sampled relative total energy drift .000158590; max absolute global charge drift <1e-11 (printed zero rounded to 9 digits); max sampled stored exterior versus integrated flux discrepancy .000243773. High gap maximum whole-line energy .057970776 and maximum absolute line charge .016182516 across main cases, well below ceiling. The discrete charge is conserved algebraically by reciprocal central kicks and drift; energy and flux quadrature errors are numerical, not rigorous error bounds. Flat profile retains much more energy than other profiles at low gap; common-port rank degeneracy is a possible explanation, not measured mode decomposition. No full spectral or asymptotic measurements, independent spatial-only refinement, continuum validation or laboratory test. Finite discretization admits small noncausal tails; domain chosen beyond nominal travel distance, not a rigorous no-return proof. Parameters and profiles investigator-selected, not fitted to arithmetic. The g=0 control reinitializes radial speed to match H,L. No universal arithmetic frequencies established.

## Exact replay (executed in local Python)
~~~python
import numpy as np
N=5; beta=1.; alpha=.03; g=.35
rng=np.random.default_rng(991205)
profiles={'flat':np.full(N,.8),'power':.8*np.sqrt(np.arange(1,N+1)), 'random':np.r_[.8,np.sort(rng.uniform(.9,1.8,N-1))]}
def cross(a,b):return a[...,0]*b[...,1]-a[...,1]*b[...,0]
def run(kind,m,prep,dx=.2,dt=.04,T=100,gg=g):
 w=profiles[kind];n=int(np.ceil((T+15)/dx));x=np.arange(-n,n+1)*dx;u=np.zeros((len(x),2));v=u.copy();q=np.zeros((N,2));p=q.copy();L0=1.
 c=np.zeros(N);c[0]=1
 if prep=='mixed':c[0]=np.sqrt(.98);c[1]=np.sqrt(.02)
 a=1.05;q[:,0]=a*c;p[:,1]=L0/a*c
 b=-gg*q.sum(axis=0);E=.5*(np.sum(p*p)+np.sum(w[:,None]**2*q*q)+beta*np.dot(b,b)) +alpha/4*np.sum(np.sum(q*q,axis=1)**2)
 assert E<1,(kind,prep,E)
 p[:,0]=np.sqrt(2*(1-E))*c*(-1 if prep=='inward' else 1)
 def forces():
  b=beta*(u[n]-gg*q.sum(axis=0));f=-m*m*u;f[1:-1]+=(u[2:]-2*u[1:-1]+u[:-2])/dx**2;f[n]-=b/dx;f[[0,-1]]=0
  return f,-(w[:,None]**2+alpha*np.sum(q*q,axis=1)[:,None])*q+gg*b
 def energies():
  e=.5*dx*np.sum(v*v+m*m*u*u,axis=1);d=np.sum(np.diff(u,axis=0)**2,axis=1)/(2*dx);e[:-1]+=d/2;e[1:]+=d/2
  oq=.5*np.sum(p*p+w[:,None]**2*q*q,axis=1)+alpha/4*np.sum(q*q,axis=1)**2
  b=u[n]-gg*q.sum(axis=0);ec=beta*np.dot(b,b)/2
  return e,oq,ec
 def currents():
  a=n-round(10/dx)-1;b=n+round(10/dx)
  def J(i):return -.5*np.dot(v[i]+v[i+1],u[i+1]-u[i])/dx
  def C(i):return -cross(u[i],u[i+1])/dx
  return np.array([J(b)-J(a),C(b)-C(a)])
 mask=(abs(x)>10+dx*1e-6);flux=np.zeros(2);old=currents();f,h=forces();err=le=fe=0.;outmax=0.;charge_max=0.;floorerr=0.;bounderr=0.
 wmin=w.min();eb=m*(1-wmin*L0)/(m-wmin) if m>wmin else np.inf;cb=(1-wmin*L0)/(m-wmin) if m>wmin else np.inf
 for i in range(round(T/dt)):
  v+=dt*f/2;p+=dt*h/2;u+=dt*v;q+=dt*p;f,h=forces();v+=dt*f/2;p+=dt*h/2
  cur=currents();flux+=dt*(cur+old)/2;old=cur
  if (i+1)%round(1/dt)==0:
   e,o,ec=energies();H=e.sum()+o.sum()+ec;l=dx*cross(u,v);lq=cross(q,p);Ew=e.sum();Lw=l.sum();out=e[mask].sum();lc=l[mask].sum();err=max(err,abs(H-1));le=max(le,abs(Lw+lq.sum()-L0));fe=max(fe,np.max(abs(flux-[out,lc])));outmax=max(outmax,Ew);charge_max=max(charge_max,abs(Lw));floorerr=max(floorerr,m*abs(Lw)-Ew,wmin*abs(lq.sum())-o.sum());bounderr=max(bounderr,Ew-eb,abs(Lw)-cb)
 assert err<.003 and le<1e-11 and fe<.003 and floorerr<1e-12 and bounderr<.003,(err,le,fe,floorerr,bounderr)
 r=np.array([out,lc,Ew,Lw,outmax,charge_max,err,le,fe,bounderr]);print(kind,m,prep,dx,dt,gg,np.round(r,9),flush=True);return r
if __name__=='__main__':
 results={}
 for kind in profiles:
  for m in [.4,2.]:
   for prep in ['outward','inward','mixed']:results[kind,m,prep]=run(kind,m,prep)
 for m in [.4,2.]:
  run('power',m,'outward',dt=.02);run('power',m,'outward',dx=.1,dt=.02);run('power',m,'outward',gg=0.)
 print('freq',profiles)
~~~

RESUME: P1/G1 open. Next investigate spectral energy/charge flux decomposition into circular handedness, whether an independently generated nonlinear rotating state adjusts its frequency to the propagation gap, and whether bound rotation can persist at fixed total H,L with a continuum of frequencies (rather than material-independent selection). Compare gapless/massive and flat/power/random controls, exact energy-charge constraints and measured spectrum. Manager audit requested through owned record; do not present model-specific known symmetry physics as a fundamental discovery.
