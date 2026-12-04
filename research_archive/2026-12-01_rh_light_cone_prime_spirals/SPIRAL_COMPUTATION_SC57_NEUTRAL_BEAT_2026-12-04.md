# SC57 — Neutral logarithmic beats in a causal shared gapless material; radial continuum no-line discriminator

2026-12-04. Spiral Computation lane. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact conservation and conditional radial no-line result; local finite numerical certificate only; P1/G1 OPEN. Manager handoff in this owned note, no board edits. Preflight: root AGENTS.md, continuity 61459cfd, protocol ca67d897, state d5399d3e, log 84ce8d89, old Cathedral CI summary e8d045d3 (run 47233781108 PASS, NOT certification of this work), manager BOARD f64aab6b (M54), SC56 commit 33f09261fda94e979813997c8615d3f7075e2b40 / blob be0f509e. SC56 bounded global charged phase away from zero; its next step was neutral beats. Recovered conversation includes SC50 cubic nonlinear log phase, PS34 transverse mode conversion and PS48 finite elastic doublet, not this specific two massive-field experiment; historical recovery and auxiliary archive search remain partial. Related established modified scattering: Chen and Lindblad, https://arxiv.org/abs/2301.07083 (abstract checked); Ionescu and Pausader, https://arxiv.org/abs/1911.10652. Their theorems are not imported as theorems for this specific model. No novelty claim for wave-Klein-Gordon modified scattering.

## Autonomous conservative model

Natural units c=hbar=1, fields have inverse-length units, masses inverse length, g_j dimensionless. For two complex scalar fields psi_1, psi_2 and real gapless material chi take Lagrangian density

L = 1/2[(partial chi)^2 + sum_j ((partial psi_j)^*(partial psi_j) - (m_j+g_j chi)^2 |psi_j|^2)]

with metric +---. This positive-square potential avoids an unbounded cubic potential; couplings and masses are independently selectable physical model parameters, not fitted to arithmetic. Euler-Lagrange equations:

Box psi_j + (m_j+g_j chi)^2 psi_j=0,
Box chi = -sum_j g_j (m_j+g_j chi)|psi_j|^2.

Local finite-speed causal propagation; conserved ordinary Minkowski E = integral (chi_t^2+|grad chi|^2+sum_j[|psi_j,t|^2+|grad psi_j|^2+(m_j+g_j chi)^2|psi_j|^2])/2 and Q_j=integral Im(conj(psi_j)psi_j,t), for smooth finite-energy no-boundary-flux solutions. Exact energy exchange: dE_chi/dt = -integral chi_t sum_j g_j (m_j+g_j chi)|psi_j|^2. Both charges survive coupling, while relative phase need not be constant. There is no local gauge field in this model: conj(psi_1)psi_2 is invariant under common global phase, not independent local U(1) transformations. Its phase increments are invariant under both constant global rotations, and actual detection requires coherent interference with a calibrated relative phase reference. Equal masses/couplings and matched initial fields imply psi_1=psi_2 by uniqueness; arbitrary common material dynamics then cannot produce a beat. Reversing identical-profile species exchanges the sign of the beat without changing material evolution or E.

## Conditional proper-time logarithmic beat

Inside future cone write tau=sqrt(t^2-r^2), x=atanh(r/t) (rapidity), eta=log(tau/tau0). In 3+1 dimensions Box=partial_tau^2+3/tau partial_tau - tau^-2 Delta_H3. Set a_j=tau^(3/2)|psi_j|, theta_j=arg psi_j on a nonvanishing ray, positive-frequency branch. Real part of the rescaled field equation gives the exact identity

(theta_j,tau)^2 = (m_j+g_j chi)^2 + a_j,tautau/a_j - 3/(4 tau^2) - tau^-2[(Delta_H a_j)/a_j - |grad_H theta_j|^2].

Suppose on a fixed compact rapidity aperture a_j bounded away from zero, a_j,tautau/a_j, and the last tau^-2 term are O(tau^-2(1+log tau)^2), and chi=U(x)/tau+R with R absolutely integrable in tau, chi=O(1/tau). The positive branch tends to m_j>0. Expanding the square root with a denominator bounded away from zero yields theta_j,tau=m_j+g_j chi+an integrable error. Therefore

