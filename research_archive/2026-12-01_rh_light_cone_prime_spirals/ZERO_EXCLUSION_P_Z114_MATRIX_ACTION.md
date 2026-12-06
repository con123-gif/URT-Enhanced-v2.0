# P-Z114 — reciprocal frequency conversion: matrix-valued action and a hidden exchange blockade
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact reduced Hamiltonian and local certificate. P1/G1 OPEN. Manager independent audit requested. No user notification: no arithmetic generator, no new fundamental law or literature priority claim.

## Continuity and scope
Root AGENTS, research state 91e1c96f, old log 4fccb595, protocol ca67d897, continuity 61459cfd, own ZERO_EXCLUSION 9dcabf1b, BOARD 7f4372a3 through M120 and previous P-Z113 commit 4e304a3d1879d5b014f7729a2e16750f4f5318cd checked. P-Z12 already treated scalar three-mode conversion and logarithmic delay; M90 concerns multiple gain channels and M109 prepared phase matching. Here the discriminator is a matrix action invariant in two degenerate frequency multiplets and exact cancellation of pump exchange despite large local reciprocal conversion, not another scalar delay or gain calculation. Board M120 assigns protected degeneracy with energy exchange. The target H(s) and exact arithmetic wavefront restrictions are unchanged. No old gates, protected workflows or files modified. Full historical conversation and exhaustive auxiliary-file retrieval incomplete. Ordinary Manley–Rowe relations are established background: https://archive.nptel.ac.in/content/storage2/courses/115101008/modules/module2/lec12/1.2.html and https://doi.org/10.1093/oxfordhb/9780199640397.013.0003 (the latter DOI not verified; use verified chapter DOI https://doi.org/10.1093/acprof:oso/9780198702764.003.0003 instead). No claim of novelty for the symmetry argument.

## Model and exact obstruction
Consider lossless resonant sum-frequency conversion in a closed cavity. Two complex polarization envelopes a,b in C^2 have independently measured carrier frequencies omega_a,omega_b; scalar c is the pump at omega_c=omega_b-omega_a>0. Use action unit I0, time unit tau0 and energy unit I0/tau0, amplitudes scaled by sqrt(I0). All following quantities dimensionless, with physical carrier frequencies divided by 1/tau0. Canonical complex Hamilton equations i zdot=partial_{z*} H. For a real diagonal coupling G=diag(g1,g2) the rotating-wave Hamiltonian in the lab-frame variables is
H = omega_a ||a||^2 + omega_b ||b||^2 + omega_c |c|^2 + 2 Re(c b^* G a).
Exact resonance removes the carrier factors in the interaction picture, giving autonomous equations
i adot=c* G b, i bdot=c G a, i cdot=a^* G b.
This is a specified finite envelope model, not an exact Maxwell derivation or a Cathedral operator. Real G and real Hamiltonian imply reciprocal exchange; reversal takes all envelopes to their complex conjugates and reverses time. Positive free carrier energy and the two action invariants bound all amplitudes on each trajectory; the cubic Hamiltonian need not be bounded below globally.

Let A=||a||^2,B=||b||^2,C=|c|^2. Differentiation gives Bdot=2 Im(c b^* G a), Adot=Cdot=-Bdot. Hence A+B and B+C, the free energy, interaction energy and full H are constant. In addition each |a_j|^2+|b_j|^2 is constant. No externally maintained pump assumed.

If G=g I, let X=[a b] and M=X X^*=a a^*+b b^*. Then i Xdot=X K(t) where K=[[0,g c],[g c*,0]] is Hermitian. It follows by direct differentiation that Mdot=0, independently of c's nonlinear backreaction. More generally any common Hermitian mixing among band columns conserves X X^*, including time-dependent couplings; this statement requires identical mixing for all internal components, not merely equal total energy. For two bands and two polarizations, X^*X has the same eigenvalues lambda_min,lambda_max as M; its second diagonal entry is B. Thus
lambda_min <= B(t) <= min(lambda_max,B(0)+C(0)).
The lower bound can exceed zero even with sufficient pump energy for complete downconversion. The usual scalar action invariants do not imply this extra lower bound. The conserved matrix is observable from polarization-resolved coherent measurements in each band, not from total intensities alone. It constrains the whole trajectory, not a transient linear frequency degeneracy. No claim that the nonlinear temporal frequencies remain equal.

