# Entropy Dynamics — 20261209T173821Z — T1 positive spatial finite-step Gauss clock, exact loop activity; T2 same-measure stress

Conditional research, executed locally; Exact Certification V1 and Manager review requested. No physical gate closed. RH paused.

## Source, allocation and scope
Manager 161309Z REPORT blob d53266dcbd3494468cad08a10cbb6e0580038002 (latest available by private title search at 17:45 UTC); 135223Z all-number kernel proof commit 577caf647ecdea5653b38cff5634710ed1ff1f21, canonical N>=94 only. Assignment 133500Z OPEN_PROBLEMS blob 684fe61c3156e679f01bcf4f026477f2d08875a2. STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, registry f777a4c9a7efccf274a2d9a72175c7632774f8fd and PROGRAMME fdc9292ae1d6697ffff10ac0149c028e0335814f relevant sections consulted. Prior own private title search recovered 163326Z checkpoint; public readback blob 5e6eac4b1a715416d1e19f35a9a3825d8290198e. The seven Dec8 original packages and Dec9 excitation/clock PDF/replay were retrieved and inspected in prior runs, still local and unchanged; not rerun here. Latest V1 171252Z blob 40991e0cacb9d6a196b110b1810c23ea109a8408 independently reproduces N>=115 finite-step second-order sufficient bound (distinct from N>=94 unit-mass canonical), and proves full local finite-step charge-two/three cluster isolation (23 and 75 levels). J1 170313Z blob a7b40c3d57d414ff52786c53bbdd21e718227d1f full active-ring Fourier sector estimator not resolved at tiny charge weight; whole 28-mode cyclic positive sector separate from this five-mode reduction. Explicit original NOV7 geometry blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, exact blob check in replay, geometry prefix only excluding Delta and eta. No measured or frozen target coefficients. Existing canonical literal/normal charged curvature bounds remain unchanged.

## 1. Constructive common spatial transfer, separate from canonical unit mass

Use the manager's native reduced local potential at stripped g=1: Vsite = |z|² + sum mu|y|²/2 − g Re(y* h) + g² |h|²/4; h_a=z^T T_a z, five stiffness-2 complex vertex modes, eight hidden (18 x4,16 x4), charges 1 and 2. R=(pi/e)^2. Two-site spatial ring, compact links A0,A1, conditional link gradient L=R/2 sum over both directed links and all matter modes |x_next−exp(i q A_e)x_src|². Conditional rotor heat multiplier exp(−(E0²+E1²)/2), unit rotor inertia as in previous signed spatial Gauss test, not inferred from native URT. Matter Gaussian convolution variance 1/R. Define K=G^(1/2) exp(−sum Vsite−L) G^(1/2), with factorized matter+rotor G. Gauge projection onto q_site=E_out−E_in; total neutral, no external background. K positive trace class by free comparator below; gauge equivariant. This is a finite-step spatial extension of the reduced transfer, not an assertion the local transfer uniquely selects spatial dynamics or physical time.

Reference free on-site stiffness k_s=k+2R absorbs the diagonal link term. Mehler spacings eps_s=acosh(1+k_s/(2R)); b_s=sqrt(k_s(R+k_s/4)). Reference G^(1/2) M0 f_i/sqrt(t_i) orthonormal, with f_i the free oscillator eigenfunction. For gauge-invariant matter/Fourier basis, K_ij/t_ref = sqrt(t_i t_j)/t_ref times the free-coordinate Gaussian expectation of conj(polynomial_i) polynomial_j exp(−(V−Vref)) conj(rotor_i) rotor_j. t_ref is two-site free neutral matter vacuum eigenvalue. Each link flux is integer; phase gauge fix A0=0,A1=Phi after imposing Gauss. Rotor Fourier basis factor exp(i E1 Phi), with E0=E1+q0. Under site rotations matter polynomial factor exp(i q_site alpha_site) cancels link Fourier transformation exactly.

At fixed Phi, for each mode B=[[b,−conj(c)], [−c,b]], c=R(1+exp(−i q Phi))/2 and det=b²−|c|². Conditional proper complex Gaussian covariance B^−1. Sample x0 of variance b/det then x1 conditional mean c*x0/b and variance 1/b. For hidden vector h, shift hidden y by B^−1 g h/2, integrate normalization exactly. Weight D(Phi) exp(−X), D=product b²/det, X=g² sum_vertex_source |h|²/4−g² h† B_hidden^−1 h/4 >=0; hidden precision min >1. Remaining shifted Gaussian hidden polynomials integrated by QMC, not exact polynomial moment integration. Gram samples PSD; conjugation symmetrization exact in expectation. Thus actual P3/P5 onsite interaction and spatial virtual signed pair/triple paths included in same operator; no externally inserted self-energy. The basis includes vacuum, one + and one − vertex, one + and one − hidden, and selected pure two-vertex profiles spanning T_a for each native parity coupled to opposite-charge hidden mode on either site. Pure pair profile T(u,u)/sqrt(2 tr T²), SVD orthogonalized per D2 parity. Same-mode plus/minus is Hermite |u|²−1. Selected triples explicitly retain the local cubic pair production/annihilation and spatial recoil; not full m=2 all-occupation space. This is neutral spatial test, not the N=4 charged circular doublet splitting calculation; next charged-background sector must be done in this same finite-step model. No use of canonical N>=94 as a finite-g proof.

## 2. Exact full-space nonzero loop event, flux tail

New analytic certificate, independent of QMC/cutoffs. Consider physical vacuum matter with E0=E1=ell. The K/t_ref matrix element between ell=0 and ell=1 is exp(−1/2) times c1(g), Fourier coefficient of D(Phi) E_z exp(−X). Native exact V1 bound M=sum T_a² < I/7 implies tr M < 5/7 (V1 150723Z exact geometry, independently used in 171252Z). This is the only inherited tensor inequality used. Let a_v=R²/b_v² and a_h=R²/b_h². Machin pi and factorial e bounds certify 133/100<R<134/100, 3/20<a_v<4/25, 0<a_h<1/50. Free D(Phi)=(1−a_v cos²(Phi/2))^−5 times each hidden quartet (1−a_h cos²(Phi))^−4. Every Fourier coefficient of each binomial expansion nonnegative. First two vertex terms alone give c1(0)>=5(3/20)/4+15(3/20)^2/4=87/320. D<=Dmax=(1−4/25)^−5 (1−1/50)^−8. At g=1, 0<=X<=sum |h|²/4. Per-site vertex variance s=b_v/(b_v²−|c|²), so Wick E|h|²=2s² tr M. For both sites E X<=s² tr M<= (5/7)/[(1+133/100)(1+3*133/100)(1−4/25)^2]=31250000/358916229. By |cos Phi|<=1 and 1−exp(−X)<=X:
 c1(1)>=c1(0)−Dmax E X > 423463850553400548417153057023/15588638588242392821764241129280 > 0.02716.
 Hence exact normalized vacuum loop matrix element exceeds .01358 (exp(−1/2)>1/2). Independent 1D free integration c1(0)=.3477412795, c0(0)=1.6632919726, diagnostic only. Nonzero even with full local nonlinear gain, no matter/Fock/flux truncation: a virtual global flux-changing loop is an operational event candidate. In particular nonzero event activity at zero signed mean current and zero mean entropy production is not numerical noise.

Complete square Vsite>=|z|²+sum(mu−2)|y|²/2, L>=0. K<=C where C free independent-site softened hidden comparator times independent heat rotors. With comparator spacing ec, A=exp(2 sum(eps_s−ec)) is C norm relative to t_ref; full unprojected Z2 bound A² product(1−exp(−2ec))^−4 times (sum_ell exp(−ell²))². Trace order for positive operators via min-max. For exact rational upper: eps'(k)<1/k, A<(1+Rhi)^10 ((16+2Rhi)/14)^16; ec(2)>1,ec(14)>2 by exact cosh bounds; hence Z2 upper=Aup²(4/3)^20(16/15)^32*9. If joint endpoints weighted by |Kij|²/Tr K², event fraction is >=2 |K01|²/Tr K² >10^−20 in the full neutral Gauss sector. Executed rational stronger lower approx 6.6799007e−20; conservative, no precision claim. First attempted stronger 10^−18 assertion failed under these coarse estimates, corrected to exactly established 10^−20 without altering model. Floating evaluation of actual comparator bound stronger ~2.21e−13, not interval certified.

For full matter basis and pure flux projection P_F onto both |E|<=F, Q=1−P_F, exact difference in squared HS trace Z2−||P_F K P_F||_HS² <=2 Tr(QK²Q)<=2||C|| Tr(QCQ). Product rotor union bound gives normalized upper 4 A² matter_Z1 rotor_Z1 * tail, tail=sum_|ell|>F exp(−ell²/2) <=2 exp(−(F+1)²/2)/(1−exp(−(2F+3)/2)). Divide by Zlower=(1−meanX)^2 (vacuum diagonal trial lower via Jensen, D>=1). Rational e^(−1/2)<2/3, matter_Z1 < 2^20(4/3)^32, rotor_Z1<5 give relative squared trace loss <10^−15 at F=14; exact conservative float 2.9619e−17. This is also an event-probability absolute error bound when all matter states retained: restricted joint weights are exactly conditional full weights with both endpoints in P_F. F=1,2 numerical basis is NOT certified by this coarse bound, and signed matter/profile truncation requires further separate error estimates. Not a finite-coupling charged gap proof.

## 3. Same-measure event process, entropy, and quantum response

