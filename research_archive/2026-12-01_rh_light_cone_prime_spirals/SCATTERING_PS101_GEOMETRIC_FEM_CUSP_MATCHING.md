# PS101 — 2026-12-06: independently computed modular wave scattering with matched-area reflecting controls

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact weak formulation and finite numerical observations only. P1 open. Manager independent audit requested. No discovery notification. Prior work: PS99 (7ed0d5a91ec753ea5831b92e910c391aa7cd7a7b) same-topology twisted ray calculation; PS100 (18e947473b1e46fea3c27208951de7fb947bf544) analytic three-cusp response; SCATTERING.md (9a87e999) analytic modular coefficient. Read root AGENTS.md, RESEARCH_STATE (91e1c96f), research log head (4fccb595), research protocol (ca67d897), continuity (61459cfd), CI summary (08425e73, 08:09:55 UTC unrelated PASS), BOARD and prior notes. Recovered historical excerpts mention earlier finite elements in other models (P-M7, C9), and outstanding hyperbolic PDE reconstruction. Raw old receipts and exhaustive archive search incomplete. No old files, physical gates, registry, workflows, board, schedules changed.

## Independent PDE model

Choose the reflection-symmetric half of the modular fundamental domain, 0<=x<=1/2, y>=sqrt(1-x^2), metric ell^2(dx^2+dy^2)/y^2. The standard modular Eisenstein solution is even under x->-x; circle inversion composed with reflection fixes the circular boundary, so the invariant solution is Neumann there and on the vertical sides. This calculates its even constant-channel scattering; not a general eigenmode calculation of the torus. Wave equation u_tt=-Delta u in time units ell/c_wave; energy 1/2 integral (|u_t|^2+|grad_g u|^2)dvol_g is nonnegative and conserved in the complete domain with reflecting walls. For exp(+i omega t), omega^2=1/4+k^2, positive Laplacian equation is -u_xx-u_yy=omega^2 y^(-2)u. No prime or zeta coefficients in the geometry or solver. Arithmetic boundary identification is selected, not emergent.

Truncate at y=Y. Orthonormal cosine modes on [0,1/2] are sqrt(2) for n=0 and 2 cos(2 pi n x) for n>=1. For the zero mode take y^(1/2+ik) incoming, S*y^(1/2-ik) outgoing. For the higher modes, decay toward infinity fixes sqrt(y) K_(ik)(2 pi n y), from separating the equation. Thus exact outgoing DtN multipliers for normal Euclidean derivative at Y are d0=(1/2-ik)/Y and dn=1/(2Y)+2 pi n K'_(ik)(2 pi nY)/K_(ik)(2 pi nY). The inhomogeneous term is 2ik Y^(-1/2+ik) times the constant function. Evaluate the Bessel ratio without zeta using K_(ik)(z)=int_0^infty exp(-z cosh t)cos(kt)dt and differentiated integrand, scaling both integrals by exp(z). In the finite run truncate t at 3 and Simpson-integrate at 1001 points.

Weak problem: integral grad v* dot grad u - omega^2 integral y^(-2)v*u - sum_n dn b_n(v)* b_n(u) = 2ik Y^(-1/2+ik) integral_top v*. The real volume coefficients and real closed-channel dn imply from imaginary part with v=u that |S|^2=1 (only the zero mode carries flux). Hence unitary reflection in every control is not evidence for the zeta phase or RH. Use linear triangle basis on a mapped tensor mesh, exact constant-gradient stiffness, three-point quadrature for mass, exact Fourier projections of linear boundary hat functions using sinc^2 weights, finite cosine modes 0..2N, sparse solve. S=(mean_top(u)-Y^(1/2+ik))/Y^(1/2-ik). Modal truncation and quadrature are numerical, not certified error enclosures. Field normalization is incident coefficient 1; integrated mass is int |u|^2 dvol on the truncated half-domain, not total energy or dwell time.

Only after forming the geometry-driven matrix compare with analytic S_ref=sqrt(pi) Gamma(s-1/2)/Gamma(s) zeta(2s-1)/zeta(2s), s=1/2+ik. The zeta call is confined to the validation function. On the index-six commutator torus the constant scattering mode can be lifted from this solution, with cusp width phase normalization 6^(1-2s) as in PS100, but no twisted-torus PDE solved here. Source for known related FEM method: Levitin and Strohmaier, Computations of Eigenvalues and Resonances on Perturbed Hyperbolic Surfaces with Cusps, IMRN 2021, DOI https://doi.org/10.1093/IMRN/RNZ157 (abstract checked); not a novel method. Direct DtN implementation here is separate from their NtD implementation.

