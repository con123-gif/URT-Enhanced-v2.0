import ast, hashlib,sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.spatial.distance import cdist
from scipy.special import spherical_jn

np.set_printoptions(precision=9,suppress=True)
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
tree=ast.parse(raw.decode().split('# For any 50-component complex vertex scalar')[0]);tree.body=[n for n in tree.body if not(isinstance(n,ast.Assign) and any(isinstance(a,ast.Name) and a.id in ('Delta','eta') for a in n.targets))];s={};exec(compile(tree,'native','exec'),s)
p=s['points']; C=s['C']; P=np.stack([s['P3'],s['P5']]); F=C@s['Plinear']; neg=np.argmin(np.linalg.norm(p[:,None,:]+p[None,:,:],axis=2),axis=1); faces=[tuple(np.flatnonzero(r)) for r in C]; J=np.eye(20)[[faces.index(tuple(sorted(neg[list(f)]))) for f in faces]]
assert np.linalg.norm(J@P[0]+P[0])+np.linalg.norm(J@P[1]-P[1])<1e-12
edges=[(i,j) for i in range(12) for j in range(12) if abs(np.linalg.norm(p[i]-p[j])-2)<1e-10]; R=np.array([(2*p[i]+p[j])/3 for i,j in edges]); R/=np.linalg.norm(R[0]); H=np.array([[int(i in f and j in f) for i,j in edges] for f in faces]); e,V=eigh(H@H.T);W=(V/np.sqrt(e))@V.T@H; J60=np.eye(60)[[edges.index((neg[i],neg[j])) for i,j in edges]]
assert np.linalg.norm(W@J60-J@W)<1e-12 and np.linalg.norm(W@W.T-np.eye(20))<1e-12
B=np.stack([W.T@x@W for x in P]); U=np.concatenate([eigh(x)[1][:,-4:] for x in B],axis=1); assert np.linalg.norm(U.T@U-np.eye(8))<1e-12
# Fixed dimensionless 3D reciprocal grid, no response or target used in selection.
q=np.array([(i,j,k) for i in range(-3,4) for j in range(-3,4) for k in range(-3,4) if i or j or k],float)
# unit radius, common real atomic form factor divided out, per-carbon amplitude
Qr=q@R.T; A0=np.exp(1j*Qr).mean(axis=1); G=1j*Qr*np.exp(1j*Qr)/60
DI=2*np.real(A0.conj()[:,None]*G); complexG=np.vstack([G.real,G.imag]); Iodd=np.linalg.norm(DI@B[0]); print('grid',len(q),'dimensionless qR range',np.linalg.norm(q,axis=1).min(),np.linalg.norm(q,axis=1).max(),'equilibrium amplitude imaginary max',max(abs(A0.imag)))
def sv(M):
 a=np.linalg.svd(M,compute_uv=False); nz=a[a>1e-10];return (len(nz), float(nz[-1]) if len(nz) else 0, float(nz[0]/nz[-1]) if len(nz) else None)
print('bare intensity ranks full/hidden/odd/even',*[sv(M) for M in [DI,DI@U,DI@U[:,:4],DI@U[:,4:]]]); print('complex amplitude ranks full/hidden',sv(complexG),sv(complexG@U)); assert sv(DI)[0]==30 and sv(DI@U)[0]==4 and sv(complexG)[0]==60
assert Iodd<1e-12; print('bare odd Jacobian Frobenius',Iodd)
# Explicit phase-stepped reference: calibrated scalar LO phase at each q (unit amplitude here), exact recovery for any static sample amplitude.
phases=np.array([1,1j,-1,-1j]);
def amplitude(u): return np.exp(1j*Qr*(1+u[None,:])).mean(axis=1)
def retrieve(A):
 I=abs(A[None,:]+phases[:,None])**2
 return (I[0]-I[2]+1j*(I[1]-I[3]))/4
# Pair reversal test at both manager settings, known mapped radial outputs solely for detector injection (NOT molecular dynamics).
D=np.zeros(50)
for n,sign in [('tetrahedron',1),('octahedron',-1)]:
 g=s['geom'][n];D[g['v_offset']:g['v_offset']+g['V']]=sign*g['Pdip'][:,0]