theta_2-theta_1=(m_2-m_1)tau+(g_2-g_1)U(x)log(tau/tau0)+C(x)+o(1).

Equal vacuum masses remove the linear carrier but neither carrier has to approach zero. At fixed x the local dimensionless logarithmic frequency is (g_2-g_1)U(x); detuning reintroduces ordinary phase accumulation. These are sufficient assumptions, not a proof of modified scattering for the full nonlinear PDE. In particular a generic superposition of positive and negative massive frequencies can violate the amplitude assumptions. The squared mass stays positive but the instantaneous signed m+g chi need not stay positive at all early times; the expansion uses only late small chi. The numerical experiment below uses initially positive-frequency lattice data, not a certified pure outgoing nonlinear asymptotic state.

## Exact radial retarded leading-response discriminator

For independently prepared scattering profiles with leading |psi_j|^2=tau^-3 |A_j(x)|^2, the leading material source is -tau^-3 S(x), S=sum_j m_j g_j |A_j|^2. In the reduced linear leading-response problem, assume S is radial, continuous, compactly supported, nonnegative and nonzero; assume zero material data at eta=0 for this leading problem. This is a prescribed leading density, NOT a proof that the full PDE evolves to it. Put b=sinh(x) tau chi. Direct differentiation using Delta_H3=partial_x^2+2 coth(x)partial_x yields b_etaeta-b_xx=-F(x), F=sinh(x)S(x), b(0)=0. Oddly extend F. D'Alembert with the zero initial data gives

b(eta,x)=-1/2 int_0^eta int_(x-s)^(x+s) F_odd(y)dy ds.

For fixed x>0 and eta>=x+support radius the inner integral vanishes for all later s by oddness, so the solution is exactly stationary at that ray. Either integrate the kernel or solve b''=F with b(0)=0 and b'=0 outside source, giving

U(x) = -C(x)/sinh(x), C(x)=int_0^infty min(x,y)F(y)dy.

This is causal establishment of a proper-time inverse-distance-like material field in the reduced problem. There is no mirror or prescribed logarithmic oscillator frequency. For all x>0, C>0, C'>=0 and C>=x C'. Since sinh(x)/x<cosh(x), (C/sinh x)'<0 strictly: if C'=0 the strict inequality follows from C>0, otherwise C' sinh < x C' cosh <= C cosh. Consequently U is strictly increasing from a negative central value toward zero. For g_1 != g_2 the conditional beat frequency is strictly monotone across any nontrivial radial aperture. No finite-measure frequency plateau can occur. At equal couplings the candidate frequency vanishes identically, which is not a nonzero spectral line.

For an absolutely continuous finite ray receiver B(eta)=int w(x) exp(i[(g_2-g_1)U(x) eta+C_phase(x)]) dx, with integrable w and an aperture in (0,infinity), the strictly nonzero derivative maps its complex measure to an L1 frequency density; Riemann-Lebesgue forces B(eta)->0. For a C1 compactly supported receiver away from x=0 and smooth source one integration by parts bounds it by O(1/eta). The conclusion extends to actual asymptotic fields only if the preceding phase remainder is sufficiently controlled (e.g. uniform o(1) on the aperture); the O(1/eta) rate is for the frozen leading receiver unless a matching error bound is proved. This is a scoped analytic falsification of a *collective radial log-line selector* with sign-definite leading source, not a prohibition of single-ray beats, nonradial modes, sign-changing couplings, discrete receivers or RH. No arithmetic spectrum, no critical-line theorem.

## Executed reciprocal field test

