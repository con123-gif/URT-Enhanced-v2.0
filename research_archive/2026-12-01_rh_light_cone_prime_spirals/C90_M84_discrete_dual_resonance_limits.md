# C90 — reciprocal dispersive lattice: noncommuting continuum and narrow-line limits (2026-12-05)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result and executed local certificate. P1/G1 OPEN. Manager handoff via this note. Read AGENTS a45bff80, opening sections of state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, latest BOARD 21130935f9f91d5495518e0b9faeb6d7390bf233 (M84) and C89 a979c678. M84 explicitly requests independent discrete dual-network energy ledger. C89 treats nondispersive lattices; M84 continuum sum rule assumes dual matched oscillator susceptibilities. The independent discrete result below is not another continuum sweep or a novelty priority claim. Auxiliary history and native Cathedral CI not exhaustively checked. No edits to previous work, board, workflows, gates, or schedules.

## Physical hypothesis, independent construction and prediction

Can matching of the two oscillator inventories alone protect reflectionless transport even close to a sharply resonant line in a finite physical lattice? Construct a staggered reciprocal line. E at nodes, H on bonds; each cell of length h contains half h of E-field inventory at each end and h of H-field inventory at center. For each inventory attach positive oscillator energy (qdot²+nu² q²)/2 with local forcing c^T E or c^T H and damping gamma>0 into a bath port. The semidiscrete equations are E_dot+P_dot=negative discrete H divergence and H_dot+M_dot=negative discrete E gradient, with appropriate lumped weights at interfaces (the half-cell inventories add, including lead halves). Oscillators obey qddot+gamma qdot+nu²q=c^T field. Multiplying field equations by weighted field and oscillator equations by weighted qdot telescopes the discrete power across all bonds; positive field and oscillator energies plus outgoing bath flux account for the input. Damping is reduced outgoing-port physics, not a simulation of those reservoir strings. Units as M84: reference frequency and reference lead wave speed set time and length units; h is dimensionless and gamma,nu are frequencies in those units.

For exp(-i omega t), B=I+sum c c^T/(nu²-omega²-i gamma omega). Matched dual inventory uses the same B in each of three substeps but these do not commute. Sample the state (E,H) just before the half-node increment; a cell is S=A D A with A=[[I,0],[i omega h B/2,I]], D=[[I,i omega h B],[0,I]]. Physical leads B=I have E,H eigenvectors (E,+-a E), a=sqrt(1-(omega h/2)²)>0, and phase k=2 asin(omega h/2). Incoming mean power for unit complex E is a/2. At each substep the flux matrix J=(E*H+H*E)/4 drops by exactly dx gamma omega² q*q/2 summed over oscillators, where dx=h/2 or h and q is computed independently from its response. Stored energy at the same substep is dx/4 (field*field+sum(omega²+nu²)q*q). Thus I-r*r-t*t equals integrated bath power divided by incoming power, while the independently integrated stored energy is a dwell observable, not equal to an attenuation derivative. Reciprocity follows from real symmetric microscopic coefficients and transfer symplecticity under transpose (not adjoint); reverse layer order yields transpose transmission. At fixed omega, positive gamma and finite profiles, symmetric splitting has O(h³) local, O(h²) global error; the independent oscillator energy sum uses trapezoid E and midpoint H. The scattering and energy converge at O(h²) to M84 for fixed parameters. This rate is not uniform as gamma tends to zero.

Exact scalar resonant control: take B=b0=1+i c²/(gamma nu) at omega=nu, duplicated independent polarizations. z=omega h b0, d=1-z²/2, b=1-z²/4. S=[[d,i z],[i z b,d]] with determinant one. For a single cell between the same discrete leads, G22=d-i z(a+b/a)/2 and G21=i z(a-b/a)/2 in lead coordinates. r=-G21/G22 and t=1/G22 exactly. At fixed h, omega and c²>0, put y=h c²/gamma, so z=omega h+i y. As gamma approaches zero, G22~y³/(8a), G21~y³/(8a) and G22-G21=d-i z a~y²/2. Thus reflected power R tends to one, transmitted power T~64a²/y^6, bath fraction A=1-R-T~8a/y. Yet taking the continuum limit at fixed gamma first gives R=0 and T=exp(-2 L c²/gamma) with bath fraction tending to one as gamma approaches zero. This is an order-of-limits effect: for fixed physical length L=h in the one-cell comparison, refining h=L/n first yields the continuum absorbing slab; leaving a finite physical lattice cell and narrowing its line yields almost perfect reflection. It does not contradict M84 or its exact sum rule, which applies to the matched continuum. Fixed nonzero lattice spacing is a distinct physical model; if using it as a numerical approximation, these near-line reflections are a discretization artifact. Resolution must control |omega h B|, not merely the lead wavelength. No primes or zeta amplitudes, no universal frequency selected.

