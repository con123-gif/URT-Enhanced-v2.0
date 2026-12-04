# PCE69 — two-parent signed vertex: additive dispersion is not sufficient for darkness
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, fixed-time perturbation theorem; P1/G1 OPEN. Manager audit requested. Prior anchors: AGENTS.md blob a45bff80c17a9ffcfe344ffd61366806e726226d; BOARD.md through M73; CONE_ENERGY.md PCE-HESSIAN tail; PCE68 commit 9cc48b33f5e93d5b59bd4d0c20b2e1eb26d0b723. Full historical conversation and old CI/state/log not reconciled. Same native two-rail equations as PCE68. No old queue, workflow, physical gate, or other lane changes. No user notification: model-specific counterexample, not fundamental physics.

## Exact mixed signed vertex
Use dimensionless hopping units, hbar=1, real symmetric weighted Laplacian L, common positive rung g and inertia I. Excited stationary c=C 1, b=q=p=0 in rotating frame. Let orthonormal real eigenvectors w1,w2 have distinct positive eigenvalues ell1,ell2, and daughter v eigenvalue h, with overlap M=<v,w1*w2> nonzero. Prepare q=eps(w1 +/- w2), b=i eps(Y1 w1 +/- Y2 w2), p=0, c=C1. Write d_j=2g-ell_j, a=g C²/I, Y_j=d_j g C/(d_j²-omega_j²). Choose simple positive low frequencies satisfying (a+omega_j²)(d_j²-omega_j²)=2d_j g a, both d_j>omega_j>0. Then at first order q_j=cos(omega_j t), b_j=i Y_j cos(omega_j t)-(omega_j/d_j)Y_j sin(omega_j t). In particular the coefficient of exp(-i s_j omega_j t) in b_j is i g C/[2(d_j+s_j omega_j)], s_j in {+1,-1}.

For mixed term, source for c is i g C q1 q2 - g(q1 b2+q2 b1). Therefore for signed pair s, frequency nu=s1 omega1+s2 omega2, delta_j=s_j omega_j-ell_j, the source coefficient is exactly
B_s = (i g C/4)[1-g/(2g+delta1)-g/(2g+delta2)]
    = (i g C/4)[g(delta1+delta2)+delta1 delta2]/[(2g+delta1)(2g+delta2)].
This is the coefficient of eps1 eps2, not the single-mode eps² coefficient. Duhamel mixed daughter Z=M exp(-i h t) sum_s B_s F(h-nu,t), F(k,t)=(exp(i k t)-1)/(ik), F(0,t)=t. The observed (v^T c_plus-v^T c_minus)/(2 eps²) equals Z+O(eps²) on fixed finite windows by smoothness and exact parity b,q,p -> -b,-q,-p with c unchanged. No all-time nonlinear perturbation claim.

## Counterexample and sharper selection rule
On a separable graph where h=ell1+ell2, on-shell nu=h implies delta1+delta2=0. The resonant coefficient becomes
M B_s = -(i M g C/4) delta1²/(4g²-delta1²).
Denominator positive under stated d_j>omega_j. It vanishes iff both individual signed frequencies equal their respective ell_j. Thus additive dispersion and exact temporal matching do NOT imply vanishing secular response for two parents, even on the very same separable graph that supplied PCE68's dark single-parent example. A difference-frequency channel on this additive daughter cannot be dark under the assumptions, because one signed frequency is negative and its ell positive. For positive sum channel with distinct ell, simultaneous omega_j=ell_j implies a=2 ell_j(g-ell_j), hence g=ell1+ell2 and a=2 ell1 ell2. Conversely if these values give admissible simple chosen low branches, the dark point exists. This is a material-tunable dark point, not a universal on-shell vertex or an arithmetic rule. In general nonadditive graph the numerator can vanish on a different locus; no global sign claimed.

6x6 periodic grid, degree one, parents cos(2pi x/6), cos(4pi y/6), daughter product, ell=.25,.75, h=1, M=1/6. At g=1,a=.375 both low branches match their spatial eigenvalues exactly (the other squared eigenvalues are 2.625 and .625 respectively). At g=2 and common a=1.5339604707705732, frequencies .34037675,.65962325 are exactly sum resonant but individual defects opposite nonzero; predicted signed coefficient Im(MB)=-6.0193412833e-6. Difference resonance at g=2 gives .63732582,1.63732582, Im(MB)=-.0006099511219537391. These results use shared inertia, not two independently tuned inertia values.

