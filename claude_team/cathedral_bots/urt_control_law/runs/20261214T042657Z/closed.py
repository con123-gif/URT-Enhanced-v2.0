#!/usr/bin/env python3
"""Autonomous 24-clock neutral detector; explicit Maxwell/kinetic extensions."""
import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag,eigh
from math import pi,sqrt
raw=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(raw).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
src='\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta=')))
g={};exec(src,g)
geom,names=g['geom'],g['names'];r,theta,N=g['r'],g['theta'],g['N']
Vidx=np.concatenate([np.arange(geom[n]['offset'],geom[n]['offset']+geom[n]['V']) for n in names]); B1=block_diag(*[geom[n]['b1'] for n in names])
Kv=B1@B1.T+g['Cbridge'][np.ix_(Vidx,Vidx)]; Q=block_diag(*[np.eye(geom[n]['V'])-np.outer(geom[n]['h0'],geom[n]['h0']) for n in names])
_,W=eigh(Q);W=W[:,-45:];l,U=eigh(W.T@Kv@W);U=W@U;assert l.min()>0 and np.max(abs(U@U.T-Q))<1e-12
P3,P5=g['P3'],g['P5'];_,U3=eigh(P3);_,U5=eigh(P5);V=np.column_stack((U3[:,-4:],U5[:,-4:]));H=np.r_[np.full(4,18),np.full(4,16)];R=g['C']@g['Plinear'];Eg=g['Eglobal']
def norm2(x):return np.vdot(x,x).real
def coupling(z):return (abs(z)**2)@U
def portal(z,y):
 w=z@R.T;h=w**2@V; gy=y*H-h; gz=2*((.5*h-y)@V.T*np.conj(w))@R
 return .25*norm2(h)-np.vdot(y,h).real,gz,gy
def clock(z,y,b):
 dz=np.roll(z,-1,axis=0)-np.exp(1j*b[:,None])*z; dy=np.roll(y,-1,axis=0)-np.exp(2j*b[:,None])*y
 rz=1j*np.exp(1j*b[:,None])*z;ry=2j*np.exp(2j*b[:,None])*y
 fz=r*r*(np.roll(dz,1,axis=0)-np.exp(-1j*b[:,None])*dz)
 fy=r*r*(np.roll(dy,1,axis=0)-np.exp(-2j*b[:,None])*dy)
 fb=-r*r*np.sum((np.conj(dz)*rz).real,axis=1)-r*r*np.sum((np.conj(dy)*ry).real,axis=1)
 return .5*r*r*(norm2(dz)+norm2(dy)),fz,fy,fb
def potential(z,y,b):
 W,gz,gy=portal(z,y);cl,fz,fy,fb=clock(z,y,b)
 return .5*np.vdot(z,z@Kv).real+.5*np.sum(abs(y)**2*H)+W+cl,z@Kv+gz+fz,gy+fy,fb
rng=np.random.default_rng(426);z=(rng.normal(size=(N,50))+1j*rng.normal(size=(N,50)))/10;y=(rng.normal(size=(N,8))+1j*rng.normal(size=(N,8)))/10;b=theta+rng.normal(size=N)/10
Z=rng.normal(size=z.shape)+1j*rng.normal(size=z.shape);Y=rng.normal(size=y.shape)+1j*rng.normal(size=y.shape);B=rng.normal(size=b.shape)
e,gz,gy,gb=potential(z,y,b);eps=1e-6;fd=(potential(z+eps*Z,y+eps*Y,b+eps*B)[0]-potential(z-eps*Z,y-eps*Y,b-eps*B)[0])/(2*eps);ad=np.vdot(gz,Z).real+np.vdot(gy,Y).real+gb@B
print('full potential gradient directional',fd,ad,abs(fd-ad));assert abs(fd-ad)<1e-6
def start(M,kind,amp):
 j=np.arange(N);q=Eg[:,0]+Eg[:,3];q=q/np.linalg.norm(q)
 if kind=='winding':z=amp*np.exp(2j*pi*9*j/N)[:,None]*q[None,:]/sqrt(N);b=np.full(N,theta)
 elif kind=='local':
  z=np.zeros((N,50),complex);z[0]=amp*q;b=theta+np.sin(2*pi*j/N)/5
 elif kind=='mixed':
  z=amp*(np.exp(2j*pi*9*j/N)[:,None]*Eg[:,0]+np.exp(2j*pi*10*j/N)[:,None]*Eg[:,3])/sqrt(2*N);b=theta+np.sin(2*pi*j/N)/5
 else:raise ValueError(kind)
 p=np.zeros_like(z);y=np.zeros((N,8),complex);py=np.zeros_like(y);eb=np.zeros(N);x=np.zeros((M,N,45));d=np.zeros_like(x);d[0]=coupling(z)
 return [z,p,y,py,b,eb,x,d]
def energy(s,a):
 z,p,y,py,b,eb,x,d=s;vp=potential(z,y,b)[0]
 det=.5*(norm2(d[0]-coupling(z))+norm2(d[1:])+np.sum((x[1:]-x[:-1])**2*l)+a*np.sum(x*x*l))
 core=.5*(norm2(p)+norm2(py)+norm2(eb))+vp
 J=(np.conj(z)*p).imag.sum(1)+2*(np.conj(y)*py).imag.sum(1)
 Gauss=J+np.roll(eb,1)-eb
 return core+det,det,np.max(abs(Gauss)),core