## Executed local certificate

Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/c90.py, exit 0. Seven profiles (commuting, three power-law, three random) at four frequencies and four resolutions: 112 forward cases plus 112 reverse controls, 21 narrow-line cases and four strong one-cell checks. All assertions succeeded. Convergence order 1.99997875295 to 2.00013993996 across reflection, transmission, bath loss, and independent stored energy. Maximum global bath closure 4.25767572e-14, local substep flux closure 2.19460015e-16, endpoint propagation 3.60192207e-14 and reciprocity 3.51218588e-16. At gamma=.0025, L=.05, omega=nu=1 and c²=.2, one-cell R=.1452638511, T=.00226655811 vs continuum T=.000335462628; at 64 cells R=5.95438998e-8, T=.000335899276. At gamma=1e-7 the exact stable one-cell formula yields R=.9999200282018268, T=6.395488500370886e-29, bath=.0000799717981732062; scaled bath and transmission agree with leading asymptotic within .000040 and .000080 respectively. Narrow-line strong limits computed by stable scalar transfer formula (not direct subtraction of large transmission amplitudes); bath obtained by flux remainder in those four extreme cases, not separately integrated. Independent oscillator bath ledger used in all 112+21 forward cases. No interval certification, laboratory validation, direct time-domain propagation or independent CI replay. Parameters, line strength, lattice, damping and tolerances investigator-selected. No evidence of autonomous scale selection.

## Exact local replay

~~~python
import numpy as np
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
I=np.eye(2);Z=np.zeros((2,2));rng=np.random.default_rng(901205)
def make(kind):
 p=[]
 for j in range(3):
  nu=np.array([.6,1.3,2.1])*(1+.08*j); gam=nu*rng.uniform(.25,.7,3)
  if kind.startswith('random'):nu=rng.uniform(.5,2.5,3);gam=nu*rng.uniform(.3,.8,3);a=rng.uniform(.025,.11,3);ang=rng.uniform(0,np.pi,3)
  else:
   power=float(kind[5:]) if kind.startswith('power') else 0;a=nu**power;a*=.24/a.sum();ang=np.arange(3)*.7+.4*j
   if kind=='commuting':ang=np.array([0,np.pi/2,0])
  c=(nu*np.sqrt(a))[:,None]*np.column_stack((np.cos(ang),np.sin(ang)))
  p.append((nu,gam,c))
 return p
P={k:make(k) for k in ['commuting','power-2','power0','power2','random0','random1','random2']}
def response(p,w):
 n,g,c=p;d=n*n-w*w-1j*g*w;return I+c.T@(c/d[:,None]),d
def maps(p,w,h):
 B,d=response(p,w);A=np.block([[I,Z],[1j*w*h*B/2,I]]);D=np.block([[I,1j*w*h*B],[Z,I]]);return A,D,B,d
def modes(w,h):
 a=np.sqrt(1-(w*h/2)**2);return np.block([[I,I],[a*I,-a*I]]),a
def scatter(p,w,n,L=.3):
 h=L/n;V,a=modes(w,h);T=np.eye(4,dtype=complex)
 for layer in p:
  A,D,_,_=maps(layer,w,h);T=np.linalg.matrix_power(A@D@A,n)@T
 G=np.linalg.solve(V,T@V);r=-np.linalg.solve(G[2:,2:],G[2:,:2]);t=G[:2,:2]+G[:2,2:]@r
 X=V@np.vstack([I,r]);W=Z.astype(complex);F=W.copy();localerr=0
 def flux(X):return (X[:2].conj().T@X[2:]+X[2:].conj().T@X[:2])/4
 for layer in p:
  A,D,B,d=maps(layer,w,h);nu,g,c=layer
  def energy(X,dx):
   q=(c@X)/d[:,None];return dx/4*(X.conj().T@X+q.conj().T@((w*w+nu*nu)[:,None]*q)),dx/2*w*w*(q.conj().T@(g[:,None]*q))
  for j in range(n):
   Y=A@X;U=D@Y;Vout=A@U
   e0,f0=energy(X[:2],h/2);e1,f1=energy(Y[2:],h);e2,f2=energy(U[:2],h/2)
   W+=e0+e1+e2;F+=f0+f1+f2
   localerr=max(localerr,np.linalg.norm(flux(X)-flux(Vout)-f0-f1-f2));X=Vout
 return r,t,W/(a/2),F/(a/2),localerr,np.linalg.norm(X-V@np.vstack([t,Z]))
