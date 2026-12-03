# PSI31 — 2026-12-03 — reciprocal multimode parity threshold and loss of localized spectral weight

Continuity: root AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 9ad1e10a (M37), SPIRAL_INTERACTIONS 63cdcb79, PSI29 da6c6f25, both PSI30 notes 9e90055a (quantized reciprocal dark channel) and 34c540e7 (classical balanced sidebands) fetched. M37 retains many-channel escape/return lane; this specifically follows the quantized PSI30 handoff on multiple mechanical escape thresholds, not a repeated static delay graph or classical sideband rate. The directory listing also shows separate spiral computation and URT spiral notes; not all auxiliary peer notes or full historical conversations were recovered. No claim of priority. Surface Green function square-root edge is conventional; see https://cpoli.github.io/tbkit/api/gallery/tight_binding/plot_surface_greens_function.html (checked search excerpt). No claim that known band-edge scaling constitutes new physics.

## Model, exact scoped threshold, signed versus orthogonal channels

Use the autonomous one-optical-excitation Hamiltonian of PSI30, but two independent mechanical number coordinates n,m, with positive gaps O,H and real couplings g,h to S=|b><d|+h.c. Lead hopping J=1 fixes energy, hbar/J fixes time; v=.7 is the independently specified bright-end coupling in units J. Mechanical energy D_nm=O n^p+H m^p with p=1 native harmonic model; p=1.5,2 are effective anharmonic spectral controls (not measured mechanical materials). Coupling is (g(a+a†)+h(c+c†))S. Lead and bright mode have even optical reflection, d odd. Combined parity R(-1)^(n+m) conserved, as are total energy and optical number. Static mirror symmetry and equal bare cavity energies are apparatus premises. No external pump, prescribed clock, arithmetic or golden input. The initial mechanical vacuum is not a dynamically selected phase.

In odd combined parity, one cavity orbital per (n,m): d for n+m even and b for odd. Only odd sites have an associated optical lead. Assume H>O>0, p>=1; the first odd continuum starts at E_t=O-2, associated with (1,0); full operator has propagating even sector [-2,2]. The latter continua are not coupled by the symmetric Hamiltonian. A bound state in the odd sector at -2<E<E_t with E<2 is therefore a symmetry-protected embedded eigenvalue in the full operator. The essential spectrum claim extends PSI30: cavity oscillator has compact resolvent, linear displacement perturbations infinitesimally number-bounded, coupling to endpoint lead resolvent compact (finite rank per phonon pair and norms tending to zero as D_nm grows); Weyl's theorem. Numerical work below uses finite triangular cutoff n+m<=N, infinite optical lead eliminated EXACTLY.

