# P-Z101 — dark cancellation makes finite-charge gap locking possible but destroys global minimization above the edge

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped variational result and local certificate; P1/G1 OPEN. Manager audit requested; no notification milestone.

Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, ZERO_EXCLUSION Z1, BOARD M103 tail, and P-Z100 exact commit 128a083f3b539d39b84a956cf714821d9ceda1b2 read. M103 assigns independent protected degeneracy/continuum exchange; no parity or resource sphere duplication. Unrelated Cathedral CI PASS 01:03:55Z run 47588908928, all physical gates open. Full historical conversations and all auxiliary specialist files not exhaustively recovered. Existing research and schedules unchanged.

## Exact two-resonator continuation of P-Z100

Complex q_i,p_i (two real polarizations), field u,v on the whole line, positive m,beta,w_i,g_i,alpha_i with w_i<m. Shared point port S=g_1 q_1+g_2 q_2. Hamiltonian H=sum_i [(|p_i|²+w_i²|q_i|²)/2+alpha_i|q_i|⁴/4] + integral (|v|²+|u_x|²+m²|u|²)/2 dx + beta|u(0)-S|²/2. J=Im(sum conj(q_i)p_i+integral conj(u)v dx). Reciprocal equations q_i'=p_i, p_i'=-(w_i²+alpha_i|q_i|²)q_i+beta g_i(u(0)-S), u'=v, v'=u_xx-m²u-beta(u(0)-S)delta. Integration by parts and global rotation invariance conserve H,J (for sufficiently regular solutions or conserving energy-space evolution). Same normalized rate/action units and logarithmic rail as P-Z100. No arithmetic inputs.

For 0<Omega<m write k=sqrt(m²-Omega²), f=2k beta/(beta+2k). Complete kinetic squares in H-Omega J; eliminate field by u=beta S exp(-k|x|)/(beta+2k), residual field quadratic positive. The reduced potential is sum_i [(w_i²-Omega²)r_i/2+alpha_i r_i²/4]+ f|S|²/2, r_i=|q_i|². At nonzero r_i the minimum has opposing phases; reduced last term f(g_1 sqrt(r_1)-g_2 sqrt(r_2))²/2. This is convex in r since the negative geometric mean is convex, and the individual positive quartics make the whole reduced objective strictly convex on r_i>=0. Thus any positive stationary solution is unique in r and globally minimizes H-Omega J (up to phase). It also minimizes H at its actual J=Omega(sum r_i + beta²|S|²/[(beta+2k)² k]); this follows by subtracting Omega J at fixed J. No general long-time convergence asserted.

Let A_i*=sqrt((m²-w_i²)/alpha_i), D=g_1 A_1*-g_2 A_2*, Jc=m sum (A_i*)². Near k=0 the positive stationary amplitudes solve (w_i²-m²+k²+alpha_i A_i²)A_i+f G_i(G dot A)=0, G=(g_1,-g_2). At k=0 the amplitude Jacobian is diagonal 2alpha_i(A_i*)²>0. Implicit function theorem yields a smooth branch A(k) with A(0)=A*. If D!=0 then k J -> m D² and (m-Omega)J² -> m D⁴/2. The branch realizes arbitrarily large finite J (continuity, J diverges), not exact gap locking. If D=0 then differentiating at k=0 gives A'(0)=0, hence S=O(k²), field contribution to J is O(k³), J->Jc. The dark edge state is attainable at finite charge only under exact amplitude balance for these two positive resonators at the shared port. For N>2 phase polygon conditions would differ and are not proved here.

Identical devices (w_1=w_2=w, alpha_1=alpha_2=alpha, g_1=g_2) have exact autonomous q_1=A exp(i Omega t), q_2=-q_1, u=v=0, Omega²=w²+alpha A², J=2Omega A² for all A>0, including Omega>m. For w<Omega<m this is a global fixed-J minimizer by the completed squares and quartic minima; at Omega=m it is also a minimizer by the argument below. It is a compact nonradiating state embedded in the propagating continuum above m. The port is co-located, so this is exact cancellation of forces, not propagation interference at separated ports.

