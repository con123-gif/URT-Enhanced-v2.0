# PCE78 — exact nonlinear one-port ambiguity, cubic two-port discriminator
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated finite model. P1/G1 OPEN. Manager audit requested through this note; no direct dispatch or independent audit claimed. Preflight: root AGENTS, dedicated BOARD through M82, main CONE_ENERGY.md (PCE1–3 and stationary Hessian), PCE77 full note at 4933443800b6fc52404ddf01921c877877b764c9, PCE74/75 full commit diffs a75f0feefde297ed3dda8c3a9470d3cbe033ed7d and 4d8a2a3d7362a71559ac3c09bf10f8c94025c2bd. PCE73 equitable bipartition theorem is prior work; here the new scope is the rooted distance partition and a nonlinear two-site discriminator for a linearly indistinguishable pair. Read beginnings of research state/log/protocol/continuity; CI summary PASS at 33429ff, unrelated to this certificate. Full historical transcripts and all auxiliary records not reconciled. No changes to old gates, protected workflows, schedules, registry or other owner files.

## Full nonlinear equivalence, not merely linear cospectrality
Use PCE75 Hamiltonian in reference units hbar=1, g>0, uniform I=m>0, a>0, K=kappa L (kappa>=0), with two complex polarization fields b,c and rotor q,p. Rotating-frame equations (remove common exp(igt)):
b'=-i L b+i g(cos q-1)b+g sin(q)c,
c'=-i L c-i g(cos q+1)c-g sin(q)b,
q'=p/m, p'=g sin(q)(|c|²-|b|²)+2g cos(q) Im(conj(b)c)-Kq.
All nonlinear products sitewise. Conserved physical energy H=b*Lb+c*Lc-g sum[cos q (|b|²-|c|²)+2 sin q Im(conj(b)c)]+q^TKq/2+||p||²/(2m), action sum(|b|²+|c|²), charge sum(p-Re(conj(b)c)). Energy bounded below at fixed action; p bounded on finite trajectories, q grows at most linearly, so finite-time smooth solutions exist globally. No arithmetic inputs.

Rook and Shrikhande adjacency W as in PCE77, W²=4Id+2J and W1=6 1; each is a strongly regular graph with parameters (16,6,2,2). For any root e_i, P=[e_i,W e_i,1-e_i-W e_i] is the indicator matrix of the disjoint root, neighbor and nonneighbor cells with sizes (1,6,9). Exact W P=P Q with common quotient Q=[[0,6,0],[1,2,3],[0,2,4]]. Thus L P=P(6Id-Q). The range of P is closed under arbitrary sitewise functions and products. Every native solution initialized cell-constant stays in range P for all time by uniqueness, with identical quotient ODE on both geometries. This includes the aligned ground with a finite mechanical impulse at one site (no linearization), arbitrary time-dependent root-only torque, arbitrary root-only polarization perturbation, and any cell-constant initial state matched between systems. All single-root histories and cell-weighted sums of onsite observables are identical. For any cell-constant complex vectors x=P X,y=P Y, x*Ly=X*diag(1,6,9)(6Id-Q)Y; therefore wave and elastic sector energies and their time derivatives (signed exchange) are identical, including at arbitrarily large excitation. This is an exact obstruction to recovering geometry by driving a single port more strongly. It extends the PCE77 linear local ambiguity to a native nonlinear system, not an assertion about every graph inverse problem or unprepared symmetry.

