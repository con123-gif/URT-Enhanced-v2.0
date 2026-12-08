#!/usr/bin/env python3
"""Ground-manifold orientation alignment: conditional NOV7 Schur source on Q101 words."""
import sys,hashlib
from pathlib import Path
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from scipy.linalg import eigh
ar=Path(sys.argv[1])/'research_archive'
p=ar/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py'; q=ar/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py'
def prefix(path,marker):
    ns={'__file__':str(path),'__name__':'__main__'}; src=path.read_text(); assert marker in src; exec(compile(src.split(marker)[0],str(path),'exec'),ns);return ns
d=prefix(p,'# Original eight-dimensional source');b=prefix(q,'I2=np.eye(2,dtype=complex)')
C=np.array(d['C'],float);Pl=np.array(d['Pl'],float);P3=np.array(d['P3'],float);P5=np.array(d['P5'],float);P=np.array(d['P3v'],float);Pp=(np.eye(12)-np.array(d['Kv'],float))/2-P;L=eigh(P)[1][:,-3:];R=eigh(Pp)[1][:,-3:]
g=np.where(b['H']<b['H'].min()+1e-10)[0];assert len(g)==60
f=(b['words'][g]@Pl.T@C.T)**2; h3=f@P3;h5=f@P5; Y=np.einsum('vi,xv,vj->xij',L,f@C,R)
# Exact arithmetic for source-class equivalence, not a floating cluster.
K=sp.QQ.algebraic_field(sp.sqrt(5)); dm=lambda a:DomainMatrix.from_Matrix(sp.Matrix(a)).convert_to(K)
Cq,Plq,P3q,P5q,Lq,Rq=map(dm,[d['C'],d['Pl'],d['P3'],d['P5'],d['P3v'],(sp.eye(12)-d['Kv'])/2-d['P3v']]);H3=[];H5=[];Yq=[]
for i in g:
    w=dm(b['words'][i].reshape(12,1).tolist()); t=(Cq*Plq*w).to_list(); fq=DomainMatrix([[v[0]*v[0]] for v in t],(20,1),K)
    H3.append(P3q*fq);H5.append(P5q*fq); a=(Cq.transpose()*fq).to_list(); diag=DomainMatrix([[a[j][0] if j==k else K.zero for k in range(12)] for j in range(12)],(12,12),K);Yq.append(Lq*diag*Rq)
key=lambda a:tuple(tuple(row) for row in a.to_list()); Gq=[y*y.transpose() for y in Yq];Kq=[y.transpose()*y for y in Yq]
classes=[]
for i in range(60):
    for group in classes:
        j=group[0]
        if key(H3[i]) in (key(H3[j]),key(-H3[j])):group.append(i);break
    else:classes.append([i])
assert len(classes)==15 and all(len(c)==4 for c in classes)
for c in classes:
    for i in c:
        assert key(Gq[i])==key(Gq[c[0]]) and key(Kq[i])==key(Kq[c[0]])
assert len(set(map(key,Gq)))==15 and len(set(map(key,Kq)))==15
norm=lambda a:(a.transpose()*a).to_list()[0][0]
assert all(norm(x)==K.convert(sp.Rational(32,5)) for x in H3)
assert all(norm(x)==K.convert(sp.Rational(32,15)) for x in H5)
ips=set()
for i,c in enumerate(classes):
    for other in classes[:i]:ips.add((H3[c[0]].transpose()*H3[other[0]]).to_list()[0][0])
# Use exact sign by algebraic comparison with SymPy, and check finite exact list.
absips=sorted({sp.Abs(K.to_sympy(x)).simplify() for x in ips},key=float);gap=sp.Rational(64,5)-2*absips[-1];assert gap>0
print('source_sha256',*[hashlib.sha256(x.read_bytes()).hexdigest() for x in (p,q)])
print('exact_projective_classes',len(classes),'class_sizes',[len(c) for c in classes],'abs_interclass_inner_products',list(map(str,absips)),'minimum_projective_edge_distance_squared',gap)
# 24-clock NOV7 native H64 Schur kernel, unit P3 gain; g5=0 is a diagnostic,
# g5=1 is a control, not an assertion of physical value. General proof g5 real.
N=24;r=np.pi/np.e;L0=2*np.eye(N)-np.roll(np.eye(N),1,axis=0)-np.roll(np.eye(N),-1,axis=0)
def clock(theta):
    A=2*np.eye(N,dtype=complex)
    for j in range(N):
        k=(j+1)%N;u=np.exp(2j*theta[j]);A[k,j]-=u;A[j,k]-=u.conjugate()
    return A
