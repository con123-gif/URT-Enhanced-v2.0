# PCE21 — finite-density signed transfer events (2026-12-02)

Manager handoff P-M22, BOARD.md blob 264d7018d1243817d94580dad749533fd06893cc; AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972 read. Own CONE_ENERGY.md and PCE20 commit 9d90b42db8a2eb0665486ec667209ce38560136a retrieved; manager independently accepted its scoped all-time bound, not numeric replay. PCE3 fixed-density flux ordering was a different initial ensemble and observable. Full old transcripts and unrelated Cathedral records not recovered this run, not used. No protected paths, other specialists, old physical gates or schedules changed.

## Exact signed local energy/current identity

Same dimensionless Hamiltonian as PCE20: H=-2 sum_edges w Re(a_u* exp(i theta) a_v)+sum_chords P²/(2I), N=sum |a|², i a_dot=partial H/partial a*, theta_dot=P/I, P_dot=-2w Im(a_u*exp(i theta)a_v). Tree phases fixed zero, chord phases dynamic. Time unit hbar/J0, energy unit J0, dimensionless wave action; I in corresponding reduced inertia units. Every chord is oriented u->v for notation (positive current here means INTO u). Its exact contribution to d|a_u|²/dt is j=-2w Im(a_u*exp(i theta)a_v)=P_dot, and to d|a_v|²/dt is -j. Thus P(t)-P(0)=integral j dt, and dK_e/dt=P j/I, where K_e=P²/(2I). Each isolated positive-to-negative crossing of Pj defines a local kinetic-energy maximum, not a zero of a zeta mode. For zero initial momentum, K_e(t)=(integral_0^t j)^2/(2I); early K_e=t² j(0)²/(2I)+O(t³). In particular equal signed integrated current implies equal rotor energy, independent of geometric distance. If B_c has +1 at u,-1 at v and B_t the corresponding tree incidence, then d(|a|²-B_c P)/dt=B_t j_t exactly. Summing this corrected density over a subtree yields only its tree boundary current, including when rewired chords cross that boundary. This is a signed transport identity (corrected density is not necessarily positive), NOT a new universal gauge theory. It requires the specified canonical reciprocal rotor coupling and is not claimed for externally driven axes or arbitrary rotors. PCE20's exact K<=H+Lambda N remains valid. No arithmetic inputs.

## Equal excess-density preparation and observable

For zero-phase real adjacency A with unit Perron vector r and Lambda top eigenvalue, sample a real Gaussian vector, project off r and normalize to q. Let G=Lambda-q^T A q. Set a(0)=sqrt(n)(sqrt(1-m²)r+i m q), m²=epsilon/G; theta=P=0. Cross energy vanishes since A is real symmetric; N=n and (H+Lambda N)/n=epsilon exactly. All tested G>epsilon. No spectral fitting. Four geometries: binary tree with sibling chords, path with edge-disjoint triangular chords (same n, tree count, chord count, strengths), tree with randomly permuted right endpoints of sibling chords (same strengths and chord degree counts, different distances), and original binary tree with J,g attenuated by depth^-1/2 (ordinary power-law control, NOT matched total coupling). J=1/sqrt(2),g=.5,I=1 except attenuated strengths; n=31,127, epsilon=.25,.75; seeds 0,1,2. No prime or golden inputs. Measure per-site rotor K, local transfer peaks defined by Pj positive-to-nonpositive crossings, linear interpolation on sample grid, no peak-amplitude threshold; exclude first 10 time units. Analyze within-rotor inter-peak intervals (at least three intervals), each normalized by its own mean. Descriptive KS CDF distance D against unit exponential renewal reference, no p-values (dependent data and normalization); median within-rotor interval CV and lag-one Pearson correlation. These are finite-window descriptors, not proof of a point process law. No inference of a logarithmic hierarchy from raw counts.

## Executed receipt

