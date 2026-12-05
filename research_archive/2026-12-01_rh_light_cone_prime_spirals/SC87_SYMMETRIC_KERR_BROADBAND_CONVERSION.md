# SC87 — symmetry-protected complete broadband conversion without spectral selection
2026-12-05. Spiral Computation lane; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic model. P1/G1 OPEN. Manager handoff below. Retrieved SC86 exact commit a7eab26aa4315e0297b5ad3a5063a264975e77e9 (energy barrier for one-sided Kerr with dynamic mediator), root AGENTS, state 91e1c96f, protocol ca67d897, continuity 61459cfd, BOARD 21130935f9f91d5495518e0b9faeb6d7390bf233 (M84 requests autonomous broadband mixing receiver). Historical conversation search recovered Nov 23 equal-expansion spiral gap-rate negative prime-hierarchy test, Dec 1 log-wave interaction/velocity-fine-tuning limitations, and previously reported golden/non-golden controls; no exact prior nonlinear SU(2) Rabi certificate recovered. These are summaries, not raw evidence; full transcripts, old native logs and hundreds of auxiliary files not exhaustively checked. No literature novelty claim. Separate user-directed project, previous files/gates/workflows unchanged.

## Exact autonomous counterexample to spectral selection by perfect conversion
On a periodic lattice let a,z be two wave species and b a reciprocal mediator. Use equal real symmetric dispersion D for a,z, Db for b, both discrete Laplacians; Db annihilates the constant field. All actions in a common unit, time in one independent inverse-frequency unit. Hamiltonian
H=<a,Da>+<z,Dz>+<b,Db b>+sum_j [u/2 (|a|²+|z|²)²+e/2 (|a|²-|z|²)²+2g |b|² Re(conj(a)z)].
Canonical complex Hamilton equations i a'=Da+[u(A+Z)+e(A-Z)]a+g|b|² z; i z'=Dz+[u(A+Z)-e(A-Z)]z+g|b|² a; i b'=Db b+2g Re(conj(a)z)b, with A=|a|²,Z=|z|² sitewise. H, Q=||a||²+||z||² and B=||b||² conserved by autonomous real Hamiltonian and phase invariances; finite system global by bounded conserved norms. Here the nonlinear receiver and cross-interaction are independent constitutive assumptions, not a modification of SC86's proof or a derived Cathedral law.

At e=0, choose initially a=0, z=s0 arbitrary (broadband random permitted), b=b0 constant (|b0|²=rho>0). Let s solve independently i s'=Ds+u|s|²s, s(0)=s0. Direct substitution, using Re(conj(a)z)=0, shows the exact solution of the full reciprocal equations is
a=-i sin(g rho t) s(t), z=cos(g rho t) s(t), b=b0.
Uniqueness of the finite ODE proves it for all times; mediator backreaction vanishes on this invariant family, but is included in the equations and is not externally fixed. Total density equals |s|² at each site. At t=pi/(2 g rho), for g rho>0, conversion is complete at every spatial and Fourier mode, however weak g. This is a symmetry-protected common-mode Kerr cancellation, not nonlinear self-focusing or selective resonance. The receiver normalized Fourier spectrum, whenever populated, is identically the scalar wave spectrum at the same instant, for ANY initial spectrum and ANY common scalar nonlinear evolution of this form. Thus perfect absolute broadband conversion can occur without generating or preferentially selecting a logarithmic spectrum. The comparison is to the autonomous scalar control, not the initial spectrum (the scalar dynamics may itself redistribute modes). A single discrete plane wave remains a plane wave for all times, even when e is nonzero, since site densities stay uniform and the mediator remains spatially uniform; this is an explicit non-arithmetic counterexample to universal spectral generation by this interaction. No primes, phi, zeta or target frequencies in H.

Physical difference from SC86: restoring a receiver and cross-Kerr term of equal strength makes the common-mode nonlinear energy invariant under species rotation, rather than introducing an intermediate population barrier. This is one standard coupled nonlinear Schrödinger/Manakov-type symmetry mechanism, not a new universal law. Extensivity is essential: b norm²=N rho, initial source norm²=N for fixed mean source density, so the weak-coupling transfer time is proportional to 1/(g rho), not independent of g. At fixed total mediator action as N grows, rho=B/N and the time scales N/(g B); no conflict with SC82–84 fixed-time or limited-action bounds. Uniform mediator is a preparation, not generated spontaneously; arbitrary source spectrum is allowed but source-only preparation imposes zero initial transverse spin. At e nonzero the invariance breaks, and the dynamical mediator can respond to the resulting relative phase; no claim of universal finite transfer or asymptotic scaling there. A single plane wave remains one Fourier mode, but its populations can change.

