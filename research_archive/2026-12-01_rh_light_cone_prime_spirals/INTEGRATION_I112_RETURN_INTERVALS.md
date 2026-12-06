# I112 — return-interval versus stationary crossing statistics
2026-12-06. WORK IN PROGRESS / NOT VERIFIED. P1/G1 OPEN. AGENTS a45bff80; BOARD M112 blob 3b48bd13376f4bed736c24db2763b592a71ff582; I111 338bc3df3a3de7a798d1b37cb11646a41f59b16f accepted by manager for local flux and local signed exit only. Manuscript e7155198; obligations c2e22015. Prior M75 billiard roof obstruction is not this Palm interval/empty-window comparison. I107 pending. Historical retrieval incomplete.
Use I110/I111 autonomous Hamiltonian H=p²/2+1-cos q+sum_j[P_j²+w_j²(Q_j-a_j sin q)²]/2 at H0=2+delta. Positive crossings of q=pi modulo 2pi; stationary intensity J=delta^m/(m Z). Let tau be the time from a positive crossing to the next positive crossing, under directional flux-weighted launches. Exact stationary empty-window relation P(no positive crossing in (0,t])=1-J E_flux[min(t,tau)], including invariant noncrossing components. Derive via disjoint crossing-associated intervals and invariant flow volume; no ergodicity or renewal independence needed. For uncoupled bath, e=p²/2 at crossing has density m/delta*(1-e/delta)^(m-1), and tau=4 K(2/(2+e))/sqrt(2(2+e)); log(32/e) asymptotic. Thus at fixed delta long gaps have exponential tail ~32m/delta exp(-t), despite log orbit periods. Test stationary shell starts versus independently sampled flux launches, uncoupled, flat, inverse-power frequency and seeded random profiles, measure no-positive-crossing fraction, first next positive-crossing survival, energy, timestep refinement and analytic uncoupled control. No assertion that coupled trajectories are chaotic without a measured diagnostic. No prime or zeta inputs. No arbitrary fit. Physical prediction compares crossing-triggered measurements and random-time measurements on calibrated conservative rotor/bath.
RESUME HERE: execute independent ensemble experiment, record limitations and integrate M112 audited I111 only.

## Executed result: exact interval identity and finite crossing experiment

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for analytic interval identity and uncoupled control, pending independent manager audit; finite numerical results author-executed only.

On the compact regular energy shell H0=2+delta with delta>0, use normalized microcanonical measure. Transverse positive crossing section has finite measure nu with total mass J (I111). Flow boxes have measure nu(dz) ds by Liouville invariance and the normal velocity factor. For nu-almost every positive crossing, positive recurrences hold in both time directions: cover transverse section by countably many local flow boxes and apply finite-measure recurrence (or recurrence of the section map); tangencies have zero flux. On the section suspension, the map (z,s), 0<s<tau(z), to the shell is one-to-one up to null endpoints, by the immediately preceding crossing. Its image is the component swept by positive crossings, not necessarily the whole shell. A random-time sample has a positive crossing within t iff it lies in the last min(t,tau(z)) portion of its interval. Hence P(no positive crossing in (0,t])=1-J E_flux[min(t,tau)] exactly. In particular fraction swept by positive crossings=J E_flux[tau]<=1, not necessarily 1. The derivative of the empty-window probability is -J P_flux(tau>t) at continuity points (right derivative everywhere). This is the stationary inspection/recurrence identity, not an assertion of independent renewal gaps. Long first-return time is not equivalent to long stationary survival or a spectral line.

Uncoupled control: e=p²/2 on the positive section has CDF 1-(1-e/delta)^m on 0<e<delta by uniform bath ball; tau=P_rot(e)=4 K(2/(2+e))/sqrt(2(2+e)) in dimensionless time (elliptic K parameter). This decreases strictly since the orbit-time integral is integral_0^{2pi} dq/sqrt(2(1+e+cos q)); as e->0, tau=log(32/e)+o(1). At fixed delta, P_flux(tau>t)~32m exp(-t)/delta. The log-period divergence therefore produces exponential long-return tails, not a logarithmic frequency ladder. Positive rotation fraction under the invariant measure is J E_flux[tau], precisely half the total rotating fraction by momentum reflection in the uncoupled control; negative rotations and librations do not cross positively. Time unit sqrt(I/U), intensity and asymptotic decay rate multiply sqrt(U/I) for dimensional time. No universal 1/2 coefficient. Coupling can change the return law even at unchanged crossing intensity; no ergodicity or asymptotic tail inferred for coupled cases.

