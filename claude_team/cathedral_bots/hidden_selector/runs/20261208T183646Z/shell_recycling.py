"""NOV7 conditional coherent daughter recycling certificate; see REPORT.md."""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
raw=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(raw)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
prefix='\n'.join(line for line in raw.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not line.startswith(('Delta=','eta=')))
s={};exec(prefix,s);assert 'Delta' not in s
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
K=(s['D']@s['D']+s['Cbridge'])[np.ix_(idx,idx)];R=s['C']@s['Plinear'];w,U=eigh(K)
groups=[]
for i,v in enumerate(w):
    if not groups or abs(v-w[groups[-1][0]])>1e-8: groups.append([i])
    else:groups[-1].append(i)
B=[R@U[:,g] for g in groups];active=[i for i,b in enumerate(B) if np.linalg.norm(b)>1e-9];B=[B[i] for i in active];l=np.array([w[groups[i][0]] for i in active]);d=np.array([b.shape[1] for b in B]);N=s['N'];r=s['r'];theta=s['theta'];n=np.arange(N);sh=lambda q:r*r*(2-2*np.cos(q*theta-2*np.pi*n/N))
x=np.sqrt(l[:,None]+sh(1));ys=np.sqrt(np.array([18,16])[:,None]+sh(2));V=[]
for P in [s['P3'],s['P5']]:
    ev,v=eigh(P);V.append(v[:,ev>.5])
T={(i,j):np.stack([np.einsum('fa,fi,fj->aij',v,B[i],B[j]) for v in V]).reshape(8,-1) for i in range(len(B)) for j in range(len(B))}
print('active native squared masses and multiplicities',list(zip(l.tolist(),d.tolist())))
# Ordered-pair decay convention matches previous width calculation.
# Factor includes identical-particle counting globally, not per channel.
def shell(k,E):
    F=[]; labels=[];start=0
    for i in range(len(B)):
        for j in range(len(B)):
            for m in n:
                h=(k-m)%N;a,b=x[i,m],x[j,h]
                if E<=a+b or (i,m)>(j,h):continue
                rad=(E*E-(a+b)**2)*(E*E-(a-b)**2)
                A=T[i,j]*np.sqrt(np.sqrt(rad)/(8*np.pi*N*E**3))
                if (i,m)!=(j,h):A*=np.sqrt(2)
                else:
                    t=A.reshape(8,d[i],d[i]);ii,jj=np.triu_indices(d[i]);A=t[:,ii,jj]*np.where(ii==jj,1.,np.sqrt(2))
                if np.linalg.norm(A)<1e-14:continue
                F.append(A);labels.append((i,j,m,h,slice(start,start+A.shape[1])));start+=A.shape[1]
    return np.concatenate(F,axis=1),labels
# Shell Gram is inclusive decay strength matrix at its own shell; cross-sector
# at the other parent's energy is an off-shell matrix, not a decay rate.
records=[]
for k in n:
    F,labels=shell(k,ys[0,k]);A,B5=F[:4],F[4:]
    G=A@A.T;H=B5@B5.T;X=B5@A.T
    assert min(eigh(G,eigvals_only=True))>0 and min(eigh(H,eigvals_only=True))>0
    wa,ua=eigh(G);wb,ub=eigh(H);ga=(ua/np.sqrt(wa))@ua.T;gb=(ub/np.sqrt(wb))@ub.T
    E3=A.T@ga;E5=B5.T@gb
    assert np.max(abs(E3.T@E3-np.eye(4)))<1e-12
    assert np.max(abs(E5.T@E5-np.eye(4)))<1e-12
    co=np.linalg.svd(E5.T@E3,compute_uv=False)**2
    # Compare coherent full pair state, loss of channel relative phases, and
    # basis dependent complete component dephasing. Each trace normalized.
    c=np.linalg.norm(E5.T@E3)**2/4
    dc=sum(np.linalg.norm(E5[sl].T@E3[sl])**2 for *_,sl in labels)/4
    dp=np.dot(np.sum(E5**2,axis=1),np.sum(E3**2,axis=1))/4
    # Orthogonal projection gives the closest P5-dark pair state to native
    # P3 bright state. Singular values quantify retained production.
    Q=E3-E5@(E5.T@E3);q=Q.T@Q
    assert np.max(abs(np.sort(eigh(q,eigvals_only=True))-np.sort(1-co)))<1e-12
    # Probability distribution across decay channels and selected beam pair.
    probs=np.array([np.linalg.norm(A[:,sl])**2/np.linalg.norm(A)**2 for *_,sl in labels]);assert abs(probs.sum()-1)<1e-12
    records.append([k,ys[0,k],ys[1,k],np.trace(G)/4,np.trace(H)/4,c,dc,dp,co.max(),probs.max(),len(labels)])
    # Direct unweighted projector formula is an independent contraction.
    assert abs(np.trace(np.linalg.solve(G,X.T@np.linalg.solve(H,X)))/4-c)<1e-12
print('columns k M3 M5 width3 offshell5 coherent_overlap channel_dephase component_dephase worst_overlap largest_branch branches')
for row in records:
    if '--verbose' in sys.argv:print(*row)