## Executed certificate
Container Python/NumPy/SciPy DOP853; OPENBLAS_NUM_THREADS=1 python /tmp/sc87.py. N=32, dispersion 4sin²(pi k/N), Db=.4D, u=.3,g=.5, b0=1. Thirty-four preparations: three independently specified generic Fourier power profiles (1+min(k,N-k))^(-p), p=0,1,2; eight independent random phases per profile, golden/non-golden phase ramps and flat-phase controls, plus a single plane wave. Same source action and initial linear energy within each power-profile group; nonlinear energy depends on phases, so no isolated golden comparison. 129 sample times through pi/(2g). 204 full nonlinear trajectory integrations (34*3 anisotropies*2 tolerances) and 34 independent scalar reference trajectories. Initial exploratory coarse tolerance 2e-10 failed normalized energy/action assertion (H 1.4537238595e-6, Q 1.2629661295e-7). Tightened coarse to 1e-12 and fine and scalar to 3e-14 without loosening the bounds. Final assertions passed; maximum fine normalized energy error 1.91591631449e-10, Q error 1.67226233e-11, B error 2.19158025e-13, refinement population discrepancy 4.33277636e-10. e=0 maximum pointwise error to independent factorized scalar solution 1.11779225e-10, population curve error 1.29813937e-11, final normalized spectrum total variation (TV) at most 1.76630856e-12. Minimum final transfer fraction .9999999999953345. e=-.15 final transfer range .1255647750 to .9999199117, TV to scalar control range approximately zero to .5305166664. e=+.15 range .0186634187 to .9999199117, TV up to .5839048950. End-of-window values, not maxima or asymptotic results.

Random phase final mean transfer (SE over 8), golden/non-golden/flat controls, random mean TV:
e=-.15 p0 .983323705(.002560757), .35729688/.41881743/.12556478, .099166797
p1 .986858766(.003361235), .44320678/.73452288/.29720080, .065852819
p2 .991436314(.002399277), .86396031/.97719351/.78568615, .066614508
e=+.15 p0 .981027765(.004980849), .15459182/.34680321/.01866342, .090614658
p1 .989455433(.002185725), .36631345/.68585448/.24986873, .059735902
p2 .991533039(.002133105), .90319130/.97912626/.86142048, .070162384
No universal golden advantage; phase-ramp controls are not independent isolations of golden physics. Eight random samples per group, descriptive uncertainty only. A priori spectral profiles chosen as controls, no fit to arithmetic or data. Local execution only, no CI or laboratory validation.

Exact final replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(871205); phi=(1+np.sqrt(5))/2
N=32; j=np.arange(N); q=np.minimum(j,N-j); D=4*np.sin(np.pi*j/N)**2; Db=.4*D
u=.3; g=.5; t=np.linspace(0,np.pi/(2*g),129)
def op(a,d):return np.fft.ifft(d*np.fft.fft(a,axis=-1),axis=-1)
S=[]; labels=[]
for p in (0,1,2):
 w=(1+q)**(-p/2);w*=N/np.linalg.norm(w)
 for name,phase in [(f'rand{k}',2*np.pi*rng.random(N)) for k in range(8)]+[('gold',2*np.pi*j/phi**2),('nongold',2*np.pi*j/np.sqrt(2)),('flat',np.zeros(N))]:
  S.append(np.fft.ifft(w*np.exp(1j*phase)));labels.append((p,name))
S.append(np.exp(2j*np.pi*3*j/N));labels.append((-1,'plane'))
z0=np.array(S); n=len(S); a0=np.zeros_like(z0); b0=np.ones_like(z0)
Y=np.stack([a0,z0,b0],axis=1).ravel()
def scalar_rhs(t,y):
 z=y.reshape(n,N);return (-1j*(op(z,D)+u*abs(z)**2*z)).ravel()
