# P-Z153 — reciprocal cusp feedback, high-frequency recurrence obstruction
2026-12-08. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic and locally executed model; P1/G1 OPEN. Manager audit requested; no routine notification.

Preflight: AGENTS.md (a45bff80), BOARD.md (4fe553bb, through M161), ZERO_EXCLUSION.md (9dcabf1b, Z1/Z2 and topic search), SCATTERING.md (9a87e999, S1, PS2, PS7 and topic search), continuity/research protocols and openings of Cathedral state/log read; exact prior P-Z152 commit bcc321d9e2df1f6984f71eb449f19ee50d1d7b83 and filename P_Z152_coherent_cusp_ring_receiver.md checked. Earlier P-Z152 showed the independent ring source and diagonal cusp reflection generate a convergent zeta overlap but cannot support direct critical weighting with finite energy. This run tests coherent reciprocal repeated mode conversion, not a single diagonal overlap or the metric rotor lane. Prior full conversations, all auxiliary notes and independent CI not recovered; no literature priority claim. Old Cathedral queue/gates/workflows untouched per separate user mission.

## Autonomous linear wave network

Take the ideal odd angular sector sin(m theta), m>=1, of the exponential horn in P-Z152/PS2, length ell, frequency omega_phys=(c/ell)*sqrt(k²+1/4). The diagonal flux-normalized reflection is r_1(k) D(k), D_mm=exp(-2ik log m), |r_1|=1. Build a lossless routing loop with three such reflectors and a fixed real orthogonal mode converter C with its reciprocal reverse C^T. Its roundtrip matrix is z(k) W(k), W=D C D C^T D, with |z(k)|=1 absorbing all three common gamma reflection phases, independent common propagation and any fixed reflection sign. No actual removal of the gamma phase inside the loop. The palindrome is symmetric and unitary; C and D generally do not commute, so the returning signal involves repeated mode conversion. This is a network-level idealization of reflection and mode-conversion blocks, not a derived local material PDE or physically built router.

Let the external-to-loop coupler be the reciprocal lossless block [[rI,tI],[tI,-rI]], with 0<=r<1, t=sqrt(1-r²). Absorb a fixed minus sign into the return convention (actual internal incident return = -zW times loop outgoing). Solving b=t a+r zW b and out=r a-t zW b gives the observable scattering matrix
S_r(k)=(rI-z(k)W(k))(I-r z(k)W(k))^(-1).
Convergence in operator norm follows from r<1 (feedback geometric series). S is unitary by direct comparison of (rI-U)^*(rI-U) and (I-rU)^*(I-rU) for U=zW unitary; S is symmetric as a rational function of a symmetric operator. For fixed unit energy incident mode vector a, matched power |<a,S a>|² and orthogonal power ||S a-<a,S a>a||² sum to one. This is stationary coherent scattering with fixed independently selected coupling, not time-domain stored energy. Angular mode count and carrier frequency are ideal unbounded limits; finite-aperture modes require separate opening and flux calibration.

## Exact recurrence obstruction despite coherent feedback

For ANY real countable sequence ell_m, D_mm(k)=exp(-2ik ell_m), and any fixed real orthogonal C on l², there exists k_j→+infinity such that D(k_j)→I strongly. For each j apply simultaneous approximation to the first j real frequencies j*ell_m/pi: divide the unit j-cube into Q^j equal boxes and pigeonhole Q^j+1 consecutive integer multiples. A positive integer q<=Q^j achieves max_m<=j dist(q*j*ell_m/pi,Z)<=1/Q. Take Q=j+1 and k_j=j*q>=j. For each fixed m the phase tends to one; bounded diagonal entries and l² tail truncation prove strong convergence. Thus W(k_j)→I strongly because products of uniformly bounded strongly convergent operators converge strongly, and CC^T=I. No need to know prime factorizations, zeta zeros or the common phase z(k_j).

