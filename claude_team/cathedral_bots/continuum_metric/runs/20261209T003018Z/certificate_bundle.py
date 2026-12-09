"""Full collective portal vacuum in the isometric hidden-Yukawa extension.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py NOV7.py v61.py
No rail, measured data or fitted parameter; see report for assumptions.
"""
import sys,hashlib,itertools as it
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize

def blob(p):
 b=Path(p).read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
assert blob(sys.argv[1])=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
assert blob(sys.argv[2])=='7d34dc24a88d2d809e2bab85c1a8073bf61ff94c'
# Geometry only; omit rail definitions before running the native prefix.
s=Path(sys.argv[1]).read_text().split('# For any 50-component')[0]
s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta=')))
d={};exec(compile(s,sys.argv[1],'exec'),d)
import runpy
v=runpy.run_path(sys.argv[2]);r=float(v['R_EXACT']);print('source blobs',blob(sys.argv[1]),blob(sys.argv[2]),'Wilson r',r)
C,P3,P5,E,I,V,F=[d[x] for x in ('C','P3','P5','Eglobal','Iico','points','faces')]
ix=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in d['geom'].values()]); K=(d['D']@d['D']+d['Cbridge'])[np.ix_(ix,ix)]
# Eliminate 42 complementary coordinates; one native constant is a harmless zero.
Q=null_space(E.T);A=Q.T@K@Q; B=Q.T@K@E; X=-np.linalg.pinv(A,hermitian=True)@B
R=E+Q@X;Keff=R.T@K@R
assert np.linalg.norm(E.T@R-np.eye(8))<1e-12 and np.linalg.norm(Q.T@K@R)<1e-11
assert np.linalg.eigvalsh(Keff).min()>0
print('Keff eigenvalues',np.linalg.eigvalsh(Keff))
# Actual Q161 exact hidden quartet -> 3x3 oriented face map.
_,U=np.linalg.eigh(C.T@(P3*P5)@C);lo,hi=U[:,-6:-3],U[:,-3:]
T=[]
for f in F:
 i,j,k=f
 if np.linalg.det(V[[i,j,k]])<0:j,k=k,j
 O=np.zeros((12,12))
 for a,b in [(i,j),(j,k),(k,i)]:O[a,b]+=1;O[b,a]-=1
 T.append((lo.T@O@hi).reshape(9,order='F'))
T=np.array(T).T;cent=np.array([V[f].sum(0) for f in F]);W=np.zeros((20,20))
for i,j in it.product(range(20),repeat=2):
 a=sum(V[k]@np.cross(cent[i],cent[j]) for k in set(F[i])&set(F[j]));W[i,j]=np.sign(a) if abs(a)>1e-10 else 0
assert np.linalg.norm(T.T@T-1.5*P3)<1e-10 and np.linalg.norm(W@W+15*(P3+P5))<1e-10
Y3=np.sqrt(2/3)*T@P3;Y5=np.sqrt(2/45)*T@W@P5
assert np.linalg.norm(Y3.T@Y3-P3)<1e-10 and np.linalg.norm(Y5.T@Y5-P5)<1e-10
L=C@I; l3=2/9;l5=7/32

def band(n):
 p=2*np.pi*(np.indices((n,)*3).reshape(3,-1).T+.5)/n
 w=r*np.sum(1-np.cos(p),axis=1);return np.sum(np.sin(p)**2,axis=1)+w*w

def factory(n,b,mode):
 e2=band(n);e0=np.sqrt(e2); M=Y3+1j*Y5 if mode=='complex' else Y3
 def eval(u,out=False):
  a=L@u;f=a*a;h3=P3@f;h5=P5@f;Y=(M@f).reshape(3,3,order='F');P,m,Qh=np.linalg.svd(Y,full_matrices=False)
  en=np.sqrt(e2[:,None]+m*m);sea=np.mean(np.sum(m*m/(en+e0[:,None]),axis=1));G=(P*(m*np.mean(1/en,axis=0)))@Qh
  E0=.5*u@Keff@u+l3*(h3@h3)+l5*(h5@h5)-4*b*sea
  grad=Keff@u+2*L.T@(a*(2*l3*h3+2*l5*h5-4*b*np.real(M.conj().T@G.reshape(9,order='F'))))
  return (E0,grad,m,np.linalg.norm(h3),np.linalg.norm(h5)) if out else (E0,grad)
 return eval

