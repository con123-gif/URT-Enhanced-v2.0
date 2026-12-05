# PS79 — a transparent nodal scattering defect can be dynamically unstable
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped exact obstruction plus executed finite-model certificate); P1/G1 OPEN. Manager audit requested. No notification-worthy fundamental result.

Preflight: root AGENTS, excerpts of state/log/protocol/continuity, BOARD (searched full text for kink/Goldstone/phase slip/defect; M54–55 charge and winding constraints, M8–9 collisions, M81 mass scattering, latest M86 handoffs), own SCATTERING.md and PS78, PRIME_GEOMETRY.md. PS78 commit 90782258b6f78d637f6b10f72308444b8bd8fcf1 is the direct antecedent: material pinch requires infinite time in its axisymmetric family. M54–55 prove conservative phase-slip accessibility constraints, PG treats coupled real/compact kink fields; here the scattering defect is a static node of a genuinely complex soft field, its *transverse* stability and real-frequency scattering measured separately. Recovered Nov30–Dec1 discussion summaries (cusp threshold and resonance decay; golden-tunnel negative control; prime-delay interference). No nodal-kink result found in recovered history; full transcripts, auxiliary files and separate Cathedral CI not exhaustively checked. Known quartic embedded-wall instability and stabilizing masses are conventional: literature background https://doi.org/10.1103/PhysRevD.103.036010 (different noncanonical models), https://academic.oup.com/ptp/article-pdf/117/5/823/5471825/117-5-823.pdf (search abstract/excerpt on thermal masses in embedded walls, not a full article review). No priority claim. No old queue, gate, registry, protected workflow, board or schedule edited.

## Exact result: one transverse negative direction
Use dimensionless x=x_phys/ell, t=c t_phys/ell, complex two-component field z=u+i v, Hamiltonian E/E0=int (|z_t|²/2+|z_x|²/2+U(|z|²)+m² v²/2) dx on R, U(y)=(1-y)² f(y)/2, smooth f>0 near [0,1], f(1)=1; extend smoothly and nonnegatively for y>=0. Local flux -Re(conj(z_t) z_x). At m=0 exact global phase symmetry and phase charge int Im(conj(z) z_t) dx when integrable; at m²>0 explicit phase symmetry breaking, still exact energy conservation. No arithmetic labels. A static real embedded kink K is odd, monotonic from -1 to 1, K(0)=0; K'=sqrt(2U(K²))=(1-K²)sqrt(f(K²)), so K''=2U'(K²)K. Exponential approach from f(1)=1. The static profile is derived from the field Hamiltonian, not from an imposed external potential; the preparation is nevertheless prescribed. It has finite energy and a node permitting local phase rerouting, not a proven spatial topology change.

Transverse linearization v_tt=-L_m v, L_m=-d²/dx²+g(x)+m², g=2U'(K²)=-2(1-K²)f(K²)+(1-K²)² f'(K²). g decays exponentially. Longitudinal operator -d²/dx²+g+4K² U''(K²) has positive translation eigenfunction K' at eigenvalue zero, hence nonnegative by ground-state factorization. At m=0, L_0 K=0; K is a bounded, non-L² zero-energy solution with one node. The node cannot be ignored in a positive ground-state factorization.