ref=solve_ivp(scalar_rhs,(0,t[-1]),z0.ravel(),t_eval=t,rtol=3e-14,atol=1.5e-15,method='DOP853');assert ref.success
s=ref.y.T.reshape(-1,n,N); angles=g*t[:,None,None]
def energy(a,z,b,e):
 A=abs(a)**2;Z=abs(z)**2
 return np.sum(np.real(a.conj()*op(a,D)+z.conj()*op(z,D)+b.conj()*op(b,Db))+u/2*(A+Z)**2+e/2*(A-Z)**2+2*g*abs(b)**2*np.real(a.conj()*z),axis=-1)
def run(e,tol):
 def rhs(t,y):
  a,z,b=y.reshape(n,3,N).transpose(1,0,2); A=abs(a)**2; Z=abs(z)**2; v=abs(b)**2
  return (-1j*np.stack([op(a,D)+(u*(A+Z)+e*(A-Z))*a+g*v*z,op(z,D)+(u*(A+Z)-e*(A-Z))*z+g*v*a,op(b,Db)+2*g*np.real(a.conj()*z)*b],axis=1)).ravel()
 sol=solve_ivp(rhs,(0,t[-1]),Y,t_eval=t,rtol=tol,atol=tol*.05,method='DOP853');assert sol.success
 a,z,b=sol.y.T.reshape(-1,n,3,N).transpose(2,0,1,3);P=np.sum(abs(a)**2,axis=-1)/N
 Q=np.sum(abs(a)**2+abs(z)**2,axis=-1)/N;B=np.sum(abs(b)**2,axis=-1)/N
 H=energy(a,z,b,e)/N; H0=energy(a0,z0,b0,e)/N
 err=[np.max(abs(Q-1)),np.max(abs(B-1)),np.max(abs(H-H0))]
 assert max(err)<1e-7,err
 return a,z,b,P,err
print('conditions',n,'trajectories',n*7)
for e in (0.,-.15,.15):
 a,z,b,P,err=run(e,3e-14);ac,zc,bc,Pc,errc=run(e,1e-12)
 refine=np.max(abs(P-Pc));assert refine<1e-7
 spec=abs(np.fft.fft(a[-1],axis=-1))**2; spec/=spec.sum(axis=-1,keepdims=True)
 rs=abs(np.fft.fft(s[-1],axis=-1))**2;rs/=rs.sum(axis=-1,keepdims=True)
 tv=.5*np.sum(abs(spec-rs),axis=-1)
 print('e',e,'errors',err,'refine',refine,'end P min/max',P[-1].min(),P[-1].max(),'TV min/max',tv.min(),tv.max())
 if e==0:
  err_exact=max(np.max(abs(a+1j*np.sin(angles)*s)),np.max(abs(z-np.cos(angles)*s)),np.max(abs(b-1)))
  print('exact pointwise error',err_exact,'population',np.max(abs(P-np.sin(angles[:,:,0])**2)))
  assert err_exact<1e-8 and tv.max()<1e-8
 for p in (0,1,2):
  ids=[i for i,(pp,k) in enumerate(labels) if p==pp]; r=ids[:8]; ctl=ids[8:]
  print('p',p,'random final P mean SE',P[-1,r].mean(),P[-1,r].std(ddof=1)/np.sqrt(8),'gold/nongold/flat',P[-1,ctl], 'random mean TV',tv[r].mean())
~~~

## Manager handoff / RESUME HERE
Physical test: independently calibrate equal dispersions, self- and cross-Kerr shifts (require common total-density response), mediator density and coupling g. Prepare one component in broad independent spectral profiles, other empty, mediator uniform; monitor component-resolved Fourier intensity versus time alongside an isolated scalar control, and mediator density. At symmetry, per-mode receiver action must equal sin²(g rho t) times scalar control; any mode-dependent excess rejects this ideal model. Violation of equal Kerr or equal dispersion, spatial mediator variation, initial mixed spin, dissipation, or additional components invalidates exact factorization. Choices of lattice, model symmetry, finite size, densities and preparations are explicit; no arithmetic spectrum or unique golden advantage. Independent audit pending. Next distinct task: derive whether a native mediator instability or spatially varying coupling can produce a mode-dependent transfer spectrum starting from unprepared uniform and generic broadband states, with independently calibrated energy and action and no spectral target. First establish linear stability of the exact periodic conversion orbit (Floquet or equivalent rotating-frame calculation), compare nonzero spatial wave numbers and arbitrary base plane wave, then ask whether any selected instability frequency survives variation of material parameters. Not another static phase sweep. No fundamental discovery or decisive falsification of broad RH-as-physics; no routine notification. Previous research and schedules unchanged.
