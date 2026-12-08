"""Native single-clock-mode coupled source dynamics; no target rails evaluated."""
import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={}; src=raw.decode(); exec('\n'.join(l for l in src.split('# All 4096 codewords')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
N=ns['N']; r=ns['r']; theta=ns['theta']; P3=ns['P3']; P5=ns['P5']; P=ns['Plinear']; U=ns['Uh']; H=ns['Hbits']; pts=ns['points']; faces=ns['faces']; C=ns['C']; Ph=P3+P5
W=np.zeros((20,20)); cen=np.array([pts[f].sum(axis=0) for f in faces])
for i in range(20):
 for j in range(i+1,20):
  common=set(faces[i])&set(faces[j])
  if len(common)==1: W[i,j]=np.sign(pts[next(iter(common))]@np.cross(cen[i],cen[j])); W[j,i]=-W[i,j]
J=W/np.sqrt(15); C2=(15*np.eye(64)-H)*(U@J@U.T)
assert np.linalg.norm(C2@U-U@J/2)<1e-12
B=np.column_stack([eigh(p)[1][:,-4:] for p in (P3,P5)])
R=C@P
ix=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in ns['geom'].values()]); K0=(ns['D']@ns['D']+ns['Cbridge'])[np.ix_(ix,ix)]
# minimal invariant portal-active linear subspace. Orthogonal dark modes decouple exactly
# for the single-mode vertex equation, including nonlinear feedback in range R^T.
lam,V=eigh(K0); blocks=[]
for v in np.unique(np.round(lam,9)):
 E=V[:,abs(lam-v)<1e-8]; a,s,b=np.linalg.svd(E.T@R.T,full_matrices=False); blocks.append(E@a[:,s>1e-9])
V=np.column_stack(blocks); R=R@V; K0=V.T@K0@V; n=V.shape[1]; d=n+8
assert np.linalg.norm((np.eye(50)-V@V.T)@C.__matmul__(P).T)<1e-10
assert np.linalg.norm((np.eye(50)-V@V.T)@(ns['D']@ns['D']+ns['Cbridge'])[np.ix_(ix,ix)]@V)<1e-9
print('active dimension',n,'hidden dimension',8)
# No postulated hidden-current vertex: the current is only read out.
m=int(np.argmin(2-2*np.cos(theta-2*np.pi*np.arange(N)/N)))
assert m==9
rng=np.random.default_rng(20261208)

def model(angle):
 K=K0+2*r*r*(1-np.cos(2*np.pi*m/N-angle))*np.eye(n)
 A=np.r_[np.repeat(18.,4),np.repeat(16.,4)]+2*r*r*(1-np.cos(4*np.pi*m/N-2*angle))
 def eg(w):
  z=w[:n]; y=w[n:]; x=R@z; h=B.T@(x*x)
  E=.5*np.vdot(z,K@z).real+.5*np.vdot(y,A*y).real+.25*np.vdot(h,h).real-np.vdot(y,h).real
  # Euclidean real gradient packed as complex: derivative along v is Re <g,v>.
  gz=K@z+2*R.T@(x.conj()*(B@(.5*h-y)))
  gy=A*y-h
  return E,np.r_[gz,gy]
 def obs(w):
  h=B@w[n:]; Y=U@h; a=np.vdot(w[n:n+4],w[n:n+4]).real; b=np.vdot(w[n+4:],w[n+4:]).real
  j=np.vdot(Y,1j*C2@Y).real/max(a+b,1e-300)
  leak=np.linalg.norm((np.eye(64)-U@U.T)@Y)
  return np.array([a,b,j,leak])
 return eg,obs

def pack(w):return np.r_[w.real,w.imag]
def unpack(w):return w[:d]+1j*w[d:]
charge=np.r_[np.ones(n),2*np.ones(8)]
def Q(w):return np.vdot(w,charge*w).real

