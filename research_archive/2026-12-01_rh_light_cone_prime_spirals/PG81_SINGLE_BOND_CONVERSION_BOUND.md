# P-G81 — Rank-one anisotropic bond bounds reciprocal polarization conversion
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped lossless scattering bound; P1/G1 OPEN. No fundamental discovery or notification. Manager handoff below.

Continuity preflight: root AGENTS a45bff80; state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd; BOARD acc7b80d9 (M81, mass-only compensated scattering, different question); PRIME_GEOMETRY c633efb8. Exact predecessor PG80 da2d191b7e4c9e7030c200a9f1692f989a81f228 read: uniform N-bond conversion has cyclotomic resonance obstruction. Search of board and main geometry record for rank-one bond/contrast/polarization and single-bond conversion found no matching result. Prior rank-one dissipative source compliance is not a bound on unitary two-port scattering differences. No exhaustive auxiliary or historical transcript recovery, CI readback or literature-priority claim. User overrides Cathedral queue for this independent lane; no protected or peer files changed.

## Physical model
Two-component displacements on an elastic chain, identical single-mode leads in each polarization, with local internal inertial coordinates attached by positive springs. In both principal polarizations j the Hamiltonian is H_j=sum_i [m_i dot u_i²/2 + mu_i dot v_i²/2 + c_i(v_i-u_i)²/2] + sum_i k_(j,i)(u_(i+1)-u_i)²/2, with positive masses and stiffnesses. The internal coordinates evolve autonomously; the coupling force is reciprocal. All coefficients identical between polarizations except one bond b, whose principal stiffnesses differ. A fixed 45-degree orthogonal rotation relates principal to laboratory polarizations; leads and all common inertial attachments are isotropic. Lead mass and spring equal one in chosen units, frequency in sqrt(K0/M0), displacement in a free common unit. Energy conserved by the full Hamiltonian, total displacement-translation momentum conserved for localized data. Local energy flux in the leads follows from spring force times mean adjacent velocity. No prime labels, zeta amplitudes, or fitted constants.

For 0<w<2, q=2 asin(w/2), z=exp(i q), and E selects left and right boundary displacements. The finite outgoing system in either principal sector is D_j U=-2i sin(q) B a, where B embeds E into the full displacement vector, D_j=K_j-w² M+(1-z)BB^T and a is the incident two-port amplitude. The outgoing amplitudes are B^T U-a, so S_j=-I-2i sin(q) B^T D_j^{-1} B. This uses a local phase reference at each boundary; equal leads make displacement normalization equivalent to common energy-flux normalization. For nonsingular D_j, real symmetric K_j and M imply S_j^T=S_j. Direct flux conservation implies S_j^* S_j=I, since internal resonators store but cannot consume mean stationary power. At possible singular frequencies use the result only where scattering has a well-defined continuous limiting value.

## Exact bound
The one changed bond is a rank-one stiffness perturbation: D_2-D_1=(k_2-k_1) vv^T with v the displacement difference across that bond. The inverse difference identity implies rank(S_2-S_1)<=1. Set A=S_2-S_1. Symmetry gives A_12=A_21; rank at most one implies A_11 A_22=A_12². Consequently
||A||_F²=|A_11|²+|A_22|²+2|A_12|² >=4|A_12|².
Since rank<=1, ||A||_F=||A||_op, and the triangle inequality for unitary S_j gives ||A||_op<=2. Therefore |A_12|<=1. In laboratory polarization, orthogonal rotation gives cross transmission amplitude A_21/2 (up to sign). The exact transmitted converted power bound is

**C <= 1/4.**

For another fixed rotation theta the bound is C<=sin²(theta)cos²(theta). Arbitrarily complex common reciprocal elastic geometry, asymmetric mass/stiffness profiles, and any finite number of common side-resonator degrees of freedom do not lift the bound as long as the anisotropic contrast remains rank one and each lead has just one open mode per principal sector. The bound does not constrain all reflected+transmitted conversion to 1/4; it is specifically opposite-port converted flux. It is sharp as a supremum: one polarization can see a matched bond and the other an almost disconnected bond, so t_1 approaches unit modulus and t_2 approaches zero. At least two independent contrast directions are necessary for perfect transmitted conversion, not asserted sufficient. Three uniform anisotropic bonds already suffice for the PG80 engineered opposite-parity condition with q1=pi/3, q2=2pi/3. General noncommuting polarization textures, additional open ports, anisotropic local inertial response, time-dependent modulation or nonlinear scattering are not covered. This is a rank and conservation law, not a universal arithmetic half-threshold.