rr=np.array(records); print('min,max over 24 windings',[(float(a),float(b)) for a,b in zip(rr[:,1:].min(0),rr[:,1:].max(0))])
# Examine lowest P3 mode and native mixed beam from previous run.
k=int(np.argmin(ys[0]));F,labels=shell(k,ys[0,k]);A=F[:4];B5=F[4:];G=A@A.T;H=B5@B5.T
selected=[sl for i,j,m,h,sl in labels if (i,j,m,h) in [(0,1,9,9),(1,0,9,9)]]
print('beam branching probability',sum(np.linalg.norm(A[:,sl])**2 for sl in selected)/np.linalg.norm(A)**2)
# Second constructive route: energy-conserving finite quantum recycling.
# Compress exact shell to the span of the two native emission maps. Free
# daughter energy is M3 for all channels by on-shell construction. sqrt of
# width is used as a declared unit-bandwidth matrix element (not a physical
# normalization). Vary bandwidth/gain, and include return correlations.
# No pair annihilation: total charge +2 single-parent/two-daughter subspace.
Fsmall=np.linalg.svd(F,full_matrices=False);Q=Fsmall[2][:np.count_nonzero(Fsmall[1]>1e-12)].T;C=F@Q
assert np.max(abs(C@C.T-F@F.T))<1e-12
G3=G;z,u=eigh(G3);E3=Q.T@A.T@(u/np.sqrt(z))@u.T
z,u=eigh(H);E5=Q.T@B5.T@(u/np.sqrt(z))@u.T
D=Q.shape[1];dim=8+D
P3=np.diag([1.]*4+[0.]*(dim-4));P5=np.diag([0.]*4+[1.]*4+[0.]*D)
def diagonal_ensemble(H0,rho):
    ev,W=eigh(H0);out=np.zeros_like(H0);start=0
    while start<len(ev):
        end=start+1
        while end<len(ev) and abs(ev[end]-ev[start])<1e-10:end+=1
        P=W[:,start:end]@W[:,start:end].T;out+=P@rho@P;start=end
    assert abs(np.trace(out)-1)<1e-10 and np.linalg.norm(H0@out-out@H0)<1e-9
    assert abs(np.trace(H0@(rho-out)))<1e-9 and eigh(out,eigvals_only=True).min()>-1e-10
    return out
rhos={}
for name,b in [('P3_parent',np.eye(dim)[:,:4]),('P5_parent',np.eye(dim)[:,4:8]),('P3_daughters',np.vstack([np.zeros((8,4)),E3])),('P5_daughters',np.vstack([np.zeros((8,4)),E5])),('mixed_daughters',np.eye(dim)[:,8:])]:rhos[name]=b@b.T/b.shape[1]
# Radial propagation hypothesis: phase exp(i p L) on each unordered
# channel. Free time at common energy alone gives no relative phase.
z,u=eigh(G);e3=A.T@(u/np.sqrt(z))@u.T
z,u=eigh(H);e5=B5.T@(u/np.sqrt(z))@u.T
ps=np.array([np.sqrt((ys[0,k]**2-(x[i,m]+x[j,h])**2)*(ys[0,k]**2-(x[i,m]-x[j,h])**2))/(2*ys[0,k]) for i,j,m,h,sl in labels]);cross=np.array([e5[sl].T@e3[sl] for *_,sl in labels]).reshape(len(labels),16);Cphase=cross@cross.T;diff=ps[:,None]-ps[None,:]
for L in [0.,1.,10.,100.,1000.]:
    # Uniform separation in [0,L]; characteristic function Re equals sinc.
    avg=np.sum(Cphase*np.sinc(diff*L/np.pi))/4
    # independent midpoint quadrature at selected modest lengths
    if L<=10:
        vals=[np.linalg.norm(np.exp(1j*ps*q)@cross)**2/4 for q in (np.arange(4000)+.5)*L/4000];assert abs(avg-np.mean(vals))<1e-10
    print('radial phase averaged overlap',L,avg)
print('energy shell compression rank',D,'k',k)
print('columns gain g5 input p3 p5 odds energy')
rows=[]
for gain in [.1,1.,10.]:
    for g5 in [.5,1.,2.]:
        c=C.copy();c[4:]*=g5;H0=np.diag([ys[0,k]]*4+[ys[1,k]]*4+[ys[0,k]]*D);H0[:8,8:]=gain*c;H0[8:,:8]=gain*c.T
        for name,rho in rhos.items():
            out=diagonal_ensemble(H0,rho);p3=np.trace(P3@out);p5=np.trace(P5@out)
            row=(gain,g5,name,p3,p5,p5/p3 if p3>1e-15 else float('inf'),np.trace(H0@rho));rows.append(row)
            if '--verbose' in sys.argv:print(*row)
for name in rhos:
    a=np.array([r[3:6] for r in rows if r[2]==name]);print('ensemble',name,'min',a.min(0).tolist(),'max',a.max(0).tolist())
for row in rows:
    if row[0]==1 and row[1]==1:print('unit controls',*row)
# Threshold census: test every interval midpoint below P3 shell for
# inclusive rank separation (not proof of a continuous ratio bound).
census=[]
for kk in n:
    th=sorted(set(round(float(x[i,m]+x[j,(kk-m)%N]),12) for i in range(len(B)) for j in range(len(B)) for m in n if np.linalg.norm(T[i,j])>1e-10))
    for lo,hi in zip(th,th[1:]):
        if lo>=ys[0,kk]:break
        ee=(lo+min(hi,ys[0,kk]))/2;ff,_=shell(kk,ee);aa,bb=ff[:4],ff[4:];gg=aa@aa.T;hh=bb@bb.T
        ranks=(np.count_nonzero(eigh(gg,eigvals_only=True)>1e-12),np.count_nonzero(eigh(hh,eigvals_only=True)>1e-12));ratio=np.trace(hh)/np.trace(gg)
        census.append((kk,ee,*ranks,ratio))
        if '--verbose' in sys.argv:print('interval',*census[-1])
print('threshold count, P3-only rank4 intervals, sampled ratio range',len(census),sum(a[2]==4 and a[3]==0 for a in census),min(a[4] for a in census),max(a[4] for a in census))
# Posthoc reference only, no simulation input.
phi=(1+np.sqrt(5))/2;print('posthoc frozen odds',(3/20-80*np.pi/(1053*phi))**2)
print('PASS')
