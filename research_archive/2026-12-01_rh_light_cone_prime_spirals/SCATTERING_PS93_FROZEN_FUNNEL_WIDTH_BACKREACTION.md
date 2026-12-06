# PS93 — bound-mode pressure on a freely evolving funnel width
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact frozen branch and scoped numerical certificate. Adiabatic limit OPEN as a theorem; P1/G1 OPEN. Manager audit requested; no notification threshold met.

Preflight root AGENTS, state 91e1c96f, log 4fccb595 (tail), protocol ca67d897, continuity 61459cfd, SCATTERING 9a87e999, PS91 fa43d56e, PS86 a2844a47, PS92 and BOARD M102 inspected. Latest Cathedral CI summary 8cdfd9ac, run 47585984413 00:25:43Z at 79ab415, PASS for unrelated checks only. Project AGENTS 404. Recovered historical discussion summaries Dec 1 06:14–07:17 (threshold alone insufficient), 14:15–14:44 (golden rotation controls, no exact recurrence), Nov 30 causal threshold and Dec 2 18:18 material-dependent neck equilibrium; no raw historical receipts, exhaustive archive search incomplete. PS86 exact conformal common-factor action is different: here eigenvectors and canonical inertia change with geometry and action is only a proposed slow limit. PS91 static family and PS92 local profile deformation are direct sources. M102 assigns frozen-metric eigenbranch torque and trapping; take width branch rather than repeat conformal rotor. No old gates, workflows, registry, board, prior evidence or schedules changed.

## Exact frozen branch and independent force prediction
Use PS91 axisymmetric scalar wave on a two-ended funnel, now with a freely moving width coordinate p>0 and area factor a(x,p)=(2 cosh(x/p))^p. The factor 2^p ensures asymptotic a~exp(|x|) independently of p and makes the width derivative localized. Dimensionless x=proper length/ell and time=physical time*c/ell; common energy unit E0, dimensionless mechanical inertia M measured in E0*(ell/c)^2 and stiffness K in E0. p dimensionless; physical width p*ell. The metric family and harmonic material restoring force are investigator-selected, not spontaneous topology formation.

Lagrangian M pdot²/2 - K(p-4)²/2 + integral a(u_t²-u_x²)/2 dx. Canonical pi=a u_t. H=P²/(2M)+K(p-4)²/2+integral (pi²/a+a u_x²)/2 dx, conserved by Hamilton's equations. Exact mechanical force Pdot=-K(p-4)+integral f (pi²/a-a u_x²)/2 dx, f=partial_p log a=log(2 cosh z)-z tanh z, z=x/p. This is reciprocal wave stress, not an externally driven width. At p frozen, L=-d²/dx²+1/4+(1/(2p)-1/4)sech²(x/p), essential spectrum [1/4,infty). For p>2 ground eigenvalue lambda=(p-1)/p², eigenvector y proportional sech^(p/2-1)(x/p); omega=sqrt(p-1)/p. At p=2 the state ceases to be normalizable. An independent translated center coordinate would have identically zero frozen frequency derivative by unitary translation, but is not simulated here.

For normalized u-mode with integral a u²=1, differentiation of the generalized Sturm–Liouville equation yields lambda'=integral f a(u_x²-lambda u²)dx. For fixed p and sinusoid of wave action I=E_wave/omega, time-averaged stress equals -I omega'(p), independently of amplitude phase. In this native branch omega'=(2-p)/(2 p³ omega)<0 for p>2; widening lowers frequency and pushes outward. In a slow-motion isolated-mode approximation with action fixed, mechanical potential U=K(p-4)²/2+I sqrt(p-1)/p, equation M pddot=-U'. The equilibrium shift varies continuously with I/K for sufficiently small I/K by implicit function theorem at p=4; no arithmetic scale selection. In particular a turning point is determined by mechanical energy plus this potential, not by bulk edge 1/4. Do NOT extrapolate the adiabatic model across p=2; the spectral gap to the continuum closes and the isolated normalized mode disappears. No rigorous adiabatic theorem or capture/escape separatrix proved here. Free width (K=0) has no stationary point of the reduced potential on p>2, but that does not establish global monotone motion of the exact field model.

Prediction: independently calibrate static horn eigenfrequency as a function of width, effective mass and elastic stiffness, prepare one bound standing wave of known action, measure slow displacement and mechanical force. Compare with power-tail and fixed-seed asymmetric smooth shape perturbations preserving the same asymptotic edge; also measure energy and mode loss to distinguish phase-averaged prediction from actual reciprocal dynamics. No prime logs, zeta amplitudes, or fitted constants. This is conventional adiabatic radiation pressure. No new fundamental physical law.

## Executed certificate (local container NumPy/SciPy)
9 frozen configurations, each evaluated at two spatial steps and two displaced widths for finite differences (36 eigensolves); 10 autonomous reciprocal trajectories (4 inertias, two steps each; two controls). All programmed assertions passed. At p=4, refined (lambda, derivative): native (.1875054921,-.03125366157), power (.1749361294,-.03017527866), random (.1967796016,-.03157342650). Max frozen derivative versus centered difference discrepancy <5e-9. Native eigenvalue/derivative within 1e-4 of exact. Width maximum at refined dt for M=4,16,64,256 respectively 4.26012703,4.25971581,4.26207799,4.26167037. Maximum sampled width discrepancy from analytic slow-action trajectory respectively .01641054,.00411491,.00102819,.00044240. Slow error decreases as inertia rises, with residual spatial/time discretization possible. Max sampled relative energy discrepancy across all trajectories 3.14877078e-4, refined native max 7.50e-5. Controls (M=64 coarse) max widths 4.25234408 and 4.26430042. Max final width change under timestep halving <6e-5. The control dynamics are not compared with their own slow action solutions; frozen force derivatives are independently cross-checked. Samples over slow time 12, with finite Dirichlet boundaries and initially prepared ground wave. No dynamic spatial/domain refinement, direct outgoing flux, action conservation diagnostic, infinite-time assertion, laboratory or independent CI. Long times at M=256 may permit boundary returns; numerical agreement does not prove continuum adiabatic limit. Only width, not multiple independent shape coordinates, evolved; multi-component spontaneous symmetry selection remains open. No literature novelty claim.