Local Python 3 / NumPy / SciPy, OPENBLAS_NUM_THREADS=1. Spherical full PDE reduced via u_j=r psi_j, w=r chi; energy and charges divided by 4pi, vanish at endpoints. Central finite differences and velocity Verlet, h=.15/.075, dt=h/5; domain R=150, t=120; extra h=.075 R=210 t=180. Initial material zero, matched Gaussian or power-law profiles and seeded phase-scrambled control. Initial massive velocities exact positive-frequency for the free discrete Dirichlet Laplacian via DST. All data investigator-selected, not arithmetic fits. DST positive-frequency preparation is nonlocal and not exactly compact; finite boundary signals were monitored, not rigorous infinite-domain error bounds. Unnormalized power control changes total population as well as shape; not a matched-energy experiment. Half-amplitude control tests density dependence but changes energy and charge. At each of three rays fit relative phase minus the *known* bare detuning against log tau in second half of interval; independently measure mean tau*chi times coupling difference, not a fit to phase. This average is a simple approximate prediction, not the exact regression of an integrated time-dependent field. Also record ordinary phase slope. The short-time and long-time runs do not establish asymptotic convergence.

Final run 19 trajectories, all script assertions succeeded. Maximum relative E error 1.371513e-6, max relative charge error 1.332268e-15, maximum normalized material-work error 1.113684e-4, largest edge magnitude 2.288601e-10. Maximum slope refinement discrepancy 3.415520e-4 (detuning control); equal-mass controls maximum 5.852589e-5 (scramble). Baseline discrepancy from simple field prediction at most .002036; long-window golden max .001483. No frequency plateau at measured three rays. Opposite ordering reverses sign. The equal coupling matched preparation gives exactly zero beat while the material field is nonzero. At fine h the detuning control ordinary phase slopes .0200192,.0200135,.0199886, close to independently selected .02. Non-golden and power controls also produce nonzero local beats; no distinctive golden advantage. The phase-scrambled control retains a small finite-window disagreement, so no exact universal fit is claimed. Material energy final fraction golden .006665226 at t120, .006579492 at t180.

Receipt table: for each case/grid, measured dimensionless slopes at v=.25,.4,.55; predicted field slopes in same order; relative E error, relative Q error, normalized material-work error, edge amplitude, final material fraction. Values printed by executed script, rounded:

golden .15: [-.038702,-.0339233,-.0277339]; [-.0407375,-.0349654,-.0274737]; 1.371513e-6,5.551115e-16,.0001113684,1.272477e-17,.006666595
golden .075: [-.0386725,-.0338985,-.0277227]; [-.0407068,-.0349396,-.0274593]; 3.378349e-7,6.661338e-16,.0001110113,1.048578e-17,.006665226
non-golden .15: [-.0298456,-.0261761,-.0214134]; [-.0314089,-.0269765,-.0212111]; 1.254931e-6,5.551115e-16,.0001015613,1.272477e-17,.006081917
non-golden .075: [-.0298228,-.0261568,-.0214047]; [-.0313852,-.0269566,-.0212]; 3.087071e-7,1.110223e-15,.0001012356,1.048578e-17,.006080673
equal .15: [0,0,0]; [0,0,0]; 8.16852e-7,6.661338e-16,.00006501779,1.272477e-17,.003898725
equal .075: [0,0,0]; [0,0,0]; 1.992547e-7,4.440892e-16,.00006480919,1.048578e-17,.003897937
free .15: [0,0,0]; [0,0,0]; 5.342806e-8,9.992007e-16,0,1.272477e-17,0
free .075: [0,0,0]; [0,0,0]; 3.341092e-9,5.551115e-16,0,1.048578e-17,0
weak .15: [-.009208,-.0081061,-.0066566]; [-.0096761,-.0083452,-.0065906]; 3.64894e-7,6.661338e-16,.00002747688,6.362384e-18,.001649574
weak .075: [-.0092009,-.0081001,-.0066539]; [-.0096687,-.0083389,-.006587]; 8.553115e-8,1.110223e-15,.00002738868,5.242891e-18,.001649245
scramble .15: [-.0396238,-.0363061,-.0284707]; [-.0385786,-.0333028,-.026376]; 1.321886e-6,1.221245e-15,.0001093834,1.298653e-17,.006503539
scramble .075: [-.0395964,-.0362655,-.0284121]; [-.0385482,-.033277,-.0263608]; 3.251591e-7,1.110223e-15,.0001090051,1.104347e-17,.006502216
reverse .15: opposite of golden slopes and predictions; same five diagnostics
reverse .075: opposite of golden slopes and predictions; same five diagnostics
power .15: [-.0025902,-.0024291,-.0021798]; [-.00265,-.0024798,-.0022158]; 5.12154e-7,6.661338e-16,.00004816805,2.288601e-10,.0009400578
power .075: [-.0025833,-.0024227,-.0021748]; [-.002643,-.002473,-.0022097]; 9.037132e-8,1.110223e-15,.00004790846,8.17201e-11,.0009466578
detune .15: [.0018059,.001181,-.0011846]; [0,0,0]; 8.349671e-7,9.992007e-16,.00006538634,1.30584e-17,.003909141
detune .075: [.0016498,.0010969,-.0008431]; [0,0,0]; 2.037599e-7,1.332268e-15,.00006517741,1.048578e-17,.003908304
long .075: [-.0392867,-.0342113,-.0276937]; [-.0407698,-.0349828,-.0274841]; 3.378349e-7,1.332268e-15,.0001110113,9.55178e-18,.006579492