In the full-rank balanced case M=lambda I, X^*X=lambda I identically. Hence a^*b=0, B=A=lambda, c(t)=c(0). For a(0)=sqrt(lambda)e1, b(0)=sqrt(lambda)e2 and real c0, a(t)=sqrt(lambda)(cos theta e1-i sin theta e2), b(t)=sqrt(lambda)(-i sin theta e1+cos theta e2), theta=g c0 t. Each polarization undergoes complete local conversion, yet the total signal-band action and pump action are exactly constant. The pump is still a dynamical variable; its zero net exchange results from cancellation of two opposite local currents. This is not absence of interaction. Two states with the same scalar actions and different M may allow different net exchange.

For orthogonal initial columns with norms squared A0>B0 and real c0>0, the same formula with the separate initial column amplitudes holds with theta'=g c(t) and c real. B=B0+(A0-B0)sin^2 theta and c^2=C0-(A0-B0)sin^2 theta. If C0>A0-B0 then theta increases monotonically (g>0) through pi/2 in finite time and the upper matrix bound is attained. If 0<C0<A0-B0 then c reaches zero at theta=arcsin(sqrt(C0/(A0-B0))) in finite time (integrable square-root turning point) and the scalar pump bound is attained instead. At equality the approach to pi/2 is asymptotic, not a finite complete transfer. This proves sharpness for these preparations, not for arbitrary relative phases or detunings.

For G unequal the matrix conservation generally fails even though scalar actions and H survive. For the balanced orthogonal preparation with lambda=1 and c0 real, B'(0)=0 and B''(0)=2 c0^2(g1^2-g2^2), by differentiating the complex equations at t=0. Thus B(t)=1+c0^2(g1^2-g2^2)t^2+O(t^3) and the balanced matrix blockade is broken at second order by coupling contrast. Matching sum g_j^2 across controls does not preserve it. This is a physical distinction between coherent symmetry and energy conservation; neither gives independent prime logarithms or an RH line.

## Experimental prediction and controls
Independently calibrate carrier frequencies, pump action and both polarization mixing coefficients from weak conversion. Prepare orthogonal equal-action lower and upper bands and release a finite coherent pump in a reciprocal cavity. Resolve both polarizations coherently and compare individual currents, net pump depletion, and reconstructed M. Symmetric coupling predicts full local transfer but no net pump change, whereas calibrated unequal coupling predicts the signed quadratic onset above. For unequal orthogonal preparations, scan pump action and check the sharp bound; use different relative polarization phases as controls. Match total initial free energy where possible, measure interaction energy/phase separately. Cavity loss, dephasing, detuning, polarization-mode mismatch, counterrotating terms, detector bandwidth and additional modes break the ideal model; they need separate characterization. These are prepared multiplets, not autonomously selected logarithmic clocks. No physical mapping from M to the arithmetic transfer H has been established.

## Executed numerical certificate
Local container Python/NumPy/SciPy. 9 combinations of three coupling profiles and three preparations, each DOP853 plus independent tighter RK45 (18 integrations), and one weak-pump integration. All assertions passed. No CI or laboratory execution. Matched RMS couplings [1,1], [1.26491106,.63245553], [1.29058635,.57826194]; last drawn with seed 114. All have equal initial total free energy within each preparation, but nonorthogonal initial interaction energy is not generally matched across profiles. Carrier frequencies 1,3,2, selected c0=1.4, weak control .4, nonorthogonal preparation chosen by investigator; not fitted and not measured physical data. Max absolute ledger residual 1.1713829906057072e-10 and max independent solver B difference 7.26649851401362e-11 (both for 18-run main sweep). At equal flat preparation B range [0.9999999999999972,1.0000000000000009], local swing .9999999996626885, M drift 2.7755575615628914e-15. Equal power B range [1.8750678797436345e-6,1.562499997716004], random [.022060741612880057,1.9978217989838143]. Their short-time ratios to predicted quadratic coefficient at t=.001 are .9999982933554044 and .999998249600058. Flat unequal B range [.5000000000000001,1.4999999370650179], weak pump max .6599999999999977. Flat nonorthogonal B range [.7783131124759528,1.176355624277568]; conservation bound respected but not necessarily saturated. These are finite sampled extrema not exact continuous-time maximum estimates. No seed averaging, carrier-resolved or spatial simulation.

