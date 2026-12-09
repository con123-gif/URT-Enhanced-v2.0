#!/usr/bin/env python3
"""Energy sorting of the outgoing bright pair band; all 24 total momenta."""
from lead import *

def scan(th,size=128):
    z=np.arange(1,size+1)*pi/(size+1); end=np.sqrt(2/(size+1))*np.sin(z)
    rows=[]
    for K in range(N):
        cs,_,_=pairs(th,K); row=[]
        for mu,(E,g) in zip((18,16),cs):
            base=mu+2*r*r*(1-np.cos(2*th-2*pi*K/N)); om=np.sqrt(base+2*r*r*(1-np.cos(z)))
            B=np.outer(g,end/np.sqrt(2*om)); H=np.block([[np.diag(E),B],[B.T,np.diag(om)]])
            ev=eigh(H,subset_by_index=[0,0],eigvals_only=True)[0]; row.append(float(ev))
        rows.append(row)
    a=np.array(rows); m=int(np.argmin(2-2*np.cos(th-2*pi*np.arange(N)/N)))
    dark=2*sqrt(la.min()+2*r*r*(1-np.cos(th-2*pi*m/N)))
    # Two lowest dipole modes have zero hidden portal, by Sym^2(3)=1+5.
    assert np.linalg.norm(Ph@(CU[:,:3,None]*CU[:,None,:3]).reshape(20,9))<1e-10
    print('theta',format(th,'.9f'),'pair clock',2*m%N,'bright minima K',np.argmin(a,axis=0).tolist(),'min energies',a.min(axis=0).tolist(),'dark exact pair',dark)
    print('P3 next gap',np.sort(a[:,0])[1]-np.min(a[:,0]),'dark below bright',np.min(a[:,0])-dark)
    assert dark<a.min()
    return a
if __name__=='__main__':
    a=scan(theta); b=scan(theta,256); print('golden refinement max',np.max(abs(a-b)))
    scan(0.);scan(2*pi/3)
    print('CLOCK SORT CHECKS PASSED')
