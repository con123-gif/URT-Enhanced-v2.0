# P-G99 — nonlinear scalar release and exact affine relaxation

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for analytic affine formula and scalar convexity; numerical evidence for restricted finite-element relaxation only. P1/G1 OPEN. Manager handoff, no notification.

Preflight: AGENTS a45bff80; research state 91e1c96f; research log 4fccb595; protocol ca67d897; continuity 61459cfd; BOARD 320b316c (M99 assigns homogeneous mixed-mode open traction/free ringdown); PRIME_GEOMETRY c633efb8; CI summary 2e050440 (run 47567733623 at 21:11 UTC, predates work, physical gates open). PG98 exact commit 8232eb77ede744dd64d3b630286b4bb6ba66ff02 and its script read. Follow the more specific PG98 continuation (release m0/m4), not repeat traction sweeps. Earlier full historical transcripts and exhaustive archive not recovered. No old files, schedules, gates, or workflows edited.

## Two independent releases of the PG98 constrained path

Use the same dimensionless S² field and scalar, energy units pi E0, x=log(r/ell), angular mean. Static energy E = integral dx mean [exp(-2a)(|n_x|²+|n_phi|²)+a_x²+a_phi²+r²a²+lambda/r² F²], F=n dot(n_x cross n_phi). N=3, lambda=.7. PG98 path n_e=normalize(n0+e W), a_e=a0+e h cos(2phi), with compact m2 eigenvector W. No primes or zeta encoded.

1. Affine relaxation. In Cartesian dimensionless coordinates define positive 2x2 gradient tensor A = integral (exp(-2a) partial_i n dot partial_j n + partial_i a partial_j a) d²r/(2pi). Let M=integral a² and S=integral lambda [n dot(n_1 cross n_2)]² with same normalization. Original E=tr A+M+S. For orientation-preserving invertible affine map y=P r, pull both fields back by P^-1. With d=det P>0, E(P)=d tr(P^-T A P^-1)+d M+S/d. Topological charge invariant by change of variables. The positive matrix in the gradient trace has determinant det A/d², so AM-GM gives E(P)>=2 sqrt(det A)+2 sqrt(M S) when A positive definite and M,S positive. Equality attained by P=(S/M)^(1/4) (A/sqrt(det A))^(1/2), up to left rotation. Thus a radial Derrick test is insufficient: independent shear and dilation can lower a deformed energy by (sqrt(eig1)-sqrt(eig2))²+(sqrt(M)-sqrt(S))². Exact on whole plane, or on finite domain transformed together with its boundary. NOT an admissible fixed-annulus boundary variation without further extension/cutoff control. For an exact whole-plane stationary field, A isotropic and M=S are necessary. Measured finite-domain virial residual is not proof of exact stationarity.

2. Scalar relaxation at fixed n_e. In log coordinates solve -a_xx-a_phiphi+r² a=exp(-2a) G, G=|n_x|²+|n_phi|², with boundary scalar held at prior path values. Second variation in any nonzero homogeneous-boundary scalar direction b is 2 integral dx mean [b_x²+b_phi²+(r²+2 exp(-2a)G)b²]>0. Hence the energy is strictly convex in the scalar, and any scalar stationary point is unique in the fixed-field function space; finite-dimensional positive quadratic part ensures coercivity and a unique Galerkin minimizer. This permits genuine scalar higher-harmonic release without assuming a slow-manifold approximation in the dynamics. At small e, quadratic forcing from m2 includes m0 and m4 (cos² and sin² terms), so suppressing these terms may produce a spurious turning point. Scalar minimization leaves n and its degree exactly unchanged. It is NOT unconstrained time evolution, and n itself remains fixed at each chosen path point.

## Executed receipt

