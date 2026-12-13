import numpy as np
from detector import model,proj
E,U,S,H,G=model(0,0);u=U[:2];L=E[-1]-E[0];L0=L+1;edges=np.unique(np.r_[E,E+L]);mid=(edges[1:]+edges[:-1])/2;w=np.diff(edges)/L;psi=u[0];v=psi[:,None]*((E[:,None]<=mid)&(mid<E[:,None]+L));tau=.125
for mode in ['total_free','system_only']:
    phase=np.exp(-1j*(mid+L0)*tau)[None,:] if mode=='total_free' else np.exp(-1j*E*tau)[:,None]
    joint=np.array([[np.sum(abs(B)**2,axis=0)@w for B in proj(A*phase,u)] for A in proj(v,u)])
    print(mode,repr(joint.tolist()),'offdiagonal',np.sum(joint)-np.trace(joint))
    if mode=='total_free':assert abs(np.sum(joint)-np.trace(joint))<1e-14
