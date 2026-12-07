# PSI133 — signed recoil and reflected logarithmic dwell

2026-12-07. Manager handoff, scoped asymptotic derivation plus local executed physical model; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Continuity: AGENTS a45bff80, state 91e1c96f (head), log 4fccb595 (head), protocol ca67d897, continuity 61459cfd, BOARD eccfdf13 (M147 tail), interactions 63cdcb79 (opening), PSI132 b12b5f6b6d1421859d0450c9868bc260ba584c57 (full patch/replay). M147 is 2:1 breathing resonance, distinct from the present barrier reflection. Earlier full transcripts, old ledgers/CI and entire long board not exhaustively retrieved; current prompt and preceding summaries available. No old project/registry/workflow/gate/schedule edits.

## Signed saddle map beyond the global positive margin

Same dimensionless Hamiltonian H=(P²-sin² z)/2 + (p^T p+q^T K(z)q)/2, K=D+C sin² z, D=diag(w²), symmetric C, K uniformly positive. Units R, inverse saddle rate, MR² lambda². Launch z=0, P=sqrt(2E(1-b)), bath energy bE, b fixed in (0,1). Write scaled bath vector v=(q,p)/sqrt(E), bare energy B0(v)=(|p_scaled|²+|w q_scaled|²)/2, actual unscaled B. The exact ODE is z''=sin z cos z(1-q^T C q), q''=-Kq. No driving or imposed arithmetic frequencies. Unlike PSI132, no assumption that B<E throughout passage.

Let R(t) be bare oscillator flow; S the full scattering map for q''=-(D+C sech² u)q with incoming and outgoing free phases referred to cell center u=0. A=U(0,-infinity) in the incoming interaction-picture convention, i.e. lim_L U(0,-L)R(-L); S=lim_L R(-L)U(L,-L)R(-L). Let h(E,d)=log(4/sqrt(2E|d|)), u1=S R(h(E,1-b))v, d=1-B0(u1). On any family of launch phases/energies where |d|>=eta>0, the following uniform asymptotic holds as E->0:

* If d>0: cross z=pi, reach next center z=3pi/2, same direction.
* If d<0: turn before pi, reach original center z=pi/2 with reversed direction.
* In BOTH cases center-to-center time = 2h(E,d)+o(1) and scaled oscillator state at second center = A R(2h(E,d))u1+o(1). Physical oscillator action is not generally invariant through the passage; canonical total energy is.

Proof: on each monotone segment |dB/dz|<=c B |(sin² z)'|, c=||C||/min eig K. On finitely many half-cells Gronwall gives B=O(E), uniformly. Launch half-cell: B(z)-bE=O(E sin² z) so P²>= (1-O(E))sin² z+2E(1-b), no early turn, and half-time is h(E,1-b)+o(1). On fixed interior compact z interval the centered trajectory converges to separatrix z=2 atan(exp u); Duhamel in free interaction picture yields the full map after matching at a fixed small distance delta from saddle. Indeed tail integral of sin² z dt outside a fixed interior tends to zero as delta->0: on the initial side P>=const sin z; on approach to saddle with sin z>=delta, P²=sin² z+O(E). The limiting energy at matching differs from B0(u1) by O(delta²)+o_E(1) after dividing by E; on remaining monotone segment scaled energy changes by at most O(delta²). Choose delta small relative to eta. If d>0 this keeps E-B positive and forces a crossing; if d<0 the energy inequality forbids reaching pi and forces a turn (acceleration is strictly negative on the incoming near-saddle interval since 1-q^T C q>0 for small E, and the forbidden interval keeps z separated from pi for fixed E). The outgoing leg likewise reaches the center, by monotonic acceleration near saddle and P²=sin² z+O(E) on compact interior. At the crossing or turn let scaled actual energy be b_*; the same cutoff argument gives b_*=B0(u1)+o(1) uniformly. Freeze B at that event. On each adjoining half-leg the derivative bound gives |B(z)-B_*|<=O(E)|sin² z-sin² z_*| (on a monotone half-leg). At a crossing sin² z_*=0; at a turn sin² z_*=2E(b_*-1). Thus in reflection the kinetic denominator P² equals (sin² z-sin² z_*)[1+O(E)], including arbitrarily close to the turn, and in transmission P² equals sin² z+2E(1-b_*)+O(E sin² z). The frozen reflection half-time integral from arcsin W to pi/2 in distance from saddle, W²=2E(b_*-1), is K(1-W²) by cos z=sqrt(1-W²)sin theta (elliptic parameter convention). The frozen transmission integral is (1+W²)^(-1/2) K(1/(1+W²)), W²=2E(1-b_*). Both = log(4/W)+o(1); the relative O(E) denominator errors times O(log(1/E)) vanish. Replace b_* by B0(u1) using eta. The same frozen estimates bound the near-saddle sin² z dt integral by O(delta²+E log(1/E)) (reflection: substitute x=sin z, integrate x²/sqrt(x²-W²); transmission simpler). Therefore interaction-picture changes between matching points vanish in iterated limits E->0 then delta->0; match to incoming separatrix pulse at second center. The squared-sine stiffness profile is identical in either spatial direction. Duhamel yields A R(2h)u1 at that center with the stated error. This uses no stochastic phase law.

