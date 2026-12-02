# P-U14 — reciprocal mobile wave junction: dynamical length ratio, 2026-12-02 UTC

P1 OPEN. URT Spiral Structure lane. Read AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD current blob 2445f8e96324b9986f550cc2f02538c27bae54c6 (through P-M16), U12 and U13. This executes the manager's mobile reciprocal junction handoff, not another expanding fixed cone. Prior records untouched. Full older conversations and unrelated Cathedral queues not newly recovered. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite Hamiltonian and analytic force balance; independent audit pending. No RH proof or new fundamental law.

## Hypothesis and exact physical model

Can reciprocal wave pressure choose the ratio of two adjacent cavity lengths spontaneously, and thereby select a universal golden/logarithmic ladder? Take a one-dimensional scalar waveguide, identical wave speed c on both sides, fixed outer Dirichlet ends and perfectly reflecting mobile Dirichlet junction at x between 0 and L. Generalized nonrelativistic junction inertia M>0; scalar kinetic normalization absorbs mass density. This is an ideal reflecting piston, not a transmissive junction or full material model. Units L0=c=1; total length L=2. No primes, zeta frequencies or golden ratio in the dynamics. Moving-boundary multimode Hamiltonians are established physics (e.g. Cheung and Law, arXiv:1107.1315, distinct dielectric model); derive this ideal model independently.

Let l=(x,L-x), signs s=(+1,-1), f_j(y)=sqrt(2)sin(j pi y), D=y d/dy+1/2, B_ij=<f_i,D f_j>, Q=<D f_i,D f_j>-B^T B >=0, K=diag((j pi c)^2). Expand phi_i=l_i^(-1/2) sum q_ij f_j(r_i/l_i), each r_i measured from its fixed outer endpoint. B is skew by integration by parts; Q is positive semidefinite by orthogonal projection. Lagrangian is M V^2/2 + sum_i [qdot_i^2-2 a_i qdot_i^T B q_i+a_i^2 q_i^T (Q+B^T B)q_i-q_i^T K q_i/l_i^2]/2 with a_i=s_i V/l_i, V=xdot. Canonical p_i=qdot_i-a_i B q_i. Set m=M+sum q_i^T Q q_i/l_i^2 and S=sum s_i p_i^T B q_i/l_i. Then P=m V-S and

H=sum_i (p_i^T p_i+q_i^T K q_i/l_i^2)/2+(P+S)^2/(2m).

Exact finite Galerkin Hamiltonian, positive and autonomous. Equations V=(P+S)/m, qdot=p+s_i V Bq/l_i, pdot=-Kq/l_i^2+s_i V Bp/l_i+V^2 Qq/l_i^2, Pdot=sum_i [s_i q_i^T Kq_i/l_i^3+V p_i^T Bq_i/l_i^2-s_i V^2 q_i^T Qq_i/l_i^3]. No damping, drive or imposed scale ratio. Fixed ends supply reaction force, so total momentum need not be conserved; lab energy is conserved. Smooth continuum validity and long-time Galerkin convergence are not inferred.

## Force-balance prediction and controls

In the heavy junction/adiabatic approximation, each wave action J_ij=E_ij/omega_ij is approximately invariant (not exact at finite junction speed). For the first mode of each identical guide the effective potential is pi c (J1/x+J2/(L-x)). Minimum is unique for J1,J2>0:
x*/(L-x*)=sqrt(J1/J2), wall angular frequency squared = 2 pi c [J1/x*^3+J2/(L-x*)^3]/M.
For multimode adiabatic populations replace J_i by sum j J_ij. This is a preparation-dependent ratio, not universal. More generally independent power-law oscillator controls omega=(pi c/L0)(l/L0)^(-a) give ratio (J1/J2)^(1/(a+1)), and positive stiffness a(a+1)(pi c L0^(a-1))[J1/x*^(a+2)+J2/(L-x*)^(a+2)]. These controls are synthetic constitutive laws, not another wave PDE. A golden equilibrium can be prepared by action ratio phi^2 for a=1, but that is encoding through preparation, not selection. For multiple perfectly reflecting partitions, the adiabatic energy sum A_i/l_i subject to fixed total length gives l_i proportional to sqrt(A_i) (strict convexity); no forced geometric ladder. The linearized Hessian is positive on the constrained length subspace, hence averaged stable equilibrium for positive inertias. No actual finite-speed asymptotic attraction follows: autonomous finite Hamiltonian preserves Liouville volume.

