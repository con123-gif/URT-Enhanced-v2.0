# P-G87 — exact signed wave action with outgoing lattice leads
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped identity and finite certificate). Manager handoff. No notification: this is a known general mechanism applied to the native chain, not a fundamental RH discovery.

Continuity: AGENTS.md, RESEARCH_STATE (91e1c96f), research log (4fccb595), research/continuity protocols, PRIME_GEOMETRY (c633efb8), current BOARD M87 tail and exact PG86 commit 90ebc3cfdda237a77072e2aac3b15c563f4ea1ee read. Previous PG86 flux and near action equality are prior observations, not independently rerun here. Current old-project CI summary 2026-12-05 09:14:20 PASS, run 47501462287, not a certificate for this new work. Recovered historical summaries in board and prior prompt; full 23 Nov–1 Dec transcripts not recovered here. No old gates, workflow, queue or peer files changed. External provenance: Globosits, Hüpfl, Rotter, Phys. Rev. A 110, 053515 (2024), DOI https://doi.org/10.1103/PhysRevA.110.053515, already establishes pseudounitary Floquet scattering and wave-action continuity in photonics. No novelty claim for the general principle.

## Exact result and physical scope
Use PG86 native chain: unit masses and springs in uniform exterior, finite interior j=0,...,L, two attached masses mu with stiffness kap=mu*[2 sin(pi m/(2L))]^2 at endpoints. Prescribe a small periodic mechanical displacement q(t)=Q cos(Omega t), so stiffnesses kap exp(+-a cos(Omega t)), a=gQ. This is the linear wave problem along a given mechanical history, not autonomous nonlinear ringdown; external modulation can exchange energy. All dimensionless frequencies are measured in sqrt(k0/m0), and a is dimensionless. Generic quadratic and two-harmonic positive stiffness controls below.

