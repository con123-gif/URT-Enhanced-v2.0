"""Full transverse momentum sectors, static curvature and positive adiabatic transfer.
Usage: python full_volume.py v61.py nov7.py previous_certificate.py
"""
from pathlib import Path
# Reuse source verification and native geometry only, not preceding experiment.
exec(Path(__file__).with_name('certificate.py').read_text().split('e,A=eigh(onebody')[0])
g5=v.gamma_matrices()[1]
assert all(np.linalg.norm(g@g5+g5@g)<1e-12 for g in gams)

def setup(L,Y,Z,bc):
 k=2*np.pi/L;A,E,B,*_=slab(np.array([k,0,0]));a=float(np.trace((A+E)/2).real/2);j=float(-np.trace(B).real/2)
 p=2*np.pi*(np.arange(L)+.5)/L;U=np.exp(1j*np.arange(L)[:,None]*p)/np.sqrt(L);u=np.cos(k*np.arange(L));u/=np.linalg.norm(u)*np.sqrt(Y*Z)
 py=2*np.pi*(np.arange(Y)+bc[0])/Y;pz=2*np.pi*(np.arange(Z)+bc[1])/Z
 pairs=list(itertools.product(py,pz));I=np.eye(L);Kx=np.kron(np.diag(np.sin(p)),gams[0]);Wx=np.diag(1-np.cos(p));D=U.conj().T@(u[:,None]*U);D2=U.conj().T@(u[:,None]**2*U)
 def block(q,h,y,z):
  S=U.conj().T@(np.sin(y+q*u)[:,None]*U);C=U.conj().T@((1-np.cos(y+q*u))[:,None]*U)
  return Kx+np.kron(S,gams[1])+np.kron(I*sv*h*h,gams[2])+np.kron(r*(Wx+C+(1-np.cos(z))*I),gams[3])+np.kron(I*np.sin(z),g5)
 def curvature():
  para=dia=0.;minE=1e6
  for y,z in pairs:
   e,V=eigh(block(0,0,y,z));n=2*L;minE=min(minE,e[n]);H1=np.kron(D,np.cos(y)*gams[1]+r*np.sin(y)*gams[3]);H2=np.kron(D2,-np.sin(y)*gams[1]+r*np.cos(y)*gams[3]);off=V[:,n:].conj().T@H1@V[:,:n]
   para-=2*np.sum(abs(off)**2/(e[n:,None]-e[None,:n]));dia+=np.trace(V[:,:n].conj().T@H2@V[:,:n]).real
  return dia,para,minE
 def sea(q,h=0):return sum(np.sum(eigh(block(q,h,y,z),eigvals_only=True)[:2*L]) for y,z in pairs)
 return a,j,block,pairs,curvature,sea

# Distinguish short transverse torons from complete transverse momentum space.
for L,Y,Z,bc in [(4,1,1,(0,0)),(8,1,1,(0,0)),(8,2,1,(0,0)),(8,4,1,(0,0)),(8,4,4,(0,0)),(8,8,8,(0,0)),(8,8,8,(.5,.5)),(12,12,12,(.5,.5)),(16,16,16,(.5,.5))]:
 a,j,block,pairs,curvature,sea=setup(L,Y,Z,bc);d,p,gap=curvature();s0=sea(0);eps=.002;fd=(sea(eps)+sea(-eps)-2*s0)/eps**2;err=abs(fd-d-p);assert err<2e-5
 print('static',L,Y,Z,bc,'dia/para',d,p,'bare/total curvature',2*(a-j),2*(a-j)+d+p,'finite diff err',err,'free charge gap',gap,flush=True)

