"""Native Gaussian slab transfer and conditional canonical graded matter. See report."""
import sys, hashlib, importlib.util, itertools
from pathlib import Path
import numpy as np
from scipy.linalg import null_space, eigh
from scipy.optimize import brentq
p=Path(sys.argv[1]);raw=p.read_bytes();sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();assert sha=='7d34dc24a88d2d809e2bab85c1a8073bf61ff94c'
spec=importlib.util.spec_from_file_location('v61',p);v=importlib.util.module_from_spec(spec);sys.modules[spec.name]=v;spec.loader.exec_module(v)
D=np.asarray(v.DIRECTIONS);lookup={tuple(x):j for j,x in enumerate(D)}
base=(0,0,0,0);sq=[v.spatial_square(base,i,j) for i,j in itertools.combinations(range(3),2)];tri=[]
for i in range(3):
 for bits in itertools.product((-1,0),repeat=2):
  m,_=v.triangle_bits(i,bits);tri.extend([v.bottom_triangle(base,i,m),v.top_triangle(base,i,m)])
assert len(sq)==3 and len(tri)==24

def rows(faces,k,slab):
 C=np.zeros((len(faces),14 if slab else 3),complex)
 for i,f in enumerate(faces):
  for a,b in zip(f,f[1:]+f[:1]):
   delta=tuple(np.subtract(b,a));sign=1 if delta in lookup else -1;j=lookup[tuple(sign*np.array(delta))]
   x=(np.array(a)+b)/2; pos=x[1:]+x[0]/2
   col=j+3*int(x[0]) if j<3 else j+3
   C[i,col]+=sign*np.exp(1j*k@pos)
 return C

def slab(k):
 C=rows(tri,k,True);T=C[:,6:];L=C[:,:6]
 P=np.eye(24)-T@np.linalg.pinv(T,rcond=1e-12);S=.5*L.conj().T@P@L
 assert np.linalg.norm(P@P-P)<1e-10
 K=.5*rows(sq,k,False).conj().T@rows(sq,k,False)
 # fix transverse gauge on each slice
 g=2*np.sin(k/2); U=null_space(g[None,:]);assert U.shape==(3,2)
 G=np.kron(np.eye(2),g[:,None]);assert np.linalg.norm(S@G)<1e-9
 A=U.conj().T@(S[:3,:3]+K/2)@U;E=U.conj().T@(S[3:,3:]+K/2)@U;B=U.conj().T@S[:3,3:]@U
 return A,E,B,U,S,K

rng=np.random.default_rng(8); mx=0.; worst=0.; lo=10.
for k in rng.uniform(-np.pi,np.pi,(256,3)):
 A,E,B,U,S,K=slab(k);mx=max(mx,np.linalg.norm(A-E));worst=max(worst,np.linalg.norm(B-B.conj().T));lo=min(lo,np.linalg.eigvalsh(-(B+B.conj().T)/2)[0])
print('random slab: A-E',mx,'B antiHerm',worst,'min -B',lo)
for k in [np.array([.1,0,0]),np.array([1.,2.,3.]),np.array([2.9,2.9,2.9])]:
 A,E,B,U,S,K=slab(k);print(k,'A',A,'-B',-B)
# Exact slab factorization: independent cube incidence formula.
sg=np.array(list(itertools.product((-1,1),repeat=3)));X=[]
for i in range(3):
 Xi=np.zeros((8,8));
 for a,b in enumerate(sg):Xi[a,np.where(np.all(sg==b*(1-2*np.eye(3,dtype=int)[i]),axis=1))[0][0]]=1
 X.append(Xi)
X=np.array(X)
def cube_J(k):
 c=np.cos(k/2);g=2*np.sin(k/2);a=k/4
 L=6*np.eye(8)-2*np.einsum('i,ijk->jk',c,X)
 # F=T_bottom^* spatial incidence, after row midpoint rephasing.
 F=np.column_stack([-sg[:,i]*np.exp(1j*(2*sg[:,i]*a[i]-sg@a)) for i in range(3)])
 J=.5*F.conj().T@np.linalg.solve(L,F.conj())
 return J.real,L,F
# Positive weighted-transverse identity using exact sum over cube Laplace exponents.
def weights(k):
 c=np.cos(k/2);g=2*np.sin(k/2);w=np.zeros((3,3))
 for i,j in itertools.combinations(range(3),2):
  l=3-i-j
  # integral exp(-6t) sinh(2c_i t) sinh(2c_j t)
  # * [c_l cosh(2c_l t)+sinh(2c_l t)] dt
  w[i,j]=w[j,i]=sum(s[i]*s[j]*(c[l]+s[l])/(6-2*np.dot(c,s)) for s in sg)/8
 J=sum((w[i,j]*np.outer(g[j]*np.eye(3)[i]-g[i]*np.eye(3)[j],g[j]*np.eye(3)[i]-g[i]*np.eye(3)[j]) for i,j in itertools.combinations(range(3),2)),np.zeros((3,3)))
 return J,w
