# PS60 — 2026-12-04 — finite-cut net radiation budget from autonomous charges

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional analytic inequality and scoped simulations; asymptotic scattering, physical identification and arithmetic generation OPEN. Manager independent audit requested. Read AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md, SCATTERING.md, PS58 and PS59 (source commit 64baf1dec74708ada33f5876e9265831b3c03e9e). Dedicated AGENTS.md returned 404. Current chat PS50–59 supplied continuity; full 23 Nov–1 Dec history, unrelated Cathedral state/CI not exhaustively recovered. Previous records unchanged. This is the finite-cut energy AND charge flux extension of PS59, not another remote energy snapshot.

## Exact net flux cap with two independent phase charges

Use exactly PS59's two reciprocal complex chains, positive onsite w_j, springs k_j,l, mediator frequency Omega, g>0, unit masses. Lab fields u_j, q_lab. L_j=Im sum conj(u_j) udot_j; C1=L1-Lq, C2=L2+Lq. Choose any real f1=f, f2=f+Omega with |f_j|<w_j. Rotating fields U_j=e^(-i f_j t)u_j, q=e^(-i Omega t)q_lab, r=|q|. K=H-f1 C1-f2 C2 is conserved, exactly the rotating energy of PS59. There is no external drive or damping.

Cut each guide between sites L-1 and L, L>=1. Define E_Rj as the ordinary lab chain energy on sites l>=L, INCLUDING all internal bonds but EXCLUDING the crossing bond; J_Rj is its corresponding phase charge. The complementary prefix comprises sites 0..L-1 with internal bonds only. Let D_j,L(f_j)>0 be the free-end finite-prefix surface load, the minimum of <s,(Lop_prefix-f_j²)s> with s(0)=1. Its exact recurrence starts at y=w_j²-f_j² at site L-1 then y <- w_j²-f_j²+k y/(k+y) toward site zero. Write Q_L(f)=sqrt(D_1,L D_2,L)/g. D_j,L increases with L (restriction drops nonnegative terms), and converges to infinite load: minimizing prefixes have uniformly bounded l² norms from the positive gap; a subsequence converges coordinatewise and Fatou gives an admissible infinite profile with energy no greater than the limiting loads; the reverse follows by restriction. For constant tails the recurrence converges geometrically, not a numerical assumption.

K decomposes exactly into K_R=sum_j(E_Rj-f_j J_Rj), nonnegative crossing bond energy, and prefix rotating Hamiltonian. The latter is bounded below by the minimum over boundary magnitudes x=|a|,y=|b| of

  (D1 x²+D2 y²)/2 - g r xy + g² x² y²/(2 Omega²)
  >= -Omega² (r-Q_L)_+²/2.

This follows by weighted AM-GM and minimizing over xy>=0, retaining the positive kinetic and remainder energies only strengthens it. Also E_Rj>=w_j |J_Rj| by Cauchy/AM-GM on onsite and velocity energies. Hence the exact finite-cut prediction is

  sum_j (1-|f_j|/w_j) E_Rj <= K_R <= K + Omega² (r-Q_L(f))_+²/2.       (PS60)

All terms use lab energy units (f,w,Omega inverse time, unit masses implicit); f_j J has energy units. The two charges are required in K. No locality approximation or assumption of monochromatic or purely outgoing radiation is used. For initial data supported inside cut, E_Rj(0)=J_Rj(0)=0, and the exact currents through the cut into the remote portion are

  F_j=k_j,L-1 (u_j,L-1-u_j,L),
  P_j=Re(conj(udot_j,L) F_j),  I_j=Im(conj(u_j,L) F_j).
  dE_Rj/dt=P_j; dJ_Rj/dt=I_j.

These follow by differentiating the remote Hamiltonian; all internal bond work cancels, as do internal torques. The integral of P_j-f_j I_j is thus bounded by PS60. This is a bound on **net** cumulative flux, not on the sum of positive instantaneous emissions (recrossings can repeat). For general initial tails subtract initial remote energy and charge in the integral. At an outgoing monochromatic uniform-tail wave, u_l=A exp(i omega t-i sign(omega) theta l), omega²=w_j²+4k_j sin²(theta/2), 0<theta<pi, P_j=omega I_j=k_j |omega| sin(theta)|A|²; thus the frequency-weighted budget for an independently demonstrated disjoint outgoing packet decomposition would be sum (1-f_j/omega) E_omega. No such decomposition assumed or measured here.