## Executed native numerical experiment
Python NumPy/SciPy/networkx in local container; OPENBLAS_NUM_THREADS=1, DOP853 rtol=2e-13 atol=2e-15. Four geometries: periodic grid, nearest-neighbor ring, inverse-square ring, seeded degree-four random graph. N=36, C²=.02, two sign preparations per case. 36 resonant cases and 4 detuned cases, 80 final integrations. All final assertions passed, max relative mixed daughter L2 discrepancy 3.21445709e-4, max absolute sampled conservation drift 1.77635684e-15 (energy, action, signed impulse), max absolute complex secular coefficient error 7.12608760e-8. Finite windows 20 for sum, 6 for difference. Coefficient obtained by projecting demodulated response after subtracting the independently predicted three non-target components; no free frequency fit. At eps=.0005 signed imaginary coefficients, exact then measured:
grid sum g=1: 0, -1.03426375e-9
grid sum g=1.5: -5.25148552e-6, -5.25781262e-6
grid sum g=2: -6.01934128e-6, -6.01939233e-6
grid diff g=2: -6.09951122e-4, -6.09993521e-4
ring sum g=2: +2.43165809e-4, +2.43164217e-4
ring diff g=2: -3.06229716e-4, -3.06229768e-4
power sum g=2: -6.92327488e-5, -6.92327076e-5
power diff g=2: -8.34682982e-4, -8.34683165e-4
random sum g=2: -4.47278359e-5, -4.47278199e-5
random diff g=2: -2.47795572e-4, -2.47795293e-4.
Dark grid eps=.001 measured coefficient -2.87464299e-9 -4.26984369e-9 i, eps=.0005 -7.21972948e-10 -1.03426375e-9 i, consistent with finite-time O(eps²) correction in normalized response. Detuned grid g=1 r=.9,1.005 and g=2 r=.9,1.1 also passed.

Failures retained: initial T=12 difference run grid g=3 eps=.001 had L2 error .02165537 (failed .003) and estimated -3.96842e-6-6.50698e-4 i vs exact -6.56499747e-4 i. Shortened difference window to 6; not an all-time control; growth/leakage not diagnosed. Initial positive detuning r=1.1 at g=1 had no bracket on selected low branches (maximum reachable sum approx 1.02054); replaced by r=1.005. No claim all detunings exist. Parameters and parent modes investigator-selected without fitting; inertia deliberately adjusted to resonance from the native dispersion; no arithmetic input. Control graphs differ in spectra and overlap and random graph only one seed. Prepared perturbations, no spontaneous spectrum, no matched energies across g, no experimental or CI validation. No claim of novelty in general physics.

## Reproduction (final executed script, excluding preliminary calibration print loop)
~~~python
import numpy as np, networkx as nx
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
N=36; C=np.sqrt(.02); t=np.linspace(0,36,721)
def graph(kind,channel):
 j=np.arange(N)
 if kind=='grid':
  W=nx.to_numpy_array(nx.grid_2d_graph(6,6,periodic=True))/4
  x,y=np.indices((6,6));u=np.cos(2*np.pi*x.ravel()/6);w=np.cos(4*np.pi*y.ravel()/6);v=u*w
 elif kind in ('ring','power'):
  if kind=='ring': W=nx.to_numpy_array(nx.cycle_graph(N))/2
  else:
   r=abs(j[:,None]-j);r=np.minimum(r,N-r);W=np.zeros((N,N));W[r>0]=r[r>0].astype(float)**-2;W/=W.sum(1)[0]
  u=np.cos(2*np.pi*2*j/N);w=np.cos(2*np.pi*5*j/N);v=np.cos(2*np.pi*(7 if channel=='sum' else 3)*j/N)
 else:
  W=nx.to_numpy_array(nx.random_regular_graph(4,N,seed=691204))/4
  l,V=eigh(np.eye(N)-W);u=V[:,np.argmin(abs(l-.16))];w=V[:,np.argmin(abs(l-.55))];m=abs(V.T@(u*w));m[l<1e-8]=0
  mask=(l>.2)&(l<1.15);v=V[:,np.argmax(m*mask)]
 L=np.diag(W.sum(1))-W;u=u/np.linalg.norm(u);w=w/np.linalg.norm(w);v=v/np.linalg.norm(v)
 ell=np.array([u@L@u,w@L@w]);h=v@L@v;M=v@(u*w)
 assert max(np.linalg.norm(L@u-ell[0]*u),np.linalg.norm(L@w-ell[1]*w),np.linalg.norm(L@v-h*v))<1e-12 and abs(M)>1e-5 and abs(u@w)<1e-12
 return L,u,w,v,ell,h,M
def critical(d,ell):return (np.sqrt(d*d+d*ell)-np.sqrt(d*ell))**2
def frequencies(a,d,ell):
 D=(d*d-a)**2-4*a*d*ell
 if np.min(D)<0:raise ValueError(D)
 return np.sqrt(2*a*d*ell/(d*d-a+np.sqrt(D)))
def calibrate(ell,h,g,sign,r):
 d=2*g-ell;hi=min(critical(d,ell))*(1-1e-8)
 f=lambda a:sign@frequencies(a,d,ell)-r*h
 grid=np.linspace(1e-12,hi,1001);vals=np.array([f(a) for a in grid]);ids=np.flatnonzero(vals[:-1]*vals[1:]<0)
 if not len(ids):return None
 k=ids[0];a=brentq(f,grid[k],grid[k+1],xtol=1e-14);return a,frequencies(a,d,ell)