Executed local container Python NumPy/SciPy: two independent ensembles (4096 stationary starts, 4096 flux starts) per profile; shared samples across profiles; 4 base matched-profile pairs plus 2 timestep-refinement pairs, 12 ensemble integrations total. Stationary q sampled by rejection with density (H0-1+cos q)^(m-1/2); conditional remaining 2m+1 rescaled momentum/shifted position coordinates uniform on sphere of radius sqrt(2(H0-V(q))). Flux coordinates uniform on ball. m=2, delta=.5; profiles uncoupled, uniform, power-law frequency, seeded random, coupling norm 1 except uncoupled. T=40, dt=.02 and refinement .01; positive crossings detected by increasing winding-cell index and linearly interpolated. Exact Z=23.62216749262366, J=.005291639729463138; uncoupled mean return 5.599781081605796 and total rotation fraction .059264048095442584. Identity J*mean=rotation fraction/2 passed 1e-10 tolerance. Windows 1,4,8,16,32,40. At T=40, stationary empty-window fraction / predicted from independent flux gaps / flux no-next-crossing fraction / measured crossing intensity:
uncoupled .96948242/.97052169/0/.005517578125;
flat .88037109/.87730440/.31958008/.005291748047;
power .82104492/.82445680/.66723633/.005364990234;
random .80493164/.80966959/.78686523/.005316162109.
Exact uncoupled stationary empty-window values [.99470836,.97883344,.97059301,.97036798,.97036798,.97036798] at the six windows (last decimals rounded; not an exact finite-time plateau). Max sampled absolute energy discrepancy .0010653272964074034 (relative .000426131), max refinement difference among the three empirical statistics .00244140625. All preset checks passed: absolute energy <.002, max empty-window mismatch <.045, intensity relative error <.13, uncoupled exact control .035/.015, refinement <.025. Large differences in finite-window coverage despite identical theoretical J. No tail extrapolation for coupled data; right-censored first returns, finite windows, shared profiles, single random seed, no independent integrator/quadrature replay or lab/CI. Crossings missed within one timestep cannot be rigorously excluded; refinement empirical only. No claim of chaos, asymptotic noncrossing fraction, or fundamental new law. Model, coupling, energy and sampling windows chosen as controls, not fitted. Previous M75 stationary billiard roof argument does not directly compute this interval/inspection statistic. No full historical transcript recovery. No arithmetic inputs.

Replay (equivalent to executed Python; removed unused dead conditional and unused import):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import ellipk
m=2; d=.5; N=4096; T=40.; windows=np.array([1.,4.,8.,16.,32.,40.]); H0=2+d
P=lambda E: 4*ellipk(E/2) if E<2 else 8*ellipk(2/E)/np.sqrt(2*E)
Z=quad(lambda e:P(e)*(H0-e)**(m-1),0,2,epsabs=1e-10)[0]+quad(lambda e:P(e)*(H0-e)**(m-1),2,H0,epsabs=1e-10)[0]
J=d**m/(m*Z)
period=lambda e:4*ellipk(2/(2+e))/np.sqrt(2*(2+e))
mean=quad(lambda e:period(e)*m/d*(1-e/d)**(m-1),0,d,epsabs=1e-10)[0]
rot=quad(lambda e:2*period(e)*(d-e)**(m-1),0,d)[0]/Z
assert abs(J*mean-rot/2)<1e-10
rng=np.random.default_rng(112)
q=[]
while len(q)<N:
 x=rng.uniform(-np.pi,np.pi,N); u=rng.random(N); q.extend(x[u<((H0-1+np.cos(x))/H0)**(m-.5)])
