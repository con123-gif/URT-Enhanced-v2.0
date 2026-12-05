# P-I100 — exchange-parity protected local mode and nonlinear leakage (2026-12-05)
WORK IN PROGRESS / NOT VERIFIED. P1/G1 OPEN.
Preflight: AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (available excerpts); board 864e01237e9037d8e7fa2b99740cdcca4a9f8bc7 M100 audit; I99 blob 869499fd85590f6fa5d6952b668607873a84e9e8, commit 7e576689f3e4350b73977b5c781f9eb6da694298. Latest unrelated Cathedral CI fa9b7773 (actual blob fa9b777392edefae4cb4b913b87df2c78e80e8e), 22:47:29Z run 47576619613; gates open. Historical chats and full auxiliary records not recovered. Prior I99 fixed-frequency node is engineered, not a homogeneous eigenmode.
Task: two identical local resonators q1,q2 connected with identical positive springs to a weighted rail displacement B=b·u. Exchange parity protects the antisymmetric local oscillator at every linear frequency, not merely at an engineered contact zero. Test whether exchange alone protects finite-amplitude motion against even harmonics; compare inversion-symmetric quartic potential versus identical asymmetric cubic+quartic onsite potential, matched initial energies, and a linear exchange-breaking onsite detuning. Uniform, inverse-power, golden and seeded-random b. Measure actual exterior rail energy, compare with leading forced even-sector model; fixed T, finite rail and timestep controls. No arithmetic input or universal-law claim.
RESUME HERE: derive coordinate equations and run local numerical certificate; then integrate M100-audited I99 only into manuscript. Preserve prior files, gates, workflows and schedules.

## Executed result — symmetry protection is not nonlinear immunity
Use unit masses, q1,q2 local displacement, rail u_j, B=sum_j b_j u_j with finite real b, L=c²(2-S-S*). Hamiltonian is sum of kinetic energies plus c² sum_j (u_{j+1}-u_j)²/2 + sum_{i=1,2}[w² q_i²/2+alpha q_i³/3+q_i⁴/4+k(q_i-B)²/2] + delta(q1²-q2²)/2. With w²=.25, k=.39, alpha=.3 or 0 and delta=.04 or 0, onsite terms positive: w²/2-|delta|/2-alpha²/9>0 (complete square). Energy conserved by reciprocal forces. All dimensionless; if lengths ell, masses m and time tau are chosen, energy unit m ell²/tau², physical spring k*m/tau² and cubic potential coefficient alpha*m/(ell tau²). No arithmetic input. Let x=(q1-q2)/sqrt(2), y=(q1+q2)/sqrt(2), O²=w²+k=.64. Equations:
x''=-O²x-sqrt(2)alpha xy-(x³+3xy²)/2-delta y;
y''=-O²y+sqrt(2)k B-alpha(x²+y²)/sqrt(2)-(y³+3yx²)/2-delta x;
u''=-Lu+b(sqrt(2)k y-2kB).
Exchange is x→-x for delta=0. Linear odd mode x is compact, exact homogeneous eigenmode at O, independent of b and no frequency-targeted contact design; inside rail band 0<O<2c. With alpha=delta=0, full nonlinear submanifold y=u=0 invariant by uniqueness, x obeys Duffing; no exterior radiation at any amplitude on this submanifold, not stability to arbitrary perturbations. With identical cubic terms alpha≠0, exchange persists but inversion symmetry is absent. Initial x=A,y=u=0, all velocities zero. Smooth dependence on A at fixed finite N,T and exchange yield x=A cos(Ot)+O(A³), y=A²Y+O(A⁴), u=A²U+O(A⁴). (Y,U) solve linear even-sector equations above driven by -alpha cos²(Ot)/sqrt(2), zero initial state. Thus exterior quadratic rail energy E_out=A⁴ C_b(T)+O(A⁶); C_b(T) is independently obtained from forced linear response, nonnegative, not necessarily positive for all b,T. Drive includes DC and 2O inside band; finite turn-on can excite other frequencies, no FFT or monochromatic power inference. With delta≠0 linear mixing produces O(A²) exterior energy, nonzero coefficient in measured controls. All autonomous initial energies equal for given A: O² A²/2+A⁴/8. Fixed-time law not uniform lifetime bound or asymptotic escape. This distinguishes a true symmetry-protected linear eigenmode from engineered I99 forced node, and exchange alone from combined exchange+inversion protection; standard symmetry physics, not literature novelty.
 