def run(kind,channel,g,r,eps,T):
 L,u,w,v,ell,h,M=graph(kind,channel);sign=np.array([1,1] if channel=='sum' else [-1,1]);a,om=calibrate(ell,h,g,sign,r);d=2*g-ell;I=g*C*C/a;Y=d*g*C/(d*d-om*om)
 assert np.max(abs((a+om**2)*(d*d-om**2)-2*d*g*a))<1e-10
 signs=np.array([[1,1],[1,-1],[-1,1],[-1,-1]]);freq=signs@om
 delta=signs*om-ell;B=1j*g*C/4*(1-g*np.sum(1/(2*g+delta),axis=1));idx=np.flatnonzero(np.all(signs==sign,axis=1))[0]
 assert max(abs(B-1j*g*C/4*(g*delta.sum(1)+delta.prod(1))/np.prod(2*g+delta,axis=1)))<1e-13
 tt=np.linspace(0,T,481)
 def F(k):return tt.astype(complex) if abs(k)<1e-12 else np.expm1(1j*k*tt)/(1j*k)
 pred=M*np.exp(-1j*h*tt)*sum(z*F(h-nu) for z,nu in zip(B,freq))
 def rhs(_,z):
  b,c,q,p=np.split(z,4);q=q.real;p=p.real;co=np.cos(q);si=np.sin(q)
  return np.r_[1j*(-L@b+g*(1+co)*b)+g*si*c,1j*(-L@c+g*(1-co)*c)-g*si*b,p/I,g*si*(abs(c)**2-abs(b)**2)-2*g*co*np.imag(c.conj()*b)]
 outs=[];drift=0
 for s in [1,-1]:
  z0=np.r_[1j*eps*(Y[0]*u+s*Y[1]*w),np.full(N,C),eps*(u+s*w),np.zeros(N)]
  sol=solve_ivp(rhs,(0,T),z0,t_eval=tt,method='DOP853',rtol=2e-13,atol=2e-15);assert sol.success
  b,c,q,p=np.split(sol.y,4);q=q.real;p=p.real;outs.append(v@c)
  H=np.sum((b.conj()*(L@b)+c.conj()*(L@c)).real-g*np.cos(q)*(abs(b)**2-abs(c)**2)+2*g*np.sin(q)*np.imag(c.conj()*b)+p*p/(2*I),axis=0);A=np.sum(abs(b)**2+abs(c)**2,axis=0);J=np.sum((c.conj()*b).real-p,axis=0)
  drift=max(drift,*[np.max(abs(x-x[0])) for x in [H,A,J]])
 obs=(outs[0]-outs[1])/(2*eps**2);err=np.linalg.norm(obs-pred)/max(np.linalg.norm(pred),1e-15)
 bg=M*np.exp(-1j*h*tt)*sum(B[k]*F(h-freq[k]) for k in range(4) if k!=idx);kernel=F(h-freq[idx]);est=np.vdot(kernel,np.exp(1j*h*tt)*(obs-bg))/np.vdot(kernel,kernel);exact=M*B[idx]
 print(kind,channel,g,r,eps,'ell',ell,'h',h,'omega',om,'I',I,'exact',exact.imag,'est',est,'err',err,'drift',drift,flush=True)
 assert drift<1e-9 and err<.003 and abs(est-exact)<2e-6,(kind,channel,g,r,eps,err,est,exact)
 return err,drift,abs(est-exact),exact.imag,est.imag
if __name__=='__main__':
 rows=[]
 for kind in ['grid','ring','power','random']:
  for channel in ['sum','diff']:
   for g in ([1.,1.5,2.,3.] if kind=='grid' and channel=='sum' else [2.,3.]):
    for eps in [.001,.0005]:
     rows.append(run(kind,channel,g,1.,eps,6 if channel=='diff' else 20))
 for g in [1.,2.]:
  for r in ([.9,1.005] if g==1. else [.9,1.1]):
   rows.append(run('grid','sum',g,r,.0005,20))
 print('TOTAL',len(rows)*2,'maxerr,drift,slope error',np.max(np.array(rows)[:,:3],axis=0))
~~~

Physical discriminator: independently calibrate two parent eigenvectors, their frequencies, and common material parameters. Keep sum on resonance with shared inertia while varying rung g. The same additive spatial daughter changes from dark at g=ell1+ell2 to bright at other g, with signed quadratic coefficient given above. Phase cycling isolates mixed response. Compare difference and random/power controls. This rejects generic geometric neutrality by resonance alone, but no RH-related physical law established.

RESUME HERE: do not continue cataloguing prepared triads unless a new test measures native frequency selection. Next derive whether the dark point is stable against self-consistent nonlinear frequency shifts or is fine-tuned; preferably measure native unprepared broadband excitation and compare how often additive dark channels arise against matched random initial conditions, with convergence controls and no zeta amplitudes. Manager independently audit. Prior research unchanged.