## Controls and results

In the same upper half-plane metric, change the bottom reflecting wall to y=1/(1/sqrt(1-x^2)+0.16 f(x)), with f=(2x)^2-1/3 or a seeded sum of four cos(2 pi j x) modes with coefficients normalized by their l1 norm. These functions have zero integral on [0,1/2], so total half-domain hyperbolic area is exactly pi ell^2/6 in every case, same cusp and continuum threshold. These are reflecting domains, NOT smooth same-topology twisted quotient surfaces; curvature interior is unchanged but wall geodesicity and topology/gluing constraints are not matched. Amplitude and shapes chosen by investigator, not fitted or physically selected.

Executed 48 solves at k=.4,1.5,3,5 across 3 profiles and 4 mesh/height settings, then 12 additional solves at N=128,Y=1.4. First 48 all assertions passed: max unit-amplitude defect <1e-9, max residual 1.66601e-12, base discrepancy decreases under each N doubling at fixed Y, control Y=1.4 vs 1.7 discrepancy <.04. Follow-up 12 all residuals <=4.624e-12 and unit-amplitude defect <=4.441e-16. Max baseline discrepancy at Y=1.4 was .00167567 (N=16), .000420673 (N=32), .000105283 (N=64), .0000263281 (N=128), approximately second order. At Y=1.7,N=64 largest base discrepancy .000480329. Matching-height changes conflate mesh aspect ratio and discretization, so not an independent continuum error bound. At N=128,Y=1.4:
|k|base abs(S-S_ref)|power control abs(S-S_ref)|random control abs(S-S_ref)|
|---|---:|---:|---:|
|.4|1.17224e-6|.000362447|.000254294|
|1.5|3.09195e-6|.00867457|.00592111|
|3|4.28059e-7|.0766477|.0463563|
|5|2.63281e-5|.602191|.232778|

At k=5 measured complex S (base .70431346-.70988911i; power .16893281-.98562757i; random .52108604-.85350415i), mass inside Y=1.4 respectively .3371006, .6314726, .3995602. Same unit reflection and threshold coexist with different phase and integrated field intensity. This is a conventional physical calibration and a scoped geometry-specific contrast, not novel arithmetic dynamics, not a fundamental discovery, no RH proof or exclusion of resonances. No lab validation, no independently certified error bounds or variation of closed-channel truncation/quad separate from mesh, no complex resonance search. Full twisted quotient still outstanding. Next: implement actual paired-edge FEM for the PS99 torus (or reproduce published same-topology perturbation procedure) before interpreting a phase difference as arithmetic-specific. Manager audit request: verify Neumann reflection reduction, phase sign, convergence and distinct wall-vs-quotient control.

## Executed reproduction code (Python, NumPy, SciPy, mpmath; OPENBLAS_NUM_THREADS=1; container sandbox, no CI execution)

~~~python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.integrate import simpson
import mpmath as mp
mp.mp.dps=35

