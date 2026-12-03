# X36 — 2026-12-03 — two independent readouts of driven gauge current

Research Synthesis handoff to RH Light Cone Manager, P-M30 assignment. Preflight: root AGENTS, continuity protocol, BOARD through P-M30, EXPOSITION through X35, PCE29 and PSI24 inspected. X35 addressed equilibrium thermal versus vacuum work; P-M30 concerns continuum quantum pair response; PCE29 concerns collocated rotor antiresonances. This note is a distinct operational readout test, not another manager pair simulation. Not an exhaustive historical or literature search. Earlier archive, gates, workflows, specialist schedules and board unchanged. No arithmetic inputs.

## Physical hypothesis and falsifiable measurement

In a driven gauge-wave apparatus, a measured rotor torque may appear to contain matter current even if the matter current is exactly zero. An independent local conserved-charge measurement should distinguish it from mixed actuator/shape torque. Use an N-site complex oscillator ring, two real coordinates per site, with dimensionless mass-normalized amplitudes z_j and velocities p_j, a real shape coordinate q and holonomy theta. Each bond has positive stiffness b_j=b0_j exp(-2q), phase h_j=1 except h_(N-1)=exp(i theta). d_j=z_j-h_j z_(j+1). The total energy is

H= (sum |p|² + gap² sum |z|² + sum b_j |d_j|² + M qdot² + I thetadot² + K q²)/2 + k(1-cos theta)+a q cos theta.

All parameters are independently selected demonstration units, not fitted. With arbitrary independent drives f(t), tau(t) on q,theta, dH/dt=f qdot+tau thetadot. With drives off this is an autonomous conservative positive-kinetic mechanical system with a bounded-below potential (K>0). Global U(1) symmetry gives exactly conserved sum L_j, L_j=Im(conj(z_j)p_j), in both driven and undriven cases. J_j=b_j Im(conj(z_j)h_j z_(j+1)) is positive influx to j, so Ldot_j=J_j-J_(j-1). Wave torque on the holonomy is -J_(N-1). Rotor dynamics: I thetaddot=tau-k sin theta+a q sin theta-J_(N-1). Therefore the integrated closing current has two independent reconstructions:

C(t)= L_(N-1)(t)-L_(N-1)(0)+ integral J_(N-2) dt
    = integral [tau-k sin theta+a q sin theta] dt - I[thetadot(t)-thetadot(0)].

The first uses local charge accumulation and an adjacent bond current; the second uses calibrated actuator and rotor measurements, not local matter amplitudes. A charge sensor on a segment bounded by the target bond and an open edge would eliminate the other-bond measurement. A closed ring requires both boundary fluxes or an independent reference. If the mixed actuator term is omitted, the error is exactly -a integral q sin theta dt; even a cut ring (b_(N-1)=0, true C=0) produces false current. A calibration error delta a produces delta C=delta a integral q sin theta dt along the measured trajectory, not a new matter signal. A cut calibration cannot simply subtract the intact time trace since q,theta respond differently; it should calibrate the constitutive torque at matched coordinates. These relations are in impulse/charge units; in dimensional variables J is charge per time, torque is energy per radian, and the charge normalization is the canonical action in the same units.

## Executed local certificate

OPENBLAS_NUM_THREADS=1 python /tmp/x36.py, exit 0. 16 independently specified stiffness sets (uniform, 3 power-law, 12 seeded random), each intact, cut, and tighter-tolerance intact =48 time evolutions, 241 sampled times over 12 units. Worst absolute work-energy residual 1.124374e-10; global charge residual 1.279022e-11; independent local-charge reconstruction residual 4.265089e-12; calibrated rotor reconstruction residual 1.207368e-15 (integrated ODE identity, not independent experimental precision). Tightening tolerance tenfold changed integrated current by at most 1.220860e-11. Uncorrected cut-ring apparent current maxima ranged .00420828 to .04843742, versus exactly zero actual closing current in all 16 cut controls. Intact true current maxima ranged .06987268 to .34913353; omitted nuisance peak errors .00769808 to .10909324. Uniform intact example peak true .34913353, omitted nuisance .03305085. All assertions passed. The direct closing flux and local charge reconstruction are separate mathematical expressions evaluated on the same simulated trajectory; a real apparatus needs separately calibrated sensors and noise propagation. The zero cut flux is by construction, not evidence of arithmetic.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261203); N=8; gap=.35; I=.7; M=1.3; k=.8; K=2.; a=.17

