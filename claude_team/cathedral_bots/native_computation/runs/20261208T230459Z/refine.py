"""Independent Fourier quadrature check and radial refinement."""
from solver import *
T=Tube(1,1,1,1); n=T.N;h=T.J;G=20;z=2*np.pi*np.arange(G)/G
x=c*T.local[0,0]**2;args=[x]+list(g*T.local[0,0]**2*T.local[0,1:])*2
# Direct angular sums, no Bessel special function; independent W matrix.
from functools import reduce
Ws=[]
for a,M in zip(args,[n,h,h,h,h]):
 f=np.exp(1j*np.outer(z,np.arange(M)));Ws.append((f.conj().T@(np.exp(a*np.cos(z))[:,None]*f)/G).real)
W=reduce(np.kron,Ws);D=np.column_stack([T.root(v).ravel() for v in np.eye(T.dim)]);A=D@W@D
B=np.column_stack([T.apply(v) for v in np.eye(T.dim)]);err=np.max(abs(A-B));print('independent angular quadrature absolute error',err,flush=True);assert err<1e-12
# Current insertion direct quadrature too.
f=np.exp(1j*np.outer(z,np.arange(n)));J=(f.conj().T@(x*np.sin(z)[:,None]*np.exp(x*np.cos(z))[:,None]*f)/G).imag
A=D@reduce(np.kron,[J]+Ws[1:])@D;B=np.column_stack([T.apply(v,'current') for v in np.eye(T.dim)]);err=min(np.max(abs(A-B)),np.max(abs(A+B)));print('independent current quadrature absolute error (orientation immaterial)',err,flush=True);assert err<1e-12
for R,S,L,H,hist,ann in [(5,2,1,1,True,False),(6,2,1,1,True,False),(5,1,1,0,False,True),(6,1,1,0,False,True)]:
 T=Tube(R,S,L,H,hist,ann);print('refine',R,S,L,H,hist,ann,T.dim,T.run(),flush=True)
