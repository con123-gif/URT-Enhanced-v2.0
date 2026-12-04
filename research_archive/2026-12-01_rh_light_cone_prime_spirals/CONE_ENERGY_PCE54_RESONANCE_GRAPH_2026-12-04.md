# PCE54 — native three-wave resonance graph has logarithmic steps but disconnected arithmetic sectors

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact leading resonance graph and envelope invariants; native Galerkin numerical evidence. P1/G1 OPEN. Manager audit requested; no fundamental law or notification claimed. Continuation of PCE53 e63d75d661a40f36eb94e08c72ce289519a86eb4 (full diff read), PCE52 native string as specified there. AGENTS 8db0201d, BOARD 7472afc1 (M56 tail, cone lane retains native action leakage), state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cfd and historical CONE_ENERGY 66f5f61a sampled. Latest separate Cathedral CI summary 4942cbc8 PASS at fba0c03, not certification of this note. Earlier full historical auxiliary records not exhaustively recovered. No old project, registry, gates, schedules or protected workflows changed. Related established resonance-cluster physics: https://doi.org/10.1103/PhysRevE.80.066319 and https://doi.org/10.1103/PhysRevE.82.056322; no literature priority assertion.

## Exact graph from native dynamics (no prime or zeta inputs)

Use scalar polarization of PCE52 native string, fixed endpoints on [0,pi], nondimensional transverse speed 1, longitudinal speed c>1, <f>=(2/pi) integral f. H=< (u_t²+w_t²+u_x²+c²(w_x+u_x²/2)²)/2 >. Scalar polarization is an invariant subspace of the vector system, not a model of the full polarization exchange. Linear frequencies n and c m, with positive integer modes n,m. Cubic term is c² <w_x u_x²>/2. For distinct transverse n<k, orthogonality of cosines imposes m=k-n or m=k+n, and coefficient in H is c² m n k /2 times w_m u_n u_k. For equal n=k, m=2n only (m=0 unavailable). A resonant decay of the axial pump needs c m=n+k. A resonant difference-frequency process needs c m=k-n, which is impossible for either spatial condition when c>1. Equal-n decay also requires c=1. Thus only m=k-n and c=(n+k)/(k-n) occur, with
k/n = (c+1)/(c-1).
An irrational c has no exact cubic resonances. If this ratio is reduced p/q>1, all resonances are exactly (n,k,m)=(qj,pj,(p-q)j), j positive integer. Each transverse vertex has at most one larger and one smaller neighbor. Every connected component is a path, with log-frequency steps log(p/q) produced by independent physical dispersion and overlap rather than a prescribed graph.

For q>1, write n=h p^i q^j where i,j are maximal whole-factor exponents (p,q need not be prime), h divisible by neither p nor q. Coprimality makes the extraction commute. A step exchanges one q factor for p, preserving h and i+j. The full component is exactly {h p^a q^(i+j-a): 0<=a<=i+j}; therefore even with no upper mode cutoff, each fixed seed lies in a finite component. With an upper frequency cutoff this is an initial contiguous subpath since p/q>1. If q=1, n=h p^i with p not dividing h and the infinite component is a geometric ladder; at a finite cutoff it is truncated. These are exact statements about the cubic resonant graph, not the full nonlinear Hamiltonian, which includes nonresonant and quartic terms. A single material ratio produces one log step, not the prime-log hierarchy; c=5 produces p/q=3/2 and c=3 produces 2. The log of a frequency is taken relative to the fundamental frequency, so dimensionless. The underlying temporal frequencies remain ordinary integer harmonics.

## Two overlapping channels: collective gain and action barriers

At c=5, axial m=2,3 respectively generate transverse (4,6),(6,9). Write canonical linear amplitudes a_n=(n u_n+i v_n)/sqrt(2n), b_m=(cm w_m+i d_m)/sqrt(2cm) in their rotating frames. The exact resonant cubic normal form for the isolated scalar cluster has H_r=2 Re(g_2 conj(b_2)a_4 a_6+g_3 conj(b_3)a_6 a_9), g_m=c^(3/2) sqrt(m n k)/(4 sqrt(2)). This coefficient follows the oscillator normalization, not an adjustable coupling. The Hamiltonian equations i z'=dH_r/dconj(z) conserve three independent local action combinations:
|a4|²+|b2|², |a6|²+|b2|²+|b3|², |a9|²+|b3|².
In particular |a6|²-|a4|²-|a9|² stays constant. More generally for any finite resonant graph each vertex has invariant I_v=|a_v|²+sum_(edges incident v)|b_e|². This follows directly by cancellation of each triad's daughter/pump action derivatives; the axial index is unique to an edge. Sum of frequency-weighted invariants equals linear laboratory energy since n+k=cm. Disconnected components cannot exchange action in this model; a vertex with zero invariant has zero amplitude and zero incident pumps forever. Full native string only approximately obeys these local invariants; its total H is exact.

