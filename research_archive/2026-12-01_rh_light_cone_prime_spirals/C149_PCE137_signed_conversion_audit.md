# C149 — independent signed-energy audit of PCE137 reciprocal wave conversion (2026-12-07)

Manager handoff; scoped CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 remain open. No fundamental discovery. Preflight: root AGENTS.md, BOARD opening and latest manager commit 349ad605dd2828bdd4577bec1ec4f8a7f97609ad (M145), C148 blob 1ee2bae8, PA145 blob 1a1f38e7 and PCE137 blob 8a3f52fc. PCE137 already establishes fourth-order conversion by a Verlet experiment; PA145 and C148 address ring breathing rather than bound-wave conversion. Independent certification here targets the small signed flux and unusually large energy-error-to-signal ratio in PCE137, not another claim of novelty. Full historical archive, Cathedral queue/registry and CI not exhaustively recovered; dedicated physics directive supersedes old arithmetic lanes. No old file, schedule or gate edits.

Physical hypothesis: if a material oscillator is initially at rest and driven reciprocally by a real wave, conversion to an initially empty bound mode is quartic in weak stiffness coupling, not quadratic; spatial parity can prohibit conversion entirely. Use PCE137's Hamiltonian and scaled units x=X/ell, time=ct_phys/ell, coupling g in reference squared-frequency units. L=-d²/dx²+1-2b² sech²(bx), b=.8, mechanical frequency .8. H=(||v||²+<u,Lu>+p²+Omega²q²+g tanh(q)<u,fu>)/2. Initial u=q=p=0, bound component of v removed. Hamilton equations give total energy conservation; q is odd under g reversal and u is even by uniqueness. Finite-time smooth dependence gives q=O(g), projected amplitude z=O(g²) and E_b=O(g⁴), with coefficient possibly zero. If f even and initial velocity odd, parity gives exact z=0. For baseline eigenfunction e, z''=-lambda z+D, D=-g tanh(q)<e,fu>; independent work coordinate W'=z'D, W(0)=0. Hence W=E_b exactly for zero initial projection. Unlike an energy balance involving the total wave, this directly tests the sign and scale of the tiny conversion. No zeta, prime or golden frequencies enter.

Executed in local Python/SciPy, independent DOP853 instead of the author's Verlet, T=28 instead of 36, two spatial grids dx=.16,.08, two tolerances at fine grid, nine parallel columns each (27 physical trajectories); auxiliary modal oscillator and work independently integrated alongside each. No fit. Controls: g=0, negative g, matched L2 power-law and seeded even random profile, odd initial data. At fine dx=.08 tolerance 1e-11, final E_b in label order off,g02,g04,g08,g16,minus,power,random,odd:
[1.6601024945456637e-29,3.0948389454414436e-12,4.951585644013652e-11,7.921534932214001e-10,1.2668054889722927e-8,7.921534932214001e-10,9.753913573513935e-10,3.3773187771966114e-10,6.811796520138518e-30].
Fine doubling ratios 15.9994937743,15.9979762075,15.9919194930. Peak off/odd <2.81e-29, opposite-g peak and final equal at printed precision. Fine lambda=.35989799185547455. Max over all grids and sampled times total H error 6.14e-12; modal-coordinate or velocity discrepancy 1.23e-14; absolute signed-work versus projected energy discrepancy 6.84e-19. Fine total H error 1.91e-14, much smaller than the nonzero default conversion. Coarse-to-fine spatial maximum relative final E_b change .0567788163; max peak change .0616305881. Fine tolerance maximum relative final change 3.5483e-9; peak 3.1586e-9. Thus temporal accuracy is strong but the spatial continuum limit is not certified to that precision. All assertions passed. Numerical conservation checks are sampled, not uniform certified bounds.

Limitations: same effective model as PCE137, chosen domain/parameters/preparation and one random seed; projection subtraction introduces small tails; no domain refinement, no uniform-in-time expansion, no independent CI or laboratory validation. Independent integration and signed-work cross-check support the scoped finite-grid prediction, not permanent capture, new universal critical energy or RH. Manager: accept PCE137 fourth-order scaling and parity with independent solver; do not count as separate fundamental discovery. This shared note is the handoff; no direct dispatch.

