# PS137 — causal nonlinear topology response and calibration floor
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite model identity; finite simulations only for practical readout. P1/G1 OPEN. Manager audit requested. No novelty or RH claim.

Continuity: read AGENTS.md, opening of docs/RESEARCH_STATE.md (91e1c96f), research protocol (ca67d897), continuity protocol (61459cfd), SCATTERING.md opening, BOARD.md M149 tail (60453fca) and entire PS136 at branch head (prior commit f7efad153835293d9467a04c0159e87e246332f6). PS136 predicted a periodic nonlinear contrast but did not establish causal preparation or calibration floor. This is that follow-up, not a new arithmetic mechanism. Full 23 Nov–1 Dec transcripts, exhaustive archive, native log and CI not retrieved. Separate research lane, no protected workflow/gate/registry/board edits.

## Exact causal response

Use PS136's conservative 16-oscillator rook/Shrikhande cores, adjacency M, L=(6+m²)I-M, m=1/2, local cubic force q³. All units and model choices as PS136, not a derived natural constant. For a common causal drive u(t), inputs f=eps*u(t)*sum_j a_j e_pj at the matched triangles and zero initial position/velocity, define K_M(t)=sin(sqrt(L)t)/sqrt(L) and A_M(t)=integral_0^t K_M(t-v)u(v)dv. For finite t, smooth dependence on eps gives phase-cycled mixed displacement at the first port divided by eps³ a1 a2 a3 equal to C_M(t)+O(eps²), where
C_M(t)=-6 integral_0^t sum_i K_M(t-v)[p1,i] prod_j A_M(v)[i,pj] dv.
This follows from Duhamel expansion: first-order q=eps A_M sum a_j e_pj; cubic correction has sign-product coefficient 6; higher odd orders start at eps⁵. No infinite-time uniform remainder asserted.

For either core, K and A are linear combinations of I,M,J, since M²=4I+2J. Write K_1,K_0 and A_1,A_0 for adjacent/nonadjacent off-diagonal entries. Inside the matched triangles the integrands agree; outside, their difference reduces to the product of three adjacency indicators since all lower joint counts agree and the triple common-neighbor counts differ by 1. Consequently the exact finite-time identity is
Delta C(t)=-6 integral_0^t [K_1(t-v) A_1(v)-K_0(t-v) A_0(v)] [A_1(v)-A_0(v)]² dv.
This is an independently measurable causal third-order response, with no selected periodic initial condition. For a step-on cosine, u(0+)=1 and u(t)=1+O(t²), K_1(t)=t³/6+O(t⁵), K_0(t)=O(t⁵), A_1(t)=t⁴/24+O(t⁶), A_0(t)=O(t⁶). Thus Delta C(t)=-6*12!/(24³*16!)*t^16+O(t^18). The early-time exponent is an analytic prediction, not independently numerically certified here. It reflects path propagation and local cubic interaction, not a universal arithmetic law.

For w<m/3, the PS136 periodic contrast at 3w is D=-1.5*(G_3[0,1]*G_1[0,1]-G_3[0,5]*G_1[0,5])*(G_1[0,1]-G_1[0,5])², G_j=(L-j²w² I)^-1. A causal drive uses u(t)=I_x(b,b) cos(wt), x=clip(t/ramp,0,1), with I_x regularized beta; then four periods of constant envelope. Measure cosine and sine quadratures at 3w over those four periods. Abrupt switch is control, not a claim of asymptotic relaxation: the undamped system retains transients.

## Executed physical-model results

Local container Python NumPy/SciPy; /tmp/ps137.py and /tmp/ps137extra.py, OPENBLAS_NUM_THREADS=1, both exit 0 on first run. 24 causal perturbation integrations (2 frequencies × 6 ramp configurations × 2 tolerances), each integrating both graph responses and an independent reduced convolution realization. Max relative pointwise graph/reduced discrepancy across fine runs 2.2061e-10 (across both tolerances 2.9008e-10). At w=.09 abrupt excitation yields cosine +1.32566620697e-4 against predicted periodic -2.11298598817e-5: wrong sign and 7.27 relative discrepancy. At w=.12 abrupt cosine -1.15380753462e-5 with sine -7.01574526386e-5, whereas D=-2.75669512601e-5. Eight-period beta(5,5) ramp yields cosine relative discrepancies 1.03e-8 and 2.61e-6 at .09 and .12 respectively, and tiny sine component. The two-period ramp at .12 is worse than the one-period ramp in cosine discrepancy; no monotone finite-window convergence claim.

Full cubic dynamics from rest (not perturbation only): 8 batched integrations = 2 ramps × 2 amplitudes × 2 tolerances, each 16 graph/sign trajectories (128 physical trajectories). Integrated work W'=v·f and compared H=.5||v||²+.5 q^T Lq+.25 sum q^4 to W since initial energy zero. Max sampled energy-work discrepancy 7.4695e-13. For eight-period ramp at .12, fine eps=.01 yields cosine -2.75475108051e-5, eps=.02 yields -2.74892797745e-5, deviations from periodic weak coefficient 0.0705% and 0.282%. Abrupt excitation remains strongly preparation-dependent. No proof of nonlinear periodic-state stability, no dissipative convergence; numerical finite-time observation only. All assertions passed; shared integrator with refined tolerances, not two independent algorithms.

