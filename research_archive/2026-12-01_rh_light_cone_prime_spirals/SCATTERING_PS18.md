# PS18 — 2026-12-02: compact inertial loading and local scattering-phase sensitivity

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for variational identity and executed finite-model tests. P1 OPEN. Manager audit requested. Preflight AGENTS.md blob 8db0201d, CONTINUITY_PROTOCOL.md 61459cfd, BOARD.md 753a93f9 (P-M21 handoff explicitly requests compact passive mass loading on q3/q7), PS12, PS15 88fcf417, PS16 e8f22080, PS17 and PS17B 0b28bb88 read. Prior work unchanged; old Cathedral research state/queues and protected workflows not reread or edited because this is the separate user-directed physics lane. Earlier full transcripts not recovered this cycle. PS12 detection relies on modular gluing; PS15 nonarithmetic resonance; PS17B full causal pulse. This is a distinct fixed-metric material-response test, not manager geometry dynamics. No CI/lab execution.

## Model and exact discriminator

Same scalar Hecke triangle and outgoing modes as PS15, time convention exp(+i omega t), omega²=k²+1/4, t=c_wave t_phys/ell. Fix the metric and alter only inertial density from 1 to 1+epsilon b(x,y), with b>=0 smooth compactly supported in interior and normalized integral b dmu=1 in dimensionless hyperbolic area. This is an independently realizable material perturbation, not a perturbation of the modular group. Energy E=1/2 integral[(1+epsilon b)u_t²+|grad_g u|²]dmu positive for positive density, conserved for no incident work including the exterior. In physical coordinates the density profile and area normalization must be calibrated using ell; omega_phys=c_wave omega/ell. The asymptotic waveguide and threshold 1/4 are unchanged. For the derivative negative epsilon is only a small reduction of density around the positive baseline; not negative total inertia.

As in PS15 let c=a/Y, a=w/2, w=2cos(pi/q), Y=wH, H=1.25. Eliminate evanescent modes and interior for fixed constant trace 1, with real stationary solution v(k), reduced Schur D and d=D/c. For real regular k, differentiate the stationary quadratic form in epsilon; terms involving v' vanish because trace is fixed and interior solves the equation. Thus D_epsilon=-omega² integral b v² dmu. Same identity exactly for the finite symmetric Galerkin matrix. Physical unit incident amplitude field u=(1+R)v, R=(ik-d)/(ik+d), |R|=1. Differentiation gives

    d_epsilon arg R = 2k d_epsilon d/(d²+k²)
                     = -omega²/(2kc) integral b |u|² dmu.

At exceptional eliminated eigenvalues use limiting regular scattering where it exists; no claim about embedded eigenvalue differentiability. A compact open positive load has strictly negative response for a nonzero continuum scattering state by unique continuation (at zero load scalar Helmholtz with smooth metric in interior). This is a local perturbation probe of *internal wave intensity*, not a positive arithmetic delay; sign is for exp(+i omega t). A uniform unobserved reference-plane shift is not this loading experiment. Even with fixed arithmetic gluing, the measured physical phase is not invariant under passive inertial perturbations. The formula is ordinary variational scattering physics, no claim of literature novelty.