Let A be cavity Hamiltonian in this basis (diagonal D_nm, nearest neighbors g sqrt(n+1) and h sqrt(m+1)). Let s(x)=(x+sqrt(x²-4))/2 for x<-2, equivalently -2/(|x|+sqrt(x²-4)); s(-2)=-1. For E<=E_t define F(E,O)=A-EI+v² diag_{odd} s(E-D_nm). For E<E_t each channel decays geometrically, so zero eigenvectors of F correspond exactly to odd-sector bound states by lead reconstruction psi_{nm,j}=v u_nm s(E-D_nm)^j, j>=1. F(E,O) is strictly decreasing in E in the form sense, with F(E2)-F(E1)<=-(E2-E1)I for E2>E1 below threshold (s'(x)<0). It is positive for sufficiently negative E (uniform lower bound from oscillator square completion). Hence there is an eigenvalue below threshold iff lambda_min F(E_t,O)<0; equality alone does not give a normalizable state. In finite cutoff this follows immediately from monotonicity, continuity and crossing. The same lowest-eigenvalue argument applies in infinite cutoff with compact cavity resolvent and bounded continuous diagonal self energy. This is not a criterion for possible embedded eigenstates *within the odd continuum* above threshold, which are not excluded here.

In finite cutoff with g,h>0, a sign gauge (-1)^(n+m) makes all off-diagonal matrix elements nonpositive and the graph is connected. Ground eigenvector has strictly nonzero components by Perron-Frobenius (shift -F by a large diagonal multiple). In particular the unique first open channel (1,0) has nonzero amplitude at a ground-state threshold. There is no destructive cancellation between emissions in orthogonal final phonon states; squared norm adds channel contributions. Exact independent-channel identity: in a reconstructed bound state, the lead cloud norm is sum over odd (n,m) of v² |u_nm|² s²/(1-s²); contributions from different phonon states have zero overlap. This differs physically from PSI29's coherent same-final-channel gcd cancellation. At threshold, the (1,0) recurrence has a nondecaying alternating solution; a nonzero boundary forcing there forbids square summability. Distinct open final states cannot hide this divergence by signed cancellation.

A closed higher-frequency mechanical mode still alters the lowest threshold. At fixed O, restrict to m=0 in F(E_t,O), obtaining the original single-mode Rayleigh problem. Adding h>0 strictly lowers its lowest Rayleigh value relative to that subspace: trial the m=0 minimizing vector u plus epsilon times its nonzero image under coupling to m=1, with opposite sign to the image. The linear variation of the numerator is strictly negative and normalization changes only at second order. This needs at least one nonzero m=0 component below the cutoff boundary (true in single-mode connected ground state for N>=1). The full enlarged ground minimum is therefore strictly below the single-mode restricted one; at the old critical O it yields a bound state below E_t. No open high-frequency channel is needed for the threshold shift. For h>0 and connected finite graph the gauge also gives strict decrease of the minimum with increasing h at fixed O (Hellmann-Feynman). This establishes a concrete physical effect of virtual mechanical interactions independent of prime arithmetic. It does not imply the size or monotonicity of a critical root as O varies without verifying transversality.

## Edge asymptotic and independent detector

Write y=sqrt(E_t-E)>=0, E=E_t-y². At fixed O, s(E-O)=-1+y-y²/2+O(y³), other channel terms analytic in y² in a neighborhood with a strict gap to the next channel. Suppose the lowest eigenvalue of F(E_t(O),O) is simple and crosses zero at O_c with derivative -A0<0. Let u_c be its cavity-normalized eigenvector, B=v² |u_c(1,0)|²>0. In finite cutoff analytic perturbation of the simple eigenvalue gives
lambda_min F(E_t-y²,O) = -A0 (O-O_c)+B y+O((O-O_c)²+y²+|O-O_c|y).
Implicit function theorem, for O just above O_c: y=(A0/B)(O-O_c)+O((O-O_c)²). Therefore binding gap E_t-E is quadratic in the distance to the interacting threshold, not linear in bare mechanical detuning. This proof is finite cutoff; infinite-cutoff generalization requires a simple isolated cavity eigenvalue with suitably differentiable parameter dependence and a verified crossing, not established here.

Using the reconstructed cloud norm, the first-channel term is B/(2y)+O(1) along the branch; other terms bounded. Thus the probability weight on the bare dark-vacuum state Z=|u_00|²/(1+cloud norm) is asymptotic to 2 |u_c(0,0)|² y/B and tends to zero linearly in O-O_c. Physical normalized localization length in lattice sites is 1/(-log |s(E-O)|) ~ 1/y; binding energy in units J is inverse-square in that length. At a continuum crossing a protected state can be essentially invisible to a local detector long before its symmetry is lost. The physically measurable half exponent here is localization inverse length as a function of binding energy, arising from the ordinary quadratic band edge; it is not an RH exponent. The model yields no log spectrum or prime statistics.

Prediction: vary the soft mechanical frequency in a fixed reciprocal two-mode cavity near the edge of an independently calibrated photonic band, measure localization via lead spatial decay and local dark-vacuum spectroscopy (not full scattering mean lifetime), compare the high oscillator decoupled and coupled, then independently change its gap. Expect the critical frequency to shift even with the hard phonon channel closed, and the local residue to approach zero linearly in detuning while the binding gap is quadratic. Calibrate losses and parity-breaking imperfections separately. Finite size, nonorthogonal bath final states, thermal phonons, additional optical channels and changes of dispersion can invalidate this specific ideal threshold law. No laboratory evidence.

## Executed numerical certificate

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. Nine parameter sets, two triangular oscillator cutoffs N=7,10 each (36 and 66 cavity orbitals), exact infinite lead elimination. Three near-threshold points per set and cutoff, total 54 roots, plus 18 critical-frequency roots and on-the-other-side sign checks. Controls: hard mode decoupled; coupled harmonic; changed hard gap; p=1.5,2; four independently seeded random harmonic settings. A0 calculated by centered derivative of threshold eigenvalue, not fitted from binding points. B from eigenvector. Test detuning selected by scaled fractions .01,.001,.0001 times B²/A0 to access narrow edge asymptotic without conflating a preasymptotic linear regime. These are investigator-chosen tests, not fits to target arithmetic. No failed final assertions. Max difference in O_c across cutoffs 1.1857181903e-13 (convergence comparison, not certified infinite-cutoff error), max root residual 4.7447039286e-15 in N=10 results. Max deviation of y/predicted y from one .00964493; max deviation of Z/predicted Z .01910564. At smallest scaled detuning y ratios differ by about 1e-4 and Z ratios by about 2e-4; not precision estimates of the asymptotic coefficients beyond finite-difference and cutoff errors.

Representative O_c:
* H=3.4, g=.4, h=0, p=1: 1.8877851742666942.
* H=3.4, g=.4, h=.3, p=1: 1.8581508931977118 (threshold lowered by .0296342811 without opening hard sideband).
* H=4.3, same g,h,p: 1.8646999362884278.
* H=3.4, same g,h, p=1.5: 1.8602483800380216; p=2: 1.8616617233239903.
* Four random controls: 1.9215842604154296,1.845427208173625,1.8883488605159573,1.9258987190534995.
All near-threshold bound states lie within even continuum by actual E range. For representative coupled harmonic case A0=.9216973511742044, B=.03660027960745597. At scaled fractions .01,.001,.0001 respectively binding gap 1.3142241151139842e-7,1.3369898100010285e-9,1.3393208063771622e-11 and bare-dark weight .017790338550517888,.0018252968413454162,.00018300708696655264. The high-frequency channel is closed in each case; the calculation is nonperturbative in g,h at fixed cutoff. No dynamics of preparation or finite-time injection simulated; norm and energy conservation are exact Hamiltonian facts rather than measured time-integration residuals.

Reproduction (executed; unused temporary array omitted without changing calculations):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq

def model(O,hard,g,h,p=1.,N=7,v=.7):
    states=[(i,j) for i in range(N+1) for j in range(N+1-i)]
    ids={a:k for k,a in enumerate(states)}
    n=np.array(states); odd=n.sum(1)%2==1
    diag=O*n[:,0]**p+hard*n[:,1]**p
    A=np.diag(diag.astype(float))
    for k,(i,j) in enumerate(states):
        for a,c in [((i+1,j),g*np.sqrt(i+1)),((i,j+1),h*np.sqrt(j+1))]:
            if a in ids:A[k,ids[a]]=A[ids[a],k]=c
    th=O-2; idx=ids[(1,0)]
    def mat(y):
        E=th-y*y; d=diag[odd]-O+y*y
        s=-2/(2+d+np.sqrt(d*(4+d)))
        F=A-E*np.eye(len(A));F[odd,odd]+=v*v*s
        return F,s
    def low(y,vec=False):
        F,s=mat(y)
        if not vec:return eigh(F,subset_by_index=[0,0],eigvals_only=True)[0]
        a,u=eigh(F,subset_by_index=[0,0]);return a[0],u[:,0],s
    return low,idx,odd,th,mat

def critical(hard,g,h,p=1,N=7):
    def f(O):return model(O,hard,g,h,p,N)[0](0)
    Oc=brentq(f,1.2,2.1,xtol=2e-14)
    low,idx,odd,th,mat=model(Oc,hard,g,h,p,N);a,u,s=low(0,True)
    dd=1e-5;A=-(f(Oc+dd)-f(Oc-dd))/(2*dd); B=.7**2*u[idx]**2
    assert A>0 and B>0 and abs(a)<1e-11
    rows=[]
    for frac in [1e-2,1e-3,1e-4]:
        dO=frac*B*B/A;O=Oc+dO
        l,ix,od,th,m=model(O,hard,g,h,p,N)
        assert l(0)<0
        y=brentq(l,0,.1,xtol=1e-15)
        val,vec,s=l(y,True)
        tail=.7**2*np.sum(vec[od]**2*s*s/(1-s*s))
        Z=vec[0]**2/(1+tail)
        pred_y=A*dO/B; pred_Z=2*y*u[0]**2/B
        rows.append((frac,y*y,y/pred_y,Z/pred_Z,abs(val),Z))
        assert abs(val)<1e-11 and abs(y/pred_y-1)<.03 and abs(Z/pred_Z-1)<.04
    assert f(Oc-1e-4)>0
    return Oc,A,B,np.array(rows)

if __name__=='__main__':
    rng=np.random.default_rng(9131)
    sets=[(3.4,.4,0.,1.),(3.4,.4,.3,1.),(4.3,.4,.3,1.),(3.4,.4,.3,1.5),(3.4,.4,.3,2.)]+[(rng.uniform(3,4.5),rng.uniform(.3,.5),rng.uniform(.15,.4),1.) for _ in range(4)]
    out=[];diff=[]
    for s in sets:
        a=critical(*s,N=7);b=critical(*s,N=10);out.extend(b[3]);diff.append(abs(a[0]-b[0])); print('SET',s,'critical',b[:3],'cutoff error',diff[-1], 'rows',b[3].tolist(),flush=True)
    print('SUMMARY',len(sets),len(out),max(diff),np.max(np.abs(np.array(out)[:,2:4]-1),axis=0),np.max(np.array(out)[:,4]),flush=True)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped threshold criterion, variational shift, and finite-cutoff edge law under specified simple crossing; local numerical certificate only. Independent audit requested. P1/G1 OPEN. No new fundamental physical discovery; established edge scaling with material-dependent threshold, not a decisive falsification of the broad RH hypothesis. No routine notification. Manager handoff: distinguish parity protection from energetic closure, and same-final-channel coherent cancellation from orthogonal final phonon channels; closed-channel backreaction shifts the threshold and detector residue vanishes at ordinary band edge even with symmetry intact. This is a physical measurement protocol, not a prime generator. Retire further BIC parameter sweeps absent a distinct arithmetic discriminator. RESUME HERE: if board permits, examine many-channel reciprocal return with continuum branch density and local measured flux rather than fixed dark states or static commensurate clocks; avoid peers' current tasks. Old records, manager board, protected workflows and schedules unchanged.