Local Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, exit 0. 48 forward trajectories over 40 units, 8 additional trajectories for four resolution pairs at n=31, epsilon=.5 (dt .04/.02, rtol 2e-9/2e-11). Each main group three seeds. Columns: depth, geometry, epsilon, mean K/n over full window, mean sampled max K/n, mean peak count per rotor in [10,40], median local CV averaged over seeds, mean descriptive D, mean median lag-one correlation, mean number of normalized gaps:
```
4 flat   .25 .0247262 .0593676 14.8667 .3832765 .3655738  .0345423 208
4 flat   .75 .1112663 .2148912 13.5333 .3768868 .3632203  .1800855 188
4 path   .25 .0233555 .0504898 16.6222 .3645735 .3950103  .1428886 234.333
4 path   .75 .1028195 .2155369 14.4000 .3810495 .3671513  .0911140 201
4 rewire .25 .0202396 .0470034 16.5556 .3559143 .3640805  .0435756 233.333
4 rewire .75 .1043002 .2107274 14.0000 .4090579 .3565170 -.0280257 195
4 power  .25 .0306255 .0619786  8.7778 .3007055 .3885205 -.1654495 115.333
4 power  .75 .0817703 .1562279  8.2000 .3422785 .3819503 -.1857548 107.333
6 flat   .25 .0224116 .0426238 15.9365 .3596312 .3692051  .1081022 941
6 flat   .75 .1139796 .1786469 13.7037 .3984105 .3357375  .0415685 800.333
6 path   .25 .0229028 .0425473 17.9841 .3502661 .3842337  .2111469 1070
6 path   .75 .1058001 .1606503 14.5820 .4012451 .3512936  .1018013 855.667
6 rewire .25 .0185805 .0336513 16.9048 .3857149 .3631874  .1132895 1002
6 rewire .75 .0968244 .1528961 14.0635 .4056062 .3407422  .0513956 823
6 power  .25 .0211883 .0354745  6.6720 .3187059 .3757583 -.2638161 336.333
6 power  .75 .0634429 .1005245  6.7090 .3227970 .3739007 -.3361568 350.667
```
Maximum sampled action/shifted-energy density error 8.23e-9 across main runs; all K<=epsilon*n within asserted tolerance. Max central finite-difference momentum/current discrepancy relative to maximum current 0.00574 (sampling truncation, not conservation drift). Refinement pairs preserve all peak counts; largest change of median CV <0.000063, D <0.000068, median lag-one correlation <0.000194, sampled max K/n <0.000113. Refined momentum derivative discrepancies <0.000601, about fourfold decrease. For n=127 epsilon=.75, SD across three seeds of mean K/n: flat .0084083, path .0127493, rewire .0115428, power .0020599. No CI or laboratory execution.

Finite positive excess removes PCE20's shrinking energy envelope but yields comparable peak statistics on the flat tree, path and rewired control. The ordinary power-law weights reduce the raw event rate and alter lag correlation. Local normalized intervals are less dispersed than exponential reference in all tested groups, not an arithmetic discriminator. Three seeds, two sizes, finite windows and no amplitude threshold cannot establish a stationary distribution, tail exponent, true scaling, or rule out other preparations. No zeta spectral match was attempted. This is a scoped null result, not a fundamental discovery.

## Reproduce (executed code)

~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.stats import kstest

