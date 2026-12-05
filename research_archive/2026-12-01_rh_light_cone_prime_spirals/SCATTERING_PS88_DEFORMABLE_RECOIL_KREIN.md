# PS88 — deformation-assisted recoil and opposite-sign energy modes
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped two-mode Hamiltonian calculation. Local certificate executed. P1/G1 OPEN. Manager audit requested; no user notification threshold met.

Preflight: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 81690ddb (18:17:32 UTC run 47550536419 at 44ce3fe, prior PASS not this result), SCATTERING.md 9a87e999, board latest M96 handoff, PS87 commit 4a14868d719127a4a362dec756202f116506c6a7. Project AGENTS absent. PS87 used a rigid prescribed contact; PS86 completed the adiabatic torque handoff. Recovered conversation summaries: PS87 17:26 Dec 5, PS86 16:30, PS85 15:32; PA43 Dec 3 13:51 already identified Hamiltonian-Hopf physics in a distinct mediator model (24 nonlinear simulations reported), P-G59/G60 deformation-induced radiation and P-G84 sideband instability, P-Z92 threshold instability. PSI46–48 moving mirror recoil and SC59 log return spacing are related, not the same model. Other lanes reuse PS numbers, so full filenames identify this lane. No claim of novelty for opposite-energy-mode instability: standard Krein collision mechanism, e.g. https://scholarpedia.org/article/Stability_of_Hamiltonian_equilibria . Historical full transcripts, exact other-lane certificates and exhaustive novelty search remain incomplete. No old project, gate, board, registry or protected workflow edit; separate user-directed project.

## Model and independently measurable threshold
Use PS87 ring units R/c for time, A0 c/R for energy, A0 for action, A0 R/c for rotor inertia. Shape displacement q measured in an independently chosen deformation length, its conjugate p in action per that length, shape inertia M in the corresponding kinetic-energy units. Let a,b be complex number-conserving amplitudes of the uniform and first angular mode, N=|a|²+|b|²=1, x=|b|², rotor angle theta and canonical momentum P. Uncoupled frequency difference D>0; subtract common frequency omega0 N. Contact first harmonic arises from the actual evolving q, with zero contact at q=0. Lab-frame interaction 2g q Re(conj(b_lab) a exp(-i theta)); in the rotor frame b=b_lab exp(i theta), and H=P²/(2I)+D x+p²/(2M)+W(q)+2g q Re(conj(a)b). W=K q²/2+B q^4/4+C q^6/6, K>0 and B,C>=0. This is an effective two-mode truncation, not a closed invariant subspace of an arbitrary physical ring PDE. The spatial harmonic and shape potential are assumptions, not derived from fundamental geometry. No prescribed temporal drive or arithmetic data.

Equations in rotating frame:
i adot=g q b; i bdot=(D-P/I)b+g q a;
qdot=p/M; pdot=-W'(q)-2g Re(conj(a)b);
Pdot=-2g q Im(conj(b)a); theta_dot=P/I.
Thus xdot=2g q Im(conj(b)a), J=P+x and N are conserved; H conserved as well (direct substitution or canonical lab Hamiltonian). P evolved independently in the experiment, not solved from J. Initial a=1,b=0,q=p=0,P=P0 is an exact invariant orbit even when linearly unstable. No spontaneous creation from mathematically exact zero perturbation. Let d=D-P0/I. At fixed J=P0 and N=1 subtract equilibrium energy:
E=d x+x²/(2I)+p²/(2M)+W(q)+2g q Re(conj(a)b).
This is exact, and recoil enters at order x². If d>2g²/K, completing the square using W>=K q²/2 and |Re(conj(a)b)|²<=x(1-x) gives E>=(d-2g²/K)x+x²/(2I)+p²/(2M). Hence x<=E/(d-2g²/K) uniformly, a finite-energy suppression law, not a scattering gap. For the linearization remove unphysical common phase and fixed J direction. With b=u+iv, equations are u'=d v, v'=-d u-gq, q'=p/M, p'=-Kq-2g u. The characteristic polynomial is
(lambda²+d²)(lambda²+Omega²)-2d g²/M=0, Omega²=K/M.
The roots lambda² are [-(d²+Omega²) +/- sqrt((d²-Omega²)²+8d g²/M)]/2.
For d<0, product of lambda² roots positive and sum negative, so a strict negative discriminant gives the complex quartet (exponentially growing oscillation); a strictly positive discriminant gives distinct nonzero imaginary pairs. Boundary degeneracies not classified here. Exact instability window for d<0: |d²-Omega²|<sqrt(8|d|/M)|g|. The co-rotating wave has negative *relative* energy, while actual lab energy is positive at equilibrium. At d=-Omega, weak g growth rate ~ |g|/sqrt(2 M Omega); at d=+Omega and sufficiently small g there is no growing quartet. For d>0, strict 2g²>dK gives a positive lambda² root instead (static instability), and strict reverse inequality gives spectral stability. d=0 is degenerate. No RH, no zeta kernel and no hyperbolic resonance decay implication. This extends PS87 to a previously absent contact; the deformable oscillator opens a recoil channel in a supercritical rotor, not just a change of rigid amplitude.