## Disorder/calibration control

Independently alter onsite squared frequencies by delta*diag(v), mean-zero RMS-one profiles, permutation mapping the third port between cores. Fixed topology, positive L for tested perturbations; no fitted parameters. Exact derivative at delta=0 is G_j'=-G_j diag(v) G_j, applied by product rule to each core's cubic coefficient. At w=.12, test power, golden-ratio and two seeded normal profiles, delta in 1e-6,1e-5,1e-4,1e-3. 16 profile/amplitude comparisons, 32 perturbed core evaluations. At delta=1e-3 the four contrasts normalized to unperturbed D are 1.904691,2.272876,.233791,.407194 respectively. Max absolute matched fundamental port resolvent difference ranges 1.8301e-5 to 9.2922e-5 across these four cases. The derivative predicts the contrast within .001 relative to D for delta<=1e-5 (max 4.64e-7). At delta=1e-5 the relative contrast shifts reach 1.27%, despite a very small linear port mismatch. This is a measured finite-model calibration sensitivity, not a universal lower bound on tolerances. Material disorder is not determined by matched topology; no claim that every perturbation has this effect or that matching a finite set of linear measurements certifies a nonlinear response. The perturbation calculation is periodic, not a simultaneous full causal disordered replay.

Bench discriminator: identical calibrated oscillator cores, same common drive and phase cycle; start from rest, compare abrupt and smooth ramps at common measured subcutoff frequency, measure third-harmonic quadratures and work, then vary RMS independently calibrated onsite detuning. Distinguish transient phase effects from geometric response; test cubic amplitude scaling and linear calibration. These are investigator-selected drive profiles/frequencies/amplitudes and tolerance choices, not fundamental constants. No actual lab, no interval/continuum certification or independent CI. This is the same effective oscillator graph as PS136, not a hyperbolic manifold, and does not produce prime-log frequencies. No fundamental arithmetic-specific discovery or broad falsification.

Manager audit: check causal overlap identity and t^16 exponent, distinguish observed finite-window agreement from uniform adiabatic theorem, evaluate disorder derivative. RESUME HERE: stop extending generic topology spectroscopy unless it has a direct arithmetic discriminator. Next test a geometric multiplicative orbit generator with integer-independent dynamics, comparing primitive orbit length statistics and log-spacing against power-law/random controls without prescribed prime lengths. P1/G1 open. No schedule changes.

