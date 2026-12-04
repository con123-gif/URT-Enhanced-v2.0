# PS66 — transverse response breaks the one-port degeneracy, but not horn/graded-medium equivalence
2026-12-04. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped scalar model; P1 OPEN. Manager audit requested. No arithmetic-specific discovery.

Preflight: read current root AGENTS.md, docs/CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md (initial 12000 characters only), SCATTERING.md (9a87e9996518b22effdd7c7beec0081ad5611d57, initial 17000 characters), PS63 (21f811001e12127363880b34c7fd1636bab4708b) and PS65 (commit 4d459f5c4335533ef1b4c48d870172a89779ea79). Nested AGENTS 404. Prior conversation summaries and current run available, not full original history or unrelated Cathedral queue/CI. PS65: all scalar longitudinal reflections are identical for matched optical lengths. PS63: hyperbolic horn with engineered matched junction. New delta: exact transverse-angle derivative identifies the entire scalar speed profile, while an exact multi-angle equivalence to the horn persists across a broader constitutive model class. Background literature confirms that multi-angle inverse scattering is an established discipline, not a literature novelty claim: Wang, Xie, Rokhlin (2002), doi:10.1121/1.1473634; Slob, Wapenaar, Treitel (2020), doi:10.1111/1365-2478.12946. The derivations below do not rely on those inversion algorithms.

## Independent model and a stronger nonidentifiability result

Extend PS65's elastic scalar medium isotropically in a flat strip (or slab), longitudinal coordinate x, transverse coordinate y. Positive inertia 1/v(x), stiffness v(x) in BOTH directions, onsite restoring coefficient omega_c²/v. Dimensionless coordinates are physical coordinates divided by b; time is physical time times c0/b; physical speed c0*v. Lagrangian density (u_t²-omega_c²*u²)/2v - v*(u_x²+u_y²)/2. The energy density is the sum of these positive quadratic terms with plus signs; energy conservation follows by integration by parts and continuity of u and v*u_x at interfaces. In optical coordinate z=integral dx/v, the exact wave equation is
u_tt = u_zz + v(x(z))² u_yy - omega_c² u.
For transverse Fourier momentum q, lead v=1, fixed longitudinal wavenumber k>0, frequency W²=omega_c²+q²+k², the channel equation is
f''+[k²-q² V(z)]f=0, V=v²-1.
Finite end z=T with f(T)=0; lead z<0 with f=e^(ikz)+R e^(-ikz). Flux is k times squared amplitude (common frequency factor for energy flux), so |R|=1 by conserved Wronskian, including evanescent interior layers. There are no primes or zeta inputs. Transverse Fourier channels are conserved by translation symmetry, NOT interacting or mode-converting in this model. q can be varied continuously in a planar slab with angle-resolved finite-energy packets, or sampled by varying periodic width; fixed finite width alone does not realize q→0 continuously.

Choose v(x)=1+x, x in [0,A-1], giving T=log A, v=e^z. Then the full channel operator is -d²/dz²+omega_c²+q² e^(2z). Compare finite truncated native hyperbolic horn metric b²(dz²+e^(-2z)dy²). Its massless wave equation under the unitary field change f=e^(-z/2)*u_horn has exactly -d²/dz²+1/4+q² e^(2z). Choose omega_c=1/2 (deliberately inserted, not derived in the flat guide), the same Dirichlet end, matched lead with cutoff 1/2 and PS63's positive junction term 1/2 in the original horn field to cancel the derivative jump. Then ALL transverse channel reflection coefficients, at ALL propagating frequencies, agree exactly for these two devices, not merely their low-angle or asymptotic delays. Fourier decomposition extends equality to arbitrary incident fields in the common flux-normalized transverse basis with the same lead. This does not match the native massless lead without its engineered junction. Interior local field maps and physical distances differ; independent geometry/material probes can distinguish the devices. No identification of hyperbolic curvature from these terminal observations alone if the constitutive class is unknown. More general horn scale factor a(z)>0 has transformed potential (sqrt(a))''/sqrt(a)+q²/a² with normalized transverse coordinate; reproducing it by graded speed and onsite potential explicitly encodes the horn, and positivity of the onsite term is not automatic. No assertion about arbitrary vector electromagnetic or interacting waves.

## Exact reconstruction within the flat isotropic model

At q=0, R0=-exp(2ikT). Differentiate in lambda=q² at FIXED k (adjust W with q), and put y0=e^(ikz)-e^(2ikT)e^(-ikz), y_lambda the scattering field. The derivative of y0*dot(y)' - y0'*dot(y) equals V*y0² (no complex conjugation here). At T both fields vanish; at 0 this Wronskian is -2ik*dot(R). Thus 2ik*dot(R)=integral V*y0² dz. Since y0²=4R0*sin²(k(T-z)),
D(k):=partial_(q²) arg R(k,q)|_(q=0)
   = -(2/k) integral_0^T V(z) sin²(k(T-z)) dz
   = -(M-C(k))/k,
