# SC86 — nonlinear resonance versus energy-matched conversion
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic inequalities; P1/G1 OPEN. Manager handoff in this file. Prior source SC85 commit d6b3fd54b5fc14dc678d0dca3ccef80064e39ab8 (fetched exact commit diff): upper-band energy localization ceiling, explicitly leaves lower-band focusing and resonance open. SC84 mobile source bound, SC81 prepared catalytic resonance, SC80 mediator action obstruction are historical receipts, not replayed here. Read root AGENTS, research state 91e1c96fdf5cc470174397d83fde377bc05685fd, protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461, continuity 61459cfddab270c187cf628ed60b84749d290a0c, current BOARD a53e602e789107792aab2aa4dd970a1765009083 (M83 requests autonomous broadband mixing receiver). Recovered conversation context includes user-supplied logarithmic prime geometry, earlier SC76–85 results and their caveats. Full 23 Nov–1 Dec transcripts, native Cathedral logs and other historical auxiliary records not exhaustively recovered; no claim of novelty priority. Separate user-directed project, no changes to old gates or workflows.

## Exact physical energy barrier, including catalytic mediator dynamics
Use SC85 three complex fields on periodic lattice but lower band and tunable receiver energy offset delta. D=J(2I-S-S*), Db=Jb(2I-S-S*), J,Jb>=0. Let a receiver, z focusing source, b mediator (rescaled to unit norm; physical mediator action B). Hamiltonian
H=<a,Da>+<z,Dz>+B<b,Db b>+delta||a||²-u/2 sum |z|^4+2 k Re sum |b|² conj(a)z,
with u>0, k=g B>0. Hamilton equations i a'=Da+delta a+k|b|²z; i z'=Dz-u|z|²z+k|b|²a; i b'=Db b+(2k/B)Re(conj(a)z)b. The b equation uses symplectic weight B. H, Q=||a||²+||z||²=1, and ||b||²=1 conserved. Smooth finite dynamics global. Frequencies J,Jb,delta,u,k expressed in one independent inverse-time unit after action normalization. No primes or zeta encoded.

Let P=||a||², initial P=0. All three kinetic energies nonnegative, sum|z|^4 <= (1-P)^2, and |sum |b|² conj(a)z| <= sqrt(P(1-P)) by the norm bound on multiplication by |b|² and Cauchy-Schwarz. Therefore
H0 >= F(P) = delta P-u/2 (1-P)^2-2k sqrt(P(1-P)).
This bound is all-time and independent of source localization history and mediator phase. A forbidden open set F(P)>H0 cannot be crossed by continuous P(t); in particular if H0<delta/2-u/8-k then P(t)<1/2 for every t. More generally the accessible component containing P=0 of {P:F(P)<=H0} gives an upper ceiling. This is necessary, not sufficient, for conversion. Unlike SC85, this applies at the lower edge even when source localization is strong. Mechanism: a nonlinear energy barrier at intermediate populations, not insufficient kinetic focusing or mediator depletion.

Exact isolated-site control J=Jb=0, a0=0,z0=b0=unit site. Support remains one site, mediator phase may rotate but modulus stays one. H0=-u/2; if P reaches 1 energy conservation requires delta=-u/2, NOT delta=-u (the initial source chemical frequency). At interior P the phase relation is
2k sqrt(P(1-P)) cos(theta) = -P(delta+u-u P/2).
At endpoint energy match delta=-u/2, cos(theta)=-(u/(4k))sqrt(P(1-P)). From Hamilton equations the initial branch is increasing (P=k²t²+O(t^3)), and P'^2=4k²P(1-P)[1-(u/(4k))²P(1-P)]. For k<u/8 the first turning point is P_-=(1-sqrt(1-(8k/u)^2))/2, an exact all-time maximum. At equality the double root is approached asymptotically, P(t)=(1-sech(2kt))/2, so supremum 1/2 but never full conversion. Above threshold k>u/8 there is no interior turning point, reaching P=1 in finite time (integrable endpoint inverse-square-root singularities). This is a particular nonlinear Josephson-type barrier, not an unprecedented universal critical constant. At chemical-frequency match delta=-u, the necessary phase relation gives u² P³ <= 16 k²(1-P), so in the weak-coupling limit the turning fraction scales (4k/u)^(2/3); initial frequency match also cannot deliver finite yield. Distinguish instantaneous frequency resonance, endpoint energy match, and continuous energy accessibility; none implies the others. At finite J,Jb, initial unit-site energy is 2J+2Jb B-u/2. For delta=-u/2 the sufficient blocking criterion becomes k+2J+2Jb B<u/8. A propagating source can evade this sufficient bound, but absence of the bound is not proof of efficient conversion. No arithmetic-specific relation.