At Omega=m, H-mJ >= -B, B=sum (m²-w_i²)²/(4alpha_i), by the same kinetic square identity with residual integral |u_x|²/2, contact square and radial squares. Equality in finite energy requires u=0 (constant L² field must vanish), v=0, p_i=i m q_i, r_i=(A_i*)² and S=0. Thus equality requires D=0 and J=Jc. For balanced devices and J>Jc, inf H=mJ-B, not attained: take the exact edge dark state and add a broad smooth field packet far from the port with v=i m u and integral |u|²=(J-Jc)/m, increasing the packet width to infinity so its gradient energy tends to zero. The charge and energy decompose exactly at preparation; this is a variational sequence, not a radiative trajectory. The above-gap identical dark branch is therefore not a global fixed-charge minimizer, despite being an exact nonradiating solution. This is a concrete distinction between energetic selection and dynamical protection. Lack of global minimization does not imply linear instability or eventual radiation. A dark solution cannot be inferred or excluded by a scalar port transfer measurement alone. This is a model-specific warning for the original H(s) tail/physical scattering identification, not an alternative proof or an identity between H(s) and this Hamiltonian.

Falsifiable prediction: calibrate bare frequencies, quartic stiffness, contact couplings and gap independently; prepare near constrained minima at fixed measured charge. With mismatch D != 0 measure the frequency deficit times J² and compare to m D⁴/2; with exact amplitude balance measure finite Jc and the port cancellation. Identical devices admit dark coherent preparations above the threshold; compare with phase mismatch and detuned controls, measure exterior energy and port signal. No fitted constants, laboratory measurement, or claim of arithmetic modes. Balanced-detuned control deliberately chooses alpha_i to equalize edge amplitudes; this is a test of the cancellation condition, not a natural parameter-free prediction.

## Executed local certificate

Container NumPy/SciPy: m=beta=1, alpha=.3 unless compensated, g=.35, seed 101. 20 near-edge nonlinear stationary roots for flat, generic square-root power, random and compensated-detuned controls; all residual assertions passed. At k=1e-6, power D=.1730755963, kJ=.02995807119; random D=-.1956618318, kJ=.03828621397; both agree with D² within .00012 relative. Flat and balanced-detuned J converge to 4.266666666667; compensated S at k=.01,.001,.0001 was 3.09052e-5,3.10465e-7,3.10613e-9, consistent with quadratic scaling. These are finite numerical checks of exact local asymptotics.

16 primary nonlinear finite-rail integrations, six refinement integrations plus six repeated primary runs for refinement comparison and one disconnected run (29 total). Exterior energy at |x|>=10 measured at T=80 with half-bond allocation, not a direct flux integral. At Omega=1.15, exact identical dark phase zero exterior fraction 3.51e-34 (roundoff), phase .1 yields .001288295; power detuned gives .1445633 and .14654198; random .26148696 and .26063914. At Omega=.9 exact flat dark yields 4.91e-34; .1 yields .00151423. Disconnected control zero. Max primary relative energy drift 1.58999206e-5, charge drift 5.8842e-15. Independent time-only then spatial refinement changed the above-gap phase-perturbed final exterior fraction by by less than 4.6e-5 in time-only refinement and less than .0011 in joint refinement. All programmed assertions passed. Different material profiles and phase perturbations have different initial total energies (normalized fractions, NOT matched-energy controls); phase perturbation changes contact energy at second order. Detuned zero-field preparations are not stationary; their radiation can be ordinary mismatch relaxation. Initial rate/phase prepared, no autonomous convergence established. No independent domain-length refinement, long-time stability, laboratory validation or independent CI. Finite field energy is not an RH spectral observable. No fundamental discovery or decisive broad falsification.

## Replay (local executed code)

~~~python
import numpy as np
from scipy.optimize import root
m=1.; beta=1.; alpha=np.array([.3,.3]); g=np.array([.35,.35]);rng=np.random.default_rng(101)
profiles={'flat':np.array([.6,.6]),'power':.6*np.sqrt(np.arange(1,3)),'random':rng.uniform(.45,.9,2),'balanced-detuned':np.array([.6,.8])}
def aa(name,w):return alpha if name!='balanced-detuned' else alpha*(m*m-w*w)/(m*m-w[0]*w[0])
def branch(w,a,k):
 O=np.sqrt(m*m-k*k);f=2*k*beta/(beta+2*k); r0=(m*m-w*w)/a; G=g*np.array([1,-1])
 def eq(A):return (w*w-O*O+a*A*A)*A+f*G*(G@A)
 sol=root(eq,np.sqrt(r0),tol=1e-11);A=sol.x; assert np.linalg.norm(eq(A))<1e-10 and min(A)>0
 S=G@A; C=beta*S/(beta+2*k);J=O*(A@A+C*C/k)
 V=np.sum(.5*(w*w-O*O)*A*A+a*A**4/4)+f*S*S/2
 return O,A,S,J,O*J+V