Fine-grid baseline mean tau*chi = [-.2634597,-.2261341,-.1777206], long window [-.2638679,-.2264136,-.1778805]. These are independent field observations, not phase fits. Minimum reduced-field amplitudes on the fine baseline aperture [ .0390712,.0552776,.0576829 ], long window [.0319468,.0451718,.0470862]. Not bounds on the infinite-time solution.

## Exact executed reproduction (Python)

~~~python
import numpy as np
from scipy.fft import dst,idst
from math import sqrt

# Fields u_j=r psi_j, w=r chi; units c=m1=1, energy and charges divided by 4*pi.
def run(h,case,T=120,R=150):
 name,g1,g2,m2,A,profile,phase=case
 n=round(R/h);r=h*np.arange(1,n);dt=h/5;steps=round(T/dt)
 u=np.zeros((3,n-1),complex);v=u.copy();m=np.array([1,m2]);g=np.array([g1,g2]);
 base=A*r*(np.exp(-r*r/8) if profile=='gauss' else (1+r*r/4)**-3)
 rng=np.random.default_rng(571204);p=np.zeros_like(r)
 if phase:
  p=sum(a*np.cos(k*r) for a,k in zip(rng.uniform(-.4,.4,5),np.arange(1,6)*.35))
 u[0]=base;u[1]=base*np.exp(1j*p)
 k=2/h*np.sin(np.pi*np.arange(1,n)/(2*n));v[:2]=1j*idst(dst(u[:2],type=1,axis=1)*np.sqrt(m[:,None]**2+k*k),type=1,axis=1)
 def acc(u):
  a=-2*u.copy();a[:,:-1]+=u[:,1:];a[:,1:]+=u[:,:-1];a/=h*h
  M=m[:,None]+g[:,None]*(u[2].real/r)
  a[:2]-=M*M*u[:2];a[2]-=np.sum(g[:,None]*M*abs(u[:2])**2,axis=0)/r
  return a
 def cons(u,v):
  M=m[:,None]+g[:,None]*u[2].real/r
  grad=(np.sum(abs(np.diff(u,axis=1))**2,axis=1)+abs(u[:,0])**2+abs(u[:,-1])**2)/(2*h)
  E=h/2*(np.sum(abs(v)**2)+np.sum(M*M*abs(u[:2])**2))+sum(grad)
  Q=h*np.sum(np.imag(u[:2].conj()*v[:2]),axis=1)
  Em=h/2*np.sum(abs(v[2])**2)+grad[2]
  P=-h*np.sum(np.sum(g[:,None]*M*abs(u[:2])**2,axis=0)*v[2].real/r)
  return E,Q,Em,P
 E,Q,Em,P=cons(u,v);a=acc(u);out=[];err=0;qe=0;work=0;we=0;edge=0
 every=max(1,round(.6/dt));prevP=P
 for s in range(1,steps+1):
  v+=dt*a/2;u+=dt*v;a=acc(u);v+=dt*a/2
  if s%every==0:
   t=s*dt;en,q,em,powr=cons(u,v);err=max(err,abs(en/E-1));qe=max(qe,np.max(abs(q/Q-1)))
   work+=every*dt*(prevP+powr)/2;prevP=powr;we=max(we,abs(em-Em-work)/E);edge=max(edge,np.max(abs(u[:,-5:])))
   for vel in [.25,.4,.55]:
    rp=t*vel;idx=int(rp/h)-1;f=rp/h-int(rp/h)
    if idx<0:continue
    uv=u[:,idx]*(1-f)+u[:,idx+1]*f
    out.append((t,vel,np.angle(uv[1]*uv[0].conjugate()),uv[2].real/rp,abs(uv[0]),abs(uv[1])))
 out=np.array(out);res=[]
 for vel in [.25,.4,.55]:
  o=out[out[:,1]==vel];tau=o[:,0]*sqrt(1-vel*vel);ph=np.unwrap(o[:,2])-(m2-1)*tau;sel=o[:,0]>T/2
  slope=np.polyfit(np.log(tau[sel]),ph[sel],1)[0];pred=np.mean(tau[sel]*o[sel,3])*(g2-g1)
  raw=np.polyfit(tau[sel],np.unwrap(o[:,2])[sel],1)[0]
  res.append([vel,slope,pred,np.mean(tau[sel]*o[sel,3]),np.min(o[sel,4:]),raw])
 assert err<1e-5 and qe<1e-10 and we<.002 and edge<1e-4,(name,err,qe,we,edge)
 if name in ('equal','free'):assert np.max(abs(np.array(res)[:,1]))<1e-12
 if name in ('golden','non-golden','weak','reverse','long'):
  assert np.max(abs(np.array(res)[:,1]-np.array(res)[:,2]))<.004
 print(name,h,T,'err',*[float(f'{x:.7g}') for x in [err,qe,we,edge,em/E]],'rays',np.round(res,7).tolist(),flush=True)
 return np.array(res)