Physical discriminator: calibrate D,I,M,K,g independently in a ring with a mechanically compliant first-harmonic scattering perturbation; launch the free rotor at P0/I=D+Omega and at D-Omega, give the same tiny shape displacement, measure wave action x, rotor momentum P and deformation q. The predicted early growth window and rate depend on signed Doppler detuning and measured deformation frequency, not on the arithmetic distribution. If the same measured K is retained while nonlinear compliance changes, early growth remains the same, but finite-amplitude exchange changes. Test below and above window, plus exact zero seed in simulation. No tuned prime or zeta frequencies. The model's stiffness K=.25 was selected for a convenient frequency scale, not derived from hyperbolic curvature or a universal threshold.

## Executed numerical certificate
Local Python NumPy/SciPy DOP853. Final suite: 24 main trajectories (four d values, two g values, three material profiles), one zero-seed control, six short-window paired refinement integrations =31 successful final integrations. Seeded q=1e-6, p=0, a=1,b=0; M=I=1, K=.25, D=sqrt(1.25)-.5, T=400, sample .05, rtol=1e-10. Random positive anharmonic coefficients seed 881205, B=.8554032379721617, C=.6147907221818878; power control B=1,C=0; harmonic B=C=0. All final assertions passed. Maximum main H,J,N absolute residuals 1.42296841e-10, 2.08761453e-10, 2.22559082e-10. Maximum relative early modal growth error 7.96339946e-6 (projected onto unstable eigendirection before first exit from radius .002). Stable cases sampled x<2.5e-13, zero seed exactly zero. Predicted rates d=-.5 g=.04/.08: .0398734123/.0790192855; d=-.65 g=.08: .0255675823; d=-.35 g=.08: .0235932563. Both latter detunings stable at .04. At d=-.5,g=.08 peak sampled x .400786379 harmonic, .0910763364 power, .0923423004 random; identical linear instability, very different finite-window exchange. At g=.04 same detuning .160608655,.0435088422,.0463268999. These peaks are not saturation limits or asymptotic claims.

Retained failures: initial growth fit included later re-entry into the small-radius region after nonlinear evolution, failed at power d=-.5,g=.08; corrected to first exit only (before interpreting linear growth). Initial full T=400 harmonic refinement failed 1e-5 max-summary tolerance, discrepancy .0001470078208. Short-window T=200 refinements then passed with max summary differences 7.23566239e-7 harmonic, 8.32819679e-8 power, 8.52145114e-8 random. The full-window peaks therefore remain coarse sampled diagnostics, not convergence-certified. Model, detunings, mechanical profiles, seed and cutoffs investigator selected; no lab, continuum, open scattering or CI validation, no independent audit. A standard negative-energy-mode instability is not a new arithmetic law. Do not repeat generic rotor sweeps. Manager audit: verify signs, characteristic polynomial and finite-energy bound; compare PA43, P-G59 and P-Z92. Next: independently calibrated continuum with a localized deformable contact and propagating outgoing sidebands, check if a genuine radiation threshold changes the onset; retire finite rotor-only models as arithmetic selectors unless discriminating evidence appears. No schedule change.

