# PA50 — coordinate-invariant transport versus material readout; unequal-speed null-stress audit
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated continuum identities and local numerical controls. No new fundamental law or general RH falsification.

Preflight: root AGENTS 8db0201d; dedicated AGENTS absent (404); state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd, current BOARD M50 blob 8d1e90c6, prior PA49 6bdc1ec9, LOG_TIME 0e476ebd (L18 homogeneous cusp, L19 spatial instability); unrelated native CI summary 0bd27b08 reports PASS 20:31:32 UTC run 47192363544. Read current M50 section, M35 gravity record, searched board for speed mismatch and previous wave-map work. PCE15 already studied unequal-speed cross-polarization transmission; the present discriminator is a local momentum/energy stress identity for M50, not a repeat of PCE15 retarded transmission. No exhaustive historical conversation or auxiliary-file recovery; remaining M36–39 backlog not certified here. No priority claim. No changes to prior records, protected gates, workflows, registry or schedules. Separate project per user instruction.

## M50 audit and flat-control counterexample
Accept M50 equations, sign of characteristic derivative and positive Hamiltonian for smooth periodic solutions. With U=(chi,theta), target g=dchi²+F(chi)dtheta², Levi-Civita compatibility and torsion freedom give D_t U_x=D_x U_t and D_t U_t-D_x U_x=-grad V. Thus (partial_t∓partial_x)||U_t±U_x||²/2=-dV(U_t±U_x). For V=m²chi²/2 the sign and factor are correct. At initial chi=chi_t=0, counterpropagating theta=f(x-t)+h(x+t) gives chi_tt=-2F'(0) f'h'; single chiral wave gives no source, assuming V'(0)=0. L18 uses this same action in homogeneous dynamics and L19 its transverse Jacobi instability, whereas M50 uses inhomogeneous null propagation. No novel action. M50's charge and transport are correct on a fixed common-speed continuum; no metric dynamics of spacetime inferred.

For F=(1+g chi)^2, g>0, m=0, set r=1/g+chi, a=g theta, X=r cos a, Y=r sin a on positive chart. Identity dX²+dY²=dchi²+F dtheta² exactly. The two Cartesian fields obey independent free wave equations, each with separately conserved energy integral of (Z_t²+Z_x²)/2. Hence the positive radial energy reported in the matched flat control is NOT a coordinate-invariant measurement of interaction between normal modes, even though it is a real radial displacement relative to a specified origin. A physically fixed radial readout can be operationally meaningful if its origin and Killing field are independently calibrated. It cannot alone establish intrinsic curvature or scattering between independent linear fields. The flat solution is explicitly Z(t)=cos(t|D|)Z(0)+sin(t|D|)/|D| Z_t(0), with zero-mode multiplier t, each component on the periodic ring. This provides an exact independent reference, not an inference from finite numerics. Gaussian curvature K=-r''/r is 0 for linear r(chi) and -g² for exponential sqrt(F). Coordinate dependence of the component energy does not invalidate total stress or an independently calibrated radial readout. Recommend retaining matched flat controls and independently identifying actual material coordinates/curvature; not treating chi excitation as intrinsically nonlinear scattering. Manager's next proposed probe holonomy belongs to manager, not duplicated.

## Independently measurable velocity mismatch: exact stress transport failure
M50 assumes identical propagation speeds and matched gradient/kinetic factors. Use independently calibrated speeds c_theta and c_chi, with time measured in ell/c_theta and length in ell; let c=c_chi/c_theta>0. In the same positive dimensionless units (overall energy scale fixed), choose action
 L= (chi_t²-c² chi_x² + F(chi)(theta_t²-theta_x²) - m²chi²)/2.
Dimensionless m is physical gap times ell/c_theta. This is an explicit local two-speed material model, not a Lorentz-invariant spacetime theory. No arithmetic inputs. With v=chi_t, w=theta_t, q=chi_x, p=theta_x, variation yields chi_tt-c²chi_xx=F'/2(w²-p²)-m²chi and theta_tt-theta_xx=-(F'/F)(vw-qp). Define physical energy density E=(v²+c²q²+F(w²+p²)+m²chi²)/2, signed momentum density S=vq+Fwp (negative physical momentum in this convention), delta=c²-1. Direct differentiation yields
 E_t=partial_x(S+delta vq),  S_t=partial_x(E-m²chi²).
Noether phase charge integral Fw also conserved. Thus on a periodic ring all three integrated quantities are conserved, even when speeds differ and mass is nonzero. In physical units the flux is minus the appropriate c_theta times energy scale times the expression on RHS; calibrate both speeds independently. The reference characteristic receiver signals R_±=E±S (not necessarily positive if c<1, not Lorentz-null stress when speeds differ) satisfy exactly
 (partial_t∓partial_x)R_±=partial_x[delta vq ∓ m²chi²].
For matched speeds and no gap these reduce to M50; for nonzero gap M50 e_± excludes V whereas these R_± include it, explaining the different local source. In particular the spatial means of R_± are conserved even when their waveforms distort; no identification with the separate reference e_± or with an energy loss. Conservation of global phase charge, energy and momentum does NOT protect these reference-speed causal waveforms.