Replay (executed):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
rng=np.random.default_rng(931206); weights=rng.normal(size=5); centers=np.arange(-2,3)*2

def perturb(x,kind):
 if kind=='native':return np.zeros_like(x)
 if kind=='power':return .3/(1+(x/4)**2)
 return .15*(np.exp(-(x[:,None]-centers)**2/8)@weights)
def loga(x,p,kind):return p*np.logaddexp(x/p,-x/p)+perturb(x,kind)
def deriv(x,p):
 z=x/p;return np.logaddexp(z,-z)-z*np.tanh(z)
def frozen(p,kind,dx=.15,L=100):
 x=np.arange(-L,L+dx/2,dx);xe=(x[1:]+x[:-1])/2
 a=loga(x,p,kind);ae=loga(xe,p,kind);m=np.exp(a);ke=np.exp(ae)/dx**2
 d=(ke[:-1]+ke[1:])/m[1:-1];o=-ke[1:-1]/np.sqrt(m[1:-2]*m[2:-1]); vals,vec=eigh_tridiagonal(d,o,select='i',select_range=(0,0));lam=vals[0];y=np.r_[0,vec[:,0],0];u=y/np.sqrt(m); F=.5*(np.sum(deriv(xe,p)*ke*np.diff(u)**2)-lam*np.sum(deriv(x,p)*y*y))
 return lam,2*F
for kind in ['native','power','random']:
 for p in [3,4,6]:
  l,d=frozen(p,kind);l2,d2=frozen(p,kind,.075);fd=(frozen(p+.001,kind,.075)[0]-frozen(p-.001,kind,.075)[0])/.002
  assert abs(fd-d2)<1e-7 and abs(l-l2)<.0002
  if kind=='native': assert abs(l2-(p-1)/p**2)<.0001 and abs(d2-(2-p)/p**3)<.0001
  print('frozen',kind,p,l2,d2,fd,flush=True)
def run(M,dt=.08,dx=.25,kind='native'):
 L=80;x=np.arange(-L,L+dx/2,dx);xe=(x[1:]+x[:-1])/2
 a0=loga(x,4,kind);ae0=loga(xe,4,kind);d0=np.exp((ae0-a0[:-1])/2)/dx;d1=np.exp((ae0-a0[1:])/2)/dx
 def D(y):return d1*y[1:]-d0*y[:-1]
 def DT(v):return np.r_[-d0*v,0]+np.r_[0,d1*v]
 eig,vec=eigh_tridiagonal((np.r_[d0*d0,0]+np.r_[0,d1*d1])[1:-1],(-d0*d1)[1:-1],select='i',select_range=(0,0));w=np.sqrt(eig[0]);psi=np.r_[0,vec[:,0],0]/np.sqrt(dx)
 A=.8;y=A*psi;v=np.zeros_like(y);p=4.;P=0.;K=.025;I=.5*A*A*w
 T=12*np.sqrt(M);steps=round(T/dt);dt=T/steps
 def coeff(p):return np.exp(a0-loga(x,p,kind)),np.exp(loga(xe,p,kind)-ae0)
 def en():
  e,g=coeff(p);return .5*(P*P/M+K*(p-4)**2+dx*(np.dot(e*v,v)+np.dot(g*D(y),D(y))))
 E=en();err=0.;ts=[];ps=[];actions=[]
 for i in range(steps):
  p+=dt*P/(2*M);e,g=coeff(p);f=deriv(x,p);fe=deriv(xe,p)
  y+=dt/2*e*v;P+=dt/4*dx*np.dot(f*e*v,v)
  z=D(y);v-=dt*DT(g*z);v[[0,-1]]=0;P-=dt*(K*(p-4)+.5*dx*np.dot(fe*g*z,z))
  y+=dt/2*e*v;P+=dt/4*dx*np.dot(f*e*v,v);p+=dt*P/(2*M)
  if i%max(1,steps//100)==0 or i==steps-1:
   err=max(err,abs(en()/E-1));ts.append((i+1)*dt/np.sqrt(M));ps.append(p)
 def rhs(t,z):
  p,v=z;w=np.sqrt(p-1)/p;wp=(2-p)/(2*p**3*w);return [v,-K*(p-4)-I*wp]
 if kind=='native':
  pred=solve_ivp(rhs,[0,12],[4,0],t_eval=ts,rtol=1e-10,atol=1e-12).y[0];gap=max(abs(np.array(ps)-pred))
 else:gap=float('nan')
 assert err<.002 and min(ps)>3.8
 return np.array([min(ps),max(ps),ps[-1],err,gap])
for M in [4,16,64,256]:
 r=run(M);s=run(M,.04);print('motion',M,r,s,flush=True);assert abs(r[2]-s[2])<.003
for kind in ['power','random']:
 print('control motion',kind,run(64,kind=kind),flush=True)
print('PASS')
~~~

Manager audit: check generalized eigenvalue derivative, averaged stress normalization and scope of slow-action comparison. No notification. RESUME HERE: avoid another width sweep; next test two independent mechanical shape coordinates (one parity-odd), measure genuine mode conversion and escape near a closing isolated-mode gap with independent size and step refinement, and compare with calibrated frozen force. No inference to RH from spectral edge or pressure.