Executed local NumPy Python velocity-Verlet: 192 integrations (144 autonomous, 48 forced-reference; 64 each primary, half-step, enlarged rail). T=80, dt=.02/.01, N=401/601 periodic, b on four central sites normalized to sum one. Profiles uniform, inverse-power, golden and RNG seed 100. Exterior energy sums site kinetic plus half adjacent spring energies outside |j-center|>20; independent integrated outward boundary current J=-c²(v_j+v_{j+1})(u_{j+1}-u_j)/2. Reference is prescribed harmonic x drive, no conservation assertion for reference; exterior flux checks apply to all. All programmed assertions passed, max relative autonomous energy error 6.497260367168602e-5, half-step 1.6249201918167245e-5; max absolute exterior flux discrepancy 1.7893777960655693e-7 (half-step 4.4732881334871855e-8); max absolute exterior-energy change under dt refinement 2.766563779541681e-8; enlarged ring identical to printed precision (max difference 0). No failed tests. Primary results ordered A=.2,.1,.05,.025:
uniform E_cubic [2.56052842e-5,1.73367741e-6,1.10664827e-7,6.95356572e-9], cubic/reference [.89740462,.97218065,.99290632,.99821987], detune E/A² [.12669642,.13282402,.13438514,.13477692].
power E_cubic [2.82118766e-5,1.92689563e-6,1.23283629e-7,7.75100786e-9], ratio [.88685414,.9691665,.99212318,.99801794], detune E/A² [.13669921,.14121995,.14239307,.14268846].
golden E_cubic [2.82490463e-5,1.93250047e-6,1.23686064e-7,7.77697450e-9], ratio [.88503097,.96871109,.99200855,.99798796], detune E/A² [.1363047,.14039406,.14145898,.14172725].
random E_cubic [2.81935955e-5,1.93102210e-6,1.23622507e-7,7.77343962e-9], ratio [.88367687,.96838989,.99192888,.99796704], detune E/A² [.1356711,.1394484,.14043551,.14068432].
Even onsite controls exactly zero exterior energy in represented symmetric coordinates. Golden not exceptional. At smallest A, cubic E/A⁴ [.01780113,.01984258,.01990905,.01990001]; forced response agrees within .204% (not independent integrator). Absolute flux and energy tolerances do not by themselves resolve all tiny signals; direct timestep and reference ratios help. Geometry and material values investigator-selected, exact symmetry of preparation imposed, finite ring, no infinite-time theorem, no laboratory or independent CI replay, no independently generated arithmetic. Concrete test: paired resonators with equal springs, calibrated antisymmetric mode, rail pickup outside contacts; compare inversion-symmetric and asymmetric identical onsite force at matched displacement/energy, vary A, observe exterior energy scaling and separately measure harmonic content. Deliberately detune onsite stiffness as linear-leakage control. Frequency spectrum and long-time energy are future observables, not claimed measured.
 