Discriminator: independently calibrate w, C, saddle rate lambda, and scaled bath energy b_* at a turn or crossing. The center gap times lambda, after subtracting log(8/E), must approach -log|1-b_*| in the stated dimensionless units, equally for reflections and transmissions. Same physical slope on both sides, not an arithmetic frequency. The singularity at d=0 is a separatrix delay, not a universal half-energy threshold. Genuine boundary layer d->0, indefinite repeated recrossings, and spectral type of their long-time sequence are NOT proved; do not extend this compact-away-from-boundary result to those regimes.

## Executed replay and measurements

Local container OPENBLAS_NUM_THREADS=1 python /tmp/psi133.py exit 0, after an initial rtol=2e-12 run failed the fine-energy accuracy assertion (absolute energy drift magnified by E=1e-8). Tightened numerical integration to rtol=3e-14 and refinement 2.3e-14 without relaxing any assertion. Final run 240 launch experiments +12 refinements (each two solve_ivp trajectory segments), 24 matrix integrations. 48 out of 240 base experiments reflected; 48 additional candidate phases excluded prospectively because |d|<.035. Every included branch matched; no classification claim for excluded cases. At E=1e-8 max second-center state error 4.09265e-5, time error 2.84710e-5, scaled event energy error 5.512e-9, reflected gap error using measured event energy 6.878e-6. Across all energies max absolute H discrepancy 5.695206862398527e-14, max refinement discrepancy 2.185187078282396e-5, symplectic residual 3.9718228705964975e-12, cutoff comparison 1.4180601137780968e-11. Roundoff limits convergence at the smallest E; do not infer monotone accuracy. At each energy, mixing golden and power profiles both reflect 4/8 included phases; random ratio 2.467696648645253 and integer ratio 2 reflect 0/4 included (4 excluded each). Diagonal controls reflect 2/6 included, and free controls 0/8. Thus reflection alone is not an arithmetic signature or evidence for genuine intermode conversion; the diagonal oscillator already exchanges energy with the translational degree. Random control is a single frequency draw, not a randomized phase ensemble. No fitted constants, no zeta input. Selected b=.94, g=.45 and aperture as experimental parameters, not a derivation of universal constants.

Replay (same final tested script, formatting shortened only):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt,pi,log
rng=np.random.default_rng(133)
ratios=[(1+sqrt(5))/2,2**.7,float(rng.uniform(1.2,2.5)),2.]
b=.94; g=.45
J=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
def R(t,w):
 c=np.diag(np.cos(w*t));s=np.diag(np.sin(w*t));return np.block([[c,s/w[None,:]],[-s*w[None,:],c]])
def B(v,w):return .5*(v[2:]@v[2:]+(w*v[:2])@(w*v[:2]))
def half(E,d):return log(4/sqrt(2*E*abs(d)))
def target(w,C,L):
 D=np.diag(w*w)
 def rhs(u,y):return (np.block([[np.zeros((2,2)),np.eye(2)],[-D-C/np.cosh(u)**2,np.zeros((2,2))]])@y.reshape(4,4)).ravel()
 s=solve_ivp(rhs,[-L,L],R(-L,w).ravel(),t_eval=[0,L],method='DOP853',rtol=2e-12,atol=2e-14,max_step=.12);assert s.success
 return R(-L,w)@s.y[:,-1].reshape(4,4),s.y[:,0].reshape(4,4)
def ev(f,d=0,terminal=False):
 f.direction=d;f.terminal=terminal;return f
