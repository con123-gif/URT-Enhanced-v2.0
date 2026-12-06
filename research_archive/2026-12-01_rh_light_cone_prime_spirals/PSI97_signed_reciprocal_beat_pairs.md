# PSI97 — signed reciprocal beat pairs: identical modal populations, sixth-order target energy
2026-12-06. THEOREM for fixed finite reciprocal coupled-mode system / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. P1/G1 open. Continuation of PSI96 commit 84feef528da8b8218c09edef1d232d8e436aaae0 (exact patch read). Read AGENTS, opening excerpts of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, SPIRAL_INTERACTIONS, board through M109. Unrelated Cathedral CI 47619755946 PASS at c631d80 (07:12:20 UTC), not a test of this work. Conversation retrieval yielded C15/C16 high-frequency suppression, C56 polarization balance, PCE46 signed layer cancellation, and prior material-dependent reciprocal results; original historical scripts not retrieved. M109 geometric four-wave phase matching differs from the present two-pair beat cancellation. No novelty claim. Separate project; no edits to old research, gates, board, workflows or schedule.

## Derivation
New explicitly chosen periodic model (not the exact PSI96 rooted finite-lead operator). N equally spaced sites, periodic gradient Gf_j=f_(j+1)-f_j, real displacement f, momentum p, complex wave amplitudes a. Dimensionless reference lattice spacing, hopping-frequency unit, action unit and mechanical mass one. H=-2J Re sum conj(a_j)a_(j+1)+g sum (Gf)_j |a_j|²+ (||p||²+c²||Gf||²)/2. Equations i adot=-J(a_(j-1)+a_(j+1))+g(Gf)a; fdot=p; pdot=-c² G^T G f-g G^T |a|². Exact H and wave action conservation; total p conserved, mean f stays zero for chosen zero initial f,p. H bounded below on fixed wave action by completing the strain square. No prescribed zeta or prime frequencies. J and c are independently measurable frequency scales (physical acoustic speed requires multiplying by spacing). The model is autonomous; no external pump.

Let k_l=2pi l/N, E_l=-2J cos(k_l), D_l=exp(ik_l)-1, Omega_l=c|D_l|. Use unitary DFT, initial wave Fourier amplitudes z_l, f=p=0. Under g->-g, a unchanged and (f,p) change sign, by uniqueness. Smooth finite-time dependence implies a=a_free+O(g²), f=g f1+O(g³), p=g p1+O(g³). Here f1_q''+Omega_q² f1_q = -conj(D_q)/sqrt(N) sum_l z_(l+q)conj(z_l) exp(-i (E_(l+q)-E_l)t), indices mod N. This follows directly by DFT of |a_free|², not by stochastic independence. Define C_l=-conj(D_q) z_(l+q)conj(z_l)/sqrt(N), nu_l=E_(l+q)-E_l and F_T(x)=integral_0^T exp(-ixt)dt. Then U_q=p1_q+i Omega_q f1_q=e^(i Omega_q T) sum C_l F_T(nu_l+Omega_q) and V_q=p1_q-i Omega_q f1_q=e^(-i Omega_q T) sum C_l F_T(nu_l-Omega_q). For q not self-conjugate, actual energy in pair (q,-q) is g² (|U_q|²+|V_q|²)/2+O(g⁴). The squared sums include all signed pair cross terms. Equal beat frequencies add amplitudes BEFORE squaring. Generic random-phase averaging would erase that effect.

For even N the transformation l -> N/2-l-q gives the same nu_l, since cos(pi-x)=-cos(x). Moreover nu_l=4J sin(k_q/2) sin(k_l+k_q/2), so nonzero q resonance requires c=2J|sin(k_l+k_q/2)|, and c>2J excludes all nonzero beat resonances at this order. Fixed finite N detuning bounds the forced leading response uniformly in time; no uniform nonlinear or N->infinity bound. Resonance at c=2J depends on discrete allowed momenta. This is conventional lattice acoustic phase matching, not an arithmetic law.

