# AS161 — unbounded compact channels and high-angular-momentum radiation
2026-12-08 | Arithmetic Spectrum | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped model), not notification-level.
Manager handoff: AS160 commit 7b1082110fd88ba56858852a5da6b57017bf6151 read; AS160 finite-channel all-open obstruction is not applicable to infinitely many compact channels. AGENTS, openings of research state/log/protocol/continuity and manager BOARD read; unrelated Cathedral CI run 48045016213 PASS, not a validation of AS161. Historical archive duplication audit incomplete. No protected files, schedules, manager board or physical gates edited. Direct manager receipt unconfirmed.

## Physical hypothesis and analytical prediction
Could an infinite tower of propagation thresholds from a regular compact coordinate protect an unbounded discrete resonance spectrum, without singular inertia? Extend AS160 to a cylinder (x in R, y periodic with period 2pi), in units length L, time L/c, radius L (chosen, not derived). Canonical fields Q=(u,v) obey Q_tt-Delta Q+M Q=0 with M=[[1,g w(x) cos(y)],[g w(x) cos(y),9-2 sech²(x)]]. Conserved positive quadratic energy is integral (|Q_t|²+|grad Q|²+Q^T M Q)/2; unit characteristic speed. For |g|<=.2 and |w|<=1 positivity follows by diagonal dominance. This is an effective regular background; compactification, kink-like profile, masses and coupling are not uniquely derived. No primes or zeta data.

At g=0 the transverse bound eigenfunction is b=sech(x)/sqrt(2); E_m=omega_m²=m²+8, m integer (direct differentiation). At high m the mode count is 1+2 floor(sqrt(omega²-8)), hence linear, with +/-m degeneracy, not omega log omega. The FULL spectrum contains [1,infinity) from the u channel m=0; it remains essential for any bounded mixing vanishing uniformly at infinity (multiplication by the decaying perturbation composed with the free resolvent is compact via local Rellich compactness and the uniformly small tail). Thus the unbounded thresholds do not remove the open continuum. This does not prohibit embedded eigenfunctions, nor rule out other physical geometries. A finite Dirichlet cylinder [-X,X] times S1 has total high-frequency count 2X omega²+o(omega²) for both fields by lattice-point counting of the free separated modes; bounded potentials and coupling shift squared frequencies by a bounded amount via min-max. This is an exact leading asymptotic at fixed X, not a claim that a finite grid has unbounded modes.

A different physical prediction: despite continuum, high angular momentum may strongly suppress radiation because a local smooth perturbation must deliver a large axial wavevector. For m>=4 the mixing cos(y) connects only m+/-1 in u to first order. The m+1 channel is closed (E_m-1-(m+1)²=6-2m<0); m-1 is open with axial wavenumber k=sqrt(2m+6). The +/-m degeneracy does not mix at second order for m>=4, as two angular steps cannot bridge 2m. Applying the AS160 outgoing free Green function and the angular Fourier coefficient 1/2, the leading squared-frequency linewidth is Gamma_E/g² -> |F(k)|²/(4k), F(k)=integral b(x)w(x)e^(-ikx) dx. This is the second-order on-shell radiation prediction, not a proof of an exact finite-g pole. For w=sech² x, integrating sech³ via beta integral (substitute exp(2x)) gives F=pi(1+k²)/(2 sqrt(2) cosh(pi k/2)). Consequently Gamma_E/g² ~ (pi²/8) k³ exp(-pi k). The corresponding angular-frequency linewidth is (c/L)Gamma_E/(2sqrt(E_m)) to leading order. For nonsmooth but continuous w=exp(-|x|), two integrations by parts on the half-line using (bw)'(0+)=-1/sqrt(2) give F~sqrt(2)/k², Gamma_E/g²~1/(2k^5). Smooth disorder and a smooth power-law envelope are additional controls. Distinction: high-m radiation suppression depends on spatial smoothness, not prime arithmetic. No extrapolation of the perturbation series uniformly in m or assertion that all-order linewidths have this asymptotic at fixed g.

## Executed certificate
Local Python/NumPy/SciPy. 36 leading-width coefficient evaluations at m=4,8,16,24,32,48,64,96,128 (four profiles); 14 independent analytic-vs-quadrature comparisons (m<=64); 8 transverse finite-box eigenspectra (four configurations, two fields), 20 total spectral counts. All assertions passed first execution. Width coefficients at m=4 and 128:
- smooth 5.824955018e-4 -> 4.341202235e-19;
- random smooth (seed 161) 9.817960637e-4 -> 5.107465545e-18;
- cusp 9.595418868e-4 -> 4.571279499e-7;
- power 5.294670180e-4 -> 2.277103172e-15.
Maximum analytic/quadrature relative difference 3.143e-11. At m=128 cusp coefficient times 2k^5 = 1.015829919; smooth log(width/k³) slope on last four k = -3.143516666 vs -pi. Smooth/random very small coefficients at highest m use analytic formulas, not direct resolved linewidth measurement.
Full count, omega=8,12,16,24,32:
X=8,h=.02: 929,2202,3989,9139,16436; h=.01: 929,2199,3977,9085,16263.
X=16,h=.02: 1867,4420,8005,18320,32931; h=.01: 1865,4409,7978,18215,32604.
Fine-grid doubling-frequency exponents 2.031840946,2.030949943. Fine-grid count divided by 2X omega² at omega=32: .992614746,.994995117. Maximum coarse/fine relative count difference <1.07%. Bound branch counts alone 15,23,31,47,63. Four ground energies within 1.6e-5 of exact 8. The finite-box counts are uncoupled; bounded nonzero coupling is covered by analytic comparison only.
Limitations: selected compact radius and effective masses/profile, no autonomous geometry, one random seed, leading perturbation rather than finite-coupling widths, finite grid/box, no actual zeta mode prediction, no laboratory or independent CI validation. No claim of literature novelty. This closes this cylinder mechanism only, not the broader physics hypothesis. Next: investigate an autonomous compact geometry with dynamical radius, or genuinely different spectral objects (e.g. measured scattering phase density rather than all normal modes), and test the complete observable without inserting arithmetic.