def hess(fun,u):
 eps=1e-5;H=np.column_stack([(fun(u+eps*e)[1]-fun(u-eps*e)[1])/(2*eps) for e in np.eye(8)]);assert np.linalg.norm(H-H.T)<1e-5;return (H+H.T)/2
rng=np.random.default_rng(20261209); saved={}
for mode in ('complex','P3'):
 for b in (1,8):
  fun=factory(8,b,mode);u=rng.normal(size=8);z=rng.normal(size=8);eps=1e-6;assert abs((fun(u+eps*z)[0]-fun(u-eps*z)[0])/(2*eps)-fun(u)[1]@z)<2e-6
  starts=[np.zeros(8)]+[rng.normal(size=8)*s for s in (1.,4.,12.) for _ in range(8)]
  runs=[minimize(fun,u,jac=True,method='BFGS',options={'gtol':2e-8,'maxiter':400}) for u in starts]
  best=min(runs,key=lambda t:t.fun);u=best.x
  print('search',mode,b,'starts',len(runs),'stationary',sum(np.linalg.norm(t.jac)<1e-5 for t in runs),'distinct energies',np.unique(np.round([t.fun for t in runs],6)))
  for n in (8,16,32):
   fn=factory(n,b,mode);sol=minimize(fn,u,jac=True,method='BFGS',options={'gtol':2e-8,'maxiter':400});u=sol.x;val,g,m,h3,h5=fn(u,True);ev=np.linalg.eigvalsh(hess(fn,u));assert np.linalg.norm(g)<1e-5 and ev.min()>-1e-5
   k=2*np.pi/n;w=r*(1-np.cos(k));E2=m*m+np.sin(k)**2+w*w; speed=np.sqrt((E2-m*m)/k**2)
   print('vacuum',mode,b,n,'F',val,'norm',np.linalg.norm(u),'m',m,'h3 h5',h3,h5,'hess',ev,'gradient',np.linalg.norm(g),'fermion curvature',speed)
  saved[(mode,b)]=u