Concrete control: N=32, J=1, q=4, occupied indices (1,5,11,15), each modulus 1/2. Only pairs (1,5),(11,15) contribute to +q, both with nu=0.8504300947672563. Choose phases (0,0,0,0) or (0,0,0,pi). Both launches have same action, modal populations, wave Hamiltonian, and zero initial mechanical strain/energy; H=0 exactly by opposite cosine energies. With plus phases sum C=-conj(D_q)/(2sqrt(N)); with minus phases sum C=0. Therefore minus target mechanical energy is O(g^6) for every fixed T and c, whereas plus is generally O(g²). At c*=nu/|D_q|=1.1111404660392044, plus leading energy/g²=|D_q|²/(8N) [T²+|F_T(2nu)|²]; minus is identically zero to leading order. Higher order response may excite the target via other q modes; no exact trapping claim. This is a phase-only switch at matched initial modal powers and energy, not evidence of prime selection. Physical test: independently calibrate dispersion and strain transduction, prepare four traveling waves with matched powers, vary just one phase by pi, measure acoustic Fourier pair energy and its coupling-power scaling at fixed duration. Compare c above and below 2J. Changing preparation changes local density and momentum correlations, not total wave momentum distribution. The full wave frequencies are cosines, acoustic frequencies sines; their beat hierarchy is dispersive and model-dependent, not logarithmic.

## Executed local test
NumPy/SciPy DOP853 integration, 32 wave and 32 mechanical sites, T=80, g=.002. 21 primary trajectories (seven speeds: resonant c*, .8, 1, golden phi, sqrt(2) power-law scale, 2.1, seeded random 2.085632314226952; plus/minus/seeded random phase). Four analytic time checks T=20,40,80,160, four nonlinear small-coupling minus controls and one tighter-tolerance plus replay = 26 trajectories total. No initial assertion failures. Maximum absolute sampled H drift 1.4388703055233766e-12, action drift 1.5876773229450691e-9, relative full mechanical vector error against first-order prediction 1.46171802349491e-5 among primary trajectories. H absolute not relative because initial H zero. At c*, target pair energy/g² plus 14.647123571293235, minus 3.691463797569848e-14, random phase 13.379507875686528. First-order plus prediction 14.647123633854006. At golden c, plus .004073488276981734; at sqrt(2), .005786313901316814; no unique golden effect. T² law ratios at T20/40/80/160: 1.00321049843,1.00022867340,1.00016816321,1.00003726938, including bounded counterrotating contribution. Minus sqrt(target pair energy)/g³ at g=.008,.004,.002,.001 (tighter tol): .0480329520631,.0480329508953,.0480329505338,.0480329552209. Plus tighter tol target energy ratio 1.0000000004822067. All final assertions passed. Tiny dark-target energy measured by its direct mechanical Fourier amplitude, not by subtracting two total energies. No lab validation, broadband autonomous frequency hierarchy, infinite-volume or long-time claim; conventional interference. Speeds and four-mode preparation were investigator-selected; no fitting to arithmetic. Manager handoff this note; no substantial fundamental result or decisive broad falsification warrants user notification.

## Replay
Python 3 NumPy/SciPy locally, OPENBLAS_NUM_THREADS=1. No CI registration.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=32; J=1.; k=2*np.pi*np.arange(N)/N; E=-2*J*np.cos(k); d=np.exp(1j*k)-1
q=4; inds=[1,5,11,15]; nu=E[5]-E[1]; cstar=nu/abs(d[q]); phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(9701)
def initial(ph):
 z=np.zeros(N,complex);z[inds]=np.exp(1j*np.array(ph))/2;return z
def pred(z,c,T):
 om=c*abs(d);U=np.zeros(N,complex);V=U.copy()
 def F(x):return T*np.exp(-1j*x*T/2)*np.sinc(x*T/(2*np.pi))
 for l in range(N):
  idx=(np.arange(N)+l)%N; coeff=-np.conj(d[l])*z[idx]*z.conj()/np.sqrt(N); freq=E[idx]-E
  U[l]=np.exp(1j*om[l]*T)*np.dot(coeff,F(freq+om[l]));V[l]=np.exp(-1j*om[l]*T)*np.dot(coeff,F(freq-om[l]))
 p=(U+V)/2;f=np.zeros(N,complex);f[1:]=(U-V)[1:]/(2j*om[1:]);return f,p