Near onset, if r-Q_L<=delta and initial K=O(seed²), the total net radiated energy is at most (K+Omega² delta²/2)/min_j(1-|f_j|/w_j). This is a quadratic excess-radius budget, not a decay rate, no permanent confinement inference. For f=f_* maximizing the infinite load, Q_L approaches PS58's Q_*. At r<=Q_L only the initial rotating energy is available for net radiation. In the limit of weak seed and small excess radius, this excludes order-one net outgoing energy while the mediator remains close to onset. A uniform-in-time radius bound of order excess above threshold is NOT derived, nor is an asymptotic saturation fraction. The cap is a sufficient upper bound, not claimed sharp; dropping the crossing bond and kinetic terms may lose strength. With C1+C2=0, K is independent of f (K=H-Omega C2), so multiple gap shifts may be used simultaneously to tighten the measured bound; numerical checks below use only f_*.

## Executed experiment

12 autonomous integrations (uniform, finite-prefix power-law and random, each +5% onset at N=192 and refined N=256, +1% at N=192, -5% at N=192). Same PS59 parameter controls and localized seed .001, t=0..110. Integrate four additional real current ledgers independently as part of ODE, not inferred from remote snapshots. Cut L=24, no initial remote field. Measured max absolute difference of integrated current vs remote energy/charge 1.322e-13, max absolute sampled H,C1,C2,K drift 5.187e-13. All cap, lower bound, ledger, conservation and refinement assertions passed. Far-end wave norm <1.60e-29; no observed reflection, not a strict finite propagation proof. Q_L-Q_* rounded to zero in double precision, not claimed exact. Onset optimizer not interval-certified; the analytic inequalities hold for every gap choice, independent of optimizer.

At +5%, N=192: uniform/power/random maximum net remote lab energies .00233300303/.00202052589/.00242956888; rotating energies .00183949716/.00158865926/.00191310180. Max sampled caps .0975369104/.0972760541/.0984443539. Max pointwise cap fractions .0436191/.0377864/.0434782. +1% max remote lab energy 2.7693e-6/1.3701e-6/1.9046e-6; subcritical 2.7304e-6/1.3980e-6/1.9394e-6. +1% cases have not reached comparable nonlinear amplitudes by t=110: do not infer radiation scaling from these time-window comparisons. Subcritical controls are not total-energy matched. No frequency-resolved measurement, no positive-only flux bound, no asymptotic outgoing decomposition or laboratory test. All results in dimensionless model units; no fitted/arithmetic frequencies. Elastic lattice not a native hyperbolic continuum; no claim of physical novelty or fundamental RH-specific result.

Reproduction (executed local /tmp/ps60.py, OPENBLAS_NUM_THREADS=1 python /tmp/ps60.py; no CI replay):
~~~python
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import solve_ivp
w=np.array([2.,3.]); k=np.array([3.,4.]); Om=1.5; g=2.; M=12; L=24
rand=np.random.default_rng(541204).uniform(.75,1.25,(2,M))
def bonds(name):
    f=np.ones((2,M))
    if name=='power': f[:]=(1+np.arange(M)/5)**(-.4)
    if name=='random': f[:]=rand
    return k[:,None]*f
def load(f,b,finite=False):
    z=w*w-f*f
    y=z.copy() if finite else (z+np.sqrt(z*z+4*k*z))/2
    for j in range(b.shape[1]-1,-1,-1): y=z+b[:,j]*y/(b[:,j]+y)
    return y
