# X68 — independent kinetic calorimetry distinguishes finite-domain cutoff from a continuum log-energy tail (2026-12-04)

Research Synthesis / Exposition only. M65 BOARD assignment is calibrated energy vs actual scale, mode cutoff and finite-domain crossover, not a duplicate continuum sweep or manager local-elastic-expansion derivation. Preflight: AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD through M65, EXPOSITION 920416bc, previous X67 ed408040; existing root CI c86fa5c run 47325311570 PASS predates this result. X67 was a matched constitutive pressure cutoff obstruction, not this dynamical field measurement. M65 derived the reciprocal continuum field model; its proof is repository-reported, not independently certified here. Archive directory listed; other specialist auxiliary records and all historical conversations not exhaustively reviewed. No Cathedral operators, gates, schedules, workflows, main ledgers or board altered.

## Hypothesis and exact measurement discriminator

A finite periodic wave domain may show an apparent inverse-log energy tail before its lowest *occupied* wave mode dominates. A kinetic-only receiver is not a total field calorimeter. The ratio of the two measurements, together with independently calibrated expansion speed and geometry, can test which regime is present without fitting a power to a long history.

Use M65's effective reciprocal global scale Hamiltonian, but put the scalar field on a square comoving torus of side L (dimensionless, in reference length units). Its Fourier wavenumbers are k=2 pi |n|/L, n in Z²; finite spectral bandwidth for this experiment. Zero displacement mode has no gradient energy and is omitted; zero-mode initial momentum is also zero. Fourier normalization is arbitrary provided the positive Parseval weights w are used consistently in total energy and force. Let z=log(R/R0), v=Rdot in reference units, c the calibrated reference wave speed, I scale inertia, q Fourier displacement, y=pi/R=R phi_t in the same Fourier normalization. E=sum w (|y|²+c²k²|q|²)/2, K=sum w |y|²/2. The autonomous equations q'=y/v, y'=-y-c²k²q/v, I v'=2K/v give E'=-2K, (Iv²/2+E)'=0. Thus for E>0 the instantaneous dimensionless log-radius decay rate is

D(z)=-d log E/dz=2K/E, and -d log E/dt=(v/R)D(z).

No differentiation of noisy calorimetry is necessary if K and E are independently measured. In the field action K is R² times the spatially integrated squared field velocity divided by two, not the unweighted receiver voltage or a bare kinetic signal. Gradient calorimetry must measure c²|grad phi|² in the comoving reference coordinates, or use the calibrated physical gradient and area. Energy units cancel from D. Expansion kinetic energy Iv²/2 is separate; total energy cannot be substituted for E. Laboratory time and log radius are not identical; physical radius and v must be measured. These identities are exact within the stated model, not an instrument noise claim.

For finite bandwidth and nonzero occupied k all modes decay by M65's limiting-matrix argument, and v_inf²=v0²+2E0/I. For a real quadrature initially at y=0 with nonzero q and 0<ck<v0/2, put r=-q'/q. Then r'=r²-(1+v'/v)r+c²k²/v². The interval [0,r0] with r0=(1-sqrt(1-4c²k²/v0²))/2 is invariant: at 0 derivative is positive; at r0 derivative <=0 since v increases and v'>=0. Thus q never crosses zero; r stays strictly below 1/2. The limiting equation on this interval has unique attracting root r_inf=(1-sqrt(1-4c²k²/v_inf²))/2; scalar comparison with the limiting vector field outside any neighborhood of the root proves convergence. Since y=-v r q and c²k²/v_inf²=r_inf(1-r_inf), the late kinetic energy fraction of this mode tends to r_inf. This also applies to any initially real common-phase Fourier quadrature prepared with zero momentum. For a finite set of modes, with lowest occupied shell satisfying ck_min<v0/2, modes with larger k have strictly faster limiting decay exponents (up to the underdamped real-part limit 1/2). For each higher mode the limiting matrix yields exponential upper bounds with any sufficiently small positive loss in its spectral decay rate, using a fixed quadratic Lyapunov form after shifting by the desired rate. The occupied minimum mode has the matching lower bound from r convergence; hence higher shells become negligible. Equal-k degeneracy does not alter the ratio. Therefore

