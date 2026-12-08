"""Full-volume single-pair Galerkin transfer, energy-shell refinement.
Usage: python connected_volume.py v61.py nov7.py previous_certificate.py
"""
from pathlib import Path
exec(Path(__file__).with_name('full_volume.py').read_text().split('# Distinguish short')[0])

def connected(L,Y,Z,bc,nq,nh,cap):
 a,j,block,pairs,_,sea=setup(L,Y,Z,bc);ag=np.sqrt(a*a-j*j);z,w=hermgauss(nq);q=z/np.sqrt(ag);wq=w*np.exp(z*z)/np.sqrt(ag);Kg=np.sqrt(wq[:,None]*wq[None,:])*np.exp(-a*(q[:,None]**2+q[None,:]**2)/2+j*q[:,None]*q[None,:]);vol=L*Y*Z
 if nh==1:h=np.zeros(1);Kh=np.ones((1,1))
 else:
  z,w=hermgauss(nh);ah=vol*(1+kap/2);jh=vol;al=np.sqrt(ah*ah-jh*jh);h=z/np.sqrt(al);wh=w*np.exp(z*z)/np.sqrt(al);Kh=np.sqrt(wh[:,None]*wh[None,:])*np.exp(-ah*(h[:,None]**2+h[None,:]**2)/2+jh*h[:,None]*h[None,:]-vol*quart*(h[:,None]**4+h[None,:]**4)/2)
 K=np.kron(Kg,Kh);Q=np.repeat(q,nh);HH=np.tile(h,nq);n=2*L;shift=sea(0);nodes=[];off=[0]
 for qa,hh in zip(Q,HH):
  data=[eigh(block(qa,hh,y,z)) for y,z in pairs];base=sum(sum(e[:n]) for e,V in data);ds=np.array([(e[n:,None]-e[None,:n]).T for e,V in data]);d=ds.ravel();order=np.argsort(d,kind='stable');order=order[d[order]<=d[order[min(cap,len(d))-1]]+1e-10] if cap else order[:0];b,i,c=np.unravel_index(order,ds.shape);en=np.r_[base,base+d[order]]-shift;group={bb:np.where(b==bb)[0]+1 for bb in np.unique(b)};nodes.append((data,b,i,c,group,en));off.append(off[-1]+len(en))
 dim=off[-1];T=np.zeros((dim,dim),complex);cond=0.;minprod=1.
 for x,(d1,b1,i1,c1,g1,e1) in enumerate(nodes):
  wx=np.exp(-e1/2);sx=slice(off[x],off[x+1])
  for y in range(x+1):
   d2,b2,i2,c2,g2,e2=nodes[y];wy=np.exp(-e2/2);sy=slice(off[y],off[y+1]);prod=1+0j
   if x==y:O=np.eye(len(e1))
   else:
    l=np.ones(len(e1),complex);rr=np.ones(len(e2),complex);corr=np.zeros((len(e1),len(e2)),complex)
    for bb,((e,V),(f,W)) in enumerate(zip(d1,d2)):
     D=V.conj().T@W;M=D[:n,:n];prod*=np.linalg.det(M);cond=max(cond,np.linalg.cond(M));ix=g1.get(bb,np.array([],int));iy=g2.get(bb,np.array([],int))
     if len(ix)+len(iy)==0:continue
     I=np.linalg.inv(M);P=D[n:,:n]@I;R=I@D[:n,n:];S=D[n:,n:]-D[n:,:n]@R
     l[ix]=P[c1[ix-1],i1[ix-1]];rr[iy]=R[i2[iy-1],c2[iy-1]]
     if len(ix) and len(iy):corr[np.ix_(ix,iy)]=I[i2[iy-1][None,:],i1[ix-1][:,None]]*S[c1[ix-1][:,None],c2[iy-1][None,:]]
    O=prod*(l[:,None]*rr[None,:]+corr);minprod=min(minprod,abs(prod))
   B=K[x,y]*O*wx[:,None]*wy[None,:];T[sx,sy]=B;T[sy,sx]=B.conj().T
 assert cond<1e6 and np.linalg.norm(T-T.conj().T)<1e-9
 nev=min(12,dim-2);ev,U=eigsh(T,k=nev,which='LA',tol=1e-11,v0=np.random.default_rng(5).normal(size=dim));ii=np.argsort(ev)[::-1];ev=ev[ii];U=U[:,ii];v0=U[:,0];assert ev[-1]>0 and np.linalg.norm(T@v0-ev[0]*v0)/ev[0]<1e-8
 out=[]
 for X in (Q,HH):
  vv=np.repeat(X,np.diff(off))*v0;vv-=v0*np.vdot(v0,vv);var=np.vdot(vv,vv).real
  if var<1e-14:out.append((var,[]));continue
  def mv(b):
   b=b-v0*np.vdot(v0,b);c=T@b;return c-v0*np.vdot(v0,c)
  # Short Lanczos chain seeded by insertion, with full reorthogonalization.
  # This avoids missing high-energy insertion peaks behind unrelated dark levels.
  qq=[vv/np.sqrt(var)];alpha=[];beta=[]
  for it in range(min(60,dim-1)):
   t=mv(qq[-1]);alpha.append(np.vdot(qq[-1],t).real)
   for _ in range(2):
    for p in qq:t-=p*np.vdot(p,t)
   bb=np.linalg.norm(t)
   if bb<1e-12*ev[0] or it==min(60,dim-1)-1:break
   beta.append(bb);qq.append(t/bb)
  H=np.diag(alpha)+np.diag(beta,1)+np.diag(beta,-1);z,V=eigh(H);amp=var*abs(V[0])**2;peaks=sorted((float(-np.log(e/ev[0])),float(a)) for e,a in zip(z,amp) if e>0 and a>1e-7);out.append((float(var),peaks[:5]))
 print('connected',L,Y,Z,bc,nq,nh,cap,'dimension',dim,'lambda',ev[0],'bare photon',np.arccosh(a/j),'insertions',out,'cond',cond,'min ground overlap',minprod,flush=True)
 return ev[0],out
# Ring all-single validation against certificate.py.
if len(sys.argv)==4 or "ring" in sys.argv[4:]:
 _,out=connected(4,1,1,(0,0),11,1,64);assert abs(out[0][1][0][0]-.8392907126173722)<1e-8
for L in (4,8,12):
 if len(sys.argv)>4 and str(L) not in sys.argv[4:]:continue
 for nq in (7,11):
  prev=0.
  for cap in (0,64,256):
   lam,out=connected(L,L,L,(.5,.5),nq,1,cap);assert lam>=prev-1e-9*lam;prev=lam
print('CONNECTED MOMENTUM ASSERTIONS PASSED')