print('ALL ASSERTIONS PASSED')
# All-wavevector static portal stability in the conditional onsite scalar
# model. q-dependent fermion Hessian relative to the exactly same q=0
# derivative; no new spatial gradient coefficient needed for this test.
from scipy.optimize import brentq
for (mode,b),u in saved.items():
 M=Y3+1j*Y5 if mode=='complex' else Y3
 Y=(M@(L@u)**2).reshape(3,3,order='F');P,m,Qh=np.linalg.svd(Y,full_matrices=False);Qh=Qh.conj().T
 def off(Y):return np.block([[np.zeros((3,3)),Y],[Y.conj().T,np.zeros((3,3))]])
 D=off(Y);Vv=np.array([off((M@(2*(L@u)*L[:,a])).reshape(3,3,order='F')) for a in range(8)])
 Js=[]
 for j in range(3):
  p=np.zeros((6,2),complex);p[:3,0]=P[:,j];p[3:,1]=Qh[:,j];Js.append(p@p.conj().T)
 G=np.zeros((3,3,8,8));Bmat=G.copy()
 for j,k in it.product(range(3),repeat=2):
  for a,c in it.product(range(8),repeat=2):
   G[j,k,a,c]=np.trace(Js[j]@Vv[a]@Js[k]@Vv[c]).real
   Bmat[j,k,a,c]=np.trace(Js[j]@D@Vv[a]@Js[k]@D@Vv[c]).real
 n=8;p=2*np.pi*(np.indices((n,)*3).reshape(3,-1).T+.5)/n;dvec=np.column_stack((np.sin(p),r*np.sum(1-np.cos(p),axis=1)));Ek=np.sqrt(np.sum(dvec*dvec,axis=1)[:,None]+m*m)
 # Exact spin trace after projecting both generation singular channels.
 def response(q):
  ix=np.roll(np.arange(n**3).reshape((n,)*3),tuple(-x for x in q),axis=(0,1,2)).ravel();Ep=Ek[ix];dot=np.sum(dvec*dvec[ix],axis=1);prod=Ek[:,:,None]*Ep[:,None,:];den=Ek[:,:,None]+Ep[:,None,:]
  a=np.mean((1+dot[:,None,None]/prod)/den,axis=0);c=np.mean(1/(prod*den),axis=0)
  S=np.einsum('jk,jkab->ab',a,G)-np.einsum('jk,jkab->ab',c,Bmat);return (S+S.T)/2
 # Independent q=0 derivative: subtract known exact tadpole and bare Hessian.
 def baregrad(u):
  z=L@u;f=z*z;return Keff@u+4*L.T@(z*(l3*(P3@f)+l5*(P5@f)))
 h0=hess(factory(n,b,mode),u);hbare=hess(lambda z:(0,baregrad(z)),u)
 mgrad=(P*(m*np.mean(1/Ek,axis=0)))@Qh.conj().T
 tad=-8*b*L.T@np.diag(np.real(M.conj().T@mgrad.reshape(9,order='F')))@L
 s0=response((0,0,0));err=np.linalg.norm(h0-(hbare+tad-2*b*s0));assert err<2e-4,(mode,b,err)
 evmin=min(np.linalg.eigvalsh(h0+2*b*(s0-response(q))).min() for q in it.product(range(n),repeat=3))
 assert evmin>0;print('full spatial Hessian',mode,b,'grid',n,'min',evmin,'uniform trace derivative error',err)
 # Photon in native Gaussian temporal slab + one-loop fixed path response.
 # For axial momentum and transverse y, the two Walsh components give A,J.
 qsq=1. if b==1 else 8/3
 for n in (8,16,32):
  p=2*np.pi*(np.indices((n,)*3).reshape(3,-1).T+.5)/n;k=2*np.pi/n;pp=p+np.array([k,0,0]);
  def dv(p,m):return np.column_stack((np.sin(p),np.full(len(p),m),r*np.sum(1-np.cos(p),axis=1)))
  j=np.column_stack((np.zeros(len(p)),np.cos(p[:,1]),np.zeros((len(p),2)),r*np.sin(p[:,1])));j2=np.sum(j*j,axis=1);terms=[];static=0.;toron=0.
  for mu in m:
   d=dv(p,mu);dp=dv(pp,mu);E=np.linalg.norm(d,axis=1);Ep=np.linalg.norm(dp,axis=1);x=d/E[:,None];y=dp/Ep[:,None];xj=np.sum(x*j,axis=1);yj=np.sum(y*j,axis=1);T=2*(j2*(1+np.sum(x*y,axis=1))-2*xj*yj);T0=4*(j2-xj*xj);gap=E+Ep
   seag=np.mean(4*(np.sin(p[:,1])**2-d[:,-1]*r*np.cos(p[:,1]))/E)
   static+=qsq*(seag-np.mean(2*T/gap));toron+=qsq*(seag-np.mean(T0/E));terms.append((T,gap))
  c=np.cos(k/2);g=2*np.sin(k/2);a1=4*np.cos(k/4)**2/(6-2*c);a2=4*np.sin(k/4)**2/(6+2*c);J=a1-a2;A=2-a1-a2+g*g/4
  def inv(w):
   z=1-np.cosh(w);dyn=0.
   for T,gap in terms:
    t=np.exp(-gap);dyn+=qsq*np.mean(T*2*(1-t*t)*z/(gap*gap*((1-t)**2+2*t*z)))
   return 2*(A-J*np.cosh(w))+static+dyn
  assert inv(0)>0 and inv(2*k)<0
  pole=brentq(inv,0,2*k);print('conditional photon',mode,b,n,'E/k',pole/k,'bare',np.arccosh(A/J)/k,'toron',toron,'static',static)
print('ALL EXTENDED ASSERTIONS PASSED')

