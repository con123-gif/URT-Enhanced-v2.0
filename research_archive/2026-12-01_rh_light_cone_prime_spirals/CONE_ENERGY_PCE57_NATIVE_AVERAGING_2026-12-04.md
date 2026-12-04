# PCE57 — native weak-amplitude leakage bound on nonlinear timescales

2026-12-04. Manager audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-mode asymptotic theorem below; numerical certificate partially completed, no continuum/lab claim. P1/G1 OPEN. Direct continuation of PCE56 aeb16fa9f2d095e55356d4dd193323547d2cd60a (full added patch retrieved). AGENTS 8db0201d, BOARD 4aa689d6 (M61 tail), state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cfd, CI d853d80b (unrelated Cathedral PASS) consulted; state/log/protocol and board read only in relevant sections, auxiliary records and full historic chat not reconciled. This lane's prior finite envelope result is distinct from the manager's rotor task; finish the outstanding native string check before changing physical systems. No changes to other files, gates, workflows, schedules. No literature novelty claim.

## Native finite-mode theorem and proof
Use exactly the PCE56 string, kappa normalized to 1 (axial mass mu=c^-2), transverse odd sine indices n=1,3,...,N, longitudinal even indices m=2,4,...,2N, x in [0,pi], inner product <f>=2/pi integral f. Fixed finite N, c>2N, and nonnegative weak bending physical coefficient A^2 B. Let eps=A^2, q_n=A Q_n, w_m=A^2 W_m. Define S=(sum n Q_n cos(nx))^2/2, and e=sum m W_m cos(mx)+S. Then exactly
Q_n''+n^2 Q_n=eps[-n<cos(nx)e Q_x>-B n^4 Q_n],
W_m''+(cm)^2 W_m=-c^2 m S_m,
where S_m=<cos(mx)S>. Take initial Q_1=1, other Q and all Q velocities zero; initial W,W' fixed bounded independently of A, including W=0 and the PCE56 slaved preparation. Prime frequencies are not inserted.

Claim: on each fixed scaled-time interval 0<=tau=eps*t<=T0, the demodulated native transverse amplitudes z_n=e^(int)(Q_n+iQ_n'/n) differ from the PCE56 envelope Z_n(tau) by O_{N,c,B,T0,initial W,W'}(eps), uniformly in time. This implies, with B=0 and the same pure fundamental initial state, the native transverse quadratic leakage fraction L_A(t)=sum_{n>1}n^2 |z_n(t)|^2 obeys
sup_{0<=t<=T0/A^2} L_A(t) <= (1-sqrt(1-1/(c^2-1)))/2 + O(A^2).
This is a finite-mode, weak-amplitude theorem with an asymptotic error, not a uniform continuum or all-time bound.