For fixed undepleted complex pumps set G2=g2 b2, G3=g3 b3. The doubled linear evolution generator is [[0,-i C],[i conj(C),0]], C symmetric with off-diagonal G2,G3 on the path. C C† has eigenvalues |G2|²+|G3|² twice and zero once. Thus growth rates are ±sqrt(|G2|²+|G3|²) (each twice in the doubled representation) and two zeros. A coherent center seed excites the bright channel; an orthogonal leaf combination is dark in this frozen-pump approximation. This is a real physical collective enhancement, not independent gains added linearly. Pump depletion modifies bright/dark combinations. No claim that exact graph restrictions survive finite amplitude or arbitrary dispersive constitutive changes.

## Executed certificate (local Python/NumPy/SciPy, seed 541204)

Seven exact rational graph enumerations (N=72): c=2,3,5,7,7/3,8/3,11/7; respectively edges 24,36,24,18,14,6,8. All graph/path assertions passed. 48 independently randomized complex pump strengths/phases: max normalized doubled-generator spectral error 8.051205341297992e-16.

Six full scalar finite Galerkin runs with ALL modes n=1..12,m=1..12, not projected onto resonant graph in RHS. c=5, both axial pumps initialized, center mode 6 real displacement seed. 64 midpoint quadrature nodes, exact for the trigonometric polynomial integrands here. Equal, inverse-power m^-1 and randomized relative pump amplitudes; controls not fitted. Comparison to independently integrated five-amplitude reciprocal cluster at 701 points over scaled time [0,7]. Table B, control, B3/B2, native/envelope fitted scaled amplitude growth, maximum quadratic transverse energy/H0, maximum outside-cluster quadratic energy/H0, max daughter action discrepancy normalized by total initial pump action, max approximate native invariant discrepancy, relative H drift:
~~~
.003 equal 1 .9949291 .9972989 .8497487 .00443570 .0395490 .0315685 4.34353e-8
.003 power .6666667 .9943848 .9972878 .8110057 .00360157 .0252107 .0222822 4.33968e-8
.003 random .7408025 .9946111 .9972905 .8197191 .00366179 .0276103 .0259877 4.40549e-8
.0015 equal 1 .9964455 .9972989 .8651019 .00111487 .0149706 .0162507 9.66959e-8
.0015 power .6666667 .9966118 .9972878 .8149834 .00085586 .00994343 .0110809 1.13960e-7
.0015 random 1.3371206 .9965240 .9973059 .8951383 .00143085 .0194342 .0211251 8.39546e-8
~~~
All assertions passed. Maximum envelope invariant error 1.472800108144138e-10. Outside-cluster leakage falls approximately by factor four on halving B in matched equal/power controls (not a proof of asymptotic scaling). Random ratios were independently selected, not matched across amplitude. The observed native energy transfer and simultaneous action leakage distinguish actual dynamics from an exact normal-form superselection claim. No continuum convergence, rigorous averaging time error, measured lab calibration or long-time leakage bound. Scalar sector, exact material tuning and prepared pump modes are deliberate restrictions, not spontaneous emergence. No independent power-law dispersion simulation; the numerical power control is pump amplitude profile. No arithmetic-specific fundamental law established.

Experimental prediction: excite axial harmonics 2 and 3 of a fixed-end extensible string with independently calibrated c close to 5; seed transverse harmonic 6, measure 4,6,9 actions and off-cluster spectral energy simultaneously. At weak drive the initial gain scales as quadrature sum of individually calibrated pump gains, rather than the larger one or their sum. Change material ratio to c=3 or 7 and test predicted changed graph; halve matched pump amplitudes and extend observation inversely to B, test suppression of leakage. Longitudinal/transverse damping, dispersion and finite supports require independent calibration. The frequency ratio is selected by material speeds, not an invariant golden ratio or prime spectrum.