## A two-site nonlinear probe distinguishes the pair
Drive adjacent roots i=(0,0),j=(0,1) with same instantaneous mechanical impulse h each, s=e_i+e_j. Rook common neighbors (0,2),(0,3) share an edge, Shrikhande common neighbors (1,1),(3,0) do not. These two graphs have identical restriction of every polynomial in L to the chosen two ports (since W²=4Id+2J and W1=6 1), hence identical linear collocated and cross responses, not only diagonal spectra. The nonlinear signal can depend on products of propagated fields, outside the adjacency algebra acting on the input. No eigenmode preparation. Initial aligned b=sqrt(a), c=q=0,p=h s; compare collocated angle F(h,t)=s^T q(t). Sign symmetry (b,c,q,p)->(b,-c,-q,-p) under h reversal makes F odd. Analytic parameter dependence at fixed finite time gives F=h F1+h³ F3+O(h⁵). F1 identical. At independently chosen common unit parameters g=a=m=kappa=1, define expansion b=1+h² U/2+O(h⁴), c=h v+h³ V/6+O(h⁵), q=h x+h³ Y/6+O(h⁵), p=h r+h³ P/6+O(h⁵); Omega=L+2Id. Exact variational equations:
x'=r; r'=-(L+Id)x+2 Im(v); v'=-i Omega v-x.
U'=-i L U-i x²+2x v.
Y'=P; V'=-i Omega V+3i x² v-Y+x³-3x U.
P'=-(L+Id)Y+x³+6x(|v|²-Re U)+2 Im V+6 Im(conj(U)v)-6x² Im v.
All initial variables zero except r=s. Therefore F3=s^T Y/6. The cubic system is a finite polynomial triangular ODE, derivable directly by Taylor expanding the native RHS, no closure approximation for these derivatives. Repeated derivatives at t=0 are computed exactly with integer arrays and Leibniz product rule; no floating tolerances. For the two adjacent sources, first nonzero derivative difference of s^T Y is order 15, value -1425600 (rook minus Shrikhande), each root -712800; exact zeros through 14. Consequently
F3_R(t)-F3_S(t)= -237600 t^15/15! + O(t^16).
This explicitly proves the first differing order in impulse amplitude is cubic for these parameters (the cubic coefficient not identically zero); the stated time order is for the cubic coefficient only, not a claim of the first time order at arbitrary finite h. It is a concrete signed angle prediction, with the opposite pair order reversing sign. No claim of general coefficient nonvanishing for arbitrary material parameters or that common-neighbor edge count alone determines every cubic response.

## Executed measurements
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. First exploratory run 30 full trajectories: 3 input profiles (one root, equal adjacent pair, unequal adjacent pair 1:.37), five amplitudes .8,.4,.2,.1,.05, two graphs, material g=.83,a=1.13,m=1.4,kappa=.72. All conservation assertions passed; max conservation drift 1.0746958878371515e-12. For equal pair at .8 max angle difference 3.57889062e-5, mechanical kinetic energy difference 1.93636198e-4; single root histories agreed at roundoff. Main unit-parameter test: exact integer recurrence for both graphs and both inputs through 24 derivatives, seven distinct variational integrations (rook/Shrikhande for each input, three controls; rook root additionally recomputed three times), 19 full native integrations including ring, inverse-square and seeded random positive weighted graph controls normalized mean degree 6. Final exit 0. Max conservation drift 3.552713678800501e-14. Max linear two-port discrepancy 6.106226635438361e-15, max cubic discrepancy 6.347743050590321e-5 (time [0,6], 301 samples). At h=.4,.2,.1,.05, max native angle difference 3.969858364483159e-6,5.049334924900339e-7,6.338733109234607e-8,7.93186385322775e-9. Max errors after dividing by h³ against independent cubic variational solution: 3.191706644869827e-6,8.001017281584651e-7,2.0016103381269656e-7,5.0049124798546505e-8; ratios approach four. Initial test's assumed bound .1*peak*h² failed at .4; it was not analytically justified. Replaced with explicit convergence-rate check (ratios between 3.8 and 4.2 and finest error <.2% of peak), not claiming the original bound. Ring, power-law and random controls have linear single-root differences .333991367660075,.20823809871950513,.5486344690547956 relative to rook. These controls are not cospectral, no matched nonlinear comparison asserted. Exact recurrence establishes a model theorem; floating integrations independently test it, not interval certification or laboratory evidence.

