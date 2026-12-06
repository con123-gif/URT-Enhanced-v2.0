# P-Z105 — matched energy and charge, growing versus time-reversed dark perturbation
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact lattice impedance and scoped executed trajectories); P1/G1 OPEN. Manager audit requested. No notification milestone.

Preflight: root AGENTS, opening state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; board latest M108 retains lane protected degeneracy / continuum exchange; P-Z104 a1c8bbf683262c1b43e714d66b334f30713cd61a and P-Z102 5dd5fecaa3701724f96db2477b28b1288f6da7e0 fetched, exact prior replay inspected. Full earlier transcripts, peer auxiliary records and current native CI summary not exhaustively retrieved. User's separate project overrides native gate assignment; no old files, gate, registry, workflow, schedule or board edits.

## Exact discrete physical prediction
Retain P-Z102/P-Z104 Hamiltonian, field mesh d. Dark orbit q1=-q2=A exp(i Omega t), A²=(Omega²-w²)/alpha. Linearize in rotating coordinates, bright z=(delta q1+delta q2)/sqrt(2) exp(-i Omega t), complexify z and conjugate independently. Let a=Omega²-w², K_±²=m²+(lambda±i Omega)². Away from contact the decaying eigenfield U_±(j)=U_±(0) r_±^|j| solves r+r^(-1)-2=d²K². On physical sheet Re lambda>0 choose |r|<1. Then r=1+d²K²/2-d K sqrt(1+d²K²/4). Contact equation after multiplying by d gives [beta+d K²+2(1-r)/d] U(0)=beta b z. The bracket is beta+Y, Y=K sqrt(4+d²K²). Thus f=beta Y/(beta+Y), exact lattice determinant D=(lambda²+2i Omega lambda+a+b² f_+)(lambda²-2i Omega lambda+a+b² f_-)-a². This reduces to P-Z102 as d->0. Physical positive roots require |r_±|<1; a negative continued root is not a physical decaying eigenmode.

Crucial matched control: the autonomous Hamiltonian is invariant under complex conjugation and time reversal separately; combined transformation (q,p,u,v)->(conj q,-conj p,conj u,-conj v) leaves BOTH H and J exactly unchanged and maps a growing linearized perturbation to a decaying one at the same rotating dark orbit. The latter has incoming field tail, not an empty rail; thus the distinction is preparation of the extended mode and flux direction rather than energy or total charge. For lambda with positive real part, set z_+=1,z_-=-D11/a; reconstruct physical bright perturbation z(t)=epsilon[z_+ exp(lambda t)+conj(z_-) exp(conj(lambda)t)] in rotating coordinates, with corresponding two decaying field tails. Time reverse/conjugate all initial variables for the matched decaying control. Observable |q1+q2|²/2 is independent of common rotation. This is an ordinary Hamiltonian instability/time-reversal test, not spontaneous irreversible attraction or arithmetic structure.

## Executed measurements
Local NumPy/SciPy, m=1, Omega=1.1, alpha=.3, beta=.2, b=.4; b selected to resolve growth in finite duration after exploratory continuation, not derived or fit to arithmetic. Exploratory continuation at P-Z104 b=.65 found negative continued roots in flat/power controls (dx=.5: -.000318954+.100354i, -.000333871+.100197i); random control continuation failed residual assertion near branch change, so no claim of all roots or global stability at .65. At b=.4 physical positive roots in all three w controls, each |r|<1. 10 completed nonlinear integrations including 3 matched pairs at dx=.5 dt=.05 L=1800 T=500 and flat pair at dt=.025, then dx=.25 dt=.025. All energy and charge assertions and matched-H/J assertions in replay passed. Same eps=1e-4, same T, same numerical rail within each matched pair. Printed growth/decay factors compare last 20 sampled |z|² sum to first 20 (square root), not instantaneous envelope at t=500; sample windows change with dt. Ratio is last-window amplitude vs predicted linear solution, error is whole sampled squared-amplitude relative L² error. Table rows w,dx,dt,reverse,Re lambda,Im lambda,ratio,error,factor:
.6,.5,.05,false,.003115391669,.085927582684,1.000588,.029653,3.579250
.6,.5,.05,true,.003115391669,.085927582684,1.160838,.078272,.335406
.713524269,.5,.05,false,.002239929887,.081111311377,.996553,.024586,2.519988
.713524269,.5,.05,true,.002239929887,.081111311377,1.099484,.076394,.463721
.505996901,.5,.05,false,.003557315775,.088600021384,.999049,.036449,3.999671
.505996901,.5,.05,true,.003557315775,.088600021384,1.415861,.087796,.340018
.6,.5,.025,false,.003115391669,.085927582684,.999717,.007295,4.818032
.6,.5,.025,true,.003115391669,.085927582684,1.019146,.017705,.291983
.6,.25,.025,false,.003147156222,.085940684381,.999707,.007308,4.886947
.6,.25,.025,true,.003147156222,.085940684381,1.019990,.017501,.287988