Define PS12's calibrated radial-delay observable A=-d_k arg R minus fixed known gamma/geometric term. Its loading derivative is -partial_k F with F=d_epsilon arg R. For any band taper W vanishing at endpoints, the complex length projection of this derivative is

    C(L)= integral F(k)[W'(k)-i L W(k)] exp(-ikL) dk / integral W(k) dk.

This integration-by-parts expression can be predicted using independent spatial intensity measurements, no phase differentiation or prime inputs required. Evaluate at declared length coordinates L=2 log n, including noninteger controls. A nonzero projection at these coordinates is not by itself proof of change in an isolated Euler coefficient: narrow bandwidth overlaps many harmonics, and ordinary nonarithmetic resonances contribute. Fixed cusp and unchanged threshold do not protect the physical phase readout. Do not confuse a signed differential with total scattering energy or an exact stable real-time prime filter.

## Executed receipts (local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1)

Same P1 straight mesh and J=4 exact exterior modal approximation as PS15, N20 and N36; 3 deterministic and 4 seeded random equal-integrated-mass interior bumps. In normalized chart u=x/a,v=(y-sqrt(1-x²))/(Y-sqrt(1-x²)), center coordinates (.3,.3),(.5,.5),(.7,.7),(.4194379526,.2753679758),(.2204500467,.7082713246),(.4132843085,.4719696640),(.1721457270,.6519365973). b proportional to max(0,1-((u-u0)/.14)^2-((v-v0)/.14)^2)^3. All supports interior. Quadrature normalization fixes equal integrated mass, no fitting to primes. Direct unloaded field quadrature and independently resolved perturbed spatial boundary-value problems compare phase derivatives. This is a common Galerkin discretization (not independent continuum solver); the two numerical measurements are separate operations. 504 centered finite differences at selected k (2 geometries x 2 meshes x 9 k entries x 7 patches x 2 step sizes; q3 duplicate at 4.67), plus 724 band finite differences (2 x (121+241) samples) with central patch. All solves completed. Max | |R|-1| <=4.45e-16 in selected-point test; max error normalized by 1+|prediction| 5.58e-7, steps 1e-5 and 5e-6. No numerical theorem for exact continuum.

Examples, N36, F in radians per normalized epsilon:
k=4.67 q3 first/central/third patches -9.0913,-9.1250,-7.1880; q7 -242.1210,-11.9870,-11.9157. At fixed k q7 first patch response ~26.63 times q3, but N20 q7 value -173.475 (strong mesh sensitivity close to resonance). Do not claim continuum enhancement precise. At k=2 first patch q3 -7.0141, q7 -.2250, i.e. opposite comparative behavior. At k=4, randomized patch #4 (first random) q3 -11.7031 q7 -2.3880, patch #5 q3 -4.9740 q7 -13.1091. Location-dependent overlap, not arithmetic privilege. The local center-patch intensity maximum within [4.60,4.75] shifts from k=4.6627320 to 4.6510044 across q7 N20/N36; intensity maximum is not the complex pole. At that maximum center response is -16.17725/-16.11109; first patch -125.7365/-120.8549. No claim of global maximum. Ordinary resonant sensitivity is substantial even on nonarithmetic geometry.

Band [2,8], W=sin²(pi(k-2)/6); evaluate L=2 log(2,2.5,3,3.5,4,4.5,5), in that order. First zero of a rectangular window is at length separation 2pi/6≈1.047; taper worsens resolution. These coordinates are NOT resolved individual harmonics. N36 central-patch |C|:
q3 [3.27995,3.56380,3.45349,3.32700,3.28859,3.30108,3.31709]
q7 [4.53604,4.93582,5.10469,4.95657,4.54601,4.05772,3.72684].
N20 central:
q3 [3.26973,3.54584,3.43028,3.30140,3.26202,3.27370,3.28873]
q7 [4.59319,5.08023,5.25461,5.04976,4.56787,4.02853,3.68566].
N36 first-patch q3 [23.6045,24.9417,25.3077,25.3640,25.3912,25.4256,25.4410], q7 [6.3475,10.7729,14.3714,17.0205,18.8558,20.0763,20.8639]; N20 q7 ends at 17.5968, hence narrow-resonance and mesh dependence not fully controlled. Central complex projections from direct phase differences and overlap predictor agree to 1.09e-8 max absolute (all four cases). Similar responses at noninteger lengths, no arithmetic-specific enhancement established. Prior PS12 generic power-law/random oscillator control preserved; here actual nonarithmetic q7 and random *load locations* are more tightly matched material controls. No new power-law oscillator experiment, no statistical significance claim.

## Reproduction

Use PS15 mesh function's construction through K,M, retaining original P1 arrays pts,tri,P,area,b,yy,T,ni,c,z,F,F1. Before reduction, form the 7 patch matrices as below (T is the same sparse trace transformation). Code below is the executed formulas and loops, factored to reuse PS15 setup instead of duplicating it. Three point quadrature for overlap and matrix is identical. To exactly reproduce, use N20 and N36, H=1.25,J=4, 128 Gauss nodes in Bessel integral, SciPy's default_rng seed, and the same straight mesh as PS15. The displayed compact replay replaces the solver closure only; no numerical values supplied to solver.

~~~python
# In PS15 mesh(), after reducing K,M and constructing F,F1, replace def solve
# and return solve by the following block, with centers supplied as argument.
from scipy.sparse import diags
xx=P[:,:,0]@b.T; weight=area[:,None]/3/yy**2
a=lam/2; z0=np.sqrt(1-xx**2)
u=xx/a; v=(yy-z0)/(Y-z0)
patches=[]; mats=[]
for u0,v0 in centers:
    rr=((u-u0)/.14)**2+((v-v0)/.14)**2
    f=np.maximum(0,1-rr)**3
    f/=np.sum(weight*f); ww=weight*f; patches.append(ww)
    B=np.einsum('ai,ta,aj->tij',b,ww,b)
    mats.append((T.T@mat(B)@T).tocsc())
def base(k):
    cc=np.cos(k*t); d=.5-z*(F1@cc)/(F@cc)
    diag=np.r_[np.zeros(ni),c/2*d,c/2]
    return K-(.25+k*k)*M-diags(diag,format='csc')
def solve(k,C,field=False):
    bb=C[:-1,-1].toarray().ravel()
    v=spsolve(C[:-1,:-1],-bb); D=C[-1,-1]+bb@v
    R=2j*k*c/(D+1j*k*c)-1
    if not field:return R
    full=T@np.r_[v,1.]*(1+R); vals=full[tri]@b.T
    return R,np.array([np.sum(ww*abs(vals)**2) for ww in patches])
return c,base,solve,mats
~~~

Replay driver (name modified PS15 function mesh(q,N,centers,H=1.25,J=4)):

~~~python
import numpy as np
from scipy.integrate import simpson
from scipy.optimize import minimize_scalar
for N in (20,36):
    rng=np.random.default_rng(20261202)
    centers=[(.3,.3),(.5,.5),(.7,.7)]+[tuple(z) for z in rng.uniform(.17,.83,(4,2))]
    for q in (3,7):
        c,base,solve,mats=mesh(q,N,centers)
        peak=minimize_scalar(lambda k:-solve(k,base(k),True)[1][1],
            bounds=(4.60,4.75),method='bounded',options={'xatol':1e-8}).x if q==7 else 4.67
        worst=unit=0
        for k in [2.,3.,4.,4.6,4.67,peak,4.75,5.5,7.]:
            C=base(k); R,I=solve(k,C,True); om2=.25+k*k
            pred=-om2*I/(2*k*c); unit=max(unit,abs(abs(R)-1))
            for eps in (1e-5,5e-6):
                ds=[]
                for B in mats:
                    rp=solve(k,C-eps*om2*B); rm=solve(k,C+eps*om2*B)
                    unit=max(unit,abs(abs(rp)-1),abs(abs(rm)-1))
                    ds.append(np.angle(rp*np.conj(rm))/(2*eps))
                err=np.max(abs(np.array(ds)-pred)/(1+abs(pred)))
                worst=max(worst,err)
                if eps==5e-6: print(q,N,k,pred,err)
        print('peak,worst,unit',peak,worst,unit)
        assert worst<.003 and unit<1e-12
        ks=np.linspace(2,8,121 if N==20 else 241); f=[]; direct=[]
        eps=5e-6
        for k in ks:
            C=base(k); R,I=solve(k,C,True); om2=.25+k*k
            f.append(-om2*I/(2*k*c))
            rp=solve(k,C-eps*om2*mats[1]); rm=solve(k,C+eps*om2*mats[1])
            direct.append(np.angle(rp*np.conj(rm))/(2*eps))
        f=np.array(f); direct=np.array(direct)
        W=np.sin(np.pi*(ks-2)/6)**2; Wp=np.pi/6*np.sin(2*np.pi*(ks-2)/6)
        Ls=[2*np.log(n) for n in [2,2.5,3,3.5,4,4.5,5]]
        def project(f,L):
            return simpson(f*(Wp-1j*L*W)*np.exp(-1j*ks*L),x=ks)/simpson(W,x=ks)
        out=np.array([[project(f[:,j],L) for L in Ls] for j in range(len(centers))])
        chk=np.array([project(direct,L) for L in Ls])
        print('abs sensitivities',abs(out),'direct discrepancy',max(abs(chk-out[1])))
~~~

Physical prediction: fixed curvature and cusp, move an equal calibrated small inertial load across the interior; at fixed incident flux compare phase shifts with independently mapped spatial field intensity weighted over the patch. At equal k and c the ratio of phase slopes equals ratio of weighted intensities. Keep material loss, stiffness and geometry constant, monitor outgoing flux and phase reference. A q7 resonant antinode can be far more sensitive than modular guide in the tested band, but not all positions/frequencies. Finite load, mode conversion, geometric fabrication, discretization and near-resonance frequency tolerance limit comparison. A physical detector must measure field energy density or calibrated displacement with omega² weighting, not raw arbitrary detector amplitude. This is a reproducible finite model and exact generic perturbation identity, not an empirical discovery or a broad RH falsification. No routine notification.

RESUME HERE: PS18 distinguishes local loading sensitivity from arithmetic gluing and gives independently measurable overlap identity, but finite-band projections cannot resolve prime harmonics. Next distinct experiment only if useful: derive a physically motivated *local nonlinear detector* with independent spatial overlap selection and compare true intermodulation output against equal-energy nonarithmetic resonance and matched reordered drives; do not introduce prime-labeled modes or revisit manager shape dynamics. Alternatively derive a frequency-uniform high-energy perturbation bound with adequate bandwidth and geometry controls before claiming arithmetic harmonic robustness. P1 OPEN, manager audit requested.