Let rho=K²/Z2 in the auxiliary K representation, p_ij=|Kij|²/Z2, pi_i=sum_j p_ij=rho_ii; R_ij=p_ij/pi_i (here R_ij denotes transition, distinct from R=(pi/e)^2). This is exact two-endpoint transfer law and its reversible Markov extension; basis readout and extension are declared instrument, not forced by the native action. A CPTP induced measure-and-prepare map has Kraus sqrt(R_ij)|j><i| and diagonal stationary pi; no extra rate or reset parameter, but physical environment/clock realization still unproved. K Hermitian, p_ij=p_ji exactly, so detailed balance. For arbitrary start p, p'=pR, one-step entropy production KL(p_i R_ij || p'_j R_ji)=D(p||pi)−D(p'||pi)>=0 by detailed balance. Stationary zero entropy production and signed current, even though event rate is strictly positive. General irreducibility not established; finite QMC creates spurious tiny edges so do not infer true mixing time or uniqueness. At stationarity entropy *rate of record* is sum pi_i H(R_i), not entropy production. Flux event = changed E0 or E1, mean absolute flux and signed flux measured from p_ij. Electric-center entropy H(pi projected to E0,E1) derived from the same state. Entropy and event rates dimensionless per transfer readout; no conversion to seconds. The auxiliary K representation is isospectral to symmetric A=MGM, not automatically equal to the physical A-representation flux measurement at g!=0. Must justify readout in any operational physical identification.

QMC 2^12 coarse, 2^13 each two independent scrambles, F=1,2, selected parity p=0 and p=1 (separate symmetry sectors). No t_ref offset used in normalized probabilities. Selected results seed 271828 fine:
| control/subspace | dim | flux activity | record entropy/step | electric-center pair entropy | mean H3,H5 counts |
|---|---:|---:|---:|---:|---|
| gradient hopping off, g=0, F1 p0, diagonal link term retained |73|.0000944|.000876|.728559|0,0|
| hopping on, g=0, F1 p0 |73|.118087|.564668|.936982|0,0|
| hopping on, g=1, F1 p0 |73|.111875|.530661|.924924|0,0|
| g=1 signed extended, F1 p0 |457|.112057|.533442|.926478|.0006894,.0008768|
| g=1 signed extended, F2 p0 |899|.115965|.554783|.953066|.0007661,.0009779|
| g=1 signed extended, F1 p1 |444|.230555|.970305|1.653787|.01630,.01943|

The exact uncoupled diagonal control has no events; residual .0000944 explicitly measures quadrature artifacts, not physical activity. F2 p0 two-scramble activity difference .00038653, entropy difference .00124455, largest eigenvalue difference .00050876. F2 p0 mean absolute flux .171069, signed flux zero to 1e−16, individual link H .74070/.74071 and mutual information .52835. Two starts concentrated at largest pi or uniform; KL initial .349497 or 7.200784, after 128 numerical steps .003168 or .168414. Exact KL identity checked for first step and monotonic sequences. P3/P5 counts are auxiliary free-basis occupation, not the hidden-source power, native prepared bias or observed particle abundance. For independent copies of this entire gauge-neutral cell, tensor product gives exact additive boundary-center entropy and additive mean activity. If area is declared two link units per cell, coefficient H_pair/2~.47653 nats/link for F2 p0; diagonal control already has H_pair/2~.36428 even at zero activity. Neither coefficient is universal, no horizon geometry or Planck area derived.

Same rho, q0=E0−E1, diagonal readout variance Var(q0) and BKM covariance computed from L(p_i,p_j) of spectral probabilities times |<i|q0|j>|² minus mean². Logarithmic mean <= arithmetic yields BKM<=Var; independent Gibbs source exp(log rho+t q0) derivative checked in 73-dimensional subset. F2 p0 variance ~.0514, BKM ~.0245; different even though based on SAME rho, because q0 not conserved individually under hopping. F1 p1 variance .386309, BKM .327619. This is not the physical electromagnetic residue or a selected KMS preparation/temperature. No autonomous persistent entropy current derived; the reversible activity result is precise.

## 4. T2 same-measure link-work calculation

Independent scale variation: set spatial gradient coefficient to L/a², all onsite primitive constants and rotor inertia fixed, reference basis unchanged; conditional volume V=a³ in arbitrary cell-volume units. This is a declared background family, not a derivation of expansion. Use rho_a=K_a²/Z_a, transfer energy H_a=−log(K_a/t_ref), F=−(log Z_a)/2 with K_a normalized by t_ref, U=Tr rho H_a, S=−Tr rho log rho. Thus F=U−S/2, dimensionless two-step Gibbs relation, no assumption of actual thermodynamic temperature. K'_a w.r.t ln a = G^(1/2) [2 L/a² exp(−Vsite−L/a²)] G^(1/2)>=0. Therefore dF/d ln a=−Tr(K K')/Z <=0 and PV=−(1/3)dF/d ln a>=0. Exact full-space expression valid for a>0 by Gaussian domination; compactness/differentiability follow positive stiffness comparator and bounded polynomial insertions. For u=a^−2, dF/du>0 at u=0 (nonzero L on full support); dominated differentiation also there, so PV~(2/3) F_u(0)/a², pressure ~a^−5. This is not a constant negative-pressure fluid. A separate kinetic/metric action and physically normalized absolute energy needed before cosmological evolution. No observational comparison is possible for this dimensionless scale family and no 9/13 identification asserted; retain project exact look-elsewhere result.

Numerical same-reference Gaussian importance integration uses B diag b+R(a^−2−1) and offdiag c/a²; actual derivative computed by feature-weighted Gram of 2L/a², PSD. Test Udot=Fdot−2 Cov_rho(H,E_dot), Sdot=2(Udot−Fdot); balance Udot−Sdot/2+3PV=0 checked. Common random finite difference using a exp(±10^−4) in 73-dim control gives independent Fdot agreement ~6.4e−4 or better. In 457-dim g=1 F1 p0 at a=1,1.5,2,4: dimensionless PV 3.325323,1.942375,1.232566,.353666; S .901837,1.147980,1.265658,1.409179; Udot −9.59719,−5.58956,−3.53060,−1.00798. Two-scramble uncertainty retained; energy offsets relative free reference not positive mass or cosmological density. T2 gap remains derive physical scale kinetic action plus identifiable absolute stress and a real-data observable.

## 5. Manager register / next concrete test
T1-QO-spatial-clock owner Entropy Dynamics, checker Exact Certification / J1 integration: verify rational loop and flux-cutoff proof independently; test actual event instrument from common active spatial action, not infer from symmetric kernel alone. Inputs native 28-mode cyclic or proved reduction, finite-step transfer, signed Gauss, physical rotor/clock measure. Closure: independently reproduced full-space event rate and entropy production, derived physical time and area normalization, not only conditional instrument. T1-QO-charged next: use same spatial finite-step auxiliary basis with background −2/site, include both charge-4 all-number circular dark vectors and transverse polarized/hidden pair sectors, bound Galerkin complements and compare against actual polarization-dependent virtual recoil. This neutral loop result does not resolve the charge-four splitting. T2-Stepscale owner T1/T2 with E2/L2, checker V1: compare reciprocal clock and scale background using same action, deliver actual normalized stress-energy and evolution. T2 9/13 remains unselected. No original source, RH, schedule or protected workflow changes. No qualifying notification candidate.

## 6. Reproduction and exact recorded output
Copy the five code blocks below to filenames indicated. Extract native source using `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py`. Need numpy/scipy, Python standard library. Run from same directory `OPENBLAS_NUM_THREADS=1 python -u entropy_spatial_step_clock.py nov7.py`, `OPENBLAS_NUM_THREADS=1 python entropy_spatial_clock_certificate.py`, `OPENBLAS_NUM_THREADS=1 python -u entropy_spatial_step_stress.py nov7.py`. These final executions all exited 0, reached assertions passed. Geometry bound tr M<5/7 inherited from V1 exact native reconstruction; reproduce cert.py from V1 171252Z REPLAY.b64 for that assumption. Code dependencies below retain only needed source prefixes from own prior replay. QMC estimates are not certified error intervals or laboratory observations. Full stdout follows, including control/refinement and starts.