## Reproduction: executed /tmp/ps137.py (format preserved)
~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.special import betainc
from itertools import product
V=list(product(range(4),repeat=2)); I=np.eye(16); J=np.ones((16,16)); m=.5
D={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
A=np.array([[int(i!=j and (x==a or y==b)) for j,(a,b) in enumerate(V)] for i,(x,y) in enumerate(V)])
B=np.array([[int(((a-x)%4,(b-y)%4) in D) for a,b in V] for x,y in V]); P=[(0,1,2),(0,1,5)]
M=np.stack([A,B]); L=(6+m*m)*I-M
assert np.all(M@M==4*I+2*J)
assert [np.prod(g[:,p],axis=1).sum() for g,p in zip(M,P)]==[1,0]
E=np.stack([np.broadcast_to(J/16,(2,16,16)),(M+2*I-J/2)/4,(2*I-M+J/4)/4]); lam=np.array([m*m,4+m*m,8+m*m]); assert np.max(abs(E.sum(axis=0)-I))<1e-14
assert np.max(abs(np.einsum('k,kgij->gij',lam,E)-L))<1e-14
p1=E[:,0,0,1];p0=E[:,0,0,5]
def pred(w):
 g=np.linalg.inv(L[0]-w*w*I);h=np.linalg.inv(L[0]-9*w*w*I)
 return -1.5*(h[0,1]*g[0,1]-h[0,5]*g[0,5])*(g[0,1]-g[0,5])**2
def run(w,R,shape,tol):
 period=2*np.pi/w; ramp=R*period; end=ramp+4*period
 def u(t):
  a=np.clip(t/ramp,0,1) if ramp else 1.
  return (betainc(shape,shape,a) if ramp else 1.)*np.cos(w*t)
 def rhs(t,y):
  z=y[:3];v=y[3:6];r=y[6:38].reshape(2,16);rv=y[38:70].reshape(2,16);b=y[70:73];bv=y[73:76]
  Q=np.einsum('k,kgij->gij',z,E); S=np.stack([np.prod(Q[g][:,p],axis=1) for g,p in enumerate(P)])
  a1=p1@z;a0=p0@z;f=-6*(p1*a1-p0*a0)*(a1-a0)**2
  return np.r_[v,u(t)-lam*z,rv.ravel(),(-np.einsum('gij,gj->gi',L,r)-6*S).ravel(),bv,f-lam*b]
 t=np.linspace(ramp,end,4097);s=solve_ivp(rhs,[0,end],np.zeros(76),t_eval=t,rtol=tol,atol=tol*.01,method='DOP853',max_step=.75);assert s.success
 direct=s.y[6]-s.y[22];reduced=s.y[70:73].sum(axis=0)
 err=np.max(abs(direct-reduced))/max(np.max(abs(reduced)),1e-15);assert err<1e-5
 c=2*simpson(reduced*np.cos(3*w*t),x=t)/(end-ramp); q=2*simpson(reduced*np.sin(3*w*t),x=t)/(end-ramp)
 print('causal',w,R,shape,tol,c,q,pred(w),abs(c/pred(w)-1),err,flush=True)
 return np.array([c,q,err])
if __name__=='__main__':
 rows=[]
 for w in [.09,.12]:
  for R,shape in [(0,5),(1,2),(1,5),(2,5),(4,5),(8,5)]:
   a=run(w,R,shape,2e-10);b=run(w,R,shape,2e-12); assert max(abs(a[:2]-b[:2]))<1e-7*max(1,abs(pred(w)))
   rows.append((w,R,shape,*b))
 print('max direct discrepancy',max(r[-1] for r in rows))
~~~
## Reproduction: executed /tmp/ps137extra.py
~~~python
from ps137 import *
w=.12;target=pred(w); rng=np.random.default_rng(137);phi=(1+np.sqrt(5))/2
perm=np.arange(16);perm[[2,5]]=perm[[5,2]]
def C(g,p,delta,v):
 l=L[g]+delta*np.diag(v);G=np.linalg.inv(l-w*w*I);H=np.linalg.inv(l-9*w*w*I)
 T=G[:,p]; c=-1.5*(H[p[0]]@np.prod(T,axis=1))
 dG=-(G*v[None,:])@G;dH=-(H*v[None,:])@H
 dt=dG[:,p]; dp=sum(dt[:,j]*np.prod(np.delete(T,j,axis=1),axis=1) for j in range(3))
 dc=-1.5*(dH[p[0]]@np.prod(T,axis=1)+H[p[0]]@dp)
 return c,dc,G[np.ix_(p,p)]
rows=[]
for label,v in [('power',np.sqrt(np.arange(1,17))),('golden',phi**(np.arange(16)/4)),('random1',rng.normal(size=16)),('random2',rng.normal(size=16))]:
 v=(v-v.mean());v/=np.sqrt(np.mean(v*v));vs=[v,v[perm]]
 cs=[C(g,p,0,vs[g]) for g,p in enumerate(P)];d=cs[0][1]-cs[1][1]
 for delta in [1e-6,1e-5,1e-4,1e-3]:
  a,b=[C(g,p,delta,vs[g]) for g,p in enumerate(P)];diff=a[0]-b[0];linear=np.max(abs(a[2]-b[2]));err=abs(diff-target-delta*d)/abs(target)
  print('disorder',label,delta,d,diff/target,linear,err,flush=True)
  rows.append((label,delta,d,diff/target,linear,err))
  if delta<=1e-5:assert err<.001
signs=np.array(list(product([-1,1],repeat=3))); weights=np.prod(signs,axis=1);F=np.zeros((2,8,16))
for g,p in enumerate(P):F[g][:,p]=signs
def full(R,eps,tol):
 w=.12;period=2*np.pi/w;ramp=R*period;end=ramp+4*period
 def u(t):return (betainc(5,5,np.clip(t/ramp,0,1)) if ramp else 1)*np.cos(w*t)
 def rhs(t,y):
  q=y[:256].reshape(2,8,16);v=y[256:512].reshape(2,8,16);f=eps*u(t)*F
  return np.r_[v.ravel(),(-np.einsum('gij,gsj->gsi',L,q)-q**3+f).ravel(),np.sum(v*f,axis=2).ravel()]
 t=np.linspace(ramp,end,4097);s=solve_ivp(rhs,[0,end],np.zeros(528),t_eval=t,rtol=tol,atol=tol*.001,method='DOP853',max_step=.5);assert s.success
 q=s.y[:256].T.reshape(-1,2,8,16);v=s.y[256:512].T.reshape(-1,2,8,16);W=s.y[512:].T.reshape(-1,2,8);H=.5*np.sum(v*v+q*np.einsum('gij,tgsj->tgsi',L,q),axis=3)+.25*np.sum(q**4,axis=3)
 bal=np.max(abs(H-W));assert bal<1e-8
 c=np.einsum('tgs,s->tg',q[:,:,:,0],weights)/8/eps**3;d=c[:,0]-c[:,1]
 c3=2*simpson(d*np.cos(3*w*t),x=t)/(end-ramp);q3=2*simpson(d*np.sin(3*w*t),x=t)/(end-ramp)
 print('full',R,eps,tol,c3,q3,bal,flush=True);return c3,q3,bal
for R in [0,8]:
 for eps in [.01,.02]:
  a=full(R,eps,2e-10);b=full(R,eps,2e-12)
  assert max(abs(np.array(a[:2])-b[:2]))<1e-7
~~~