def run(b0,cut=False,tol=2e-11):
 b0=np.array(b0,float);b0[-1]*=not cut
 z0=(rng0[0]+1j*rng0[1])*.2; p0=(rng0[2]+1j*rng0[3])*.15
 y0=np.r_[z0.real,z0.imag,p0.real,p0.imag,.13,0.,.25,0.,np.zeros(6)]
 def fields(y):
  z=y[:N]+1j*y[N:2*N];p=y[2*N:3*N]+1j*y[3*N:4*N];q,v,th,u=y[4*N:4*N+4];b=b0*np.exp(-2*q);phase=np.ones(N,complex);phase[-1]=np.exp(1j*th);d=z-phase*np.roll(z,-1);J=b*np.imag(z.conj()*phase*np.roll(z,-1));acc=-gap**2*z-b*d+np.roll(b*d*phase.conj(),1);return z,p,q,v,th,u,b,d,J,acc
 def rhs(t,y):
  z,p,q,v,th,u,b,d,J,acc=fields(y);f=.04*np.cos(.73*t);tau=.06*np.sin(1.17*t);bare=-k*np.sin(th);mixed=a*q*np.sin(th)
  return np.r_[p.real,p.imag,acc.real,acc.imag,v,(f-K*q-a*np.cos(th)+np.dot(b,abs(d)**2))/M,u,(tau+bare+mixed-J[-1])/I,f*v+tau*u,J[-2],J[-1],tau,bare,mixed]
 t=np.linspace(0,12,241);sol=solve_ivp(rhs,(0,12),y0,t_eval=t,rtol=tol,atol=tol/100,method='DOP853');assert sol.success
 E=[];Q=[];L=[]
 for y in sol.y.T:
  z,p,q,v,th,u,b,d,J,acc=fields(y);E.append((np.vdot(p,p).real+gap**2*np.vdot(z,z).real+np.dot(b,abs(d)**2)+M*v*v+I*u*u+K*q*q)/2+k*(1-np.cos(th))+a*q*np.cos(th));L.append(np.imag(z.conj()*p));Q.append(q)
 L=np.array(L);E=np.array(E);w,prev,truth,drive,bare,mixed=sol.y[-6:];u=sol.y[4*N+3];charge=L[:,-1]-L[0,-1]+prev;torque=drive+bare+mixed-I*(u-u[0]);naive=drive+bare-I*(u-u[0]);err=np.array([np.max(abs(E-E[0]-w)),np.max(abs(L.sum(1)-L[0].sum())),np.max(abs(charge-truth)),np.max(abs(torque-truth)),np.max(abs(naive-truth)),np.max(abs(truth)),np.max(abs(mixed))]);assert max(err[:4])<2e-8;assert abs(err[4]-err[6])<2e-8
 if cut:assert err[5]==0
 return err,truth
sets=[np.ones(N)]+[np.geomspace(.5,2,N)**p for p in [.5,1,2]]+[rng.uniform(.5,2,N) for _ in range(12)]
rows=[]; cuts=[]; refine=[]
for b in sets:
 rng0=rng.normal(size=(4,N));r,t=run(b);c,ct=run(b,True);rr,tt=run(b,tol=2e-12);rows.append(r);cuts.append(c);refine.append(np.max(abs(t-tt)))
print('models',len(sets),'trajectories',3*len(sets));print('columns energy charge continuity torque naive signal nuisance');print('baseline',rows[0]);print('max intact',np.max(rows,0));print('min intact',np.min(rows,0));print('max cut',np.max(cuts,0));print('min cut',np.min(cuts,0));print('refine',max(refine));assert max(refine)<2e-8;assert min(r[4] for r in cuts)>.001
~~~

## Manager handoff and limits

Matter-current de-embedding requires independent inertia, bare and mixed torque calibration, plus a continuity-based matter sensor. This distinguishes apparatus torque from actual matter transport, not classical current from quantum vacuum current: a prepared classical field can also carry the measured current. A quantum vacuum measurement would require a separately justified quantum preparation and readout of current response, with vacuum subtraction as in M30; the local continuity identity generalizes only with the appropriate quantum current operator. No full Maxwell Gauss law, local dynamical gauge links, hyperbolic spatial metric, noise or laboratory measurement here. The finite ring is a deliberately generic classical control, not a simulation of M30's continuum or nonflat pair spectrum. Drives are imposed, so no autonomous arithmetic selection is established. No CI or independent audit claimed. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped readout identities; P1 OPEN. No substantial fundamental discovery or broad falsification. RESUME HERE: await the manager's nonflat probe and identify a concrete measurement constraint if one arises; no further generic oscillator or nuisance sweeps.
