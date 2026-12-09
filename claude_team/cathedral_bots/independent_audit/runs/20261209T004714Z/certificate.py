#!/usr/bin/env python3
"""Independent audit: dynamic electric response of the two-site native tube.
2026-12-09T004714Z. Conditional finite-model candidate; manager replay required.
No gate closure or notification. No RH work.

PROVENANCE
Read Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE
3e308e61b16e9b270f3ad036d564d14143ebaafd, AGENTS and strategy reset
53ecf509b4bf6655508e8009051b406c6586bff8. Manager 20261209T000932Z README
c1b57c6a0da41edddbb2b24a9a36830534379470 focuses on four-body collisions.
Prior audit 20261208T234428Z certificate 2961c17116ead46687db9f782afbdd3ceaaa773a.
Native_computation 20261209T000621Z REPORT f682dba030fdc4f4c9865bccb2882d4e2ec6744e,
solver bc30d7e4cb872a3799e2053e30e0f6d678e0ea97 and exact results read.
Gauge_pole 20261209T001838Z certificate and lowrank read. Hidden-selector
compressed report not decoded. Private checkpoint search retrieved relevant
worker snippets, not a complete historical reconciliation. All seven specified
Dec 8 source packages materialized and principal report openings inspected.
NOV7 source from original-action package, verified original git blob below.
Distinct from manager collision work and native computation's next closed
spatial-cycle task: temporal electric response on the existing open edge.

MODEL
Retain sibling hypotheses, not native-selected physical identifications:
declared vertex ray, unsuppressed cubic gains, charge-two bright species,
spatial and temporal hopping c=(pi/e)^2, hidden masses 18,16, triangle
weight d=1/2, external Euclidean transfer time. Dense direct angular FFT
of complete slice weight and all three current derivatives replaces
Bessel convolution; dense temporal blocks and eigensystem replace matrix-free
separate-root contraction. Same radial quadrature as sibling.

PROOF
M=S/lambda positive transfer, simple normalized leading p, N signed edge flux.
Let t_j in [0,1) be excited eigenvalues, x_j=<u_j,Np>.
Twist M(a_k)=exp(i a_k N) M exp(-i a_k N). Cyclic movement of unitaries
shows ordered trace depends only on differences a_(k+1)-a_k: electric
plaquette in temporal gauge, not spatial magnetic twist. External probe,
not autonomous dynamics. At infinite Euclidean temporal length the action
is minus log ordered trace. Contact D=2 sum (1-t_j)|x_j|^2.
Connected derivative at distinct slices r>=1:
C_r=sum (1-t_j)^2 t_j^(r-1)|x_j|^2 (i[N,M] Hermitian).
Thus action Hessian at temporal frequency omega is
K(omega)=D-2 sum_(r>=1) C_r cos(r omega)
=2(1-cos omega) sum_j (1-t_j^2)|x_j|^2/(1-2t_j cos omega+t_j^2).
The series converges absolutely for the finite gapped transfer.
K(0)=0, K(omega)>0 off zero mod 2pi if Np not proportional to p.
Coefficient of squared lattice electric difference:
P=lim K(omega)/(4 sin^2(omega/2))=sum (1+t_j)/(1-t_j)|x_j|^2.
Hence Var_p(N)<=P<=(1+t_max)/(1-t_max) Var_p(N).
No physical charge or time unit follows. Finite periodic trace is not
exactly equal to the infinite-time expression; numerical comparisons
test the approximation, not a theorem of equality.

REPRODUCE
git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 >/tmp/nov7.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python certificate.py /tmp/nov7.py
Requires numpy/scipy. Delta and eta assignments removed before executing
native prefix. Sibling reference outputs used only in regression assertions.
Five dense solves, 18 direct finite-period action Hessian comparisons.
Max finite-difference discrepancy 7.076e-12. All assertions passed.
E coefficient changes with radial resolution; small effect of spatial
hidden propagation changes sign, so no robust screening/enhancement claim.
No interval bounds, hidden-radius/Fourier convergence, external CI or manager
review. No physical alpha or hidden occupation calculated.

NEXT
Use this identity as regression in sibling closed-cycle solver and derive
common electric/magnetic cell normalization and temporal scale. Full
radial/Fourier convergence and physical source/charge embedding required,
along with dynamical gauge integration. Do not identify P with alpha inverse
or divide by 64. Hidden reverse amplitude remains unresolved.
"""
import sys,hashlib,itertools as it
from pathlib import Path
import numpy as np
from scipy.special import roots_laguerre,iv
from scipy.linalg import eigh
src=Path(sys.argv[1]).read_bytes(); sha=hashlib.sha1(('blob '+str(len(src))+'\0').encode()+src).hexdigest(); assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in src.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
E=ns['Eglobal'];V=(E[:,0]+E[:,3])/np.sqrt(2);inds=[]
for name in ns['names']:
 z=ns['geom'][name];inds+=list(range(z['offset'],z['offset']+z['V']))
