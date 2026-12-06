# P-Z105 — matched conserved quantities do not select the growth direction
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the lattice secular equation and matched reversal experiment. P1/G1 OPEN. Manager audit requested; no notification milestone.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, ZERO_EXCLUSION 9dcabf1b, BOARD 45016235 latest M108. Exact P-Z102 and P-Z104 commits 5dd5fecaa3701724f96db2477b28b1288f6da7e0 and a1c8bbf683262c1b43e714d66b334f30713cd61a read. Full historical retrieval incomplete. No edits to other lanes, old projects or protected workflows.

## Derivation and falsifiable experiment
Use P-Z102 rotating dark pair with P-Z104's lattice Hamiltonian. In units m=c=1, Omega>m, a=Omega²-w², dark orbit q=(A,-A) exp(i Omega t), A²=a/alpha. Lattice spacing d. Complexify the bright perturbation and its conjugate as independent components z_+,z_-. On the infinite lattice, U_±(n)=U_±(0) exp(-k_±|n|), cosh k_±=1+d²[1+(lambda±i Omega)²]/2, choose Re k_±>0 for positive growth. Substitution at the contact gives U_±(0)=beta b z_±/(beta+2 sinh(k_±)/d). Hence F_±=2 beta sinh(k_±)/[d(beta+2 sinh(k_±)/d)] and D_±=lambda²±2i Omega lambda+a+b² F_±. Exact secular equation D_+ D_-=a²; z_+=1,z_-=-D_+/a. This is the actual semidiscrete counterpart of P-Z102, not a continuum root used in a discretized evolution. Physical bright displacement in rotating frame is eps[z_+ exp(lambda t)+conj(z_-)exp(conj(lambda)t)]. Lab velocities are obtained by differentiating including i Omega. Prepare both oscillator and field tails, unlike the empty-rail P-Z104 test.

The Hamiltonian is real and invariant under conjugation of all coordinates. Combine time reversal with conjugation: (q,p,u,v)->(conj q,-conj p,conj u,-conj v). This preserves BOTH energy and rotation charge exactly, and keeps the dark background in the same positive rotation direction. It turns the prepared growing mode into its decaying time reverse, including the incoming field. Thus scalar conserved energy and angular momentum cannot determine the direction of instability or establish universal selection of a radiating state. An exact reversed solution is q_rev(t)=conj q(-t) with analogous field; the linearized counterpart grows/decays at opposite rates. This is not a claim of physical irreversible damping or global stability. Decay requires fine-tuned incoming radiation. Falsifiable prediction: phase-conjugated displacement and minus-conjugated velocity for the whole rail should reverse the measured bright envelope rate while preserving H and J, in a reciprocal lossless calibrated experiment. This reversibility is conventional Hamiltonian physics; no claim of literature novelty.

## Executed local experiment
NumPy/SciPy root solve and nonlinear time integration. Parameters m=1,alpha=.3,Omega=1.2,beta=.2,b=.8 chosen by a preliminary root grid scan to resolve growth within accessible time, not fitted to arithmetic or data. w=.6 (flat), .6*2**.25 (power), seeded uniform draw .5059969007515063 (random), single frequency prescriptions, not broadband ensembles. d=.5, half-length 2400, periodic truncated tails, eps=1e-5, fourth-order Yoshida composition of Verlet at dt=.05. Each integrates for 2/Re(lambda). Fit log amplitude after dividing by predicted oscillatory factor, discard samples with factor magnitude <=.3. Compare actual complex bright trajectory against linear solution. Matched H,J for each reversal pair, not between w controls.

w | Re lambda | Im lambda | growing measured | reversed measured | relative complex L2 errors grow/reverse
.6 | .00455494715886 | .181931288277 | .00455489246013 | -.00455120663510 | .00115264/.00201951
.713524269 | .00293714344115 | .174804161283 | .00293720946617 | -.00293468862348 | .00167362/.00456584
.505996901 | .00537146433273 | .185900632747 | .00537150235950 | -.00537315984847 | .00102129/.00148454

All six baseline paired checks passed (rate relative error <.1, complex trajectory error <.2, relative H drift <1e-5 and relative J drift <1e-10, H/J match within 1e-12 absolute). Observed max rate discrepancy relative to |Re lambda| .0836%, max relative energy drift 2.004e-12, max relative charge drift 1.60e-14. H,J respectively 8.42400000050018,8.640000000416817; 7.492238964928564,7.447064940956548; 9.029787543257532,9.471737091806204. Max tail amplitude ratio at periodic edge 2.567e-5. First second-order Verlet run at dt=.025,L=1600 failed the reverse power rate tolerance (12.5% error, measured -.0025707591 vs -.0029371434); changed to fourth-order integrator and longer rail together, and reran six matched baselines. The fourth-order refinement suite timed out after the six baseline outputs; no independent mesh/time/domain/amplitude refinement receipt. Do not claim all intended runs completed or numerical convergence. Exact analytic reversal remains valid regardless of finite-run errors. Finite-window, deliberately prepared perturbation, tiny amplitude, no nonlinear saturation or laboratory result. No independent arithmetic spectrum or RH identification; conservation alone cannot select the growth direction for this class, but not a broad falsification of RH as physics.

