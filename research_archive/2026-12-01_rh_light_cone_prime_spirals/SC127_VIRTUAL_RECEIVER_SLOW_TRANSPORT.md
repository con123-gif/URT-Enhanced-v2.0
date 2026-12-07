# SC127 — 2026-12-07 — Virtual receiver mediates order-one slow redistribution

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite sparse-model theorem and executed sandbox certificate. P1/G1 OPEN. Manager handoff: SC126's one-period leakage is not merely bounded micromotion. In an exact invariant subspace of its full detuned Hamiltonian, virtual receiver excitation mediates a finite redistribution of source populations at t proportional to g^-2 despite receiver population uniformly O(g²). The transfer is coherent and recurrent, not irreversible or evidence of an arithmetic spectrum. No user notification.

## Preflight
Read root AGENTS, project AGENTS absent (404), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (opening portions), CI summary 0547852c (run 47730291227, predates this work), BOARD 33edf684 (M127 tail), SPIRAL_COMPUTATION b5cf0ec0, exact preceding commit 000adc4b837575daf45de4baeb01b1ac1099da8a, file SC126_STROBOSCOPIC_MODULAR_LEAKAGE.md. The supplied conversation and project ledger recover original prime-log and golden controls, not full November transcripts. No claim of literature priority. User's separate physics direction supersedes native queue and registry; no edits to previous records, gates, schedules, or protected workflows.

## Exact derivation
SC126's full reciprocal triad Hamiltonian has source frequency |k|², even receiver momentum 2m, receiver frequency 2|m|²+10, distinct source endpoints m±u, and real unit triad coupling g. Start only a_(±1,0)=x, a_(0,±1)=y, receiver empty. The only permitted distinct occupied pairs have m=0: cross-axis pairs have odd total momentum and are excluded. Once only m=0 receiver is active, it couples opposite source endpoints, and cannot excite any initially empty source pair. Equal amplitudes within each opposite pair persist by symmetry. Thus for any square cutoff K≥1 this is an exact invariant subspace, not a four-mode approximation to other active modes. In interaction picture for sources and rotating receiver b=B exp(i d t), d=-8, write S=x²+y²:
    i x'=g b conj(x), i y'=g b conj(y), i b'=-d b+g S.
Here time and frequencies are dimensionless as in SC126. Physical angular frequencies are divided by t0; physical time is t0 t. The exact invariants are Q=2(|x|²+|y|²+|b|²)=1, Hrot=-d|b|²+2g Re(conj(b)S)=0 (initial receiver empty), and Jy=2 Im(conj(x)y). Direct differentiation verifies the first two; derivative of conj(x)y is i g(conj(b)xy-b conj(xy)), real. Momentum is zero identically. Since |S|≤1/2, Hrot=0 implies |b|≤g/|d| for g≥0 (including when b=0). This is an all-time receiver amplitude bound, not a stroboscopic estimate.

**Uniform second-order averaging on the slow time τ=g²t.** For fixed d=-8 and bounded τ, set r=b-(g/d)S. Then r'=id r-(g/d)S', with r=O(g), x',y',S'=O(g²) uniformly for all physical t by the preceding bounds. In the integral equation for x, the remainder -ig∫r conj(x)dt is O(g²) uniformly for t≤L/g²: substitute r=(r'+(g/d)S')/(id), integrate the r' term by parts, bound its endpoints by O(g), its remaining integrand by O(g³), and the S' term by O(g³). Multiply by g. The same argument applies to y. The effective vector field is Lipschitz on the bounded source ball; Gronwall on [0,L] in τ proves uniform O(g²) amplitude error (constants depend on L,d; not on g). Thus the effective equations, with exactly the original source initial values, are
    i dx/dτ=S conj(x)/d, i dy/dτ=S conj(y)/d.
They are the restriction of canonical quartic Hamiltonian |a_+ a_- + a_up a_down|²/d in the four-source amplitudes (differentiate before identifying equal opposite pairs). Equivalently the reduced symplectic weights are 2 for x and y. They conserve N=|x|²+|y|²=1/2 and Jy. With Jx=2 Re(conj(x)y), Jz=|x|²-|y|², direct differentiation yields dJz/dτ=2 Jy Jx/d, dJx/dτ=-2 Jy Jz/d. Therefore
    Jz(τ)=Jz(0) cos(2 Jy τ/d)+Jx(0) sin(2 Jy τ/d).
