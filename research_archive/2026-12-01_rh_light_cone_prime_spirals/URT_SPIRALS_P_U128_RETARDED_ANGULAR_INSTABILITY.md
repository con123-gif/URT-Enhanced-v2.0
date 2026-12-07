# P-U128 — finite-speed mediator opens an additional angular instability
2026-12-07. Manager handoff. Scoped numerical result, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; no P1/G1 closure. Prior U127 5941cb3 radial eigenmode (stable radial softening only), U126 594f901 static stiffness, U125 b1999ab localization obstruction, U122 0313f89 angular aliasing correction. Read live AGENTS, research state and recent log excerpts, protocol, continuity, BOARD, and U127 full text; CI summary PASS for unrelated b879e14/run 47869972010. Dedicated directory listing incomplete (API cap), historical claims not exhaustively recovered. No native Cathedral claim, no protected file or gate changes. User's separate independent RH physics mission controls this lane.

Hypothesis: finite mediator speed changes angular instability independently of static equilibrium, potentially selecting a physical integer angular pattern. No arithmetic frequencies, golden constants or zeta data in dynamics. Same equations and dimensionless units as U127: i psi_t=-Delta psi/2+(g rho-u)psi; u_tt=c²(Delta u-u+rho); screening length and matter time fixed. In scaled coordinate x=kr, tau=k²t/2, stationary m vortex f=kQ/sqrt(2(1-g)), u=k²V/(2(1-g)). Perturb matter by a exp(il theta)+conj(b)exp(-il theta) in co-rotating frame and mediator by w exp(il theta)+conj(w)exp(-il theta). Put p=i w'/sqrt(C), C=4c²/k⁴, L_j=-Delta_j+1+(gQ²-V)/(1-g), D=gQ²/(1-g), W=Q/(1-g), H_l=1-k²Delta_l. Then i d/dtau (a,b,w,p)=M(a,b,w,p) with blocks
[[L_(m+l)+D,D,-W,0],[-D,-L_(m-l)-D,W,0],[0,0,0,sqrt(C)I],[-sqrt(C)Q,-sqrt(C)Q,sqrt(C)H_l,0]].
Frequency z has growing amplitude exp(Im(z) tau). Physical growth rate = k² Im(z)/2 times hbar/(matter mass * screening length²). Density angular mode l rotates at Re(z)/l in scaled units, not a guarantee of nonlinear fragmentation. Exact discrete quadratic invariant: S=diag(1,-1) on matter, off-diagonal mediator blocks 1/[sqrt(C)(1-g)], G=SM symmetric. Therefore M†G=GM, d(y†Gy)/d tau=0. G is independent of c in these variables, but the spectrum of M is not. Positive G would force real frequencies; indefinite G alone does not force instability. This explains why a delay can activate a negative-energy branch even when the static Hessian is unchanged, but collision mechanism not yet isolated.

Executed in local Python/NumPy/SciPy sandbox: 48 full dense angular spectra (four equilibria, l=1..4, c=1,.05,.005), 81 targeted sparse refinements, 10 speed sweep dense spectra, 14 further full spectra with l=5,6 and m=0 controls, 20 threshold full spectra, 4 linear time traces. All programmed residual and conservation assertions passed. Largest Newton infinity residual 1.89e-10. Refinement eigenvector residual guard 1e-6. At m=1,g=0,k=.1,R18,n400:
c | l1 growth | l2 growth | l3 growth | l4 growth
1 | 1.125212 | 1.892968 | 1.674120 | no complex pair at n100/200 (not full n400 at c=1)
.05 | 1.153390 | 1.898205 | 1.703857 | no complex pair at n100
.005 | .789202 | 1.010440 | .794920 | .07463128
R24 n400 slow l4=.07402703 (0.81% difference); R18 n200=.07226855; R18 n100=.06178714. Full n400 scans show l4 at c=.004 growth .08362193 (R24 .08325027); c=.006 growth .00887508 at R18, zero at R24, so transition not resolved at that speed; c=.007 and .008 no growing eigenvalue at either n400 domain. Static quadratic energy lowest eigenvalues independent of c, at n100 -0.01543941, +.69443460; n200 -.01673694, +.69541564; n400 -.01705714, +.69564921 (R24 -.01697429,+.69558908). A real-spectrum negative-energy mode can become unstable without a static energy threshold crossing. Stronger existing l2 mode dominates growth in all tested vortex parameter combinations, so l4 does not establish selected fourfold patterns. At m=1,g=0,k=.3,n400,R18, l2 growth 1.55211593 (c=1),1.02426953 (.05),.25071688 (.005). At m=1,g=.5,k=.1,n400,R18, l2 growth 1.81967934,1.82342712,.76035926 respectively. m=0 controls l1..4 showed no eigenvalue with Im(z)>1e-5 at n100 all three c, n200 at c=1,.005. Vortex l5,6 no growth at n200 c=1,.005. These are finite scans not complete continuum stability.

