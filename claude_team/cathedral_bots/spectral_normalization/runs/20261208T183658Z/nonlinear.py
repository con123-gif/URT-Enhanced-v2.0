#!/usr/bin/env python3
"""Exact local source/compact toron integral at 6x2, ungraded control.
Reproduce with prior.py alongside. No fitted or measured input.
"""
from pathlib import Path
exec(compile(Path(__file__).with_name('prior.py').read_text().split('for kap in [0.,1/200]:')[0],'prior.py','exec'))
from numpy.polynomial.legendre import leggauss
from scipy.special import logsumexp
# Exact full determinant for a compact temporal toron and one native conserved
# integer direction f=a*u. Restricted a chart fixed before integration.
Dtor=3*D[:,0]/shape[0]; zero=np.zeros(11); E0=None
for kap in [0.,.005]:
 _,jj=np.unique(np.round(mu*kap*kap,12),return_inverse=True); w=np.bincount(jj); m=np.bincount(jj,weights=mu*kap*kap)/w
 def act(t,a):
  out=0.; f=a*u
  for q,c in pairs:
   x=np.exp(1j*(base[ix]+q*(Astar+t*Dtor))); y=np.exp(1j*(base[iy]+q*(Astar+t*Dtor)))
   co=np.cos(q*f); si=1j*np.sin(q*f)
   def fw(z,v):return np.einsum('pj,j,jab->pab',z,v,P)
   def diag(z):
    t=fw(z,co);return (3*r+1-M)*g5+t+t.conj().transpose(0,2,1)
   h1=diag(x);h2=diag(y); off=fw(y,si)+fw(x,si).conj().transpose(0,2,1)
   H=np.concatenate([np.concatenate([h1,off],2),np.concatenate([off.conj().transpose(0,2,1),h2],2)],1)
   ev=np.linalg.eigvalsh(H)**2;out-=.5*c*np.sum(np.log(ev[:,:,None]+m)*w)
  return out
 E0=act(0,0); e=.0002; Haa=(act(0,e)+act(0,-e)-2*E0)/e**2; sig=1/np.sqrt(Haa); rad=8*sig
 assert Haa>0
 print('nonlinear kap',kap,'Haa',Haa,'radius',rad,flush=True)
 # Integration over complete temporal toron and local source chart. Translation symmetry a->-a.
 for ntor,na in [(24,12),(48,24)]:
  theta=np.linspace(-np.pi,np.pi,ntor,endpoint=False); nodes,weights=leggauss(na); av=rad*nodes
  eng=np.array([[act(t,a)-E0 for a in av] for t in theta]); assert np.max(abs(eng-eng[:,::-1]))<1e-6
  lw=-eng+np.log(weights)[None,:]; norm=logsumexp(lw); prob=np.exp(lw-norm); mean=np.sum(prob*av); var=np.sum(prob*av**2)-mean**2
  # all 4 contributing native charge-one rectangle angles =4a, exactly.
  loss=np.sum(prob*2*np.sin(2*av)**2); W=np.sum(prob*np.exp(3j*theta[:,None]));
  # Compare joint mixture vs fixed toron using identical a chart and quadrature.
  l0=-eng[ntor//2]+np.log(weights); p0=np.exp(l0-logsumexp(l0)); vf=p0@(av**2);lf=p0@(2*np.sin(2*av)**2)
  # Exact winding torque identity, integrated with a fixed boundary in a.
  et=.001; ep=np.array([[act(t+et,a)-E0 for a in av] for t in theta[::max(1,ntor//24)]]); em=np.array([[act(t-et,a)-E0 for a in av] for t in theta[::max(1,ntor//24)]]); ec=eng[::max(1,ntor//24)]; l=-ec+np.log(weights); pr=np.exp(l-logsumexp(l)); J=(ep-em)/(2*et); dia=(ep+em-2*ec)/et**2; cov=np.sum(pr*J**2)-np.sum(pr*J)**2; d0=np.sum(pr*dia)
  print('quadrature',ntor,na,'var(a)',var,'fixed',vf,'screening ratio',var/vf,'Wilson loss',loss,'fixed',lf,'Gaussian',-np.expm1(-8/Haa),'source response',V*(row@u)**2*var,'relative winding W',W,'winding stiffness dia/cov/residual',d0,cov,d0-cov,flush=True)
  assert abs(mean)<1e-12 and abs(var/vf-1)<.05
 print('PASS case',kap,flush=True)