for name,w in profiles.items():
 a=aa(name,w);r0=(m*m-w*w)/a;D=g@ (np.sqrt(r0)*[1,-1]);jc=m*sum(r0);print(name,'w',w,'alpha',a,'D',D,'Jc',jc)
 for k in [1e-2,1e-3,1e-4,1e-5,1e-6]:
  O,A,S,J,E=branch(w,a,k); print('branch',k,S,J,k*J,E-m*J)
  if k==1e-6:
   if abs(D)>1e-6:assert abs(k*J/(m*D*D)-1)<.003
   else:assert abs(J/jc-1)<1e-9
def run(name,w,a,O,phase,dx,dt,T=80,disconnect=False,L=110):
 n=round(L/dx);u=np.zeros(2*n+1,complex);v=u.copy();A=np.sqrt((O*O-w[0]**2)/a[0]);q=A*np.array([1,-np.exp(1j*phase)]);p=1j*O*q;G=g*(not disconnect)
 def force():
  b=beta*(u[n]-G@q);F=-m*m*u;F[1:-1]+=(u[2:]-2*u[1:-1]+u[:-2])/dx**2;F[n]-=b/dx;F[[0,-1]]=0
  return F,-(w*w+a*abs(q)**2)*q+G*b
 def obs():
  Eo=np.sum((abs(p)**2+w*w*abs(q)**2)/2+a*abs(q)**4/4); nodes=dx*(abs(v)**2+m*m*abs(u)**2)/2; bonds=abs(np.diff(u))**2/(2*dx);E=Eo+nodes.sum()+bonds.sum()+beta*abs(u[n]-G@q)**2/2
  J=(np.conj(q)@p).imag+dx*np.vdot(u,v).imag
  j=round(10/dx);out=nodes[:n-j+1].sum()+nodes[n+j:].sum()+bonds[:n-j].sum()+bonds[n+j:].sum()+.5*(bonds[n-j]+bonds[n+j-1]);return E,J,out
 E0,J0,_=obs();F,h=force();eh=ej=peak=dark=0.; out=0.
 for i in range(round(T/dt)):
  v+=dt*F/2;p+=dt*h/2;u+=dt*v;q+=dt*p;F,h=force();v+=dt*F/2;p+=dt*h/2
  if i%20==0 or i==round(T/dt)-1:
   E,J,out=obs();eh=max(eh,abs(E/E0-1));ej=max(ej,abs(J/J0-1));peak=max(peak,out/E0);dark=max(dark,abs(G@q))
 assert eh<.001 and ej<1e-10
 if (name=='flat' and phase==0) or disconnect:assert peak<1e-24
 return np.array([out/E0,peak,eh,ej,dark])
rows=[]
for name,w in profiles.items():
 a=aa(name,w)
 for O in [.9,1.15]:
  for ph in [0.,.1]:
   r=run(name,w,a,O,ph,.25,.025);rows.append(r);print('dyn',name,O,ph,r)
for name in ['flat','power','random']:
 w=profiles[name];a=aa(name,w)
 for dx,dt in [(.25,.0125),(.125,.0125)]:
  r=run(name,w,a,1.15,.1,dx,dt);print('ref',name,dx,dt,r)
  b=run(name,w,a,1.15,.1,.25,.025);assert abs(r[0]-b[0])<.015
r=run('power',profiles['power'],alpha,1.15,.1,.25,.025,disconnect=True);print('disconnect',r)
print('max primary E,J',np.max(rows,axis=0)[2:4])
~~~

RESUME: P1/G1 OPEN. P-Z100 single bright branch cannot reach the gap at finite charge; P-Z101 balanced pair can, but embedded dark branch above edge is not globally minimizing. Next: linearize the autonomous above-gap dark rotating orbit in bright sector (including conjugate sidebands), determine whether it is spectrally stable despite lack of global minimization, with independently calibrated dispersion and exact energy/charge perturbations. Avoid repeating parity-only experiments. Manager audit requested. No user notification.