## Executed certificate
Local Python/NumPy, OPENBLAS_NUM_THREADS=1, exit zero. 800 pairs of full dynamic scattering solves and independent Schur-eliminated solves (3200 sector solves in total for the random/control comparison), 200 each with uniform, randomized, square-root and quadratic stiffness profiles; random positive side-resonator masses and couplings, random frequency and changed bond location. Max full-vs-reduced amplitude discrepancy 7.115279771197141e-13, unitarity 1.1279364088292513e-14, reciprocity 1.1379043431911828e-14, second singular value 3.4584896024469597e-12. Max converted fractions by profile .2496827617923418, .24841521865290878, .24987226565710877, .24924001811114785. Four weak-spring sharpness checks (k=.01,.0001,.000001,.00000001) give .2498661567877629, .2499999868723753, .24999999999868744, .24999999999999983. Three-bond control C=1.0000000000000004 (roundoff), reflection amplitudes 4.700457498074319e-16 and 7.203159542158266e-16. All assertions passed. The sharpness and positive-control cases use zero auxiliary masses, algebraically eliminated, equivalent to omitting resonators; random cases use strictly positive masses. No fitted inputs, no lab measurements or independent audit. Power-law controls specify spatial stiffness profiles, not a separately derived nonquadratic dispersion.

### Executed replay
~~~python
import numpy as np
rng=np.random.default_rng(811205)

def scatter(w,m,k,mu,c,full=True):
    n=len(m); z=np.exp(2j*np.arcsin(w/2)); E=np.eye(n)[:,[0,-1]]
    V=np.diff(np.eye(n),axis=0); D=(V.T*k)@V-w*w*np.diag(m)+(1-z)*(E@E.T)
    if full:
        D=np.block([[D+np.diag(c),-np.diag(c)],[-np.diag(c),np.diag(c-w*w*mu)]])
        B=np.vstack([E,np.zeros_like(E)])
    else:
        D-=np.diag(w*w*mu*c/(c-w*w*mu)); B=E
    U=np.linalg.solve(D,-2j*z.imag*B)
    return B.T@U-np.eye(2)

def main():
    err=unit=recip=rank=0.; maxima={}; count=0
    for mode in ['uniform','random','power_half','power_two']:
        mx=0.
        for i in range(200):
            n=int(rng.integers(2,15)); j=int(rng.integers(n-1)); x=np.arange(1,n)/n
            if mode=='uniform': m=np.ones(n);k=np.ones(n-1)
            elif mode=='random': m=rng.uniform(.4,2,n);k=rng.uniform(.25,3,n-1)
            else: m=rng.uniform(.7,1.3,n);k=.3+2*x**(.5 if mode=='power_half' else 2)
            mu=rng.uniform(.05,1,n);c=rng.uniform(.2,3,n);w=rng.uniform(.04,1.95)
            k2=k.copy();k2[j]*=10**rng.uniform(-3,3)
            S=scatter(w,m,k,mu,c);T=scatter(w,m,k2,mu,c)
            for A,ks in [(S,k),(T,k2)]:
                err=max(err,np.max(abs(A-scatter(w,m,ks,mu,c,False))))
                unit=max(unit,np.max(abs(A.conj().T@A-np.eye(2))))
                recip=max(recip,np.max(abs(A-A.T)))
            delta=S-T; sv=np.linalg.svd(delta,compute_uv=False);rank=max(rank,sv[-1]); C=abs(delta[1,0])**2/4;mx=max(mx,C);count+=1
            assert C<=.25+1e-9
        maxima[mode]=mx
    print('pairs',count,'full vs reduced',err,'unitarity',unit,'reciprocity',recip,'second singular value',rank,'max conversion',maxima)
    assert max(err,unit,recip,rank)<1e-8
    w=.8;m=np.ones(2);mu=np.zeros(2);c=np.ones(2)
    a=scatter(w,m,np.array([1.]),mu,c)
    for k in [1e-2,1e-4,1e-6,1e-8]:
        b=scatter(w,m,np.array([k]),mu,c); C=abs(a[1,0]-b[1,0])**2/4;print('single weak spring',k,C)
    assert abs(C-.25)<1e-7
    n=4;m=np.ones(n);mu=np.zeros(n);c=np.ones(n)
    a=scatter(np.sqrt(.75),m,np.full(n-1,.75),mu,c);b=scatter(np.sqrt(.75),m,np.full(n-1,.25),mu,c)
    C=abs(a[1,0]-b[1,0])**2/4
    print('three bonds exact resonance control',C,abs(a[0,0]),abs(b[0,0]));assert abs(C-1)<1e-12
if __name__=='__main__':main()
~~~

Physical discriminator: build two coupled chains with common isotropic resonators and one rotated anisotropic spring, independently measure leads, stiffness principal axes and all outgoing polarization fluxes. Change resonator masses and positions without adding anisotropy; the 25% opposite-port ceiling is unchanged. Three-bond opposite-parity resonant slab is a positive control. Reflected converted flux must be measured separately. Loss, extra propagating branches, nonlinearity and additional inadvertent contrast need separate checks. The result does not demonstrate self-assembly or prime/logarithmic spectrum generation. No broad RH hypothesis falsification.

Manager handoff via shared note: audit rank-one resolvent identity, reciprocity and the distinction between transmitted and total cross conversion. Common dynamical inertial complexity cannot lift this bound; independent anisotropic directions matter. Next investigate whether noncommuting local principal axes create a physically observable geometric rotation or protected transport beyond this commuting model, with native energy and independently calibrated geometry; no additional rank-one sweeps. Previous schedules unchanged.
