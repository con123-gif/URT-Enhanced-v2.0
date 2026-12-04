# PCE67 — nonlinear wave-rotor selection beyond the signed tangent spectrum
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite-model perturbative identities); P1/G1 OPEN. Manager audit requested. Source PCE66 file CONE_ENERGY_PCE66_DENSITY_INSTABILITY_2026-12-04.md, commit 05163256 (manager BOARD M71 anchor); PCE65 4f9c6cde (local signed impulse). Read AGENTS, BOARD M71 tail, PCE65/66 full relevant derivations, CONE_ENERGY.md tail (66f5f61a), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf. State/log and board only partially inspected; full historical discussions not recovered. Separate user-directed research lane, no old queues, registry, workflows or gates changed. No CI replay claimed.

## Model and exact selection
Use PCE66 two identical weighted reciprocal networks with Laplacian L and independent phase rungs g, inertia I, in the frame rotating with the excited uniform antisymmetric wave. Set b=(u+v)/sqrt(2), c=(u-v)/sqrt(2), rotor angle q and momentum p. Native equations (hbar=1, time in inverse hopping units):
b'=i[-Lb+g(1+cos q)b]+g sin(q)c,
c'=i[-Lc+g(1-cos q)c]-g sin(q)b,
q'=p/I,
p'=g sin(q)(|c|²-|b|²)-2g cos(q)Im(conj(c)b).
Products of fields are pointwise. Hamiltonian H=b*Lb+c*Lc-g sum cos(q)(|b|²-|c|²)+2g sum sin(q)Im(conj(c)b)+sum p²/(2I); total action A=||b||²+||c||². A third conserved quantity J=sum Re(conj(c)b)-sum p follows by differentiating rail occupation difference: inter-rail flux equals torque, all intra-rail currents cancel. This is signed action/impulse balance, not literal spatial angular momentum of unspecified implementation.

Initialize b=p=0, c=C0 1, q=eps f, C0=sqrt(2 density). No phases or zeta modes built into geometry; f is either broadband zero-mean noise or a single measured passive eigenmode for controlled selection experiment. The ODE is invariant under (b,c,q,p)->(-b,c,-q,-p), exactly. For finite fixed time and smooth finite dynamics, analytic dependence on eps implies b=eps B+O(eps³), q=eps Q+O(eps³), p=eps P+O(eps³), c=C0+eps² C+O(eps⁴). Differentiate native equations:
B'=i(2g-L)B+g C0 Q; Q'=P/I; P'=g C0² Q-2g C0 Im B,
C'=-iLC+i g C0 Q²/2-g QB.
B(0)=P(0)=C(0)=0, Q(0)=f. Norm coefficient identity ||B||²+2C0 sum Re C=0 follows by differentiating or expanding A. This constrains even response but is not pointwise. For normalized real eigenvector w of L, f=w, first-order Q=alpha(t)w, B=beta(t)w. With L v_j=ell_j v_j, exact second-order daughter amplitude
<C,v_j>(t)=<w²,v_j> integral_0^t exp[-i ell_j(t-s)] [i g C0 alpha(s)²/2-g alpha(s)beta(s)] ds.
Thus a passive mode can produce even-sector spectral redistribution not present at linear order, but allowed daughter overlap is entirely geometry dependent. Translation-invariant one-dimensional cosine gives only uniform and doubled spatial wave numbers (including aliases), whereas an arbitrary graph need not obey Fourier selection. For degeneracies, basis-independent statement uses projection onto each eigenspace; individual overlap counts and PR depend on basis. No inference of temporal harmonic frequencies merely from spatial eigenvalues. No arithmetic selection, no critical-line interpretation. Fixed time error orders need not hold through nonlinear saturation.

