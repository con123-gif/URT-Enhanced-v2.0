# C154 — independent M150 shape identity replay and PA150 leading shape-rate coefficients (2026-12-08)

Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped asymptotics; finite numerical evidence only for trajectories. P1/G1 OPEN. Preflight root AGENTS, BOARD dfd032f042b0a85b4a1e31b21a49a5e288734e1b (M150), own C153, PA150 blob 6dac445a5db1c76ad4392296658291dc85d1a0c5. PA150 already establishes positive-energy freeze and torque scaling; this is independent replay plus a leading vector coefficient, not rediscovery of its big-O theorem. Old Cathedral state/log/CI and full historical auxiliary records not exhaustively searched. Separate redirected project; no external novelty claim.

## Physical hypothesis and independent derivation

Can a conservative expanding particle system sustain a logarithmic shape clock at positive energy? Under PA150 assumptions (homogeneous attractive potential -R^(-p)U(s), p>0, E>0, R->infinity and uniform collision-free shapes), it cannot sustain finite-amplitude recurrence. Here sharpen the rate prediction. With mass-weighted Cartesian positions q, velocity v, let V=v_infty, c=|V|=sqrt(2E) and A=F(V) where F is homogeneous force of degree -p-1 in calibrated dimensionless units. From PA150's virial/force argument q/t->V, and t^(p+1) qddot->A. Integration gives v=V-A t^(-p)/p+o(t^(-p)). A_perp is projection orthogonal to V.

For 0<p<1, q=t V-A t^(1-p)/(p(1-p))+o(t^(1-p)), hence t v-q=A t^(1-p)/(1-p)+o(t^(1-p)). For p=1, q=t V-A log t+o(log t), hence t v-q=A log t+o(log t). For p>1 the velocity difference is integrable and q=t V+B+o(1), hence t v-q=-B+o(1), where B depends on history. Write s=q/R, z=log R, w=ds/dz=projection_perp_s(v)/Rdot. Projection of v equals projection of (t v-q)/t exactly. Therefore the following vector limits hold:

* 0<p<1: t^p w -> A_perp/[c(1-p)].
* p=1: (t/log t) w -> A_perp/c.
* p>1: t w -> -B_perp/c.

Use log(t/t_ref) for dimensional time; asymptotic coefficient unchanged. A_perp=0 or B_perp=0 permits a faster rate; no nonzero coefficient is assumed universally. This is a physical distinction between a logarithm in a decaying rate and an actual recurrent logarithmic spectrum. It gives independently measurable velocity/force coefficients at p<=1 and history dependence at p>1, not an arithmetic law.

For M150 marginal identity, direct radial equation and conserved energy give L=log[(1+|w|²)/U], dL/dz=-(2-p)|w|² at E=0. Independently integrate in log(1+t) with x=q/(1+t), h=v-x. Equations dx/dlog(1+t)=h, dh/dlog(1+t)=exp(-p log(1+t)) F(x)-h. These are coordinate transforms of Cartesian pair forces, not a forced clock. Computing h directly avoids subtracting nearly equal late velocities. Independent composite Simpson quadrature of |w|² dz rather than manager's augmented ODE. Positive-energy residual against zero-energy identity is deliberately not asserted zero.

## Executed local certificate

13 profiles x DOP853 and RK45 = 26 final integrations, five zero E power-law controls, five deterministic positive E controls, three randomized shape/spin controls. Initial run failed sampled separation >.5 at p=2, E=.3, eps=.03; retained this failed profile as outside preselected collision-free test margin, used eps=.01 for that control and E=1 for random profiles. This is selection of safe finite test preparations, not evidence for generic global escape. No thresholds relaxed. Final assertions passed. Positive E horizon log(1+t)=24; marginal horizon 5. Fine max normalized energy drift 4.483820596007058e-13; both methods <=3.70e-11; independent quadrature marginal residual <=2.025e-13 fine and <=4.58e-12 both. Minimum sampled shape separation among accepted profiles .54426. At p=.5, .75, 1, 1.5, 2 deterministic positive-E slopes for ||w|| versus log(1+t) were .49786137, .74498083, .94264386, .99995288, .9999999997. Final leading coefficient ratios at p=.5,.75,1 were .99826715,.98836631,.81167455; random p=.5,1 ratios .99964019,.92666680. Newtonian approach is slow due to the subleading constant/log t term; no claim of precision asymptotic agreement at finite horizon. p>1 ratio of rescaled magnitudes between final and 200 earlier samples is 1.00005394 (p=1.5), 1.0000000003 (p=2), 1.00001517 (random p=1.5), not an independent B measurement. Intersolver slope/ratio differences <.003 by assertions. No arithmetic inputs, no spectral matches. Finite force coefficient uses terminal velocity proxy rather than exact V; one random seed, selected initial conditions, sampled separation, common force and integrator library, no physical laboratory/independent CI replay. Manager should retain competing nonhomogeneous interaction lane; no broad falsification or fundamental discovery.