The SC126 charge is I=-|x|²+2|y|²-|b|². Hence uniformly on bounded slow time,
    I(τ/g²)=1/4-(3/2)[Jz(0)cos(2 Jy τ/d)+Jx(0)sin(2 Jy τ/d)]+O(g²).
For x=1/2,y=exp(iπ/4)/2, Jy=Jx=1/(2sqrt(2)), Jz=0; initial derivative with respect to τ is 3/64, recovering the coefficient 3π/64 from SC126. At τ=12 the predicted transfer is about 0.463, independent of g to leading order, while the receiver population tends uniformly to zero. The effect does not accumulate indefinitely: the limiting motion is periodic. Real preparations have Jy=0 and no leading population transfer. Equal magnitudes with relative phase π/2 have S=0 and are exactly stationary with receiver zero. Both the transfer and dark-state controls have identical Q, momentum and initial Hrot, and identical original free energy (one dimensionless unit). These are not phase profiles equivalent under a translation or common phase.

Physical test: four degenerate opposite traveling source modes in the selected even-momentum reciprocal receiver geometry, receiver detuning independently measured and large relative to coupling. Prepare the equal-magnitude phases above and track the signed source population and receiver power for fixed scaled duration τ=g²t. Halving g predicts fourfold longer measurement duration and roughly fourfold smaller upper bound on receiver power, but the same leading source redistribution; dark preparation should stay dark. Repeated source population exchanges are predicted rather than a one-way flow. Additional receiver couplings, odd receiver momenta, noise, losses and symmetry breaking are outside this derivation. This is a conventional virtual interaction mechanism in a selected Hamiltonian, not evidence of prime frequencies or a fundamental physical identification.

## Executed certificate
Python/NumPy/Numba sandbox /tmp/sc127.py, 60 fixed-step RK4 integrations (10 preparations × 3 g × 2 step refinements), all assertions passed first execution. Sample every π dimensionless time until nearest integer recurrence to τ=12. Coarse 256, fine 512 steps per π. Random seed 127, four independent random relative phases. Equal magnitudes for real, dark, SC126, golden angle and non-golden phase controls. Inverse-square pair-index control px=.8, relative phase π/4, uses powers proportional to 1 and 1/4, matched energy and Q; it is NOT a radial power-law spectrum because the source frequencies are all degenerate. Golden angle is merely a chosen preparation phase; no golden geometry claimed. Maximum fine sampled charge error from averaged formula 0.0014866707508707222; max sampled absolute Q/Hrot drift 1.1879617239137635e-8; max Jy drift 1.7569279364693102e-13; max coarse/fine final charge discrepancy 3.0291457675524214e-7. The bound |b|≤g/8 held at every sampled recurrence. Error is sampled numerical evidence, not a rigorous numerical enclosure. No independent integrator. These are terminal charge differences (not spectral densities), followed by max trajectory error at g=.2,.1,.05:
```
SC126       +.460155755 +.462520357 +.462750791 | .0012268119 .0003072898 .0000768555
real        -.000929049 -.000233029 -.000058280 | .0009290493 .0002330294 .0000582797
dark         0           0           0         | 0           0           0
golden      -.467453065 -.469221816 -.469274158 | .0002945727 .0000736945 .0000184341
non-golden  +.197606100 +.198053280 +.198116459 | .0003493680 .0000874728 .0000218725
power-index +.467117040 +.470623134 +.470814053 | .0010143010 .0002546092 .0000636902
random-0    +.372912524 +.375776343 +.376055974 | .0014866708 .0003728992 .0000932686
random-1    +.186380752 +.186790936 +.186849642 | .0003255170 .0000815006 .0000203791
random-2    -.225984514 -.226404205 -.226446663 | .0002570340 .0000643360 .0000160872
random-3    -.453842814 -.455804095 -.455830957 | .0001755622 .0000439063 .0000109826
```
At different g the final τ differs slightly due to rounding recurrence; the trajectory error uses actual τ. A random preparation is not automatically worse than golden, and comparison is not a statistical test of phase optimality. Finite sparse geometry cannot generate new spatial harmonics or a logarithmic spectrum. No lab or external novelty claim, independent manager audit pending.