Separate exact continuum stationary control: one nonzero standing mode on each side of a fixed junction has time-dependent radiation pressure proportional to squared normal derivative. Equality for all t requires equal frequencies and matching pressure amplitudes/phase modulo pi (since each pressure is a nonzero multiple of cos^2). Thus for identical c and modes n,m, l1/l2=n/m; matching normalized modal amplitudes satisfy q1_peak^2/l1=q2_peak^2/l2. These are exact synchronized wave/junction solutions, not a proof of Floquet stability. Distinct frequencies can balance in the time average, not pointwise. The irrational golden ratio is excluded only for this stationary single-standing-mode pair; other mode mixtures and dynamic/transmissive junctions are not covered. This distinction between exact stationary state and slow mechanical mean is the primary discriminator.

## Executed local receipts

Python NumPy/SciPy, float64, DOP853. Multimode runs accelerated with Numba. Five completed multimode runs (a longer batch timed out after five; no later runs from it claimed), plus nine completed independent single-mode/power-law controls. Multimode time window five predicted slow periods; averaged x after first period, report mean-x/(L-mean-x), not average instantaneous ratio. Peak period estimate at sample spacing T/8000 is coarse; agreement with predicted frequency is not precision evidence. Initial displacement .035, zero junction velocity, initial mode actions independently specified, seeded random phases.

N,J,M,ablation; predicted ratio; measured ratio; wall angular frequency estimate; predicted frequency; max relative H drift; max relative summed action deviation; max higher-mode energy / initial H:
2,(.08,.04),200,full;1.414213562;1.413276982;.06142622;.06142622;1.959e-8;.00040921;.0000041654
4,(.08,.04),200,full;1.414213562;1.413275418;.06142622;.06142622;7.487e-10;.00231899;.00312407
4, same, tolerance 1e-11;1.414213562;1.413275418;.06142622;.06142622;5.587e-12;.00231899;.00312407
2, same, B=Q=0;1.414213562;1.413332739;.06167678;.06142622;3.168e-8;.00040877;0
2, same, M=50;1.414213562;1.413065605;.12298055;.12285245;3.771e-9;.00097591;.000029106

Higher-mode transfer is truncation-dependent: N=4 allows near-resonances not in N=2, so agreement of mechanical mean is not a converged full-field spectrum. Maximum sampled V=.005534 across these runs. N=4 refined mean x agrees within 4e-10. Single-mode controls use exact Q=pi^2/3+1/4 for n=1 (a=1); a=.5,2 use B=Q=0. Three predicted periods; discard first.

J1,J2,seed,a; predicted ratio; measured ratio; H drift:
.06,.06,0,1;1;.997374841;1.8285e-8
.12,.03,0,1;2;1.996862028;1.3861e-8
.03,.12,0,1;.5;.500779753;1.3542e-8
.05,.08,0,1;.790569415;.790951752;1.5286e-8
.08,.04,1,1;1.414213562;1.413340082;1.5007e-8
.08,.04,2,1;1.414213562;1.413359501;1.5138e-8
.08,.04,3,1;1.414213562;1.413293896;1.4958e-8
.08,.04,0,.5;1.587401052;1.586228197;2.3938e-8
.08,.04,0,2;1.259921050;1.259300570;1.0245e-8