### entropy_spatial_step_clock.py
```python
"""Conditional two-link finite-step Gauss transfer and reversible event clock.
Run OPENBLAS_NUM_THREADS=1 python -u entropy_spatial_step_clock.py nov7.py.
Native tensors only; no target-based input. Numerical QMC, not a certificate.
"""
import math,sys,itertools
from pathlib import Path
import numpy as np
from scipy.stats import qmc
from scipy.special import ndtri
from scipy.linalg import eigh
exec(Path(__file__).with_name("entropy_contact_finite_parity.py").read_text().split("def matrices(")[0])
r=float(r);rr=r*r
mu=np.repeat([18.,16.],4);k=np.r_[np.repeat(2.,5),mu]
# Diagonal part of both links is included in oscillator reference.
ks=k+2*rr
b=np.sqrt(ks*(rr+ks/4));eps=np.arccosh(1+ks/(2*rr))
qmode=np.r_[np.ones(5,int),np.full(8,2,int)]
print("reference vertex/hidden widths",b[[0,5,9]],"steps",eps[[0,5,9]],flush=True)

# Profiles are labelled (+ polynomial,- polynomial); each is a single
# normalized complex Hermite basis feature, or an orthonormal pair profile.
# Neutral states; plus/minus pair profiles supported on disjoint matter modes.
def profiles():
    v=[(s,i,int(chars[i]),1,eps[i]) for s in range(2) for i in range(5)]
    h=[(s,i,int(chars[i]),2,eps[i]) for s in range(2) for i in range(5,13)]
    # Normalized pure two-particle form T_a(u,u)/sqrt(2 tr T_a^2).
    # Cross P3/P5 tensors need not be orthogonal in the 5-mode projection;
    # use orthonormal basis of their span via SVD, separately by parity.
    pair=[]
    for c in range(4):
        z=T[chars[5:]==c].reshape(-1,25)
        _,s,Vh=np.linalg.svd(z,full_matrices=False)
        for j,t in enumerate(Vh[s>1e-12]):
            for site in range(2):pair.append((site,t.reshape(5,5),c,2,2*eps[0]))
    return v,h,pair
v,h,pair=profiles()
# All neutral 0 and +/- one-vertex, hidden pair, and selected signed
# two-vertex/one-hidden profiles. No same-mode neutral pair is represented
# by a naive product: u*conj(u)-1 is the normalized Hermite polynomial.
def basis(c,F,extended):
    ms=[(None,None)] if c==0 else []
    ms += [(i,j) for i in v for j in v if i[2]^j[2]==c]
    if extended:
        ms += [(i,j) for i in h for j in h if i[2]^j[2]==c]
        ms += [(i,j) for aa,bb in ((pair,h),(h,pair)) for i in aa for j in bb if i[2]^j[2]==c]
    st=[]
    for idx,(i,j) in enumerate(ms):
        ch=0 if i is None else i[3]*(i[0]==0)-j[3]*(j[0]==0)
        # G0 at each site: e_out-e_in=q_site. A0 fixed to 0, A1=Phi.
        for f in range(-F,F+1):
            e0=f+ch
            if abs(e0)>F: continue
            energy=(0 if i is None else i[4]+j[4])+(e0*e0+f*f)/2
            st.append((idx,e0,f,energy))
    return ms,np.array(st)

def draw(pow,seed,g,spatial,scale=1.):
    # Gauge fix A0=0, A1=Phi. Independent complex normals, E |u|²=1.
    raw=qmc.Sobol(53,scramble=True,seed=seed).random_base2(pow)
    phi=2*np.pi*raw[:,0];a=ndtri(np.clip(raw[:,1:],1e-15,1-1e-15))
    x=(a[:,:26]+1j*a[:,26:])/np.sqrt(2)
    x=x.reshape(-1,2,13)
    # In fixed holonomy the Gaussian covariances are 2x2 blocks:
    # B=[[b,-c*],[-c,b]], c=r²/2(1+exp(-i q Phi)).
    bc=b+rr*(scale**-2-1)
    c=spatial*rr/(2*scale**2)*(1+np.exp(-1j*phi[:,None]*qmode))
    det=bc*bc-abs(c)**2
    assert det.min()>0
    # y0 covariance b/det; y1 conditional mean c*y0/b and residual 1/b.
    x[:,0,:]*=np.sqrt(bc/det)
    x[:,1,:]=x[:,1,:]/np.sqrt(bc)+c*x[:,0,:]/bc
    # Onsite cubic integrated by shifting the conditional hidden Gaussians.
    hv=g*np.einsum("aij,nsi,nsj->nsa",T,x[:,:,:5],x[:,:,:5])
    m0=(bc[5:]*hv[:,0,:]+c[:,5:].conj()*hv[:,1,:])/(2*det[:,5:])
    m1=(c[:,5:]*hv[:,0,:]+bc[5:]*hv[:,1,:])/(2*det[:,5:])
    gain=np.real(np.sum(hv[:,0,:].conj()*m0+hv[:,1,:].conj()*m1,axis=1))/2
    exponent=-np.sum(abs(hv)**2,axis=(1,2))/4+gain
    assert exponent.max()<1e-10
    x[:,0,5:]+=m0;x[:,1,5:]+=m1
    # Normalized reference Gaussian expectation; multiply determinant ratio.
    # Two complex coordinates per mode, det(bI)/det(B).
    weight=np.exp(exponent+np.sum(np.log(b*b/det),axis=1))
    # Link potential L at a=1, gradient with respect to log(a)
    # of -V(a) = 2*L/a². Fixed reference basis throughout.
    L=rr/2*np.sum(abs(x[:,1,:]-x[:,0,:])**2+
                 abs(x[:,0,:]-np.exp(1j*phi[:,None]*qmode)*x[:,1,:])**2,axis=1)
    return x*np.sqrt(b)[None,None,:],phi,weight,L

def feature(x,i):
    s,m=i[:2]
    if np.ndim(m)==0:return x[:,s,m]
    return np.einsum("ij,ni,nj->n",m,x[:,s,:5],x[:,s,:5])/np.sqrt(2)

def matrix(c,F,extended,pow,seed,g=1,spatial=1,scale=1.,derivative=False):
    ms,st=basis(c,F,extended);n=len(st)
    x,phi,w,L=draw(pow,seed,g,spatial,scale)
    A=[]
    for i,j in ms:
        if i is None:val=np.ones(len(x),complex)
        elif np.ndim(i[1])==np.ndim(j[1])==0 and i[0]==j[0] and i[1]==j[1]:
            val=abs(feature(x,i))**2-1
        else:val=feature(x,i)*feature(x,j).conj()
        A.append(val)
    X=np.column_stack(A)[:,st[:,0].astype(int)]
    X*=np.exp(1j*phi[:,None]*st[:,2])*np.exp(-st[:,3]/2)*np.sqrt(w[:,None]/len(w))
    # Exact conjugation symmetry permits real part, no clipping.
    K=(X.conj().T@X).real
    assert np.max(abs(K-K.T))<1e-11
    d,U=eigh(K)
    assert d.min()>-1e-11
    if derivative:
        Xd=X*np.sqrt(2*L/scale**2)[:,None]
        Kd=(Xd.conj().T@Xd).real
        assert np.linalg.eigvalsh(Kd).min()>-1e-11
        return K,d,U,Kd
    return K,d,U,ms,st

def entropy(p):
    p=np.asarray(p);p=p[p>0];return float(-p@np.log(p))
def metrics(K,d,U,ms,st,l=2):
    # For l=2 the classical stationary two-slice squared-transfer path
    # has exactly the diagonal marginal of rho=K²/Tr K².
    A=K*K;Z=A.sum();P=A/Z;pi=P.sum(1);R=P/pi[:,None]
    assert abs(pi.sum()-1)<1e-12 and np.max(abs(pi@R-pi))<1e-12
    assert np.max(abs(P-P.T))<1e-14
    s=st[:,1:3];delta=s[None,:,:]-s[:,None,:]
    event=np.any(delta!=0,axis=2)
    flux=np.sum(abs(delta),axis=2)
    rate=float(np.sum(P*event));J=np.sum(P[:,:,None]*delta,axis=(0,1))
    assert np.max(abs(J))<1e-12
    # Full endpoint entropy, event activity, entropy of electric boundary.
    e,inv=np.unique(s,axis=0,return_inverse=True)
    pc=np.bincount(inv,weights=pi)
    H0=entropy(np.bincount((s[:,0]-s[:,0].min()).astype(int),weights=pi))
    H1=entropy(np.bincount((s[:,1]-s[:,1].min()).astype(int),weights=pi))
    hpair=entropy(pc);hrecord=sum(pi[i]*entropy(R[i]) for i in range(len(pi)))
    p0=np.eye(1,len(pi),np.argmax(pi)).ravel()
    p1=np.ones(len(pi))/len(pi)
    kl=[]
    for p in (p0,p1):
        D=lambda p:float(np.sum(p[p>0]*np.log(p[p>0]/pi[p>0])))
        pnext=p@R;fwd=p[:,None]*R;rev=pnext[None,:]*R.T
        nz=fwd>0
        sigma=np.sum(fwd[nz]*np.log(fwd[nz]/rev[nz]))
        assert abs(sigma-(D(p)-D(pnext)))<1e-10
        print("one-step entropy production",float(sigma),"initial relative entropy",D(p),flush=True)
        out=[]
        for n in (0,1,2,4,8,16,32,128):
            if not out:prev=0
            p=p@np.linalg.matrix_power(R,n-prev)
            out.append(D(p));prev=n
        assert np.max(np.diff(out))<1e-10
        kl.append(out)
    h3=[];h5=[]
    for i,j in ms:
        h3.append(sum(int(np.ndim(t[1])==0 and 5<=t[1]<9) for t in (i,j) if t is not None))
        h5.append(sum(int(np.ndim(t[1])==0 and 9<=t[1]<13) for t in (i,j) if t is not None))
    i=st[:,0].astype(int);n3=np.asarray(h3)[i];n5=np.asarray(h5)[i]
    print("n,Z,top energies relative",len(pi),Z,(-np.log(d[-5:][::-1])).tolist(),
          "flux activity",rate,"mean abs flux",float(np.sum(P*flux)),
          "signed current",J.tolist(),"stationary entropy production",0.,
          "H electric pair",hpair,"H links",[H0,H1],"I links",H0+H1-hpair,
          "H clock state/transition",entropy(pi),hrecord,"KL starts",kl,
          "hidden basis counts P3/P5",[float(pi@n3),float(pi@n5)],
          "edge probs",list(zip(e.astype(int).tolist(),pc.tolist())),flush=True)
    # A diagonal site-charge probe q0=E0-E1. Same quantum state rho=K²/Z.
    # Classical readout variance differs from Kubo-Mori quantum response.
    q=s[:,0]-s[:,1];mean=pi@q;var=pi@(q-mean)**2
    prob=d*d/Z
    QQ=U.T@(q[:,None]*U)
    lp=np.log(prob);D=lp[:,None]-lp[None,:]
    L=np.divide(prob[:,None]-prob[None,:],D,out=(prob[:,None]+prob[None,:])/2,where=abs(D)>1e-9)
    B=np.sum(L*QQ**2)-mean*mean
    assert -1e-10<=B<=var+1e-10
    print("same quantum state site signed charge mean,variance,BKM",mean,var,B,flush=True)
    # Finite-difference quantum Gibbs-source response in the 73-dim check.
    if len(pi)<100:
        def response(t):
            z,W=eigh(np.diag(lp)+t*QQ)
            p=np.exp(z-z.max());p/=p.sum()
            return p@np.diag(W.T@QQ@W)
        fd=(response(1e-4)-response(-1e-4))/2e-4
        assert abs(fd-B)<1e-8
        print("BKM independent source derivative",fd,flush=True)
    return np.array([rate,hpair,hrecord,pi@n3,pi@n5]),d

print("number pair profiles",len(pair),"T norms",[np.linalg.norm(T[:4]),np.linalg.norm(T[4:])],flush=True)
for c,F,ext,g,sp in [(0,1,False,0,0),(0,1,False,0,1),(0,1,False,1,1),
                     (0,1,True,1,1),(0,2,True,1,1),(1,1,True,1,1)]:
    print("case parity F extended gain spatial",c,F,ext,g,sp,flush=True)
    ans=[]
    for p,seed in [(12,314159),(13,271828),(13,161803)]:
        K,d,U,ms,st=matrix(c,F,ext,p,seed,g,sp)
        ans.append(metrics(K,d,U,ms,st))
    print("refinement observable abs coarse/fine",abs(ans[0][0]-ans[1][0]).tolist(),
          "scramble diff",abs(ans[1][0]-ans[2][0]).tolist(),
          "largest eig difference",float(abs(ans[1][1][-1]-ans[2][1][-1])),flush=True)
print("ALL REACHED ASSERTIONS PASSED; conditional gauge transfer and measured-path Markov model.",flush=True)
```