def run(name,rel,N,seed=.001,T=110,tol=1e-9):
    b=bonds(name); opt=minimize_scalar(lambda x:-np.prod(load(np.array([x,x+Om]),b)),bounds=(-2+1e-10,1.5-1e-10),method='bounded',options={'xatol':1e-13}); f=np.array([opt.x,opt.x+Om]); D=load(f,b); Qs=np.sqrt(np.prod(D))/g; Q=Qs*(1+rel)
    spr=np.c_[b,np.broadcast_to(k[:,None],(2,N-1-M))]; DL=load(f,spr[:,:L-1],True); QL=np.sqrt(np.prod(DL))/g
    eta=1-np.abs(f)/w
    u=np.zeros((2,N),complex); u[0,0]=seed; v=np.zeros_like(u); z=np.r_[u.ravel(),v.ravel(),Q+0j,0j,np.zeros(4,complex)]
    def unpack(z):return z[:2*N].reshape(2,N),z[2*N:4*N].reshape(2,N),z[4*N],z[4*N+1]
    def rhs(t,z):
        u,v,q,p=unpack(z); a,B=u[:,0]; df=np.diff(u); F=-(w*w-f*f)[:,None]*u-2j*f[:,None]*v
        F[:,:-1]+=spr*df; F[:,1:]-=spr*df
        F[0,0]-=g*q.conjugate()*B+g*g/Om**2*abs(B)**2*a; F[1,0]-=g*q*a+g*g/Om**2*abs(a)**2*B
        force=spr[:,L-1]*(u[:,L-1]-u[:,L]); vv=v+1j*f[:,None]*u
        JE=np.real(vv[:,L].conjugate()*force); JJ=np.imag(u[:,L].conjugate()*force)
        return np.r_[v.ravel(),F.ravel(),p,-2j*Om*p-g*a.conjugate()*B,JE,JJ]
    def obs(z):
        u,v,q,p=unpack(z); vv=v+1j*f[:,None]*u; pp=p+1j*Om*q
        E=.5*(np.sum(abs(vv)**2+w[:,None]**2*abs(u)**2)+np.sum(spr*abs(np.diff(u))**2)+abs(pp)**2+Om**2*abs(q+g*u[0,0].conjugate()*u[1,0]/Om**2)**2)
        J=np.imag(np.sum(u.conjugate()*vv,axis=1)); Jq=np.imag(q.conjugate()*pp); C=np.array([J[0]-Jq,J[1]+Jq]); K=E-f@C
        ER=.5*(np.sum(abs(vv[:,L:])**2+w[:,None]**2*abs(u[:,L:])**2,axis=1)+np.sum(spr[:,L:]*abs(np.diff(u[:,L:]))**2,axis=1)); JR=np.imag(np.sum(u[:,L:].conjugate()*vv[:,L:],axis=1))
        return np.r_[E,C,K,abs(q),ER,JR,z[-4:].real,np.linalg.norm(u[:,-8:])]
    ts=np.linspace(0,T,551); sol=solve_ivp(rhs,(0,T),z,t_eval=ts,rtol=tol,atol=tol*1e-5,max_step=.14,method='DOP853'); assert sol.success
    o=np.array([obs(a) for a in sol.y.T]); drift=np.max(abs(o[:,:4]-o[0,:4])); ledger=np.max(abs(o[:,5:9]-o[:,9:13])); kr=o[:,5:7].sum(axis=1)-o[:,7:9]@f; budget=o[0,3]+.5*Om**2*np.maximum(o[:,4]-QL,0)**2
    assert drift<1e-7 and ledger<1e-7
    assert np.min(kr-o[:,5:7]@eta)>-1e-9 and np.min(budget-kr)>-1e-8
    ratio=np.max(kr/budget); er=o[:,5:7].sum(axis=1)
    print(name,rel,N,'QL-Qs',QL-Qs,'maxER',er.max(),'maxKR',kr.max(),'maxCap',budget.max(),'maxRatio',ratio,'finalER',er[-1],'minR/Qs',min(o[:,4])/Qs,'drift',drift,'ledger',ledger,'tail',max(o[:,-1]),flush=True)
    return o
if __name__=='__main__':
    for name in ['base','power','random']:
        a=run(name,.05,192); b=run(name,.05,256,tol=1e-11); assert np.max(abs(a[:,4:13]-b[:,4:13]))<2e-6
        run(name,.01,192,T=110); run(name,-.05,192,T=110)
~~~

Physical prediction: independently calibrate prefix surface impedance and onsite gaps, prepare a mediator and a local disturbance with known H,C1,C2. Measure both force-velocity and force-phase flux at the finite cut, alongside mediator radius. Violation of PS60 with error bars below the gap falsifies this particular isolated reciprocal Hamiltonian (or reveals unaccounted forcing/torque/loss). Repeat with matched H,C1,C2 where feasible; separate incoming from outgoing to address total emitted energy rather than net. No prime or zeta frequencies inserted; generic conservation law not evidence that RH is fundamental.

RESUME HERE: determine an autonomous **uniform radius upper cap near onset** using both independent charges and the nonlinear energy. If successful combine it with PS60 for a true time-uniform quadratic radiation budget. Alternatively establish why no such cap follows by constructing an accessible energy-charge-matched state with large r. Manager audit requested of finite-prefix inequality and flux signs; P1/G1 remain OPEN. No user notification.