def run(z,c,g,T,tol=2e-10):
 def rhs(t,y):
  a=y[:N]; f=y[N:2*N].real;p=y[2*N:].real
  strain=np.roll(f,-1)-f;I=abs(a)**2
  return np.r_[1j*J*(np.roll(a,1)+np.roll(a,-1))-1j*g*strain*a,p,c*c*(np.roll(f,1)+np.roll(f,-1)-2*f)-g*(np.roll(I,1)-I)]
 def en(a,f,p):return -2*J*np.real(np.vdot(a,np.roll(a,-1)))+g*np.dot(np.roll(f,-1)-f,abs(a)**2)+.5*(p@p+c*c*np.sum((np.roll(f,-1)-f)**2))
 a0=np.fft.ifft(z,norm='ortho');y0=np.r_[a0,np.zeros(2*N)];res=solve_ivp(rhs,(0,T),y0,rtol=tol,atol=tol/30,method='DOP853',t_eval=np.linspace(0,T,101));assert res.success
 f=res.y[N:2*N,-1].real;p=res.y[2*N:,-1].real
 errH=max(abs(en(res.y[:N,i],res.y[N:2*N,i].real,res.y[2*N:,i].real)-en(a0,np.zeros(N),np.zeros(N))) for i in range(101));errA=max(abs(np.sum(abs(res.y[:N])**2,axis=0)-1))
 return np.fft.fft(f,norm='ortho'),np.fft.fft(p,norm='ortho'),errH,errA
def energy(f,p,c):return abs(p)**2+c*c*abs(d)**2*abs(f)**2
plus=initial([0,0,0,0]);minus=initial([0,0,0,np.pi]);print('nu cstar',nu,cstar, 'energies',np.dot(E,abs(plus)**2),np.dot(E,abs(minus)**2))
T=80; g=.002;maxH=maxA=maxerr=0.; count=0
for c in [cstar,.8,1.,phi,np.sqrt(2),2.1,rng.uniform(.7,2.3)]:
 for name,z in [('plus',plus),('minus',minus),('random',initial(rng.uniform(0,2*np.pi,4)))]:
  fp,pp=pred(z,c,T); f,p,h,a=run(z,c,g,T); err=np.linalg.norm(np.r_[f/g-fp,p/g-pp])/np.linalg.norm(np.r_[fp,pp]);maxH=max(maxH,h);maxA=max(maxA,a);maxerr=max(maxerr,err);count+=1
  print(c,name,energy(fp,pp,c)[q],energy(f/g,p/g,c)[q],err,h,a)
  assert err<.035 and h<1e-7 and a<1e-7
  if name=='minus':assert energy(fp,pp,c)[q]<1e-23
  if name=='plus' and c==cstar:ref=energy(f,p,c)[q]
print('max',count,maxH,maxA,maxerr)
for T in [20,40,80,160]:
 fp,pp=pred(plus,cstar,T);a=energy(fp,pp,cstar)[q];expected=abs(d[q])**2/(4*N)*T*T/2
 print('time',T,a,expected,a/expected);assert abs(a/expected-1)<.02
vals=[]
for g in [.008,.004,.002,.001]:
 f,p,h,a=run(minus,cstar,g,80,2e-12);val=np.sqrt(energy(f,p,cstar)[q]);vals.append(val/g**3);print('cubic',g,val,val/g**3,h,a)
print('cubic vals',vals);assert max(vals)/min(vals)<1.1
f,p,h,a=run(plus,cstar,.002,80,2e-12);print('refine',energy(f,p,cstar)[q]/ref,h,a);assert abs(energy(f,p,cstar)[q]/ref-1)<1e-5
~~~

RESUME HERE: retire prepared beat cancellation as a direct arithmetic generator; next investigate a distinct autonomous escape/recurrence observable with broadband initial conditions and independently fixed local law, checking manager M109 and previous branching/phase-matching results first. Do not repeat this tuned-carrier sweep. P1/G1 remain open.
