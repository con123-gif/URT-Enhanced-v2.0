# C107 — local scale-free elastic strain generates logarithmic waves on autonomous expansion
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (model-specific analytic linearization and finite nonlinear simulation; physical constitutive law and arithmetic identification OPEN).
Manager handoff: constructive model bypasses C105–C106 fixed localized mediator assumptions, but uses a deliberately scale-free shear constitutive law and an initially expanding neutral elastic body. Do not promote it to a universal physical law, an RH proof, or a demonstrated material. No routine user notification.

Preflight: AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, RH BOARD 511cd52f; direct C106 readback at 92d6c62dfa6909fcc6a1ee3fd7e8f2fd53a88a07. C103–C104 found angular log oscillations in few-body shape potentials with imposed scale invariance; C105 fixed planar electromagnetic charges have divergent separation energy; C106 fixed neutral local loads lose cross stiffness as t^-2. C106 points to M65 expanding continuum and M80 compact free wave tail; their complete text not independently reread here. Recent manager M102 is mobile junction recoil, I102 nonlinear pump depletion. Commit searches for homothetic, conformal strain, scale invariant elastic, triangular shape returned no hits; not exhaustive code/literature searches. Separate user-directed physics lane; no changes to Cathedral queue, old notes, workflows or schedules.

Physical hypothesis: an expanding neutral material with local shear energy that depends only on shape, not size, can support log-clock oscillations and constant physical small-signal wave speed without a nonlocal angle potential, external pumping or divergent energy. Test free finite triangular membrane. No primes, zeta amplitudes or critical-line input.

Take material coordinate a (length), physical position x(a,t), deformation gradient F=dx/da, J=det F>0, reference density rho0 (mass/area), shear energy per reference area
 W_p(F)=mu/2 J^(p/2) (tr(F^T F)/J-2).
mu has units energy/area. p=0 is the shape-only hypothesis; p=-1,+0.3 are generic scaling controls. W>=0 since tr(F^T F)-2J=(F11-F22)^2+(F12+F21)^2. Energy is objective, translation invariant, local and nonnegative. This is not ordinary positive bulk-modulus elasticity: every conformal F has zero energy. Free boundary, no external force. Lagrangian L=integral [rho0 |x_t|²/2-W_p(F)] da. The Euler-Lagrange PDE is rho0 x_tt=Div_a(dW/dF). Free traction boundary. Time, translation and rotation symmetries give conserved total energy, linear and angular momentum. x=R(t)a, R=1+v t, v>0, is an exact free solution with zero strain energy, zero stress, constant velocity for each material point and finite kinetic energy on bounded domain. v has inverse time units. No imposed external expansion after initial condition. A finite-element version with piecewise affine triangles, constant nodal masses and energy sum A_j W_j is an autonomous mechanical Hamiltonian with the same invariances and exact background.

Linearize F=R I+grad u. W_p to quadratic order is mu/2 R^(p-2) [(u_1,1-u_2,2)^2+(u_1,2+u_2,1)^2]. Interior PDE for uniform mu is rho0 u_tt=mu R^(p-2) Delta_a u; mixed derivative terms cancel (boundary terms matter for free modes). Local material-frame characteristic speed in a coordinates is sqrt(mu/rho0) R^(p/2-1); relative physical speed at background equals sqrt(mu/rho0) R^(p/2), constant for p=0. This is linear continuum causality, not relativistic causality or a proof of a strict cone for the discrete mesh or general nonlinear dynamics. Material with zero bulk stiffness is unusual and conformal degeneracy can be infinite-dimensional in continuum with free boundary; the mesh has only four null modes (two translations, rotation, dilation). No continuum convergence or nonlinear PDE well-posedness claim.