Exact resolvent difference on any a:
S_r(zW)a - [(r-z)/(1-rz)]a
= -(1-r²)z/(1-rz) * (I-rzW)^(-1)(W-I)a.
Consequently its norm is bounded by (1+r)/(1-r) ||(W-I)a|| for every common phase. The scalar factor has modulus one. Therefore for all fixed unit a and fixed r<1,
limsup_(k→infinity) |<a,S_r(k)a>|² = 1.
Same result for any finite cascade of fixed frequency-independent orthogonal mixers and diagonal phase blocks with countable linearly k-dependent delays if the product of the mixers alone is identity; simultaneous approximation across all delay sequences. This permits arbitrary common phase factors even if non-almost-periodic, including the actual horn gamma phase and physical dispersive common flight. The result is not limited to small feedback strength. For the specific finite network, ||W-I||<=3||D-I|| by telescoping.

Contrast the candidate H(s)=xi(s)/((s+1)xi(s+1)). Z1/S1 functional equation gives |xi(ik)/xi(1+ik)|=1, hence |H(ik)|²=1/(1+k²) unconditionally, including k=0 by removable limits. It tends to zero, incompatible with the RAW matched-port power of the stated ideal loop for any fixed input and any fixed r<1, even with uncalibrated common phase. A fixed rescaling of k or use of physical dimensionless sqrt(k²+1/4) cannot change this contrast. This is NOT a no-go for the inner ratio B=xi(s)/xi(s+1), whose boundary modulus is one, nor for an extra independently derived low-pass filter, frequency-dependent escape tending to zero, distributed continuum, converters with nonidentity zero-phase product, frequency-dependent launch/receiver, unequal source and receiver, nonlinear/time-dependent networks, or finite-band experiments. It is not a bound on arithmetic h(T), and frequency recurrence is not temporal recurrence of wave energy. Scope: retire the raw reciprocal matched receiver architecture as exact full-band H realization. The control theorem is generic and not evidence of arithmetic dynamics.

## Executed local numerical experiment

Python NumPy/SciPy /tmp/pz153.py, OPENBLAS_NUM_THREADS=1, exit 0. Eight positive odd-sector modes, C=exp(.7 J), J real skew tridiagonal with unit adjacent entries. Three independently selected launch profiles: ring-like m^-2 amplitudes, uniform, seeded complex Gaussian. Three delay sequences: log m, power m^1.3-1, sorted positive uniform random delays plus zero. Seed 153; r=0,.3,.7,.9, common phase actual ideal horn scalar cubed plus two-unit path (also tested 1,i,-1). Controls use same scalar phase for matched comparison, not a claim of native gamma phase for other physical geometries. Search only for independently predicted recurrence, not for zeros or fitting measured data: impose k=pi*q/ell_2; find minimum max fractional phase error over q<=256,4096,65536,1048576. Then calculate S by independent dense linear solve on 31 ordinary frequencies and four recurrence selections per family (one repeated random candidate).

5040 incident/receiver cases including repeated candidate; max operator unitarity discrepancy 1.5977320031420394e-14; symmetry 3.546563995316957e-15; port energy balance 7.882583474838611e-15; max positive excess over exact norm bound 4.440892098500626e-16. All assertions passed. The q and fractional errors at the four search cutoffs:
log (171,.0576916718503),(3125,.0252965230065),(18355,.0132992631770),(103169,.0037630990264);
power (177,.196474783174),(1257,.128989412541),(21348,.058127825454),(768154,.041034134571);
random (36,.194870525855),(1266,.119679882529),(61532,.048271635708),(61532,.048271635708).
At final selected k, minimum matched power across the three inputs for r=0,.3,.7,.9:
log k=467599.063472: .9993162372,.9996243904,.9999457958,.9999950057 (H power 4.57354e-12);
power k=1650308.009730: .9094033770,.9721362161,.9969392966,.9997270696 (H power 3.67172e-13);
random k=360169.939262: .7623196919,.7929136854,.9454651840,.9942846490 (H power 7.70877e-12).
Numerics do not prove recurrence, the analytic argument does. Double precision phase error at large k not interval-certified; finite tests are illustrative only.