Executed code:
~~~python
import numpy as np
from scipy.integrate import solve_ivp

def run(g,a,b,c,method='DOP853',rtol=1e-11,step=.05,T=16):
    g=np.asarray(g); a=np.asarray(a,complex); b=np.asarray(b,complex); z0=np.r_[a,b,complex(c)]
    def rhs(t,z):
        a,b,c=z[:2],z[2:4],z[4]
        return -1j*np.r_[c.conjugate()*g*b,c*g*a,np.vdot(a,g*b)]
    t=np.unique(np.r_[np.linspace(0,T,3201),.001,.002,.004])
    s=solve_ivp(rhs,(0,T),z0,t_eval=t,method=method,rtol=rtol,atol=rtol/100,max_step=step);assert s.success
    a,b,c=s.y[:2].T,s.y[2:4].T,s.y[4]; A=np.sum(abs(a)**2,1);B=np.sum(abs(b)**2,1);C=abs(c)**2
    M=a[:,:,None]*a[:,None,:].conj()+b[:,:,None]*b[:,None,:].conj()
    H=A+3*B+2*C+2*np.real(c*np.sum(b.conj()*g*a,axis=1))
    inv=max(np.max(abs(A+B-A[0]-B[0])),np.max(abs(B+C-B[0]-C[0])),np.max(abs(H-H[0])),np.max(abs(np.diagonal(M,axis1=1,axis2=2)-np.diagonal(M[0]))))
    me=np.max(abs(M-M[0]));l=np.linalg.eigvalsh(M[0]);vi=max(0.,l[0]-B.min(),B.max()-l[1]);
    return dict(t=t,B=B,C=C,inv=inv,me=me,vi=vi,lo=B.min(),hi=B.max(),local=np.max(abs(b[:,0])**2)-np.min(abs(b[:,0])**2),l=l)

def cert():
    rng=np.random.default_rng(114); p=np.array([1.,.5]);r=rng.uniform(.4,1.6,2)
    profiles={'flat':np.ones(2),'power':p/np.sqrt(np.mean(p*p)),'random':r/np.sqrt(np.mean(r*r))}
    preps={'equal':([1,0],[0,1],1.4),'unequal':([np.sqrt(1.5),0],[0,np.sqrt(.5)],1.4),'nonorthogonal':([1,0],[.3+.2j,np.sqrt(.87)],1.4)}
    maxinv=maxref=0
    for k,g in profiles.items():
        for n,(a,b,c) in preps.items():
            d=run(g,a,b,c);e=run(g,a,b,c,'RK45',2e-12,.025);err=np.max(abs(d['B']-e['B']));maxref=max(maxref,err);maxinv=max(maxinv,d['inv'],e['inv']);assert err<1e-8 and maxinv<1e-8
            print(k,n,'g',g,'B range',d['lo'],d['hi'],'local swing',d['local'],'M drift',d['me'],'bound violation',d['vi'],'ref',err)
            if k=='flat':
                assert d['me']<1e-8 and d['vi']<1e-8
                if n=='equal':assert d['local']>.999 and d['hi']-d['lo']<1e-8
                if n=='unequal':assert d['hi']>1.4999 and d['lo']<.5001
            elif n=='equal':
                t=d['t']; ix=np.where(t==.001)[0][0]; pred=c*c*(g[0]**2-g[1]**2); ratio=(d['B'][ix]-1)/(.001**2*pred);print('short-time ratio',ratio);assert abs(ratio-1)<1e-4 and d['vi']>.01
    d=run(np.ones(2),[np.sqrt(1.5),0],[0,np.sqrt(.5)],.4);assert d['hi']<=.66+1e-8 and d['hi']>.6599
    print('weak pump upper bound',d['hi'],'max ledger',maxinv,'max solver difference',maxref)
if __name__=='__main__':cert()
~~~

RESUME HERE: matrix-protected exchange has a concrete coherent observable but does not select a frequency ladder. Do not repeat the three-wave mixing family without a genuinely distinct arithmetic discriminator. Manager should audit the exact M conservation, sharpness, and sign of the unequal-coupling second derivative. Next possible distinct mechanism, subject to board coordination: autonomous geometric recurrence with multiplicative event counts and independently measurable physical clock; no prepared logarithmic delays. Preserve prior work and schedules.