Local Python NumPy/SciPy in container, OPENBLAS_NUM_THREADS=1. 6 affine scans x14 amplitudes =84 tensor evaluations, 6 scalar scans x9 amplitudes +4 expanded-harmonic =58 minimizations. Each scan independently recreated BVP and FE eigenmode (13 setups across two scripts and final expanded run). Same native path and two *preparation* controls, not altered material laws: multiply compact profile by (1+r²/4)^(-1/2) (power) or exp(A sin x+B cos2x) (seed 991205, A,B uniform[-.25,.25]). Meshes R=64 dx=.018 ang=64, R=96 dx=.009 ang=96, inner x=-10. Scalar correction piecewise linear radial FE, cos mphi m=0,2,4,6,8 with zero correction endpoints; fine native check also m through16. Positive Hessian and damped Newton, stop if decrement squared <1e-16; final asserted <1e-13. All programmed assertions in actually executed scripts passed. Max final decrement squared 5.91411e-17. Affine tensor formula checked by direct transformed matrix and three nonoptimal shear/dilation controls at every point; max charge error 1.17468e-7, radial virial discrepancy 7.524e-12; max affine-curve mesh discrepancy 7.77903e-5. Scalar mesh discrepancy 3.07589e-6 native, 1.45425e-5 power, 3.40738e-6 random; native e=.20 sign robust across tested meshes. Extended m16 check changed energy at tested points by at most about 5e-13 at printed precision. No certified continuum limit.

Fine native energy changes relative to corresponding e=0 baseline:
e      raw           affine-min    scalar-min
.08   -6.91566469e-5 -6.96348858e-5 -7.27475026e-5
.12   -1.07456455e-4 -1.08841525e-4 -1.25543333e-4
.16   -7.29387156e-5 -7.61829091e-5 -1.29710845e-4
.20   +1.18740489e-4 +1.12069487e-4 -1.86689360e-5
.25   +7.38233242e-4 +7.23801596e-4 +4.07160482e-4
.30   +2.00063019e-3 +1.97259968e-3 +1.32477866e-3
.50   +1.88550618e-2 +1.86538622e-2 +1.40519857e-2

At e=.20 random-profile control also switches +1.01185774e-4 to -2.53185136e-5. Power control stays positive +.00316107720 to +.00285064726; not universal. Native scalar m0 and m4 correction maxima .00434795285 and .00215957371 at e=.20; at .02, 4.41054142e-5 and 2.21115535e-5, consistent with quadratic forcing, not a fitted universal exponent. Affine relaxation alone cannot remove the sampled positive reversal at e=.20; scalar release does. The earlier constrained-path energy barrier at that point is therefore not a barrier in the larger variational space relative to the radial energy. It may still be inaccessible to a release from a lower initial total energy; no monotonic path/actual trajectory asserted. Scalar reversal persists at .25 on the chosen n path. No global minimizer, autonomous saturation, texture splitting, physical spectrum, arithmetic selection, or lab evidence established. Parameters and preparations investigator selected; random/power controls are not changes to constitutive laws.

Physical discriminator: independently calibrate reciprocal medium, lambda, energy and length; hold topological field at controlled quadrupolar displacement, permit scalar equilibration, measure work and induced monopole/fourfold Fourier components. Then compare with both fields released under measured positive total energy and outgoing boundary flux; static lowering does not guarantee dynamical accessibility.

## Replay

The code below combines the two actually executed scripts with PG98's unchanged BVP and FE helpers; combined packaging itself not independently executed. It repeats the same quadratures and Newton steps, adds an energy cross-check, and prints both diagnostics. Run with OPENBLAS_NUM_THREADS=1. Actual receipts above are from the separate local scripts, not CI.

~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import expit
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