### entropy_spatial_clock_certificate.py
```python
"""Elementary rational certificate for a nonzero vacuum loop event.
Uses V1 exact native tr(sum T_a^2)<5/7 and finite step r=pi/e.
No numerical target or fitted input. Also computes deterministic free
Fourier controls and conservative flux-cutoff trace bound estimates.
"""
from fractions import Fraction as F
from math import factorial,pi,e,sqrt,exp,cos
from scipy.integrate import quad
import numpy as np

# Machin pi enclosure, alternating arctan; factorial positive tail for e.
def atan_bounds(x,n):
    s=sum((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n))
    nxt=s+(-1)**n*x**(2*n+1)/F(2*n+1)
    return min(s,nxt),max(s,nxt)
a,b=atan_bounds(F(1,5),12);c,d=atan_bounds(F(1,239),5)
pl,pu=16*a-4*d,16*b-4*c
el=sum(F(1,factorial(j)) for j in range(16))
eu=el+F(17,16*factorial(16))
Rlo,Rhi=F(133,100),F(134,100)
assert Rlo<(pl/eu)**2<(pu/el)**2<Rhi

# b_v^2=(1+R)(1+3R), hidden b^2=(mu+2R)(mu/4+3R/2).
bl=(1+Rlo)*(1+3*Rlo);bu=(1+Rhi)*(1+3*Rhi)
avlo,avhi=F(3,20),F(4,25);ahhi=F(1,50)
assert avlo<Rlo**2/bu<Rhi**2/bl<avhi
assert Rhi**2/((16+2*Rlo)*(4+3*Rlo/2))<ahhi
# Free determinant ratio D(Phi)=(1-av cos^2(Phi/2))^-5
# times (1-ah cos^2(Phi))^-4 per quartet. Every Fourier coefficient
# nonnegative. Retain first two binomial terms of vertex factor.
coef1=5*avlo/4+15*avlo**2/4
Dmax=(1-avhi)**-5*(1-ahhi)**-8
# Exact local hidden shift integration gives W=e^-X, 0<=X<=sum |h|²/4.
# Each site proper complex vertex Gaussian variance s=b/(b²-|c|²).
# E(sum |h|²/4) = s² tr M <= (5/7)/(b_v²(1-av)²), both sites included.
meanX=F(5,7)/(bl*(1-avhi)**2)
lower=coef1-Dmax*meanX
assert lower>F(1,100)
print("R bounds",Rlo,Rhi,"av,ah bounds",avlo,avhi,ahhi)
print("free c1 lower",coef1,float(coef1),"Dmax",Dmax,float(Dmax))
print("mean X upper",meanX,float(meanX),"interacting c1 lower",lower,float(lower))
# Normalized by reference vacuum t_ref: K_{vac,ell=0;vac,ell=1}
# = exp(-1/2) c1. exp(-1/2)>1/2 follows e<4.
assert eu<4
print("exact normalized K01 lower",lower/2,float(lower/2))

# Rigorous positive full-basis rate, not merely a finite compression.
# e'(k)=1/sqrt(k(k+4R))<1/k gives e^(eps_s-e_c)<k_s/k_c.
# e_c(2)>1 and e_c(14)>2 by the rational hyperbolic bounds:
# cosh(1)<25/16, cosh(2)<4, while 1+2/(2R)>25/16
# and 1+14/(2R)>4. For cosh(1)<25/16, sum factorial series
# to 1/6! with geometric remainders; cosh(2)=2cosh(1)^2-1<4.
cl=sum(F(1,factorial(2*j)) for j in range(4))
cu=cl+F(90,89*factorial(8))
assert cu<F(25,16) and 2*cu*cu-1<4
assert 1+1/Rhi>F(25,16) and 1+7/Rhi>4 and el>2
Aup=(1+Rhi)**10*((16+2*Rhi)/14)**16
Z2up=Aup*Aup*F(4,3)**20*F(16,15)**32*9
rate_exact=2*(lower/2)**2/Z2up
assert rate_exact>F(1,10**20)
print("exact full-basis rate > 1e-20; stronger rational lower float",
      float(rate_exact),"Z2 upper",float(Z2up))
# Rigorous pure flux cutoff certificate, weaker than floating diagnostics.
# e>9/4 means exp(-1/2)<2/3. e_c>1,2 imply q_c<1/2,1/4.
assert el>F(9,4)
matter1up=F(2)**20*F(4,3)**32
zlo=(1-meanX)**2
for f in (8,10,12,14):
    tail=2*F(2,3)**((f+1)**2)/(1-F(2,3)**(2*f+3))
    loss=4*Aup*Aup*matter1up*5*tail/zlo
    print("exact conservative F",f,"relative HS squared loss upper",float(loss))
    if f==14:assert loss<F(1,10**15)

# Numerical deterministic 1D Fourier controls (not the proof).
R=(pi/e)**2;mu=np.repeat([18.,16.],4);k=np.r_[np.repeat(2.,5),mu]
ks=k+2*R;bs=np.sqrt(ks*(R+ks/4));q=np.r_[np.ones(5),np.full(8,2)]
def D(phi):
    return np.prod(1-R**2/bs**2*np.cos(q*phi/2)**2)**-1
cs=[quad(lambda p:D(p)*np.cos(n*p),0,pi,epsabs=1e-12)[0]/pi for n in range(5)]
print("free Fourier c0..4",cs,"meanX tighter loss bound",cs[0]*float(meanX))
# Independent free comparator C: drop spatial gradient, soften mu by 2;
# sum over all matter+rotor states without Gauss projection (upper bound).
# In full Hilbert space K<=C; comparator leading value relative to t_ref A.
step=lambda k:np.arccosh(1+k/(2*R))
ec=step(np.r_[np.repeat(2.,5),mu-2])
A=exp(2*np.sum(step(ks)-ec))
matter_z1=np.prod((1-np.exp(-ec))**-4)
matter_z2=np.prod((1-np.exp(-2*ec))**-4)
zrot1=sum(exp(-j*j/2) for j in range(-30,31))
zrot2=sum(exp(-j*j) for j in range(-30,31))
Ctrace=A*matter_z1*zrot1**2
C2trace=A*A*matter_z2*zrot2**2
print("comparator relative norm,Z1,Z2",A,Ctrace,C2trace)
print("full basis event fraction lower (numerical evaluation of bound)",2*(float(lower)/2)**2/C2trace)
# For Q_F complement of flux cutoff, K<=C, ||K||<=||C||.
# ||K||_HS²-||P_F K P_F||_HS² <=2||C|| Tr(Q_F C).
# Union bound over two rotor links, |j|>F. Bound omitted Gaussian
# sum by geometric tail from monotonic increments, not finite sum.
for f in (1,2,3,4,5,6,7,8,9,10):
    tail=2*exp(-(f+1)**2/2)/(1-exp(-(2*f+3)/2))
    delta=4*A*A*matter_z1*zrot1*tail
    # The known pair of vacuum trial states gives Z>=2*|K01|².
    # More useful lower Z>= diagonal vacuum Rayleigh via Jensen.
    # D>=1, E exp(-X)>=exp(-meanX) >=1-meanX.
    zlo=(1-float(meanX))**2
    print("F",f,"relative squared-trace loss upper",delta/zlo,
          "absolute loss upper",delta)
print("ALL EXACT RATIONAL ASSERTIONS PASSED; other printed values diagnostic.")
```

### entropy_spatial_step_stress.py
```python
"""Same-measure finite-step stress and entropy balance, conditional T2.
OPENBLAS_NUM_THREADS=1 python -u entropy_spatial_step_stress.py nov7.py
"""
exec(open(__file__.replace("entropy_spatial_step_stress.py","entropy_spatial_step_clock.py")).read().split('print("number pair profiles"')[0])

def thermo(a,pow,seed,extended):
    K,d,U,D=matrix(0,1,extended,pow,seed,1,1,a,True)
    assert d.min()>0
    E=-np.log(d);p=d*d/np.sum(d*d)
    Z=np.sum(d*d);F=-np.log(Z)/2;Umean=p@E
    S=entropy(p)
    assert abs(F-Umean+S/2)<1e-12
    dd=np.diag(U.T@D@U)
    ed=-dd/d
    Fd=p@ed
    Udot=Fd-2*p@((E-Umean)*ed)
    Sdot=2*(Udot-Fd)
    assert abs(Fd+np.sum(K*D)/Z)<1e-10
    assert Fd<0
    return np.array([F,Umean,S,-Fd/3,Udot,Sdot,Z])
for ext in (False,True):
    for a in (1.,1.5,2.,4.):
        out=[]
        for seed in (271828,161803):
            out.append(thermo(a,13,seed,ext))
        a0=out[0]
        if not ext:
            dl=1e-4
            f1=thermo(a*np.exp(dl),13,271828,ext)
            f2=thermo(a*np.exp(-dl),13,271828,ext)
            fd=(f1-f2)/(2*dl)
            print("log-a derivative comparison F,U,S",fd[:3].tolist(),
                  "analytic",[-3*a0[3],a0[4],a0[5]],flush=True)
        print("a,extended",a,ext,"F,U,S,pV,Udot,Sdot,Z",a0.tolist(),
              "scramble diff",abs(out[0]-out[1]).tolist(),
              "identity Udot-T Sdot+3pV",float(a0[4]-.5*a0[5]+3*a0[3]),flush=True)
print("ALL REACHED ASSERTIONS PASSED. No cosmological scale equation or units chosen.")
```

### entropy_contact_finite_parity.py
```python
"""Native full-coordinate isolated site in parity-adapted Fock basis.
Includes exterior coupling to rigorously bounded tail. Conditional canonical model.
OPENBLAS_NUM_THREADS=1 python -u entropy_contact_finite_parity.py nov7.py
"""
import sys,itertools,math
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,LinearOperator,expm_multiply
exec(Path(__file__).with_name('entropy_nonrwa_density.py').read_text().split('@lru_cache(None)')[0])
omega0=np.sqrt(2.);Om=np.sqrt(np.repeat([18.,16.],4))
qframe=U.T@V
T0=np.einsum('aij,iu,jv->auv',T,qframe,qframe)
chi=np.array([0,0,1,2,3]);pairs=np.bitwise_xor.outer(chi,chi)
new=[]
for s0 in range(2):
 basis=[]
 for h in range(4):
  z,sv,_=np.linalg.svd(T0[4*s0:4*s0+4][:,pairs==h],full_matrices=False)
  assert sv[0]>1e-4 and max(sv[1:],default=0)<1e-12
  basis.append(z[:,0])
 Q=np.array(basis);assert np.linalg.norm(Q@Q.T-np.eye(4))<1e-11
 new.extend(np.einsum('ab,bij->aij',Q,T0[4*s0:4*s0+4]))
T=np.array(new);chars=np.r_[chi,np.tile(np.arange(4),2)]
assert max(abs(T[a][pairs!=chars[5+a]]).max() for a in range(8))<1e-12
T[abs(T)<1e-13]=0 # exact parity zeros numerically identified; report error
M=np.einsum('aij,ajk->ik',T,T);assert np.max(abs(M-np.diag(np.diag(M))))<1e-12
print('parity adapted T nnz',np.count_nonzero(T),'M',np.diag(M).tolist(),flush=True)
weights=(1,)*5+(2,)*8;freq=np.r_[np.repeat(omega0,5),Om]
omega2=np.tile(freq,2);signed=np.r_[weights,-np.array(weights)]
chars2=np.tile(chars,2)
@lru_cache(None)
def configs(q,j=0):
 if j==13:return ((),) if q==0 else ()
 return tuple((k,)+v for k in range(q//weights[j]+1) for v in configs(q-k*weights[j],j+1))
@lru_cache(None)
def par(a):
 h=0
 for i,j in enumerate(a):
  if j%2:h^=int(chars[i])
 return h
def X(i,dag=False):return [(i,1 if dag else -1),(13+i,-1 if dag else 1)]
def termset(normal):
 terms={}
 def add(c,factors):
  for ops in itertools.product(*factors):
   # sort normal ordered monomials within each creation/destruction block
   if normal:ops=tuple(sorted(ops,key=lambda p:(-p[1],p[0])))
   assert sum(signed[i]*z for i,z in ops)==0
   p=0
   for i,z in ops:p^=int(chars2[i])
   assert p==0
   terms[ops]=terms.get(ops,0.)+c
 for a in range(8):
  ij=np.argwhere(T[a]!=0)
  for i,j in ij:
   c=-T[a,i,j]/(2*omega0*np.sqrt(Om[a]))
   add(c,[X(5+a,True),X(i),X(j)]);add(c,[X(i,True),X(j,True),X(5+a)])
  for i,j in ij:
   for k,l in ij:
    add(T[a,i,j]*T[a,k,l]/(4*omega0**2),[X(i,True),X(j,True),X(k),X(l)])
 return {k:v for k,v in terms.items() if abs(v)>1e-15}
# Efficient alternative: construct normal-order polynomial, then add exact
# Wick correction D = X† M X/omega² - Tr(M)/(2omega²).
base=termset(True)
wick={}
for i in range(5):
 for op in itertools.product(X(i,True),X(i)):
  wick[op]=wick.get(op,0.)+M[i,i]/omega0**2
const=-np.trace(M)/(2*omega0**2)
```

