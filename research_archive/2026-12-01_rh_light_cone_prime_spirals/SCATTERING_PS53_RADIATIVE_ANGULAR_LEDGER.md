# PS53 — 2026-12-04 — radiative angular-momentum ledger for a reciprocal difference-harmonic receiver

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite-model conservation and measured finite-time counterexample. P1/G1 OPEN. Manager audit requested; no user notification. Preflight AGENTS.md, continuity protocol blob 61459cfd, BOARD.md blob 4a949ad8 (M59), SCATTERING.md 9a87e999, PS52 source commit b72cbfb588220a3ff8a96ae22a42cdba17b5e467 read on current branch. PS52 established weak-field native disk traction and sign reversal; do not promote that to a full open continuum model. Historical discussions and unrelated Cathedral queues/CI not exhaustively retrieved, as this is the separate redirected project. No external novelty claim.

## Model and exact prediction

Follow PS52's requested outgoing-flux test. Independently select a conservative two-channel elastic chain, not a prescribed moving deformation. Complex u_j(x) represents two real transverse angular coordinates with charge j=m,n; q is a mechanical difference-harmonic coordinate of charge h=n-m. Unit masses, dimensionless time t0, energy E0, coordinate unit ell (physical mass E0 t0²/ell², spring E0/ell², g E0/ell³); J unit E0 t0. Sites x=0,...,N-1, positive onsite squared frequencies w_j² and positive bond springs k_j,x. q and coupling are localized at x=0. The potential is positive by construction:

H = sum_j,x (|udot|²+w_j²|u|²)/2 + sum_j,x k|u(x+1)-u(x)|²/2 + (|qdot|²+Omega²|q+g conj(a)b/Omega²|²)/2,

where a=u_m(0), b=u_n(0). Expanding the square gives g Re(conj(q)conj(a)b), plus a positive quartic that stabilizes the ideal finite model. This is a chosen constitutive law, not a calibrated membrane or an ab initio hyperbolic metric. Its leading coupling is the rotationally allowed PS52 difference interaction. Frequencies, spring strengths and g are model inputs selected independently of zeta; no fitted parameters or arithmetic spectrum.

Canonical real-coordinate equations give the usual chain force, plus
a_ddot contribution = -g conj(q)b - (g²/Omega²)|b|² a,
b_ddot contribution = -g q a - (g²/Omega²)|a|² b,
q_ddot = -Omega² q - g conj(a)b.
H conserved exactly. Under u_j -> exp(i j theta)u_j, q -> exp(i h theta)q, J = m L_m+n L_n+h L_q conserved, L_j=sum_x Im(conj(u_j)udot_j), L_q=Im(conj(q)qdot). In fact this triad has two phase symmetries; with S=g Im(conj(q)conj(a)b), direct differentiation yields
L_m'=-S, L_n'=+S, L_q'=-S.
Thus L_m-L_q and L_n+L_q are separately conserved for the entire chain with fixed or free end and no symmetry-breaking boundary force. This identity is exact and independent of frequency ordering or material profile. No separate conservation of each angular momentum. A co-rotating launch with q=qdot=0 and a=A/w_m, adot=iA, b=A/w_n, bdot=iA gives J_q(t)=h g² |a(0)b(0)|²(w_n-w_m)t^4/12+O(t^5) by Taylor expansion of q. Reversing the ordering reverses the leading torque; this prediction is local, not an assertion about its sign forever.

## Correct outgoing flux accounting

For a cut between L-1 and L, let E_R include onsite+kinetic energy to the right, complete bonds wholly on the right and HALF of the cut-bond energy. Let J_R include the right-site angular momenta. Exact flux from left to right in each channel is

F_E = k/2 Re(conj(v_L+v_(L-1)) (u_(L-1)-u_L)),
F_J = j k Im(conj(u_L) u_(L-1)).

These follow directly by differentiating E_R and J_R and canceling internal bond terms. No absorber or external damping. With initial field left of cut, integrated flux equals the right inventory as long as there is no external far-end flux; it is signed NET flux, not an exclusively outgoing asymptotic scattering coefficient.

Crucial distinction: compare a coupled trajectory to an uncoupled g=0 trajectory with identical initial wave positions/velocities. Both have identical initial J and zero initial q. Denote the difference by Delta. Exact conservation implies

Delta J_R + Delta J_near + J_q = 0.