def background(N,L,R):
 x=np.linspace(-11,np.log(2*R),1300)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);c=np.cos(f);k=L*N*N/r2;A=e+k*s*s
  return np.array([v,(e*N*N*s*c+2*e*b*v+2*k*s*s*v-k*s*c*v*v)/A,b,r2*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return [l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]]
 z=x-np.log(L**.25*(N/2)**.5);f=2*np.arctan(np.exp(-N*z));a=.7*expit(-2*z);b=-1.4*expit(2*z)*expit(-2*z)
 sol=solve_bvp(fun,bc,x,np.array([f,-N*np.sin(f),a,b]),tol=1e-8,max_nodes=30000);assert sol.success;return sol

def matrices(sol,L,R,dx):
 N=3;m=2;x=np.linspace(-10,np.log(R),int(np.ceil((10+np.log(R))/dx))+1);n=len(x);d=np.diff(x);K=np.zeros((n-1,6,6));M=K.copy()
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;f,v,a,b=sol.sol(xx);s=np.sin(f);c=np.cos(f);e=np.exp(-2*a);r2=np.exp(2*xx)
  def form(Y):
   g,gx,j,jx,h,hx=Y;D=jx-v*c/s*j;z=N*s*gx+m*v*j
   q=e*(gx*gx+m*m*g*g+D*D+m*m*j*j+4*N*c*m*g*j+N*N*np.cos(2*f)*g*g-4*h*(v*gx+N*N*s*c*g+N*s*m*j)+2*h*h*(v*v+N*N*s*s))+hx*hx+(m*m+r2)*h*h+L/r2*(z*z+2*N*v*m*s*(gx*j+g*D)+4*c*g*N*v*z+np.cos(2*f)*g*g*N*N*v*v)
   return q,(r2*e+L*N*N*s*s)*g*g+(r2*e+L*v*v)*j*j+r2*h*h
  B=np.zeros((6,6,n-1))
  for k in range(3):B[2*k,k]=1-t;B[2*k,k+3]=t;B[2*k+1,k]=-1/d;B[2*k+1,k+3]=1/d
  vals=[form(B[:,i]) for i in range(6)]
  for i in range(6):
   K[:,i,i]+=d*vals[i][0]/2;M[:,i,i]+=d*vals[i][1]/2
   for j in range(i):
    q,mass=form(B[:,i]+B[:,j]);K[:,i,j]+=d*(q-vals[i][0]-vals[j][0])/4;M[:,i,j]+=d*(mass-vals[i][1]-vals[j][1])/4;K[:,j,i]=K[:,i,j];M[:,j,i]=M[:,i,j]
 ids=3*np.arange(n-1)[:,None]+np.arange(6)[None,:]
 def mat(A):return coo_matrix((A.ravel(),(np.repeat(ids,6,axis=1).ravel(),np.tile(ids,(1,6)).ravel())),shape=(3*n,3*n)).tocsc()[3:-3,3:-3]
 return x,mat(K),mat(M)


# Replays scalar release and the affine diagnostic in one script using PG98 helpers.
from scipy.sparse.linalg import spsolve
def run(R,dx,ang,mode,mmax=8):
 N=3;L=.7;sol=background(N,L,R);x,K,M=matrices(sol,L,R,dx);ev,V=eigsh(K,k=4,M=M,sigma=-.003,which='LM',tol=1e-10,v0=np.ones(K.shape[0]));r=np.exp(x[1:-1]);cut=np.clip((40-r)/10,0,1);cut=cut*cut*(3-2*cut);p=V[:,0].reshape(-1,3)*cut[:,None];p/=np.max(abs(p[:,:2]))
 if mode=='power':p*=((1+r*r/4)**-0.5)[:,None]
 if mode=='random':
  rng=np.random.default_rng(991205);A,B=rng.uniform(-.25,.25,2);p*=np.exp(A*np.sin(x[1:-1])+B*np.cos(2*x[1:-1]))[:,None]
 p=np.vstack([np.zeros((1,3)),p,np.zeros((1,3))]);d=np.diff(x);n=len(x);ne=n-1;theta=np.arange(ang)*2*np.pi/ang;C=np.cos(2*theta)[None,:];S=np.sin(2*theta)[None,:];c1=np.cos(theta)[None,:];s1=np.sin(theta)[None,:];m=np.arange(0,mmax+1,2);nc=len(m);B=np.cos(m[:,None]*theta);D=-m[:,None]*np.sin(m[:,None]*theta);ids=nc*np.arange(ne)[:,None]+np.arange(2*nc)[None,:];ii=np.repeat(ids,2*nc,axis=1).ravel();jj=np.tile(ids,(1,2*nc)).ravel();data=[]
 for t in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  xx=x[:-1]+t*d;r2=np.exp(2*xx)[:,None];f,v,a,b=[z[:,None] for z in sol.sol(xx)];s=np.sin(f);c=np.cos(f);g,j,h=[z[:,None] for z in ((1-t)*p[:-1]+t*p[1:]).T];gx,jx,hx=[z[:,None] for z in (np.diff(p,axis=0)/d[:,None]).T];shape=(ne,ang);z=np.zeros(shape);one=np.ones(shape);G=g*C;J=j*S
  W=np.stack([z,G,J],-1);Wx=np.stack([-v*G,gx*C,jx*S],-1);Wy=np.stack([-3*s*J,-2*g*S-3*c*J,2*j*C+3*c*G],-1);n0=np.stack([one,z,z],-1);nx=np.stack([z,v*one,z],-1);ny=np.stack([z,z,3*s*one],-1)
  BB=np.concatenate([(1-t)*B,t*B]);BD=np.concatenate([-B,B]);BY=np.concatenate([(1-t)*D,t*D]);data.append((t,r2,a,b,h,hx,W,Wx,Wy,n0,nx,ny,BB,BD,BY))
 def assemble(e,coeff,need=True):
  energy=0.;grad=np.zeros(n*nc);H=np.zeros((ne,2*nc,2*nc));u=coeff.reshape(n,nc);ul=np.concatenate([u[:-1],u[1:]],axis=1)
  for (t,r2,a,b,h,hx,W,Wx,Wy,n0,nx,ny,BB,BD,BY) in data:
   G2,F2=field[t];aa=a+e*h*C+ul@BB;ax=b+e*hx*C+(ul@BD)/d[:,None];ay=-2*e*h*S+ul@BY;w=np.exp(-2*aa)*G2;weight=d/(2*ang);energy+=np.dot(weight,np.sum(w+ax*ax+ay*ay+r2*aa*aa+F2,axis=1))
   if need:
    g=2*((-w+r2*aa)@BB.T+ax@BD.T/d[:,None]+ay@BY.T)*weight[:,None];np.add.at(grad,ids.ravel(),g.ravel())
    H+=2*weight[:,None,None]*(np.einsum('ea,ia,ja->eij',2*w+r2,BB,BB,optimize=True)+(BD@BD.T)[None,:,:]/d[:,None,None]**2+(BY@BY.T)[None,:,:])
  if not need:return energy
  mat=coo_matrix((H.ravel(),(ii,jj)),shape=(n*nc,n*nc)).tocsc()[nc:-nc,nc:-nc];return energy,grad[nc:-nc],mat
 out=[];aff=[]
 scalar_eps=[0,.02,.08,.12,.16,.2,.25,.3,.5] if mmax==8 else [0,.12,.2,.25]
 for e in ([0,.002,.02,.04,.08,.12,.16,.2,.25,.3,.4,.5,.8,1.] if mmax==8 else scalar_eps):
  field={};A6=np.zeros(6)
  for (t,r2,a,b,h,hx,W,Wx,Wy,n0,nx,ny,BB,BD,BY) in data:
   V0=n0+e*W;norm=np.linalg.norm(V0,axis=-1,keepdims=True);U=V0/norm
   def der(D):return (D-U*np.sum(U*D,axis=-1,keepdims=True))/norm
   X=der(nx+e*Wx);Y=der(ny+e*Wy);F=np.sum(U*np.cross(X,Y),axis=-1);field[t]=(np.sum(X*X,axis=-1)+np.sum(Y*Y,axis=-1),L/r2*F*F)
   aa=a+e*h*C;ax=b+e*hx*C;ay=-2*e*h*S;w=np.exp(-2*aa)
   Dx=c1[...,None]*X-s1[...,None]*Y;Dy=s1[...,None]*X+c1[...,None]*Y;sx=c1*ax-s1*ay;sy=s1*ax+c1*ay
   terms=[w*np.sum(Dx*Dx,axis=-1)+sx*sx,w*np.sum(Dy*Dy,axis=-1)+sy*sy,w*np.sum(Dx*Dy,axis=-1)+sx*sy,r2*aa*aa,L/r2*F*F,F/2]
   for k,term in enumerate(terms):A6[k]+=np.dot(d,term.mean(axis=1))/2
  A,B0,C0,M0,S0,Q=A6;T=np.array([[A,C0],[C0,B0]]);detT=np.linalg.det(T);assert detT>0 and M0>0 and S0>0 and abs(Q+3)<2e-5
  Eaff=A+B0+M0+S0;opt=2*np.sqrt(detT)+2*np.sqrt(M0*S0);scale=(S0/M0)**.25;eig,U=np.linalg.eigh(T);P=U@np.diag((eig/np.sqrt(detT))**.5)@U.T*scale
  det=np.linalg.det(P);Z=np.linalg.inv(P);assert abs(det*np.trace(Z@T@Z.T)+det*M0+S0/det-opt)<1e-12
  for s0,h0 in [(1,.1),(.9,-.2),(1.2,.3)]:
   P=s0*np.diag([np.exp(h0),np.exp(-h0)]);det=np.linalg.det(P);Z=np.linalg.inv(P);assert det*np.trace(Z@T@Z.T)+det*M0+S0/det>=opt-1e-12
  aff.append([e,Eaff,opt,Eaff-opt,scale,np.sqrt(eig[1]/eig[0])])
  if e not in scalar_eps:continue
  coeff=np.zeros(n*nc);E0=assemble(e,coeff,False);assert abs(Eaff-E0)<1e-10
  for it in range(10):
   E,g,H=assemble(e,coeff);step=spsolve(H,-g);de=-g@step;assert de>=-1e-20
   if de<1e-16:break
   alpha=1.
   for k in range(20):
    trial=coeff.copy();trial[nc:-nc]+=alpha*step;En=assemble(e,trial,False)
    if En<=E+1e-13:break
    alpha*=.5
   else:raise RuntimeError('line search')
   coeff=trial
  E,g,H=assemble(e,coeff);de=-g@spsolve(H,-g);assert de<1e-13 and E<=E0+1e-12
  out.append([e,E0,E,de,np.max(abs(coeff.reshape(n,nc)),axis=0)[0],np.max(abs(coeff.reshape(n,nc)),axis=0)[2]])
 out=np.array(out);out[:,1:3]-=out[0,1:3];aff=np.array(aff);aff[:,1:3]-=aff[0,1:3]
 print('case',R,dx,ang,mode,mmax,'scalar',out,'affine',aff,flush=True);return out,aff
if __name__=='__main__':
 for mode in ['native','power','random']:
  a,A=run(64,.018,64,mode);b,B=run(96,.009,96,mode);print('mesh scalar/affine',np.max(abs(a[:,1:3]-b[:,1:3])),np.max(abs(A[:,1:3]-B[:,1:3])),flush=True)
 run(96,.009,96,'native',16)

~~~

## Manager handoff / RESUME HERE

Accept the exact affine formula, scalar strict convexity and scoped numerical sign reversal only. Independent audit requested. Next: release n modes as well (m0/m4 tangent corrections or full Cartesian evolution), with proper energy accounting; do not mistake scalar adiabatic minimization for dynamics. Separately respect manager's open-traction obligation; no new ringdown executed this cycle. No notification warranted, no broad RH-related physical law.