maxcube=0.;maxweight=0.;minw=1e10
for k in rng.uniform(-np.pi,np.pi,(256,3)):
 A,E,B,U,S,K=slab(k);J,L,F=cube_J(k);J2,w=weights(k)
 maxcube=max(maxcube,np.linalg.norm(J+S[:3,3:]));maxweight=max(maxweight,np.linalg.norm(J-J2));minw=min(minw,w[np.triu_indices(3,1)].min())
assert mx<1e-12 and worst<1e-12 and lo>0 and maxcube<1e-12 and maxweight<1e-12 and minw>0
print('cube identity checks max direct, weights, min W',maxcube,maxweight,minw)
# General directions photon energies/residues vs full 11-link Schur.
# Uniform time translation in physical midpoint coordinates.
for n in (13,26,52,104,208):
 for direct in ([1,0,0],[1,1,0],[1,2,3]):
  k=2*np.pi/n*np.array(direct)/np.linalg.norm(direct);A,E,B,U,S,K=slab(k);J=(-B-B.conj().T)/2
  a=(A+E)/2;lam,W=eigh(a,J);assert min(lam)>1;ep=np.arccosh(lam)
  # eigenvectors W satisfy W* J W=I, residue R= W diag(1/2sinh E) W*.
  R=(W/(2*np.sinh(ep)))@W.conj().T
  # Compare temporal Fourier inversion at n_t=0,1,3.
  nt=16384;omega=2*np.pi*np.arange(nt)/nt;mat=2*a[None,:,:]-2*np.cos(omega)[:,None,None]*J[None,:,:];inv=np.linalg.inv(mat)
  err=0.
  for t in (0,1,3):
   num=np.mean(np.cos(t*omega)[:,None,None]*inv,axis=0);pred=(W*(np.exp(-t*ep)/(2*np.sinh(ep))))@W.conj().T;err=max(err,np.linalg.norm(num-pred)/np.linalg.norm(pred))
  assert err<1e-9
  print('photon',n,direct,'E/k',ep/np.linalg.norm(k),'2k equal-time residue eigenvalues',np.linalg.eigvalsh(2*np.linalg.norm(k)*R),'quadrature relerr',err)
# Independent all-five native scalar geometry + charge-neutral source mass
# hypothesis. Execute only native geometry prefix, avoiding Delta/eta.
nov=Path(sys.argv[2]);raw=nov.read_bytes();sh=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();assert sh=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};src=raw.decode().split('# The same 64 histories')[0];src='\n'.join(x for x in src.splitlines() if not x.startswith(('Delta=','eta=')));exec(compile(src,str(nov),'exec'),ns)
C=ns['C'];P3=ns['P3'];P5=ns['P5'];P=ns['Plinear'];ico=ns['ico'];L=ico['b1']@ico['b1'].T
vals,U=np.linalg.eigh(L);Ul=U[:,abs(vals-(5-np.sqrt(5)))<1e-10];Uh=U[:,abs(vals-(5+np.sqrt(5)))<1e-10];assert Ul.shape==Uh.shape==(12,3)
# Original frustrated ground words M=4, energy=-6 (as Q161).
adj=5*np.eye(12)-L;ground=[]
for plus in itertools.combinations(range(12),8):
 s=-np.ones(12);s[list(plus)]=1
 if abs(s@adj@s/2+6)<1e-10:ground.append(s)
assert len(ground)==30
# canonical norm on all-five vertex quotient; lift ground orientation.
idx=np.concatenate([np.arange(ns['geom'][name]['offset'],ns['geom'][name]['offset']+ns['geom'][name]['V']) for name in ns['names']]);Kall=(ns['D']@ns['D']+ns['Cbridge'])[np.ix_(idx,idx)]
results=[]
for s in ground:
 w=P.T@s;w/=np.linalg.norm(w);x=P@w;f=(C@x)**2
 Y=Ul.T@np.diag(C.T@f)@Uh
 sv=np.linalg.svd(Y,compute_uv=False);kappa=w@Kall@w; l3=2/9*np.linalg.norm(P3@f)**2;l5=7/32*np.linalg.norm(P5@f)**2
 results.append(np.r_[sv,kappa,l3,l5])