### entropy_nonrwa_density.py
```python
"""Conditional NOV7 charge-background Galerkin calculation, full coordinate
pair creation retained. No experimental input or frozen rails.
OPENBLAS_NUM_THREADS=1 python -u entropy_nonrwa_density.py nov7.py
"""
import sys,hashlib,itertools,math
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
assert 'Delta' not in s and 'eta' not in s
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
w,U=eigh((s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)])
U=U[:,abs(w-2)<1e-9];assert U.shape[1]==5
R=s['C']@s['Plinear']@U
P=np.column_stack([eigh(s['P'+str(k)])[1][:,-4:] for k in (3,5)])
T=np.einsum('fa,fi,fj->aij',P,R,R);r=s['r'];r2=r*r
g=s['geom']['dodecahedron'];V=np.zeros((50,5));V[g['v_offset']:g['v_offset']+g['V']]=s['whiten'](s['harmonic_moments'](g['points'])[:,3:])
assert np.linalg.norm(U@U.T@V-V)<1e-10
omega=np.sqrt(np.array([2.,18.,16.])+2*r2)
```

### Final clock stdout
```text
parity adapted T nnz 44 M [0.13746779958527935, 0.13746779958527916, 0.12739440061214757, 0.12739440061214738, 0.12739440061214807]
reference vertex/hidden widths [ 3.41981754 11.59472874 10.58748846] steps [1.66939889 2.85753932 2.76731585]
number pair profiles 16 T norms [np.float64(0.08673849655105469), np.float64(0.8059747106597478)]
case parity F extended gain spatial 0 1 False 0 0
one-step entropy production 9.250811533160226e-05 initial relative entropy 0.26718470221978646
one-step entropy production 0.020308925589975282 initial relative entropy 3.5762561434374764
n,Z,top energies relative 73 1.3063030255398473 [-1.6560792359082956e-05, 0.9998572580780739, 0.9999512282707533, 3.2896602739941834, 3.3053140509404195] flux activity 0.00020067992088494265 mean abs flux 0.0003965900107973213 signed current [5.505714157152952e-21, -8.576208590949791e-21] stationary entropy production 0.0 H electric pair 0.7285390242495905 H links [0.6713463387651644, 0.6713474405957717] I links 0.6141547551113454 H clock state/transition 0.8807568329212446 0.0018766326931673799 KL starts [[0.26718470221978646, 0.2670921941044547, 0.2670216039441613, 0.2669007448533499, 0.26669491375537946, 0.266340359779616, 0.26571180328137095, 0.26255890930334197], [3.5762561434374764, 3.5559472178475016, 3.5363901596780885, 3.499340949806036, 3.432402048152313, 3.3206597675814287, 3.1538495228425782, 2.641830449317789]] hidden basis counts P3/P5 [0.0, 0.0] edge probs [([-1, -1], 0.10547268449319833), ([-1, 0], 0.0024839560447669955), ([0, -1], 0.0024842338935418366), ([0, 0], 0.7791182511369857), ([0, 1], 0.0024842338935418375), ([1, 0], 0.002483956044766996), ([1, 1], 0.10547268449319837)]
same quantum state site signed charge mean,variance,BKM -1.0842021724855044e-19 0.009936379876617668 0.009895435275126572
BKM independent source derivative 0.009895435291093886
one-step entropy production 7.82470413415771e-06 initial relative entropy 0.2670645565714639
one-step entropy production 0.0036200559556580436 initial relative entropy 3.581910016759684
n,Z,top energies relative 73 1.3061258105253535 [-8.14874903278137e-07, 0.9999667876927354, 0.9999720292988011, 3.3103132388515992, 3.3184358377824323] flux activity 9.442904744022697e-05 mean abs flux 0.00019255519572622908 signed current [9.744058368903955e-22, 4.111582660286372e-20] stationary entropy production 0.0 H electric pair 0.7285586867972074 H links [0.6712835924467038, 0.6713010758306469] I links 0.6140259814801434 H clock state/transition 0.8799848944276392 0.0008758898582495382 KL starts [[0.2670645565714639, 0.2670567318673297, 0.26705000501628856, 0.26703762165424827, 0.2670149193885779, 0.2669733727937683, 0.266897100715552, 0.26648891744560127], [3.581910016759684, 3.5782899608040264, 3.574695658741186, 3.5675832983646383, 3.553656608495334, 3.5269423632022976, 3.47768329672782, 3.265205000631122]] hidden basis counts P3/P5 [0.0, 0.0] edge probs [([-1, -1], 0.10545499483874267), ([-1, 0], 0.0024858237104123126), ([0, -1], 0.0024902321363801), ([0, 0], 0.7791378986289299), ([0, 1], 0.0024902321363801), ([1, 0], 0.002485823710412312), ([1, 1], 0.10545499483874267)]
same quantum state site signed charge mean,variance,BKM -1.6263032587282567e-19 0.009952111693584826 0.009901452051244479
BKM independent source derivative 0.009901452067224207
one-step entropy production 1.3675013091006144e-05 initial relative entropy 0.26708741446518963
one-step entropy production 0.00583530285201226 initial relative entropy 3.579936659237137
n,Z,top energies relative 73 1.306156830199493 [-1.7192277779747419e-06, 0.9999866826606627, 0.9999976038993833, 3.2993709101154742, 3.3094117323419945] flux activity 0.00010054956799017523 mean abs flux 0.00018792772151980024 signed current [-6.673693182077827e-21, 4.870439446712227e-21] stationary entropy production 0.0 H electric pair 0.7288386710450688 H links [0.6713307604544947, 0.6713323160679027] I links 0.6138244054773284 H clock state/transition 0.8802043589108083 0.0009357831853504642 KL starts [[0.26708741446518963, 0.2670737394520986, 0.26706212559443565, 0.2670406303281167, 0.26700039034024325, 0.26692387860127753, 0.2667774211805588, 0.26600359273468027], [3.579936659237137, 3.5741013563851247, 3.5685244127910214, 3.5580718655712356, 3.5395438167287954, 3.50947974140315, 3.465496167837613, 3.3134325420415585]] hidden basis counts P3/P5 [0.0, 0.0] edge probs [([-1, -1], 0.10545221014523501), ([-1, 0], 0.0025005020572248823), ([0, -1], 0.0025008943274226958), ([0, 0], 0.779092786940235), ([0, 1], 0.0025008943274226958), ([1, 0], 0.0025005020572248815), ([1, 1], 0.105452210145235)]
same quantum state site signed charge mean,variance,BKM -3.2526065174565133e-19 0.010002792769295154 0.009981432130616748
BKM independent source derivative 0.009981432146733867
refinement observable abs coarse/fine [0.00010625087344471568, 1.966254761687214e-05, 0.0010007428349178417, 0.0, 0.0] scramble diff [6.120520549948255e-06, 0.0002799842478614645, 5.989332710092598e-05, 0.0, 0.0] largest eig difference 9.04354020558884e-07
case parity F extended gain spatial 0 1 False 0 1
one-step entropy production 0.16434473207403372 initial relative entropy 0.3503302435287938
one-step entropy production 1.1109464530547322 initial relative entropy 2.545827286130274
n,Z,top energies relative 73 4.196491184096428 [-0.5988035443240607, 0.5153051921248392, 0.5470477853604098, 2.032226313492661, 2.0681046288044285] flux activity 0.11775710722906245 mean abs flux 0.17243629576955605 signed current [-4.1470733097570545e-18, -4.14029704617902e-18] stationary entropy production 0.0 H electric pair 0.9360601029748594 H links [0.7250192731954584, 0.7251557375075237] I links 0.5141149077281228 H clock state/transition 1.2709031916010303 0.5638710379610028 KL starts [[0.3503302435287938, 0.1859855114547602, 0.11919113030456414, 0.05687458221444461, 0.020654083406938226, 0.010749632381532743, 0.00810653685111036, 0.002495361392371178], [2.545827286130274, 1.4348808330755418, 1.023319233584318, 0.7168282996216132, 0.5857817493456186, 0.5416409313303874, 0.4835337913176706, 0.24305104512117812]] hidden basis counts P3/P5 [0.0, 0.0] edge probs [([-1, -1], 0.10932922167294495), ([-1, 0], 0.01273778914820098), ([0, -1], 0.012775215777865848), ([0, 0], 0.7303155468019765), ([0, 1], 0.012775215777865848), ([1, 0], 0.01273778914820098), ([1, 1], 0.10932922167294493)]
same quantum state site signed charge mean,variance,BKM 0.0 0.05102600985213365 0.024432878704632784
BKM independent source derivative 0.02443287872752631
one-step entropy production 0.16454688086139033 initial relative entropy 0.35091592292935986
one-step entropy production 1.099665991872004 initial relative entropy 2.5418705521059066
n,Z,top energies relative 73 4.198830301750018 [-0.598851776623283, 0.5155257056067988, 0.5468181363004239, 2.0354120754392766, 2.0489328969782] flux activity 0.11808718797835577 mean abs flux 0.17284237584227755 signed current [-2.0118726563184142e-17, 1.8112952544085958e-17] stationary entropy production 0.0 H electric pair 0.9369821056691766 H links [0.7252040312911132, 0.7252231235739945] I links 0.5134450491959311 H clock state/transition 1.273759690999481 0.5646675869655067 KL starts [[0.35091592292935986, 0.18636904206796953, 0.1194517411565011, 0.05715398448017797, 0.02120379296479449, 0.011821919192283835, 0.00984469058634889, 0.004862808129601391], [2.5418705521059066, 1.4422045602339026, 1.0319435775195542, 0.7279629667786538, 0.60403799584869, 0.5739227013240912, 0.5399658436185771, 0.3745169468096996]] hidden basis counts P3/P5 [0.0, 0.0] edge probs [([-1, -1], 0.10929994386211452), ([-1, 0], 0.012817740611128888), ([0, -1], 0.01282297792691276), ([0, 0], 0.7301186751996874), ([0, 1], 0.012822977926912758), ([1, 0], 0.012817740611128888), ([1, 1], 0.10929994386211452)]
same quantum state site signed charge mean,variance,BKM -1.734723475976807e-18 0.051281437076083285 0.02440680596452415
BKM independent source derivative 0.02440680598727883
one-step entropy production 0.16416141342629992 initial relative entropy 0.34995464151238653
one-step entropy production 1.1111715136539089 initial relative entropy 2.5521861456871524
n,Z,top energies relative 73 4.194654928510452 [-0.598700419296034, 0.5154879354230035, 0.5472191959062566, 2.036415822686149, 2.0753067517011154] flux activity 0.11750566943371851 mean abs flux 0.17200177242794903 signed current [1.3491540783866496e-17, 3.0899761915836876e-18] stationary entropy production 0.0 H electric pair 0.9358029186837707 H links [0.7250221431182777, 0.7249627991573634] I links 0.5141820235918705 H clock state/transition 1.2688474653490909 0.5620581631547515 KL starts [[0.34995464151238653, 0.1857932280860866, 0.11918377437552717, 0.05714402367990147, 0.02132559528237929, 0.012017197141923754, 0.010131910275235221, 0.005299256001140759], [2.5521861456871524, 1.4410146320332433, 1.0301332233201288, 0.7274012731795111, 0.6052234501416451, 0.5768624135394358, 0.545944327575726, 0.39249304937007606]] hidden basis counts P3/P5 [0.0, 0.0] edge probs [([-1, -1], 0.10931592600722459), ([-1, 0], 0.012751871831719334), ([0, -1], 0.01273559870984728), ([0, 0], 0.7303932069024178), ([0, 1], 0.01273559870984728), ([1, 0], 0.012751871831719334), ([1, 1], 0.1093159260072246)]
same quantum state site signed charge mean,variance,BKM 2.6020852139652106e-18 0.05097494108313323 0.024488789289048497
BKM independent source derivative 0.024488789312004735
refinement observable abs coarse/fine [0.0003300807492933183, 0.0009220026943171922, 0.000796549004503877, 0.0, 0.0] scramble diff [0.000581518544637255, 0.0011791869854058667, 0.0026094238107551293, 0.0, 0.0] largest eig difference 0.00027545369708859013
case parity F extended gain spatial 0 1 False 1 1
one-step entropy production 0.1561321136231408 initial relative entropy 0.3432684029002351
one-step entropy production 1.0981179739848617 initial relative entropy 2.617411701460171
n,Z,top energies relative 73 3.674939479675315 [-0.5327140788729683, 0.5776438367063351, 0.6050412845633798, 2.137694553382278, 2.169430813592431] flux activity 0.11203159784180261 mean abs flux 0.16430393401002158 signed current [-3.7947076036992655e-18, 2.5261910618912253e-17] stationary entropy production 0.0 H electric pair 0.9246322715555374 H links [0.7223094511401487, 0.7224321287616833] I links 0.5201093083462945 H clock state/transition 1.2372119622068176 0.5318577620421772 KL starts [[0.3432684029002351, 0.18713628927709425, 0.1219981809161999, 0.05946382302824483, 0.02146915321796243, 0.010541489570377264, 0.007970876977313192, 0.002659819042012048], [2.617411701460171, 1.5192937274753096, 1.1006143945209366, 0.7692117062202104, 0.6100998658900897, 0.5599272338490509, 0.5045691275370977, 0.26943671337674385]] hidden basis counts P3/P5 [0.0, 0.0] edge probs [([-1, -1], 0.10927358402413656), ([-1, 0], 0.012051951397997654), ([0, -1], 0.012085448558084397), ([0, 0], 0.7331780320395627), ([0, 1], 0.012085448558084399), ([1, 0], 0.012051951397997654), ([1, 1], 0.10927358402413655)]
same quantum state site signed charge mean,variance,BKM 4.336808689942018e-19 0.0482747999121641 0.023142358986345563
BKM independent source derivative 0.023142359008196077
one-step entropy production 0.15573353068312737 initial relative entropy 0.34348979196787477
one-step entropy production 1.0852742887465807 initial relative entropy 2.616065961717339
n,Z,top energies relative 73 3.670941588388616 [-0.5318557002108218, 0.5780338580284284, 0.6051163450321645, 2.1383608969200427, 2.1551300807216816] flux activity 0.11187496384738535 mean abs flux 0.16390594966543046 signed current [1.2468324983583301e-18, 2.0477868532819965e-17] stationary entropy production 0.0 H electric pair 0.9249241386614011 H links [0.7222544590812687, 0.7222796897315042] I links 0.5196100101513719 H clock state/transition 1.238637981141294 0.5306613968341378 KL starts [[0.34348979196787477, 0.18775626128474726, 0.12260211148141079, 0.060023436593767764, 0.022070976373939562, 0.011492560199190718, 0.009535015005155295, 0.0049488785899034545], [2.616065961717339, 1.5307916729707582, 1.1126004291617517, 0.7819811519711671, 0.6283367089924967, 0.5912481840929424, 0.5591325341480126, 0.40096320783538136]] hidden basis counts P3/P5 [0.0, 0.0] edge probs [([-1, -1], 0.10921358384568773), ([-1, 0], 0.012096938143037094), ([0, -1], 0.012103826220147657), ([0, 0], 0.7331713035822546), ([0, 1], 0.012103826220147655), ([1, 0], 0.012096938143037094), ([1, 1], 0.10921358384568773)]
same quantum state site signed charge mean,variance,BKM 0.0 0.048401528726369505 0.023084039655575414
BKM independent source derivative 0.023084039677447488
one-step entropy production 0.15567529917258377 initial relative entropy 0.3426686121665445
one-step entropy production 1.0962044078014546 initial relative entropy 2.6278913303665723
n,Z,top energies relative 73 3.670270711300484 [-0.5321834520933868, 0.5777113678582435, 0.6053570402066729, 2.147692672794564, 2.172658463236205] flux activity 0.11155779142678243 mean abs flux 0.16339930780983994 signed current [1.3518645838178633e-17, -4.811147140404426e-19] stationary entropy production 0.0 H electric pair 0.92405094136265 H links [0.7221547623034802, 0.7221035475048935] I links 0.5202073684457237 H clock state/transition 1.2340992720862383 0.5290523111721571 KL starts [[0.3426686121665445, 0.18699331299396088, 0.12208392637154564, 0.05978499926731099, 0.022077357522208692, 0.011674955870390163, 0.009880631586298604, 0.0056081629108537066], [2.6278913303665723, 1.5316869225651177, 1.113475403995385, 0.7842445021609753, 0.6324930366655482, 0.5980274919592931, 0.5706981650807103, 0.43243901679133345]] hidden basis counts P3/P5 [0.0, 0.0] edge probs [([-1, -1], 0.10923377295562095), ([-1, 0], 0.012049534137574008), ([0, -1], 0.012035555402893961), ([0, 0], 0.7333622750078218), ([0, 1], 0.012035555402893961), ([1, 0], 0.012049534137574008), ([1, 1], 0.10923377295562098)]
same quantum state site signed charge mean,variance,BKM -4.336808689942018e-19 0.04817017908093594 0.023145653474824845
BKM independent source derivative 0.02314565349675216
refinement observable abs coarse/fine [0.00015663399441726011, 0.0002918671058637079, 0.0011963652080393405, 0.0, 0.0] scramble diff [0.00031717242060291806, 0.0008731972987511272, 0.0016090856619807026, 0.0, 0.0] largest eig difference 0.0005579539584064097
case parity F extended gain spatial 0 1 True 1 1
one-step entropy production 0.15639694525594597 initial relative entropy 0.3445878597910371
one-step entropy production 1.7262090640806298 initial relative entropy 5.982254704411446
n,Z,top energies relative 457 3.6800901204694982 [-0.5328228916758364, 0.5775357010135777, 0.6044923342492756, 2.1357897658108125, 2.1674061933662174] flux activity 0.11234944422848807 mean abs flux 0.1650180519894053 signed current [1.7071710823894008e-17, -2.1155786058199024e-17] stationary entropy production 0.0 H electric pair 0.9266228093644837 H links [0.7227419738067159, 0.7228658711323734] I links 0.5189850355746055 H clock state/transition 1.2518166664596815 0.5360102094374752 KL starts [[0.3445878597910371, 0.1881909145350912, 0.1228437922173905, 0.0599986514717136, 0.021590669880925784, 0.010181941661849422, 0.007123463786198789, 0.0016394623850447434], [5.982254704411446, 4.256045640330816, 3.3100824984175423, 2.2361428635861467, 1.2746660719563596, 0.6570206528885234, 0.37747885385403745, 0.13325592918161866]] hidden basis counts P3/P5 [0.0007677726971406899, 0.0009309965884322205] edge probs [([-1, -1], 0.10929646118917247), ([-1, 0], 0.012048259066789977), ([-1, 1], 9.894530658826296e-05), ([0, -1], 0.01208211306135746), ([0, 0], 0.7329484427521838), ([0, 1], 0.012082113061357461), ([1, -1], 9.894530658826295e-05), ([1, 0], 0.012048259066789977), ([1, 1], 0.1092964611891725)]
same quantum state site signed charge mean,variance,BKM -1.2849489809847736e-18 0.04905230670900098 0.023515516655948036
one-step entropy production 0.15595200193166736 initial relative entropy 0.344644331985556
one-step entropy production 1.3743773508429291 initial relative entropy 6.10424453644038
n,Z,top energies relative 457 3.6754233273355945 [-0.5319461862714069, 0.5779587604632187, 0.6046462202648907, 2.1373670258455717, 2.154160698214146] flux activity 0.11205736756537628 mean abs flux 0.1643375103710366 signed current [4.9978782006045966e-17, 5.3217915405685216e-17] stationary entropy production 0.0 H electric pair 0.9264784675252208 H links [0.7225774128439373, 0.7226018092683255] I links 0.518700754587042 H clock state/transition 1.2517256333879991 0.5334416984686976 KL starts [[0.344644331985556, 0.1886923300538886, 0.12338107953277415, 0.060576203851527385, 0.022328945719964185, 0.011410854708163295, 0.009082664246087927, 0.003912466140105569], [6.10424453644038, 4.729867185597451, 3.9211376553500843, 2.9324526670366713, 1.9206926987277149, 1.0792752108608183, 0.5380054204398567, 0.1934218426575638]] hidden basis counts P3/P5 [0.0006894205157182856, 0.00087680614976864] edge probs [([-1, -1], 0.10922922436294243), ([-1, 0], 0.012089886533524235), ([-1, 1], 7.960017288743992e-05), ([0, -1], 0.012096550350400945), ([0, 0], 0.7330094771604894), ([0, 1], 0.012096550350400947), ([1, -1], 7.960017288743989e-05), ([1, 0], 0.012089886533524236), ([1, 1], 0.10922922436294245)]
same quantum state site signed charge mean,variance,BKM 7.4920064184642865e-19 0.04900967515094989 0.023422960656529386
one-step entropy production 0.15586996970472639 initial relative entropy 0.3438039614856119
one-step entropy production 1.273233920574782 initial relative entropy 6.1241556263102215
n,Z,top energies relative 457 3.6746537059368687 [-0.5322609253418604, 0.5776048480819812, 0.604903345717808, 2.1469493269646307, 2.171731720031718] flux activity 0.111730363121725 mean abs flux 0.16381116071168278 signed current [-1.9922545791666165e-17, 3.547171489287057e-17] stationary entropy production 0.0 H electric pair 0.9255295201878413 H links [0.7224672028074649, 0.7224148961950365] I links 0.5193525788146602 H clock state/transition 1.247006056723784 0.531605184741814 KL starts [[0.3438039614856119, 0.18793399178088563, 0.12287859446712097, 0.060364784848578934, 0.022368130532085452, 0.011613008465777414, 0.009407477890910631, 0.004390979118946707], [6.1241556263102215, 4.850921705735439, 4.092512031090971, 3.139204489174652, 2.1315197865634534, 1.2724602570071202, 0.6832576325230972, 0.2378824399079297]] hidden basis counts P3/P5 [0.000674942586789963, 0.0008705797149467359] edge probs [([-1, -1], 0.10925096638556664), ([-1, 0], 0.012042283914001441), ([-1, 1], 7.536048688342e-05), ([0, -1], 0.012027999949892051), ([0, 0], 0.7332067785273124), ([0, 1], 0.01202799994989205), ([1, -1], 7.536048688342001e-05), ([1, 0], 0.01204228391400144), ([1, 1], 0.10925096638556668)]
same quantum state site signed charge mean,variance,BKM -4.0488174878755556e-19 0.048743451622854345 0.023485475542800543
refinement observable abs coarse/fine [0.0002920766631117899, 0.0001443418392629292, 0.0025685109687776375, 7.835218142240429e-05, 5.419043866358047e-05] scramble diff [0.00032700444365127423, 0.000948947337379491, 0.0018365137268836484, 1.4477928928322654e-05, 6.226434821904087e-06] largest eig difference 0.0005358463758253773
case parity F extended gain spatial 0 2 True 1 1
one-step entropy production 0.15793700733811322 initial relative entropy 0.3495050088133034
one-step entropy production 3.4334497249882685 initial relative entropy 6.954385998004772
n,Z,top energies relative 899 3.6997398724451034 [-0.5336474199326822, 0.5695619171729377, 0.5975051389635454, 2.1283013717725243, 2.159817252535865] flux activity 0.11632310076867661 mean abs flux 0.1719599088678252 signed current [-9.350481904343314e-17, 2.509089392239906e-17] stationary entropy production 0.0 H electric pair 0.9535902251714213 H links [0.7409508515885683, 0.741208266729613] I links 0.5285688931467599 H clock state/transition 1.2837154046151722 0.5579413127052503 KL starts [[0.3495050088133034, 0.19156800147519026, 0.12521554128842366, 0.06119834754865499, 0.02184016371332062, 0.009936612730889843, 0.006604385016366741, 0.001189277330681195], [6.954385998004772, 3.5209362730165044, 2.5030584552228627, 1.590237145486818, 0.8879624233715633, 0.48834020795929733, 0.310579036901089, 0.09679728469553284]] hidden basis counts P3/P5 [0.0008735243484055145, 0.0010503375793674535] edge probs [([-2, -2], 0.0005268135011218961), ([-2, -1], 0.0004759047526485197), ([-2, 0], 2.7902795729119567e-05), ([-1, -2], 0.0004820277873581679), ([-1, -1], 0.10950204057579158), ([-1, 0], 0.012056223646899452), ([-1, 1], 0.00010190117502959608), ([0, -2], 3.343224734898052e-05), ([0, -1], 0.01209088534763924), ([0, 0], 0.7294057363408668), ([0, 1], 0.012090885347639236), ([0, 2], 3.343224734898051e-05), ([1, -1], 0.0001019011750295961), ([1, 0], 0.012056223646899449), ([1, 1], 0.10950204057579156), ([1, 2], 0.0004820277873581679), ([2, 0], 2.7902795729119564e-05), ([2, 1], 0.0004759047526485198), ([2, 2], 0.0005268135011218963)]
same quantum state site signed charge mean,variance,BKM -4.336808689942018e-18 0.05151597281395231 0.024545194756985578
one-step entropy production 0.15747401919794513 initial relative entropy 0.34949708352708847
one-step entropy production 3.067961425535162 initial relative entropy 7.200783986521653
n,Z,top energies relative 899 3.694767436786498 [-0.5327578164298882, 0.570082662002628, 0.5976808672978033, 2.1291914684024924, 2.147247229130388] flux activity 0.11596534847925376 mean abs flux 0.17106872376049168 signed current [1.9950355603860198e-17, 2.709115767784672e-17] stationary entropy production 0.0 H electric pair 0.9530656134569789 H links [0.7407023259537528, 0.7407106789765303] I links 0.5283473914733042 H clock state/transition 1.2829982445156394 0.5547829568575848 KL starts [[0.34949708352708847, 0.19202306432914348, 0.12572235092585224, 0.061766694284628054, 0.022605437853193928, 0.011239433129349344, 0.008637706233047696, 0.003167633111930418], [7.200783986521653, 4.132822560986491, 3.1388159456656632, 2.2017931814063885, 1.3803799115581015, 0.7758929011703988, 0.42043173574362, 0.16841404642625035]] hidden basis counts P3/P5 [0.0007661150623632784, 0.0009779224320651963] edge probs [([-2, -2], 0.0005217545566453035), ([-2, -1], 0.00047902568976900217), ([-2, 0], 2.3900562124884795e-05), ([-1, -2], 0.0004787823475071273), ([-1, -1], 0.1094366667326912), ([-1, 0], 0.012098133725909874), ([-1, 1], 8.186846618154256e-05), ([0, -2], 2.3181398267135295e-05), ([0, -1], 0.012103675423946424), ([0, 0], 0.7295060221939149), ([0, 1], 0.012103675423946423), ([0, 2], 2.3181398267135295e-05), ([1, -1], 8.186846618154256e-05), ([1, 0], 0.012098133725909874), ([1, 1], 0.10943666673269119), ([1, 2], 0.00047878234750712743), ([2, 0], 2.3900562124884802e-05), ([2, 1], 0.0004790256897690021), ([2, 2], 0.0005217545566453033)]
same quantum state site signed charge mean,variance,BKM 1.3010426069826053e-18 0.05135083778685336 0.024421562998122624
one-step entropy production 0.15736008949517383 initial relative entropy 0.34859760988737326
one-step entropy production 2.941415772231537 initial relative entropy 7.234512513828567
n,Z,top energies relative 899 3.6937405167313617 [-0.5330564041533885, 0.5696868369152037, 0.5979856199702592, 2.139986790087961, 2.164124134438707] flux activity 0.11557881943079545 mean abs flux 0.1703644514010178 signed current [7.03630050081285e-17, -3.63447519170417e-17] stationary entropy production 0.0 H electric pair 0.9518210642830054 H links [0.740461823601396, 0.740375891532642] I links 0.5290166508510326 H clock state/transition 1.2778095283756716 0.552502357264558 KL starts [[0.34859760988737326, 0.19123752039219952, 0.12521772021540464, 0.061591490811177096, 0.022736951700269806, 0.011612893278304594, 0.009228084915646638, 0.003951915440534081], [7.234512513828567, 4.293096741597029, 3.329181486720735, 2.3901080418108096, 1.5459348978259406, 0.9134538023512245, 0.5182432844468354, 0.21029179693368918]] hidden basis counts P3/P5 [0.0007454598448709528, 0.0009686996756400317] edge probs [([-2, -2], 0.0005208476989810685), ([-2, -1], 0.00047426292123416684), ([-2, 0], 2.1925590358374658e-05), ([-1, -2], 0.0004701278921394065), ([-1, -1], 0.10946220465678456), ([-1, 0], 0.012047369638415833), ([-1, 1], 7.742833554124455e-05), ([0, -2], 2.2001571569913867e-05), ([0, -1], 0.01203437323408206), ([0, 0], 0.7297389169217864), ([0, 1], 0.01203437323408206), ([0, 2], 2.2001571569913867e-05), ([1, -1], 7.742833554124456e-05), ([1, 0], 0.012047369638415833), ([1, 1], 0.10946220465678462), ([1, 2], 0.0004701278921394066), ([2, 0], 2.1925590358374654e-05), ([2, 1], 0.0004742629212341668), ([2, 2], 0.0005208476989810685)]
same quantum state site signed charge mean,variance,BKM 1.734723475976807e-18 0.0510231113514992 0.024482121396762202
refinement observable abs coarse/fine [0.00035775228942284965, 0.0005246117144424023, 0.0031583558476654394, 0.00010740928604223605, 7.241514730225713e-05] scramble diff [0.0003865290484583034, 0.0012445491739735415, 0.002280599593026844, 2.0655217492325647e-05, 9.222756425164612e-06] largest eig difference 0.0005087571978361627
case parity F extended gain spatial 1 1 True 1 1
one-step entropy production 0.7063554633321956 initial relative entropy 3.2431193671073575
one-step entropy production 0.808702690926546 initial relative entropy 3.1633593321380338
n,Z,top energies relative 444 0.1447933831009036 [2.1097151958641978, 2.1483335812573974, 2.171819044550294, 2.1857054251790067, 2.212933079153138] flux activity 0.23894177966663105 mean abs flux 0.3284910284143926 signed current [3.862554942774335e-17, -9.696070850514701e-17] stationary entropy production 0.0 H electric pair 1.661444732573434 H links [0.8834774001947885, 0.8838035655460525] I links 0.10583623316740698 H clock state/transition 4.0280524174202 1.0299767936652422 KL starts [[3.2431193671073575, 2.536763903775161, 2.2052304574826573, 1.8504550054538764, 1.5346638878597176, 1.2490928728363597, 0.9092390519832468, 0.17377793891515841], [3.1633593321380338, 2.3546566412114878, 1.8431718050721746, 1.2351216113863974, 0.6612353938558508, 0.24345603819261108, 0.04687052060595089, 0.00032773968590642634]] hidden basis counts P3/P5 [0.017149478200493493, 0.020181271144273295] edge probs [([-1, -1], 0.07603294637843822), ([-1, 0], 0.09511965487661267), ([-1, 1], 0.0013643558700226841), ([0, -1], 0.09524194730139739), ([0, 0], 0.46448219114705824), ([0, 1], 0.09524194730139739), ([1, -1], 0.001364355870022684), ([1, 0], 0.09511965487661267), ([1, 1], 0.07603294637843822)]
same quantum state site signed charge mean,variance,BKM 1.7753810574450135e-18 0.3916380513162015 0.3287309968553023
one-step entropy production 0.6400857168408581 initial relative entropy 3.262324144197886
one-step entropy production 0.5080620485345395 initial relative entropy 3.246402075320905
n,Z,top energies relative 444 0.14162759103762956 [2.1730803163132153, 2.1827013959746724, 2.1881301743147823, 2.1984611536750633, 2.2001928560665216] flux activity 0.23055524284343462 mean abs flux 0.31439596060533925 signed current [-2.2150758603647208e-17, -1.3960119410287575e-16] stationary entropy production 0.0 H electric pair 1.65378662352057 H links [0.8808846065399162, 0.8811534195970344] I links 0.10825140261638055 H clock state/transition 4.017858044096086 0.9703054435715549 KL starts [[3.262324144197886, 2.622238427357027, 2.3209106934564607, 2.0084821155376202, 1.768987121882509, 1.619253487102692, 1.4597897939276894, 0.8654206364848127], [3.246402075320905, 2.738340026786366, 2.3740874508899004, 1.878500007471609, 1.3079295245013305, 0.7422653396151072, 0.29532411346471577, 0.004564048464555265]] hidden basis counts P3/P5 [0.016297626117759315, 0.019425963817459747] edge probs [([-1, -1], 0.07622110698162746), ([-1, 0], 0.09412732837246987), ([-1, 1], 0.001199888970147483), ([0, -1], 0.09422746528247823), ([0, 0], 0.4684484207865538), ([0, 1], 0.09422746528247822), ([1, -1], 0.001199888970147483), ([1, 0], 0.09412732837246987), ([1, 1], 0.07622110698162746)]
same quantum state site signed charge mean,variance,BKM 2.2693706722837215e-17 0.38630869907107607 0.32761895007536446
one-step entropy production 0.6681252196855343 initial relative entropy 3.254658077814482
one-step entropy production 0.5084300172503375 initial relative entropy 3.2539001590634298
n,Z,top energies relative 444 0.14258824388986993 [2.1379685517999607, 2.1673652094002795, 2.1799945577859168, 2.198471645711949, 2.2251735398772468] flux activity 0.2322817363091552 mean abs flux 0.31728757897660737 signed current [1.1096555125504962e-17, 3.947088830910314e-17] stationary entropy production 0.0 H electric pair 1.6569936635601785 H links [0.8815673750998267, 0.8820065826972243] I links 0.10658029423687254 H clock state/transition 4.017604522637863 0.9801422856390319 KL starts [[3.254658077814482, 2.586532858128949, 2.271745497055535, 1.9378985154330146, 1.656078950186763, 1.4299268970218395, 1.1645802858226868, 0.4058222285392398], [3.2539001590634298, 2.7454701418130925, 2.3788090523959022, 1.875414613083282, 1.2892219974488934, 0.7103330139198576, 0.2657332828306416, 0.003124517371092034]] hidden basis counts P3/P5 [0.01613314179533694, 0.019350968150501222] edge probs [([-1, -1], 0.07566232061031962), ([-1, 0], 0.09496961381903345), ([-1, 1], 0.0011708612427421773), ([0, -1], 0.09513353543299469), ([0, 0], 0.46612733778981985), ([0, 1], 0.09513353543299467), ([1, -1], 0.0011708612427421769), ([1, 0], 0.09496961381903343), ([1, 1], 0.0756623206103196)]
same quantum state site signed charge mean,variance,BKM -1.446732273910345e-17 0.3895731884459937 0.330725698269324
refinement observable abs coarse/fine [0.008386536823196428, 0.007658109052864015, 0.05967135009368729, 0.0008518520827341773, 0.0007553073268135486] scramble diff [0.0017264934657205688, 0.0032070400396084775, 0.009836842067477036, 0.00016448432242237646, 7.499566695852444e-05] largest eig difference 0.004067640815642398
ALL REACHED ASSERTIONS PASSED; conditional gauge transfer and measured-path Markov model.
```

