#!/usr/bin/env python3
# Conditional compact collective history/gauge response. ROOT=extracted charged_native.
import sys,math,hashlib
from pathlib import Path
from collections import Counter
from fractions import Fraction
from math import lcm
from itertools import product
import numpy as np
from scipy.linalg import eigh
from scipy.special import logsumexp
from scipy.optimize import minimize_scalar
from numpy.polynomial.legendre import leggauss
ar=Path(sys.argv[1])/'research_archive'
p=ar/'2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py';p101=ar/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py';p124=ar/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py';pv=ar/'2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py'
for z in (p,p101,p124,pv):print(z.name,hashlib.sha256(z.read_bytes()).hexdigest(),flush=True)
s=p101.read_text();old={};exec(s.split('# Exact enumeration:')[0],old);exec(s[s.index('# Exact native hidden face geometry.'):s.index('# All-five geometry:')],old);exec(s[s.index('# Exact Iico Iico^T'):s.index('Pl=sp.simplify(P3v+P5v)')+len('Pl=sp.simplify(P3v+P5v)')],old)
charge={};exec(p124.read_text().split('W=words@xyz')[0],charge);raw=p.read_text();d={'old':old,'charge':charge,'math':math,'np':np,'sp':old['sp'],'lcm':lcm,'Counter':Counter,'Fraction':Fraction};exec(raw[raw.index('V=old['):raw.index('# Q124 U96 links')],d)
n=len(d['masks']);assert n==444
axis=np.asarray(charge['Wcoef'],float);axis=axis[:,:,0]+float(charge['phi'])*axis[:,:,1];axis=axis[d['masks']];axis/=np.linalg.norm(axis,axis=1)[:,None]
sigma=np.asarray([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]);u=np.linalg.eigh(np.einsum('xi,ijk->xjk',axis,sigma))[1][:,:,1]
i,j=np.array([(i,j,b) for i,j,b in d['links']])[:,:2].T;J=np.array([float(a)+math.sqrt(5)*float(b) for a,b in d['jfield'].values()]);assert list(d['jfield'])==list(zip(i,j))
U=np.einsum('ij,ij->i',u[i].conj(),u[j])*np.sqrt(2/(1+np.einsum('ij,ij->i',axis[i],axis[j])));assert max(abs(abs(U)-1))<1e-12
HR=np.zeros((n,n),complex);HL=HR.copy();HR[i,j]=1j*J;HR[j,i]=HR[i,j].conj();HL[i,j]=1j*J*U;HL[j,i]=HL[i,j].conj()
adj=[set() for _ in range(n)]
for x,y,z in zip(i,j,J):
 if abs(z)>1e-10:adj[x].add(y);adj[y].add(x)
for ix in np.argsort(-abs(J),kind='stable'):
 x,y=int(i[ix]),int(j[ix]);seen={x};todo=[x]
 while todo:
  z=todo.pop()
  for w in adj[z]:
   if {z,w}=={x,y}:continue
   if w not in seen:seen.add(w);todo.append(w)
 if y in seen:break
else:raise AssertionError('no cycle')
print('history edge',x,y,'J',J[ix],flush=True)
vs=pv.read_text();ns={'np':np,'Fraction':Fraction}
for line in vs.splitlines():
 if line.startswith(('R_EXACT =','M_EXACT =')):exec(line,ns)
exec(vs[vs.index('def gamma_matrices()'):vs.index('def periodic_shift(')],ns);r,M=float(ns['R_EXACT']),float(ns['M_EXACT']);gams,g5=ns['gamma_matrices']();I4=np.eye(4)
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*v) for v in product((0,-1),repeat=3)]);GF=g5@np.array([(gams[t+1]-r*I4)/2 if t<3 else (gams[0]-I4)/16 for t in range(11)]);GB=GF.conj().transpose(0,2,1)
shape=np.array([6,2,2,2]);sites=np.array(list(product(*map(range,shape))));V=len(sites);kk=np.array([np.pi,np.pi,np.pi,0]);sign=np.rint(np.cos(sites@kk)).astype(int);lookup={tuple(v):t for t,v in enumerate(D)};j0=np.zeros(11,complex)
for a in range(3,11):
 b=lookup[tuple(np.r_[1,-1-D[a,1:]])];j0[a]+=1/16;j0[b]+=np.exp(-1j*D[a]@kk)/16