res=np.array(results);print("orbit spread", np.ptp(res,axis=0));assert np.max(np.ptp(res[:,[0,1,2,4,5]],axis=0))<1e-12 and min(res[:,3])>0
imin=np.argmin(res[:,3]);sval,kappa,l3,l5=res[imin,:3],*res[imin,3:]
print('native normalized scalar direction, 30 words, source sv, stiffness, P3/P5 quartics',res[imin], 'stiffness range',res[:,3].min(),res[:,3].max(),'minimum multiplicity',sum(abs(res[:,3]-kappa)<1e-12))
# Mean field: same source all eight Q96 carriers (one 3-generation triplet
# per colour/species); this extension assumes unit contact and canonical
# time, not the original Q161 determinant. No Delta or experimental values.
# Fock sea per 8d block contains four negative eigenvalues. For h radial,
# m=s_j*h^2, W=r sum(1-cos p). Minimize in x=h^2>=0. Include P3 only
# (rail-independent truncation) and equal weight P5 (new control).
from scipy.optimize import minimize_scalar
r=float(v.R_EXACT)
vac={}
for n in (16,32,64):
 t=2*np.pi*(np.arange(n)+.5)/n-np.pi;p0=np.stack(np.meshgrid(t,t,t,indexing='ij'),axis=-1).reshape(-1,3)
 baseE=np.sqrt(np.sum(np.sin(p0)**2,axis=1)+(r*np.sum(1-np.cos(p0),axis=1))**2)
 for label,quart in [('P3',l3),('P3+P5 unit control',l3+l5)]:
  for mult in (1,8):
   # subtract vacuum constant without changing curvature. Stable difference
   # sqrt(b²+m²)-b=m²/(sqrt(b²+m²)+b).
   def fun(x):
    m=sval*x;e=np.sqrt(baseE[:,None]**2+m[None,:]**2);return .5*kappa*x+quart*x*x-4*mult*np.mean(np.sum(m*m/(e+baseE[:,None]),axis=1))
   def grad(x):
    e=np.sqrt(baseE[:,None]**2+(sval*x)[None,:]**2);return .5*kappa+2*quart*x-4*mult*np.mean(np.sum(sval*sval*x/e,axis=1))
   # grad >= kappa/2 +2 quart*x -4 mult sum(s); beyond bound strictly increasing.
   xmax=max(1.,2*mult*sum(sval)/quart);xs=np.r_[0,np.geomspace(1e-6,xmax,180)];gg=np.array([grad(x) for x in xs]);roots=[brentq(grad,a,b) for a,b,ga,gb in zip(xs[:-1],xs[1:],gg[:-1],gg[1:]) if ga*gb<0];cand=[0.]+roots;best=min(cand,key=fun);e=np.sqrt(baseE[:,None]**2+(sval*best)[None,:]**2);curv=2*quart-4*mult*np.mean(np.sum(sval*sval*baseE[:,None]**2/e**3,axis=1));rad=kappa if best==0 else 4*best*curv
   assert rad>0 and fun(best)<=1e-10 and grad(xmax)>0
   # for x>0, grad' increasing, because grad'' >0. At most 2 roots; bracket cert conditional.
   vac[label,mult]=(best,rad)
   print('uniform sea',n,label,mult,'stationary x',roots,'best x',best,'energy',fun(best),'radial m2',rad,'fermion poles',sval*best)