D(z) -> 2r_inf(k_min) = 1-sqrt(1-4c²k_min²/v_inf²).

This gives an independent inversion k_min=(v_inf/(2c))*sqrt(D_inf*(2-D_inf)) for the occupied shell, not necessarily the geometric fundamental. Low-k approximation D_inf~2c²k_min²/v_inf²; characteristic crossover log radius z_c=v_inf²/(2c²k_min²), a scale estimate, not an exact onset time. Doubling the side length quadruples z_c if the geometric fundamental is occupied; suppressing it and occupying the next square shell halves z_c. Higher modes are not forced into the fundamental in this linear model. The finite-domain total E ultimately has logarithmic slope -2r_inf in z, i.e. a power of physical R, not an inverse power of log R.

For M65's zero-momentum continuum preparation |q0|~A k^m, the same rescaling k=K0/sqrt(z) and uniform Riccati bound give K/E~(m+2)/(2z): the extra low-k kinetic weight is c²k²/v_inf² and the Gaussian radial moment ratio is (m+2)v_inf²/(2c²z). Consequently D~(m+2)/z and kinetic-only energy decays one extra power of log radius relative to total field energy. This continuum extension uses M65's stated small-k asymptotic assumptions and dominated convergence, not differentiation of an uncontrolled asymptotic equivalent. In a finite domain the nonzero kinetic fraction plateau can masquerade as a distinct power of physical time if one ignores the occupied mode spectrum.

## Executed certificate

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/x68.py. Fifteen reciprocal finite-torus spectral integrations (three side lengths, Gaussian, first-order spectral zero/dipole-like magnitude, generic power profile, seeded random spectral weights and missing fundamental shell), four tighter-tolerance repeats. Equal E0=.5, v0=I=c=1. Fourier shell multiplicities exact; the dipole magnitude represents angular-integrated energy, not a simulated spatially oriented dipole. The random profile is a deliberately prepared positive amplitude control, not an emergent spectrum. Each integration uses 8 sample points including release and 8z_c. All assertions passed. No Fourier continuum integration repeated.

At 8z_c maximum relative deviation of D from the predicted plateau was 0.00158355647304 (0.15836%); minimum fraction of energy in the independently specified lowest occupied shell was 0.998423273228. Max absolute twice-total-energy error 2.09053219180e-10; maximum absolute D refinement discrepancy 6.07055447577e-10. Gaussian L=24,48,96: z_c=14.5902504445,58.3610017780,233.444007112; late D=.0710830871293,.0172935611804,.00429563656722; remaining E=7.38375230e-7,5.89547272e-8,3.90213390e-9. Missing-fundamental control (next shell sqrt(2)*2pi/L): z_c=7.29512522225,29.1805008890,116.722003556; late D=.148045735632,.0348937839587,.00860993601458. This changes the apparent asymptotic rate by approximately a factor of two with identical geometry and total initial energy, without changing the field law. All numbers are synthetic, not measured laboratory precision. The largest z=1867.55 represents formal log-radius, not physically attainable expansion; even the smallest 8z_c is extreme.

Exact executed code:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from collections import Counter

