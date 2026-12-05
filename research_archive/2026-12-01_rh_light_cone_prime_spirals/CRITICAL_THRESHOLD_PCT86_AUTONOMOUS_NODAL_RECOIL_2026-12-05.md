# PCT86 — autonomous moving contact and nodal recoil
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact invariant orbit and numerical Floquet tests; P1/G1 OPEN. Manager handoff M86/PCT86. No notification.

Preflight: AGENTS, research state/log/protocol/continuity, latest board M86 tail, CRITICAL_THRESHOLD PCT49 tail and PCT85 commit 0d867e99e683e3ec3075ed4f81abb30e334b4da8 inspected. Cathedral CI summary 47498274690 PASS (unrelated to this certificate). M86 requests evolving reciprocal contact geometry with node tracking. Full auxiliary archive and registry not inspected. Prior records and schedules unchanged. One independent research note, no protected workflow edits.

Hypothesis: exact zero radiation at a standing-wave node may fail to provide physical stability when the contact can recoil. Unlike PCT49 fixed contacts and PCT85 prepared traveling-wave gap, this experiment permits a massive contact to move azimuthally and tests its transverse stability around an exact dark standing wave. Not a claimed new fundamental law; no prime or zeta input. Four pairs of real ring harmonic amplitudes c_j,s_j, mass-normalized, free frequencies w_j; contact angle theta, inertia I>0, scalar receiver displacement y of unit mass and stiffness h>0. U(theta)=sqrt(2) sum_j [c_j cos(j theta)+s_j sin(j theta)]. Positive energy E=sum_j[(cdot_j^2+sdot_j^2)+w_j^2(c_j^2+s_j^2)]/2+I theta_dot^2/2+(ydot^2+h y^2)/2+K(y-U)^2/2. Linear radiation impedance eta>=0 on receiver only, representing an ideal outgoing field (no explicit propagation). K>0 contact spring. Units: common displacement unit, field/receiver mass unit, time from reference spring/mass, angular coordinate dimensionless; I in mass times displacement-unit squared; h,K in mass/time^2; eta mass/time. Equations follow from reciprocal potential; f=K(y-U), qddot=-w^2 q+f basis(theta), I theta_ddot=f U_theta, yddot=-hy-f-eta ydot. Energy balance E_dot=-eta ydot^2; J=I theta_dot+sum_j j(c_j sdot_j-s_j cdot_j) conserved from simultaneous angular rotation; receiver invariant under rotation. Radial receiver and constraint support idealized. No external drive, no negative energy coefficients.

Exact orbit: c_j=0, s_m=A cos(w_m t), other s_j=0, theta=0, y=0. It radiates nothing at every amplitude, yet this by itself proves neither perturbative stability nor attraction. Linearized nontrivial perturbations c_j,theta,y have D(t)=sqrt(2)m A cos(w_m t), f=K(y-sqrt(2)sum c_j-D theta), cddot=-w^2 c+sqrt(2)f, I theta_ddot=D f, yddot=-hy-f-eta ydot. Sine perturbations decouple as free oscillators. Exact neutral rotation at t=0 has c_m=-mA, theta=1, other entries zero; linear angular momentum row at t=0 has p_c,m=-mA coefficient, theta_dot=I coefficient. Both are invariant under one-period map F. Liouville determinant det F=exp(-eta T) with unit receiver mass. Despite contraction of phase-space volume, individual multipliers can exceed unit modulus, and physical energy can flow from the finite-amplitude standing wave into contact motion. Nonunit multipliers automatically lie in linearized zero-J subspace. A finite numerical multiplier above unity is evidence of a local linear instability, not interval-certified. Near-unit multipliers are not proof of stability: neutral Jordan drift and other harmonics possible.