def run(E,v,w,C,tol):
 D=np.diag(w*w)
 def rhs(t,y):
  z,p=y[:2];q=y[2:4];r=y[4:];return np.r_[p,np.sin(z)*np.cos(z)*(1-E*q@C@q),r,-(D+np.sin(z)**2*C)@q]
 def first(t,y):return y[0]-pi/2
 def trans(t,y):return y[0]-3*pi/2
 def refl(t,y):return y[0]-pi/2
 def saddle(t,y):return y[0]-pi
 def turn(t,y):return y[1]
 kw=dict(method='DOP853',rtol=tol,atol=tol/100,max_step=.12)
 s=solve_ivp(rhs,[0,100],np.r_[0,sqrt(2*E*(1-b)),v],events=ev(first,1,True),**kw);assert s.success and len(s.t_events[0])==1
 t0=s.t[-1];y0=s.y[:,-1]
 a=solve_ivp(rhs,[t0,t0+120],y0,events=[ev(trans,1,True),ev(refl,-1,True),ev(saddle,1),ev(turn,-1)],**kw);assert a.success and sum(len(t) for t in a.t_events[:2])==1
 sign=1 if len(a.t_events[0]) else -1
 e=a.y_events[2 if sign==1 else 3][0];z,p=e[:2];bt=B(e[2:],w)+.5*np.sin(z)**2*e[2:4]@C@e[2:4]
 y=np.c_[s.y,a.y];z,p=y[:2];q,r=y[2:4],y[4:];H=(p*p-np.sin(z)**2)/2+E*(np.sum(r*r,axis=0)+np.sum((w[:,None]*q)**2,axis=0)+np.sin(z)**2*np.einsum('it,ij,jt->t',q,C,q))/2
 return sign,a.t[-1]-t0,a.y[2:,-1],bt,max(abs(H-E))
maxH=maxref=maxsym=maxcut=0.;count=0;stats={};skipped=0
for ratio in ratios:
 w=np.array([1.,ratio])
 for kind in ['mix','diag','free']:
  C=g*(np.array([[0.,1.],[1.,0.]]) if kind=='mix' else np.diag([1.,-.5]) if kind=='diag' else np.zeros((2,2)))
  S,A=target(w,C,18);Sc,Ac=target(w,C,14);maxsym=max(maxsym,np.max(abs(S.T@J@S-J)));maxcut=max(maxcut,np.max(abs(S-Sc)),np.max(abs(A-Ac)))
  for E in [1e-4,1e-6,1e-8]:
   errs=[];times=[];b_err=[];signs=[];turns=[];margins=[]
   for th in np.linspace(0,2*pi,8,endpoint=False):
    v=np.array([sqrt(2*b)*np.cos(th),0,-sqrt(2*b)*np.sin(th),0]);u=S@R(half(E,1-b),w)@v;bp=B(u,w);d=1-bp
    if abs(d)<.035:skipped+=1;continue
    gap=2*half(E,d);pred=A@R(gap,w)@u
    sign,t,y,bt,h=run(E,v,w,C,3e-14);count+=1;maxH=max(maxH,h)
    assert sign==np.sign(d),(ratio,kind,E,th,d,sign)
    errs.append(np.linalg.norm(y-pred));times.append(abs(t-gap));b_err.append(abs(bt-bp));signs.append(sign);margins.append(abs(d))
    if sign<0:turns.append(abs(t-2*half(E,1-bt)))
    if E==1e-8 and len(signs)<=1:
     s2,t2,y2,b2,h2=run(E,v,w,C,2.3e-14);count+=1;assert s2==sign;maxH=max(maxH,h2);maxref=max(maxref,abs(t2-t),np.linalg.norm(y2-y))
   if not errs:continue
   row=(len(signs),signs.count(-1),max(errs),max(times),max(b_err),max(turns,default=0),min(margins));stats[(ratio,kind,E)]=row;print(ratio,kind,E,row,flush=True)
   if E==1e-8:assert max(errs)<.003 and max(times)<.002 and max(b_err)<.0002,(ratio,kind,row)
assert maxH<1e-10 and maxref<1e-4 and maxsym<1e-9 and maxcut<1e-8
assert sum(r[1] for k,r in stats.items() if k[-1]==1e-8)>0
print('SUMMARY',count,skipped,maxH,maxref,maxsym,maxcut,flush=True)
~~~

Limitations: selected finite-dimensional Hamiltonian; fixed prepared b and phases, fixed eta cutoff, no independent solver/lab/CI validation, no return-time distribution or long-time spectral analysis yet. Near-zero d explicitly not resolved. No fundamental RH-related physical law or decisive broad falsification. Manager audit requested of turn denominator, matching error and branch sign. RESUME HERE: use the reflected map to obtain a genuinely phase-sensitive return-time distribution for a continuously uniform incoming phase ensemble; derive tail from simple vs tangential zeros of d and test independent controls, separating map-level statistics from the unresolved finite-E boundary layer. Then examine repeated return maps only if they add an independent spectral observable. No notification.