q=np.array(q[:N]); v=rng.normal(size=(N,2*m+1)); v*= (np.sqrt(2*(H0-1+np.cos(q)))/np.linalg.norm(v,axis=1))[:,None]
z=rng.normal(size=(N,2*m)); z*= (rng.random(N)**(1/(2*m))/np.linalg.norm(z,axis=1))[:,None];z*=np.sqrt(2*d)
prof={'uncoupled':(np.ones(m),np.zeros(m)),'flat':(np.ones(m),np.ones(m)/np.sqrt(m)),'power':(np.sqrt(np.arange(1,m+1)),np.ones(m)/np.sqrt(m)),'random':(np.random.default_rng(2112).uniform(.7,1.8,m),np.ones(m)/np.sqrt(m))}
def run(kind,dt):
 w,a=prof[kind]; x=np.r_[q,np.full(N,np.pi)];p=np.r_[v[:,0],np.sqrt(np.maximum(0,2*d-np.sum(z*z,axis=1)))];Q=np.r_[v[:,1:m+1]/w+a*np.sin(q[:,None]),z[:,:m]/w];Pp=np.r_[v[:,m+1:],z[:,m:]]
 def force(x,Q):
  B=w*w*(Q-a*np.sin(x[:,None]));return -np.sin(x)+np.cos(x)*np.sum(a*B,axis=1),-B
 def energy():return p*p/2+1-np.cos(x)+np.sum(Pp*Pp+w*w*(Q-a*np.sin(x[:,None]))**2,axis=1)/2
 err=np.max(abs(energy()-H0));F,G=force(x,Q);first=np.full(2*N,np.inf);count=np.zeros(2*N,int); cell=np.floor((x-np.pi)/(2*np.pi)).astype(int)
 for j in range(round(T/dt)):
  p+=dt*F/2;Pp+=dt*G/2;old=x.copy();x+=dt*p;Q+=dt*Pp;F,G=force(x,Q);p+=dt*F/2;Pp+=dt*G/2
  new=np.floor((x-np.pi)/(2*np.pi)).astype(int); hit=(new>cell); idx=np.flatnonzero(hit & np.isinf(first));first[idx]=j*dt+dt*(np.pi+2*np.pi*new[idx]-old[idx])/(x[idx]-old[idx]);count+=hit;cell=new
  if j%100==0:err=max(err,np.max(abs(energy()-H0)))
 err=max(err,np.max(abs(energy()-H0)))
 empty=np.mean(first[:N,None]>windows,axis=0);pred=1-J*np.mean(np.minimum(first[N:,None],windows),axis=0);surv=np.mean(first[N:,None]>windows,axis=0);rate=count[:N].mean()/T
 print(kind,dt,'empty',empty,'pred',pred,'surv',surv,'rate',rate,'maxerr',err,flush=True)
 assert err<.002 and np.max(abs(empty-pred))<.045 and abs(rate/J-1)<.13
 if kind=='uncoupled':
  exact=1-J*np.array([quad(lambda e:min(t,period(e))*m/d*(1-e/d)**(m-1),0,d,epsabs=1e-8,limit=200)[0] for t in windows]);print('exact',exact,'mean',mean,'rotation fraction',rot,flush=True);assert np.max(abs(empty-exact))<.035 and np.max(abs(pred-exact))<.015
 return empty,pred,surv,rate,err
if __name__=='__main__':
 print('Z,J',Z,J,flush=True)
 base={k:run(k,.02) for k in prof}
 for k in ['flat','random']:
  b=run(k,.01);a=base[k];diff=max(np.max(abs(a[i]-b[i])) for i in range(3));print('ref',k,diff,flush=True);assert diff<.025
 print('ALL CHECKS PASSED')
~~~

RESUME HERE: manager audit of section recurrence/suspension, endpoint asymptotic, independent ensemble sampling and crossing censoring. Retire saddle family as direct arithmetic selector absent independently generated observable. Distinct next possibility: autonomous spatially extended wave system whose travel-time and mode-density scalings are independently derived, with no preset logarithmic hierarchy, only after checking existing lanes for overlap. No broad decisive falsification or substantial new fundamental physical discovery. P1/G1 OPEN. No notification.