# REPORT AND EXACT CAPTURED STDOUT
# # Full collective portal vacuum and all-wavevector stability (conditional)
# 2026-12-09, continuum_metric. Manager replay requested. No physical gate closure or notification candidate.
# 
# ## Continuity and provenance
# Read branch newtons-cathedral AGENTS.md (a45bff80c17a9ffcfe344ffd61366806e726226d), Claude STATE (dd68baf057d534da9f1b36a4f01bb2ca747f2c00) and leading docs/RESEARCH_STATE.md (3e308e61b16e9b270f3ad036d564d14143ebaafd). All seven named Dec 8 private packages retrieved; source native-curvature and final-two report read, original-action report inspected and remaining package headings checked (not full historical review). Private checkpoint search returned 173208Z (full report), 152347Z (search snippets) and partial later records. Public latest bundle 233002Z blob 216d14af0964150ac50064328304cfc11a1b8856 retrieved but its compressed report not decoded in this run. Manager README 000932Z c1b57c6a0da41edddbb2b24a9a36830534379470, integration HANDOFF 000254Z b8c1cb11587bd2fa75771a73e2980ab547cf4692, gauge 001838Z certificate 122db7beee4be10c6b48fd617c1eaa37af77d830 read. Prior 173208Z uniform radial one-ray five-channel calculation and positive Gaussian photon slab reused; this is a different full collective eight-coordinate vacuum with the hidden quartet isometric Yukawa bridge. Native Q161 exact hidden 4 Yukawa certificate (research_archive/2026-11-17_q161_exact_hidden4_yukawa_isometry/Q161_EXACT_HIDDEN4_TO_YUKAWA_PHYSICS_CERT.py, blob 60047575d4d73d5838ded9789ba2d303466c6e67) read, independently reconstructs its numeric Gram in this certificate. No RH work, no source changes.
# 
# ## Candidate and proof of uniform vacuum existence
# Use real vertex fields v, collective u=Eglobal^T v, K=(D^2+Cbridge)_vertex. Write v=Eglobal u+Qw where Q spans the orthogonal complement. Minimizing the native quadratic energy gives w=-A^+B u, A=Q^T K Q, B=Q^T K Eglobal. K positive semidefinite implies range B subset range A (if x in ker A, (Qx)^T K Qx=0 implies KQx=0). Thus R=Eglobal-Q A^+B and K_eff=R^T K R; additive kernel of K is quotiented. Numeric K_eff strictly positive. Actual h_s=P_s(C Iico u)^2, with elementwise square. Using the oriented face circulation map T and W verified by original Q161 Gram, choose Y= sqrt(2/3) T h3 + i sqrt(2/45) T W h5, reshaped as 3x3. The real norm equals ||h3||²+||h5||² exactly. This real-linear isometric hidden bridge is a new neutral mass hypothesis, not the archived charged EW Higgs embedding. P3-only is a separate control, both use the same positive quartic. Both set unit source gains rather than inserted rail factors. No Delta used. Static, uniform and no clock holonomy assumed: original OCT28 history elimination then fixes l3=1/4-1/(2*18)=2/9, l5=1/4-1/(2*16)=7/32. All 50 real vertex coordinates allowed, other cochains frozen at zero (vertex block does not mix in D²+Cbridge); complex orientation, dynamic history, charge/Higgs vacuum selection unresolved.
# 
# Use earlier conditional graded 3D spatial Wilson Hamiltonian H(p)=alpha.sin p tensor I + beta tensor (D_Y+W_p Gamma), D_Y=[[0,Y],[Y†,0]], Gamma=diag(I3,-I3), W_p=r sum(1-cos p), r=v61 R_EXACT. Gauge covariant Peierls completion at fixed neutral mass, second-quantized finite Hermitian Hamiltonian has positive exp(-H) transfer; no Gauss-projected interacting vacuum claimed. H²=I4 tensor (D_Y²+|sin p|²+W_p²), four negative bands per singular pair. Filling negative levels and subtracting the fixed zero-field sea gives F(u)=.5 u^T K_eff u+l3||h3||²+l5||h5||²-4 b avg_p sum_j(sqrt(e_p²+sigma_j²)-e_p). b=1,8 are single charged triplet and unselected common-source eight-carrier Q96 counting controls. The sea magnitude <=4b sum sigma <=4b sqrt(3) ||Y||F, and l_min ||h||²-4b sqrt(3)||h|| >= -12 b²/l_min. Thus coercive on collective quotient, global minimum exists at each finite grid (and continuous BZ by same bound); evaluated nonzero negative minima prove that global minimizer cannot be zero for each tested model/grid. No numerical guarantee of global minimizer location. No arbitrary negative quadratic input. Source eigenvalues derived from native geometry; canonical time, equal gain and actual fermion sea counting are hypotheses.
# 
# ## Finite-momentum stability and response
# For u fixed at found uniform minimum, let V_a=∂D_Y/∂u_a, J_j the two-dimensional internal singular-channel projector and E_j(p)=sqrt(e_p²+sigma_j²). Write G_jk,ab=Re Tr(J_j V_a J_k V_b), B_jk,ab=Re Tr(J_j D_Y V_a J_k D_Y V_b). Spin trace of P_-(p) beta V_a P_+(p+q) beta V_b gives G(1+d_p.d_pq/(EE'))-B/(EE'), where d=(sin p,W_p); uses {Gamma,D_Y}={Gamma,V_a}=0, and odd spin traces vanish. Static response S(q) is momentum average divided by E+E'; Hessian at each q is H(0)+2b(S(0)-S(q)) because local classical and tadpole terms do not change with q in onsite model. Independently check H(0)=Hbare+tadpole-2bS(0) using derivatives of the energy. This calculates the full 8x8 collective static Hessian at all 512 grid momenta, not only axial radial test. Onsite scalar/history model (no independently derived spatial link scalar propagation); extra positive Dirichlet terms would not decrease this Hessian but are not included. Hessian of eliminated 42 coordinates positive on kernel quotient. Results numerical, not interval-certified.
# 
# For axial photon q=(k,0,0) transverse y, native DEC Gaussian slab in prior 173208Z has A=2-a1-a2+g²/4, J=a1-a2, a1=4 cos²(k/4)/(6-2 cos(k/2)), a2=4 sin²(k/4)/(6+2 cos(k/2)), g=2 sin(k/2), from two Walsh temporal diagonal modes. Bare inverse 2(A-J cosh omega). Add actual fixed-path one-loop transverse current using Peierls derivative j=(0,cos py,0,0,r sin py), d=(sin p,m,Wp), normalized d/E. Pair trace T=2[j²(1+u.u')-2(u.j)(u'.j)], gap dE=E+E'. Seagull = avg 4(sin² py-Wp r cos py)/E. No subtracting finite toron response by hand. Unit time slice piecewise constant source prior connected kernel: dynamic factor 2(1-t²)(1-cosh omega)/(dE²[(1-t)²+2t(1-cosh omega)]), t=e^-dE. Add q² charge multiplicities 1 or 8/3 to static+dynamic, solve below threshold. Native bare weight unit at tau=1, not physically selected. Photon is RPA only; fermion is frozen uniform tree pole not fully dressed, common speed not demonstrated. These approximations do not incorporate compact nonflat gauge determinant, no full interaction vacuum claimed.
# 
# ## Executed output and decisions
# 100 multistarts, 12 refined uniform cases at n=8,16,32, four all-wavevector scans, 12 photon RPA poles. All final assertions passed locally; one of 25 P3 b=8 starts failed gradient tolerance (retained in distinct energy list, not selected minimum). Equal singular values emerge numerically at selected minima in every case, but not proven symmetry-protected or unique. All gaps are heavy in lattice units. Full scalar stability at the tested grid is constructive beyond frozen ray model; photon and fermion low momentum differ even at finest sampled size. No measured comparisons; source coefficients not fit. Exact captured stdout appended to certificate or in results.txt. Neither infinite physical cutoff removal nor absolute charge, population or light hierarchy solved. No independent manager reproduction yet.
# 
# Reproduce with NumPy/SciPy using `OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/cathedral_constructed_joint_dynamics_2026_11_07.py /path/to/Newton_Cathedral_Full_v61.py`; pinned hashes verified before execution. Source paths: research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py and research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py. Next: derive flavor symmetry-breaking through the separately normalized five-dimensional vertex source with a positive native dynamical stabilizer rather than introducing a tuned relative coefficient; compute a gauge-projected dressed charged pole around the best stable vacuum and update connected photon response. A distinct weak-source dynamical alternative is to retain the actual time-dependent history kernel and compute dressed, rather than instantaneous, mass. Manager should independently replay all-wavevector trace and check if equal singular values follow a norm-maximization identity. No notification.