Therefore the radiated angular momentum change alone is NOT generally the compensating angular momentum: the near-field change also matters, and neither flux sign follows from the sign of J_q. This is a falsifiable finite-time prediction of localized mixing. For complete emptying of all near wave channels, the opposite-sign net change follows only under that additional condition; no asymptotic emptying theorem is claimed. Note that the g-off control has slightly smaller total initial energy because the stabilization term is absent; initial wave field and J are matched exactly, but total H is not. The discrepancy 1.8432e-6 is reported explicitly, not fitted away.

## Executed certificate (local container Python, single BLAS thread)

N=64 per channel, cut L=5, final time 12, baseline uniform k=3; control k=3(1+x/10)^(-.4) or independently seeded uniform factor in [.75,1.25]. Omega=1, g=.8 or 0, A=.12, w=(2,3) or (3,2); pairs (3,5),(4,6) are charge labels not arithmetic inputs. DOP853, rtol 2e-10, atol 2e-12, max step .025. 12 paired cases =24 integrations, plus two N=80 finer-step coupled integrations and two coarse repeats =28 total. All assertions passed; maximum sampled absolute H drift 4.10e-16, total J drift 5.21e-16, integrated flux vs inventory error 7.98e-17 (rounded upward); far-end amplitude-squared proxy <4e-83, fine N/time-step combined comparison max 6.94e-17. No rigorous bound on far-end return or continuum convergence. At t=.02 measured J_q / leading prediction was .999289 to .999427 across cases.

At t=12, rows below (orders, reversed, profile, Jq, Delta J_R summed, Delta J_near summed, E_R):
3,5,no,base, +8.70988454e-6,+1.86001719e-6,-1.05699018e-5,.02898374389
3,5,no,power,+8.70967340e-6,+2.06935800e-6,-1.07792114e-5,.02817906321
3,5,no,random,+6.66091761e-6,+1.79697471e-6,-8.45789233e-6,.02536500363
3,5,yes,base,-8.70988454e-6,+7.92197870e-6,+7.87905800e-7,.02898374389
3,5,yes,power,-8.70967340e-6,+7.95020019e-6,+7.59473100e-7,.02817906321
3,5,yes,random,-6.31878696e-6,+5.02921501e-6,+1.28957196e-6,.02519059120
4,6,no,base,+8.70988454e-6,+3.08276667e-6,-1.17926512e-5,.02898374389
4,6,no,power,+8.70967340e-6,+3.32180278e-6,-1.20314702e-5,.02817906321
4,6,no,random,+6.66091761e-6,+2.76991763e-6,-9.43083524e-6,.02536500363
4,6,yes,base,-8.70988454e-6,+9.14472816e-6,-4.34843600e-7,.02898374389
4,6,yes,power,-8.70967340e-6,+9.20263739e-6,-4.92963900e-7,.02817906321
4,6,yes,random,-6.31878696e-6,+5.80183407e-6,+5.16952800e-7,.02519059120

All absolute J_R values positive in both channels at final time, even when q counterrotates; relative radiation excess is positive in both frequency orderings, despite opposite Jq. For example baseline 3,5 normal Delta J_R per channel = (+6.38059536,-4.52057817)e-6; reversed = (-2.71234690,+10.6343256)e-6. Thus the near field carries the rest of the compensation, sometimes the dominant part. No claim that emitted packets individually all have positive angular momentum or that the result persists at other cuts/times. Far end is finite and not an open continuum. The equations for the two charge pairs have identical coefficients, so their numerical agreement is an exact label-control check, not independent evidence about primality. Random/power controls actually change springs. Initial onsite fields are not exact traveling axial packets; the launch is a localized rotating excitation. Coupling transfer is small (~1e-5 in J) and no logarithmic spectrum or special arithmetic selection is demonstrated.

## Reproduction code (executed)

~~~python
import numpy as np
from scipy.integrate import solve_ivp