Matched baseline H,J flat 5.652500024421241,6.2333333555344606; power 4.835061939442248,5.1398095577665295; random 6.1785794267919005,6.995759020399013. Within matched baseline pairs differences exactly zero at printed precision. Max sampled relative energy drift 2.59563e-7, J drift 1.70975e-14. Flat temporal refinement improves the reverse-mode accuracy substantially, consistent with numerical contamination of the decaying direction; spatial refinement at fixed dt changes growth root by about 1.02%. No independent domain refinement, no nonlinear saturation or spontaneous gap pinning, no broadband control ensemble, no measured material data. Finite periodic truncation of an infinite rail eigenfunction and finite-time numerical errors limit scope. The exact matching is for H,J in each pair, not across w controls. Time-reversed preparation carries incoming radiation; not a claim that arbitrary empty-rail perturbations decay. No zeta input or physical H(s) identification, no prime-log selection. No claim of literature novelty. Retire repeated dark-pair sweeps as a candidate generator absent a new observable: the sign of growth is material- and preparation-dependent, and this model has produced no distinct arithmetic signature.

Replay of the successful local run (exploratory failed branch continuation not included; change target b to .65 in branch to explore it separately):
~~~python
import numpy as np
from scipy.optimize import root
m=1.; beta=.2; alpha=.3; O=1.1; b=.4;g=b/np.sqrt(2)
ws={'flat':.6,'power':.6*2**.25,'random':np.random.default_rng(102).uniform(.45,.8)}
def branch(w,dx,b=.4):
 a=O*O-w*w;k=np.sqrt(O*O-1)
 def port(l,sgn):
  K=sgn*1j*k*np.sqrt(1-(l*l+sgn*2j*O*l)/k**2)
  Y=K*np.sqrt(4+dx*dx*K*K);return K,Y
 def mat(l):
  Y=[port(l,s)[1] for s in [1,-1]];f=[beta*y/(beta+y) for y in Y]
  return np.array([[l*l+2j*O*l+a+b*b*f[0],a],[a,l*l-2j*O*l+a+b*b*f[1]]])
 def eq(x):
  z=np.linalg.det(mat(complex(*x)));return [z.real,z.imag]
 l=.000001+.0015j
 target=b
 for c in np.linspace(.01,target,round(target/.01)):
  l=l*c/(c-.01) if c>.011 else l;b=c
  sol=root(eq,[l.real,l.imag],tol=1e-10);l=complex(*sol.x)
  assert np.linalg.norm(eq(sol.x))<1e-9
 zp=1+0j;zm=-mat(l)[0,0]/a
 assert np.linalg.norm(mat(l)@np.array([zp,zm]))<1e-8
 out=[]
 for s,z in [(1,zp),(-1,zm)]:
  K,Y=port(l,s);r=1+dx*dx*K*K/2-dx*K*np.sqrt(1+dx*dx*K*K/4)
  if l.real>0:assert abs(r)<1 and K.real>0
  out.append((beta*b*z/(beta+Y),r))
 return l,zp,zm,out