print('ALL ASSERTIONS PASSED')
# RPA connected response around selected uniform branch. Unit bare DEC
# curvature is a shape/scale convention, not physical charge identification.
# Fermionic current uses the conserved spatial Peierls vertex (q=1 probe).
# Charge-squared sum for u,d colour triplets, e and neutral nu: 8/3.
for label,mult in [('P3',1),('P3',8),('P3+P5 unit control',8)]:
 x,rad=vac[label,mult]; masses=sval*x; q2=1 if mult==1 else 8/3
 for n in (16,32,64):
  k=2*np.pi/n;t=2*np.pi*(np.arange(n)+.5)/n-np.pi
  p0=np.stack(np.meshgrid(t,t,t,indexing='ij'),axis=-1).reshape(-1,3);p1=p0+np.array([k,0,0]);j=np.column_stack([np.zeros(len(p0)),np.cos(p0[:,1]),np.zeros(len(p0)),np.zeros(len(p0)),r*np.sin(p0[:,1])]);j2=np.sum(j*j,axis=1)
  def d(p,m):return np.column_stack([np.sin(p),np.full(len(p),m),r*np.sum(1-np.cos(p),axis=1)])
  terms=[]; et=0.;bt=0.;st=0.;threshold=1e6
  for sv,m in zip(sval,masses):
   d0=d(p0,m);d1=d(p1,m);e=np.linalg.norm(d0,axis=1);e1=np.linalg.norm(d1,axis=1);u=d0/e[:,None];u1=d1/e1[:,None];uj=np.sum(u*j,axis=1);u1j=np.sum(u1*j,axis=1);dot=np.sum(u*u1,axis=1)
   T0=4*(j2-uj**2);Tk=2*(j2*(1+dot)-2*uj*u1j);assert min(Tk)>-1e-12
   seag=2*np.mean(T0/(2*e));terms.append((seag,Tk,e+e1));threshold=min(threshold,np.min(e+e1));et+=q2*2*np.mean(T0/(2*e)**3);bt+=q2*(seag-2*np.mean(Tk/(e+e1)))/k**2
   # scalar radial mass vertex m'=2 sqrt(x) sv, tadpole already in rad.
   Ts0=4*(1-u[:,3]**2);Ts=2*(1+dot-2*u[:,3]*u1[:,3]);st+=mult*4*x*sv**2*2*np.mean(Ts0/(2*e)-Ts/(e+e1))
  A,E,B,*_=slab(np.array([k,0,0]));aa=float(np.trace((A+E)/2).real/2);jj=float(-np.trace(B).real/2)
  def pi(E):return q2*sum(seag-2*np.mean(Tk*den/(den**2-E**2)) for seag,Tk,den in terms)
  def inv(E):return 2*(aa-jj*np.cosh(E))+pi(E)
  assert inv(0)>0
  upper=min(2*k,.999*threshold);pole=brentq(inv,0,upper) if inv(upper)<0 else float('nan')
  # Near threshold the analytic continuation may not have an isolated real pole.
  assert rad+4*np.sin(k/2)**2+st>0
  print('RPA',label,mult,n,'Ekin,Bkin',et,bt,'c2 derivative',(1+bt)/(1+et),'pole/k',pole/k,'threshold/k',threshold/k,'scalar static',rad+4*np.sin(k/2)**2+st)
print('RPA ASSERTIONS PASSED')
# Small genuinely dynamical positive-transfer test: transverse real photon
# cosine mode + uniform radial field + two spatial momenta, one of the two
# Cl4 irreducible copies of the first generation pair. Not full Gauss theory.
from scipy.sparse.linalg import LinearOperator,eigsh
from numpy.polynomial.hermite import hermgauss
gam,_=v.gamma_matrices();I4=np.eye(4)
# Fock lift on fixed particle number of the 8 one-body modes.
def fock_maps(npart):
 masks=[sum(1<<i for i in c) for c in itertools.combinations(range(8),npart)];lookup={m:i for i,m in enumerate(masks)};ops=np.zeros((8,8,len(masks),len(masks)))
 for a,m in enumerate(masks):
  for j in range(8):
   if not (m>>j)&1:continue
   mj=m^(1<<j);sj=(-1)**((m&((1<<j)-1)).bit_count())
   for i in range(8):
    if (mj>>i)&1:continue
    si=(-1)**((mj&((1<<i)-1)).bit_count());ops[i,j,lookup[mj|(1<<i)],a]=si*sj
 return ops