For any complex solution of M u''+K(t)u=0 with real symmetric K(t) and constant positive M, d[-Im(u* M u')]/dt=0 in a closed system. For a finite subregion containing both attachments the internal forces cancel pairwise in this derivative, even when their spring strengths depend on time. On a uniform exterior bond j,j+1 define signed action current j_A=Im(conj(u_j)u_(j+1))/2, and density -Im(conj(u_j)m_j u'_j)/2. Direct differentiation yields local continuity; sum over the interior and attachments and average a Floquet solution over one modulation period. The bilinear density is periodic since the common e^(-i w t) phase cancels. Hence the averaged incoming signed action equals outgoing signed action. For a propagating Fourier component w_n=w+n Omega, outgoing r_n=e^(2 i asin(w_n/2)), with |w_n|<2; negative w_n gives negative Im(r_n). Outside the band the outgoing root is real, |r_n|<1, and carries zero average current. Avoid w_n=0 and band endpoints for this calculation.

For amplitude U in an outgoing channel, mean physical energy current (outward) is w_n Im(r_n)|U|^2/2, always positive for a propagating mode, whereas signed action is Im(r_n)|U|^2/2. Thus for single positive-frequency incident wave of unit amplitude,
  A_plus - A_minus = A_in,
  (A_plus + A_minus)/A_in = 1+2 A_minus/A_in,
where A_plus/minus are nonnegative sums of |mean energy flux / w_n| over positive/negative w_n respectively, on both sides. This follows directly from the current identity, no adiabatic approximation. The second equation is an exact counterexample to universal **unsigned** outgoing action conservation whenever negative-frequency mixing is nonzero. The physical energy and unsigned action currents are separately measurable with synchronous exterior strain/velocity records and frequency-resolved scattering amplitudes. Physical units of action current are energy, since energy flux divided by angular frequency has units energy; integrating in time gives action (energy*time). For real signals, avoid 2w/Omega integer, which would cause conjugate Floquet ladders to overlap; otherwise the real part of the complex solution has distinct absolute frequencies. Complex Wronskian is not an exact positive action invariant of a real nonlinear autonomous wave: the real solution's self-Wronskian is identically zero. PG86 finite-time outgoing spectrum is not Floquet scattering from an incident monochromatic wave and cannot be certified by this identity alone.

## Executed exact-boundary experiment
Use sidebands -H,...,H and solve finite block matrix with on-site blocks K0-w_n^2 M-r_n P_boundary; incoming source (r_0^(-1)-r_0) at left boundary of n=0, outgoing amplitudes at left u_0 minus incident, at right u_L. This is exact spatial outgoing elimination for each retained sideband, not a damping sponge. Time Fourier coefficient of stiffness multiplies the symmetric bond outer product in sideband blocks. Fourier convolution is Hermitian for real sampled stiffness, so the truncated signed identity also holds algebraically by imaginary part of u* Mblock u. Truncation refinement tests observables, not a rigorous infinite-sideband convergence proof.

For exponential single-harmonic stiffness the order-j Taylor coefficient in a shifts the sideband label by at most j. Provided the finite unmodulated block operator is invertible, its analytic inverse near a=0 implies an amplitude at sideband n is O(a^|n|), by expansion of the inverse and summing shift lengths. Hence if the first negative-frequency propagating channel is n=-r, total negative action is O(a^(2r)) in a fixed finite truncation; leading coefficient can vanish by interference. Infinite-system version would require suitable uniform resolvent bounds. Detuned incident w=1.57 avoids the prepared compact pole; for Omega=.765147 r=3; for Omega=1.83 r=1. No prime input or fit. The second harmonic control is independent, not required to scale with a.

Local container, Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pg87.py, exit 0. 25 parameter cases, 50 solves (H=8 and 12). All programmed assertions passed. Max signed ledger or relative linear residual 4.05431e-15; max absolute H=8 to H=12 observable change 4.71978e-11. Baseline negative action/incoming at a=.025,.05,.1,.2,.4 respectively 3.31613276e-14,2.15768060e-12,1.47577356e-10,1.24072000e-8,2.84787183e-6. Fast modulation same a: 7.10577522e-7,2.84121757e-6,1.13474065e-5,4.51111415e-5,1.76022781e-4. Measured small-amplitude doubling exponents 6.02383574 and 1.99944536 respectively. Static control exactly unit energy and unsigned action to numerical precision. At a=.2 baseline energy ratio .998672696, fast 1.00005258, quadratic stiffness .969622532, independent second harmonic .999399410. Negative action ratio at a=.2 quadratic 4.82077233e-5, mixed 3.11513875e-6. Largest negative action in seeded random controls .0116575746, so unsigned action excess .0233151492 of incident. This is decisive against exact unsigned conservation in this *driven* model, not against the user's physical RH hypothesis or proof of an autonomous action law. Note the PG86 apparent action deficit/excess is small but cannot be quantitatively explained by these driven tests: incident detuned, modulation fixed, and no nonlinear time-history conversion or low-frequency cutoff reconstruction. 

Exact replay (executed code):
~~~python
import numpy as np
from scipy.linalg import solve
from scipy.special import iv

def scatter(L,m,mu,w,Om,a,H,kind='exp',b=0.,phase=.31):
    ns=np.arange(-H,H+1); freqs=w+ns*Om; d=L+3; N=len(ns)
    K=np.zeros((d,d)); K[:L+1,:L+1]=2*np.eye(L+1)-np.eye(L+1,k=1)-np.eye(L+1,k=-1)
    mass=np.ones(d);mass[-2:]=mu;kap=mu*(2*np.sin(np.pi*m/(2*L)))**2
    M=np.kron(np.eye(N),K).astype(complex); rhs=np.zeros(N*d,complex);r=np.zeros(N,complex)
    for i,f in enumerate(freqs):
        if abs(f)<2:
            r[i]=np.exp(2j*np.arcsin(f/2))
        else:
            z=2-f*f;r[i]=2/(z-np.sqrt(z*z-4))
        I=slice(i*d,(i+1)*d);M[I,I]-=np.diag(mass*f*f);M[i*d,i*d]-=r[i];M[i*d+L,i*d+L]-=r[i]
    rhs[H*d]=1/r[H]-r[H]
    theta=2*np.pi*np.arange(2048)/2048
    for s,j,h in [(1,0,L+1),(-1,L,L+2)]:
        if kind=='exp': vals=np.exp(s*a*np.cos(theta))
        elif kind=='quad': vals=(1+s*a*np.cos(theta))**2
        elif kind=='mixed': vals=np.exp(s*a*np.cos(theta)+b*np.cos(2*theta+phase))
        c=kap*np.fft.ifft(vals);v=np.zeros(d);v[j]=1;v[h]=-1
        M+=np.kron(c[(ns[:,None]-ns[None,:])%len(c)],np.outer(v,v))
    u=solve(M,rhs).reshape(N,d);left=u[:,0].copy();left[H]-=1;right=u[:,L]
    signed=r.imag*(abs(left)**2+abs(right)**2)/r[H].imag
    Aplus=signed[freqs>0].sum();Aminus=-signed[freqs<0].sum();Eout=np.dot(signed,freqs)/w
    residual=np.linalg.norm(M@u.ravel()-rhs)/np.linalg.norm(rhs)
    assert abs(Aplus-Aminus-1)<1e-9 and residual<1e-9
    return np.array([Aplus,Aminus,Eout,residual]), signed

if __name__=='__main__':
    rng=np.random.default_rng(871205);cases=[]
    for a in [0,.025,.05,.1,.2,.4]:cases.append(('base',5,3,.7,1.57,.765147,a,'exp',0.))
    for a in [.025,.05,.1,.2,.4]:cases.append(('fast',5,3,.7,1.57,1.83,a,'exp',0.))
    for kind,b in [('quad',0),('mixed',.09)]:cases.append((kind,5,3,.7,1.57,.765147,.2,kind,b))
    for j in range(12):
        L=int(rng.integers(4,9));m=int(rng.integers(1,L));mu,w,Om,a=rng.uniform([.5,.5,.55,.04],[1.3,1.9,1.9,.35]);cases.append(('random',L,m,mu,w,Om,a,'mixed',.07))
    errs=[];conv=[];results={}
    for label,L,m,mu,w,Om,a,kind,b in cases:
        p=(L,m,mu,w,Om,a);x,_=scatter(*p,8,kind,b);y,s= scatter(*p,12,kind,b)
        conv.append(max(abs(x[:3]-y[:3])));errs.append(max(abs(y[0]-y[1]-1),y[3]));results[(label,a)]=y
        print(label, 'a',a,'positive, negative, energy, residual',y,'refinement',conv[-1]);assert conv[-1]<1e-6
    assert results[('base',0)][1]<1e-22
    for label,n in [('base',3),('fast',1)]:
        a=results[(label,.025)][1];b=results[(label,.05)][1];slope=np.log2(b/a);print(label,'small amplitude negative action exponent',slope);assert abs(slope-2*n)<.12
    print('cases',len(cases),'solves',2*len(cases),'max ledger/residual',max(errs),'max truncation change',max(conv))
~~~

## Manager handoff / resume
Physical prediction: changing modulation frequency so the first accessible negative-frequency sideband moves from third to first order changes small-amplitude negative action from sixth to second order, for generic nonvanishing coefficients and away from unmodulated poles. Compare phase-resolved sidebands using an independently calibrated modulated attachment, not only total displacement spectrum. Selected material parameters and modulation profiles are investigator choices, not fitted RH targets. No laboratory evidence, independent audit, interval bounds or infinite-sideband convergence proof. The driven system supplies no self-generated prime/log spectrum; do not identify Floquet sideband integers with primes. Next: in PG85 autonomous ringdown record actual q(t), propagate two independent real wave quadratures under that same stiffness history, measure their exact bilinear Wronskian including exterior and compare positive-frequency action lost into conjugate mixing; do not use a fitted drive. Then test if action conservation is a controlled weak-amplitude asymptotic rather than accident. Keep previous schedules and research unchanged.
