import sys,subprocess
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
src=sys.argv[1]
assert subprocess.check_output(['git','hash-object',src],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s=open(src).read().split('# The same 64 histories')[0]
s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta=')))
d={};exec(compile(s,src,'exec'),d)
N=d['N'];r=d['r'];pi=np.pi
# Actual exact source-dark face, edge and history complement; vertex dark space must be K-invariant.
K=d['Cbridge'].copy(); vi=[]; ei=[]; fi=[]
for name in d['names']:
 g=d['geom'][name];o=g['offset'];v,e,f=g['V'],g['E'],g['F'];a,b,c=np.arange(o,o+v),np.arange(o+v,o+v+e),np.arange(o+v+e,o+v+e+f)
 vi.extend(a);ei.extend(b);fi.extend(c)
 for idx,M in [(a,g['b1']@g['b1'].T),(b,g['b2']@g['b2'].T),(c,g['b2'].T@g['b2'])]: K[np.ix_(idx,idx)]+=M
V=K[np.ix_(vi,vi)]; F=K[np.ix_(fi,fi)]; E=K[np.ix_(ei,ei)]
# Krylov closure of the eight vertex source directions, its orthogonal complement is exactly dynamically dark.
B=d['Plinear'].T
for k in range(50):
 u,sv,_=np.linalg.svd(np.column_stack([B,V@B]),full_matrices=False);C=u[:,sv>1e-9]
 if C.shape[1]==B.shape[1]:break
 B=C
u,sv,_=np.linalg.svd(B,full_matrices=True); U=u[:,B.shape[1]:]
assert np.linalg.norm(d['Plinear']@U)<1e-10
assert np.linalg.norm(B.T@V@U)<1e-10
h=d['Uh'];P=d['Ph']; w,X=eigh(h@h.T); Y=X[:,w<.5]
assert np.linalg.norm(h.T@Y)<1e-10
assert np.linalg.norm(h.T@d['Hbits']@Y)<1e-10
lam1=np.concatenate([eigh(E,eigvals_only=True),eigh(F,eigvals_only=True),eigh(U.T@V@U,eigvals_only=True)])
lam2=eigh(Y.T@d['Hbits']@Y,eigvals_only=True)
for lam in (lam1,lam2):
 assert min(lam)>-1e-9;lam[abs(lam)<1e-9]=0
print('active vertex dimension',B.shape[1],'dark q1,q2',len(lam1),len(lam2),'flat',sum(lam1==0),sum(lam2==0))
# Hidden face icosahedral block: embedding into full face space.
ico=d['geom']['icosahedron']; f0=sum(d['geom'][n]['F'] for n in d['names'][:-1]);
for j in (3,5):
 p=np.zeros_like(F); p[f0:f0+20,f0:f0+20]=d['P'+str(j)]
 # orientation convention original faces? P_s based on unsigned adjacency; outward faces in native build.
 print('face projector',j,'residual',np.linalg.norm(F@p-j*p))
 assert np.linalg.norm(F@p-j*p)<1e-9

def modes(lam,q,flux):
 t=(2*pi*np.arange(N)-q*flux)/N
 w=np.sqrt(lam[:,None]+2*r*r*(1-np.cos(t)))
 # d(w^2)/dPhi and second derivative
 f=-2*r*r*q/N*np.sin(t); g=2*r*r*(q/N)**2*np.cos(t)
 return w,f/(2*w),g/(2*w)-f*f/(4*w**3),g/(2*w)

def metrics(flux,nu):
 energy=curvature=dia=chi=inertia=metric=0.
 for lam,q in [(lam1,1),(lam2,2)]:
  w,wp,wpp,dd=modes(lam,q,flux);gap=2*w
  energy+=w.sum();curvature+=wpp.sum();dia+=np.broadcast_to(dd,w.shape).sum();chi+=(2*gap*wp**2/(gap**2+nu**2)).sum();inertia+=(2*wp**2/(gap*(gap**2+nu**2))).sum();metric+=(wp**2/(4*w*w)).sum()
 return np.array([energy,curvature,dia,chi,inertia,metric])
print('Phi, E, Epp, contact, chi(i nu), M(i nu), metric, face P5 variance fraction')
for flux in [.05,.2,.7,1.4,2.7,3.0,3.4,4.7,5.9]:
 a=metrics(flux,0);b=metrics(flux,.2)
 assert abs(a[1]-(a[2]-a[3]))<1e-9
 assert abs((a[3]-b[3])-.2**2*b[4])<1e-9
 eps=1e-4; fd=(metrics(flux+eps,0)[0]+metrics(flux-eps,0)[0]-2*a[0])/eps**2
 assert abs(fd-a[1])<.005,(fd,a[1])
 w3=modes(np.array([3.]),1,flux)[0];w5=modes(np.array([5.]),1,flux)[0]
 p=(1/w5).sum()/((1/w3).sum()+(1/w5).sum())
 print('%.3f'%flux,*['%.10g'%x for x in a], 'p5=%.10g'%p,'M(.2)=%.10g'%b[4])
# exact soft asymptotic M ~ (#complex flat)/(4*slope*distance^3)
expected=(sum(lam1==0)*N/r+sum(lam2==0)*N/(2*r))/4
for f in [.1,.03,.01,.003]:print('soft',f,metrics(f,0)[4]*f**3,'limit',expected)
assert abs(metrics(.003,0)[4]*.003**3/expected-1)<1e-5
# Independent real oscillator Fock-space check of susceptibility (two real DOF gives factor two).
w,wp,_,_=modes(np.array([0.]),1,.7); w=float(w[0,0]);wp=float(wp[0,0]);n=12
A=np.diag(np.sqrt(np.arange(1,n)),1); x=(A+A.T)/np.sqrt(2*w); O=w*wp*x@x; gaps=np.arange(1,n)*w
for nu in [0,.02,.2,2]:
 val=4*np.sum(gaps*abs(O[1:,0])**2/(gaps**2+nu**2)); target=4*w*wp**2/(4*w*w+nu**2)
 assert abs(val-target)<1e-10
print('Fock spectral test passed')
# Alternate route: exact time-dependent complex oscillator covariance, smooth periodic drive.
# A width of a Gaussian is propagated through classical symplectic equations, no adiabatic approximation.
# compare excess work to first-order excitation amplitude from the native force matrix element.
flux=.7; w0=w; T=2*pi/(2*w0)
for amp in [.02,.01,.005]:
 def ph(t): return flux+amp*(1-np.cos(2*pi*t/T))/2
 def ww(t): return 2*r*r*(1-np.cos(-ph(t)/N))
 def ode(t,a):
  G=np.array([[0,1],[-ww(t),0]])
  M=a.reshape(2,2);return (G@M).ravel()
 S=solve_ivp(ode,[0,T],np.eye(2).ravel(),rtol=1e-11,atol=1e-13).y[:,-1].reshape(2,2)
 cov=S@np.diag([1/(2*w0),w0/2])@S.T
 excess=np.trace(np.diag([w0*w0,1])@cov)-w0 # complex oscillator
 t=np.linspace(0,T,20001); pulse=amp*(1-np.cos(2*pi*t/T))/2
 pred=2*w0*wp**2*abs(np.trapezoid(pulse*np.exp(2j*w0*t),t))**2
 assert abs(np.linalg.det(S)-1)<1e-9 and excess>=0
 print('pulse',amp,'exact work',excess,'linear response',pred,'ratio',excess/pred)
 assert abs(excess/pred-1)<.08
print('all assertions passed')
# Keep all 49 soft complex modes explicitly; integrate only gapped spectators
# locally around zero holonomy. This split is valid only inside a flux chart.
def gapped(flux):
    energy=curv=M=minimum=0.
    minimum=np.inf
    for lam,q in [(lam1,1),(lam2,2)]:
        idx=np.ones((len(lam),N),bool);idx[lam==0,0]=False
        # manually avoid division by zero for omitted modes
        t=(2*pi*np.arange(N)-q*flux)/N
        a=lam[:,None]+4*r*r*np.sin(t/2)**2;a[~idx]=1.
        w=np.sqrt(a);f=-2*r*r*q/N*np.sin(t);g=2*r*r*(q/N)**2*np.cos(t)
        wp=f/(2*w);wpp=g/(2*w)-f*f/(4*w**3)
        energy+=w[idx].sum();curv+=wpp[idx].sum();M+=(wp**2/(4*w**3))[idx].sum();minimum=min(minimum,w[idx].min())
    return energy,curv,M,minimum
print('gapped origin E, curvature, inertia, minimum w',gapped(0))
# Variational product state for local effective Hamiltonian, no bare rotor inertia.
# Constant M=M(0) is the leading local approximation. Exact soft frequencies
# within chart and exact gapped vacuum potential are retained. Dirichlet edges
# are only chart controls, not proposed physical boundary conditions.
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize
E0,C0,M0,gap0=gapped(0)
for L in [pi/4,pi/2,2*pi/3]:
 for n in [301,601]:
    x=np.linspace(-L,L,n+2)[1:-1];dx=x[1]-x[0]
    U=np.array([gapped(t)[0]-E0 for t in x]);w1=4*r*r*np.sin(x/(2*N))**2;w2=4*r*r*np.sin(x/N)**2
    off=np.full(n-1,-1/(2*M0*dx**2));kin=1/(M0*dx**2)
    def evaluate(loga,ret=False):
        a,b=np.exp(loga) # oscillator trial widths (inverse variances)
        p=U+47*w1/(2*a)+2*w2/(2*b)
        ev,vec=eigh_tridiagonal(kin+p,off,select='i',select_range=(0,1))
        prob=vec[:,0]**2
        E=ev[0]+(47*a+2*b)/2
        grad=np.array([47/2*(a-prob@w1/a), (b-prob@w2/b)])
        if ret:return E,a,b,np.sqrt(prob@x**2),ev[1]-ev[0],prob@w1,prob@w2
        return E,grad
    opt=minimize(evaluate,np.log([.05,.1]),jac=True,method='BFGS',tol=1e-9)
    E,a,b,sd,dE,z1,z2=evaluate(opt.x,True)
    assert np.linalg.norm(evaluate(opt.x)[1])<1e-6
    assert abs(a*a/z1-1)<1e-6 and abs(b*b/z2-1)<1e-6
    # Gauge-invariant loop insertion in the chart product state, fixed widths.
    pot=U+47*w1/(2*a)+2*w2/(2*b)
    ev,vec=eigh_tridiagonal(kin+pot,off)
    prob=vec[:,0]**2; odd=np.sin(x)*vec[:,0]
    sus=2*np.sum(abs(vec[:,1:].T@odd)**2/(ev[1:]-ev[0]))
    eps=1e-2
    ee=[eigh_tridiagonal(kin+pot+h*np.sin(x),off,select='i',select_range=(0,0),eigvals_only=True)[0] for h in [-eps,0,eps]]
    assert abs(-(ee[0]+ee[2]-2*ee[1])/eps**2-sus)<1e-5
    face=[]
    for j in [3,5]:
        om=np.sqrt(j+4*r*r*np.sin((2*pi*np.arange(N)[None,:]-x[:,None])/(2*N))**2)
        face.append(4*prob@(1/om).sum(axis=1))
    print('loop cos, odd susceptibility, face readout P5',prob@np.cos(x),sus,face[1]/sum(face))
    # Energy relative to gapped reference, not physical vacuum energy.
    print('local product',L,n,'E,a,b,sdPhi,fluxgap,2spectator_gap',E,a,b,sd,dE,2*min(gapped(t)[3] for t in [-L,0,L]))
print('local variational assertions passed')