## Executed experiment
Local container OPENBLAS_NUM_THREADS=1 python /tmp/pce67final.py. Four weighted-degree-one graph controls: degree-four ring, periodic square grid, random regular graph and inverse-square ring; n=36,64. g=.55,I=1, density=.01,.04. Shared same normalized broadband noise at a given n, seed 671204. This is a preparation density comparison, not an actual time-dependent quench. Three short timescale amplitude refinements eps=.004,.002,.001, T=8, and one long finite window eps=.01,T=35 for each case. Independent forced second-order and tangent solves. 64 broadband native runs plus 4 single-mode native runs with independent scalar Duhamel system; all final assertions passed. Relative early residuals after dividing by predicted amplitudes decreased by factors between 3.7 and 4.3 each halving for both parity sectors. Max absolute broadband energy/action/J drifts 7.17648e-13,6.74127e-13,5.05776e-14. Initial single-mode test at eps=.004 with looser tolerances failed relative 1e-4 error criterion (grid 2.43769e-4, random 8.74934e-4, power 7.64268e-4); final eps=.001, tighter tolerances, passed. Both changes made together, so no independent attribution of error to truncation vs integrator. 
Single mode n=36, density=.01, eigenvalue nearest 1.15, columns graph, ell, nonzero overlaps in chosen eigensolver basis, overlap PR, relative daughter error, forbidden overlap leakage:
ring 1.18301270 4 1.80153 2.74333e-7 1.16647e-8
grid 1.25 9 2.83186 7.10074e-6 7.92105e-9
random 1.17214843 36 6.92828 2.18708e-5 0 (no forbidden components)
power 1.12926501 2 1.74608 2.11454e-5 2.23861e-8.
In long broadband runs finite nonlinear rotor-momentum spatial-mode histogram differs from tangent prediction (16 fixed bins over ell in [0,2.0000001]); approximate earlier looser-run total variation .072–.394, below-crossing unstable-band rotor fractions .0025–.15 rather than linear fractions .000007–.0077; not a temporal spectrum or universal distribution. Final script prints exact refined results. These finite differences do not establish persistent frequency hierarchy, no comparison of zeta zero spectra, no ensembles of disorder, no actual lab tests. Initial noise, material parameters, observation windows and bins investigator-selected without fitting. Long-window mode fractions not subject to convergence test beyond repeating the sweep with tightened tolerance; no statistical inference. Different graph eigenvalues, not isospectral comparison; random realization one per n. No notification.

## Physical test
Prepare an excited uniform antisymmetric two-rail resonator network at independently measured density. Impose a small calibrated angle mode w, measure the complex rail-symmetric and rail-antisymmetric amplitudes separately, and use the passive eigenbasis to project the quadratic daughter. Halving angle amplitude should quarter daughter amplitude, with the exact overlap-dependent Duhamel prediction and signed global action/impulse identity above. Changing reciprocal network geometry with the same local action and weighted degree changes daughter selection; neither growth-band nor conserved positive action fixes it. Compare ring, grid, random and power-law couplings. This is a conditional finite-model prediction, not a discovery of a fundamental RH-specific physical law. Next: compare temporal frequency readout of daughter sectors under independently calibrated couplings, excluding frequencies attributable to measured parent harmonics or passive resonances. Test if anything material-invariant survives, with phase-coherent controls, not further generic gap sweeps.

## Executed reproduction
~~~python
import numpy as np, networkx as nx
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(671204); g=.55; I=1.

def model(n,kind):
 if kind=='ring': W=nx.to_numpy_array(nx.watts_strogatz_graph(n,4,0))/4
 elif kind=='grid':
  q=int(np.sqrt(n)); W=nx.to_numpy_array(nx.grid_2d_graph(q,q,periodic=True))/4
 elif kind=='random': W=nx.to_numpy_array(nx.random_regular_graph(4,n,seed=671204+n))/4
 else:
  j=np.arange(n); d=abs(j[:,None]-j); d=np.minimum(d,n-d); W=np.zeros((n,n)); m=d>0; W[m]=d[m].astype(float)**-2; W/=W.sum(axis=1).max()
 return np.diag(W.sum(axis=1))-W

