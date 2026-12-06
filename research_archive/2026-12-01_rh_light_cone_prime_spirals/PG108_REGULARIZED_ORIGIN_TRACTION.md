# P-G108 — Remove polar-coordinate singularity from mixed-mode open traction
2026-12-06. Exact continuum quadratic-form integration by parts on finite annuli; finite numerical evidence. PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff M108; no fundamental-discovery notification.
Preflight: root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8, BOARD M108 tail. Exact PG97 528b4f0a1a4c7e5711825f8d203960e7be556122 and PG107 5e2dfeae141fc00d3f652bb68c752af48159fb06; PG102 blob e94a385e. CI summary 632bfc45 (run 47615215207, 06:14:34 UTC) predates this experiment; no CI claim. Full historical conversations and exhaustive archive not recovered. No changes to other lanes, schedules, gates, prior evidence or protected workflows.

## Regularized Hessian
Use PG97 coordinates x=log(r/ell), f(x), v=f', a(x), b=a', e=exp(-2a), s=sin f, c=cos f, k=lambda N² exp(-2x). The problematic polar tangent term in the angular Hessian is e(j'-A j)² with A=v cot f. On any finite annulus without sin f=0,
 int e(j'-Aj)² dx = int e[j'²+(A²+A'-2bA)j²] dx - [e A j²]_inner^outer.
A²+A'-2bA=(v'-2bv)cot f-v². Substitute the PG97 background equation exactly to obtain the coefficient
 Vj = c*(e N² c+2k s v-k c v²-2b k s v)/(e+k s²)-v².
It contains NO division by sin f. The other apparently singular term is removed by s(j'-Aj)=s j'-v c j. This is an exact on-background form transformation, not a different fitted material law. It avoids cancellation when f is close to pi or zero. Boundary terms matter: in vacuum A=-N and the transformed outer traction loses the +N projector on j. Near a regular core f-pi~r^N, A~N, and the transformed leading inner stiffness is U diag(e |m-N|, e(m+N),m) U^T, where U=[[1,1,0],[1,-1,0],[0,0,sqrt(2)]]/sqrt(2); vacuum core stiffness uses orders m+N,|m-N|,m. These are leading regularity approximations, not exact finite-radius impedances. The outer patch uses the transformed vacuum form (not exact same finite-radius boundary as PG107 unless coefficients have attained vacuum). The reformulated bulk form is nonsingular in sin f, although x is still a logarithmic coordinate and finite origin cutoff persists. At fixed annulus and exact coefficients the transformation includes the displayed boundary term; discretizing before versus after integration by parts need not produce identical matrices.

## Executed local experiment
NumPy/SciPy in container, OPENBLAS_NUM_THREADS=1. N=m=3, lambda=.7, same PG97 BVP and physical pin controls. Hybrid mesh uniform log r up to r=2, uniform r beyond with step <=2dx. 8 cases, 190 frequencies each (.2:.02:.98 and 1.02:.02:4), 1520 native/vacuum frequency pairs, 3040 sparse solves and 8480 RHS (40 below gap x2 +150 above x3 per native or vacuum). All per-frequency unitarity/symmetry checks and final origin and vacuum refinement assertions passed. Maximum unitarity discrepancy 7.371e-12. No source optimization. Reference is R24,dx=.0125,inner=-12, native. Rows: R,dx,inner,pin; max vacuum norm(S0-I); max and RMS complex relative determinant difference from reference:
24,.025,-8,none; .4847250; .04337019,.01829484
24,.0125,-8,none; .1219364; 4.957683e-7,1.704571e-7
24,.0125,-12,none; .1219358; 0,0
24,.0125,-16,none; .1219364; 2.102047e-7,8.257082e-8
36,.0125,-12,none; .1882052; .001507339,.000524319
24,.00625,-12,none; .03051350; .01092466,.004603221
24,.0125,-12,power; .1219358; .05066148,.03611279
24,.0125,-12,random; .1219358; .05063382,.03534763

The previously large native inner-cutoff sensitivity (PG107, phase change ~.935 radians at w=.2 when inner changed -8 to -12) disappears in this regularized computation: at all sampled frequencies the complex relative determinant changes <5e-7 for inner -8/-12/-16. This supports the polar coefficient numerical pathology explanation rather than physical origin resonance. The hybrid mesh also reduces the max vacuum error by approximately fourfold per halving of dx, but absolute vacuum error remains .0305 at finest resolution; no full continuum certification. At w=.2,.5 finest vacuum error 2.7054e-6,3.7206e-5. Changes combine integration by parts, regular boundary approximation and radial mesh, so isolated attribution to a single change is not experimentally controlled. Source-independent peak diagnostic |w dtheta/dw| using separately unwrapped phases below/above gap and prominence .5: coarse high-band peaks at 1.28,1.98,2.9,3.04,3.16,3.3,3.42,3.56,3.68,3.82; reference has only 1.28,1.98; finest only 1.28,2.0; R36 only 1.32,2.0; power/random only 1.28,2.0. All rows have below-gap peaks .22,.50,.74, reference max 67.52634, finest 67.53947. Frequency grid not refined; cannot certify widths or positions. No independently predicted common log spacing, prime frequencies or arithmetic hierarchy. The high-frequency many-peak appearance is not stable under refinement. This is a numerical repair of a selected physical model, not a fundamental RH law; no laboratory experiment. Material parameters, mesh and diagnostic selected by investigator.

## Reproduction delta
Extract PG97 Python through assemble, remove run/main. Set global N=m=3,lam=.7. Keep background unchanged (call background(N,lam,inner,R)). Replace form with:
~~~python
def form(N,lam,x,bg,m,Y,pin):
 f,v,a,b=bg;s=np.sin(f);c=np.cos(f);e=np.exp(-2*a);r2=np.exp(2*x);g,gx,j,jx,h,hx=Y;z=N*s*gx+m*v*j;k=lam*N*N/r2
 if pin=='vac':return gx*gx+jx*jx+(m*m+N*N)*(g*g+j*j)+4*N*m*g*j+hx*hx+(m*m+r2)*h*h,r2*(g*g+j*j+h*h)
 A=e+k*s*s
 Vj=(e*N*N*c+2*k*s*v-k*c*v*v-2*b*k*s*v)*c/A-v*v
 Q=e*(gx*gx+m*m*g*g+jx*jx+(m*m+Vj)*j*j+4*N*c*m*g*j+N*N*np.cos(2*f)*g*g-4*h*(v*gx+N*N*s*c*g+N*s*m*j)+2*h*h*(v*v+N*N*s*s))
 Q+=hx*hx+(m*m+r2)*h*h+lam/r2*(z*z+2*N*v*m*(s*gx*j+g*(s*jx-v*c*j))+4*c*g*N*v*z+np.cos(2*f)*g*g*N*N*v*v)
 pp=.12*r2*(1+(np.exp(x)/2)**2)**-2
 if pin=='random':
  aa,bb=np.random.default_rng(961205).uniform(-.25,.25,2);pp*=np.exp(aa*np.sin(x)+bb*np.cos(2*x))
 if pin!='none':Q+=pp*h*h
 M=(r2*e+lam*N*N*s*s)*g*g+(r2*e+lam*v*v)*j*j+r2*h*h
 return Q,M
~~~
In assemble replace grid by
~~~python
 x=np.r_[np.linspace(inner,np.log(2),int(np.ceil((np.log(2)-inner)/dx))+1),np.log(np.linspace(2,R,int(np.ceil((R-2)/(2*dx)))+1)[1:])]
~~~
Keep n,d and all 2-point quadrature/polarization; replace ff with return form(N,lam,xx,bg,m,Y,pin), remove mat slicing; replace return with
~~~python
 K,M=mat(K),mat(M);e=np.exp(-2*sol.sol(inner)[2])
 D=U@np.diag([m+N,abs(m-N),m])@U.T if pin=='vac' else U@np.diag([e*abs(m-N),e*(m+N),m])@U.T
 return emb(K,D,0),M
~~~
Use following outer solve and test driver (same executed numerical operations; packaged delta not separately rerun as a whole):
~~~python
from scipy.special import hankel1,h1vp,kve
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import spsolve
from scipy.signal import find_peaks
U=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
N=m=3;lam=.7
def emb(A,D,at):
 ii=np.arange(at,at+3);return A+csc_matrix((D.ravel(),(np.repeat(ii,3),np.tile(ii,3))),shape=A.shape)
def calc(K,M,w,R):
 z=w*R;ls=[m+N,abs(m-N),m];hs=[hankel1(l,z) for l in ls[:2]];ds=[z*h1vp(l,z)/h for l,h in zip(ls,hs)]
 if w>1:
  z=R*np.sqrt(w*w-1);hs.append(hankel1(m,z));ds.append(z*h1vp(m,z)/hs[-1])
 else:
  z=R*np.sqrt(1-w*w);ds.append(-z*(kve(m-1,z)+kve(m+1,z))/(2*kve(m,z)))
 ds=np.array(ds);hs=np.array(hs);D=U@np.diag(ds)@U.T;C=U[:,:len(hs)]*np.sqrt(ds.imag[:len(hs)]);F=np.zeros((K.shape[0],len(hs)),complex);F[-3:]=C
 Y=spsolve(emb(K-w*w*M,-D,K.shape[0]-3),F);S=-np.eye(len(hs))-2j*C.T@Y[-3:];P=np.diag(np.conj(hs)/abs(hs));S=P@S@P
 err=np.linalg.norm(S.conj().T@S-np.eye(len(hs)));assert err<1e-7;assert np.linalg.norm(S-S.T)<1e-7
 return S,err
W=np.r_[np.arange(.2,1,.02),np.arange(1.02,4.001,.02)]
def run(R,dx,inner,pin):
 sol=background(N,lam,inner,R);K,M=assemble(sol,N,lam,m,R,dx,inner,pin);K0,M0=assemble(sol,N,lam,m,R,dx,inner,'vac');D=[];vac=[];err=0
 for w in W:
  S,e=calc(K,M,w,R);S0,e0=calc(K0,M0,w,R);D.append(np.linalg.det(S0.conj().T@S));vac.append(np.linalg.norm(S0-np.eye(len(S0))));err=max(err,e,e0)
 D=np.array(D);vac=np.array(vac);print(R,dx,inner,pin,vac.max(),err,flush=True);return D,vac
cases=[(24,.025,-8,'none'),(24,.0125,-8,'none'),(24,.0125,-12,'none'),(24,.0125,-16,'none'),(36,.0125,-12,'none'),(24,.00625,-12,'none'),(24,.0125,-12,'power'),(24,.0125,-12,'random')]
a=[run(*c) for c in cases];D=np.array([x[0] for x in a]);vac=np.array([x[1] for x in a])
for c,d in zip(cases,D):
 print(c,np.max(abs(d-D[2])),np.sqrt(np.mean(abs(d-D[2])**2)))
 for ix in (np.where(W<1)[0],np.where(W>1)[0]):
  z=W[ix];p=np.unwrap(np.angle(d[ix]));delay=z*np.gradient(p,z);peaks,_=find_peaks(abs(delay),prominence=.5);print(z[peaks],max(abs(delay)))
assert np.max(abs(D[1]-D[2]))<1e-5 and np.max(abs(D[3]-D[2]))<1e-5
assert vac[5].max()<vac[2].max()/3
~~~
## RESUME HERE / manager handoff
The numerical origin problem is substantially removed at sampled frequencies; no new arithmetic emergence. Do not continue routine refinements without a discriminating observable. Use the regular form to compare actual homogeneous pole condition versus driven phase-delay maxima (complex-frequency outgoing traction with specified sheet, independently varied radius, material controls), or derive exact finite-annulus near-core regularity error before any claimed intrinsic resonance. P1/G1 open. No user notification warranted.