For same counterpropagating preparation as M50, write A(x)=chi_tt(x,0)=-2F'(0)f'h'. Smooth Taylor expansion gives chi=A t²/2+O(t³), v=A t+O(t²), q=A_x t²/2+O(t³). Then by characteristic integration,
 R_±(x,t)-R_±(x±t,0)=delta t^4 partial_x(A A_x)/8+O(t^5).
At delta=0 the leading gap term instead is ∓m² t^5 partial_x(A²)/20+O(t^6). For nonzero delta the order-five terms also include mismatch, so do not separate them from gap without additional controls. Nonconstant A² implies partial_x(A A_x) not identically zero on periodic domain (if second derivative zero then constant); hence any nonzero speed mismatch generically destroys exact characteristic waveform protection at fourth order, even in a flat target with identical initial F and F'. For equal speed, positive gap generically produces fifth-order physical receiver distortion; M50's potential-subtracted e_± has a distinct fourth-order source. This is a concrete two-speed material discriminator, not a broad exclusion of interacting geometries or a universal critical exponent. Physical measurement: independently calibrate kinetic/gradient coefficients and gap, prepare the same left/right waves and measure E and signed momentum (rather than only total energy), compare early signed distortion and predicted spatial derivative with independently measured acceleration. Equal speed and gapless control should show no distortion; flat and curved targets at matched F'(0) have the same leading signal, so it is not curvature evidence. Finite dispersion, damping, sampling, actual tensor inertia and uncertain calibration can modify the predictions. No log time or prime frequencies encoded or produced.

## Executed receipt
Local Python NumPy/SciPy, 25 final integrations: 12 baseline combinations of exponential and power target, c=.8,1,1.25, m=0,.7; twelve seeded randomized profile/coupling/speed controls, one 192-point refinement compared to 96-point baseline. DOP853 physical-time 0..1.5. All final assertions passed. Max normalized energy/momentum or absolute mean charge discrepancy 6.42366263e-16; maximum waveform distortion 0.152117488 across controls. Matched-speed gapless flat baseline radial fraction .0279209797 while max free-Cartesian solution error 1.49359691e-15 and normalized separate Cartesian energy drift 6.42366263e-16. All flat matched controls max coordinate error 1.27814426e-14; largest separate Cartesian energy drift 6.42366263e-16. These are finite numerical differences, not rigorous PDE error bounds. Across mismatch controls max relative L2 discrepancy of leading fourth-order coefficient at t=.00625 was .0126239903, at .0125 .0251218135 and at .025 .0498027828. First attempt measured at .025,.05,.1 and failed the .02 tolerance at earliest time (0.0357893584). Reduced observation times, kept assertion threshold; this is an asymptotic local coefficient, not a finite-time exact law. Gapped matched-speed baseline showed nonzero physical receiver residual (~.016); did not independently test its fifth-order coefficient numerically. The analytic fifth-order identity follows separately above. No independent CI or laboratory verification. All controls were investigator-selected before arithmetic comparison. Local model has ordinary characteristic speeds and no autonomous arithmetic selection.