coef=r*r/(2*18*(18+4*r*r));edge_bound=coef*float(gap)
def energy(ids,theta,g5=0.):
    H=h3[ids]; J=h5[ids]; A=clock(theta); B=np.linalg.solve(18*np.eye(N)+r*r*A,H); D=np.linalg.solve(16*np.eye(N)+r*r*A,J)
    excess=.5*(np.vdot(H,H).real/18-np.vdot(H,B).real+g5*g5*(np.vdot(J,J).real/16-np.vdot(J,D).real))
    count=sum(not any(i in c and j in c for c in classes) for i,j in zip(ids,np.roll(ids,-1)))
    assert excess+1e-11>=edge_bound*count
    return excess,count
rng=np.random.default_rng(20261208);zero=np.zeros(N);reps=[c[0] for c in classes]
uniform=[]; walls=[];random=[]
for i in reps:
    for gain in (0.,1.):uniform.append(abs(energy(np.full(N,i),zero,gain)[0]))
    for j in reps:
        if i!=j:walls.append(energy(np.r_[np.full(N//2,i),np.full(N//2,j)],zero)[0])
for _ in range(256):
    ids=rng.integers(0,60,N); theta=rng.uniform(-np.pi,np.pi,N);random.append(energy(ids,theta,1.)[0])
assert max(uniform)<1e-11 and min(walls)>0
print('clock_uniform_max',max(uniform),'domain_wall_cases',len(walls),'two_wall_excess_range',[min(walls),max(walls)],'per_edge_bound',edge_bound,'random_cases',len(random),'random_excess_range',[min(random),max(random)])
# Boundary-conditioned orientations are ground states; local residues are
# rank one in all three simple eigenvalues. Charge weighting uses Q124 registry.
maxerr=0.;vals=None;sample=None
for c in classes:
    i=c[0]; a=Y[i]@Y[i].T; lam,U=np.linalg.eigh(a);Pj=np.einsum('ij,kj->jik',U,U);assert min(np.diff(lam))>0
    maxerr=max(maxerr,np.max(abs(Pj@Pj-Pj)),np.max(abs(Pj.sum(0)-np.eye(3))))
    if vals is None: vals=lam;sample=Pj
    else:assert np.max(abs(lam-vals))<1e-12
print('source_squared_singulars',vals.tolist(),'source_mass_ratios_only',np.sqrt(vals[:-1]/vals[1:]).tolist(),'projector_residual',maxerr)
print('sample_rank_one_projectors',sample.tolist())
# Q124 charges in native ordering (3 quark doublets, 1 lepton doublet).
# Local charge-conserving Hopf vertex into right registry; no physical pole map.
ward=0.;weights=[]
for i in range(60):
    x=int(g[i]);at=b['at'][x];S=b['S'][at];_,U=np.linalg.eigh(S);up=U[:,1];dn=U[:,0]
    V=np.zeros((8,8),complex)
    for c in range(3):V[2*c:2*c+2,c]=up;V[2*c:2*c+2,c+3]=dn
    V[6:8,6]=dn;V[6:8,7]=up
    Ql=b['Q16'][at][:8,:8];Qr=b['Q16'][at][8:,8:];ward=max(ward,np.max(abs(Ql@V-V@Qr)))
    weights.append([float(np.trace(Qr[a:b,a:b]@Qr[a:b,a:b]).real) for a,b in [(0,3),(3,6),(6,7),(7,8)]])
assert ward<1e-12 and np.max(abs(np.array(weights)-[4/3,1/3,1,0]))<1e-12
print('local_charge_weight_up_down_e_nu',weights[0],'ward',ward);print('PASS')