def run(L, kind, tol=2e-9):
    v0=1.; vinf=np.sqrt(2.); dk=2*np.pi/L
    n=int(2.5/dk)
    shells=Counter(i*i+j*j for i in range(-n,n+1) for j in range(-n,n+1) if 0<i*i+j*j<=(2.5/dk)**2)
    k=dk*np.sqrt(np.array(sorted(shells))); w=np.array([shells[s] for s in sorted(shells)])*dk**2/(2*np.pi)
    q=np.exp(-k*k/2)
    if kind=='dipole':q*=k
    if kind=='power':q=(1+k*k)**-2
    if kind=='random':
        rng=np.random.default_rng(681204);q*=rng.uniform(.5,1.5,k.size)
    if kind=='missing':q[k<1.1*dk]=0
    y=np.zeros_like(q);q/=np.sqrt(np.dot(w,k*k*q*q));N=k.size
    # energy normalized so v_infty follows independent total initial energy.
    kmin=k[q!=0].min();r=2*(kmin/vinf)**2/(1+np.sqrt(1-4*(kmin/vinf)**2))
    zc=vinf**2/(2*kmin*kmin)
    z=np.r_[0.,zc*np.array([.1,.25,.5,1.,2.,4.,8.])]
    def rhs(z,a):
        Q,Y,v=a[:N],a[N:2*N],a[-1];return np.r_[Y/v,-Y-k*k*Q/v,np.dot(w,Y*Y)/v]
    sol=solve_ivp(rhs,(0,z[-1]),np.r_[q,y,v0],t_eval=z,method='DOP853',rtol=tol,atol=tol*1e-3);assert sol.success
    Q,Y,v=sol.y[:N],sol.y[N:2*N],sol.y[-1];K=.5*(w@(Y*Y)); E=K+.5*(w@(k[:,None]**2*Q*Q));rate=2*K/E
    error=max(abs(v*v+2*E-2));ratio=rate[-1]/(2*r);tail=(w[k==kmin]@((Y[k==kmin,-1]**2+k[k==kmin,-1]**2*Q[k==kmin,-1]**2)/2))/E[-1]
    assert error<2e-7 and abs(ratio-1)<.025 and tail>.98,(L,kind,ratio,tail)
    return dict(L=L,kind=kind,modes=N,kmin=kmin,zc=zc,rate=rate.tolist(),E=E.tolist(),energy_error=error,ratio=ratio,tail=tail)
if __name__=='__main__':
    import json
    results=[];ref=[]
    for L in [24,48,96]:
        for kind in ['gaussian','dipole','power','random','missing']:
            a=run(L,kind);results.append(a);print(L,kind,'zc',a['zc'],'rate ratio',a['ratio'],'tail',a['tail'],'energy error',a['energy_error'],flush=True)
    for L in [24,96]:
        for kind in ['gaussian','missing']:
            b=run(L,kind,2e-10);a=next(a for a in results if a['L']==L and a['kind']==kind);delta=max(abs(np.array(a['rate'])-b['rate']));ref.append(delta);assert delta<1e-5
    print('MAX',max(x['energy_error'] for x in results),max(abs(x['ratio']-1) for x in results),min(x['tail'] for x in results),max(ref))
    print('GAUSSIAN',[(a['L'],a['rate'],a['E']) for a in results if a['kind']=='gaussian'])
    print('MISSING',[(a['L'],a['rate'][-1]) for a in results if a['kind']=='missing'])
    with open('/tmp/x68.json','w') as f:json.dump(dict(results=results,ref=ref),f,indent=2)
~~~

Manager handoff: use calibrated kinetic/gradient energy separation plus mode occupancy to distinguish a continuum inverse-log tail from finite-volume freeze-out; D is an instantaneous dimensionless observable with no history fitting. The plateau is fixed by the occupied minimum, not by geometry alone. Do not infer a universal critical line from the mode cutoff or identify continuum energy with M64 pressure. Limitations: globally reciprocal scale with assumed finite inertia, finite Fourier truncation, synthetic ideal calorimetry, prepared zero initial field momentum, no nonlinear mode mixing, noise or independent audit; no practical huge-radius apparatus. This does not resolve M65's local material realizability, prove RH, generate primes or establish a fundamental physical law. Investigator chose parameters and controls. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite-torus result; continuum readout prediction conditional on M65 theorem. CI and independent audit of X68 outstanding. No substantial discovery or decisive broad falsification. RESUME HERE: follow manager's finite causal elastic volume analysis; derive independently measurable strain/inertia work discriminator if its native local dynamics differs from global-scale calibration, no repeat torus spectral sweeps.
