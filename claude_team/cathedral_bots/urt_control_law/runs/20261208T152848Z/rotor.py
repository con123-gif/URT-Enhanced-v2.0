"""Uniform-holonomy rotor extension. Run after certificate.py, same CLI.
I=N or I=1 are benchmark kinetic hypotheses, not native derivations."""
import pathlib
_cert=pathlib.Path(__file__).with_name('certificate.py').read_text()
exec(_cert[:_cert.index('rng=')]); rng=np.random.default_rng(20261208); orientations=[np.eye(20)[0]]
exec(_cert[_cert.index('# Baseline P3 pump'):_cert.index('for A,seed,typ')])
# Exact projected Hamiltonian torque; charge and Fourier momentum from source unchanged.
wind=np.r_[np.full(dim,a),np.full(dim,b),np.repeat(ks,8)]; spatial=np.r_[np.full(dim,p),np.full(dim,-p),np.repeat([2*p,0,-2*p],8)]; base=np.r_[lam,lam,np.tile(np.repeat([18,16],4),3)]+spatial**2

def omega2(t):return base+2*r*r*(1-np.cos(charges*t-2*np.pi*wind/N))
def torque(t,u):return -r*r*np.dot(charges*np.sin(charges*t-2*np.pi*wind/N),abs(u)**2)
def total(v,I):
 u,vel=v[:size],v[size:2*size];th,td=v[-2:].real; h=source(u[:nv]);return np.array([.5*(np.vdot(vel,vel).real+np.dot(omega2(th),abs(u)**2)+I*td*td)-np.vdot(u[nv:],h).real+.25*np.vdot(h,h).real,np.vdot(charges*u,vel).imag,np.vdot(mom*u,vel).imag])
def rr(t,v,I):
 u,vel=v[:size],v[size:2*size];th,td=v[-2:].real;acc=rhs(t,v[:2*size])[size:]+(W*W-omega2(th))*u;return np.r_[vel,acc,td,torque(th,u)/I]
A=.2;seed=.001;val,ev,*_=linear(T,M,a,b,p,A,theta);xx=ev[:2*dim];vv=ev[2*dim:];zz=np.r_[xx[:dim],xx[dim:].conj()];zv=np.r_[vv[:dim]-1j*M/2*xx[:dim],(vv[dim:]+1j*M/2*xx[dim:]).conj()];scale=A*seed/np.linalg.norm(zz)
for I,th0 in [(N,theta),(N,2*np.pi*9/N),(N,theta+.06),(1,theta)]:
 u=np.zeros(size,complex);vel=np.zeros_like(u);u[nv+8:nv+12]=A*(Q[:,:4].T@v);vel[nv+8:nv+12]=-1j*np.sqrt(omega2(th0)[nv+8])*u[nv+8:nv+12];u[:nv]=scale*zz;vel[:nv]=scale*zv
 y0=np.r_[u,vel,th0,0.];start=total(y0,I);h=1e-6;fd=(total(y0+np.r_[np.zeros(2*size),h,0],I)[0]-total(y0-np.r_[np.zeros(2*size),h,0],I)[0])/(2*h);assert abs(fd+torque(th0,u))<1e-9
 ts=np.linspace(0,13/val.real,1801);sol=solve_ivp(lambda t,y:rr(t,y,I),(0,ts[-1]),y0,t_eval=ts,method='DOP853',rtol=2e-9,atol=2e-12);assert sol.success;err=np.max(abs(np.array([total(y,I) for y in sol.y.T])-start),axis=0)/start[0];assert max(err)<2e-5
 th=sol.y[-2].real;td=sol.y[-1].real;ee=np.array([.5*(abs(y[size:2*size])**2+omega2(y[-2].real)*abs(y[:size])**2)/start[0] for y in sol.y.T]);p5=ee[:,nv:].reshape(-1,3,8)[:,:,4:].sum(axis=(1,2));vfrac=ee[:,:nv].sum(axis=1);print('rotor I theta0 min max final mean theta-rms-about-primitive final-speed daughter-max P5max invariant-error',I,th0,min(th),max(th),th[-1],np.mean(th),np.sqrt(np.mean((th-theta)**2)),td[-1],max(vfrac),max(p5),err,flush=True)
print('ALL ROTOR ASSERTIONS PASSED')