## Executed reproduction (final)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(881205)
beta,gamma=rng.uniform(.2,1.,2)
I=M=1.;K=.25;gap=np.sqrt(1.25)-.5

def mat(d,g):
 return np.array([[0,d,0,0],[-d,0,-g,0],[0,0,0,1/M],[-2*g,0,-K,0]])
def exact(d,g):
 disc=(d*d-K/M)**2+8*d*g*g/M
 roots=(-(d*d+K/M)+np.array([1,-1])*np.sqrt(complex(disc)))/2
 return np.sort_complex(np.r_[np.sqrt(roots),-np.sqrt(roots)])
def run(d,g,kind,seed=1e-6,tol=1e-10,T=400.):
 B,C=(0,0) if kind=='harmonic' else ((1.,0.) if kind=='power' else (beta,gamma))
 P0=I*(gap-d)
 def rhs(t,y):
  a,b,q,p,P=y;q,p,P=q.real,p.real,P.real
  return [-1j*g*q*b,-1j*((gap-P/I)*b+g*q*a),p/M,-K*q-B*q**3-C*q**5-2*g*np.real(np.conj(a)*b),-2*g*q*np.imag(np.conj(b)*a)]
 ts=np.linspace(0,T,round(T/.05)+1)
 sol=solve_ivp(rhs,(0,T),[1+0j,0j,seed+0j,0j,P0+0j],t_eval=ts,method='DOP853',rtol=tol,atol=tol/100);assert sol.success
 a,b,q,p,P=sol.y;q,p,P=q.real,p.real,P.real;x=abs(b)**2
 H=P**2/(2*I)+gap*x+p*p/(2*M)+K*q*q/2+B*q**4/4+C*q**6/6+2*g*q*np.real(a.conj()*b)
 err=max(abs(H-H[0]));mom=max(abs(P+x-P0));norm=max(abs(abs(a)**2+x-1));assert max(err,mom,norm)<1e-7
 ev,U=np.linalg.eig(mat(d,g));j=np.argmax(ev.real);rate=ev[j].real;assert np.max(np.abs(np.sort_complex(ev)-exact(d,g)))<1e-7 or np.max([min(abs(z-exact(d,g))) for z in ev])<1e-7
 obs=np.nan
 if rate>1e-7 and seed!=0:
  z=np.linalg.solve(U,np.array([b.real,b.imag,q,p]))[j];size=np.linalg.norm(np.array([b.real,b.imag,q,p]),axis=0)
  first=np.flatnonzero(size>=.002);stop=first[0] if len(first) else len(ts);mask=(ts>5)&(np.arange(len(ts))<stop)&(abs(z)>1e-12)
  obs=np.polyfit(ts[mask],np.log(abs(z[mask])),1)[0];assert abs(obs/rate-1)<.005
 else:
  assert max(x)<1e-8
 return np.array([rate,obs,max(x),max(abs(q)),err,mom,norm])
rows=[]
for d in [-.65,-.5,-.35,.5]:
 for g in [.04,.08]:
  for kind in ['harmonic','power','random']:
   r=run(d,g,kind);rows.append(r);print(d,g,kind,r,flush=True)
z=run(-.5,.08,'random',seed=0);print("zero seed",z);assert z[2]==z[3]==0
for kind in ['harmonic','power','random']:
 a=run(-.5,.08,kind,T=200.);b=run(-.5,.08,kind,tol=1e-12,T=200.);print('ref',kind,max(abs(a[:4]-b[:4])),flush=True);assert max(abs(a[:4]-b[:4]))<1e-5
print('parameters',beta,gamma,'max errors',np.max(rows,axis=0)[4:],'growth error',max(abs(r[1]/r[0]-1) for r in rows if r[0]>1e-7))
~~~