def run(L,density,noise,eps,T):
 n=len(L); c0=np.sqrt(2*density); zero=np.zeros(n); one=np.ones(n)
 def native(t,z):
  b,c,q,p=np.split(z,4); q=q.real; p=p.real; co=np.cos(q); si=np.sin(q)
  return np.r_[1j*(-L@b+g*(1+co)*b)+g*si*c,1j*(-L@c+g*(1-co)*c)-g*si*b,p/I,g*si*(abs(c)**2-abs(b)**2)-2*g*co*np.imag(c.conj()*b)]
 def approx(t,z):
  b,q,p,c2=np.split(z,4); q=q.real; p=p.real
  return np.r_[1j*(-L@b+2*g*b)+g*c0*q,p/I,g*c0*c0*q-2*g*c0*b.imag,-1j*(L@c2)+1j*g*c0*q*q/2-g*q*b]
 ts=np.linspace(0,T,201)
 z0=np.r_[zero,c0*one,eps*noise,zero].astype(complex)
 lin0=np.r_[zero,noise,zero,zero].astype(complex)
 kwargs=dict(t_eval=ts,method='DOP853',rtol=2e-13,atol=2e-15)
 a=solve_ivp(native,[0,T],z0,**kwargs); h=solve_ivp(approx,[0,T],lin0,**kwargs); assert a.success and h.success
 b,c,q,p=np.split(a.y,4); B,Q,P,C=np.split(h.y,4); q=q.real; p=p.real
 A=np.sum(abs(b)**2+abs(c)**2,axis=0)
 E=np.sum((b.conj()*(L@b)+c.conj()*(L@c)).real-g*np.cos(q)*(abs(b)**2-abs(c)**2)+2*g*np.sin(q)*np.imag(c.conj()*b)+p*p/(2*I),axis=0)
 J=np.sum(np.real(c.conj()*b)-p,axis=0)
 drift=max(abs(E-E[0])); adrift=max(abs(A-A[0])); jdrift=max(abs(J)); assert max(drift,adrift,jdrift)<1e-7,(drift,adrift,jdrift)
 norm2=np.sum(abs(B)**2+2*c0*C.real,axis=0); assert max(abs(norm2))<1e-6*max(1,np.max(np.sum(abs(B)**2,axis=0)))
 err_odd=np.linalg.norm(np.r_[b-eps*B,q-eps*Q,p-eps*P])/np.linalg.norm(np.r_[eps*B,eps*Q,eps*P]); err_even=np.linalg.norm(c-c0-eps**2*C)/np.linalg.norm(eps**2*C)
 ell,V=eigh(L); pmodal=abs(V.T@p)**2; lmodal=abs(V.T@P)**2; bmodal=abs(V.T@b)**2; cmodal=abs(V.T@(c-c0))**2
 edges=np.linspace(0,2.0000001,17); idx=np.clip(np.searchsorted(edges,ell,side='right')-1,0,15)
 def hist(x):
  y=np.bincount(idx,weights=x,minlength=16); return y/max(y.sum(),1e-300)
 tv=.5*np.sum(abs(hist(pmodal[:,-1])-hist(lmodal[:,-1])))
 band=(ell<2*g)&(2*g* density/I>(2*g-ell)*(np.sqrt(2*g)-np.sqrt(np.maximum(0,ell)))**2)
 f=lambda x: float(np.sum(x[band,-1])/max(np.sum(x[:,-1]),1e-300))
 out=dict(odd=float(err_odd),even=float(err_even),energy=float(drift),action=float(adrift),J=float(jdrift),norm2=float(max(abs(norm2))),tv=float(tv),rotor_band=f(pmodal),linear_band=f(lmodal),wave_band=f(bmodal),kinetic=float(np.sum(p[:,-1]**2)/(2*I*A[0])),c_nonuniform=float(np.sum(cmodal[ell>1e-9,-1])/A[0]),peak=float(np.max(abs(q))))
 return out