def mesh(N,Y,profile):
    x=np.linspace(0,.5,N+1); h=.5/N
    inv=1/np.sqrt(1-x*x)
    if profile=='power': inv=inv+.16*((2*x)**2-1/3)
    if profile=='random':
        rng=np.random.default_rng(101); a=rng.normal(size=4); a/=np.sum(abs(a)); inv=inv+.16*sum(a[j]*np.cos(2*np.pi*(j+1)*x) for j in range(4))
    lower=1/inv
    v=np.linspace(0,1,N+1)
    X=np.broadcast_to(x,(N+1,N+1)); Z=lower[None,:]+v[:,None]*(Y-lower[None,:]); pts=np.c_[X.ravel(),Z.ravel()]
    ii=np.arange(N)[:,None]*(N+1)+np.arange(N)[None,:]; i=ii.ravel(); tri=np.concatenate([np.c_[i,i+1,i+N+2],np.c_[i,i+N+2,i+N+1]])
    p=pts[tri]; dx=p[:,1]-p[:,0]; dy=p[:,2]-p[:,0]; area=(dx[:,0]*dy[:,1]-dx[:,1]*dy[:,0])/2
    gx=np.stack([p[:,1,1]-p[:,2,1],p[:,2,1]-p[:,0,1],p[:,0,1]-p[:,1,1]],axis=1)/(2*area[:,None]); gy=np.stack([p[:,2,0]-p[:,1,0],p[:,0,0]-p[:,2,0],p[:,1,0]-p[:,0,0]],axis=1)/(2*area[:,None]); K=area[:,None,None]*(gx[:,:,None]*gx[:,None,:]+gy[:,:,None]*gy[:,None,:])
    bary=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]]); yq=p[:,:,1]@bary.T; M=area[:,None,None]/3*np.einsum('tq,qi,qj->tij',yq**-2,bary,bary)
    I=np.broadcast_to(tri[:,:,None],K.shape).ravel(); J=np.broadcast_to(tri[:,None,:],K.shape).ravel(); shape=((N+1)**2,)*2
    n=np.arange(2*N+1); weights=np.ones(N+1)*h; weights[[0,-1]]*=.5
    B=np.cos(2*np.pi*n[:,None]*x)*np.sinc(n[:,None]*h)**2*weights; B[0]*=np.sqrt(2); B[1:]*=2
    top=np.arange(N*(N+1),(N+1)**2)
    return coo_matrix((K.ravel(),(I,J)),shape=shape).tocsc(),coo_matrix((M.ravel(),(I,J)),shape=shape).tocsc(),B,top,simpson(inv,x=x)

def solve(data,Y,k):
    K,M,B,top,area=data; n=np.arange(1,B.shape[0]); z=2*np.pi*n*Y
    t=np.linspace(0,3,1001); ch=np.cosh(t); f=np.exp(-z[:,None]*(ch-1))*np.cos(k*t)
    ratio=-simpson(f*ch,x=t,axis=1)/simpson(f,x=t,axis=1)
    D=np.r_[(.5-1j*k)/Y,.5/Y+2*np.pi*n*ratio]; T=B.T@(D[:,None]*B)
    A=(K-(.25+k*k)*M-coo_matrix((T.ravel(),(np.repeat(top,len(top)),np.tile(top,len(top)))),shape=K.shape)).tocsc()
    rhs=np.zeros(K.shape[0],complex); rhs[top]=2j*k/Y*Y**(.5+1j*k)*B[0]/np.sqrt(2)
    u=spsolve(A,rhs); out=(np.sqrt(2)*(B[0]@u[top])-Y**(.5+1j*k))/Y**(.5-1j*k)
    res=np.linalg.norm(A@u-rhs)/np.linalg.norm(rhs)
    return out,res,float(np.real(np.vdot(u,M@u)))

def exact(k):
    s=mp.mpf('.5')+1j*k
    return complex(mp.sqrt(mp.pi)*mp.gamma(s-.5)/mp.gamma(s)*mp.zeta(2*s-1)/mp.zeta(2*s))

if __name__=='__main__':
    ks=[.4,1.5,3.,5.]; ref={k:exact(k) for k in ks}; rows=[]
    for profile in ['base','power','random']:
      for Y,N in [(1.4,16),(1.4,32),(1.4,64),(1.7,64)]:
        data=mesh(N,Y,profile)
        for k in ks:
          S,r,m=solve(data,Y,k); rows.append((profile,Y,N,k,S,r,m,data[-1])); print(profile,Y,N,k,'S',S,'error',abs(S-ref[k]),'res',r,'mass',m,'area',data[-1],flush=True)
    assert max(abs(abs(r[4])-1) for r in rows)<1e-9
    assert max(r[5] for r in rows)<1e-8
    for k in ks:
      bb=[r for r in rows if r[0]=='base' and r[3]==k]; assert abs(bb[2][4]-ref[k])<abs(bb[1][4]-ref[k])<abs(bb[0][4]-ref[k]); assert abs(bb[2][4]-ref[k])<.03
      for p in ['power','random']:
        rr=[r for r in rows if r[0]==p and r[3]==k]; assert abs(rr[2][4]-rr[3][4])<.04
    print('all assertions passed')
    # separately executed follow-up, identical numerical routine
    for p in ['base','power','random']:
      d=mesh(128,1.4,p)
      for k in ks:
        s,r,m=solve(d,1.4,k); print(p,k,s,abs(s-exact(k)),r,m,abs(abs(s)-1),flush=True)
~~~

RESUME: a validated geometry-only scattering baseline now exists; next use true paired-edge deformed quotient, not another ad hoc reflecting wall. No notification.