Executed replay (save as sc127.py; requires NumPy and Numba):
~~~python
import numpy as np
from numba import njit
import json
D=-8.
@njit
def f(z,g):
    x,y,b=z
    return np.array([-1j*g*b*x.conjugate(),-1j*g*b*y.conjugate(),1j*D*b-1j*g*(x*x+y*y)])
@njit
def evolve(z0,g,periods,steps):
    z=z0.copy(); dt=np.pi/steps; n=periods*steps; drift=0.; maxb=0.; jdrift=0.; err=0.
    x,y,b=z; Jx=2*(x.conjugate()*y).real; Jy=2*(x.conjugate()*y).imag; Jz=abs(x)**2-abs(y)**2
    for i in range(n+1):
        if i%steps==0:
            x,y,b=z; tau=g*g*i*dt
            q=2*(abs(x)**2+abs(y)**2+abs(b)**2)
            h=-D*abs(b)**2+2*g*(b.conjugate()*(x*x+y*y)).real
            j=2*(x.conjugate()*y).imag
            drift=max(drift,abs(q-1),abs(h)); jdrift=max(jdrift,abs(j-Jy)); maxb=max(maxb,abs(b))
            I=-abs(x)**2+2*abs(y)**2+abs(b)**2*(-1)
            pred=.25-1.5*(Jz*np.cos(2*Jy*tau/D)+Jx*np.sin(2*Jy*tau/D))
            err=max(err,abs(I-pred))
        if i==n: break
        k1=f(z,g); k2=f(z+dt*k1/2,g); k3=f(z+dt*k2/2,g); k4=f(z+dt*k3,g); z+=dt*(k1+2*k2+2*k3+k4)/6
    x,y,b=z; I=-abs(x)**2+2*abs(y)**2-abs(b)**2
    return I,err,drift,jdrift,maxb

def run():
    phi=(1+np.sqrt(5))/2; rng=np.random.default_rng(127)
    prof={'SC126':(np.pi/4,.5),'real':(0.,.5),'dark':(np.pi/2,.5),'golden':(2*np.pi/phi**2,.5),'non-golden':(2*np.pi/np.sqrt(2),.5),'power-index':(np.pi/4,.8)}
    prof.update({f'random-{i}':(theta,.5) for i,theta in enumerate(rng.uniform(0,2*np.pi,4))})
    rows=[]
    for label,(theta,px) in prof.items():
        x=np.sqrt(px/2); y=np.sqrt((1-px)/2)*np.exp(1j*theta); z=np.array([x,y,0j],complex); I0=-abs(x)**2+2*abs(y)**2
        out=[]
        for g in [.2,.1,.05]:
            n=round(12/(np.pi*g*g)); tau=n*np.pi*g*g; jx=2*(x.conjugate()*y).real; jy=2*(x.conjugate()*y).imag; jz=abs(x)**2-abs(y)**2
            pred=.25-1.5*(jz*np.cos(2*jy*tau/D)+jx*np.sin(2*jy*tau/D))
            coarse=evolve(z,g,n,256); fine=evolve(z,g,n,512)
            assert max(fine[2],fine[3])<2e-6,(label,g,fine)
            assert fine[4]<=g/abs(D)+1e-7,(label,g,fine)
            assert abs(coarse[0]-fine[0])<2e-5,(label,g,coarse,fine)
            assert fine[1]<.05*g*g+1e-9,(label,g,fine)
            out.append(dict(g=g,periods=n,tau=tau,I0=I0,pred=pred,observed=fine[0],maxerr=fine[1],drift=fine[2],jy_drift=fine[3],max_strobe_b=fine[4],ref=abs(coarse[0]-fine[0])))
        rows.append(dict(label=label,theta=theta,px=px,runs=out))
    return rows
if __name__=='__main__':
    rows=run();print(json.dumps(rows,indent=2))
~~~

## Resume here
Next investigate general off-resonant multi-receiver elimination in a model with independently fixed sign-definite detunings, derive induced quartic resonant couplings and whether their structural closure can genuinely expand a finite source support while Q and energy remain conserved. Do not extrapolate the sparse integrable rotation or repeat static resonance scans. Compare with a null model in which the effective four-wave coupling is removed. Manager independent audit requested. Prior archive, protected workflows and schedules unchanged.