For a free finite mesh normal mode with reference eigenfrequency squared lambda>0 (unit masses in replay), physical perturbation q obeys q_tt+lambda R^(p-2) q=0. Use tau=ln R and relative shape z=q/R. Exact linear equation z''+z'+(lambda/v²) exp(p tau) z=0. For p=0 g=lambda/v², z=e^(-tau/2) times oscillations of log frequency sqrt(g-1/4) iff g>1/4. g=1/4 repeated root, g<1/4 real exponents. Physical perturbation q can grow while relative strain decays; this is not a physical dissipation law, nor a universal critical energy. Expansion rate and material eigenfrequency determine g. Positive p sweeps to larger log frequency, negative p to smaller; disconnected p-independent zero stiffness yields constant z when initialized z'=0. For p=0 supercritical linear modes predict zero-crossing separations Delta ln R=pi/sqrt(g-1/4), equivalently a geometric ratio of successive radii, not an arithmetic spectrum. This can be tested against generic scaling controls in a freely expanding engineered sheet with measured small shear stiffness and nearly zero bulk stiffness. In a real experiment losses, residual bulk modulus and boundary reflections may dominate.

Nonlinear finite-element equations: U_p(R y)=R^p U_p(y) and grad_x U_p=R^(p-1) grad_y U_p. Thus unit-mass exact nonlinear coordinate transformation x=R y gives y''+y'=-exp(p tau) grad_y U_p/v². The logarithmic integration coordinate is a change of variables, not physical damping. Physical velocity v(y+y'), physical energy E=v²||y+y'||²/2+R^p U_p(y). Physical angular momentum sum R y cross v(y+y'), linear momentum sum v(y+y'). No externally supplied force. Direct physical-time integration independently checks coordinate transformation using original force. Constitutive choice p=0 builds scale-invariance, not the discriminant or log solution; cannot claim that the constitutive law itself emerged.

Executed in local Python/SciPy sandbox: 24 primary nonlinear integrations and 24 tighter tolerance repeats (four stiffness profiles, including three seeded random profiles, six g,p cases). 48 linear reference integrations, analytic p=0 solution comparisons, independent Hessian directional differences, 8 larger-amplitude nonlinear checks, one direct physical-time check and one disconnected control; direct check also reran one reference nonlinear trajectory. 501 samples per main run across tau=0..10, R from 1 to exp(10); amplitude 1e-4. Max absolute normalized modal deviation from linear reference 3.066826096705111e-05; total-energy relative discrepancy 9.12591558767509e-16 (total energy dominated by expansion, NOT a separately resolved perturbative energy bound); angular momentum discrepancy normalized to initial characteristic scale 1.4855021870520677e-12; linear momentum discrepancy normalized to v 1.6929401756354955e-15; maximum normalized modal tolerance-refinement discrepancy 3.142492377428141e-09. Direct physical-time check up to tau=5 gives normalized modal difference 5.582760420619337e-09. Halving larger amplitudes 1e-3 to 5e-4 reduced modal error by ratios [1.9858292785739882,1.9847912859064352,1.9844836736026565,1.984293858229834] at g=[.1,.25,.7,4]. Disconnected shape maximum error 1.27675647831893e-15. All assertions passed. Uniform profile rows (g,p,zero crossings,z at tau=10): (.1,0,0,.37111936528360356),(.25,0,0,.04042784061290526),(.7,0,2,.008209304845000412),(4,0,6,.00672021094203322),(4,-1,1,-.3977689069376501),(4,.3,15,-.0008462616024702152). Finite-time counts not asymptotic frequency measurements. No physical experiment, independent CI, or rigorous numerical interval enclosures. Model mesh, weights, scaling exponents, expansion speeds, amplitude, time window and tolerances investigator-selected; g test values selected to straddle analytic threshold. Not a parameter-free result. No evidence of arithmetic statistics or universal RH physics. Existing known linear wave mechanics and Euler equation, no claim of literature novelty.

Next: independent manager audit of whether local scale-free constitutive response can emerge from an ordinary positive bulk stiffness material plus conserved internal variable; otherwise the mechanism is just a model-specific explanation. Check continuum null-mode degeneracy and stability before increasing mesh size. Do not do further static g scans.

Replay: save following as c107.py and run with Python 3, NumPy, SciPy.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
import json
rng=np.random.default_rng(1071206)
X=np.vstack(([0.,0.],np.c_[np.cos(np.arange(6)*np.pi/3),np.sin(np.arange(6)*np.pi/3)]))
tri=np.array([[0,i+1,(i+1)%6+1] for i in range(6)])
D=np.stack([(X[t[1:]]-X[t[0]]).T for t in tri]); B=np.linalg.inv(D); area=np.linalg.det(D)/2
def calc(y,k,p):
    Y=y.reshape(-1,2); F=np.stack([(Y[t[1:]]-Y[t[0]]).T for t in tri])@B
    J=np.linalg.det(F); S=np.sum(F*F,axis=(1,2)); assert np.all(J>0)
    w=k*area/2*J**(p/2); q=S/J-2
    q=((F[:,0,0]-F[:,1,1])**2+(F[:,0,1]+F[:,1,0])**2)/J
    U=np.sum(w*q)
    a=F[:,0,0]-F[:,1,1]; b=F[:,0,1]+F[:,1,0]
    Q=np.stack([a,b,b,-a],axis=1).reshape(-1,2,2)
    invT=np.linalg.inv(F).transpose(0,2,1)
    P=w[:,None,None]*(2*Q/J[:,None,None]+((p/2-1)*q)[:,None,None]*invT)
    H=P@B.transpose(0,2,1); grad=np.zeros_like(Y)
    for j,t in enumerate(tri):
        grad[t[1]]+=H[j,:,0];grad[t[2]]+=H[j,:,1];grad[t[0]]-=H[j].sum(axis=1)
    return U,grad.ravel()
def hessian(k):
    L=[]
    for j,t in enumerate(tri):
        row=[]
        for d in np.eye(X.size):
            V=d.reshape(-1,2); A=(V[t[1:]]-V[t[0]]).T@B[j]
            row.append([A[0,0]-A[1,1],A[0,1]+A[1,0]])
        L.append(np.array(row).T*np.sqrt(k[j]*area[j]))
    L=np.concatenate(L);return L.T@L
def run(k,g,p,eps,rtol):
    lam,V=eigh(hessian(k)); positive=np.where(lam>1e-8)[0]; idx=positive[len(positive)//2]; l=lam[idx]; e=V[:,idx]; v=np.sqrt(l/g)
    tau=np.linspace(0,10,501); n=X.size; x=X.ravel(); init=np.r_[x+eps*e,np.zeros(n)]
    def rhs(s,z):
        _,grad=calc(z[:n],k,p);return np.r_[z[n:],-z[n:]-np.exp(p*s)*grad/v**2]
    sol=solve_ivp(rhs,(0,tau[-1]),init,t_eval=tau,rtol=rtol,atol=rtol*.01,method='DOP853');assert sol.success
    y,dy=sol.y[:n].T,sol.y[n:].T; z=(y-x)@e/eps; dz=dy@e/eps
    def linear(s,z):return [z[1],-z[1]-g*np.exp(p*s)*z[0]]
    ref=solve_ivp(linear,(0,tau[-1]),[1.,0.],t_eval=tau,rtol=1e-12,atol=1e-14,method='DOP853').y[0]
    if p==0:
        a=g-.25
        if a>0:
            w=np.sqrt(a); exact=np.exp(-tau/2)*(np.cos(w*tau)+np.sin(w*tau)/(2*w))
        elif a<0:
            w=np.sqrt(-a);exact=np.exp(-tau/2)*(np.cosh(w*tau)+np.sinh(w*tau)/(2*w))
        else:exact=np.exp(-tau/2)*(1+tau/2)
        assert np.max(abs(exact-ref))<1e-10
    E=[];J=[];P=[]
    for s,a,b in zip(tau,y,dy):
        U,_=calc(a,k,p); vel=v*(a+b).reshape(-1,2); pos=np.exp(s)*a.reshape(-1,2)
        E.append(.5*np.sum(vel**2)+np.exp(p*s)*U); J.append(np.sum(pos[:,0]*vel[:,1]-pos[:,1]*vel[:,0])); P.append(vel.sum(axis=0))
    errE=np.max(abs(np.array(E)-E[0]))/E[0];errJ=np.max(abs(np.array(J)-J[0]))/(v*np.sum(X**2));errP=np.max(abs(np.array(P)-P[0]))/v
    return dict(g=g,p=p,eps=eps,lambda_=l,v=v,null=int(np.sum(lam<1e-8)),error=float(np.max(abs(z-ref))),energy=float(errE),angular=float(errJ),momentum=float(errP),crossings=int(np.sum(z[:-1]*z[1:]<0)),end=float(z[-1]),z=z)
def main():
    profiles=[np.ones(6),*np.exp(rng.uniform(-.7,.7,(3,6)))]
    rows=[]; refs=[]
    for k in profiles:
        H=hessian(k);u=rng.normal(size=X.size);e=1e-6
        _,gp=calc(X.ravel()+e*u,k,0);_,gm=calc(X.ravel()-e*u,k,0)
        assert np.linalg.norm((gp-gm)/(2*e)-H@u)/np.linalg.norm(H@u)<1e-8
        for g,p in [(0.1,0),(.25,0),(.7,0),(4,0),(4,-1),(4,.3)]:
            a=run(k,g,p,1e-4,2e-12);b=run(k,g,p,1e-4,2e-13)
            refs.append(float(np.max(abs(a.pop('z')-b.pop('z')))));rows.append(a)
    summary={k: max(r[k] for r in rows) for k in ('error','energy','angular','momentum')};summary['refinement']=max(refs)
    print(json.dumps(dict(summary=summary,rows=rows,profiles=[p.tolist() for p in profiles]),indent=2));assert summary['error']<.001 and summary['energy']<1e-9 and summary['angular']<1e-7 and summary['momentum']<1e-9 and summary['refinement']<1e-5
if __name__=='__main__':main()
~~~
Independent physical-time and amplitude check (save as c107_extra.py):
~~~python
from c107 import *
k=np.ones(6);g=4.;p=0.;eps=1e-4
lam,V=eigh(hessian(k));l=lam[np.where(lam>1e-8)[0][len(np.where(lam>1e-8)[0])//2]];e=V[:,np.argmin(abs(lam-l))];v=np.sqrt(l/g);n=X.size;x=X.ravel()
idx=np.where(lam>1e-8)[0][len(np.where(lam>1e-8)[0])//2];e=V[:,idx]
s=np.linspace(0,5,251);t=np.expm1(s)/v;xx=x+eps*e
z0=np.r_[xx,v*xx]
def rhs(t,z):return np.r_[z[n:],-calc(z[:n],k,p)[1]]
a=solve_ivp(rhs,(0,t[-1]),z0,t_eval=t,rtol=2e-12,atol=2e-14,method='DOP853');assert a.success
obs=((a.y[:n].T/np.exp(s[:,None])-x)@e)/eps
b=run(k,g,p,eps,2e-13);err=np.max(abs(obs-b['z'][:251]));print('direct physical time error',err);assert err<1e-6
for g0 in [.1,.25,.7,4]:
    a=run(k,g0,0,1e-3,2e-12);b=run(k,g0,0,5e-4,2e-12);print('amp',g0,a['error'],b['error'],a['error']/b['error']);assert a['error']/b['error']>1.6
zero=solve_ivp(lambda t,z:np.r_[z[n:],np.zeros(n)],(0,t[-1]),z0,t_eval=t,rtol=2e-12,atol=2e-14,method='DOP853');err0=np.max(abs(zero.y[:n].T/np.exp(s[:,None])-xx));print('disconnected shape error',err0);assert err0<1e-12
~~~