## Executed code (OPENBLAS_NUM_THREADS=1 python pce54.py)
~~~python
import numpy as np
from fractions import Fraction as F
from scipy.integrate import solve_ivp
from scipy.linalg import eigvalsh
from math import gcd
rng=np.random.default_rng(541204)
for c in [F(2),F(3),F(5),F(7),F(7,3),F(8,3),F(11,7)]:
 N=72; ratio=(c+1)/(c-1); p,q=ratio.numerator,ratio.denominator
 actual=set()
 for n in range(1,N+1):
  for k in range(n+1,N+1):
   for m in (k-n,k+n):
    if c*m==k+n:actual.add((n,k,m))
 expected={(q*j,p*j,(p-q)*j) for j in range(1,N//p+1)}
 assert actual==expected
 adj={n:set() for n in range(1,N+1)}
 for n,k,m in actual:adj[n].add(k);adj[k].add(n)
 for n in adj:assert len(adj[n])<=2
 if q>1:
  for n in adj:
   h=n;i=j=0
   while h%p==0:h//=p;i+=1
   while h%q==0:h//=q;j+=1
   seen={n};todo=[n]
   while todo:
    for a in adj[todo.pop()]-seen:seen.add(a);todo.append(a)
   assert seen=={h*p**a*q**(i+j-a) for a in range(i+j+1) if h*p**a*q**(i+j-a)<=N}
 print('graph',c,'ratio',ratio,'edges',len(actual))
mx=0.
for _ in range(48):
 g=rng.lognormal(0,1,2)*np.exp(1j*rng.uniform(-np.pi,np.pi,2));G=np.linalg.norm(g)
 C=np.array([[0,g[0],0],[g[0],0,g[1]],[0,g[1],0]])
 M=np.block([[np.zeros((3,3)),-1j*C],[1j*C.conj(),np.zeros((3,3))]])
 err=max(abs(eigvalsh(M)-np.array([-G,-G,0,0,G,G])))/G;mx=max(mx,err);assert err<1e-12
print('gain spectral comparisons',48,'max rel error',mx)
N=M=12;x=np.pi*(np.arange(64)+.5)/64;f=2/len(x);n=np.arange(1,N+1);m=np.arange(1,M+1);D=np.cos(x[:,None]*n)*n;L=np.cos(x[:,None]*m)*m
for B in [.003,.0015]:
 for label,ratio in [('equal',1.),('power',2/3),('random',float(rng.uniform(.5,1.5))) ]:
  c=5.;Bs=np.array([B,B*ratio]);ms=np.array([2,3]);ns=np.array([4,6,9]);gs=c**1.5*np.sqrt(ms*ns[:-1]*ns[1:])/(4*np.sqrt(2)); b0=np.sqrt(c*ms/2)*Bs;G=np.linalg.norm(gs*b0)
  a0=np.zeros(3,dtype=complex);a0[1]=.003*np.linalg.norm(b0);z0=np.r_[a0,b0.astype(complex)]
  def env(t,z):
   a,d,e,b,k=z;g,h=gs
   return -1j*np.array([g*b*np.conj(d),g*b*np.conj(a)+h*k*np.conj(e),h*k*np.conj(d),g*a*d,h*d*e])/G
  tau=np.linspace(0,7,701);es=solve_ivp(env,(0,7),z0,t_eval=tau,rtol=2e-11,atol=1e-13,method='DOP853');assert es.success
  ea=abs(es.y[:3])**2;eb=abs(es.y[3:])**2
  inv=np.array([ea[0]+eb[0],ea[1]+eb[0]+eb[1],ea[2]+eb[1]])
  ierr=np.max(abs(inv-inv[:,0,None]))/sum(abs(b0)**2);assert ierr<1e-8
  q=np.zeros(N);q[5]=np.sqrt(2/6)*a0[1].real;w=np.zeros(M);w[ms-1]=Bs
  y0=np.r_[q,w,np.zeros(N+M)]
  def rhs(t,y):
   q,w,v,d=np.split(y,4);u=D@q;e=L@w+.5*u*u
   return np.r_[v,d,-f*D.T@((1+c*c*e)*u),-f*c*c*L.T@e]
  s=solve_ivp(rhs,(0,7/G),y0,t_eval=tau/G,rtol=1e-9,atol=1e-12,method='DOP853',max_step=.05);assert s.success
  q,w,v,d=np.split(s.y,4,axis=0);u=D@q;e=L@w+.5*u*u
  H=.5*(np.sum(v*v+d*d,axis=0)+f*np.sum(u*u+c*c*e*e,axis=0));drift=max(abs(H/H[0]-1));assert drift<3e-6
  A=(v*v+(n[:,None]*q)**2)/(2*n[:,None]);P=(d*d+(c*m[:,None]*w)**2)/(2*c*m[:,None]);off=np.ones(N,dtype=bool);off[ns-1]=False;offp=np.ones(M,dtype=bool);offp[ms-1]=False
  leak=np.max((n[off]@A[off]+c*m[offp]@P[offp])/H[0]); native=A[ns-1];pred=ea
  err=np.max(abs(native-pred))/sum(abs(b0)**2)
  i=(tau>=1)&(tau<=3); gain=np.polyfit(tau[i],np.log(np.sum(native[:,i],axis=0)),1)[0]/2
  egain=np.polyfit(tau[i],np.log(np.sum(pred[:,i],axis=0)),1)[0]/2
  nativeinv=np.array([native[0]+P[1],native[1]+P[1]+P[2],native[2]+P[2]])
  ninv=np.max(abs(nativeinv-nativeinv[:,0,None]))/sum(abs(b0)**2)
  print('native',B,label,'ratio',ratio,'G',G,'gain',gain,egain,'peak daughter E/H',np.max(n@A)/H[0],'leak',leak,'env err',err,'native inv err',ninv,'H drift',drift,'env inv',ierr,flush=True)
  assert abs(gain-egain)<.08 and leak<.03 and err<.2
~~~

RESUME HERE: manager independently audit cubic selection, finite path decomposition and native leakage. Next investigate whether multiple material branches or higher-order native interactions connect distinct multiplicative sectors without imposing arithmetic couplings; quantify leakage from cubic graph with conservation and independently generated dispersion, not another gain sweep. Existing work unchanged.