# Direct positive vacuum-band projection of the many-body transfer. All
# transverse sectors and all longitudinal momenta included in Slater sea.
# Product of exact determinant overlaps, never truncate single-particle space.
def projected(L,Y,Z,bc,nq,nh):
 a,j,block,pairs,_,sea=setup(L,Y,Z,bc);ag=np.sqrt(a*a-j*j);z,w=hermgauss(nq);q=z/np.sqrt(ag);wq=w*np.exp(z*z)/np.sqrt(ag);Kg=np.sqrt(wq[:,None]*wq[None,:])*np.exp(-a*(q[:,None]**2+q[None,:]**2)/2+j*q[:,None]*q[None,:]);vol=L*Y*Z
 if nh==1:h=np.zeros(1);Kh=np.ones((1,1))
 else:
  z,w=hermgauss(nh);ah=vol*(1+kap/2);jh=vol;al=np.sqrt(ah*ah-jh*jh);h=z/np.sqrt(al);wh=w*np.exp(z*z)/np.sqrt(al);Kh=np.sqrt(wh[:,None]*wh[None,:])*np.exp(-ah*(h[:,None]**2+h[None,:]**2)/2+jh*h[:,None]*h[None,:]-vol*quart*(h[:,None]**4+h[None,:]**4)/2)
 K=np.kron(Kg,Kh);Q=np.repeat(q,nh);HH=np.tile(h,nq);n=2*L;ng=len(Q);G=np.ones((ng,ng),complex);ener=np.zeros(ng);shift=sea(0);charge=[];best=None;bestgap=1e6;minov=1.
 for y,z in pairs:
  data=[eigh(block(qa,hh,y,z)) for qa,hh in zip(Q,HH)];assert max(np.max(abs(e+e[::-1])) for e,V in data)<1e-9
  ener+=np.array([sum(e[:n]) for e,V in data]);O=np.array([[np.linalg.det(V[:,:n].conj().T@W[:,:n]) for f,W in data] for e,V in data]);G*=O;minov=min(minov,np.min(abs(O)))
  gap=eigh(block(0,0,y,z),eigvals_only=True)[n]
  if gap<bestgap-1e-10:bestgap=gap;best=(data,O,y,z)
  # store only lowest-free-energy momentum block (a candidate charged sector)
 assert np.linalg.eigvalsh(G)[0]>-1e-9
 weight=np.exp(-(ener-shift)/2);T=K*G*weight[:,None]*weight[None,:];e,V=eigh(T);assert e[0]>-1e-10;ground=e[-1];v0=V[:,-1];amp=abs(V.conj().T@(Q*v0))**2;peaks=sorted((float(-np.log(ev/ground)),float(am)) for ev,am in zip(e[:-1],amp[:-1]) if ev>0 and am>1e-7);radamp=abs(V.conj().T@(HH*v0))**2;radpeaks=sorted((float(-np.log(ev/ground)),float(am)) for ev,am in zip(e[:-1],radamp[:-1]) if ev>0 and am>1e-9)
 # Charged Slater additions at chosen transverse block, all 2L virtual states.
 data,O,y,z=best;assert minov>1e-10;rest=G/O;enerplus=np.array([e[n:] for e,V in data]);Tplus=np.zeros((ng*n,ng*n),complex)
 for i,(e,V) in enumerate(data):
  for l,(f,W) in enumerate(data):
   D=V.conj().T@W;M=D[:n,:n];S=D[n:,n:]-D[n:,:n]@np.linalg.solve(M,D[:n,n:]);overlap=np.linalg.det(M)*S;Tplus[i*n:(i+1)*n,l*n:(l+1)*n]=T[i,l]/O[i,l]*overlap*np.exp(-(enerplus[i,:,None]+enerplus[l,None,:])/2)
 assert np.linalg.norm(Tplus-Tplus.conj().T)<1e-8*np.linalg.norm(Tplus);ev=eigh(Tplus,eigvals_only=True);assert ev[0]>-1e-9*ev[-1];add=-np.log(ev[-1]/ground)
 print('full vacuum band',L,Y,Z,bc,nq,nh,'all blocks',len(pairs),'bare photon',np.arccosh(a/j),'photon',peaks[:3],'radial',radpeaks[:2],'variance',np.sum(abs(v0)**2*Q**2),'addition',add,'free',bestgap,'charge block',y,z,'min overlap',minov,flush=True)
for L,Y,Z,bc,nq,nh in [(4,1,1,(0,0),11,1),(8,1,1,(0,0),11,1),(4,4,4,(.5,.5),7,1),(4,4,4,(.5,.5),11,1),(8,8,8,(.5,.5),7,1),(8,8,8,(.5,.5),11,1),(12,12,12,(.5,.5),7,1),(12,12,12,(.5,.5),11,1),(4,4,4,(.5,.5),7,3),(4,4,4,(.5,.5),9,5)]:
 projected(L,Y,Z,bc,nq,nh)
print('FULL VOLUME ASSERTIONS PASSED')
