# PA120 — independent audit of moving-gate port orders and directional transient response
2026-12-06 | REVIEW + scoped THEOREM | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

Preflight: AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 7f4372a3140d80bc64dda9466261c4d0580c8aac (M120; I108, M83/M84 reciprocity and M119 also located). Cathedral CI 6de4408c, 18:33:22Z, run 47683651225, predates this work. PA119 commit 87c474b0600f288385dfbf7d34737676dc8715e5 fetched. Conversation recovery confirms I108 already established endpoint-reversed tangent reciprocity; PA108 was different. Full historical and auxiliary retrieval incomplete; no novelty priority claim. This is an audit and new scoped local coefficient, not a rediscovery of I108. User's dedicated assignment overrides Cathedral queue; no changes to other files, physical gates, registry, workflows, board or schedules.

## M120: ACCEPT scoped derivatives and fixed-interval estimate
For a smooth initial trajectory segment with x_e !=0, K(t)=mass-normalized full Hessian of the Hamiltonian in M120. Set mass-normalized displacement z=(a,M^(1/2)g), E=(e,0), e=1/sqrt(n), and R=(h/||h||,0). Then z''=-K z, z(0)=0,z'(0)=E. K(t)E=(De,0)=U independent of time, since L e=0, C^T e=0; all K derivatives of positive order annihilate E. Thus z'''=-U, z''''=0, z^(5)=K0 U at 0. Since E^T K=U^T, y''=-U^T z, giving y'''=-E^T U, y^(5)=U^T U, y^(7)=-U^T K0 U=-e^T D^3 e-(De)^T L De. Even derivatives through 6 vanish. R^T K0 U yields the stated fifth-order differential difference. Open reference means all k=0 on initial smooth segment, not merely zero observed stiffness. Signs and factorials in M120 correct. No sign claim at later times. These Taylor statements require fixed epsilon and sufficiently smooth trajectories; finite-time near-epsilon-zero estimates are separate. On a common smooth compact interval with bounded K and bounded initial base data uniformly in epsilon, projected internal first-order system has uniformly bounded propagator by Gronwall. Its zero-initial-state forcing is O(epsilon)y, y is bounded by the full propagator, so b,g=O(epsilon); plugging back yields y-sin(t)=O(epsilon^2). At switching the ordinary smooth-flow proof needs replacement; no arbitrary all-time claim. Single contrast measures only one quadratic form, not the graph.

## Extension: the first directional contrast of calibrated ports directly measures weighted contact velocity
Let S(t) be the mass-normalized velocity-kick response matrix, S''=-K(t)S, S(0)=0,S'(0)=I. K(t)=K(t)^T but S need not be symmetric. Write K_j=K^(j)(0). Direct Leibniz recurrence gives S3=-K0, S4=-2K1, S5=K0^2-3K2, S6=2K0 K1+4K1 K0-4K3, where S_j is the jth derivative at zero. Hence S6-S6^T=2[K1,K0]. The lower orders are symmetric. Because K_j E=0 for j>0, the measured difference (differential receiver, common source) minus (common receiver, differential source) is
  R^T(S-S^T)E = 2 epsilon t^6/(6! sqrt(n)||h||) * sum_e k'_e(0)(h_i-h_j)^2 + O(t^7).
Here k'_e=2 max(x_e,0) xdot_e at nonzero x. It is the weighted rate of the contact stiffness, not topology, an arithmetic spectrum, irreversible transport or violation of microscopic reciprocity. If all contacts are stationary at zero time, the sixth-order coefficient vanishes, not necessarily all higher terms. More generally the seventh derivative antisymmetry is 7[K2,K0] (since S7=-K0^3+3K0K2+10K1^2+10K2K0-5K4). For the two ports this yields coefficient 7 R^T K2 U/7! when the sixth-order one vanishes. No experiment here for that seventh-order term. The time variable is in M120 reference units sqrt(m/k0); restoring dimensions uses physical mass-normalized Hessian of dimension time^-2 and its derivative time^-3, so t^6 K1 K0 has units time, as required for displacement response per velocity kick.

I108 already establishes exact reciprocity under reversing the complete endpoint momenta. For canonical mass-normalized flow derivative F=[[A,S],[C,D]], symplecticity gives F^-1=[[D^T,-S^T],[-C^T,A^T]]. Reversal conjugates F^-1 by diag(I,-I), giving velocity block S^T. This validates the proper control, not a new reciprocity theorem. Merely negating initial gate velocity is not a full endpoint reversal; only the leading local coefficient changes sign under that operation. A nonzero same-preparation directional response can therefore arise in a conservative time-reversal invariant system without arithmetic selection, prescribed modulation, or gyroscopic forces.

Physical test: independently calibrate onsite contrast h, gate position/velocity, and two normalized port force patterns e,r. Prepare identical base trajectories; small initial impulses in each port (separate runs), measure swapped receiver responses and compare their difference against t^6 times measured weighted contact velocity. Reverse all endpoint velocities and repeat the transposed experiment, including gate velocities and oscillator velocities. Equal onsite or fully open contacts are null controls. Finite kicks and measurement noise need a separate calibration; this run uses exact tangent equations numerically.

