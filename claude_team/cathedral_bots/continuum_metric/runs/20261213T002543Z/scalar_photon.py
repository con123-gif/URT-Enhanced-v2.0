"""One-loop charge-1/2 scalar photon tangent for literal screw DEC model.
Run: OPENBLAS_NUM_THREADS=1 python scalar_photon.py NOV7.py
"""
import numpy as np
from pathlib import Path
exec(Path(__file__).with_name('prior_portal_cut.py').read_text().split('for s in range(2):\n print')[0])
mass=np.array([max(0.,float(w[i[0]])) for i in bands]+[0.,10.,16.,18.]);mass[mass<1e-9]=0
mult=np.array([len(i) for i in bands]+[2,12,30,20]); q2=np.array([1]*len(bands)+[4]*4); wt=mult*q2
assert mult.sum()==254 and wt[mass==0].sum()==55
print('mass and charge squared weighted count',list(zip(mass,wt)),flush=True)
def parts(k):
 t,x,y,z=np.moveaxis(k,-1,0);cx=np.cos(x/2);cy=np.cos(y/2);cz=np.cos(z/2);sx=np.sin(x/2);sy=np.sin(y/2)
 B=2*cx*cy*cz;ct=np.cos(t);st=np.sin(t);Q=2+1.5*(3-np.cos(x)-np.cos(y)-np.cos(z))-B*ct
 qt=B*st;qx=1.5*np.sin(x)+sx*cy*cz*ct;qy=1.5*np.sin(y)+cx*sy*cz*ct
 qty=-cx*sy*cz*st;qxy=-.5*sx*sy*cz*ct
 return Q,qt,qx,qy,qty,qxy
def terms(k):
 Q,t,x,y,ty,xy=parts(k);return Q,np.stack([.5*t*t*y*y,.5*x*x*y*y]),np.stack([-.5*t*y*ty,-.5*x*y*xy])
def tangent(n,reg=0):
 v=(np.arange(n)+.5)*np.pi/n; E=np.zeros((len(mass),2)); diff=np.zeros(len(mass))
 for a in range(n):
  t,x,y,z=np.broadcast_arrays(v[a],v[:,None,None],v[None,:,None],v[None,None,:]); k=np.stack([t,x,y,z],axis=-1)
  Q,B,C=terms(k);Qs,Bs,Cs=terms(k[..., [1,0,2,3]])
  for j,m in enumerate(mass):
   h=m if m else reg;G=1/(Q+h);Gs=1/(Qs+h);P=G**4*B+G**3*C;Ps=Gs**4*Bs+Gs**3*Cs
   E[j]+=P.reshape(2,-1).sum(axis=1)
   diff[j]+=np.sum(((P[1]-P[0])+(Ps[1]-Ps[0]))/2)
 return E/n**4,diff/n**4
if __name__=='__main__':
 for n in (6,10,16,24,32,48):
  E,d=tangent(n);assert np.max(abs(d-(E[:,1]-E[:,0])))<2e-12
  null=mass==0; print('tangent halfgrid',n,'gap E,B',wt[~null]@E[~null],'gap difference',wt[~null]@d[~null],'null per weighted scalar E,B',E[0],'null difference',d[0],'total difference',wt@d,flush=True)
 for reg in (.01,.001):
  E,d=tangent(32,reg);print('IR regulator mass squared',reg,'null E,B',E[0],'null difference',d[0],'total difference',wt@d,flush=True)