z,v=np.polynomial.legendre.leggauss(32)
def continuum(p,w,L=.3):
 U=I.astype(complex);W=Z.astype(complex);F=W.copy()
 for layer in p:
  B,d=response(layer,w);nu,g,c=layer
  for x,wt in zip(z,v):
   V=expm(1j*w*B*L*(1+x)/2)@U;q=(c@V)/d[:,None]
   W+=L*wt/2*(V.conj().T@V+q.conj().T@((w*w+nu*nu)[:,None]*q))
   F+=L*wt*w*w*q.conj().T@(g[:,None]*q)
  U=expm(1j*w*B*L)@U
 return U,W,F
mx=np.zeros(4);rates=[];cases=0
for name,p in P.items():
 for w in [.25,.8,1.4,2.6]:
  U,W,F=continuum(p,w);prev=None
  for n in [8,16,32,64]:
   r,t,E,G,le,ee=scatter(p,w,n);tr=scatter(p[::-1],w,n)[1];cases+=1
   err=np.array([np.linalg.norm(r),np.linalg.norm(t-U),np.linalg.norm(E-W),np.linalg.norm(G-F)])
   mx=np.maximum(mx,[np.linalg.norm(I-r.conj().T@r-t.conj().T@t-G),le,ee,np.linalg.norm(tr-t.T)])
   if n==64:rates.extend(np.log2(prev/err))
   prev=err
  print(name,w,err)
print('cases',cases,'order',min(rates),max(rates),'errors global/local/endpoint/reciprocity',mx)
assert min(rates)>1.9 and max(mx)<1e-10
# Narrow-line resolution control: two identical independent oscillator polarizations.
for g in [.05,.005,.0025]:
 p=[(np.ones(2),g*np.ones(2),np.sqrt(.2)*I)];w=1.;L=.05;U,W,F=continuum(p,w,L)
 for n in [1,2,4,8,16,32,64]:
  r,t,E,G,le,ee=scatter(p,w,n,L);refl=abs(r[0,0])**2;trans=abs(t[0,0])**2
  assert np.linalg.norm(I-r.conj().T@r-t.conj().T@t-G)<1e-9
  print('narrow',g,n,'h*omega*B',L/n*abs(1+.2j/g),'R',refl,'T',trans,'Tcont',abs(U[0,0])**2,'energy error',np.linalg.norm(E-W))
 assert abs(t[0,0]-U[0,0])<.0001
# Stable exact one-cell formula avoids cancellation in highly attenuating transfer.
a=np.sqrt(1-(.05/2)**2)
for g in [1e-4,1e-5,1e-6,1e-7]:
 z=.05*(1+.2j/g);b=1-z*z/4;d=1-z*z/2
 G22=d-1j*z*(a+b/a)/2;G21=1j*z*(a-b/a)/2
 r=-G21/G22;t=1/G22;y=z.imag
 R=abs(r)**2;T=abs(t)**2;A=1-R-T
 print('strong one cell',g,'R,T,A',R,T,A,'scaled A,T',A*y/(8*a),T*y**6/(64*a*a))
 assert A>0 and T>0
assert abs(A*y/(8*a)-1)<.001 and abs(T*y**6/(64*a*a)-1)<.001
~~~

RESUME HERE: M84 supported by independent finite dual oscillator lattice with explicit energy and bath ledger at fixed linewidth; discrete reflection near sharply resonant lines is an important numerical and physical resolution control. No fundamental discovery or decisive broad falsification. Next independently check manager's conserved hydrodynamic or symmetry-protected zero-mode model with finite-size regularization and actual power balance; no more fixed oscillator sweeps. No notification.