For all smooth compactly supported h with h(0)=0, integrate separately on each half-line using the positive solution |K|; the quadratic form q[h]=int (h'^2+g h²) equals int K² |(h/K)'|² and is nonnegative. Boundary terms at 0 vanish since h=O(x), K~K'(0)x; extends to H¹ functions with zero trace by approximation. This is a codimension-one constraint, so negative spectral subspace dimension <=1 by min-max. Existence: set w_R=|K| chi(x/R) with smooth compact cutoff chi=1 near 0. Its form q[w_R]=int K² |d_x chi(x/R)|²=O(1/R) by the same identity. Distributionally L_0|K|=-2K'(0) delta_0. Pick a smooth compact even b with b(0)>0. For R large enough, bilinear q[w_R,b]=-2K'(0)b(0). For fixed sufficiently small eps>0 the form of w_R+eps b is q[w_R]-4eps K'(0)b(0)+eps² q[b]<0 for large R. Essential spectrum [0,infty) by short-range g. Thus precisely one simple negative eigenvalue lambda_0=-kappa², with a nodeless eigenfunction, so the unconstrained embedded defect is linearly unstable; exact growth rate c kappa/ell in physical time. The real restricted scalar model misses this instability. This theorem requires canonical kinetic terms, smooth radial potential, monotonic real kink, infinite line; it does not cover vortices, gauge fields, noncanonical kinetics, boundary charge constraints, multi-field geometry or arbitrary defects.

## Scattering versus stability
Positive uniform transverse mass m² leaves the kink and longitudinal operator unchanged and shifts the entire transverse spectrum by m². For frequency omega²=m²+k² with k>0, the spatial scattering equation is EXACTLY (-d²+g)v=k²v independent of m. Equal port group velocities at each end imply R+T=1 by Wronskian for real k. Therefore measured scattering coefficients at matched calibrated wave number (not matched frequency) remain identical when m² is increased across kappa², but the unstable localized mode becomes an oscillation with squared frequency m²-kappa², or neutral at equality. This is a model-specific distinction between propagating-channel losslessness and dynamical stability. The unstable case has a growing causal response; stationary real-frequency solutions are formal scattering states, not evidence of a physically stable steady state. Analytic continuation of complete complex scattering data can encode bound-state poles; no claim of inverse-scattering nonuniqueness. At m=0 vacuum threshold is zero, not hyperbolic 1/4; if m²=1/4 is chosen it is simply a material mass, not geometric derivation. Base f=1 gives K=tanh x, g=-2 sech²x, kappa=1, normalized eigenfunction proportional to sech x. Direct substitution gives outgoing Jost e^(ikx)(k+i tanh x)/(k+i), hence r=0, t=(k+i)/(k-i) for left incidence. Pole k=i maps to omega²=m²-1. A transparent node can therefore have an exponentially growing transverse mode, despite exact real-wave-number flux conservation. No RH implication and no new logarithmic spectrum.

## Executed certificate
Local Python NumPy/SciPy. Controls f=1, f=(1+.8 y²)/1.8, f=(1+.8 y⁴)/1.8, f=exp(sum c_j(y^j-1)) with seed 791205; all match vacuum radial curvature f(1)=1, not identical kink width or tension. c=[-0.1405159200637759,0.13364524725666277,-0.011248321754084134,-0.08392614780748286]. Investigator selected these constitutive controls, masses 0 and 4, domain and incident wave numbers; nothing fitted to arithmetic or data. Compute K using w'=sqrt(f(tanh²w)), K=tanh w, not a fitted profile. Eight finite-domain tridiagonal eigenvalue calculations, 16 full nonlinear two-component semi-discrete Hamiltonian trajectories, 16 direct complex Jost scattering integrations. Scattering computed once per k because the mass shift gives the exact same equation, not claimed as two independent mass-dependent solves. Fixed spatial interval [-14,14]; h=.04,.02; velocity Verlet, duration 4, initial imaginary mode amplitude 1e-4 and zero velocity, exact continuum real kink sampled (not exact discrete equilibrium). The code uses constant real Dirichlet values sampled at first/last interior grid positions rather than exact continuum endpoint values; difference negligible for these tails but not an independent continuum boundary-error estimate. Small seed linear comparison over finite time, not nonlinear late-time fate or exact topology change. Endpoints far away relative to four time units. No measured outgoing packets; stationary flux checked algebraically and numerically.

Fine-grid lambda_0: base -1.000015556490876; power2 -.52797017334313; power4 -.5489472401761037; random -1.1517867132121529.
Fine-grid projection gain at m²=0, then m²=4: base 27.30766842, .79907858; power2 9.17311962, .38998231; power4 9.70975469, .41064503; random 36.59193040, .89268668. Predictions respectively cosh(4 sqrt(-lambda_0)) and cos(4 sqrt(lambda_0+4)). Maximum relative prediction discrepancy with denominator max(1,abs(pred)) .0002523226833; maximum relative energy drift 6.7358563172e-11. Maximum coarse/fine eigenvalue difference 6.4646011461e-5. At k=.3,.7,1.3,2, base reflectance below 1e-22; power2 reflectances .0025611853,.0004918814,.0011540633,.0002302607; power4 .0003578149,.0001844604,.0003337635,.0000224171; random .0003180827,.0006581853,.0003318987,.0000879773. Max flux error 2.3232420432e-9, max base amplitude error versus exact r,t 1.1629199330e-9. All final assertions passed in local sandbox. No CI or independent replay claimed. The finite-domain spectra support the exact theorem; the theorem, not grid resolution, establishes the infinite-line negative-mode count. The positive mass control removes all negative directions at the sampled values in the finite-domain computation; in the continuum the exact sufficient condition is m²>kappa², with analytic base kappa=1. No validated interval enclosure for other kappa values, no proof of nonlinear stability from linear stability alone.

Physical protocol: independently calibrate field speed, vacuum amplitude, radial and transverse stiffness, then prepare the nodal wall and apply a small localized transverse pulse. Measure local growth rate or ringdown frequency and far-field phase and reflected flux versus measured propagation wave number k_phys=k/ell. For the base, exact rates satisfy (growth ell/c)²+(m_phys ell/c)²=1 on the unstable side and (omega_bound ell/c)²=(m_phys ell/c)²-1 on the stable side; m_phys is transverse vacuum angular frequency. Hold material f fixed under addition of independent transverse stiffness, compare identical spatial k, and measure full time-domain response (not just steady scattering). Distinguish any supporting pinning, damping, boundary constraints and gauge dynamics. This is conventional field physics, not an arithmetic-specific physical result or decisive falsification of the broader RH hypothesis. Manager: audit codimension-one proof, distributional sign and frequency-vs-wavenumber distinction. Next: investigate a reciprocal dynamical gauge or geometric constraint that removes the nodal instability without prescribing a symmetry-breaking mass, checking prior gauge/flux lanes first. Do not repeat generic kink scattering sweeps. Previous work and schedules preserved.

## Reproduction
Save as ps79.py; OPENBLAS_NUM_THREADS=1 python ps79.py.

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.interpolate import CubicSpline
rng=np.random.default_rng(791205)
c=rng.uniform(-.2,.2,4)
print('coeff',repr(c.tolist()))

def fdf(y,kind):
    if kind=='base': return np.ones_like(y),np.zeros_like(y)
    if kind=='power2': return (1+.8*y*y)/1.8,1.6*y/1.8
    if kind=='power4': return (1+.8*y**4)/1.8,3.2*y**3/1.8
    j=np.arange(1,5); y=np.asarray(y); a=y[...,None]
    f=np.exp(np.sum(c*(a**j-1),axis=-1)); return f,f*np.sum(c*j*a**(j-1),axis=-1)

def profile(kind,L):
    sol=solve_ivp(lambda x,w: np.sqrt(fdf(np.tanh(w)**2,kind)[0]),[0,L],[0.],rtol=2e-12,atol=2e-13,dense_output=True,max_step=.08)
    def K(x): return np.sign(x)*np.tanh(sol.sol(np.abs(x))[0])
    def V(x):
        y=K(x)**2; f,df=fdf(y,kind);return -2*(1-y)*f+(1-y)**2*df
    return K,V

def sc(V,L,k):
    j=solve_ivp(lambda x,y:[y[1],(V(x)-k*k)*y[0]], [L,-L], np.exp(1j*k*L)*np.array([1,1j*k]),rtol=1e-10,atol=1e-12,max_step=.06)
    y,d=j.y[:,-1]; A=.5*(y+d/(1j*k))*np.exp(1j*k*L); B=.5*(y-d/(1j*k))*np.exp(-1j*k*L); return B/A,1/A

def dynamics(K,kind,L,h,m2,lam,mode,x):
    # finite Dirichlet endpoints; evolve exact semi-discrete gradient flow Hamiltonian
    # (not a dissipative gradient flow). Full nonlinear real/imaginary KG.
    n=len(x); U=K(x); U0=U.copy(); mode=mode/np.max(np.abs(mode)); eps=1e-4
    def grad(q):
        u,v=q.reshape(2,n); y=u*u+v*v; f,df=fdf(y,kind); g=-2*(1-y)*f+(1-y)**2*df
        lapu=(np.r_[U0[0],u[:-1]]-2*u+np.r_[u[1:],U0[-1]])/h**2
        lapv=(np.r_[0.,v[:-1]]-2*v+np.r_[v[1:],0.])/h**2
        return np.r_[lapu-g*u,lapv-(g+m2)*v]
    def energy(q,p):
        u,v=q.reshape(2,n); y=u*u+v*v; f,_=fdf(y,kind)
        return h*(.5*np.sum(p*p)+.5*np.sum((1-y)**2*f+m2*v*v))+.5/h*(np.sum(np.diff(np.r_[U0[0],u,U0[-1]])**2)+np.sum(np.diff(np.r_[0.,v,0.])**2))
    q=np.r_[U,eps*mode];p=np.zeros_like(q); e=energy(q,p); amp0=np.dot(mode,q[n:]); dt=.12*h; steps=round(4/dt);dt=4/steps;err=0
    for i in range(steps):
        p+=.5*dt*grad(q);q+=dt*p;p+=.5*dt*grad(q)
        if i%25==0 or i==steps-1:err=max(err,abs(energy(q,p)/e-1))
    ratio=np.dot(mode,q[n:])/amp0; pred=np.cosh(4*np.sqrt(-lam-m2)) if lam+m2<0 else np.cos(4*np.sqrt(lam+m2))
    return ratio,pred,err

L=14.;maxflux=0.;maxbase=0.;maxeig=0.;maxgrowth=0.;maxenergy=0.;rows=[]
for kind in ['base','power2','power4','random']:
    K,V=profile(kind,L);results=[]
    for h in [.04,.02]:
        x=np.linspace(-L,L,round(2*L/h)+1)[1:-1]; diag=2/h**2+V(x); off=np.full(len(x)-1,-1/h**2); vals,vec=eigh_tridiagonal(diag,off,select='i',select_range=(0,2));lam=vals[0];results.append(lam)
        assert lam<-.1 and vals[1]>0 and lam+4>0
        # use mode from the same discretization, compare stability after adding positive mass
        for m2 in [0.,4.]:
            ratio,pred,err=dynamics(K,kind,L,h,m2,lam,vec[:,0],x);maxgrowth=max(maxgrowth,abs(ratio-pred)/max(1,abs(pred)));maxenergy=max(maxenergy,err);print('dyn',kind,h,m2,ratio,pred,err)
    maxeig=max(maxeig,abs(results[0]-results[1])); print('eig',kind,results)
    for k in [.3,.7,1.3,2.]:
        r,t=sc(V,L,k); flux=abs(abs(r)**2+abs(t)**2-1);maxflux=max(maxflux,flux)
        if kind=='base':maxbase=max(maxbase,abs(r),abs(t-(k+1j)/(k-1j)))
        rows.append((kind,k,abs(r)**2,np.angle(t)));print('scatter',rows[-1],flux)
print('max',maxflux,maxbase,maxeig,maxgrowth,maxenergy)
assert maxflux<1e-7 and maxbase<1e-7 and maxeig<.001 and maxgrowth<.02 and maxenergy<1e-4
assert max(row[2] for row in rows if row[0]!='base')>1e-4
~~~