if __name__=='__main__':
 phi=(1+sqrt(5))/2
 cases=[('golden',.25,.25*phi,1,.22,'gauss',0),('non-golden',.25,.375,1,.22,'gauss',0),('equal',.25,.25,1,.22,'gauss',0),('free',0,0,1,.22,'gauss',0),('weak',.25,.4,1,.11,'gauss',0),('scramble',.25,.4,1,.22,'gauss',1),('reverse',.25*phi,.25,1,.22,'gauss',0),('power',.25,.4,1,.22,'power',0),('detune',.25,.25,1.02,.22,'gauss',0)]
 for case in cases:
  a=run(.15,case);b=run(.075,case);print('refinement',case[0],np.max(abs(a[:,1]-b[:,1])),flush=True)
 run(.075,('long',.25,.25*phi,1,.22,'gauss',0),180,210)
~~~

## Manager handoff and resume

SC56 obstruction is bypassed for a *relative* phase receiver, not for a global charged clock. SC57 identifies a causal, reciprocal local logarithmic beat whose frequency can be measured independently through the material field; the same class with sign-definite radial scattering density excludes a collective nonzero-frequency plateau under stated assumptions. Equal couplings, carrier detuning, source scaling and species exchange are discriminating controls. A real experimental analogue needs two matched carrier modes with different calibrated scalar-material responses, a gapless mediator, moving or velocity-resolved receiver, and a coherent mixer. Measure local material response, receiver phase slope, energy flow and charge separately. Neither the analog nor this relativistic PDE has been validated as a description of nature at a fundamental level. No prime inputs, no numerical zeta comparison, no claim of fundamental discovery or RH proof. Independent audit requested of polar equation, retarded solution and monotonicity; audit of numerical run and continuum asymptotics still outstanding. No routine user notification.

Next: test opposite-sign mediator charges with independently conserved populations, allowing the sign-definite radial obstruction to fail. Derive whether self-consistent positive-energy dynamics can select a nonzero constant rapidity plateau without prescribing a signed source profile; compare matched total density and swapped coupling controls. Do not treat a prepared signed profile as spontaneous selection. Prior projects, schedules and protected files unchanged. No CI claim for this Markdown-embedded local code, no registration of unrelated Cathedral gates.