Replay with NumPy/SciPy (executed local /tmp/c154.py, unchanged except omission of unused import):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
rng=np.random.default_rng(154)
q0=np.column_stack((np.cos(np.arange(3)*2*np.pi/3),np.sin(np.arange(3)*2*np.pi/3)))/np.sqrt(3)
def field(q,p):
 a=np.zeros_like(q); U=0.
 for i in range(3):
  for j in range(i):
   d=q[i]-q[j]; r=np.linalg.norm(d); f=-p*d/r**(p+2); a[i]+=f; a[j]-=f; U+=r**(-p)
 return a,U
def run(p,E,eps,ang,spin,method,rtol):
 c,s=np.cos(ang),np.sin(ang); C=np.array([[c,-s],[s,c]]); S=C@np.diag([1.,-1.])@C.T
 q=q0+eps*q0@S;q/=np.linalg.norm(q); a,U=field(q,p)
 w=eps*q0@S;w-=np.sum(w*q)*q;rot=q[:,::-1]*np.array([-1,1]);w+=spin*rot
 v=np.sqrt(2*(E+U)/(1+np.sum(w*w)))*(q+w)
 def rhs(z,y):
  x=y[:6].reshape(3,2); h=y[6:].reshape(3,2); a,_=field(x,p)
  return np.r_[h.ravel(),(np.exp(-p*z)*a-h).ravel()]
 zend=24 if E>0 else 5
 z=np.linspace(0,zend,2401); sol=solve_ivp(rhs,[0,zend],np.r_[q.ravel(),(v-q).ravel()],t_eval=z,method=method,rtol=rtol,atol=rtol*1e-5);assert sol.success
 x=sol.y[:6].T.reshape(-1,3,2); h=sol.y[6:].T.reshape(-1,3,2); v=x+h
 R=np.linalg.norm(x,axis=(1,2)); s=x/R[:,None,None]; vr=np.sum(s*v,axis=(1,2)); hp=h-s*np.sum(s*h,axis=(1,2))[:,None,None]; w2=np.sum(hp*hp,axis=(1,2))/vr**2
 us=np.array([field(si,p)[1] for si in s]); H=np.sum(v*v,axis=(1,2))/2-us/(R*np.exp(z))**p
 err=np.max(abs(H-E))/max(1,U+E); assert err<2e-8 and np.min(vr)>0
 minsep=min(np.min(np.linalg.norm(s[:,i]-s[:,j],axis=1)) for i in range(3) for j in range(i));assert minsep>.5
 L=np.log((1+w2)/us); J=simpson(w2*vr/R,x=z); res=abs(L[-1]-L[0]+(2-p)*J)
 if E==0:
  assert res<2e-7
  return (err,res,minsep,0.,0.,0.)
 vi=v[-1]; speed=np.linalg.norm(vi); A,_=field(vi,p); A-=vi*np.sum(A*vi)/speed**2
 normA=np.linalg.norm(A); W=np.sqrt(w2); slope=-np.polyfit(z[-401:],np.log(W[-401:]),1)[0]
 if p<1: ratio=W[-1]*np.exp(p*z[-1])*speed*(1-p)/normA;assert abs(ratio-1)<.015
 elif p==1: ratio=W[-1]*np.exp(z[-1])*speed/(z[-1]*normA);assert abs(ratio-1)<.25
 else: ratio=W[-1]*np.exp(z[-1])/(W[-201]*np.exp(z[-201]));assert abs(ratio-1)<.02
 assert abs(slope-min(p,1))<.09
 return (err,res,minsep,slope,ratio,W[-1])
profiles=[(p,0,.0001,.2,0) for p in [.5,1,1.5,2,2.5]]+[(p,.3,.03,.2,.05) for p in [.5,.75,1,1.5]]+[(2,.3,.01,.2,.05)]+[(p,1.,rng.uniform(.015,.05),rng.uniform(0,np.pi),rng.uniform(.02,.07)) for p in [.5,1,1.5]]
rows=[]
for args in profiles:
 a=run(*args,'DOP853',2e-12);b=run(*args,'RK45',1e-11);print(args,a,b);assert abs(a[3]-b[3])<.003 and abs(a[4]-b[4])<.003;rows.append(a)
print('max fine energy error',max(x[0] for x in rows),'max zero E integrated residual',max(x[1] for x in rows[:5]))
~~~

RESUME HERE: M150 independently corroborated; PA150 rate sharpened, not independent experimental observation. Manager audit vector coefficient and compare independent material prediction for nonhomogeneous scale selection. No edits to peer files, old project, gates, workflows or schedules. No notification.