D=ns['D'];K=(D@D+ns['Cbridge'])[np.ix_(inds,inds)];F=ns['C']@ns['Plinear'];m=float(V@K@V);g=np.array([np.linalg.norm(ns[p]@(F@V)**2) for p in ['P3','P5']]);mu=np.array([18.,16.]);c=ns['r']**2;d=.5
print('source',sha,'m,g,c',m,g.tolist(),c)
def build(R,spatial,ng):
 cs=c if spatial else 0.
 u,w=roots_laguerre(R); r=np.sqrt(u/(m/2+1.5*c)); w*=np.exp(-(g@g/4)*r**4)
 s=1/np.sqrt(mu/2+c+cs/2)
 flux=np.array(list(it.product(range(-1,2),repeat=5)));n,h,j,k,l=flux.T
 pairs=list(it.product(range(R),repeat=2)); nr=len(pairs); nf=len(flux); dim=nr*nf
 diff=(flux[:,None,:]-flux[None,:,:])%ng; index=tuple(diff.transpose(2,0,1));
 t=np.arange(ng)*2*np.pi/ng; A,b,jj,kk,ll=np.meshgrid(*([t]*5),indexing='ij',sparse=True)
 W=np.zeros((dim,dim)); Js=[np.zeros_like(W) for _ in range(3)]
 for a,(i0,i1) in enumerate(pairs):
  X=c*r[i0]*r[i1];B0=g*r[i0]**2*s;B1=g*r[i1]**2*s;Y=cs*s*s
  z=np.exp(X*np.cos(A)+B0[0]*np.cos(b)+B0[1]*np.cos(jj)+B1[0]*np.cos(kk)+B1[1]*np.cos(ll)+Y[0]*np.cos(2*A+b-kk)+Y[1]*np.cos(2*A+jj-ll))
  sl=slice(a*nf,(a+1)*nf); W[sl,sl]=(np.fft.fftn(z)/ng**5).real[index]
  for ii,der in enumerate([-X*np.sin(A),-2*Y[0]*np.sin(2*A+b-kk),-2*Y[1]*np.sin(2*A+jj-ll)]):
   Js[ii][sl,sl]=(np.fft.fftn(z*der)/ng**5).imag[index]
 M=np.zeros_like(W); root=np.zeros_like(W)
 for f,(nn,hh,j0,k0,l0) in enumerate(flux):
  q1=nn-2*hh-2*j0;q2=-nn-2*k0-2*l0
  H=np.sqrt(np.outer(w,w)); A1=H*iv(abs(q1),c*np.outer(r,r));A2=H*iv(abs(q2),c*np.outer(r,r));
  scale=iv(abs(nn),d)**2/iv(0,d)**2*np.prod([iv(abs(a),c*b*b) for a,b in zip((hh,j0,k0,l0),(s[0],s[1],s[0],s[1]))])
  T=scale*np.kron(A1,A2); ii=np.arange(nr)*nf+f;M[np.ix_(ii,ii)]=T
  e,U=eigh(T);assert e.min()>-1e-12;root[np.ix_(ii,ii)]=(U*np.sqrt(np.maximum(e,0)))@U.T
 S=root@W@root; lam,p=eigh(S); assert lam.min()>-1e-11*lam[-1]; val=lam[-1];G=p[:,-1];S/=val; lam/=val
 N=np.tile(n,nr); v=N*G-S@(N*G); parts=np.array([root@J@root@G/val for J in Js]); assert np.linalg.norm(parts.sum(axis=0)-v)<1e-10
 C=parts@parts.T; d0=2*(N*G)@v; a=p.T@(N*G); a[-1]=0.; t=lam[:-1]; a=a[:-1]; assert np.max(t)<1
 P=np.sum(a*a*(1+t)/(1-t));
 def kernel(omega):return float(np.sum(2*(1-t*t)*(1-np.cos(omega))*a*a/(1-2*t*np.cos(omega)+t*t)))
 print('case',R,spatial,ng,'dim',dim,'lambda',val,'C1',v@v,'diam',d0,'maxexc',t.max(),'C',C.tolist(),'E_coeff',P,'K(pi/2)',kernel(np.pi/2),'K(pi)',kernel(np.pi),flush=True)
 assert abs(2*np.sum((1-t)*a*a)-d0)<1e-11
 if spatial:
  target={1:(1.1064977217251215,.00011759840323319539,.00023562786939868434),2:(1.0869020640085416,.00013952537291049018,.0002795971605821059)}[R]
  print('sibling deltas',np.array([val,v@v,d0])-target);assert max(abs(np.array([val,v@v,d0])-target))<2e-8
 if R==1:
  for nt in (8,12):
   Z0=np.trace(np.linalg.matrix_power(S,nt));
   for mode in (0,nt//4,nt//2):
    w0=2*np.pi*mode/nt; profile=np.cos(w0*np.arange(nt)); norm=profile@profile
    def act(eps):
     Q=np.eye(dim,dtype=complex)
     for a0 in eps*profile:
      u=np.exp(1j*a0*N);Q=Q@(u[:,None]*S*u.conj()[None,:])
     assert abs(np.trace(Q).imag)<1e-10
     return -np.log(np.trace(Q).real/Z0)
    fd=[]
    for eps in (.02,.01):fd.append((act(eps)+act(-eps))/(eps*eps*norm))
    rich=(4*fd[1]-fd[0])/3
    exact=kernel(w0);err=abs(rich-exact);print('time',nt,mode,'FD',fd,'Richardson',rich,'spectral',exact,'err',err,flush=True);assert err<2e-9
 return val,v@v,d0,P
if __name__=='__main__':
 a=build(1,True,13);b=build(1,True,17);assert max(abs(np.array(a)-b))<1e-9
 build(2,True,17);build(1,False,17);build(2,False,17)
 print('PASS: independently reproduced small native tube and electric response controls')

# EXACT CAPTURED OUTPUT (case rows and Richardson errors, full raw stdout in private checkpoint)
# source 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 m,g,c 3.384414077444636 [0.7360006574003386, 0.27386127875258415] 1.3357057070547476
# case 1 True 13 dim 243 lambda 1.106497721725124 C1 0.0001175984032331952 diam 0.00023562786939868398 maxexc 0.004053390489043059 C [[0.00011756466534243891, 1.1130658982828769e-08, -2.219355423474826e-09], [1.1130658982828769e-08, 8.692684077509959e-09, -2.1245283026913456e-09], [-2.219355423474826e-09, -2.1245283026913456e-09, 1.1471656165447254e-08]] E_coeff 0.00011846250591287632 K(pi/2) 0.0002360581421895722 K(pi) 0.00047039518745391293
# sibling deltas [ 2.44249065e-15 -1.89735380e-19 -3.52365706e-19]
# time 8 0 err 2.0816681711721677e-12
# time 8 2 err 1.885759181186747e-12
# time 8 4 err 1.167103035309286e-12
# time 12 0 err 2.3129646346357414e-12
# time 12 3 err 1.5309165068456976e-12
# time 12 6 err 1.7471448007962131e-12
# case 1 True 17 dim 243 lambda 1.106497721725123 C1 0.00011759840323319523 diam 0.000235627869398684 maxexc 0.004053390489043062 C [[0.0001175646653424391, 1.1130658982829933e-08, -2.2193554234746767e-09], [1.1130658982829933e-08, 8.692684077509976e-09, -2.1245283026913494e-09], [-2.2193554234746767e-09, -2.1245283026913494e-09, 1.1471656165447271e-08]] E_coeff 0.00011846250591287632 K(pi/2) 0.0002360581421895722 K(pi) 0.00047039518745391293
# sibling deltas [ 1.55431223e-15 -1.62630326e-19 -3.25260652e-19]
# time 8 0 err 1.3877787807814455e-12
# time 8 2 err 1.1918697365859154e-12
# time 8 4 err 8.201582316937073e-13
# time 12 0 err 2.3129646346357414e-12
# time 12 3 err 1.5309165068456976e-12
# time 12 6 err 1.7471448007962131e-12
# case 2 True 17 dim 972 lambda 1.0869020640085412 C1 0.00013952537291049035 diam 0.00027959716058210634 maxexc 0.035708025459316915 C [[0.0001393520360194662, 6.955828468180238e-08, 6.811128563447852e-09], [6.955828468180238e-08, 1.1193934864322206e-08, -2.1323922125366975e-09], [6.811128563447852e-09, -2.1323922125366975e-09, 1.3668914094327949e-08]] E_coeff 0.00014062087975795514 K(pi/2) 0.00028014250525958535 K(pi) 0.0005581036234756879
# sibling deltas [-4.44089210e-16  1.62630326e-19  4.33680869e-19]
# case 1 False 17 dim 243 lambda 1.100209497743684 C1 0.00011757979748109029 diam 0.00023559067597044947 maxexc 0.004602729512983351 C [[0.00011757979748109044, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]] E_coeff 0.00011844393652992116 K(pi/2) 0.00023602096675053762 K(pi) 0.00047032076461802556
# time 8 0 err 2.7755575615628897e-12
# time 8 2 err 7.0756709410861596e-12
# time 8 4 err 2.8255648688857438e-12
# time 12 0 err 3.2381504884900372e-12
# time 12 3 err 6.813347059935956e-12
# time 12 6 err 2.4341631683390264e-12
# case 2 False 17 dim 972 lambda 1.0809021831946666 C1 0.00013960581537956517 diam 0.0002797589582471015 maxexc 0.035729894429227374 C [[0.00013960581537956492, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]] E_coeff 0.00014070315473645637 K(pi/2) 0.0002803052128321897 K(pi) 0.0005584253989604788
# PASS: independently reproduced small native tube and electric response controls
