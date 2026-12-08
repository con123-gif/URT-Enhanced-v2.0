# Run with python joint.py native_nov7.py; load definitions without fixed-path sweep.
from pathlib import Path
exec(Path(__file__).with_name('multi.py').read_text().split('# exact simultaneous winding relabel check')[0])

def run(L,d,a,seed,nsteps):
 T=L*d; J=L-1;rng=np.random.default_rng(seed);t=np.arange(1,L)*d;B=np.linalg.cholesky(np.minimum.outer(t,t)-np.outer(t,t)/T);shape=(len(m),N,J)
 def path(phi,w,b):
  knots=phi+np.arange(L+1)*2*np.pi*w/L+np.r_[0,B@b,0];return (knots[:-1]+knots[1:])/2
 def evalx(x,ch,Y):
  z=np.einsum('mkij,mkj->mki',ch,x,optimize=True);f=np.einsum('fm,mkj->fkj',R,z,optimize=True);f=np.fft.ifft(f,axis=1,norm='ortho')**2
  h=np.stack([np.fft.fft(np.einsum('fa,fkj->akj',v,f,optimize=True),axis=1,norm='ortho') for v in V]);mu=d*np.einsum('skij,sakj->saki',Y,h,optimize=True)
  logw=-.25*d*np.sum(abs(h)**2)+.5*d*np.sum((h.conj()*mu).real);assert logw<=1e-9
  base=8*np.sum(Y[:,:,J//2,J//2],axis=1);return logw,np.sum(abs(mu[:,:,:,J//2])**2,axis=(1,2)),base
 phi=0.;w=0;b=np.zeros(J);p=path(phi,w,b);ch,Y,lz=model(p,d,a);x=rng.normal(size=shape)+1j*rng.normal(size=shape);cur=evalx(x,ch,Y);rows=[];accx=accp=0;offset=lz
 for i in range(nsteps+500):
  eps=.25;xx=np.sqrt(1-eps**2)*x+eps*(rng.normal(size=shape)+1j*rng.normal(size=shape));cx=evalx(xx,ch,Y)
  if np.log(rng.random())<cx[0]-cur[0]:x=xx;cur=cx;accx+=1
  # proposal reversible for uniform phi, uniform stratified W, Gaussian bridge.
  # Independent uniform W proposal changes path, without artificial physical weight.
  pp,ww,bb=phi,w,b
  if i%3==0:pp=rng.uniform(-np.pi,np.pi)
  elif i%3==1:ww=int(rng.integers(-1,2))
  else:bb=np.sqrt(1-.5**2)*b+.5*rng.normal(size=J)
  p2=path(pp,ww,bb);c2,y2,l2=model(p2,d,a);cc=evalx(x,c2,y2)
  if np.log(rng.random())<(l2-offset)-(lz-offset)+cc[0]-cur[0]:phi,w,b,p,ch,Y,lz,cur=pp,ww,bb,p2,c2,y2,l2,cc;accp+=1
  if i>=500:rows.append(np.r_[w,np.cos(phi),cur[1],cur[2],lz-offset,cur[0]])
 rows=np.array(rows);w=rows[:,0];weights=np.exp(-2*np.pi**2*w*w/T);weights/=weights.sum();q=weights@rows;windvar=weights@w**2-q[0]**2;lv=weights@(rows[:,1]-q[1])**2
 print('JOINT',L,d,a,seed,'accept',accx/(nsteps+500),accp/(nsteps+500),'stratum counts',[(i,int(sum(w==i))) for i in (-1,0,1)],'mean winding',q[0],'winding var',windvar,'loop mean/var',q[1],lv,'source_fraction',q[3]/(q[2]+q[3]),'raw_fraction',(q[3]+q[5])/sum(q[2:6]),'max log weights',max(rows[:,7]),flush=True)
 # Block variation (not a rigorous uncertainty enclosure).
 for block in np.array_split(rows,5):
  u=np.exp(-2*np.pi**2*block[:,0]**2/T);u/=u.sum();q=u@block;print('block',u@block[:,0]**2-q[0]**2,q[3]/sum(q[2:4]),flush=True)
 assert len(set(w))==3 and np.isfinite(rows).all()
for s in (31,47):run(4,.25,1.,s,1500)
run(8,.25,1.,31,1500)
print('JOINT ASSERTIONS PASSED')