def run(m,n,rev,profile,g,N=64,dt=.025):
    w=np.array([2.0,3.0] if not rev else [3.0,2.0]); Om=1.; h=n-m; orders=np.array([m,n]); L=5
    j=np.arange(N); k=np.ones((2,N-1))*3
    if profile=='power': k*= (1+np.arange(N-1)/10)**(-.4)
    if profile=='random': k*=np.random.default_rng(531204).uniform(.75,1.25,k.shape)
    w2=np.broadcast_to(w[:,None]**2,(2,N))
    A=.12; u=np.zeros((2,N),complex); v=u.copy(); u[:,0]=A/w; v[:,0]=1j*A
    z0=np.r_[u.ravel(),v.ravel(),0j,0j,0j,0j,0j]
    def unpack(z): return z[:2*N].reshape(2,N),z[2*N:4*N].reshape(2,N),z[4*N],z[4*N+1]
    def rhs(t,z):
        u,v,q,p=unpack(z); a,b=u[:,0]; d=np.diff(u); F=-w2*u; F[:,:-1]+=k*d; F[:,1:]-=k*d
        F[0,0]-=g*q.conjugate()*b+g*g/Om**2*abs(b)**2*a
        F[1,0]-=g*q*a+g*g/Om**2*abs(a)**2*b
        qf=-Om**2*q-g*a.conjugate()*b
        eflux=.5*np.sum(k[:,L-1]*np.real((v[:,L]+v[:,L-1]).conj()*(u[:,L-1]-u[:,L])))
        jf=orders*k[:,L-1]*np.imag(u[:,L].conj()*u[:,L-1])
        return np.r_[v.ravel(),F.ravel(),p,qf,eflux,jf]
    def obs(z):
        u,v,q,p=unpack(z); d=np.diff(u); local=.5*(abs(v)**2+w2*abs(u)**2); bond=.5*k*abs(d)**2
        E=local.sum()+bond.sum()+.5*(abs(p)**2+Om**2*abs(q+g/Om**2*u[0,0].conj()*u[1,0])**2)
        J=orders*np.imag((u.conj()*v).sum(axis=1)); Jq=h*np.imag(q.conj()*p)
        ER=local[:,L:].sum()+bond[:,L:].sum()+.5*bond[:,L-1].sum(); JR=orders*np.imag((u[:,L:].conj()*v[:,L:]).sum(axis=1))
        return np.r_[E,J.sum()+Jq,Jq,ER,JR,J]
    ts=np.r_[.02,.04,.08,np.linspace(.1,12,120)]
    sol=solve_ivp(rhs,(0,12),z0,t_eval=ts,rtol=2e-10,atol=2e-12,max_step=dt,method='DOP853');assert sol.success
    O=np.array([obs(z) for z in sol.y.T]); ini=obs(z0); ledger=sol.y[-3:].real.T; err=np.max(abs(O[:,:2]-ini[:2]),axis=0); fluxerr=np.max(abs(ledger-O[:,3:6]))
    pred=h*g*g*(A/w[0])**2*(A/w[1])**2*(w[1]-w[0])/12
    ratio=O[0,2]/(.02**4*pred) if g else 0
    assert max(err)<1e-8 and fluxerr<1e-8 and (not g or abs(ratio-1)<.02)
    tail=max(np.sum(abs(z[2*N-5:2*N])**2+abs(z[4*N-5:4*N])**2)+np.sum(abs(z[N-5:N])**2+abs(z[3*N-5:3*N])**2) for z in sol.y.T)
    assert tail<1e-10
    return np.r_[O[-1],ratio,err,fluxerr,tail],O,ini
if __name__=='__main__':
 for m,n in [(3,5),(4,6)]:
  for rev in [False,True]:
   for profile in ['base','power','random']:
    a,O,ini=run(m,n,rev,profile,.8); b,B,base=run(m,n,rev,profile,0)
    delta=a[4:6]-b[4:6]; near=(a[6:8]-a[4:6])-(b[6:8]-b[4:6]); assert abs(delta.sum()+near.sum()+a[2])<1e-8
    print(m,n,rev,profile,'Jq',a[2],'Jout',a[4:6],'dJout',delta,'dJnear',near,'Eout',a[3],'E0',ini[0],base[0],'ratio',a[8],'errors',np.maximum(a[9:],b[9:]),flush=True)
 for rev in [False,True]:
  a,_,_=run(3,5,rev,'base',.8,N=80,dt=.0125); b,_,_=run(3,5,rev,'base',.8)
  print('refine',rev,np.max(abs(a[:8]-b[:8])),flush=True)
~~~

Physical discriminator: prepare two rotating elastic modes at a localized reciprocal mixer, measure mechanical harmonic momentum and both near/far wave angular momenta with time-resolved quadratures; reverse the ordering of onsite frequencies, record net angular flux at a fixed cut. A radiation-only compensation assumption fails for the stated preparation. A laboratory implementation must independently calibrate cubic and quartic couplings, all inertias, damping and leakage; equal initial wave fields do not imply equal total energy between coupled/uncoupled controls. Neither empirical evidence nor novelty of the general conservation law is established.

RESUME HERE: manager audit separate phase-charge identities and cut ledger. Next determine whether localized nonlinear mixing permits persistent trapped action when continuum leads have dispersive band edges (derive a bound-mode criterion before simulation); distinguish actual asymptotic radiation from finite-window inventories. No further mere angular relabeling experiments. No prior files, physical gates or schedules changed; CI not replayed. P1/G1 OPEN.