def run(d,kind,seed,eps=.5,I=1.,dt=.04,rtol=2e-9,stop=40.):
 n=2**(d+1)-1;c=np.arange(1,n);p=(c-1)//2;u=c[::2];v=c[1::2];e=len(u);w=np.full(n-1,1/np.sqrt(2));g=np.full(e,.5)
 if kind=='path':p=np.arange(n-1);u=np.arange(0,n-2,2);v=u+2
 if kind=='rewire':v=np.random.default_rng(1000+seed).permutation(v)
 if kind=='power':
  lev=np.floor(np.log2(c+1));w*=lev**(-.5);g*=lev[::2]**(-.5)
 A=np.zeros((n,n));np.add.at(A,(p,c),w);np.add.at(A,(c,p),w);np.add.at(A,(u,v),g);np.add.at(A,(v,u),g)
 l,U=eigh(A);L=l[-1];r=U[:,-1];r*=np.sign(r.sum());rng=np.random.default_rng(seed)
 q=rng.normal(size=n);q-=r*np.dot(r,q);q/=np.linalg.norm(q);gap=L-q@A@q;assert gap>eps
 m=np.sqrt(eps/gap);a0=np.sqrt(n)*(np.sqrt(1-m*m)*r+1j*m*q)
 x0=np.r_[a0,np.zeros(2*e)]
 def rhs(t,x):
  a=x[:n];th=x[n:n+e].real;P=x[n+e:].real;b=g*np.exp(1j*th);z=np.zeros(n,complex)
  np.add.at(z,p,w*a[c]);np.add.at(z,c,w*a[p]);np.add.at(z,u,b*a[v]);np.add.at(z,v,b.conj()*a[u]);return np.r_[1j*z,P/I,-2*np.imag(a[u].conj()*b*a[v])]
 times=np.linspace(0,stop,round(stop/dt)+1);sol=solve_ivp(rhs,(0,stop),x0,t_eval=times,method='DOP853',rtol=rtol,atol=rtol*.01);assert sol.success
 a=sol.y[:n];th=sol.y[n:n+e].real;P=sol.y[n+e:].real;K=P**2/(2*I);N=np.sum(abs(a)**2,axis=0);V=-2*np.sum(w[:,None]*np.real(a[p].conj()*a[c]),axis=0)-2*np.sum(g[:,None]*np.real(a[u].conj()*np.exp(1j*th)*a[v]),axis=0);E=V+L*N+K.sum(axis=0)
 err=max(np.max(abs(N/n-1)),np.max(abs(E/n-eps)));assert err<2e-6 and K.sum(axis=0).max()<=n*(eps+2e-6)
 tau=-2*g[:,None]*np.imag(a[u].conj()*np.exp(1j*th)*a[v]);power=P*tau/I
 gaps=[];counts=[];cvs=[];serial=[]
 for j in range(e):
  ids=np.flatnonzero((power[j,:-1]>0)&(power[j,1:]<=0));f=power[j,ids]/(power[j,ids]-power[j,ids+1]);tt=times[ids]+f*(times[1]-times[0]);tt=tt[tt>=10];s=np.diff(tt);counts.append(len(tt));
  if len(s)>=3:
   gaps.extend(s/s.mean());cvs.append(s.std()/s.mean());
   if np.std(s[:-1])>0 and np.std(s[1:])>0:serial.append(np.corrcoef(s[:-1],s[1:])[0,1])
 gaps=np.array(gaps);D=kstest(gaps,'expon').statistic if gaps.size else np.nan
 current_err=np.max(abs((P[:,2:]-P[:,:-2])/(2*dt)-tau[:,1:-1]))/(np.max(abs(tau))+1e-20)
 return np.array([K.sum(axis=0).mean()/n,K.sum(axis=0).max()/n,np.mean(counts),np.median(cvs),D,np.median(serial),len(gaps),err,current_err]),gaps

if __name__=='__main__':
 for d in [4,6]:
  for kind in ['flat','path','rewire','power']:
   for eps in [.25,.75]:
    rows=[run(d,kind,s,eps)[0] for s in range(3)];a=np.array(rows);print(d,kind,eps,'mean',np.round(a.mean(axis=0),7),'sd',np.round(a[:,:6].std(axis=0),7),'maxerr',a[:,7:].max(axis=0),flush=True)
 for kind in ['flat','path','rewire','power']:
  a,_=run(4,kind,0);b,_=run(4,kind,0,dt=.02,rtol=2e-11);print('refine',kind,np.round(a[:7],6),np.round(b[:7],6),a[7:],b[7:],flush=True)
~~~

## Manager handoff / physical prediction

Independently calibrate hopping rates and inertia, prepare same excess density using known normal wave and random orthogonal component, switch off drive, measure complex amplitudes on both ends of each chord and rotor angular velocity. Predict exact signed current-to-angular-momentum integration and squared current integral kinetic energy, including corrected-density subtree flux. Compare event statistics at matched energy density, path/rewired topology and attenuated couplings; sample both the short-time coefficient and resolved peak events. Dissipation, actuator losses, detection thresholds, finite bandwidth and finite preparation fidelity limit test. No empirical hardware validation. The direct identity is exact for the model; numerical findings are local and finite, independent audit pending. No routine user notification.

RESUME: retire generic event statistics as an arithmetic selector absent a new mechanism. Next distinct question: does the exact corrected-density flux support transport of an independently localized conserved charge across a moving cut, with the current-integral law giving a discriminating signed observable? Do not simply repeat event sweeps or claim arithmetic specificity. Follow manager assignment if superseded. Preserve all prior evidence.