Exact local replay (Python, NumPy):
~~~python
import numpy as np
from math import sqrt
def run(dt=.02,N=401):
 c=1.2;k=.39;w2=.25;O=sqrt(w2+k);T=80.;m=N//2
 phi=(1+sqrt(5))/2
 profiles=[np.ones(4),1/np.arange(1.,5),phi**(-np.arange(4)),np.random.default_rng(100).uniform(.2,1.2,4)]
 profiles=[b/b.sum() for b in profiles]; rows=[(i,a,kind) for i in range(4) for a in [.2,.1,.05,.025] for kind in ['cubic','even','detune','reference']]
 B=np.stack([profiles[i] for i,a,kind in rows]); A=np.array([a for i,a,kind in rows]); alpha=np.array([.3 if kind=='cubic' else 0. for i,a,kind in rows]); delta=np.array([.04 if kind=='detune' else 0. for i,a,kind in rows]); ref=np.array([kind=='reference' for i,a,kind in rows]); lam=(~ref).astype(float); alpha[ref]=.3
 J=len(rows); x=A.copy();y=np.zeros(J);p=np.zeros(J);z=p.copy();u=np.zeros((J,N));v=u.copy();ids=np.arange(m-1,m+3);ext=np.abs(np.arange(N)-m)>20;left=m-21;right=m+20;flux=np.zeros(J)
 def force(t):
  R=np.sum(B*u[:,ids],axis=1);drive=np.where(ref,A*np.cos(O*t),x)
  fx=-O*O*x-sqrt(2)*alpha*x*y-lam/2*(x**3+3*x*y*y)-delta*y
  fx[ref]=-O*O*x[ref]
  fy=-O*O*y+sqrt(2)*k*R-alpha/sqrt(2)*(drive**2+y*y*(~ref))-lam/2*(y**3+3*y*x*x)-delta*x
  fu=c*c*(np.roll(u,1,axis=1)+np.roll(u,-1,axis=1)-2*u);fu[:,ids]+=B*(sqrt(2)*k*y-2*k*R)[:,None]
  return fx,fy,fu
 def energy():
  R=np.sum(B*u[:,ids],axis=1);d=np.roll(u,-1,axis=1)-u
  H=(p*p+z*z+w2*(x*x+y*y)+k*x*x+k*(y-sqrt(2)*R)**2)/2+(v*v+c*c*d*d).sum(axis=1)/2+alpha/sqrt(2)*(x*x*y+y**3/3)+lam/8*(x**4+y**4+6*x*x*y*y)+delta*x*y
  E=(v*v/2+c*c*(d*d+np.roll(d*d,1,axis=1))/4)[:,ext].sum(axis=1)
  return H,E
 def current():
  return -c*c/2*((v[:,right]+v[:,right+1])*(u[:,right+1]-u[:,right])-(v[:,left]+v[:,left+1])*(u[:,left+1]-u[:,left]))
 H0,_=energy();err=0.;f,g,h=force(0);old=current();steps=round(T/dt)
 for j in range(steps):
  p+=dt*f/2;z+=dt*g/2;v+=dt*h/2;x+=dt*p;y+=dt*z;u+=dt*v;f,g,h=force((j+1)*dt);p+=dt*f/2;z+=dt*g/2;v+=dt*h/2
  now=current();flux+=dt*(old+now)/2;old=now
  if j%100==0 or j==steps-1:
   H,E=energy();err=max(err,np.max(np.abs((H[~ref]-H0[~ref])/H0[~ref])))
 H,E=energy();fl=np.max(np.abs(flux-E));assert err<.001 and fl<1e-5
 print('dt,N,trajectories,max rel energy,max abs flux mismatch',dt,N,J,err,fl)
 for i in range(4):
  a=A[i*16:(i+1)*16:4];e=E[i*16:(i+1)*16].reshape(4,4);rel=e[:,0]/e[:,3];scaled=e[:,0]/a**4;lin=e[:,2]/a**2
  print(i,'amplitudes',a,'E cubic',e[:,0],'E even',e[:,1],'E detune',e[:,2],'E ref',e[:,3],'cubic/A4',scaled,'cubic/reference',rel,'detune/A2',lin)
  assert np.max(e[:,1])<1e-24 and abs(rel[-1]-1)<.03 and abs(lin[-1]/lin[-2]-1)<.05
 return E
if __name__=='__main__':
 e=run();f=run(.01);g=run(.02,601);print('max abs dt refinement',max(abs(e-f)),'max rail refinement',max(abs(e-g)));assert max(abs(e-g))<1e-9 and max(abs(e-f))<1e-5
~~~
Status: analytic local symmetry and fixed-time expansion pending manager audit; numerical observations author-executed. P1/G1 OPEN. Next obligation: establish whether autonomous symmetry survives generic small even-sector perturbations or is merely an invariant preparation; evaluate transverse stability and measured harmonic energy escape. If ordinary parity is all that emerges, retire it as arithmetic selector. No fundamental discovery or broader falsification. No changes to other lanes, gates or workflows.