Time traces independent of eigenmode seeding: same envelope Q sqrt(x), unit Euclidean norm, initial a only, l4 at n100, c=.005, phase = golden winding slope 2pi/phi² times log x, generic 2 log x, power x^.5, uniform random seed128. These are radial phase controls with a selected angular harmonic, not full two-spiral collisions. Left-eigenvector projection at tau=0: .1397734, .1485840, .1681622, .0161613; all measured rates .061787140055 (matches eigenvalue to <1e-13), max relative quadratic energy drift 2.57e-12 (denominator max(1,|E0|)). Same eigenvalue across preparations is expected for a linear autonomous operator, not evidence of novel geometry. No unique golden amplification; overlaps are preparation-dependent and phase gradients not matched. No autonomous logarithmic hierarchy or critical-line behavior, no proof or decisive broader falsification. Selected material parameters, prepared stationary vortex, discrete radial domain, nonrelativistic matter, only linearized evolution and one random seed. No full nonlinear conservation/radiation, interacting two-vortex test, laboratory validation, independent CI replay or priority claim. Next: nonlinear angular competition and isolated-pair interaction with matched angular momentum; if testing l4 onset, extrapolate near collision with same dx across domains and track Krein signatures, not merely coarse eigenvalue maxima. No notification threshold met.

## Replay source (combined u128.py, u128extra.py, u128threshold.py)
Run OPENBLAS_NUM_THREADS=1 python u128.py. Original execution split into three scripts; combined below with unchanged numerical operations. Full stdout reproduced by replay.
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.sparse import diags,bmat,eye
from scipy.sparse.linalg import spsolve,eigs,expm_multiply
from scipy.linalg import eigvals,eig,eigvalsh

def lap(n,R,m):
 d=R/n;x=(np.arange(n)+.5)*d;f=np.arange(n+1)*d
 a=(f[:-1]+f[1:])/(x*d*d)+m*m/x**2;a[-1]+=f[-1]/(x[-1]*d*d)
 o=-f[1:-1]/(d*d*np.sqrt(x[:-1]*x[1:]));return x,diags([o,a,o],[-1,0,1],format='csc')

def state(m,g,k,R,n):
 x,T=lap(n,R,m);_,T0=lap(n,R,0);w=np.sqrt(x);H=eye(n,format='csc')+k*k*T0
 X=np.linspace(0,R,501);h=2.3*np.exp(-X*X/2) if m==0 else .65*np.exp(-X*X/10)
 def fun(x,y):return np.vstack([y[1],(1-x**(2*m)*y[0]**2)*y[0]])
 b=solve_bvp(fun,lambda a,b:np.array([a[1],b[0]]),X,np.vstack([h,np.gradient(h,X)]),S=np.diag([0.,-2*m-1.]),tol=1e-9,max_nodes=20000);assert b.success
 q=x**m*b.sol(x)[0];Q=q*w;V=spsolve(H,w*q*q)
 for j in range(40):
  q=Q/w;v=V/w;F=np.r_[T@Q+(1+(g*q*q-v)/(1-g))*Q,H@V-w*q*q];err=np.max(np.abs(F))
  if err<2e-10:break
  J=bmat([[T+diags(1+(3*g*q*q-v)/(1-g)),diags(-q/(1-g))],[diags(-2*q),H]],format='csc');delta=spsolve(J,-F);Q+=delta[:n];V+=delta[n:]
 assert err<2e-8 and np.linalg.norm(Q)>1 and q.min()>-1e-8,(err,q.min())
 return q,v,err

def mat(m,g,k,R,n,l,c,q,v):
 _,Tplus=lap(n,R,m+l);_,Tminus=lap(n,R,m-l);_,Tl=lap(n,R,l);I=eye(n,format='csc');C=4*c*c/k**4
 base=diags(1+(g*q*q-v)/(1-g));D=diags(g*q*q/(1-g));W=diags(q/(1-g));Q=diags(q);H=I+k*k*Tl
 return bmat([[Tplus+base+D,D,-W,None],[-D,-Tminus-base-D,W,None],[None,None,None,np.sqrt(C)*I],[-np.sqrt(C)*Q,-np.sqrt(C)*Q,np.sqrt(C)*H,None]],format='csc')