Executed local Python NumPy/SciPy DOP853 twice (OPENBLAS_NUM_THREADS=1 python /mnt/data/pct86.py), exit 0. Nine material profiles (baseline tension+bending, linear and power 1.5, six seeded random Fourier-diagonal dispersions), 6 amplitudes x 5 receiver stiffnesses =270 Floquet integrations plus refinement, disconnected/no-damping/small-amplitude controls and two nonlinear integrations. Count with spectral radius >1.0001 per 30: 16,20,20,17,13,16,19,19,19; max radii respectively 1.57702624,1.46508683,1.92303803,1.86140945,2.49476079,3.42908062,2.05668120,2.27273638,1.73921447. Randomness preserves sine/cosine degeneracy by construction, not spatial disorder. Baseline m=2,A=.3,K=.7,h=.8,eta=.25,I=1: rho=1.1691791865473842; tighter tolerance 1.1691791865464825 (difference 9.02e-13). Disconnected K=0 rho=1; low amplitude .02 rho=1.0000000457 (not certified stable); no damping rho=1.20933812875. At fixed baseline receiver h=.8, A=.02,.1,.3,.6,1,2 gives radii 1.00000005,1.00000022,1.16917919,1.08646677,1.00000059,1.51321149; no unique monotonic universal amplitude threshold. Max scan neutral-vector defect 1.7614e-12, J row defect 7.9933e-12, log-det defect 2.4654e-10. Full nonlinear run starts at exact nodal orbit plus 1e-6 times real projection of dominant eigenvector. After 12 periods perturbation norm grows 6.53627931235, exact numerical linear monodromy prediction 6.53627926900 (rho^12=6.52488567372 differs slightly because real projection of complex eigenvector); refinement 6.53627926968. Maximum sampled nonlinear E+heat relative error 1.6002e-9, absolute J error 8.9868e-15; tighter errors 1.8340e-11,7.9478e-17. Heat fraction only 5.3463e-11: this is an early instability measurement, not evidence of macroscopic radiation or spontaneous selection. All code assertions passed. No independent CI replay or lab validation.

Physical discriminator: prepare a standing wave with contact at a node, compare fixed/disconnected vs freely moving reciprocal contact, perturb infinitesimally, measure stroboscopic relative perturbation gain and receiver work while independently varying receiver stiffness and inertia. A neutral rotation must be removed when measuring relative node displacement. The predicted baseline gain is not universal and is present without damping; it is a conventional parametric instability of an excited periodic state. No emergent logarithmic spectrum or arithmetic critical line. This falsifies only the claim that exact nodal darkness by itself ensures dynamical stability in this class, not the broad RH physical-law hypothesis. Model chosen by investigator; harmonic truncation, prepared mode and chosen perturbation; no unbiased broadband convergence or independently generated topology. Next: test whether the instability destroys or shifts actual node tracking under unbiased perturbations and measurable outgoing energy, using fixed angular momentum and matched material controls; avoid another equilibrium stiffness sweep. Manager audit: check symmetry sign, linearized J constraint, finite-time energy ledger and distinction between complex eigenvalue modulus and real projection norm. This note is the handoff, not a direct manager dispatch.

Replay (Python):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from numpy.linalg import eigvals

def floquet(w, A, m=2, I=1., K=.7, h=.8, eta=.25, tol=2e-10):
    w=np.asarray(w); n=len(w); T=2*np.pi/w[m-1]; d=2*n+4
    def fun(t,X):
        X=X.reshape(d,d); q,p,th,om,y,v=X[:n],X[n:2*n],*X[2*n:]
        D=np.sqrt(2)*m*A*np.cos(w[m-1]*t)
        f=K*(y-np.sqrt(2)*q.sum(axis=0)-D*th)
        return np.vstack((p,-w[:,None]**2*q+np.sqrt(2)*f,om,D*f/I,v,-h*y-f-eta*v)).ravel()
    sol=solve_ivp(fun,(0,T),np.eye(d).ravel(),rtol=tol,atol=tol*.01,method='DOP853')
    assert sol.success
    F=sol.y[:,-1].reshape(d,d); ev=eigvals(F)
    R=np.zeros(d);R[m-1]=-m*A;R[2*n]=1
    sym=np.linalg.norm(F@R-R)/np.linalg.norm(R)
    J=np.zeros(d);J[n+m-1]=-m*A;J[2*n+1]=I
    jerr=np.linalg.norm(J@F-J)/np.linalg.norm(J)
    logdet=np.linalg.slogdet(F)[1]; deterror=abs(logdet+eta*T)
    assert max(sym,jerr,deterror)<2e-6
    return max(abs(ev)),sym,jerr,deterror,F

