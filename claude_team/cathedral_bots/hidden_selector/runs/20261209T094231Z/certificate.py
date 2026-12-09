import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
raw=Path(sys.argv[1]);assert subprocess.check_output(['git','hash-object',str(raw)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(s['D']@s['D']+s['Cbridge'])[np.ix_(idx,idx)];w,U=eigh(K);R=s['C']@s['Plinear'];groups=[]
for j,v in enumerate(w):
 if not groups or abs(v-w[groups[-1][0]])>1e-8:groups.append([j])
 else:groups[-1].append(j)
groups=[g for g in groups if np.linalg.norm(R@U[:,g])>1e-9];ix=sum(groups,[]);R=R@U[:,ix];w=w[ix];Q=np.column_stack([eigh(s[p])[1][:,-4:] for p in ['P3','P5']]);N=s['N'];m=int(np.argmin(2-2*np.cos(s['theta']-2*np.pi*np.arange(N)/N)));k=2*m%N
mu=w+2*s['r']**2*(1-np.cos(s['theta']-2*np.pi*m/N));M2=np.repeat([18.,16.],4)+2*s['r']**2*(1-np.cos(2*s['theta']-2*np.pi*k/N));M=np.sqrt(M2);d0,d1=len(groups[0]),len(groups[1]);T=np.einsum('fa,fi,fj->aij',Q,R[:,:d0],R[:,d0:d0+d1])/np.sqrt(N)
# choose most strongly P3-coupled basis product, then test two random polarizations
p0,p1=np.unravel_index(np.argmax(np.linalg.norm(T[:4],axis=0)),(d0,d1));a,b=np.sqrt(mu[0]),np.sqrt(mu[d0]);print('active modes',len(ix),'windings',m,k,'masses',a,b,M[0],M[4],'basis indices',p0,p1,flush=True)
def momentum(M):return np.sqrt((M*M-(a+b)**2)*(M*M-(a-b)**2))/(2*M)
def run(A,sector=0,detune=1.,same=False,grid=16,dt=.04,seed=-1,span=6.,pump=False,p_override=None):
 p=momentum(M[sector*4])*detune if p_override is None else p_override; n=grid; mode=np.fft.fftfreq(n,1/n);xx=2*np.pi*np.arange(n)/n;keep=abs(mode)<n//4; # strict Galerkin truncation, oversampled products
 wx=np.sqrt(mu[:,None]+(p*mode)**2);wy=np.sqrt(M2[:,None]+(p*mode)**2)
 x=np.zeros((len(ix),n),complex);y=np.zeros((8,n),complex);v=x.copy();u=y.copy();c=np.eye(d0)[p0];d=np.eye(d1)[p1]
 if seed>=0:
  rng=np.random.default_rng(seed);c=rng.normal(size=d0);c/=np.linalg.norm(c);d=rng.normal(size=d1);d/=np.linalg.norm(d)
 x[:d0,1]=A*c;x[d0:d0+d1,1 if same else -1]=A*d;v=-1j*wx*x
 if pump:
  rng=np.random.default_rng(2026);x[:]=0;v[:]=0
  for j in [1,-1]:
   x[:,j]=A*1e-4*(rng.normal(size=len(ix))+1j*rng.normal(size=len(ix)))/np.sqrt(2*len(ix));v[:,j]=-1j*wx[:,j]*x[:,j]
  y[:,0]=A*pump_pol(sector);u=-1j*wy*y
 src=np.einsum('aij,i,j->a',T,c,d);f0=2*A*A*src
 # analytic resonant leading secular energy fraction at early time (undepeted daughters)
 E0=.5*(np.sum(abs(v)**2+wx**2*abs(x)**2)+np.sum(abs(u)**2+wy**2*abs(y)**2));pred=float(np.linalg.norm(f0[4*sector:4*sector+4])**2/(4*E0))
 def nonlin(x,y):
  z=R@np.fft.ifft(x,axis=1)*n; Y=Q@np.fft.ifft(y,axis=1)*n;H=Q@(Q.T@(z*z))/np.sqrt(N);fx=R.T@(z.conj()*(2*Y-H))/np.sqrt(N);fy=Q.T@H
  return np.fft.fft(fx,axis=1)/n*keep,np.fft.fft(fy,axis=1)/n*keep,H,Y
 def obs(x,v,y,u):
  _,_,H,Y=nonlin(x,y);h=.5*np.sum(abs(u)**2+wy**2*abs(y)**2,axis=1);E=.5*np.sum(abs(v)**2+wx**2*abs(x)**2)+sum(h)+np.mean(np.sum(abs(H)**2/4-(Y.conj()*H).real,axis=0));q=-(np.vdot(x,v)+2*np.vdot(y,u)).imag
  return np.array([E,q,h[:4].sum(),h[4:].sum(),np.sum(abs(y[:4])**2),np.sum(abs(y[4:])**2),np.sum(abs(x)**2)])
 total=span/A;steps=int(np.ceil(total/dt));dt=total/steps;cx,sx=np.cos(wx*dt),np.sin(wx*dt);cy,sy=np.cos(wy*dt),np.sin(wy*dt);f,g,_,_=nonlin(x,y);rows=[obs(x,v,y,u)];ts=[0.]
 for j in range(steps):
  v+=dt/2*f;u+=dt/2*g;x,v=cx*x+sx/wx*v,cx*v-wx*sx*x;y,u=cy*y+sy/wy*u,cy*u-wy*sy*y;f,g,_,_=nonlin(x,y);v+=dt/2*f;u+=dt/2*g
  if (j+1)%max(1,steps//160)==0 or j+1==steps:rows.append(obs(x,v,y,u));ts.append((j+1)*dt)
 z=np.array(rows);err=np.max(abs(z[:,0]/z[0,0]-1));qe=np.max(abs(z[:,1]/z[0,1]-1));assert err<.003 and qe<1e-8
 ints=np.trapezoid(z[:,2:6],ts,axis=0);maxf=np.max(z[:,2:4],axis=0)/z[0,0];odds=ints[1]/ints[0];ampodds=ints[3]/ints[2];print('case',A,sector,detune,same,grid,dt,seed,'peak E3,E5 fractions',*maxf,'integrated E5/E3',odds,'integrated norm5/norm3',ampodds,'energy,charge residual',err,qe,'secular coefficient',pred,flush=True)
 if pump:
  ts=np.array(ts);a0=z[:,6];mask=(ts>total*.4)&(ts<total*.85)
  slope=np.polyfit(ts[mask],np.log(a0[mask]),1)[0]/2
  print('pump nonlinear','sector',sector,'p',p,'measured amplitude exponent',slope,'linear prediction',growth(p,A,sector),'vertex norm gain',a0[-1]/a0[0],flush=True)
 return maxf,odds,ampodds
for A in [.04,.08,.16]:run(A)
run(.08,grid=32,dt=.02);run(.08,detune=.95);run(.08,detune=1.05);run(.08,same=True);run(.08,sector=1);run(.08,seed=7);run(.08,seed=17)
print('PASS',flush=True)
# Distinct constructive route: dynamically amplify infinitesimal vertex noise
# using a rotating parent, with all active bands and both charge quadratures.
from scipy.linalg import eigvals
L=len(ix);I=np.eye(L);O=np.zeros((L,L));
def pump_pol(sector):
 block=T[4*sector:4*sector+4];i,j=np.unravel_index(np.argmax(np.linalg.norm(block,axis=0)),(d0,d1));q=block[:,i,j];v=np.zeros(8);v[4*sector:4*sector+4]=q/np.linalg.norm(q);return v

def growth(p,A,sector):
 pol=pump_pol(sector);G=2*(R.T@np.diag(Q@pol)@R)/np.sqrt(N);M0=M[4*sector];D=np.diag(mu+p*p-M0*M0/4);J=np.block([[O,-M0*I],[M0*I,O]]);F=np.block([[-D+A*G,O],[O,-D-A*G]]);Z=np.zeros_like(F);ev=eigvals(np.block([[Z,np.eye(2*L)],[F,J]]),check_finite=False);return max(ev.real)

def scan(A,sector):
 M0=M[4*sector];masses=np.sqrt(mu);points={0.}
 for i,j in [(i,j) for i in range(L) for j in range(i,L) if masses[i]+masses[j]<M0]:
  c,d=masses[i],masses[j];p=np.sqrt((M0*M0-(c+d)**2)*(M0*M0-(c-d)**2))/(2*M0);points.add(round(p,11))
 ps=np.array(sorted(points));rates=np.array([growth(p,A,sector) for p in ps]);i=np.argmax(rates);assert growth(ps[i],0,sector)<1e-8;print('parametric scan',A,sector,'candidate resonances',len(ps),'fastest p',ps[i],'growth',rates[i],'growth/A',rates[i]/A,'mixed p growth',growth(momentum(M0),A,sector),flush=True);return ps[i],rates[i]
for A in [.04,.08,.16]:
 for sec in [0,1]:scan(A,sec)
print('PASS pump linearization',flush=True)

for sec in [0,1]:
 p,g=scan(.16,sec);run(.16,sector=sec,span=80.,pump=True,p_override=p,grid=16,dt=.04)
print("PASS all",flush=True)