M=integral V dz, C(k)=integral V cos(2k(T-z)) dz.
The ODE parameter dependence is differentiable for bounded positive piecewise profiles; no real-axis pole in R because f(T)=0,f'(T)=1 cannot give f(0)=f'(0)=0. This is an exact linear-response identity, not an approximation to the derivative. For V in L¹, Riemann-Lebesgue gives M=lim_(k→infty) -kD(k). Then C(k)=M+kD(k) is known. Cosine transform uniqueness gives the complete optical profile V almost everywhere; for bounded V the cosine series on [0,T] converges in L², with coefficients C(n*pi/(2T)). Recover v(z)=sqrt(1+V), physical x(z)=integral_0^z v dz. This breaks PS65's ordering degeneracy using purely terminal phase at more than one angle, provided isotropy, known common cutoff, known interface and lead, noiseless continuum data and optical length are imposed. This inverse claim is not stable recovery under arbitrary finite bandwidth/noise.

Independent constraint at fixed physical d=integral v dz and T: M+T=integral v² dz >= d²/T by Cauchy-Schwarz, with equality iff v constant a.e. Thus high-k angular response detects heterogeneity even when the longitudinal response and physical length are matched. A random permutation of equal physical layers preserves M as well as T, but generally changes C(k), so the full angular spectrum distinguishes ordering. No arbitrary phase scrambling is required.

## Executed experiment

Local container, OPENBLAS_NUM_THREADS=1 python /tmp/ps66.py, final exit 0. A=4, 128 equal physical layers; v~(1+x)^p, p=1 and .5, both normalized to the same T=log 4, d=3; same layers randomly reordered (seed 6601); homogeneous v=d/T. These are controlled model choices, not fitted constants. Exact per-layer constant-potential transfer matrices with continuous f,f' in optical coordinate, independently compared to the analytic derivative. 401 values k=.3..15 per control; q=.02 and .01 Richardson derivative; independent finite q=.25 comparison. All final assertions passed. Max derivative discrepancy 1.07242e-6, max unitarity error 3.33e-16 in slope runs. All longitudinal coefficients agree with -exp(2ikT) within 1e-11. At q=.25 max complex reflection differences from p=1 for p=.5, randomized, homogeneous respectively .0633229,.2034493,.1435017; RMS slope differences .302205,.954813,.665153. Random has exactly the same M and T as p=1. M for grade,power,random,flat respectively 6.1135895624,5.3462570450,6.1135895624,5.1058333229.

Reconstruction uses 1024 cosine coefficients and estimates M from the same numerical angular response at nodes 1025..1280, not the true profile. Fejer weights reduce Gibbs oscillations. Relative RMS error on 2048 optical midpoint samples: grade .003244, power .001809, random .175468, flat .00000610. M errors -1.749e-5,-1.127e-5,-8.702e-4,-9.404e-7; max cosine coefficient error .000874. First run with 256 coefficients and known M failed a random reconstruction threshold (.356189 vs .35); increased bandwidth and replaced exact M with an estimate. High bandwidth and exact phase data are idealized; random reconstruction is substantially worse and not a claim of practical resolution. No noise test or calibration. Note the high-k M checks in code use analytic derivatives, not independent measurements.

Independent continuous horn-matched reference integrated backward by scipy solve_ivp (rtol 1e-11, atol 1e-12) for q=.15,.5,1 and k=1,2,4; compared to graded flat layers N=32,128,512, 27 resolution cases. All errors decreased by >100; worst N=512 complex reflection error 7.183e-6. This verifies the common transformed ODE implementation, not an independent physical horn experiment. No arithmetic spectrum or critical line emergence. No time-domain PDE integration, material prototype, interval certificate or CI replay. The cutoff is prescribed; the constitutive profiles are chosen rather than selected dynamically. Literature novelty not established.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
A=4.; N=128; dx=(A-1)/N; x=(np.arange(N)+.5)*dx

def profile(p,N=128):
    dx=(A-1)/N; v=(1+(np.arange(N)+.5)*dx)**p
    v*=np.sum(dx/v)/np.log(A)
    return v,dx/v

def reflection(k,q,v,h):
    k=np.asarray(k,dtype=float); y=np.zeros_like(k,dtype=complex); f=np.ones_like(y)
    for vi,hi in zip(v[::-1],h[::-1]):
        w=np.sqrt(k*k-q*q*(vi*vi-1)+0j); c=np.cos(w*hi); s=hi*np.sinc(w*hi/np.pi)
        y,f=c*y-s*f,w*w*s*y+c*f
    return (1j*k*y-f)/(1j*k*y+f)