## Executed controlled experiment
Container Python/NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1 python /tmp/sc86.py. N=24, B=.2,u=8, J,Jb in (0,0),(.05,.05),(.2,.05), k=.25,.75,1,1.25,2, delta=-8,-4,0. 241 samples over t in [0,3], two tolerances 2e-12 and 3e-14. 930 integrations (465 condition/preparation combinations twice); 76 combinations satisfy strict half-population barrier, largest observed peak among them .24512227708140436. Maximum fine errors Q=3.54792862e-11, mediator norm=7.16160464e-12, H=2.51140442e-10; max two-tolerance P discrepancy 3.08870063e-9. All final programmed assertions succeeded. Earlier exploratory runs failed the predeclared 2e-6 conservation or 2e-5 refinement assertion: at t=12, coarse 2e-8 error H=1.31531259e-5; at t=6 near the exact separatrix coarse/fine discrepancy 4.75811839e-5; at t=3, coarse 2e-10 error H=2.69942587e-6. Shortened observation window and tightened integration tolerances rather than loosening acceptance. Thus no trustworthy long-duration numerical trajectory claim near separatrix; analytic result holds all time.

Matched isolated-site k, exact supremum, sampled maximum:
.25 .0158770817241 .0158768680922
.75 .169281086117 .169275178752
1 .5 .497521263054
1.25 1 .999977936680
2 1 .999947423907
Finite sample peaks not exact extrema. Critical sampled peak agrees with exact sech expression at t=3.

Propagating lattice controls: normalized power-law spatial envelopes p=1,2, four iid uniform site-phase realizations per group, golden and non-golden linear phase increments, flat phase. All use same localized initial mediator. For J=.05,Jb=.05,delta=-4,k=.75: site peak .1689230 (blocked); p=1 random mean peak .2768613 (SE .0065593), golden/non-golden .2574985/.2580341; p=2 random mean peak .8088916, golden/non-golden .8042529/.8054825. Thus less initially concentrated source can transfer substantially more than a site at the same nominal detuning/coupling; energy accessibility changes with source state. At J=.2,k=1,delta=-4 the site peak is .9813214 versus p=1 mean .2744169 and p=2 mean .8232474. At J=.05,k=2 the site peak .9995573 versus p=1 mean .3975470 and p=2 mean .8449342. No monotonic universal localization advantage, no universal golden advantage. Only four random samples per group; descriptive SE not a significance claim. Initial energies not matched across phase controls (kinetic energy depends on phase), so this does not isolate intrinsic golden effect. All envelopes and mediator initially prepared; no autonomous generation of solitons or logarithmic spectrum established.

