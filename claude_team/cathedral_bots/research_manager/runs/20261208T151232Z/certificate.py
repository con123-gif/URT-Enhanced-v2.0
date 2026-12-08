"""Conditional NOV7 coherent beam Galerkin Hamiltonian; run python certificate.py nov7.py.
No target values used. Original blob verified. External canonical time, fixed native clock,
unit stripped gains, two vertex branches and six parent momenta/sector channels are a test truncation.
"""
import numpy as np, sys, subprocess
from pathlib import Path
from scipy.integrate import solve_ivp
raw=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(raw)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={}; exec('\n'.join(x for x in raw.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not x.startswith(('Delta=','eta='))),s); assert 'Delta' not in s
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]; K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)]; R=s['C']@s['Plinear']; lam,U=np.linalg.eigh(K); groups=np.split(np.arange(len(lam)),np.flatnonzero(np.diff(lam)>1e-8)+1); groups=[g for g in groups if np.linalg.norm(R@U[:,g])>1e-9]; B=[R@U[:,g] for g in groups]; l=np.array([lam[g[0]] for g in groups]); N=s['N']; r=s['r']; th=s['theta']; n=np.arange(N); sh=lambda q:2*r*r*(1-np.cos(q*th-2*np.pi*n/N)); x=np.sqrt(l[:,None]+sh(1)); ys=np.sqrt(np.array([18,16])[:,None]+sh(2)); P=[s['P3'],s['P5']]; Q=[np.linalg.eigh(a)[1][:,-4:] for a in P]; H=[b@b.T for b in B]; G=np.array([[np.trace(P[0]@(a*b))/4 for b in H] for a in H]); k=int(np.argmin(ys[0])); M=ys[0,k]; _,i,j,m=min((x[i,m]+x[j,(k-m)%N],i,j,m) for i in range(len(l)) for j in range(i+1,len(l)) for m in n if G[i,j]>1e-9 and x[i,m]+x[j,(k-m)%N]<M); h=(k-m)%N; a,b=x[i,m],x[j,h]; p=np.sqrt((M*M-(a+b)**2)*(M*M-(a-b)**2))/(2*M); A,Bb=B[i],B[j]; da,db=A.shape[1],Bb.shape[1]; d=da+db
# choose deterministic maximum mixed P3 tensor entry among native numerical eigenbasis polarizations, preparation only
T=np.einsum('fa,fi,fj->aij',Q[0],A,Bb); ii,jj=np.unravel_index(np.argmax(np.sum(T*T,axis=0)),(da,db));
print('native beams',k,i,j,m,h,'dims',da,db,'masses',M,a,b,'p',p,'mixed Gram',G[i,j],'selected polarization squared',np.sum(T[:,ii,jj]**2))
# h(z) = quadratic source in three distinct spatial Fourier components: +2p,0,-2p; all quartets retained.
# Mean-volume Fourier convention and native ring orthonormal convention 1/sqrt(N).
# h_c = z^T T_c z, T symmetric. Native quartic is sum |h_c|^2/4.
Cs=[]; sectors=[]; modes=[]; momenta=[]
for ss,QQ in enumerate(Q):
 for pair,kl,pm in [(0,2*m%N,2),(1,k,0),(2,2*h%N,-2)]:
  t=np.zeros((4,d,d));
  if pair==0:t[:,:da,:da]=np.einsum('fa,fi,fj->aij',QQ,A,A)
  if pair==1:
   t[:,:da,da:]=np.einsum('fa,fi,fj->aij',QQ,A,Bb);t[:,da:,:da]=t[:,:da,da:].transpose(0,2,1)
  if pair==2:t[:,da:,da:]=np.einsum('fa,fi,fj->aij',QQ,Bb,Bb)
  Cs.extend(t/np.sqrt(N));sectors.extend([ss]*4);modes.extend([kl]*4);momenta.extend([pm]*4)
C=np.asarray(Cs); sectors=np.asarray(sectors); modes=np.asarray(modes); momenta=np.asarray(momenta); ny=len(C); nz=d; size=nz+ny
assert np.max(abs(C-C.transpose(0,2,1)))<1e-14

def run(amp,shift=0,tol=2e-9,method='DOP853',couple=True):
 pp=p*(1+shift); E=np.r_[np.full(da,np.hypot(a,pp)),np.full(db,np.hypot(b,pp))]; O=np.hypot(ys[sectors,modes],momenta*pp); W=np.r_[E,O]; weights=np.r_[np.ones(nz),2*np.ones(ny)]; pm=np.r_[np.full(da,pp),np.full(db,-pp),momenta*pp]; CC=C if couple else 0*C
 def source(z):return np.einsum('cij,i,j->c',CC,z,z)
 def rhs(t,v):
  u,w=v[:size],v[size:];z,y=u[:nz],u[nz:]; hh=source(z); dz=2*np.einsum('cij,j,c->i',CC,z.conj(),y-hh/2);return np.r_[w,-W*W*u+np.r_[dz,hh]]
 def invariants(v):
  u,w=v[:size],v[size:];hh=source(u[:nz]);eng=.5*(np.vdot(w,w).real+np.vdot(W*u,W*u).real)-np.vdot(u[nz:],hh).real+.25*np.vdot(hh,hh).real;return np.array([eng,np.vdot(weights*u,w).imag,np.vdot(pm*u,w).imag])
 z=np.zeros(size,complex);z[ii]=amp/np.sqrt(E[ii]);z[da+jj]=amp/np.sqrt(E[da+jj]);v=np.r_[z,-1j*W*z]; inv=invariants(v); # equal initial charge action in both beams
 # independently derived resonant cubic coefficient scale sets observation window, not selected from output
 g=np.linalg.norm(C[4:8,ii,da+jj])*2/np.sqrt(E[ii]*E[da+jj]*O[4]); end=8/(amp*g); ts=np.linspace(0,end,1501); sol=solve_ivp(rhs,(0,end),v,t_eval=ts,rtol=tol,atol=tol*amp*.02,method=method);assert sol.success
 err=np.max(np.abs(np.array([invariants(vv) for vv in sol.y.T])-inv),axis=0)/inv[0];assert max(err)<2e-5,err
 hy=sol.y[nz:size]; hp=sol.y[size+nz:]; # positive free oscillator energy diagnostic, not conserved individual species
 es=.5*(abs(hp)**2+O[:,None]**2*abs(hy)**2); e3=es[sectors==0].sum(axis=0)/inv[0];e5=es[sectors==1].sum(axis=0)/inv[0];peak=int(np.argmax(e3)); out=(float(e3[peak]),float(e5.max()),float(e5[peak]),float(ts[peak]),float(end),*err.tolist());print('amp shift method coupling',amp,shift,method,couple,'P3max P5max P5atP3max tpeak end errE errQ errP',out,flush=True);return out
if __name__=='__main__':
 results=[run(a) for a in [.4,.2,.1]]; control=run(.2,.15); unc=run(.4,couple=False); check=run(.2,tol=5e-10); assert unc[0]==unc[1]==0; assert abs(check[0]-results[1][0])<1e-4;assert results[-1][0]>0.5; assert control[0]<results[1][0];print('all assertions passed; amplitudes and preparations are controls, no physical selector asserted')