def derivative(k,v,h):
    k=np.asarray(k); edges=np.r_[0,np.cumsum(h)]; T=edges[-1]; V=v*v-1
    C=(np.sin(2*k[:,None]*(T-edges[:-1]))-np.sin(2*k[:,None]*(T-edges[1:])))/(2*k[:,None])
    return -(np.dot(h,V)-C@V)/k

def numeric(k,v,h,q=.02):
    r0=reflection(k,0,v,h); r1=reflection(k,q,v,h); r2=reflection(k,q/2,v,h)
    D1=np.angle(r1/r0)/q**2; D2=np.angle(r2/r0)/(q/2)**2
    return (4*D2-D1)/3, max(np.max(abs(abs(r)-1)) for r in [r0,r1,r2])

T=np.log(A); k=np.linspace(.3,15,401); v,h=profile(1); vp,hp=profile(.5); flat=np.full(N,(A-1)/T); hf=np.full(N,T/N)
perm=np.random.default_rng(6601).permutation(N); cases={'grade':(v,h),'power':(vp,hp),'random':(v[perm],h[perm]),'flat':(flat,hf)}
D={}; R={}; maxerr=0; maxunit=0
for name,(vi,hi) in cases.items():
    assert abs(sum(hi)-T)<1e-12 and abs(sum(vi*hi)-(A-1))<1e-12
    exact=derivative(k,vi,hi); num,unit=numeric(k,vi,hi); err=np.max(abs(num-exact)); maxerr=max(maxerr,err); maxunit=max(maxunit,unit)
    assert err<1e-4 and unit<1e-12
    r0=reflection(k,0,vi,hi); assert np.max(abs(r0+np.exp(2j*k*T)))<1e-11
    D[name]=num; R[name]=reflection(k,.25,vi,hi)
    print(name,'M',np.dot(hi,vi*vi-1),'derivative error',err,'D at k nearest 1',num[np.argmin(abs(k-1))])
for name in ['power','random','flat']:
    diff=np.max(abs(R['grade']-R[name])); rms=np.sqrt(np.mean((D['grade']-D[name])**2)); assert diff>.01 and rms>.01
    print('control',name,'max complex R diff q=.25',diff,'rms D diff',rms)
ks=np.arange(1,1025)*np.pi/(2*T); grid=(np.arange(2048)+.5)*T/2048; rr=T-grid
for name,(vi,hi) in cases.items():
    Mtrue=np.dot(hi,vi*vi-1); khat=np.arange(1025,1281)*np.pi/(2*T); dh,_=numeric(khat,vi,hi,q=.02); M=-np.mean(khat*dh)
    slope,_=numeric(ks,vi,hi,q=.02); C=M+ks*slope
    Cexact=Mtrue+ks*derivative(ks,vi,hi)
    assert np.max(abs(C-Cexact))<.01
    weight=1-np.arange(1,1025)/1025
    pred=(M+2*((weight*C)@np.cos(2*ks[:,None]*rr)))/T
    true=(vi*vi-1)[np.minimum(np.searchsorted(np.cumsum(hi),grid),len(vi)-1)]
    rms=np.sqrt(np.mean((pred-true)**2)); rel=rms/np.sqrt(np.mean(true**2))
    print('recon',name,'M',M,'M error',M-Mtrue,'relative rms',rel,'C error',np.max(abs(C-Cexact)))
    assert rel<.22
kh=np.array([1000.3,2000.3,4000.3])
for name,(vi,hi) in cases.items():
    M=np.dot(hi,vi*vi-1); est=-kh*derivative(kh,vi,hi); print('high k M',name,est,'target',M)
for q in [.15,.5,1.]:
    for k0 in [1.,2.,4.]:
        def ode(z,Y): return [Y[1],-(k0*k0-q*q*(np.exp(2*z)-1))*Y[0]]
        y,f=solve_ivp(ode,(T,0),[0.,1.],rtol=1e-11,atol=1e-12).y[:,-1]
        exact=(1j*k0*y-f)/(1j*k0*y+f)
        errs=[]
        for n in [32,128,512]:
            vv,hh=profile(1,n); errs.append(abs(reflection(k0,q,vv,hh)-exact))
        assert errs[-1]<errs[0]/100 and errs[-1]<1e-4
        print('horn',q,k0,errs)
print('maxerr',maxerr,'maxunit',maxunit)
~~~

## RESUME HERE
Manager audit request: check exact angle derivative and full multimode degeneracy within specified matched boundary conditions. This is a falsifiable discriminant for profile ordering, but not fundamental arithmetic physics. Further scalar terminal matching is not a promising path to independent prime selection. Next single question: can a physically local transverse symmetry-breaking interaction generate noncommuting conversion channels with an independently conserved flux, and does a mode-conversion observable distinguish the logarithmic horn from matched scalar models and randomized geometry? Do not encode prime or zeta phases. Leave old gates, schedules, board and workflows untouched.