def scan(m,g,k,R,n,ls,cs,targets=None):
 q,v,err=state(m,g,k,R,n);out={}
 for c in cs:
  for l in ls:
   M=mat(m,g,k,R,n,l,c,q,v)
   if targets is None:
    z=eigvals(M.toarray(),check_finite=False);i=np.argmax(z.imag);z0=z[i];count=int(np.sum(z.imag>1e-5))
   else:
    t=targets[c,l]; z,vec=eigs(M,k=4,sigma=t+1e-5j,tol=1e-10,v0=np.ones(4*n));i=np.argmin(abs(z-t));z0=z[i];a=vec[:,i];res=np.linalg.norm(M@a-z0*a)/np.linalg.norm(a);assert res<1e-6,res;count=-1
   print('mode',m,g,k,R,n,c,l,round(z0.real,10),round(z0.imag,10),'count',count,'state',err,flush=True)
   out[c,l]=z0
 return out

def energy(M,n,g,c,k):
 I=eye(n,format='csc');C=4*c*c/k**4
 S=bmat([[I,None,None,None],[None,-I,None,None],[None,None,None,I/(np.sqrt(C)*(1-g))],[None,None,I/(np.sqrt(C)*(1-g)),None]],format='csc')
 G=S@M;assert np.max(abs((G-G.T).data),initial=0)<1e-10
 return G

if __name__=='__main__':
 for m,g,k in [(1,0,.1),(1,0,.3),(1,.5,.1),(0,0,.1)]:
  ls=[1,2,3,4];cs=[1,.05,.005];r=scan(m,g,k,18,100,ls,cs)
  for c in cs:
   selected=[l for l in ls if r[c,l].imag>0.03]
   if selected:
    for R,n in [(18,200),(18,400),(24,400)]:scan(m,g,k,R,n,selected,[c],r)
 m,g,k,R,n=1,0,.1,18,100
 q,v,_=state(m,g,k,R,n)
 for c in [1,.1,.05,.02,.01,.0075,.005,.003,.002,.001]:
  M=mat(m,g,k,R,n,4,c,q,v);G=energy(M,n,g,c,k);z,L,V=eig(M.toarray(),left=True,right=True);i=np.argmax(z.imag);print('l4 sweep',c,z[i],eigvalsh(G.toarray(),subset_by_index=[0,3]),flush=True)
 for m,n in [(1,200),(0,200)]:
  q,v,_=state(m,g,k,R,n)
  for l in ([4,5,6] if m else [1,2,3,4]):
   for c in [1,.005]:
    M=mat(m,g,k,R,n,l,c,q,v);z=eig(M.toarray(),left=False,right=False);print('full rescan',m,n,l,c,np.max(z.imag),flush=True)
 m,n,c,l=1,100,.005,4;q,v,_=state(m,g,k,R,n);x=(np.arange(n)+.5)*R/n;M=mat(m,g,k,R,n,l,c,q,v);G=energy(M,n,g,c,k);z,L,V=eig(M.toarray(),left=True,right=True);i=np.argmax(z.imag);left=L[:,i];base=q*np.sqrt(x);rng=np.random.default_rng(128)
 for name,phase in [('golden',2*np.pi/((1+np.sqrt(5))/2)**2*np.log(x)),('generic',2*np.log(x)),('power',x**.5),('random',rng.uniform(-np.pi,np.pi,n))]:
  a=base*np.exp(1j*phase);u=np.r_[a,np.zeros(3*n)];u=u/np.linalg.norm(u);t=np.array([0.,2.,4.]);hist=expm_multiply(-1j*M,u,start=0,stop=4,num=3,traceA=-1j*M.diagonal().sum());p=abs(hist@left.conj());rate=np.log(p[-1]/p[0])/4;E=np.array([np.vdot(y,G@y).real for y in hist]);print('time',name,'overlap',p[0],'rate',rate,'expected',z[i].imag,'energyerr',max(abs(E-E[0]))/max(1,abs(E[0])),flush=True);assert abs(rate-z[i].imag)<1e-7 and max(abs(E-E[0]))/max(1,abs(E[0]))<1e-7
 for R,n in [(18,100),(18,200),(18,400),(24,400)]:
  m,g,k,l=1,0,.1,4;q,v,_=state(m,g,k,R,n)
  for c in [.004,.005,.006,.007,.008]:
   M=mat(m,g,k,R,n,l,c,q,v);z=eigvals(M.toarray());i=np.argmax(z.imag);print('threshold',R,n,c,z[i],flush=True)
  G=energy(M,n,g,c,k);print('energy min',R,n,eigvalsh(G.toarray(),subset_by_index=[0,1]),flush=True)
~~~
RESUME HERE: distinguish retardation-triggered angular branch collision from nonlinear saturation; no new arithmetic evidence. Manager audit before promotion.