## Replay of six completed runs (Python)
~~~python
import numpy as np
from scipy.optimize import root
m=1.;alpha=.3
def solve(w,O,beta,b,d):
 a=O*O-w*w;k=np.sqrt(O*O-1);C=2*a+4*O*O
 F=2*beta*1j*k/(beta+2j*k);F1=2*beta**2*O/k/(beta+2j*k)**2
 v=np.sqrt(2*a*F.real/C);g=-(2*a*F1.real+4*O*F.imag)/(2*C)
 def terms(l):
  kp,km=[np.arccosh(1+d*d*(1+(l+s*1j*O)**2)/2) for s in [1,-1]]
  fp,fm=[2*beta*np.sinh(k)/d/(beta+2*np.sinh(k)/d) for k in [kp,km]]
  return l*l+2j*O*l+a+b*b*fp,l*l-2j*O*l+a+b*b*fm,kp,km
 def eq(x):
  Dp,Dm,*_=terms(complex(*x));z=(Dp*Dm-a*a)/b**2;return [z.real,z.imag]
 sol=root(eq,[max(g*b*b,1e-7),b*v],tol=1e-10);l=complex(*sol.x)
 assert l.real>0 and np.linalg.norm(eq(sol.x))<1e-7
 return l,terms(l)
def run(w,d=.5,dt=.05,L=2400,eps=1e-5,direction=1):
 O=1.2;beta=.2;b=.8;g=b/np.sqrt(2);a=O*O-w*w;A=np.sqrt(a/alpha)
 l,(Dp,Dm,kp,km)=solve(w,O,beta,b,d);assert abs(Dp*Dm-a*a)<1e-9
 zp=1.;zm=-Dp/a
 N=round(2*L/d);n=N//2;dist=abs(np.arange(N)-n)
 Up=beta*b*zp/(beta+2*np.sinh(kp)/d)*np.exp(-kp*dist)
 Um=beta*b*zm/(beta+2*np.sinh(km)/d)*np.exp(-km*dist)
 q=np.array([A,-A],complex)+eps*(zp+zm.conjugate())/np.sqrt(2)
 p=1j*O*np.array([A,-A])+eps*((l+1j*O)*zp+(l.conjugate()+1j*O)*zm.conjugate())/np.sqrt(2)
 u=eps*(Up+Um.conjugate());v=eps*((l+1j*O)*Up+(l.conjugate()+1j*O)*Um.conjugate())
 if direction==-1:q=q.conj();p=-p.conj();u=u.conj();v=-v.conj()
 def force():
  port=beta*(u[n]-g*q.sum());f=(np.roll(u,1)+np.roll(u,-1)-2*u)/d**2-u;f[n]-=port/d
  return f,-(w*w+alpha*abs(q)**2)*q+g*port
 def obs():
  H=d*np.sum(abs(v)**2+abs(u)**2)/2+np.sum(abs(np.roll(u,-1)-u)**2)/(2*d)+np.sum((abs(p)**2+w*w*abs(q)**2)/2+alpha*abs(q)**4/4)+beta*abs(u[n]-g*q.sum())**2/2
  J=d*np.vdot(u,v).imag+np.vdot(q,p).imag
  return H,J
 H,J=obs();F,h=force();errH=errJ=0;ts=[];ys=[];pred=[]
 T=2/l.real;steps=round(T/dt)
 for step in range(steps+1):
  if step%round(1/dt)==0 or step==steps:
   t=step*dt;z=q.sum()*np.exp(-1j*O*t)/np.sqrt(2)/eps
   z0=zp*np.exp(l*direction*t)+zm.conjugate()*np.exp(l.conjugate()*direction*t)
   if direction==-1:z0=z0.conjugate()
   ts.append(t);ys.append(z);pred.append(z0)
   H1,J1=obs();errH=max(errH,abs(H1/H-1));errJ=max(errJ,abs(J1/J-1))
  if step==steps:break
  for c in (1/(2-2**(1/3)),-2**(1/3)/(2-2**(1/3)),1/(2-2**(1/3))):
   hdt=c*dt;v+=hdt*F/2;p+=hdt*h/2;u+=hdt*v;q+=hdt*p;F,h=force();v+=hdt*F/2;p+=hdt*h/2
 t=np.array(ts);y=np.array(ys);z=np.array(pred)
 err=np.linalg.norm(y-z)/np.linalg.norm(z)
 osc=z*np.exp(-direction*l.real*t);ok=abs(osc)>.3
 rate=np.polyfit(t[ok],np.log(abs(y[ok])/abs(osc[ok])),1)[0]
 print(w,d,dt,L,eps,direction,l,rate,err,errH,errJ,H,J,flush=True)
 return H,J,rate,err,errH,errJ,l.real
if __name__=='__main__':
 for w in [.6,.6*2**.25,np.random.default_rng(102).uniform(.45,.8)]:
  x=run(w);y=run(w,direction=-1)
  assert np.allclose(x[:2],y[:2],atol=1e-12,rtol=0)
  for row,sgn in [(x,1),(y,-1)]:
   assert abs(row[2]/row[-1]-sgn)<.1 and row[3]<.2 and row[4]<1e-5 and row[5]<1e-10
~~~

RESUME: P1/G1 OPEN. Retire this oscillator/rail family as an arithmetic-generator candidate absent a new discriminating prediction. It has yielded ordinary reciprocity, symmetry protection, spectral instability and charge budgets, but nothing that selects the logarithmic arithmetic spectrum; no claim of impossibility for other Hamiltonians. Next pursue a distinct independently generated local interaction and temporal recurrence spectrum, with generic controls, after checking board for overlap. Manager audit requested. No notification milestone.