rows=[]; maxima=dict(energy=0.,action=0.,J=0.)
for n in [36,64]:
 noise=rng.normal(size=n);noise-=noise.mean();noise/=np.sqrt(np.mean(noise**2))
 for kind in ['ring','grid','random','power']:
  L=model(n,kind); assert np.max(abs(L@np.ones(n)))<1e-12
  for density in [.01,.04]:
   runs=[run(L,density,noise,e,8) for e in [.004,.002,.001]]
   for field in ['odd','even']:
    ratios=[runs[i][field]/runs[i+1][field] for i in [0,1]]; assert all(3.7<r<4.3 for r in ratios),(n,kind,density,field,ratios)
   long=run(L,density,noise,.01,35)
   for z in runs+[long]:
    for k in maxima:maxima[k]=max(maxima[k],z[k])
   rows.append((n,kind,density,runs[0],runs[-1],long))
   print(n,kind,density,'early',runs[0]['odd'],runs[0]['even'],'fine',runs[-1]['odd'],runs[-1]['even'],'late', {k:round(long[k],6) for k in ['tv','rotor_band','linear_band','wave_band','kinetic','c_nonuniform','peak']},flush=True)
print('maxima',maxima,'native runs',4*len(rows))
for kind in ['ring','grid','random','power']:
 n=36; L=model(n,kind); ell,V=eigh(L); j=np.argmin(abs(ell-1.15)); w=V[:,j]; density=.01; c0=np.sqrt(2*density); eps=.001
 t=np.linspace(0,8,201); d=2*g-ell[j]; overlap=V.T@(w*w)
 def rhs2(t,z):
  b,q,p=z[:3]; C=z[3:]; return np.r_[1j*d*b+g*c0*q.real,p.real/I,g*c0*c0*q.real-2*g*c0*b.imag,-1j*ell*C+overlap*(1j*g*c0*q.real**2/2-g*q.real*b)]
 z0=np.r_[0,1,0,np.zeros(n)].astype(complex); a=solve_ivp(rhs2,[0,8],z0,t_eval=t,rtol=2e-13,atol=2e-15,method='DOP853'); assert a.success
 def native(t,z):
  b,c,q,p=np.split(z,4); q=q.real; p=p.real; co=np.cos(q); si=np.sin(q)
  return np.r_[1j*(-L@b+g*(1+co)*b)+g*si*c,1j*(-L@c+g*(1-co)*c)-g*si*b,p/I,g*si*(abs(c)**2-abs(b)**2)-2*g*co*np.imag(c.conj()*b)]
 b0=np.zeros(n); z0=np.r_[b0,np.full(n,c0),eps*w,b0].astype(complex); b=solve_ivp(native,[0,8],z0,t_eval=t,rtol=2e-13,atol=2e-15,method='DOP853'); assert b.success
 C=V.T@(b.y[n:2*n]-c0); pred=eps**2*a.y[3:]; err=np.linalg.norm(C-pred)/np.linalg.norm(pred); assert err<1e-4
 weights=overlap**2; participation=weights.sum()**2/(weights@weights); forbidden=abs(overlap)<1e-10; leakage=np.linalg.norm(C[forbidden])/np.linalg.norm(C); assert leakage<1e-4
 print('single',kind,'ell',ell[j],'nonzero overlaps',np.sum(~forbidden),'PR',participation,'error',err,'forbidden leakage',leakage)
~~~

RESUME HERE: PCE67 complete for finite-time parity/overlap theorem and numerical experiment. Manager independently audit signed current and parity expansion. Next isolate temporal frequencies of nonlinear daughter modes from passive eigenvalues and parent combinations, using independently variable g and I; no claim of logarithmic hierarchy based on spatial mode histogram. Prior research preserved.