def kick(s,a,dt):
 z,p,y,py,b,eb,x,d=s;_,gz,gy,gb=potential(z,y,b)
 p-=dt*gz;py-=dt*gy;eb-=dt*gb
 dif=dt*(x[1:]-x[:-1])*l
 d[:-1]+=dif;d[1:]-=dif
 if a:d-=dt*a*x*l
def detkin(s,dt):
 z,p,y,py,b,eb,x,d=s;vel=d[0]-coupling(z)
 p+=dt*2*z*(vel@U.T)
 x[0]+=dt*vel;x[1:]+=dt*d[1:]
def step(s,a,dt):
 z,p,y,py,b,eb,x,d=s;kick(s,a,dt/2);detkin(s,dt/2)
 z+=dt*p;y+=dt*py;b+=dt*eb
 detkin(s,dt/2);kick(s,a,dt/2)
def diagnostics(s,a):
 z,p,y,py,b,eb,x,d=s;E,det,G,core=energy(s,a)
 raw=np.sum(abs(np.fft.fft(z,axis=0))**2,axis=1)/N
 return E,det,G,float(np.mean(b)),float(np.std(b)),float(raw[9]/sum(raw)) if sum(raw)>0 else 0.,float(np.linalg.norm(y[:,:4])**2),float(np.linalg.norm(y[:,4:])**2)
s=start(8,'mixed',2.);z,p,y,py,b,eb,x,d=s;alpha=rng.normal(size=N);zz=z*np.exp(1j*alpha[:,None]);yy=y*np.exp(2j*alpha[:,None]);bb=b+np.roll(alpha,-1)-alpha
assert abs(potential(z,y,b)[0]-potential(zz,yy,bb)[0])<1e-11
assert np.max(abs(coupling(z)-coupling(zz)))<1e-12
print('gauge covariance exact identity numeric',potential(z,y,b)[0]-potential(zz,yy,bb)[0],np.max(abs(coupling(z)-coupling(zz))))
for kind,amp in [('winding',4.),('local',2.),('mixed',4.)]:
 for a in [0,1]:
  for dt in [.04,.02]:
   M=96;s=start(M,kind,amp);E0,*_=energy(s,a);assert abs(energy(s,a)[1])<1e-25
   tmax=12.;rows=[];err=0;gmax=0
   for n in range(round(tmax/dt)):
    step(s,a,dt)
    if (n+1)%round(1/dt)==0:
     d0=diagnostics(s,a);err=max(err,abs(d0[0]-E0));gmax=max(gmax,d0[2]);rows.append(d0)
   print('closed',kind,'amp',amp,'onsite',a,'dt',dt,'E0',E0,'detfrac at t1,4,12',[round(rows[i][1]/E0,10) for i in [0,3,11]],'final',list(map(float,rows[-1])),'maxrelativeE',err/E0,'maxGauss',gmax,flush=True)
   assert err/E0<.02 and gmax<1e-9
s=start(48,'mixed',4.);ref=[x.copy() for x in s]
for i in range(100):step(s,1,.02)
for i in [1,3,5,6]:s[i]*=-1
for i in range(100):step(s,1,.02)
for i in [1,3,5,6]:s[i]*=-1
err=max(np.max(abs(x-y)) for x,y in zip(s,ref));print('finite reversible return max component error',err);assert err<1e-10
def power(s):
 z,p,y,py,b,eb,x,d=s;sdot=(2*np.real(np.conj(z)*p))@U
 return -np.sum((d[0]-coupling(z))*sdot)
def covariant_error(s):
 z,p,y,py,b,eb,x,d=s;dz=np.roll(z,-1,axis=0)-np.exp(1j*b[:,None])*z
 return norm2(dz)/norm2(z)
def field_local(s,a):
 z,p,y,py,b,eb,x,d=s
 return .5*(norm2(d[0]-coupling(z))+np.sum((x[1]-x[0])**2*l)+a*np.sum(x[0]**2*l))
for a in [0,1]:
 finals=[]
 for M,dt in [(96,.02),(96,.01),(192,.02)]:
  s=start(M,'mixed',4.);E0=energy(s,a)[0];pw=power(s);work=0;maxerr=0;minimum_power=0
  for n in range(round(12/dt)):
   step(s,a,dt);pn=power(s);work+=dt*(pw+pn)/2;pw=pn;minimum_power=min(minimum_power,pn)
   if (n+1)%round(1/dt)==0:maxerr=max(maxerr,abs(energy(s,a)[1]-work))
  det=energy(s,a)[1];finals.append(det)
  print('finite-wave work',a,M,dt,'det',det,'work',work,'maxerror',maxerr,'minpower',minimum_power,'endpoint fraction',field_local(s,a)/det,'covariant residual',covariant_error(s),'holonomy phase',np.angle(np.exp(1j*np.sum(s[4]))),flush=True)
 assert abs(finals[0]-finals[2])<1e-10
for a in [0,1]:
 s=start(48,'winding',4.);s[0][:]=4*np.exp(2j*pi*9*np.arange(N)/N)[:,None]/sqrt(N*50);s[-1][0]=coupling(s[0])
 s[4][:]=2*pi*9/N+pi
 E0=energy(s,a)[0]
 for n in range(600):step(s,a,.02)
 E,det,G,core=energy(s,a);print('dark antipodal lock',a,'E0',E0,'detE',det,'hidden',norm2(s[2]),'rotor residual',np.max(abs(s[4]-(2*pi*9/N+pi))),'Gauss',G)
 assert det<1e-20 and norm2(s[2])<1e-20