### Exact certificate stdout
```text
R bounds 133/100 67/50 av,ah bounds 3/20 4/25 1/50
free c1 lower 87/320 0.271875 Dmax 381469726562500000000/135726644972238013701 2.8105736102187384
mean X upper 31250000/358916229 0.08706767060120874 interacting c1 lower 423463850553400548417153057023/15588638588242392821764241129280 0.027164902705024852
exact normalized K01 lower 423463850553400548417153057023/31177277176484785643528482258560 0.013582451352512426
exact full-basis rate > 1e-20; stronger rational lower float 6.679900725531808e-20 Z2 upper 5523524744559114.0
exact conservative F 8 relative HS squared loss upper 674382321.9238555
exact conservative F 10 relative HS squared loss upper 60.96752473010195
exact conservative F 12 relative HS squared loss upper 2.1512311260900334e-07
exact conservative F 14 relative HS squared loss upper 2.9619002732603374e-17
free Fourier c0..4 [1.6632919726241984, 0.34774127951418626, 0.09050827590273522, 0.014099788573787622, 0.0023639350709327572] meanX tighter loss bound 0.1448189575860784
comparator relative norm,Z1,Z2 7427.658918937436 1114889589.8011353 1670411992.0603702
full basis event fraction lower (numerical evaluation of bound) 2.2088321398580962e-13
F 1 relative squared-trace loss upper 4675362166869.896 absolute loss upper 3896659269263.059
F 2 relative squared-trace loss upper 363243765824.20557 absolute loss upper 302743859530.465
F 3 relative squared-trace loss upper 10757278401.730946 absolute loss upper 8965604609.880194
F 4 relative squared-trace loss upper 118659951.00432836 absolute loss upper 98896594.84515893
F 5 relative squared-trace loss upper 483681.4613224441 absolute loss upper 403122.10741411237
F 6 relative squared-trace loss upper 726.494199024673 absolute loss upper 605.4932759552594
F 7 relative squared-trace loss upper 0.40167207778484737 absolute loss upper 0.33477176082646626
F 8 relative squared-trace loss upper 8.171705024088901e-05 absolute loss upper 6.81067027351116e-05
F 9 relative squared-trace loss upper 6.116381322982236e-09 absolute loss upper 5.097670111084125e-09
F 10 relative squared-trace loss upper 1.6842049283629804e-13 absolute loss upper 1.4036929143048265e-13
ALL EXACT RATIONAL ASSERTIONS PASSED; other printed values diagnostic.
```