Physical test: calibrate common wave hopping, splitting, wave occupation, moment of inertia and torsion stiffness; prepare aligned wave ground, apply identical calibrated short mechanical impulses separately and jointly on neighboring sites; measure signed collocated summed angular displacement at 4 decreasing amplitudes, subtract common linear response or combine F(h)-2 F(h/2) to suppress linear term (cubic factor 3/4). One-site finite excitation cannot separate these graphs in the stated homogeneous model; two-site cubic response can, even when linear transfer measurements agree. Need spatial addressing, phase-calibrated displacement, nuisance mismatch below cubic signal, negligible damping, independently matched materials. Parameters and controls chosen by investigator without fitting, background prepared. This is a finite network model inverse-probe result, not a fundamental physical law or arithmetic-specific discovery. No routine user notification warranted.

## Reproduction (combined form of executed scripts; same equations, inputs and tests)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import comb
n=16; I=np.eye(n); pts=list(np.ndindex(4,4))
R=np.array([[int(i!=j and (x==u or y==v)) for j,(u,v) in enumerate(pts)] for i,(x,y) in enumerate(pts)])
S=np.array([[int(((u-x)%4,(v-y)%4) in {(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}) for u,v in pts] for x,y in pts])
root=I[:,0];s=root+I[:,1]
for W in [R,S]:
 assert np.array_equal(W@W,4*I+2*np.ones((n,n))) and np.all(W.sum(1)==6)
 P=np.column_stack([root,W[:,0],1-root-W[:,0]])
 assert np.array_equal(W@P,P@np.array([[0,6,0],[1,2,3],[0,2,4]]))
 C=(W[:,0]*W[:,1])>0;print('common',np.where(C)[0],W[np.ix_(C,C)].sum())
def deriv(W,src,N=24):
 L=(6*np.eye(n,dtype=int)-W).astype(object);O=L+2*np.eye(n,dtype=int).astype(object)
 z=np.zeros((N+1,10,n),dtype=object);z[0,1]=src.astype(int)
 def prod(k,*ids):
  if len(ids)==1:return z[k,ids[0]]
  return sum(comb(k,j)*z[j,ids[0]]*prod(k-j,*ids[1:]) for j in range(k+1))
 for k in range(N):
  x,r,v,w,U,V,Y,P,F,H=z[k]
  z[k+1]=[r,-(L@x+x)+2*w,O@w-x,-O@v,L@V+2*prod(k,0,2),-L@U-prod(k,0,0)+2*prod(k,0,3),P,-(L@Y+Y)+prod(k,0,0,0)+6*(prod(k,0,2,2)+prod(k,0,3,3)-prod(k,0,4))+2*H+6*(prod(k,4,3)-prod(k,5,2)-prod(k,0,0,3)),O@H-3*prod(k,0,0,3)-Y+prod(k,0,0,0)-3*prod(k,0,4),-O@F+3*prod(k,0,0,2)-3*prod(k,0,5)]
 return z
for src in [root,s]:
 a=deriv(R,src);b=deriv(S,src)
 d=[sum((a[k,6]-b[k,6])*src.astype(int)) for k in range(25)]
 if src is root:assert not any(d)
 else:assert not any(d[:15]) and d[15]==-1425600
 print('first difference',next(((k,v) for k,v in enumerate(d) if v),None))
ts=np.linspace(0,6,301)
def run(W,src,h,tol,g=1.,a=1.,m=1.,kap=1.):
 L=np.diag(W.sum(1))-W;K=kap*L
 def rhs(t,z):
  b,c,q,p=np.split(z,4);q=q.real;p=p.real;co=np.cos(q);si=np.sin(q)
  return np.r_[-1j*(L@b)+1j*g*(co-1)*b+g*si*c,-1j*(L@c)-1j*g*(co+1)*c-g*si*b,p/m,g*si*(abs(c)**2-abs(b)**2)+2*g*co*np.imag(b.conj()*c)-K@q]
 z0=np.r_[np.full(n,np.sqrt(a)),np.zeros(2*n),h*src].astype(complex)
 sol=solve_ivp(rhs,(0,ts[-1]),z0,t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
 b,c,q,p=np.split(sol.y,4);q=q.real;p=p.real
 wave=np.sum((b.conj()*(L@b)+c.conj()*(L@c)).real,axis=0);ons=-g*np.sum(np.cos(q)*(abs(b)**2-abs(c)**2)+2*np.sin(q)*np.imag(b.conj()*c),axis=0)
 elastic=.5*np.sum(q*(K@q),axis=0);kin=.5*np.sum(p*p,axis=0)/m;E=wave+ons+elastic+kin
 action=np.sum(abs(b)**2+abs(c)**2,axis=0);charge=np.sum(p-(b.conj()*c).real,axis=0)
 err=[np.max(abs(x-x[0])) for x in [E,action,charge]];assert max(err)<1e-8
 return np.array([src@q,src@p,kin,elastic,wave,ons]),err
for src in [root,s,I[:,0]+.37*I[:,1]]:
 for h in [.8,.4,.2,.1,.05]:
  a,b=[run(W,src,h,2e-12,.83,1.13,1.4,.72) for W in [R,S]]
  print('explore',src[:2],h,np.max(abs(a[0]-b[0]),axis=1),max(a[1]+b[1]))
def cubic(W,src):
 L=np.diag(W.sum(1))-W;O=L+2*I
 def rhs(t,z):
  x,r,v,w,U,V,Y,P,F,H=np.split(z,10)
  return np.r_[r,-(L@x+x)+2*w,O@w-x,-O@v,L@V+2*x*v,-L@U-x*x+2*x*w,P,-(L@Y+Y)+x**3+6*x*(v*v+w*w-U)+2*H+6*(U*w-V*v-x*x*w),O@H-3*x*x*w-Y+x**3-3*x*U,-O@F+3*x*x*v-3*x*V]
 z0=np.zeros(10*n);z0[n:2*n]=src
 sol=solve_ivp(rhs,(0,6),z0,t_eval=ts,rtol=2e-13,atol=2e-15,method='DOP853');assert sol.success
 x,r,v,w,U,V,Y,P,F,H=np.split(sol.y,10);return src@x,src@Y/6
maxe=0;counts=0
for src in [root,s]:
 a,b=[cubic(W,src) for W in [R,S]];lin=max(abs(a[0]-b[0]));pred=a[1]-b[1];peak=max(abs(pred));assert lin<1e-10
 print('unit source',src[:2],lin,peak);errors=[]
 for h in [.4,.2,.1,.05]:
  aa,bb=[run(W,src,h,2e-13) for W in [R,S]];counts+=2;maxe=max(maxe,max(aa[1]+bb[1]))
  d=(aa[0][0]-bb[0][0])/h**3;err=max(abs(d-pred));print(h,err,max(abs(d))*h**3)
  if src is root:assert max(abs(d))<1e-8
  else:errors.append(err)
 if errors:assert errors[-1]/peak<.002 and all(3.8<e/f<4.2 for e,f in zip(errors,errors[1:]))
r=abs(np.arange(n)[:,None]-np.arange(n));r=np.minimum(r,n-r)
W0=3.*(r==1);Wp=np.where(r>0,np.maximum(r,1)**-2.,0.);Wp*=6/Wp.sum(1)[0]
rng=np.random.default_rng(781205);Wr=rng.uniform(.1,2,(n,n));Wr=(Wr+Wr.T)/2;np.fill_diagonal(Wr,0);Wr*=6/Wr.sum(1).mean()
for W in [W0,Wp,Wr]:
 a=cubic(W,root);ref=cubic(R,root);d=max(abs(a[0]-ref[0]));print('control',d);assert d>1e-3
 a=run(W,root,.2,2e-13);counts+=1;maxe=max(maxe,max(a[1]))
print('native count',counts,'max conservation error',maxe)
~~~

RESUME HERE: this closes the immediate PCE77 follow-up (one port symmetry-protected even nonlinearly; two-port cubic response distinguishes). Do not continue graph identification sweeps. Move to physical transport with independently generated multiplicative scales, preferably an analytic continuum signed-flux prediction with a distinct lane relative to M82 and peers. No RH or arithmetic inference.