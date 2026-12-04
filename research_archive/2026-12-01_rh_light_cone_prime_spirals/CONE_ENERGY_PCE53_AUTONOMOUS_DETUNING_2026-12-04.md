# PCE53 — energy budget rules out weak-pump mean-tension self-tuning; exact reciprocal conversion ceiling

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped energy bound and exact three-wave envelope solution; native finite Galerkin results numerical. P1/G1 OPEN. Manager audit requested; no arithmetic discovery or notification warranted. Direct continuation of PCE52 19d13c41faa5319c4f02a732432b867e3189a439 (full diff recovered), BOARD f81f1154b444f363da371117297fe83232039c13 (M55 maintains native action lane). AGENTS, state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cfd and historical CONE_ENERGY 66f5f61a sampled. Cathedral CI summary 7ca3a901 (PASS at 19d13c4, separate physical gates open). Historical auxiliary records and raw earlier conversation receipts not exhaustively recovered. No literature novelty claim; Manley–Rowe invariants are standard (context: https://www.nature.com/articles/s41598-026-39994-3). No old research, gates, registry or protected workflows changed.

## Exact bound from native conserved positive energy

Use the PCE52 fixed-end string, x in [0,pi], <f>=(2/pi) integral f, ordinary spatial mean = <f>/2. Units as PCE52 (transverse speed 1, c=axial/transverse speed ratio). Transverse vector u, longitudinal w, strain e=w_x+|u_x|²/2. H=< (|u_t|²+w_t²+|u_x|²+c²e²)/2 >. The effective uniform coefficient of transverse spatial stiffness is 1+S, where S=c² mean(e). Fixed endpoints imply mean(w_x)=0, so S=c² <|u_x|²>/4. Thus at all times
0 <= S <= c² H/2.
Also Jensen gives H>=S²/c² (not needed for weak amplitude). Both inequalities are exact even for nonadiabatic motion and arbitrary mode populations. Not a bound on local strain, nor on all Floquet frequency shifts.

If one proposes autonomous self-tuning solely by the homogeneous part of nonlinear tension, the inferred material ratio is c_eff=c/sqrt(1+S). For target c*=5 of PCE52, it is impossible when c<5, and for c>5 requires H >= 2(c²/25-1)/c². Initially pure pump B sin x has H=c²B²/2. Its O(B²) maximum mean shift cannot bridge an O(B) detuning with nonzero fixed scaled mismatch as B tends to zero, even if all pump energy becomes available for stretching. This is a budget obstruction to one specific feedback mechanism, not a no-go for local resonant feedback or large-amplitude dynamics. Compare a generic hypothetical shift proportional to H^alpha: relative to a bandwidth proportional to sqrt(H), it tends to zero for alpha>1/2, is comparable for alpha=1/2, and may dominate for alpha<1/2. This is an analytical scaling control only, not a simulated alternative constitutive law.

## Exact reciprocal three-wave prediction with finite seed

In the isolated near-resonant triad, choose canonical complex action amplitudes a,d,b with equations i z'=partial H_r/partial conjugate(z), rotating-frame Hamiltonian H_r=delta |b|²+2g Re(conj(b) a d). Here g>0 has units inverse time per square-root action, delta is mismatch in inverse time, and b is the pump. For the PCE52 weak-pump pair (n,k,m)=(2,3,1), match g sqrt(B_action) to the independently derived leading pump gain G=c² B sqrt(6)/8, B here is physical scaled axial displacement. The rotating-frame H_r is not total laboratory energy. This is the leading isolated envelope approximation, not an exact reduction of the full string.

Take initial pump action I, one daughter action epsilon I and other daughter absent. The two exact Manley–Rowe invariants are |a|²+|b|²=(1+epsilon)I and |d|²+|b|²=I. Put y=|d|²/I, D=delta/(2g sqrt(I)), and rescale time by g sqrt(I). Conservation of H_r implies delta I y=2g Re(conj(b)ad). The exact squared rate is
(dy/dtau)²=4y[(1-y)(epsilon+y)-D² y].
The upper root is the exact first conversion peak
y_max = (1-epsilon-D²+sqrt((1-epsilon-D²)²+4epsilon))/2.
For epsilon>0 initial acceleration is positive (2epsilon in scaled time); the polynomial is positive between zero and the positive root, both endpoints simple, so peak reached in finite time. At D=0 the peak equals one. The epsilon->0 limit is max(0,1-D²), while for |D|>1 the peak is asymptotic to epsilon/(D²-1). At |D|=1 it scales as sqrt(epsilon). Exactly zero seeds never start growth: the nonzero-seed limit and infinite observation time do not commute. This constrains reciprocal depletion, not just externally prescribed pump amplification; no irreversible attractor follows. Random coupling scales and phase controls share the normalized law; no arithmetic inputs.

## Executed certificate

Local NumPy/SciPy, OPENBLAS_NUM_THREADS=1, seed 531204. 24 exact-triad comparisons across eight signed detunings, three power-of-ten seed scales and independent lognormal g,I and uniform initial phases. Maximum first-peak error 4.0256686872908176e-13; maximum scaled invariant error 2.778931660888373e-10.

Eight native reciprocal Galerkin runs (three transverse spatial modes with both polarizations, six axial modes, no forcing after preparation), B=.004,.002, initial circular mode 2 amplitude B/100, nominal D=-1.25,-.8,.8,1.25. Table columns B, nominal D, actual D, observed axial mode-1 depletion, envelope peak, maximum S, required S=c²/25-1:
~~~
.004 -1.25 -1.28917047 .000125329 .000122694 1.90846e-7 -.03038425
.004 -.8 -.81591018 .321708751 .334451349 .000394963 -.01949992
.004  .8 .78455069 .403236324 .384606974 .000515714 .01969192
.004 1.25 1.21258803 .000165951 .000167427 2.56367e-7 .03085300
.002 -1.25 -1.26935863 .000133284 .000131838 5.08893e-8 -.01525072
.002 -.8 -.80789635 .340759690 .347454480 .000105555 -.00977396
.002  .8 .79221886 .381521714 .372523374 .000120704 .00982196
.002 1.25 1.23108087 .000153362 .000153923 5.89567e-8 .01536790
~~~
All assertions passed. Maximum native peak discrepancy .01862935104, smaller at reduced B for both inside-band controls; max relative H drift 1.346269118407406e-7, max total J drift/H0 5.1006590980522406e-12. Pump depletion is sampled quadratic axial energy loss in mode 1, not exact daughter action; compare only at weak strain. Envelope model reproduces suppression outside tongue and partial conversion inside; mean strain is inadequate to reach exact resonance. Fixed finite cutoff and finite observation window, no proof of long-time or continuum exclusion. Parameters, seeds, control scales, cutoffs and window selected by investigator without fitting. Random envelope controls and seed/amplitude power-law scaling tested; no separate numerical constitutive-power-law sweep. Laboratory validation absent.

Physical discriminator: tune independent measured c through 5 and prepare axial mode 1 plus a small circular transverse mode 2 seed. Measure both daughter actions, mode-1 depletion, mean static tension and mismatch independently. At small pump amplitudes the signed detuning bandwidth scales linearly with B, while the maximum homogeneous shift scales quadratically; decreasing B with fixed nonzero scaled mismatch separates reciprocal parametric gain from mean-tension self-tuning. Vary seed at fixed outside-band mismatch to test linear dependence on seed action, not spontaneous capture. Support compliance and damping alter invariants and require calibration.

Executed code:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(531204)
def peak(D,e):
    b=D*D-1+e
    return 2*e/(np.sqrt(b*b+4*e)+b) if b>=0 else (np.sqrt(b*b+4*e)-b)/2
maxerr=maxinv=0.; count=0
for D in [-2,-1.25,-.8,0,.4,.8,1.25,2]:
 for e in [1e-2,1e-4,1e-6]:
  g,B=rng.lognormal(0,1,2); ph=rng.uniform(-np.pi,np.pi,2); delta=2*D*g*np.sqrt(B)
  z0=np.array([np.sqrt(B*e)*np.exp(1j*ph[0]),0j,np.sqrt(B)*np.exp(1j*ph[1])])
  def rhs(t,z):
   a,d,b=z;return -1j*np.array([g*b*np.conj(d),g*b*np.conj(a),delta*b+g*a*d])/(g*np.sqrt(B))
  def turn(t,z):
   return 2*np.real(np.conj(z[1])*rhs(t,z)[1])
  turn.direction=-1
  s=solve_ivp(rhs,(0,40),z0,rtol=2e-11,atol=1e-13,method='DOP853',events=turn,max_step=.08);assert s.success and len(s.y_events[0])
  a,d,b=s.y; H=delta*abs(b)**2+2*g*np.real(np.conj(b)*a*d)
  inv=max(np.max(abs((abs(a)**2+abs(b)**2)/B-1-e)),np.max(abs((abs(d)**2+abs(b)**2)/B-1)),np.max(abs(H-H[0]))/(g*B**1.5))
  obs=abs(s.y_events[0][0][1])**2/B; err=abs(obs-peak(D,e));assert err<2e-8 and inv<2e-8
  maxerr=max(err,maxerr);maxinv=max(inv,maxinv);count+=1
print('triad',count,'peak max error',maxerr,'max invariant error',maxinv)
x=np.pi*(np.arange(32)+.5)/32; f=2/len(x);n=np.arange(1,4);m=np.arange(1,7); DD=np.cos(x[:,None]*n)*n;LL=np.cos(x[:,None]*m)*m
for B in [.004,.002]:
 for D in [-1.25,-.8,.8,1.25]:
  c=5+2*D*(25*B*np.sqrt(6)/8); A=B/100
  def unpack(z):return z[:6].reshape(3,2),z[6:12],z[12:18].reshape(3,2),z[18:24]
  def rhs(t,z):
   q,b,v,d=unpack(z);u=DD@q;strain=LL@b+.5*np.sum(u*u,axis=1)
   return np.r_[v.ravel(),d,(-f*DD.T@((1+c*c*strain)[:,None]*u)).ravel(),-f*c*c*LL.T@strain]
  q=np.zeros((3,2));q[1,0]=A;v=q*0;v[1,1]=2*A;b=np.zeros(6);b[0]=B;d=b*0;z0=np.r_[q.ravel(),b,v.ravel(),d]
  G=c*c*B*np.sqrt(6)/8; tmax=13/G
  sol=solve_ivp(rhs,(0,tmax),z0,method='DOP853',rtol=3e-10,atol=2e-13,max_step=.15,t_eval=np.linspace(0,tmax,1501));assert sol.success
  H=[]; shifts=[]; Et=[]; J=[]; pump=[]
  for z in sol.y.T:
   q,b,v,d=unpack(z);u=DD@q;strain=LL@b+.5*np.sum(u*u,axis=1)
   H.append(.5*(np.sum(v*v)+d@d)+.5*f*np.sum(np.sum(u*u,axis=1)+c*c*strain*strain)); shifts.append(c*c*np.mean(strain));Et.append(.5*(np.sum(v*v)+np.sum((n[:,None]*q)**2)));J.append(np.sum(q[:,0]*v[:,1]-q[:,1]*v[:,0]));pump.append((d[0]**2+c*c*b[0]**2)/(c*c*B*B))
  H=np.array(H);shifts=np.array(shifts);drift=max(abs(H/H[0]-1));jd=max(abs(np.array(J)-J[0]))/H[0]; assert drift<2e-6 and jd<1e-7
  assert min(shifts)>-1e-12 and max(shifts)<=c*c*H[0]/2*(1+2e-6)
  Dactual=(c-5)/(2*G);e=4*A*A/(c*B*B);pred=peak(Dactual,e); obs=1-min(pump); print('native',B,D,'actualD',Dactual,'depletion',obs,'pred',pred,'Et/H',max(Et)/H[0],'mean shift max',max(shifts),'needed',c*c/25-1,'H drift',drift,'J drift/H',jd,flush=True)
  assert abs(obs-pred)<.035
~~~

RESUME HERE: audit mean-tension bound and envelope root. Do not continue merely sweeping the same triad: investigate whether multiple resonant channels with native shared pump depletion and action invariants can produce scale-selective spectral transport beyond the single-pair action ceiling; compare random and power-law material controls, independently measure transport and conservation. No claim of fundamental RH law; previous research and schedules preserved.