def joint_transfer(L,order,npart):
 k=2*np.pi/L;A,E,B,*_=slab(np.array([k,0,0]));a=float(np.trace((A+E)/2).real/2);j=float(-np.trace(B).real/2);ag=np.sqrt(a*a-j*j)
 ah=L*(1+kappa/2);jh=L;al=np.sqrt(ah*ah-jh*jh)
 z,w=hermgauss(order);q=z/np.sqrt(ag);h=z/np.sqrt(al);wq=w*np.exp(z*z)/np.sqrt(ag);wh=w*np.exp(z*z)/np.sqrt(al)
 Kg=np.sqrt(wq[:,None]*wq[None,:])*np.exp(-a*(q[:,None]**2+q[None,:]**2)/2+j*q[:,None]*q[None,:]);Kh=np.sqrt(wh[:,None]*wh[None,:])*np.exp(-ah*(h[:,None]**2+h[None,:]**2)/2+jh*h[:,None]*h[None,:]-L*l3*(h[:,None]**4+h[None,:]**4)/2)
 # identical normalization across occupation sectors; exact constants cancel.
 K=np.kron(Kg,Kh);assert min(np.linalg.eigvalsh(K))>-1e-12
 ops=fock_maps(npart);dF=ops.shape[-1];W=[];sites=np.arange(L);pp=np.array([0,k]);U=np.exp(1j*sites[:,None]*pp)/np.sqrt(L);profile=np.sqrt(2/L)*np.cos(k*sites)
 for qa in q:
  S=U.conj().T@(np.sin(qa*profile)[:,None]*U);C=U.conj().T@((1-np.cos(qa*profile))[:,None]*U)
  for hh in h:
   H=np.kron(np.diag(np.sin(pp)),gam[0])+np.kron(S,gam[1])+np.kron(np.eye(2)*sval[0]*hh*hh,gam[2])+np.kron(r*(np.diag(1-np.cos(pp))+C),gam[3]);HF=np.einsum('ij,ijab->ab',H,ops,optimize=True);assert np.linalg.norm(HF-HF.conj().T)<1e-11
   ee,VV=eigh(HF);W.append((VV*np.exp(-ee/2))@VV.conj().T)
 W=np.array(W);ng=len(W);dim=ng*dF
 def apply(vv):
  arr=vv.reshape(ng,dF);a1=np.einsum('gij,gj->gi',W,arr);a2=K@a1;return np.einsum('gij,gj->gi',W,a2).ravel()
 op=LinearOperator((dim,dim),matvec=apply,dtype=np.complex128);nev=16 if npart==4 else 1;rg=np.random.default_rng(100*L+order+npart);v0=rg.normal(size=dim)+1j*rg.normal(size=dim);ev,VV=eigsh(op,k=nev,which='LA',tol=1e-10,v0=v0);i=np.argsort(ev)[::-1];ev=ev[i];VV=VV[:,i];assert ev[-1]>0 and np.linalg.norm(apply(VV[:,0])-ev[0]*VV[:,0])/ev[0]<1e-8
 E=-np.log(ev/ev[0]);prob=abs(VV[:,0].reshape(ng,dF))**2;Q=np.repeat(q,order);HH=np.tile(h,order)
 if npart==4:
  var=[]
  for obs in (Q,HH):
   vv=(obs[:,None]*VV[:,0].reshape(ng,dF)).ravel();amp=abs(VV.conj().T@vv)**2;variance=float(np.sum(abs(vv)**2)-amp[0]);vv-=np.vdot(VV[:,0],vv)*VV[:,0]
   # Separate Lanczos measure for this insertion, to avoid missing odd scalar states.
   # Project out the ground and use the observable as seed; higher precision
   # numerical leakage may access other states, so retain only nonzero overlap.
   def subapply(zz):
    zz=zz-VV[:,0]*np.vdot(VV[:,0],zz);out=apply(zz);return out-VV[:,0]*np.vdot(VV[:,0],out)
   if obs is HH:
    # h parity commutes with T since Higgs source is quadratic; restrict odd.
    nh=order//2
    def lift(zz):
     z0=np.zeros((order,order,dF),complex);z0[:,:nh]=zz.reshape(order,nh,dF)/np.sqrt(2);z0[:,-nh:]=-z0[:,:nh][:,::-1];return z0.ravel()
    def drop(zz):
     z0=zz.reshape(order,order,dF);return ((z0[:,:nh]-z0[:,-nh:][:,::-1])/np.sqrt(2)).ravel()
    sub=LinearOperator((order*nh*dF,)*2,matvec=lambda zz:drop(apply(lift(zz))),dtype=np.complex128);es,vs=eigsh(sub,k=6,which='LA',tol=1e-10,v0=drop(vv));aa=abs(vs.conj().T@drop(vv))**2
   else:
    sub=LinearOperator((dim,dim),matvec=subapply,dtype=np.complex128);es,vs=eigsh(sub,k=20,which='LA',tol=1e-10,v0=vv);aa=abs(vs.conj().T@vv)**2
   peaks=sorted([(float(-np.log(e0/ev[0])),float(a0)) for e0,a0 in zip(es,aa) if a0>1e-6]);var.append((variance,peaks))
  print('joint neutral',L,order,'dim',dim,'lambda',ev[0],'E photon/radial overlaps',var,'h2',np.sum(HH[:,None]**2*prob),'A2',np.sum(Q[:,None]**2*prob),flush=True)
 return ev[0]
for L in (4,8,16):
 for order in (9,13):
  lam4=joint_transfer(L,order,4);lam3=joint_transfer(L,order,3);lam5=joint_transfer(L,order,5)
  assert abs(np.log(lam5/lam3))<1e-8
  print('particle-hole eigenvalue check',lam3,lam5,abs(np.log(lam5/lam3)),flush=True)
  print('joint charged addition/removal',L,order,-np.log(lam5/lam4),-np.log(lam3/lam4),flush=True)
print('JOINT TRANSFER ASSERTIONS PASSED')