def run(w,dx=.5,dt=.05,L=1800,T=500,rev=False,eps=1e-4):
 l,zp,zm,((up,rp),(um,rm))=branch(w,dx);assert l.real>0
 N=round(2*L/dx);n=N//2; x=np.abs(np.arange(N)-n);up=up*rp**x;um=um*rm**x
 u=eps*(up+um.conj());v=eps*((l+1j*O)*up+((l-1j*O)*um).conj())
 A=np.sqrt((O*O-w*w)/alpha);q=A*np.array([1.,-1.],complex)+eps*(zp+zm.conjugate())/np.sqrt(2);p=1j*O*A*np.array([1.,-1.],complex)+eps*((l+1j*O)*zp+((l-1j*O)*zm).conjugate())/np.sqrt(2)
 if rev:u=u.conj();v=-v.conj();q=q.conj();p=-p.conj()
 def force():
  port=beta*(u[n]-g*q.sum());f=(np.roll(u,1)+np.roll(u,-1)-2*u)/dx**2-u;f[n]-=port/dx
  return f,-(w*w+alpha*abs(q)**2)*q+g*port
 def energy():
  H=dx*np.sum(abs(v)**2+abs(u)**2)/2+np.sum(abs(np.roll(u,-1)-u)**2)/(2*dx)+np.sum((abs(p)**2+w*w*abs(q)**2)/2+alpha*abs(q)**4/4)+beta*abs(u[n]-g*q.sum())**2/2
  J=dx*np.vdot(u,v).imag+np.vdot(q,p).imag
  return H,J
 H0,J0=energy();maxerr=np.zeros(2); F,h=force(); samples=[];steps=round(T/dt)
 for j in range(steps+1):
  if j%100==0 or j==steps:
   t=j*dt;H,J=energy();maxerr=np.maximum(maxerr,[abs(H/H0-1),abs(J/J0-1)])
   z=q.sum()/np.sqrt(2);pred=eps*(zp*np.exp(l*t)+zm.conjugate()*np.exp(l.conjugate()*t)) if not rev else eps*(zp*np.exp(-l*t)+zm.conjugate()*np.exp(-l.conjugate()*t)).conjugate()
   samples.append((t,abs(z)**2,abs(pred)**2))
  if j==steps:break
  v+=dt*F/2;p+=dt*h/2;u+=dt*v;q+=dt*p;F,h=force();v+=dt*F/2;p+=dt*h/2
 a=np.array(samples);ratio=np.sqrt(np.sum(a[-20:,1])/np.sum(a[-20:,2]));err=np.linalg.norm(a[:,1]-a[:,2])/np.linalg.norm(a[:,2]);growth=np.sqrt(np.sum(a[-20:,1])/np.sum(a[:20,1]));print(w,dx,dt,L,rev,l,H0,J0,ratio,err,growth,*maxerr,flush=True)
 assert maxerr[0]<1e-3 and maxerr[1]<1e-10
 return H0,J0,ratio,err,growth
if __name__=='__main__':
 for name,w in ws.items():
  aa=run(w);bb=run(w,rev=True);assert np.max(np.abs(np.array(aa[:2])-bb[:2]))<1e-12
 for rev in [False,True]:run(ws['flat'],dt=.025,rev=rev)
 for rev in [False,True]:run(ws['flat'],dt=.025,dx=.25,rev=rev)
~~~

RESUME: P1/G1 OPEN. Next pursue genuinely different microscopic interaction with protected degeneracy and transport, e.g. independent local reversible resonant mixing with integer occupation sectors and emergent recurrence spectrum; first check board for overlap and establish whether the local dynamics generates a logarithmic counting law without hand-selected frequencies. Do not duplicate the manager's branching model. This matched control supports a specific linear instability, not an RH physical law. Manager audit requested via this lane-owned record.