Exact final executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(861205)
phi=(1+np.sqrt(5))/2
N=24; x=np.arange(N); d=np.minimum(x,N-x); B=.2; u=8.; times=np.linspace(0,3,241)
# Exact isolated-site controls and propagating lattice with independently evolving mediator.
# Receiver detuning is prescribed, not fitted to arithmetic.
errs=np.zeros(4); rows=[]; count=0; blocked=0; max_blocked=0.; exact=[]
for J,Jb in [(0.,0.),(.05,.05),(.2,.05)]:
 D=4*J*np.sin(np.pi*x/N)**2; Db=4*Jb*np.sin(np.pi*x/N)**2
 def op(z,D): return np.fft.ifft(D*np.fft.fft(z,axis=-1),axis=-1)
 zlist=[np.eye(1,N,0,dtype=complex)[0]]; names=['site']
 if J:
  for p in (1.,2.):
   env=(1+d)**(-p); env=env/np.linalg.norm(env)
   phases=[2*np.pi*rng.random(N) for _ in range(4)]+[2*np.pi*x/phi**2,2*np.pi*x/np.sqrt(2),np.zeros(N)]
   for j,theta in enumerate(phases):
    zlist.append(env*np.exp(1j*theta));names.append(f'p{p:g}_'+('random' if j<4 else ['gold','nongold','flat'][j-4]))
 z0=np.array(zlist); n=len(z0); a0=np.zeros_like(z0); b0=np.broadcast_to(np.eye(1,N,0,dtype=complex),(n,N)).copy()
 y0=np.stack([a0,z0,b0],axis=1).ravel()
 for k in (.25,.75,1.,1.25,2.):
  for delta in (-8.,-4.,0.):
   def energy(a,z,b):
    return (np.sum(np.real(a.conj()*op(a,D)+z.conj()*op(z,D)),axis=1)+B*np.sum(np.real(b.conj()*op(b,Db)),axis=1)+delta*np.sum(abs(a)**2,axis=1)-u/2*np.sum(abs(z)**4,axis=1)+2*k*np.sum(abs(b)**2*np.real(a.conj()*z),axis=1))
   E0=energy(a0,z0,b0)
   barrier=delta/2-u/8-k; mask=E0<barrier-1e-9
   def rhs(t,y):
    a,z,b=y.reshape(n,3,N).transpose(1,0,2); v=abs(b)**2
    return (-1j*np.stack([op(a,D)+delta*a+k*v*z,op(z,D)-u*abs(z)**2*z+k*v*a,op(b,Db)+2*k/B*np.real(a.conj()*z)*b],axis=1)).ravel()
   def run(tol):
    sol=solve_ivp(rhs,(0,times[-1]),y0,t_eval=times,method='DOP853',rtol=tol,atol=.05*tol);assert sol.success
    P=[]; err=np.zeros(3)
    for y in sol.y.T:
     a,z,b=y.reshape(n,3,N).transpose(1,0,2);p=np.sum(abs(a)**2,axis=1);P.append(p)
     err=np.maximum(err,[np.max(abs(p+np.sum(abs(z)**2,axis=1)-1)),np.max(abs(np.sum(abs(b)**2,axis=1)-1)),np.max(abs(energy(a,z,b)-E0))])
    P=np.array(P); lower=delta*P-u/2*(1-P)**2-2*k*np.sqrt(np.maximum(0,P*(1-P)))
    assert np.max(lower-E0)<2e-6 and max(err)<2e-6, (J,k,delta,tol,np.max(lower-E0),err)
    assert not np.any(P[:,mask]>=.5)
    return P,err
   pc,ec=run(2e-12);p,e=run(3e-14);ref=np.max(abs(p-pc));assert ref<2e-5, (J,k,delta,ref)
   errs=np.maximum(errs,[*e,ref]);count+=2*n;blocked+=int(mask.sum());
   if mask.any():max_blocked=max(max_blocked,p[:,mask].max())
   if J==0 and delta==-4:
    target=(1-np.sqrt(1-(8*k/u)**2))/2 if k<u/8 else (.5 if k==u/8 else 1.)
    exact.append((k,target,p[:,0].max()));assert p[:,0].max()<=target+2e-7
   if J and delta==-4:
    rows.append((J,k,mask.sum(),p[:,0].max(),p[:,1:5].max(axis=0).mean(),p[:,1:5].max(axis=0).std(ddof=1)/2,p[:,5].max(),p[:,6].max(),p[:,8:12].max(axis=0).mean(),p[:,12].max(),p[:,13].max()))
print('count',count,'blocked unique preparations',blocked,'largest blocked P',max_blocked,'errors Q B H refine',errs)
print('matched isolated k, exact supremum, measured peak:',exact)
print('J k blocked site p1random mean SE golden nongolden p2randommean golden nongolden')
for row in rows:print(row)
~~~

## Manager handoff / RESUME HERE
Physical discriminator: independently calibrate Kerr shift u, coupling k from low-power measurements, detuning delta and dispersion. Compare instantaneous resonance delta=-u, energy match delta=-u/2, and intermediate barrier by population measurement. Exact isolated limit predicts weak k suppression with different exponents, and threshold k/u=1/8 at energy match; not universal, depends on one-sided cubic interaction. In propagating arrays independently measure conserved energy and action; any crossing of forbidden interval falsifies this ideal model or its calibration. Model choices: one-sided onsite Kerr, prescribed detunings and couplings, 24-site ring, initially localized mediator and power-law source envelopes, finite measurement window, no arithmetic fits. No independent audit or laboratory validation. Established nonlinear self-trapping physics; no arithmetic-specific new fundamental law or decisive falsification of broad RH-as-physics. Next distinct task: investigate whether independent dynamic receiver dispersion or nonlinear receiver energy can remove the intermediate-population barrier with no prescribed spectral target, compare symmetric nonlinear receiver vs linear and enforce total energy/action. Need autonomous broadband preparation rather than another prepared-site sweep. No CI execution claimed; previous research and schedules unchanged. No routine notification.