def nonlinear(w,A,h=.8,K=.7,eta=.25,I=1.,m=2,eps=1e-6,cycles=12,tol=2e-10):
    n=len(w); T=2*np.pi/w[m-1]; j=np.arange(1,n+1)
    rho,_,_,_,F=floquet(w,A,m,I,K,h,eta,tol)
    ev,V=np.linalg.eig(F); z=V[:,np.argmax(abs(ev))]; z=np.real(z*np.exp(-1j*np.angle(z[np.argmax(abs(z))]))); z/=np.linalg.norm(z)
    q=np.zeros((2,n)); p=q.copy(); q[1,m-1]=A
    q[0]=eps*z[:n]; p[0]=eps*z[n:2*n]
    ini=np.r_[q.ravel(),p.ravel(),eps*z[2*n:],0.]
    def fun(t,s):
        q=s[:2*n].reshape(2,n);p=s[2*n:4*n].reshape(2,n);th,om,y,v,W=s[4*n:]
        b=np.sqrt(2)*np.array([np.cos(j*th),np.sin(j*th)]); db=j*np.array([-b[1],b[0]])
        f=K*(y-np.sum(q*b)); d=np.sum(q*db)
        return np.r_[p.ravel(),(-w*w*q+f*b).ravel(),om,f*d/I,v,-h*y-f-eta*v,eta*v*v]
    sol=solve_ivp(fun,(0,cycles*T),ini,t_eval=np.arange(cycles+1)*T,rtol=tol,atol=tol*1e-3,method='DOP853'); assert sol.success
    Es=[];Js=[];am=[]
    for s in sol.y.T:
        q=s[:2*n].reshape(2,n);p=s[2*n:4*n].reshape(2,n);th,om,y,v,W=s[4*n:]
        b=np.sqrt(2)*np.array([np.cos(j*th),np.sin(j*th)])
        Es.append(.5*(np.sum(p*p+w*w*q*q)+I*om*om+v*v+h*y*y+K*(y-np.sum(q*b))**2)+W)
        Js.append(I*om+np.sum(j*(q[0]*p[1]-q[1]*p[0])))
        am.append(np.linalg.norm(np.r_[q[0],p[0],th,om,y,v]))
    Eerr=max(abs(np.array(Es)/Es[0]-1));Jerr=max(abs(np.array(Js)-Js[0])); assert max(Eerr,Jerr)<1e-7
    return dict(rho=rho,growth=am[-1]/am[0],pred=rho**cycles,linear=float(np.linalg.norm(np.linalg.matrix_power(F,cycles)@z)),heat=sol.y[-1,-1]/Es[0],Eerr=Eerr,Jerr=Jerr)

if __name__=='__main__':
    rng=np.random.default_rng(861205); j=np.arange(1,5); base=np.sqrt(.6*j*j+.04*j**4)
    profiles=[base,.8*j,.8*j**1.5]+[base*rng.uniform(.8,1.2,4) for _ in range(6)]
    rows=[]
    for w in profiles:
        r=[floquet(w,A,h=h)[:4] for A in [.02,.1,.3,.6,1.,2.] for h in [.1,.4,.8,1.6,3.2]]; rows+=r
        print('profile',w.tolist(),'unstable',sum(x[0]>1.0001 for x in r),'of',len(r),'max',max(x[0] for x in r))
    print('ledger max',np.max(np.array(rows)[:,1:],axis=0))
    a=floquet(base,.3); b=floquet(base,.3,tol=2e-12); print('refinement',a[0],b[0],abs(a[0]-b[0]))
    for A,K,eta in [(.3,.7,.25),(.3,0.,.25),(.02,.7,.25),(.3,.7,0.)]:
        print('control',A,K,eta,floquet(base,A,K=K,eta=eta)[:4])
    u=nonlinear(base,.3); v=nonlinear(base,.3,tol=2e-12); print('nonlinear',u,v)
    assert abs(u['growth']/u['pred']-1)<.01 and abs(a[0]-b[0])<1e-7
    assert a[0]>1.1 and floquet(base,.3,K=0)[0]<1.0001
~~~