No arithmetic spectrum or universal ratio emerged. Quantitative prediction: at fixed material parameters and cavity length, changing action ratio by factor four doubles adiabatic length ratio, measurable via calibrated position and field energies/frequencies; finite inertia and mode conversion give corrections. This is a classical model prediction, no laboratory or CI evidence.

## Reproduction

First Python block reproduces five completed multimode runs, removing uncompleted batch calls. OPENBLAS_NUM_THREADS=1 python file.py. Numba optional accelerator (remove decorators for slower pure SciPy calculation).

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from scipy.signal import find_peaks
from math import pi
from numba import njit

def basis(N):
    x,w=roots_legendre(max(96,12*N));x=(x+1)/2;w=w/2
    k=pi*np.arange(1,N+1);F=np.sqrt(2)*np.sin(x[:,None]*k);D=.5*F+np.sqrt(2)*x[:,None]*k*np.cos(x[:,None]*k)
    B=F.T@(w[:,None]*D);assert np.max(abs(B+B.T))<1e-10;B=(B-B.T)/2
    Q=D.T@(w[:,None]*D)-B.T@B;Q=(Q+Q.T)/2;assert np.linalg.eigvalsh(Q)[0]>-1e-10
    return k,B,Q

def run(N=3,J=(.08,.04),M=200.,seed=0,tol=1e-9,dx=.035,diagonal=False):
    k,B,Q=basis(N); L=2.; signs=np.array([1.,-1.]);J=np.array(J);K=k*k
    if diagonal:B*=0;Q*=0
    ratio=np.sqrt(J[0]/J[1]);xe=L*ratio/(1+ratio);x=xe+dx;l=np.array([x,L-x]);omega=k[None,:]/l[:,None]
    rng=np.random.default_rng(seed);ph=rng.uniform(0,2*pi,2);q=np.zeros((2,N));p=q.copy();q[:,0]=np.sqrt(2*J/omega[:,0])*np.cos(ph);p[:,0]=np.sqrt(2*J*omega[:,0])*np.sin(ph)
    P=-np.sum(signs*np.einsum('ij,ij->i',p,q@B.T)/l)
    z0=np.r_[x,P,q.ravel(),p.ravel()]
    @njit
    def obs(z):
        x,P=z[:2];q=z[2:2+2*N].reshape(2,N);p=z[2+2*N:].reshape(2,N);l=np.array([x,L-x]);b=np.sum(p*(q@B.T),axis=1);r=np.sum(q*(q@Q.T),axis=1);a=np.sum(q*q*K,axis=1);m=M+np.sum(r/l**2);v=(P+np.sum(signs*b/l))/m
        return x,q,p,l,b,r,a,m,v
    @njit
    def rhs(t,z):
        x,q,p,l,b,r,a,m,v=obs(z);l2=l[:,None];s=signs[:,None]
        dp=-K*q/l2**2+s*v*(p@B.T)/l2+v*v*(q@Q.T)/l2**2
        dq=p+s*v*(q@B.T)/l2
        dP=np.sum(signs*a/l**3+v*b/l**2-signs*v*v*r/l**3)
        return np.concatenate((np.array([v,dP]),dq.ravel(),dp.ravel()))
    stiff=2*pi*np.sum(J/np.array([xe,L-xe])**3);pred=np.sqrt(stiff/M);T=5*2*pi/pred;ts=np.linspace(0,T,8001)
    sol=solve_ivp(rhs,(0,T),z0,t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
    rec=[]
    for z in sol.y.T:
        x,q,p,l,b,r,a,m,v=obs(np.ascontiguousarray(z));ee=.5*(p*p+K*q*q/l[:,None]**2);H=ee.sum()+.5*m*v*v
        rec.append([H,v,*np.sum(ee*l[:,None]/k,axis=1),np.sum(ee[:,1:])])
    rec=np.array(rec);err=max(abs(rec[:,0]/rec[0,0]-1));assert err<1e-6 and max(abs(rec[:,1]))<1
    xx=sol.y[0];mask=ts>T/5;ids=find_peaks(xx,distance=int(.65*2*pi/pred/(ts[1]-ts[0])))[0];ids=ids[ts[ids]>T/5];freq=2*pi/np.mean(np.diff(ts[ids]));mean=np.mean(xx[mask]);actionerr=np.max(abs(rec[:,2:4]/np.array(J)-1));print('run',N,J,M,seed,diagonal,'req',ratio,'rmean',mean/(L-mean),'freq',freq,'pred',pred,'err',err,'Jerr',actionerr,'hi',max(rec[:,4])/rec[0,0],'maxV',max(abs(rec[:,1])),flush=True)
    return np.array([mean,freq,err])
if __name__=='__main__':
    run(N=2,J=(.08,.04));run(N=4,J=(.08,.04));run(N=4,J=(.08,.04),tol=1e-11)
    run(N=2,J=(.08,.04),diagonal=True);run(N=2,J=(.08,.04),M=50)
~~~

Independent single-mode controls (completed exit zero):

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import pi, sqrt
C=.25+pi*pi/3
def test(J1,J2,seed=0,a=1.):
    M=200.;r=(J1/J2)**(1/(a+1));xe=2*r/(1+r);x=xe+.035;l=2-x
    w1=pi/x**a;w2=pi/l**a;rng=np.random.default_rng(seed);th=rng.uniform(0,2*pi,2)
    z0=[x,0,sqrt(2*J1/w1)*np.cos(th[0]),sqrt(2*J2/w2)*np.cos(th[1]),sqrt(2*J1*w1)*np.sin(th[0]),sqrt(2*J2*w2)*np.sin(th[1])]
    c=C if a==1 else 0
    def rhs(t,z):
        x,P,q,r,p,u=z;l=2-x; m=M+c*(q*q/x**2+r*r/l**2);v=P/m
        f1=pi*pi*q*q/x**(2*a+1);f2=pi*pi*r*r/l**(2*a+1)
        return [v,a*(f1-f2)+c*v*v*(-q*q/x**3+r*r/l**3),p,u,-pi*pi*q/x**(2*a)+c*v*v*q/x**2,-pi*pi*r/l**(2*a)+c*v*v*r/l**2]
    pred=sqrt(a*(a+1)*pi*(J1/xe**(a+2)+J2/(2-xe)**(a+2))/M);T=3*2*pi/pred
    ts=np.linspace(0,T,6001);s=solve_ivp(rhs,(0,T),z0,t_eval=ts,method='DOP853',rtol=1e-9,atol=1e-11);assert s.success
    x,P,q,r,p,u=s.y;l=2-x;m=M+c*(q*q/x**2+r*r/l**2);H=.5*(p*p+u*u+pi*pi*q*q/x**(2*a)+pi*pi*r*r/l**(2*a)+P*P/m);err=max(abs(H/H[0]-1));assert err<1e-6
    z=np.mean(x[ts>T/3]);print(J1,J2,seed,a,'pred',xe/(2-xe),'mean',z/(2-z),'drift',err,flush=True)
for J in [(.06,.06),(.12,.03),(.03,.12),(.05,.08)]:test(*J)
for seed in [1,2,3]:test(.08,.04,seed)
for a in [.5,2.]:test(.08,.04,a=a)
~~~

## Manager handoff / RESUME HERE

No user-facing notification recommended: classical pressure balance and scope-limited obstruction, not a decisive fundamental falsification. Audit force signs, stationary pressure matching and dimensional stiffness. The isolated reflecting-junction mechanism retains independent actions and cannot alone select a universal ratio; retire as direct golden-ladder generator, not as a universal no-go. Next: genuinely transmissive reciprocal junction with internal elastic coordinate and wave energy exchange, check whether a symmetry-protected stationary ratio or stable collective resonance emerges when separate adiabatic actions are broken. Use independently calibrated positive material parameters, compare zero-transmission and symmetric controls; do not prescribe Fibonacci ratios. No alteration of board, old archive, gates, schedules or protected workflows.