### Stress stdout
```text
parity adapted T nnz 44 M [0.13746779958527935, 0.13746779958527916, 0.12739440061214757, 0.12739440061214738, 0.12739440061214807]
reference vertex/hidden widths [ 3.41981754 11.59472874 10.58748846] steps [1.66939889 2.85753932 2.76731585]
log-a derivative comparison F,U,S [-9.974456789611507, -9.600099424794394, 0.7487147296336705] analytic [np.float64(-9.975095029345622), np.float64(-9.604464340871816), np.float64(0.7412613769476124)]
a,extended 1.0 False F,U,S,pV,Udot,Sdot,Z [-0.6502240963766482, -0.2050908256971085, 0.8902665413590796, 3.325031676448541, -9.604464340871816, 0.7412613769476124, 3.670941588388615] scramble diff [9.13850550317008e-05, 0.0017316686935263947, 0.0036461074971163576, 0.0005157614731801097, 0.012200463883868196, 0.027495496606817937, 0.0006708770881393988] identity Udot-T Sdot+3pV 0.0
log-a derivative comparison F,U,S [-5.825630238127655, -5.591560332045553, 0.4681398121630931] analytic [np.float64(-5.825272697647225), np.float64(-5.595118901071779), np.float64(0.4603075931508922)]
a,extended 1.5 False F,U,S,pV,Udot,Sdot,Z [-3.814391835045167, -3.2492637730062466, 1.13025612407784, 1.9417575658824084, -5.595118901071779, 0.4603075931508922, 2056.547058234833] scramble diff [6.68523456597292e-05, 0.0009172551269696072, 0.0019682149452584508, 8.609104860579642e-05, 0.009330636406817305, 0.018144726521999388, 0.27495160803573526] identity Udot-T Sdot+3pV 0.0
log-a derivative comparison F,U,S [-3.696856301931284, -3.532275704167809, 0.3291611955202889] analytic [np.float64(-3.69624560968996), np.float64(-3.534443121470781), np.float64(0.32360497643835817)]
a,extended 2.0 False F,U,S,pV,Udot,Sdot,Z [-5.1667191984899725, -4.54445445481668, 1.2445294873465849, 1.2320818698966534, -3.534443121470781, 0.32360497643835817, 30743.63921313794] scramble diff [8.810441419271342e-05, 0.0004830227052377012, 0.0011422542388608292, 2.898244205296052e-06, 0.0059387037300373535, 0.011860017994843375, 5.416823385938187] identity Udot-T Sdot+3pV 0.0
log-a derivative comparison F,U,S [-1.0607885277957863, -1.008545885037293, 0.10448528550366376] analytic [np.float64(-1.0605340788000825), np.float64(-1.0091094995409908), np.float64(0.10284915851818344)]
a,extended 4.0 False F,U,S,pV,Udot,Sdot,Z [-6.649831838754405, -5.957823057452736, 1.3840175626033373, 0.3535113596000275, -1.0091094995409908, 0.10284915851818344, 596994.7972477111] scramble diff [0.0001515763907811163, 6.301070196546021e-05, 0.00017713137762997988, 4.029603730043574e-05, 0.0015424107929564723, 0.003326597809715448, 180.95320374472067] identity Udot-T Sdot+3pV 0.0
a,extended 1.0 True F,U,S,pV,Udot,Sdot,Z [-0.6508341585712695, -0.1999158270657723, 0.9018366630109942, 3.3253231975824034, -9.597190826321858, 0.7575575328507043, 3.6754233273355914] scramble diff [0.00010470929733885637, 0.0017309091931238807, 0.0036712369809253076, 0.000536809564585905, 0.012605151305677964, 0.02843115999887047, 0.0007696213987276046] identity Udot-T Sdot+3pV 0.0
a,extended 1.5 True F,U,S,pV,Udot,Sdot,Z [-3.815602447547981, -3.241612335515664, 1.147980224064633, 1.9423748320287808, -5.589562006848392, 0.4751249784759004, 2061.5324543448414] scramble diff [7.874031766119671e-05, 0.000921709158571371, 0.0020008989524642473, 6.433939996952631e-05, 0.009684924851828036, 0.018983813303838915, 0.32462587883219385] identity Udot-T Sdot+3pV 0.0
a,extended 2.0 True F,U,S,pV,Udot,Sdot,Z [-5.168377975563709, -4.535548905869258, 1.265658139388903, 1.2325658010694525, -3.5305976140687347, 0.33419957827924485, 30845.802272957433] scramble diff [0.00010107479641785488, 0.0004916162336723318, 0.0011853820601812615, 1.2032449750343233e-05, 0.006207367537092612, 0.012486929772688171, 6.234836164185253] identity Udot-T Sdot+3pV 0.0
a,extended 4.0 True F,U,S,pV,Udot,Sdot,Z [-6.652060330582688, -5.94747077916597, 1.4091791028334342, 0.35366613654393403, -1.0079777305368534, 0.10604135818989757, 599661.5316835082] scramble diff [0.0001670102274831109, 4.5372349677386126e-05, 0.00024327575560989523, 4.50468571158158e-05, 0.0016312590258158455, 0.0035327991943265857, 200.265769345453] identity Udot-T Sdot+3pV 0.0
ALL REACHED ASSERTIONS PASSED. No cosmological scale equation or units chosen.
```