D/=np.linalg.norm(D); d=F@D; g=s['geom']['dodecahedron'];x,y,z=s['unitrows'](g['points']).T
for c in [(2+np.sqrt(5))/3,np.sqrt(5)-8/3,0.]:
 Q=np.zeros(50);Q[g['v_offset']:g['v_offset']+g['V']]=x*x-y*y+c*(x*x+y*y-2*z*z);Q/=np.linalg.norm(Q); v=F@Q
 h=P.sum(0)@(2*d*v); print('shape',c,'injected bare mixed amplitudes', [np.linalg.norm(a@h) for a in P]);u=W.T@h
 for a in [.01,.02,.04]:
  plus=amplitude(a*u);minus=amplitude(-a*u); diff=(plus-minus)/(2*a); detector=(abs(plus)**2-abs(minus)**2)/(2*a)
  lo=(retrieve(plus)-retrieve(minus))/(2*a); recon=np.linalg.lstsq(complexG,np.r_[lo.real,lo.imag],rcond=None)[0]
  print('dose',a,'bare sign-difference norm',np.linalg.norm(detector),'phase retrieval residual',np.linalg.norm(lo-diff),'recovered channel norms',[np.linalg.norm(T@W@recon) for T in P],'full error',np.linalg.norm(recon-u))
  assert np.linalg.norm(lo-diff)<1e-12 and np.linalg.norm(recon-u)<.001
  if c==(2+np.sqrt(5))/3:assert np.linalg.norm(detector)<1e-12
# Powder derivative of Debye scattering intensity for radial motions.
# I(q)=sum_ij j0(q r_ij)/60^2. gradient coordinate i uses 2 symmetric pair terms.
sep=R[:,None,:]-R[None,:,:];dist=cdist(R,R); directional=np.divide(np.einsum('ijk,ik->ij',sep,R),dist,out=np.zeros_like(dist),where=dist>0)
radq=np.arange(1,11,dtype=float);powder=np.array([2*k*np.sum(-spherical_jn(1,k*dist)*directional,axis=1)/3600 for k in radq]);print('powder rank',sv(powder),'hidden Jacobian norm',np.linalg.norm(powder@U));assert sv(powder)[0]==1 and np.linalg.norm(powder@U)<1e-12
# Stronger nonlinear parity test: fixed even background, odd sign reversal; no assumption of linear scattering displacement.
rng=np.random.default_rng(991);err=0;lo_diff=0
for _ in range(128):
 u=.015*rng.standard_normal(60); e=(u+J60@u)/2;o=(u-J60@u)/2; ap=amplitude(e+o);am=amplitude(e-o);err=max(err,np.max(abs(abs(ap)**2-abs(am)**2)));lo_diff=max(lo_diff,np.linalg.norm(retrieve(ap)-retrieve(am)));assert np.max(abs(am-ap.conj()))<1e-12
print('128 parity controls, max intensity discrepancy',err,'max complex separation',lo_diff);assert err<1e-12 and lo_diff>1e-3
print('PASS: inversion symmetric intensity cannot read signed odd channel; powder loses both to first order; calibrated complex amplitude locally identifies all 60 radial coordinates in ideal 3D grid.')
# Geometric control: independent non-equal truncations, retaining connectivity and inversion.
# Predeclared rational controls, not fitted to measured bond lengths.
for t in [.25,1/3,.4]:
 R1=np.array([(1-t)*p[i]+t*p[j] for i,j in edges]);R1/=np.linalg.norm(R1[0]);M=q@R1.T;A=np.exp(1j*M).mean(axis=1);g=1j*M*np.exp(1j*M)/60;L=np.vstack([g.real,g.imag]);k=2*np.real(A.conj()[:,None]*g)
 print('truncation',t,'short-vs-other unscaled bond ratio',(1-2*t)/t,'full complex',sv(L),'hidden complex',sv(L@U),'intensity hidden',sv(k@U));assert sv(L)[0]==60 and sv(L@U)[0]==8 and sv(k@U)[0]==4
# Independent measured two-bond null from Hedberg et al., Science 254 (1991), 410-412.
# Predicted equal bond difference is exactly 0 at t=1/3; reported difference is 0.057(6) angstrom, estimated 2 sigma.
# No measured inputs are used above. The observed difference is a test of the ideal equal-edge C60 material hypothesis ONLY.
print('equal-edge null difference (angstrom, no scale needed)',0,'measured difference and reported 2sigma interval',.057,(.057-.006,.057+.006));assert .057-.006>0
# Realistic reciprocal support control: elastic Ewald caps, 12 polar x 32 azimuth angles.
# Incident wavevectors along one axis or three orthogonal axes, dimensionless probe kR fixed before comparison.
from scipy.linalg import null_space
V0=null_space(U.T)
angles=np.pi*np.arange(1,13)/24;az=2*np.pi*np.arange(32)/32
out=np.array([(np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)) for a in angles for b in az]); delta=out-np.array([0,0,1]);
for kr in [1.,3.,5.]:
 for n in [1,3]:
  Q=kr*np.concatenate([np.roll(delta,k,axis=1) for k in range(n)]);A=Q@R.T;g=1j*A*np.exp(1j*A)/60;L=np.vstack([g.real,g.imag]);N=L@V0;uu,ss,_=np.linalg.svd(N,full_matrices=False);uu=uu[:,ss>1e-10];effective=L@U-uu@(uu.T@L@U)
  print('Ewald kR',kr,'axes',n,'full',sv(L),'eight with 52 nuisances',sv(effective),'detector count',len(Q))
# No laboratory claims based on numerical rank; tiny singular values imply practical invisibility.