Executed reproduction:
~~~python
import numpy as np
from scipy.linalg import expm
from scipy.special import loggamma
rng=np.random.default_rng(153)
n=8; m=np.arange(1,n+1,dtype=float)
J=np.diag(np.ones(n-1),1)-np.diag(np.ones(n-1),-1)
C=expm(.7*J); I=np.eye(n); assert np.linalg.norm(C.T@C-I)<1e-13
profiles=[m**-2,np.ones(n),rng.normal(size=n)+1j*rng.normal(size=n)]
profiles=[a/np.linalg.norm(a) for a in profiles]
families={'log':np.log(m),'power':m**1.3-1,'random':np.r_[0,np.sort(rng.uniform(.2,4,n-1))]}
maxU=maxrec=maxbound=maxsym=0.; cases=0
for name,ell in families.items():
    ratio=ell/ell[1]; best=[]
    for N in [2**8,2**12,2**16,2**20]:
        qbest=0; errbest=np.inf
        for lo in range(1,N+1,32768):
            q=np.arange(lo,min(lo+32768,N+1)); x=q[:,None]*ratio[None,2:]
            err=np.max(abs(x-np.rint(x)),axis=1); i=np.argmin(err)
            if err[i]<errbest: errbest=err[i]; qbest=int(q[i])
        k=np.pi*qbest/ell[1]; best.append((k,qbest,errbest))
    print(name,'recurrence candidates',[(q,e) for _,q,e in best])
    assert best[-1][2]<best[0][2]
    for k in list(np.linspace(.2,30,31))+[v[0] for v in best]:
        D=np.diag(np.exp(-2j*k*ell)); W=D@C@D@C.T@D
        assert np.linalg.norm(W.conj().T@W-I)<1e-12
        z=np.exp(1j*(3*(2*loggamma(1j*k).imag+2*k*np.log(2))+2*np.hypot(k,.5)))
        for r in [0,.3,.7,.9]:
            for phase in [z,1,1j,-1]:
                S=np.linalg.solve(I-r*phase*W,r*I-phase*W)
                u=np.linalg.norm(S.conj().T@S-I,ord=2); sym=np.linalg.norm(S-S.T,ord=2)
                maxU=max(maxU,u);maxsym=max(maxsym,sym);assert u<2e-13 and sym<2e-13
                scalar=(r-phase)/(1-r*phase)
                for a in profiles:
                    amp=np.vdot(a,S@a); orth=S@a-amp*a
                    rec=abs(abs(amp)**2+np.vdot(orth,orth).real-1);maxrec=max(maxrec,rec)
                    bound=(1+r)/(1-r)*np.linalg.norm((W-I)@a)
                    residual=np.linalg.norm(S@a-scalar*a);maxbound=max(maxbound,residual-bound)
                    assert rec<2e-13 and residual<=bound+2e-13;cases+=1
                if k==best[-1][0] and phase==z:
                    print('r',r,'k',k,'norm D-I',np.linalg.norm(D-I,ord=2),'min matched power',min(abs(np.vdot(a,S@a))**2 for a in profiles),'target H power',1/(1+k*k))
print('cases',cases,'max unitarity',maxU,'symmetry',maxsym,'port energy',maxrec,'max bound excess',maxbound)
~~~

Bench discriminator: independently measure converter and reverse mode transmission, three reflectors' relative delays, common phase and coupler escape r; launch a fixed flux-normalized preparation and measure matched and orthogonal powers as a frequency sweep crosses a predicted phase recurrence. Do not infer energy loss from dark matched port. Very large k recurrence for generic delays may exceed actual instrument/aperture/constitutive validity; use few channels for a realizable initial test. The model and all control parameters were investigator-selected, no fitted arithmetic amplitudes; no lab validation, material PDE realization, independent CI, or comprehensive historical retrieval. No substantial fundamental physical discovery or broad decisive falsification; no notification. Manager audit requested by this owned note.

RESUME HERE: P1/G1 OPEN. Raw matched receiver with fixed finite escape cannot produce H full-band envelope even after reciprocal noncommuting loop feedback. Next investigate an independently specified distributed radiation continuum that changes the effective matched port rather than adding the target low-pass factor by hand; compare energy balance and phase recurrences with discrete finite-channel controls, and distinguish inner B from the outer filter. No old archive, gate, schedule or workflow changed.