# source blobs 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 7d34dc24a88d2d809e2bab85c1a8073bf61ff94c Wilson r 0.355508034923519
# Keff eigenvalues [2.40385148 2.40385148 2.40385148 3.20976637 3.20976637 3.20976637
#  3.24137931 3.24137931]
# search complex 1 starts 25 stationary 25 distinct energies [-17.342923 -16.971156 -16.755753 -16.042233 -15.647725   0.      ]
# vacuum complex 1 8 F -17.34292268239097 norm 3.5091994893431155 m [6.97033964 6.97033961 6.97033959] h3 h5 11.90738523962 1.9927567936359487 hess [ 2.43518858  2.61860165  3.28632804  5.14595554 11.76006354 13.08263327
#  17.21411955 20.12881098] gradient 1.2831101225068563e-07 fermion curvature [0.91002538 0.91002538 0.91002538]
# vacuum complex 1 16 F -17.345482225247096 norm 3.5091994877734245 m [6.97033962 6.97033961 6.97033959] h3 h5 11.907385234743579 1.9927568013244379 hess [ 2.43518858  2.61860164  3.28632804  5.14595555 11.76006362 13.08263327
#  17.21411958 20.12881108] gradient 5.3879422865049726e-08 fermion curvature [0.97692885 0.97692885 0.97692885]
# vacuum complex 1 32 F -17.345556699991477 norm 3.5091994877734245 m [6.97033962 6.97033961 6.97033959] h3 h5 11.907385234743579 1.9927568013244379 hess [ 2.43518858  2.61860165  3.28632804  5.14595555 11.7600636  13.08263329
#  17.2141196  20.128811  ] gradient 5.387950723015538e-08 fermion curvature [0.99419574 0.99419574 0.99419574]
# search complex 8 starts 25 stationary 25 distinct energies [-3132.315412 -3128.528459 -3126.352365 -3123.617401 -2994.97239
#  -2990.735381 -2989.180026     0.      ]
# vacuum complex 8 8 F -3132.315411953688 norm 11.127021682016874 m [70.2267639  70.22676379 70.22676369] h3 h5 119.91605472321159 20.384672644081345 hess [  3.11224586   5.02764464   5.64346859   7.64383861 107.51654695
#  122.46548624 157.2541012  215.70415502] gradient 7.978210809528823e-07 fermion curvature [0.91002538 0.91002538 0.91002538]
# vacuum complex 8 16 F -3132.335888354407 norm 11.127021681042635 m [70.22676387 70.2267638  70.22676369] h3 h5 119.91605470533582 20.3846726464484 hess [  3.11224586   5.02764466   5.64346855   7.64383861 107.51654715
#  122.46548611 157.25410134 215.7041549 ] gradient 4.5156521389195715e-07 fermion curvature [0.97692885 0.97692885 0.97692885]
# vacuum complex 8 32 F -3132.3364841523626 norm 11.127021681042635 m [70.22676387 70.2267638  70.22676369] h3 h5 119.91605470533582 20.3846726464484 hess [  3.11224588   5.02764466   5.64346859   7.64383859 107.51654683
#  122.46548575 157.25410124 215.70415527] gradient 4.515655744211422e-07 fermion curvature [0.99419574 0.99419574 0.99419574]
# search P3 1 starts 25 stationary 25 distinct energies [-16.355671 -15.994067 -15.782371 -15.510435   0.      ]
# vacuum P3 1 8 F -16.355670643036973 norm 3.5149952007024945 m [6.7730738  6.7730738  6.77307379] h3 h5 11.731307943028282 1.7605061965791742 hess [ 2.42584469  4.99651516  5.00302543  6.07038897 10.89801574 17.29485382
#  17.90824977 20.49735915] gradient 3.015304007650846e-08 fermion curvature [0.91002538 0.91002538 0.91002538]
# vacuum P3 1 16 F -16.358230184337017 norm 3.5149952031779605 m [6.77307381 6.77307381 6.77307381] h3 h5 11.731307959556052 1.760506199062224 hess [ 2.4258447   4.99651517  5.00302545  6.07038896 10.8980158  17.29485398
#  17.9082499  20.49735935] gradient 1.3518234557918294e-08 fermion curvature [0.97692885 0.97692885 0.97692885]
# vacuum P3 1 32 F -16.358304659081405 norm 3.5149952031779605 m [6.77307381 6.77307381 6.77307381] h3 h5 11.731307959556052 1.760506199062224 hess [ 2.4258447   4.99651517  5.00302546  6.07038896 10.89801581 17.29485395
#  17.90824986 20.49735927] gradient 1.3518333844426502e-08 fermion curvature [0.99419574 0.99419574 0.99419574]
# search P3 8 starts 25 stationary 24 distinct energies [-3076.79125  -3073.196708 -3071.022305 -3068.094649     0.      ]
# vacuum P3 8 8 F -3076.7912495560186 norm 11.946413138735586 m [69.22176724 69.22176693 69.22176671] h3 h5 119.89561736024761 12.900878649934693 hess [  3.08134585   9.04089485  16.26736006  18.71284836  73.06711886
#  223.19399605 237.49948717 249.11690274] gradient 7.234506552139754e-06 fermion curvature [0.91002538 0.91002538 0.91002538]
# vacuum P3 8 16 F -3076.811725956736 norm 11.946413138735586 m [69.22176724 69.22176693 69.22176671] h3 h5 119.89561736024761 12.900878649934693 hess [  3.08134587   9.04089485  16.26736007  18.71284836  73.06711883
#  223.19399611 237.49948731 249.11690281] gradient 7.234508999631612e-06 fermion curvature [0.97692885 0.97692885 0.97692885]
# vacuum P3 8 32 F -3076.8123217546918 norm 11.946413138735586 m [69.22176724 69.22176693 69.22176671] h3 h5 119.89561736024761 12.900878649934693 hess [  3.08134588   9.04089488  16.26736004  18.71284836  73.06711899
#  223.19399597 237.49948505 249.11690143] gradient 7.234532187813748e-06 fermion curvature [0.99419574 0.99419574 0.99419574]
# ALL ASSERTIONS PASSED
# full spatial Hessian complex 1 grid 8 min 2.435188581955569 uniform trace derivative error 1.1533400084752535e-08
# conditional photon complex 1 8 E/k 0.9822166154193523 bare 0.9977306276413187 toron 1.543204659615327e-07 static 0.0014903862218882957
# conditional photon complex 1 16 E/k 0.9843291026909217 bare 0.9992557868745702 toron 2.7755575615628914e-16 static 0.0003877383746108132
# conditional photon complex 1 32 E/k 0.9850104141903596 bare 0.999802890706674 toron 1.6653345369377348e-16 static 9.790412004534454e-05
# full spatial Hessian complex 8 grid 8 min 3.1122458690735306 uniform trace derivative error 3.14930663153413e-07
# conditional photon complex 8 8 E/k 0.9972565411611993 bare 0.9977306276413187 toron 4.3169171940841495e-14 static 4.1805447871986106e-06
# conditional photon complex 8 16 E/k 0.9987982125756072 bare 0.9992557868745702 toron 0.0 static 1.0865006246733402e-06
# conditional photon complex 8 32 E/k 0.9993490493678584 bare 0.999802890706674 toron 1.850371707708594e-17 static 2.742608960308127e-07
# full spatial Hessian P3 1 grid 8 min 2.4258446984656516 uniform trace derivative error 1.1442091414348823e-08
# conditional photon P3 1 8 E/k 0.9814149265619336 bare 0.9977306276413187 toron 1.875173619714232e-07 static 0.0016176372930327143
# conditional photon P3 1 16 E/k 0.9835586495839949 bare 0.9992557868745702 toron 3.3306690738754696e-16 static 0.00042086626465998034
# conditional photon P3 1 32 E/k 0.984247142826997 bare 0.999802890706674 toron 5.551115123125783e-17 static 0.00010627075667218877
# full spatial Hessian P3 8 grid 8 min 3.0813458532501077 uniform trace derivative error 3.5697843943958126e-07
# conditional photon P3 8 8 E/k 0.9972427448359086 bare 0.9977306276413187 toron 4.775809377595881e-14 static 4.365190807450088e-06
# conditional photon P3 8 16 E/k 0.9987848999955887 bare 0.9992557868745702 toron 0.0 static 1.1344894902583687e-06
# conditional photon P3 8 32 E/k 0.9993358462305366 bare 0.999802890706674 toron 0.0 static 2.8637455368185627e-07
# ALL EXTENDED ASSERTIONS PASSED