assert np.max(abs(j0.imag))<1e-12;j0=j0.real;assert abs(j0@(1-np.exp(-1j*D@kk)))<1e-12
bi=int(np.flatnonzero(abs(j0)>1e-12)[0]);b0=np.eye(11)[bi];c0=j0/np.sqrt(V);A=np.r_[np.full(3,3*np.pi/4),[-np.pi/4,np.pi/2,np.pi/2,5*np.pi/4,np.pi/2,5*np.pi/4,5*np.pi/4,2*np.pi]]
print('type',bi,'D',D[bi],'j',j0,flush=True)
ps=2*np.pi*sites/shape;ps[:,0]+=np.pi/shape[0];shift=(shape//2)*np.array([1,1,1,0]);partner=np.ravel_multi_index(((sites+shift)%shape).T,shape);sel=np.flatnonzero(np.arange(V)<partner);EU=np.exp(1j*ps[sel]@D.T);EV=np.exp(1j*ps[partner[sel]]@D.T)
charges=[(1.,6),(2/3,18),(1/3,18)];k=1/256

def eigspace(a,h,q):
 amp=q*(a*b0+h*c0);ep=np.exp(1j*q*A);cs=np.cos(amp);sn=np.sin(amp)
 def diag(E):return (3*r+1-M)*g5+np.einsum('pj,j,jab->pab',E,ep*cs,GF)+np.einsum('pj,j,jab->pab',E.conj(),ep.conj()*cs,GB)
 off=np.einsum('pj,j,jab->pab',EU,1j*ep*sn,GF)+np.einsum('pj,j,jab->pab',EV.conj(),-1j*ep.conj()*sn,GB);Z=np.zeros((len(sel),8,8),complex);Z[:,:4,:4]=diag(EU);Z[:,4:,4:]=diag(EV);Z[:,4:,:4]=off;Z[:,:4,4:]=off.conj().transpose(0,2,1);return np.linalg.eigvalsh(Z).ravel()**2
for a,h in [(0,0),(.217,.37),(-.84,-.21)]:
 for q,_ in charges:
  H=np.kron(np.eye(V),(3*r+1-M)*g5).astype(complex)
  for v,z in enumerate(sites):
   for t,delta in enumerate(D):
    w=np.ravel_multi_index((z+delta)%shape,shape);sgn=-1 if z[0]+delta[0]>=shape[0] else 1;L=sgn*GF[t]*np.exp(1j*q*(A[t]+sign[v]*(a*b0[t]+h*c0[t])));H[4*v:4*v+4,4*w:4*w+4]+=L;H[4*w:4*w+4,4*v:4*v+4]+=L.conj().T
  err=np.max(abs(np.sort(np.linalg.eigvalsh(H)**2)-np.sort(eigspace(a,h,q))));assert err<1e-10,err
print('9 Fourier/direct checks passed',flush=True)
# Evaluate log determinant via all 888 modes.
def mass_grid(N):
 out=[]
 for q,_ in charges:
  mm=[]
  for th in np.arange(N)*6*np.pi/N:
   ee=[]
   for H in [HR,HL]:
    Z=H.copy();Z[x,y]*=np.exp(1j*q*th);Z[y,x]=Z[x,y].conjugate();ee.extend(eigh(Z,eigvals_only=True,check_finite=False)**2*k*k)
   mm.append(ee)
  out.append(np.array(mm))
 return out

def action(a,h,mm):
 ans=np.zeros(len(mm[0]))
 for (q,m),mass in zip(charges,mm):
  es=eigspace(a,h,q)
  for l,z in enumerate(mass):ans[l]-=.5*m*np.log(es[:,None]+z[None,:]).sum()
 return ans
mm0=mass_grid(1);base=action(0,0,mm0)[0];eps=.001;v=lambda a,h:action(a,h,mm0)[0]
Haa=(v(eps,0)+v(-eps,0)-2*base)/eps**2;Hhh=(v(0,eps)+v(0,-eps)-2*base)/eps**2;Hah=(v(eps,eps)-v(eps,-eps)-v(-eps,eps)+v(-eps,-eps))/(4*eps**2)
assert Haa>0 and Hhh-Hah**2/Haa>0;print('slice Hessian',Haa,Hhh,Hah,'Schur',Hhh-Hah**2/Haa,'action/site',base/V,flush=True)
period=6*np.pi;ng=192;grid=np.arange(ng)*period/ng;vg=np.array([v(a,0) for a in grid]);mins=[t for t in range(ng) if vg[t]<=vg[(t-1)%ng] and vg[t]<=vg[(t+1)%ng]];wells=[]
for t in mins:
 fit=minimize_scalar(lambda a:v(a%period,0),bounds=(grid[t]-period/ng,grid[t]+period/ng),method='bounded',options={'xatol':1e-10});wells.append((fit.x%period,fit.fun))
best=min(z for a,z in wells);wells=sorted((a,z) for a,z in wells if z-best<70);print('coarse minima',len(mins),'selected',wells,'improvement',best-base,flush=True)
width=period/ng*1.25;assert all(min(abs(a-b),period-abs(a-b))>2*width for l,(a,_) in enumerate(wells) for b,_ in wells[l+1:])
def integrate(mm,Nq,step):
 a0,aw=leggauss(Nq);aa=np.concatenate([(a+width*a0)%period for a,_ in wells]);ww=np.tile(aw*width/period,len(wells));z=np.array([action(a,0,mm)-best for a in aa]);zp=np.array([action(a,step,mm)-best for a in aa]);zm=np.array([action(a,-step,mm)-best for a in aa]);lw=np.log(ww)[:,None]-np.log(z.shape[1])-z;L=logsumexp(lw);P0=np.exp(lw-L);cur=(zp-zm)/(2*step);contact=(zp+zm-2*z)/step**2;mean=(P0*cur).sum();cov=(P0*(cur-mean)**2).sum();sea=(P0*contact).sum();Fpp=sea-cov;marginal=P0.sum(axis=0);means=(P0*cur).sum(axis=0)/marginal;between=(marginal*(means-mean)**2).sum();fd=(-logsumexp(lw-(zp-z))-logsumexp(lw-(zm-z))+2*L)/step**2
 partner=lookup[tuple(np.r_[1,-1-D[bi,1:]])];assert np.all((6*(D[bi]+D[partner]))%shape==0);W=(P0*np.exp(1j*6*aa)[:,None]).sum()*np.exp(1j*6*(A[bi]+A[partner]));dip=(P0*np.exp(1j*12*aa)[:,None]).sum();assert abs(Fpp-fd)<.02*max(1,abs(Fpp)),(Fpp,fd)
 print('quad',Nq,z.shape[1],'step',step,'mean',mean,'contact',sea,'cov',cov,'between',between,'within',cov-between,'curvature',Fpp,'FD',fd,'logZ+best',L,'W',W,'dip',dip,flush=True);return np.array([Fpp,cov,between,abs(W),abs(dip),L])
res0=integrate(mm0,48,eps);mm=mass_grid(6);print('history span',np.ptp(action(0,0,mm)),flush=True);res1=integrate(mm,48,eps);mm=mass_grid(12);res2=integrate(mm,64,eps/2);print('refine',abs(res2-res1),'history effect',res2-res0,flush=True);assert abs(res2[0]-res1[0])<max(.5,.005*abs(res2[0]));assert max(abs(res2[3:5]-res1[3:5]))<.002;print('PASS',flush=True)

# REPORT — conditional compact collective history/gauge marginal
# Manager review requested; no gate closure. No measured targets, Delta, fitted
# factors, H64 divisor or RH work.
# Read leading Claude STATE blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and
# RESEARCH_STATE blob 3e308e61b16e9b270f3ad036d564d14143ebaafd, inspected principal
# reports in all seven named Dec8 packages and private redteam 234428Z; read public
# spectral 073058Z (0f70d1c778699d18f339540be319a3de73de87f5), gauge 082409Z
# (b167af9fe0e236a4e322270e9b0f36cf10e76ca0), real-space gauge
# b371c0962a02a36385f89219d1aa0149948e592f, source 081401Z and manager 081615Z.
# Prior checkpoint title search returned other documents. Not exhaustive audit.
# Original source portions execute unchanged; full archive CI not executed.
# R,M from archived v61, not newly derived; k=1/256 is sibling's blind sensitivity
# probe, not selected scale. Stable nonflat 48-site gauge-worker saddle inherited.
#
# Let a be compact gauge phase on native temporal type (1,0,-1,0), staggered at
# lattice K=(pi,pi,pi,0); h is fixed exterior probe along conserved two-step
# charge-one path average j/sqrt(V). Theta rotates strongest native nonbridge
# Q125 history edge 0->2 uniformly on all spacetime sites. Both have period 6pi
# from min registry charge 1/3. No bare action. History twist is a NEW conditional
# dynamical variable, not derived NOV7 dynamics. All 888 modes and charge counts
# unchanged. Negative sectors defined by simultaneous conjugation. Graded Q161
# determinant still separates because history operator is spatially uniform.
# Momentum p pairs with p+K; independent real-space assembly agrees (9 checks).
# S(a,h,theta)=-1/2 sum_q m_q sum_{spin,p,l} log(E_qp(a,h)+k^2 e_l(q theta)^2).
# Normalized conditional compact measure exp(-S) da dtheta/(6pi)^2 / Z(h).
# The determinant weight extends continuously through zeros and is nonzero near
# tested saddle, so finite Z>0. F=-log Z; F''=E S_hh-Var(S_h).
# Total covariance=E_theta Var_a(S_h|theta)+Var_theta E_a(S_h|theta).
# This separates compact gauge relaxation and between-history current covariance.
# Two-dimensional local Hessian positive; full saddle inherited, not recertified.
# 192-point coarse scan found 4 minima; selected one within 70 log units of best;
# +/-1.25 grid spacing windows, numerical quadrature, no certified tails.
# Matched physical static K in oblique frame, fixed-exterior curvature not inverse
# physical charge-one correlator or continuum alpha.
# Charge-one direct closed Wilson loop: six pairs of complementary temporal hops
# sum (12,-6,-6,-6), return modulo (6,2,2,2). Stagger parity preserved along pairs.
# W=exp(i6(A_b+A_partner+a)); opposite parity winding ratio exp(i12a) or conjugate.
# No charge rescaling. Restricted compact Wilson observable, not photon pole.
# Gauge relaxation alone reduces selected directional stiffness about 26%;
# Gaussian Schur 12.06071643, compact 12.06091286. Joint history phase effect
# smaller than numerical refinement; between-history variance at roundoff,
# not physically resolved. Wilson magnitude 0.9985069276 agrees with Gaussian
# exp(-18/Haa); dipole magnitude 0.9940410733. No physical alpha or gate closure.
# Next: correlated multi-link integer history-cycle basis and genuine NOV7 source
# amplitude dynamics, derive normalized measure and scale, couple conserved probe
# to full gauge quotient and compute volume/cutoff convergence. No independent
# manager validation. Two initial tool submissions rejected unsupported streaming;
# final run passed. Reproduce with NumPy/SciPy/SymPy:
# OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u certificate.py /path/to/repo
# ROOT may instead be extracted final_selection/charged_native from Dec8 package.
#
# Actual output (last digits platform-dependent):
# Q125_NATIVE_WEDGE_CHARGED_COUPLING.py 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943
# MOVING_ARF_DERIVATION.py cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831
# Q124_NATIVE_CHARGED_BARRIER.py 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
# Newton_Cathedral_Full_v61.py e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75
# history edge 0 2 J 9.366563145999496
# type 5 D [ 1  0 -1  0] j [0.    0.    0.    0.    0.    0.125 0.125 0.125 0.125 0.    0.   ]
# 9 Fourier/direct checks passed
# slice Hessian 12047.674506902695 16.28696918487549 225.64688697457314 Schur 12.060716427785874 action/site -100108.7610151639
# coarse minima 4 selected [(np.float64(4.3787636666924285e-09), np.float64(-4805220.528727868))] improvement -9.313225746154785e-10
# quad 48 1 step 0.001 mean 9.267135492319056e-08 contact 16.286850281713846 cov 4.225937425444856 between 1.5764607723654198e-45 within 4.225937425444856 curvature 12.06091285626899 FD 12.060912855105244 logZ+best -6.715843610908367 W (-1.1060524577803467e-11+0.9985069275644693j) dip (0.9940410732791874+2.2020801848654514e-11j)
# history span 1.4901161193847656e-08
# quad 48 6 step 0.001 mean -3.2509601566310664e-08 contact 16.286479985442625 cov 4.22593749610442 between 1.133625050394212e-14 within 4.225937496104408 curvature 12.060542489338205 FD 12.060542488256942 logZ+best -6.7158436085680915 W (-5.13615941269261e-12+0.9985069275641614j) dip (0.9940410732779585+1.022964352115352e-11j)
# quad 64 12 step 0.0005 mean 5.453879570183062e-09 contact 16.28713573843696 cov 4.225937851858259 between 6.937718389574265e-14 within 4.225937851858189 curvature 12.0611978865787 FD 12.061197892876407 logZ+best -6.715843608282528 W (9.493233994200183e-13+0.9985069275684091j) dip (0.9940410732954292-1.894713552719196e-12j)
# refine [6.55397240e-04 3.55753839e-07 5.80409334e-14 4.24771329e-12 1.74706916e-11 2.85563573e-10]
# history effect [2.85030310e-04 4.26413402e-07 6.93771839e-14 3.93973743e-12 1.62417857e-11 2.62583910e-09]
# PASS