Proof: write Q_n=Re(z_n exp(-int)) and define y_m=e^(icmt)(W_m+i W_m'/(cm)). Thus z'=eps f(z,y,t) and y'= -i c exp(icmt) S_m(z,t). S_m is a finite Fourier polynomial in integer frequencies l with |l|<=2N. Define the bounded polynomial P_m(z,t)=sum_l [-c S_{m,l}(z)/(cm-l)] exp(i(cm-l)t), treating z and conjugate z as fixed for its explicit t derivative. Then partial_t P_m=-i c exp(icmt) S_m. Set r=y-P(z,t). Exactly r'=-D_z P(z,t) z', with derivative in real coordinates, and z'=eps f(z,r+P,t). Both transformed equations have the form U'=eps F(U,t) with a finite set of real Fourier frequencies, polynomial smooth coefficients, all denominators nonzero since cm>2N. Reconstructing W from P gives its frozen particular Fourier coefficient -c^2 m S_{m,l}/(c^2 m^2-l^2); r adds the free axial component. No actual assumption of slaving is needed. Terms in z' from the free axial component have frequencies +/-cm plus a sum/difference of two transverse frequencies, so cannot have zero frequency. Hence the averaged z equation is exactly PCE56's envelope, including the -i B n^3 z/2 bending term, independently of r. In particular the envelope's E=sum n^2|Z|^2=1 bounds Z. Native energy conservation, positive strain square and B>=0 bound |z| uniformly as well (initial H=A^2/2+O(A^4)). On that bounded z region, f is affine in r and D_zP is bounded; both r and its averaged counterpart remain uniformly bounded on eps*t<=T0 by Gronwall applied to |r|'<=eps C(1+|r|). For the averaged r equation the same bound follows directly from the time average with Z bounded. Thus choose a common compact region containing both trajectories and all required derivatives. Write F=Fbar+sum_{omega!=0}F_omega(U)e^(i omega t). Integration by parts bounds the integral of eps times each oscillatory term by eps times [2 sup|F_omega| + T0 sup|D F_omega F|]/|omega|. Only finitely many fixed nonzero frequencies, so sum finite. Subtract integral equations and apply Gronwall with Lipschitz bound for Fbar: uniform error O(eps). This also justifies the leakage inequality because L is Lipschitz on the bounded amplitude region. No assumption of rationally independent frequencies or interchange of N and A limits. End proof.

Physical consequence: under fixed cutoff and material speed, free axial preparation at energy O(A^4) does not change the leading slow transverse envelope, although it changes instantaneous axial energy. Thus strong-speed suppression is not an artifact of enforcing instantaneous strain slaving. The theorem neither rules out higher-mode transport at fixed c nor selects arithmetic. A finite guide experiment can vary A independently and plot demodulated complex transverse amplitudes vs A^2 t, at independently measured c and cutoff, compare slaved and zero axial displacement, and check A^2 residual scaling. Finite mode isolation, weak bending scaling and initial axial action must be calibrated; damping, drive, measurement bandwidth, geometric strain validity and continuum limits are independent limitations.

## Executed native checks, numerical limitations
Used NumPy/SciPy/Numba in local container, exact linear flows and symmetric nonlinear kicks (Strang), 16 midpoint spatial samples exactly integrating all retained cosine products (maximum harmonic 4N<=20<32). Envelope integrated DOP853 rtol 1e-12 atol 1e-14. T0=40, sample amplitudes at 1001 slow times; peaks sampled every ten native steps, so not certified supremum bounds. Parameters investigator-selected, no fitting. Random c=11.855152615376511 from seed 571204. Coarse dt=.008 exposed a splitting bias and one energy-tolerance assertion failure (N=5, c random, A=.2, free axial, drift 2.9747e-5 vs 2e-5). An initial variable-shadowing bug in the envelope RHS was fixed before numerical data. Reduced dt=.002, with .001 matched refinement at A=.1. The long refined sweep hit a 200-second limit after 26 completed integrations including duplicates; report only the completed rows, not the unfinished N=5 bending sweep. All assertions in completed refined rows passed. Maximum sampled relative total H drift 1.86105e-6. The maximum leakage measured in all completed B=0 rows remained below the exact envelope ceiling, but not asserted as a mathematical native finite-A bound.

Results (triples ordered A=.2,.1,.05, unless otherwise noted). Error is maximum weighted complex envelope mismatch; L is peak normalized transverse quadratic leakage.
- N=3 c=7.3 B=0 slaved: errors .01057368677,.00258499775,.00055144194; L .00029644068,.00029345601,.00029271203; free: errors .01027529001,.00255885392,.00054369359; L .00032156047,.00029966220,.00029425817. Envelope peak .00029432964; ceiling .00480410833.
- N=3 B=.03 slaved errors .01342257062,.00326417004,.00071827304; L .00005090418,.00004935127,.00004896796; free errors .01325292945,.00327203823,.00072339720; L .00006934502,.00005360043,.00005001025. Envelope peak .00004922721. This is a positive n^4 dispersion control, not arithmetic.
- N=5 random c B=0 slaved errors .01034943925,.00237052404,.00037064364; L .00004570920,.00004519317,.00004506421; free errors .01040615212,.00234363210,.00037621023; L .00005251157,.00004683097,.00004547204. Envelope peak .00004732905; ceiling .00179476253.
- N=5 B=.03 slaved A=.2,.1 completed errors .01317914590,.00303996673; L .00000647424,.00000627779; envelope peak .00000655869. Other N=5 bending runs unfinished.
- Step halving at A=.1: weighted trajectory changes N3 B=0 .000104483, N3 B=.03 .0001032835, N5 B=0 .0002864051; peak L changes 1.39626e-6,2.92579e-7,1.72415e-6. Errors are not numerically enclosed; finite splitting bias affects the smallest amplitude and can cause accidental cancellation. Slaved N3 B=0 peak axial quadratic fraction .00254823,.000637010,.000159252; free .01017731,.00254663,.000636813. Approximately factor 4 amplitude scaling and factor 4 preparation difference. No random dispersion model or long-time continuum convergence claimed.

Reproduction code below is the executed algorithm; the loop is restricted to completed refined rows (skips unfinished runs, retains the repeated A=.1 refinement pair). OPENBLAS_NUM_THREADS=1 python pce57.py. The code's full original planned sweep would take longer; no CI replay claimed.

~~~python
import numpy as np
from numba import njit
from scipy.integrate import solve_ivp
from collections import defaultdict

def envelope(n,c,B):
    terms=defaultdict(float)
    for a,i in enumerate(n):
     for b,j in enumerate(n):
      for s in (-1,1):
       for t in (-1,1):
        for m in (i+j,abs(i-j)):
         l=s*i+t*j; R=1 if m==0 else -l*l/(c*c*m*m-l*l)
         for h,k in enumerate(n):
          for u in (-1,1):
           d=l+u*k
           if d not in n:continue
           mult=int(m+k==d)+int(abs(m-k)==d)
           if mult:terms[np.where(n==d)[0][0],a,s,b,t,h,u]+=-i*j*k*R*mult/64
    rows=np.array(list(terms)); coeff=np.array(list(terms.values()));d,a,s,b,t,h,u=rows.T
    def rhs(tau,z):
      zz=np.stack([z.conj(),z]);v=coeff*zz[(s+1)//2,a]*zz[(t+1)//2,b]*zz[(u+1)//2,h]
      return 1j*np.array([v[d==i].sum() for i in range(len(n))])-1j*B*n**3*z/2
    z=np.zeros(len(n),complex);z[0]=1
    sol=solve_ivp(rhs,(0,40),z,t_eval=np.linspace(0,40,1001),rtol=1e-12,atol=1e-14,method='DOP853');assert sol.success
    return sol.y.T
@njit
def kick(q,v,w,b,ct,ca,c,dt):
    for r in range(ct.shape[0]):
        ux=0.;wx=0.
        for i in range(len(q)):ux+=ct[r,i]*q[i]
        for i in range(len(w)):wx+=ca[r,i]*w[i]
        S=ux*ux/2; e=wx+S
        for i in range(len(q)):v[i]-=dt*ct[r,i]*e*ux*2/ct.shape[0]
        for i in range(len(w)):b[i]-=dt*c*c*ca[r,i]*S*2/ct.shape[0]
@njit
def energy(q,v,w,b,ct,ca,c,om):
    E=0.
    for i in range(len(q)):E+=(v[i]**2+om[i]**2*q[i]**2)/2
    for i in range(len(w)):E+=b[i]**2/(2*c*c)
    for r in range(ct.shape[0]):
        ux=0.;wx=0.
        for i in range(len(q)):ux+=ct[r,i]*q[i]
        for i in range(len(w)):wx+=ca[r,i]*w[i]
        E+=(wx+ux*ux/2)**2/ct.shape[0]
    return E
@njit
def native(n,m,c,A,B,dt0,slaved):
    om=np.sqrt(n**2+A*A*B*n**4); O=c*m
    ct=np.empty((16,len(n)));ca=np.empty((16,len(m)))
    for r in range(16):
        x=np.pi*(r+.5)/16
        for i in range(len(n)):ct[r,i]=n[i]*np.cos(n[i]*x)
        for i in range(len(m)):ca[r,i]=m[i]*np.cos(m[i]*x)
    q=np.zeros(len(n));v=q.copy();q[0]=A;w=np.zeros(len(m));b=w.copy()
    if slaved:w[0]=-A*A/16*(1+c*c/(c*c-1))
    E0=energy(q,v,w,b,ct,ca,c,om)
    stride=int(np.ceil((40/A**2)/dt0/1000));steps=stride*1000;dt=40/(A*A*steps)
    C=np.cos(om*dt);S=np.sin(om*dt);D=np.cos(O*dt);F=np.sin(O*dt)
    z=np.empty((1001,len(n)),np.complex128);drift=0.;peak=0.;axpeak=0.
    for s in range(steps+1):
        if s%stride==0:
            t=s*dt
            for i in range(len(n)):z[s//stride,i]=(q[i]+1j*v[i]/n[i])*np.exp(1j*n[i]*t)/A
            drift=max(drift,abs(energy(q,v,w,b,ct,ca,c,om)/E0-1))
        if s%10==0:
            leak=0.;ax=0.
            for i in range(1,len(n)):leak+=(n[i]**2*q[i]**2+v[i]**2)/(A*A)
            for i in range(len(m)):ax+=(m[i]**2*w[i]**2+b[i]**2/(c*c))/(A*A)
            peak=max(peak,leak);axpeak=max(axpeak,ax)
        if s==steps:break
        kick(q,v,w,b,ct,ca,c,dt/2)
        for i in range(len(q)):
            qi=q[i];vi=v[i];q[i]=C[i]*qi+S[i]*vi/om[i];v[i]=C[i]*vi-om[i]*S[i]*qi
        for i in range(len(w)):
            wi=w[i];bi=b[i];w[i]=D[i]*wi+F[i]*bi/O[i];b[i]=D[i]*bi-O[i]*F[i]*wi
        kick(q,v,w,b,ct,ca,c,dt/2)
    return z,drift,peak,axpeak,dt

def run(n,c,A,B,dt,slave,ref):
    z,d,p,ax,actual=native(n,np.arange(2,2*max(n)+1,2),c,A,B,dt,slave)
    err=np.max(np.linalg.norm((z-ref)*n,axis=1));ep=np.max(np.sum(abs(ref[:,1:]*n[1:])**2,axis=1));bound=(1-np.sqrt(1-1/(c*c-1)))/2
    print('N,c,A,B,slave,dt,err,peak,envpeak,ceil,ax,drift',max(n),c,A,B,slave,actual,err,p,ep,bound,ax,d,flush=True)
    assert d<2e-5 and np.isfinite(err)
    if B==0:assert p<bound
    return err,z,p
if __name__=='__main__':
 rng=np.random.default_rng(571204)
 for N,c in [(3,7.3),(5,float(rng.uniform(11,12)))]:
  n=np.arange(1,N+1,2)
  for B in (0.,.03):
   ref=envelope(n,c,B)
   if N==5 and B!=0:
    for A in (.2,.1):run(n,c,A,B,.002,True,ref)
    continue
   for slave in (True,False):
    e=[run(n,c,A,B,.002,slave,ref)[0] for A in (.2,.1,.05)]
    print('ratios',np.array(e[:-1])/e[1:],flush=True);assert e[2]<e[0]
   a=run(n,c,.1,B,.002,True,ref);b=run(n,c,.1,B,.001,True,ref)
   print('refinement',np.max(np.linalg.norm((a[1]-b[1])*n,axis=1)),abs(a[2]-b[2]),flush=True)
~~~

RESUME HERE: the finite native weak-amplitude result now has an analytic proof and partial numerical support; do not repeat parameter sweeps. Check manager's updated independent native rotor action-leakage assignment and test a genuinely distinct action participation mechanism with observed spectral weights. If returning to the string, the open mechanism is positive virtual-strain channels at fixed c with increasing N, not the already paid strong-speed finite-cutoff case. No substantial arithmetic-specific discovery or decisive falsification of broad RH-as-physics hypothesis; no routine user notification.