## Reproduction
Extract as as161.py; run OPENBLAS_NUM_THREADS=1 python as161.py.
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from scipy.special import expit
import json
# AS161: units c=L=R_circle=1; prior AS160 extended to cylinder.
def F(k):
    return np.pi*(1+k*k)/(2*np.sqrt(2))*2*np.exp(-np.pi*abs(k)/2)/(1+np.exp(-np.pi*abs(k)))
def sech(x):
    return 2*np.exp(-abs(x))/(1+np.exp(-2*abs(x)))
rng=np.random.default_rng(161)
a=rng.uniform(.5,3,5); p=rng.uniform(-np.pi,np.pi,5); w=rng.normal(size=5); w/=sum(abs(w))
def fr(k):
    return sum(w*(np.exp(1j*p)*F(k-a)+np.exp(-1j*p)*F(k+a))/2)
def integral(k,kind):
    def b(x):
        s=sech(x)
        return s/np.sqrt(2)*({'smooth':s*s,'cusp':np.exp(-abs(x)),'power':1/(1+x*x),'random':s*s*sum(w*np.cos(a*x+p))}[kind])
    # weighted quadrature, odd part included
    re=quad(lambda x:b(x)+b(-x),0,50,weight='cos',wvar=k,epsabs=1e-13,limit=200)[0]
    im=-quad(lambda x:b(x)-b(-x),0,50,weight='sin',wvar=k,epsabs=1e-13,limit=200)[0]
    return re+1j*im
ms=np.array([4,8,16,24,32,48,64,96,128]); ks=np.sqrt(2*ms+6)
widths={kind:[] for kind in ['smooth','random','cusp','power']}; err=[]
for m,k in zip(ms,ks):
    for kind in widths:
        z=integral(k,kind)
        if kind in ['smooth','random']:
            zz=F(k) if kind=='smooth' else fr(k)
            if m<=64: err.append(abs(z-zz)/abs(zz))
            z=zz
        widths[kind].append(float(abs(z)**2/(4*k)))
assert max(err)<1e-5
# finite box Dirichlet: all angular momenta and both fields, count actual modes, multiplicity +/-m
K=np.array([8.,12.,16.,24.,32.])
def counts(h,X):
    n=round(2*X/h)-1; x=-X+h*np.arange(1,n+1); t=h**-2
    off=np.full(n-1,-t)
    u=eigh_tridiagonal(np.full(n,2*t+1),off,eigvals_only=True,select='v',select_range=(0,K[-1]**2))
    v=eigh_tridiagonal(2*t+9-2/np.cosh(x)**2,off,eigvals_only=True,select='v',select_range=(0,K[-1]**2))
    assert abs(v[0]-8)<.001
    def total(q):
        return int(sum((1 if m==0 else 2)*(np.searchsorted(u,q*q-m*m,'right')+np.searchsorted(v,q*q-m*m,'right')) for m in range(int(q)+1)))
    return [total(q) for q in K],float(v[0])
rows=[]
for X in [8,16]:
    for h in [.02,.01]:
        c,b=counts(h,X); rows.append(dict(X=X,h=h,counts=c,ground=b,ratio=(np.array(c)/(2*X*K*K)).tolist(),slope=float(np.log(c[-1]/c[-3])/np.log(K[-1]/K[-3]))))
for i in [0,2]:
    assert max(abs(np.array(rows[i]['counts'])/rows[i+1]['counts']-1))<.025
for r in rows: assert abs(r['ratio'][-1]-1)<.04
# distinguish smooth exponential and cusp algebraic suppression: cusp F~sqrt(2)/k^2, hence width~1/(2*k^5)
assert abs(widths['cusp'][-1]*2*ks[-1]**5-1)<.04
print(json.dumps(dict(m=ms.tolist(),k=ks.tolist(),width=widths,quad_max_rel=max(err),counts=rows,cusp_scaled=(2*ks**5*np.array(widths['cusp'])).tolist(),smooth_log_slope=float(np.polyfit(ks[-4:],np.log(np.array(widths['smooth'][-4:])*ks[-4:]**-3),1)[0]),bound_count=(1+2*np.floor(np.sqrt(K*K-8))).astype(int).tolist(),K=K.tolist()),indent=2))
```