def run_hamiltonian(angle,w0=None):
 eg,obs=model(angle)
 # choose an upstream real geometric mode mixture by deterministic random seed, y=0.
 if w0 is None:
  w0=np.r_[rng.normal(size=n),np.zeros(8)].astype(complex);w0/=np.sqrt(Q(w0))
 def f(t,w):return -1j*eg(w)[1]
 t=np.linspace(0,16,801); a=solve_ivp(f,(0,16),w0,t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853'); b=solve_ivp(f,(0,16),w0,t_eval=t,rtol=2e-12,atol=2e-14,method='DOP853'); assert a.success and b.success
 vals=np.array([obs(w) for w in b.y.T]); qerr=max(abs(Q(w)-1) for w in b.y.T); eerr=max(abs(eg(w)[0]-eg(w0)[0]) for w in b.y.T); err=np.max(abs(a.y-b.y));
 # reversal exactly flips the current; actual reverse integration from the final state.
 back=solve_ivp(f,(16,0),b.y[:,-1],rtol=2e-12,atol=2e-14,method='DOP853'); rev=np.linalg.norm(back.y[:,-1]-w0)
 assert max(qerr,eerr,err,rev)<1e-7; assert max(vals[:,3])<1e-12
 print('Hamiltonian angle %.9g max populations %.9g %.9g current range %.9g %.9g errors Q E refinement reverse %.3g %.3g %.3g %.3g'% (angle,max(vals[:,0]),max(vals[:,1]),min(vals[1:,2]),max(vals[1:,2]),qerr,eerr,err,rev))
 # Leading self-generated phase from real data: y= i h t + k t²/2.
 x=R@w0[:n]; h=B.T@(x*x); gz=eg(w0)[1][:n];
 A=np.r_[np.repeat(18.,4),np.repeat(16.,4)]+2*r*r*(1-np.cos(4*np.pi*m/N-2*angle))
 k=A*h+2*B.T@(x*(R@gz)); Jb=B.T@J@B
 slope=-.5*(np.vdot(k[:4],Jb[:4,4:]@h[4:])-np.vdot(h[:4],Jb[:4,4:]@k[4:])).real/np.vdot(h,h).real
 tiny=1e-5; c=solve_ivp(f,(0,tiny),w0,rtol=2e-12,atol=2e-14,method='DOP853'); measured=obs(c.y[:,-1])[2]/tiny
 assert abs(slope-measured)<1e-6
 weighted=vals[:,2]*(vals[:,0]+vals[:,1]); print('initial current slope predicted/measured %.12g %.12g; mean sector odds %.12g; max absolute current %.12g'%(slope,measured,np.trapezoid(vals[:,1],t)/np.trapezoid(vals[:,0],t),max(abs(weighted))))
 return w0

# Dissipative alternative: constrained energy relaxation in charge-weighted coordinates.
# w=D^{-1/2}v, v^*v=Q. Gradient metric and damping are hypotheses.
scale=np.sqrt(charge)
def minimize_on_sphere(angle,q0,starts):
 eg,obs=model(angle); out=[]
 for w0 in starts:
  v0=scale*w0; v0*=np.sqrt(q0)/np.linalg.norm(v0)
  def obj(raw):
   a=unpack(raw); norm=np.linalg.norm(a); v=a*np.sqrt(q0)/norm; E,g=eg(v/scale); gv=g/scale; tangent=gv-v*(np.vdot(v,gv).real/q0)
   return E,pack(tangent)*np.sqrt(q0)/norm
  result=minimize(obj,pack(v0),jac=True,method='L-BFGS-B',options={'gtol':1e-10,'ftol':1e-14,'maxiter':1800,'maxls':40}); v=unpack(result.x); v*=np.sqrt(q0)/np.linalg.norm(v); w=v/scale; E,g=eg(w); gv=g/scale; tangent=gv-v*np.vdot(v,gv).real/q0
  # real tangent Hessian with global gauge zero; ambient derivative at critical point minus Lagrange multiplier
  mu=np.vdot(v,gv).real/q0; base=pack(v); T=eigh(np.eye(2*d)-np.outer(base,base)/q0)[1][:,1:]
  hh=1e-5
  def gfun(a):return pack(eg(unpack(a)/scale)[1]/scale)
  Hess=np.column_stack([(gfun(base+hh*t)-gfun(base-hh*t))/(2*hh)-mu*t for t in T.T]); eig=np.linalg.eigvalsh((T.T@Hess+Hess.T@T)/2)
  out.append((E,*obs(w),np.linalg.norm(tangent),eig[0],eig[1]))
  if len(out)==1:
   # Actual projected-gradient return map near the numerical stationary candidate.
   vstart=v+1e-3*np.sqrt(q0)*(rng.normal(size=d)+1j*rng.normal(size=d))/np.sqrt(2*d)
   vstart*=np.sqrt(q0)/np.linalg.norm(vstart)
   def flow(t,a):
    gv=eg(a/scale)[1]/scale
    return -gv+a*np.vdot(a,gv).real/np.vdot(a,a).real
   traj=solve_ivp(flow,(0,40),vstart,t_eval=np.linspace(0,40,81),rtol=1e-9,atol=1e-11,method='DOP853'); assert traj.success
   eflow=np.array([eg(a/scale)[0] for a in traj.y.T]); grad=[np.linalg.norm(flow(0,a)) for a in traj.y.T]
   assert max(np.diff(eflow))<1e-9 and abs(np.linalg.norm(traj.y[:,-1])**2-q0)<1e-7
   print('local relaxation Q %g energy drop %.9g projected gradient %.9g -> %.9g'%(q0,eflow[0]-eflow[-1],grad[0],grad[-1]))
  assert np.linalg.norm(tangent)<2e-5 and abs(Q(w)-q0)<1e-10
 a=np.array(out); print('relaxation angle %.9g Q %g starts %d energy range %.9g %.9g P3/P5 ranges %.9g %.9g / %.9g %.9g current %.9g %.9g max residual %.3g min tangent eig %.3g second %.3g'% (angle,q0,len(a),min(a[:,0]),max(a[:,0]),min(a[:,1]),max(a[:,1]),min(a[:,2]),max(a[:,2]),min(a[:,3]),max(a[:,3]),max(a[:,5]),min(a[:,6]),min(a[:,7])))
 return a
# Derivative test
w=rng.normal(size=d)+1j*rng.normal(size=d); u=rng.normal(size=d)+1j*rng.normal(size=d); eg,_=model(theta); hh=1e-6; fd=(eg(w+hh*u)[0]-eg(w-hh*u)[0])/(2*hh); exact=np.vdot(eg(w)[1],u).real; assert abs(fd-exact)/max(1,abs(exact))<1e-8
w0=run_hamiltonian(theta);run_hamiltonian(0,w0)
starts=[w0,w0.conj()]+[np.r_[rng.normal(size=n)+1j*rng.normal(size=n),np.zeros(8)] for _ in range(4)]
for q0 in (1,4,16):minimize_on_sphere(theta,q0,starts)
minimize_on_sphere(0,4,starts)
# Source-free hidden initial states: actual nonlinear return map, not a channel assumed by hand.
# z=0 is invariant, hence y_s(t)=exp(-i A_s t)y_s(0). Both transfer probabilities vanish.
eg,obs=model(theta)
for sector in (0,1):
 w=np.zeros(d,complex); w[n+4*sector]=1
 a=solve_ivp(lambda t,w:-1j*eg(w)[1],(0,2*np.pi),w,rtol=1e-11,atol=1e-13,method='DOP853'); assert a.success
 cross=np.linalg.norm(a.y[n+4*(1-sector):n+4*(1-sector)+4,-1])**2
 assert cross<1e-24 and np.linalg.norm(a.y[:n,-1])<1e-12
 print('source-free return probability sector %d -> other %.12g'%(sector,cross))
# Pump-conditioned, linear-response cross-sector readout. This is a real Jacobian,
# not a unitary probability matrix. Both incoming sectors use the same pump.
def pump_return(w):
 a=solve_ivp(lambda t,w:-1j*eg(w)[1],(0,2),w,rtol=2e-11,atol=2e-13,method='DOP853'); assert a.success; return a.y[:,-1]
def cross_gain(source,step):
 other=1-source; col=[]
 for k in range(4):
  for phase in (1,1j):
   dw=np.zeros(d,complex); dw[n+4*source+k]=step*phase
   delta=(pump_return(w0+dw)-pump_return(w0-dw))/(2*step)
   col.append(np.linalg.norm(delta[n+4*other:n+4*other+4])**2)
 return np.mean(col)
for source in (0,1):
 a=cross_gain(source,1e-4); b=cross_gain(source,5e-5); assert abs(a-b)<1e-6*max(1,a,b)
 print('pump-conditioned mean squared cross gain sector %d -> other %.12g step discrepancy %.3g'%(source,b,abs(a-b)))
# Constructive spontaneous-decay candidate: hidden pump Floquet instability.
# Exactly solve the real Bogoliubov linearization around the source-free orbit,
# then compare its fastest unstable eigenvector to nonlinear evolution.
K=K0+2*r*r*(1-np.cos(2*np.pi*m/N-theta))*np.eye(n)
A=np.r_[np.repeat(18.,4),np.repeat(16.,4)]+2*r*r*(1-np.cos(4*np.pi*m/N-2*theta))
for sector in (0,1):
 for q0 in (1.,4.,16.):
  rates=[]; best=None
  for k in range(8):
   p=np.zeros(8); direction=np.eye(4)[k] if k<4 else rng.normal(size=4);direction/=np.linalg.norm(direction)
   p[4*sector:4*sector+4]=np.sqrt(q0/2)*direction
   D=K-A[4*sector]*np.eye(n)/2; L=2*R.T@np.diag(B@p)@R
   M=np.block([[np.zeros((n,n)),D+L],[-D+L,np.zeros((n,n))]])
   eig,vec=np.linalg.eig(M); idx=np.argmax(eig.real); rate=eig[idx].real; rates.append(rate)
   if best is None or rate>best[0]:best=(rate,eig[idx],vec[:,idx],p,M)
  rate,ev,vec,p,M=best
  print('hidden pump sector %d Q %g eight linear growth range %.12g %.12g'%(sector,q0,min(rates),max(rates)))
  if rate>1e-4:
   # Real linear initial vector; no hidden relative phase inserted. Use the
   # fastest unstable direction only as a diagnostic seed, not preparation claim.
   x=vec.real if np.linalg.norm(vec.real)>np.linalg.norm(vec.imag) else vec.imag
   x/=np.linalg.norm(x); seed=x[:n]+1j*x[n:]; eps=1e-7; time=3/rate
   initial=np.r_[eps*seed,p]; out=solve_ivp(lambda t,w:-1j*eg(w)[1],(0,time),initial,rtol=2e-11,atol=2e-13,method='DOP853');assert out.success
   from scipy.linalg import expm
   lin=expm(M*time)@x; actual=out.y[:n,-1]*np.exp(1j*A[4*sector]*time/2)/eps
   err=np.linalg.norm(np.r_[actual.real,actual.imag]-lin)/np.linalg.norm(lin)
   assert err<2e-4
   print('  seeded nonlinear growth factor %.12g linear %.12g rel discrepancy %.3g'%(np.linalg.norm(actual),np.linalg.norm(lin),err))
print('ALL ASSERTIONS PASSED; numerical constrained minima not globally certified')