Exact executed script:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(50120350)
def run(g,kind,c,m,phase,rand=False,N=96):
 x=np.arange(N)*2*np.pi/N;k=np.fft.fftfreq(N,1/N)
 def dx(z):return np.fft.ifft(1j*k*np.fft.fft(z)).real
 def shift(z,t):return np.fft.ifft(np.exp(1j*k*t)*np.fft.fft(z)).real
 def metric(z):
  if kind=='exp':F=np.exp(2*g*z);return F,2*g*F
  r=1+g*z;assert r.min()>0
  return r*r,2*g*r
 f=.22*np.cos(2*x+phase);h=.19*np.cos(3*x-.3)
 if rand:f+=.025*np.sin(4*x+phase);h+=.02*np.cos(5*x-phase)
 z=np.zeros(N);p=f+h;w=-dx(f)+dx(h);y0=np.r_[z,p,z,w];delta=c*c-1
 def rhs(t,y):
  q,p,v,w=np.split(y,4);qx,px=dx(q),dx(p);F,F1=metric(q)
  return np.r_[v,w,c*c*dx(qx)+F1/2*(w*w-px*px)-m*m*q,dx(px)-F1/F*(v*w-qx*px)]
 def obs(y):
  q,p,v,w=np.split(y,4);qx,px=dx(q),dx(p);F,_=metric(q)
  E=(v*v+c*c*qx*qx+F*(w*w+px*px)+m*m*q*q)/2;S=v*qx+F*w*px
  return E,S,F*w,(v*v+qx*qx)/2
 E0,S0,Q0,_=obs(y0);esc=E0.mean();A=rhs(0,y0)[2*N:3*N];B=dx(A*dx(A))*delta/8
 ts=np.unique(np.r_[np.linspace(0,1.5,151),.00625,.0125,.025]);sol=solve_ivp(rhs,(0,ts[-1]),y0,t_eval=ts,rtol=2e-12,atol=2e-14,method='DOP853',max_step=.01);assert sol.success
 drift=0.;rpeak=0.;transport=0.;coeff=[];coorderr=0.;cartdrift=0.
 Z0=np.array([np.cos(g*p)/g,np.sin(g*p)/g]);V0=np.array([-np.sin(g*p)*w,np.cos(g*p)*w]);Zhat=np.fft.fft(Z0,axis=-1);Vhat=np.fft.fft(V0,axis=-1)
 ec0=np.mean((V0**2+np.array([dx(z) for z in Z0])**2)/2,axis=-1)
 for t,y in zip(ts,sol.y.T):
  E,S,Q,R=obs(y);drift=max(drift,abs(E.mean()-esc)/esc,abs(S.mean()-S0.mean())/esc,abs(Q.mean()-Q0.mean()));rpeak=max(rpeak,R.mean()/esc)
  rp=E+S-shift(E0+S0,t);rm=E-S-shift(E0-S0,-t);transport=max(transport,np.max(abs(rp))/esc,np.max(abs(rm))/esc)
  if t in [.00625,.0125,.025] and delta!=0:
   coeff.append(np.linalg.norm((rp+rm)/2/t**4-B)/np.linalg.norm(B))
  if kind=='power' and c==1 and m==0:
   q,p,v,w=np.split(y,4);r=1/g+q;Z=np.array([r*np.cos(g*p),r*np.sin(g*p)]);V=np.array([v*np.cos(g*p)-g*r*np.sin(g*p)*w,v*np.sin(g*p)+g*r*np.cos(g*p)*w])
   pred=np.fft.ifft(Zhat*np.cos(k*t)+Vhat*(t*np.sinc(k*t/np.pi)),axis=-1).real
   coorderr=max(coorderr,np.max(abs(Z-pred)))
   ec=np.mean((V**2+np.array([dx(z) for z in Z])**2)/2,axis=-1);cartdrift=max(cartdrift,np.max(abs(ec-ec0))/esc)
 assert drift<1e-8,drift
 if c==1 and m==0:assert transport<1e-8,transport
 if kind=='power' and c==1 and m==0:assert coorderr<1e-8 and cartdrift<1e-8 and rpeak>1e-4,(coorderr,cartdrift,rpeak)
 if delta!=0:assert coeff[0]<.02 and coeff[0]<coeff[-1],coeff
 return np.array([drift,rpeak,transport,coorderr,cartdrift,*(coeff or [0]*3)])
rows=[]
for kind in ['power','exp']:
 for c in [.8,1,1.25]:
  for m in [0,.7]:rows.append(run(.6,kind,c,m,.4));print(kind,c,m,rows[-1])
for _ in range(6):
 g=rng.uniform(.25,.8);ph=rng.uniform(0,6.28)
 for c in [1,rng.uniform(1.1,1.4)]:rows.append(run(g,'power',c,0,ph,True))
a=run(.6,'exp',1.25,.7,.4,N=192);b=rows[11];assert np.max(abs(a-b))<1e-5,(a,b)
rows.append(a);rows=np.array(rows);print('FINAL',len(rows),'max',rows.max(axis=0),'min radial',rows[:,1].min(),'flat controls',rows[[2,12,14,16,18,20,22],1].min(),rows[[2,12,14,16,18,20,22],1].max())
~~~

## Backlog M35 analytical review
Independently recomputed autonomous TOV equations from m'=4pi r²rho, p'=-(rho+p)N'/N and p=w rho. A=(u/2+w v)/(1-u), v'=v(2-(1+w)A/w), u'=2v-u in log r; fixed point U=4w/(1+6w+w²), V=U/2. A_u=(1/2+w v)/(1-u)^2 and A_v=w/(1-u), giving M35 Jacobian exactly; trace and determinant as reported, discriminant (w²-42w-7)/(1+w)^2. Hence local stable focus in spatial log radius for 0<w<=1, not time stability. Fixed-point lapse exponent 2w/(1+w), ratio q^((1-w)/(1+w)) for radial null delay with the logarithmic w=1 equality case. Hydrostatic first integral rho N^((1+w)/w)=constant precludes a nonzero global linear EOS with regular finite boundary lapse and vacuum density, or a nonzero asymptotically flat solution with decaying density. Accept scoped result, not global attraction, time dynamics or absence of all self-gravitating radiation systems. No numerical replay or independent literature priority audit. Backlog M36–39 remains open for this lane.

Manager handoff: M50 accepted within equal-speed smooth continuum assumptions. Flat matched model has an exact free-field representation despite radial excitation, so local coordinate component alone is not evidence of intrinsic mode interaction. Independently measured speed mismatch gives fourth-order physical E±S distortion while mass gap alone gives fifth-order distortion in this particular initial preparation, global conservation unaffected. These are ordinary model constraints, not evidence of a fundamental RH law. Next target: independent audit of M36–39 and of manager's curvature-specific probe once available; distinguish physically calibrated Killing-field/receiver readout from coordinate decomposition. No further generic speed or constitutive sweeps. P1/G1 OPEN. No user notification warranted.