## Executed local certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pa120.py, exit 0. 36 forward and 36 independently reversed base+tangent integrations (n=6,10; flat, inverse-index, seeded random contrast and inertia; two gate speed signs at epsilon=.4, DOP853 and refined RK45; equal onsite and open controls). Four measured forward times .12,.2,.3,.4; reversed at .4. All programmed assertions passed. Ratio of measured to predicted leading t^6 term at .12: .9755191301863542 to 1.0151771512619303. Max base relative energy discrepancy 5.70293992e-14, reverse-transpose discrepancy 1.16573418e-15, base endpoint reversal discrepancy 3.53606033e-14, independent solver directional difference 2.454633718507182e-16, null-control directional difference 6.678685382510707e-17. No contact sign change at measured times; continuous smooth interval is assumption, not proved by sampling. Controls and constitutive model selected by investigator, no fitted constants, no prime/zeta input. No direct finite-kick test, noise study, CI replay or laboratory validation.

Exact executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import factorial

def run(n,kind,eps,speed,open_,method='DOP853',step=.01):
    rng=np.random.default_rng(120+n)
    h={'flat':(-1.)**np.arange(n),'power':1/(1+np.arange(n)),'random':rng.uniform(-1,1,n)}[kind];h-=h.mean();h/=np.max(abs(h))
    mass={'flat':np.ones(n),'power':np.sqrt(1+np.arange(n)),'random':rng.uniform(.5,2,n)}[kind]
    D=1+eps*h;B=np.eye(n)-np.roll(np.eye(n),1,axis=0);e=np.ones(n)/np.sqrt(n);r=h/np.linalg.norm(h)
    ports=np.stack([np.r_[e,np.zeros(n)],np.r_[r,np.zeros(n)]],axis=1)
    q0=.12*np.sin(2*np.pi*np.arange(n)/n);v0=.25*(-1.)**np.arange(n);x0=np.full(n,-1. if open_ else 1.);p0=speed*np.linspace(.8,1.2,n)
    base=np.r_[q0,x0,v0,p0];m=np.r_[np.ones(n),mass];ts=np.array([.12,.2,.3,.4]);
    def f(t,z):
        y,v=z[:2*n],z[2*n:4*n];q,x=y[:n],y[n:];w=np.maximum(x,0);d=B.T@q
        force=np.r_[-D*q-B@(w*w*d),(-x*(x*x-1)-w*d*d)]
        a,b=z[4*n:8*n].reshape(2*n,2),z[8*n:].reshape(2*n,2);u,g=a[:n],a[n:];du=B.T@u
        Ft=np.vstack([-D[:,None]*u-B@((w*w)[:,None]*du+(2*w*d)[:,None]*g),-(3*x*x-1+(x>0)*d*d)[:,None]*g-(2*w*d)[:,None]*du]);return np.r_[v,force/m,b.ravel(),(Ft/m[:,None]).ravel()]
    def solve(z,t,ev):
        init=np.r_[z,np.zeros(4*n),(ports/m[:,None]).ravel()];sol=solve_ivp(f,(0,t),init,t_eval=ev,rtol=2e-12,atol=2e-14,method=method,max_step=step);assert sol.success;return sol.y.T
    z=solve(base,ts[-1],ts); mat=np.array([ports.T@a[4*n:8*n].reshape(2*n,2) for a in z]);
    rev=z[-1,:4*n].copy();rev[2*n:]*=-1;zr=solve(rev,ts[-1],[ts[-1]])[0];matr=ports.T@zr[4*n:8*n].reshape(2*n,2)
    def H(z):
        q,x,v,p=z[:4*n].reshape(4,n);return .5*np.sum(v*v+D*q*q+mass*p*p+np.maximum(x,0)**2*(B.T@q)**2)+.25*np.sum((x*x-1)**2)
    E=H(base);energy=max(abs(H(a)-E)/E for a in z);rr=np.max(abs(matr-mat[-1].T));back=np.max(abs(zr[:4*n]-np.r_[base[:2*n],-base[2*n:]]));
    assert np.all(z[:,n:2*n]*x0>0)
    pred=2*eps*np.sum(2*np.maximum(x0,0)*p0*(B.T@h)**2)/(np.sqrt(n)*np.linalg.norm(h));delta=mat[:,1,0]-mat[:,0,1]
    return delta,pred,energy,rr,back

def cert():
    errors=[];rat=[];con=[];ref=[]
    for n in [6,10]:
      for kind in ['flat','power','random']:
        for speed in [.3,-.3]:
          a,p,*err=run(n,kind,.4,speed,False);b,_,*er2=run(n,kind,.4,speed,False,'RK45',.005);errors.extend([err,er2]);ref.append(np.max(abs(a-b)));ratio=a[0]*factorial(6)/(p*.12**6);rat.append(ratio);print(n,kind,speed,ratio,a[-1]);assert abs(ratio-1)<.15 and np.sign(a[0])==np.sign(p)
        for eps,speed,op in [(0,.3,False),(.4,.3,True)]:
          a,p,*err=run(n,kind,eps,speed,op);errors.append(err);con.append(np.max(abs(a)));assert p==0 and np.max(abs(a))<1e-12
    print('MAX energy, reversed transpose, base reversal',np.max(errors,axis=0),'solver delta',max(ref),'control',max(con),'ratio',min(rat),max(rat));assert np.max(errors)<1e-10 and max(ref)<1e-11
if __name__=='__main__':cert()
~~~

Manager handoff: accept M120 within fixed smooth intervals; do not interpret transient directionality as physical time asymmetry. I108 already covers reversed reciprocity. Retire receiver-only evidence as a fundamental-law discriminator and follow M120 next assignment to a distinct autonomous scale-generation mechanism. No prime spectrum or fundamental RH physical law established. No notification warranted. RESUME HERE: audit next manager autonomous scale-free recurrence with genuine physical clock, excluding coordinate-change log spectra and preset scale ladders; compare independent material controls. Preserve prior research.
