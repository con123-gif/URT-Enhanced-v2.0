#!/usr/bin/env python3
"""Replay certificate prefix, then use physically symmetric s-wave pair basis.
Reproduce: OPENBLAS_NUM_THREADS=1 python symmetric.py nov7.py
"""
from pathlib import Path
exec(Path(__file__).with_name('selector.py').read_text().split('rng=np.random.default_rng(851)')[0])
rng=np.random.default_rng(851)
for label,th in [('golden',theta),('flat',0.),('half_flux',np.pi/N)]:
    x,y=masses(th);k=int(np.argmin(y[0]));E=y[0,k];S,_=spectral(E,k,x)
    cols={}
    for i,j in np.ndindex(len(l),len(l)):
        for m in n:
            h=(k-m)%N;aa,bb=x[i,m],x[j,h]
            if E<=aa+bb:continue
            p=np.sqrt((E*E-(aa+bb)**2)*(E*E-(aa-bb)**2))/(2*E)
            T=np.sqrt(p/(4*np.pi*N*E*E))*np.einsum('fa,fi,fj->aij',V,B[i],B[j])
            for a,b in np.ndindex(B[i].shape[1],B[j].shape[1]):
                key=tuple(sorted(((i,int(m),a),(j,int(h),b))))
                cols.setdefault(key,[]).append(T[:,a,b])
    for v in cols.values():
        assert len(v) in (1,2)
        if len(v)==2:assert np.max(abs(v[0]-v[1]))<1e-13
    F=np.column_stack([v[0]*np.sqrt(len(v)) for v in cols.values()]);assert np.max(abs(F@F.T-S))<1e-12
    A,B5,C=S[:4,:4],S[4:,4:],S[:4,4:];P=A-C@np.linalg.pinv(B5)@C.T
    ev,vec=eigh(P);u=vec[:,-1];w0=np.r_[u,-np.linalg.pinv(B5)@C.T@u]
    f=F.T@w0/np.sqrt(w0@S@w0);out=F@f;assert abs(f@f-1)<1e-12 and np.linalg.norm(out[4:])<1e-12
    inc=(F*F)@(f*f)
    ratios=[]
    for j in range(64):
        q=F@(f*np.exp(2j*np.pi*rng.random(len(f))));ratios.append(np.linalg.norm(q[4:])**2/np.linalg.norm(q[:4])**2)
    print(label,'symmetric channels',len(cols),'P3 power',np.linalg.norm(out[:4])**2,'P5 power',np.linalg.norm(out[4:])**2,'incoherent odds',inc[4:].sum()/inc[:4].sum(),'random median',np.median(ratios))
    for eps in [0.,.001,.01,.1,1.]:
        power=(1-eps)*out*out+eps*inc;print('dephasing',eps,'source odds',power[4:].sum()/power[:4].sum())
print('PASS symmetric exchange channel audit')