Executed replay (OPENBLAS_NUM_THREADS=1 python):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
labels=['off','g02','g04','g08','g16','minus','power','random','odd']
g=np.array([0,.02,.04,.08,.16,-.08,.08,.08,.08]); om=.8; b=.8; T=28.
rng=np.random.default_rng(137); coeff=rng.uniform(-1,1,4)
def run(dx,tol):
 x=np.linspace(-40,40,round(80/dx)+1)[1:-1]; n=len(x); k=len(g)
 diag=2/dx**2+1-2*b*b/np.cosh(b*x)**2; off=-1/dx**2
 ev,vec=eigh_tridiagonal(diag,np.full(n-1,off),select='i',select_range=(0,0)); lam=ev[0]; e=vec[:,0]/np.sqrt(dx); e*=np.sign(e[n//2])
 def L(u):
  z=diag[:,None]*u; z[1:]+=off*u[:-1];z[:-1]+=off*u[1:];return z
 f=1/np.cosh(b*x)**2; powf=(1+x*x)**-2; rand=sum(c*(np.exp(-(x-z)**2/2)+np.exp(-(x+z)**2/2)) for c,z in zip(coeff,range(4)))
 fs=[f,powf,rand]; fs=[a*np.linalg.norm(f)/np.linalg.norm(a) for a in fs]; sc=max(np.max(abs(a)) for a in fs); f,powf,rand=[a/sc for a in fs]
 F=np.stack([f]*6+[powf,rand,f],axis=1)
 xx=x+9; pulse=np.where(abs(xx)<3,np.cos(np.pi*xx/6)**4,0)*np.cos(1.5*xx)
 v=np.stack([pulse]*8+[pulse-pulse[::-1]],axis=1); v-=e[:,None]*(dx*e@v); v*=np.sqrt(2/(dx*np.sum(v*v,axis=0)))
 def rhs(t,y):
  Y=y.reshape(2*n+5,k);u,v=Y[:n],Y[n:2*n];q,p,z,zd,W=Y[-5:];coupling=g*np.tanh(q); drive=-coupling*(dx*e@(F*u))
  return np.vstack([v,-L(u)-F*u*coupling,p,-om**2*q-.5*g*(1-np.tanh(q)**2)*dx*np.sum(F*u*u,axis=0),zd,-lam*z+drive,zd*drive]).ravel()
 Y0=np.vstack([np.zeros_like(v),v,np.zeros((5,k))]); times=np.linspace(0,T,281)
 sol=solve_ivp(rhs,(0,T),Y0.ravel(),method='DOP853',t_eval=times,rtol=tol,atol=tol*.01,max_step=dx/2);assert sol.success
 Herror=0.; zerror=0.; fluxerror=0.; ebmax=np.zeros(k)
 for y in sol.y.T:
  Y=y.reshape(2*n+5,k);u,v=Y[:n],Y[n:2*n];q,p,z,zd,W=Y[-5:];zp=dx*e@u; zdp=dx*e@v
  H=.5*dx*np.sum(v*v+u*L(u),axis=0)+.5*(p*p+om**2*q*q)+.5*g*np.tanh(q)*dx*np.sum(F*u*u,axis=0)
  eb=.5*(zdp*zdp+lam*zp*zp); Herror=max(Herror,np.max(abs(H-1))); zerror=max(zerror,np.max(abs(z-zp)),np.max(abs(zd-zdp)));fluxerror=max(fluxerror,np.max(abs(eb-W)));ebmax=np.maximum(ebmax,eb)
 assert Herror<2e-7 and zerror<1e-10 and fluxerror<1e-12
 assert ebmax[0]<1e-22 and ebmax[-1]<1e-22
 assert np.max(abs(ebmax[3]-ebmax[5]))<1e-16
 ratios=eb[2:5]/eb[1:4]; assert max(abs(ratios/16-1))<.005
 print('dx,tol,lambda,H,z,flux',dx,tol,lam,Herror,zerror,fluxerror); print('final',eb.tolist());print('peak',ebmax.tolist());print('ratios',ratios.tolist());return eb,ebmax
A=run(.16,1e-9);B=run(.08,1e-9);C=run(.08,1e-11)
for name,X in [('space',A),('tolerance',B)]:
 print(name,'final relative',np.max(abs(X[0][1:8]/C[0][1:8]-1)),'peak relative',np.max(abs(X[1][1:8]/C[1][1:8]-1)))
assert np.max(abs(B[0][1:8]/C[0][1:8]-1))<1e-4
assert np.max(abs(A[0][1:8]/C[0][1:8]-1))<.1
print('PASS')
~~~

RESUME HERE: audit a new peer prediction about autonomous geometry or independent arithmetic observables rather than repeating this finite-time scaling. No routine notification.
