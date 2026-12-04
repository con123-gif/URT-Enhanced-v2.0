# AS60 — reciprocal quantum deformation cannot pin a clean reaction threshold over momentum (2026-12-04)

Preflight: root AGENTS, CONTINUITY, BOARD latest M55 and ARITHMETIC_SPECTRUM excerpts, AS59 full commit 2d37599fdfd26ad8ed9380f2459d3fce1a4b5c37, AS50–58 conversation reports. The board retains collision/association lane; M55 retires phase-slip mechanism separately. AS59 established tuned two-lead reaction plateau versus linear suppression. This run tests reciprocal deformation as a possible autonomous pinning mechanism, not another static barrier scan. No full historical or literature search; no Cathedral gates, workflows, or old records altered.

Hypothesis: reciprocal quantum deformation of conversion contact could hold the threshold resonance at multiple incoming momenta without an externally tuned coupling. Test a Hermitian effective two-lead system with identical relative dispersion t(K)=cos(K/2), center 0, energy unit E0 and dimensionless total quasimomentum K (physical momentum hbar K/a). This is consistent with two constituents of equal hopping E0/2 in either channel, deliberately matching thresholds for all K. A single local harmonic deformation mode Hosc=omega a†a exists throughout both channel Hilbert spaces; conversion only at the contact is W=g I+lambda(a+a†). Reciprocal force is -lambda times conversion coherence in dimensionless q=a+a† units; both directions use the same matrix elements. Deformation is quantum dynamical, not imposed as a static g adjustment. At threshold incident oscillator is in ground state and n>=1 channels are closed, contributing virtual dressing but no asymptotic oscillator energy transport. Outgoing lead labels effective reaction channels; not a derived microscopic association/phonon Hamiltonian. Parameters selected for diagnostic, not fit to arithmetic. Total energy, channel probability and total quasimomentum (in this effective K-fiber model) conserved.

Exact scoped obstruction: at E=-2t, the clean inverse contact Green matrix M has diagonal s_n=-a_n(t) in either channel, off-diagonal -W, with a_n(t)=t+n omega/2+sqrt(n omega(4t+n omega))/2 from the decaying half-line self-energy. In symmetric/antisymmetric channel basis -M splits into diag(a_n) +/- W. For fixed g,lambda,omega>0 and any t>0, derivative a'_n>=1 (for n=0 exactly 1). Thus for t2>t1 both Hermitian blocks increase by at least (t2-t1)I. Min-max proves each ordered eigenvalue increases strictly; each can cross zero at most once. Finite-cutoff threshold resonances require singular M (nonsingularity leaves finite contact resolvent and T=O(eps)); singularity alone is not sufficient if dark to open channels. Hence a finite oscillator cannot pin a threshold resonance over a continuous momentum interval with these fixed clean microscopic-effective coefficients. Infinite cutoff extension: a_n grows linearly in n, W offdiagonals as sqrt(n), hence W relatively bounded with arbitrarily small relative bound, blocks self-adjoint with compact resolvent and bounded below on common number-operator domain; min-max monotonicity survives and only finitely many eigenvalues can cross on compact t intervals bounded away from zero. This excludes continuous pinning in this clean family, not all adaptive geometries, K-dependent vertices, driven systems or nonlinear scattering. Physical prediction: at fixed contact parameters even with dynamical reciprocal quantum dressing, momentum detuning away from an isolated resonance destroys the asymptotic threshold plateau. Finite bandwidth can obscure the collapse.

Scattering: use exact retarded lead self-energy per n, with finite profile recursion as in AS59. M inverse column for incident channel oscillator ground yields R=|1-2i Gamma_A G_AA|² and T=4 Gamma_A Gamma_B |G_BA|². Gamma_A/B are imaginary parts of inverse diagonal at n=0. Since eps<omega, there are no additional propagating sidebands. Schur complement eliminates all closed oscillator contacts to determine dressed resonance det D=0, subject to invertibility of closed block. No decay or irreversibility imposed.

Executed in container Python/NumPy/SciPy, final 37 sweeps x21 energies eps=1e-9..1e-5 (777 scattering calculations), six random independent near-contact profiles, four power profiles, lambda=0 null, occupation cutoffs 4,8,12,16,24, 101 t-grid parity comparisons. omega=1.3, lambda=.24, fixed g=.55. Diagnostic tuning once at K=0 gives gc=.9705765046155301 instead of bare g=1; roots at cutoff 4,8,12,16,24 are .9705765049017365 then .9705765046155301 four times. No subsequent momentum or profile retuning.

At eps=1e-9, K=0 fixed-g T=2.87746e-9 vs undeformed 2.48712e-9, slope ~1. Once-tuned clean T=.9999999999999655 at K=0, 3.83058e-5 at K=.2, 9.89270e-7 at K=.5, 1.53271e-7 at K=.8, 4.37357e-8 at K=1.1, 1.70165e-8 at K=1.4. At K=.2 the wider energy eps=1e-5 already gives T=.2769673, emphasizing bandwidth. With same gc and K=0, power controls T range 1.90970e-9..7.21217e-8, random controls 7.23728e-10..1.04711e-8. Fixed-g and profile slopes within 0.00005 of 1. Max flux conservation error 2.220446049250313e-15; parity full-vs-block eigenspectrum discrepancy 3.197442310920451e-14; minimum observed eigenvalue slope wrt t=1.0074377738617777 (analytic bound 1). All final assertions executed. No arithmetic input or independent logarithmic/zeta output. No claim of literature novelty.

Reproduce (save code as as60.py and run OPENBLAS_NUM_THREADS=1 python as60.py):
~~~python
import numpy as np
from scipy.linalg import solve
from scipy.optimize import brentq
from scipy.stats import linregress
from functools import lru_cache
# energy unit E0, oscillator coordinate in zero-point units, hbar=1
# Equal asymptotic band edges by identical constituent hoppings; local contact oscillator
# exists in both leads, but coupling to it is only at contact. Excited sidebands are closed.

def sigma(z,t):
    if abs(z)<2*t:return complex(z/2,-np.sqrt((2*t-z)*(2*t+z))/2)
    return complex(2*t*t/(z+np.sign(z)*np.sqrt(max(0,z*z-4*t*t))))

def matrix(eps,K,g,lam,omega,N,v):
    t=np.cos(K/2); E=-2*t+eps;n=np.arange(N+1);d=E-omega*n
    # static barriers in near-contact leads; oscillator spectator away from contact
    sig=np.array([sigma(z,t) for z in d]);s=[]
    for side in v:
        a=sig.copy()
        for w in side[:0:-1]:a=t*t/(d-w-a)
        s.append(d-side[0]-a)
    # inverse Green matrix in contact space (side, oscillator occupation)
    Q=np.diag(np.sqrt(n[1:]),1); Q+=Q.T
    W=g*np.eye(N+1)+lam*Q
    M=np.block([[np.diag(s[0]),-W],[-W,np.diag(s[1])]])
    return M,s,t

def run(eps,K,g,lam,omega,N,v):
    M,s,t=matrix(eps,K,g,lam,omega,N,v); b=np.zeros(len(M)); b[0]=1
    x=solve(M,b,assume_a='gen');A=s[0][0].imag;B=s[1][0].imag
    T=4*A*B*abs(x[N+1])**2; R=abs(1-2j*A*x[0])**2
    err=abs(T+R-1);assert err<2e-8
    return T,err

def D(K,g,lam,omega,N,v):
    M,_,_=matrix(0,K,g,lam,omega,N,v);ids=[0,N+1];rest=np.delete(np.arange(len(M)),ids)
    F=M[np.ix_(ids,ids)]-M[np.ix_(ids,rest)]@solve(M[np.ix_(rest,rest)],M[np.ix_(rest,ids)])
    return np.linalg.det(F).real

def main():
    rng=np.random.default_rng(601204);zero=((0.,),(0.,));omega=1.3;lam=.24;g=.55;N=12
    # Tune once at K=0 as diagnostic, not an autonomous control.
    gc=brentq(lambda z:D(0,z,lam,omega,N,zero),.5,1.2,xtol=1e-14)
    print('diagnostic g',gc,'bare g',1,'det fixed',D(0,g,lam,omega,N,zero))
    energies=np.geomspace(1e-9,1e-5,21);rows=[]
    def sweep(label,K,g,lam,v,N=N):
        out=np.array([run(e,K,g,lam,omega,N,v) for e in energies]);s=linregress(np.log(energies),np.log(out[:,0])).slope
        r=(label,K,g,lam,N,D(K,g,lam,omega,N,v),s,out[0,0],out[-1,0],out[:,1].max());rows.append(r);print(*r);return r
    for K in [0,.2,.5,.8,1.1,1.4]:
        sweep('fixed',K,g,lam,zero);sweep('calibrated once',K,gc,lam,zero)
        sweep('no deformation',K,g,0,zero)
    for power in [.5,1,2,4]:
        v=(tuple(.12/(1+np.arange(5))**power),tuple(.08/(1+np.arange(5))**power))
        sweep('power'+str(power),0,gc,lam,v)
    for j in range(6):
        v=tuple(tuple(rng.uniform(0,.12,5)) for k in range(2));sweep('random'+str(j),0,gc,lam,v)
    for n in [4,8,16,24]:sweep('cutoff',0,gc,lam,zero,n)
    for a in [0,.12,.20,.28,.36]:sweep('deformation scan',0,gc,a,zero)
    # Bound state from even/odd symmetry: eigenvalue crossing can be achieved at isolated g;
    # cutoff check for determinant, probability and threshold root
    roots=[brentq(lambda z:D(0,z,lam,omega,n,zero),.5,1.2,xtol=1e-14) for n in [4,8,12,16,24]]
    print('roots',roots,'max flux err',max(r[-1] for r in rows),'N sweeps',len(rows),'calculations',len(rows)*len(energies))
    assert abs(roots[-1]-roots[-2])<1e-12 and abs(roots[-1]-gc)<1e-10
    assert rows[1][7]>.999 and abs(rows[1][6])<.001
    assert all(abs(r[6]-1)<.08 for r in rows if r[0]=='fixed' or r[0].startswith('random') or r[0].startswith('power'))
    assert rows[4][7]<.01
    # Independent parity-block eigenspectrum and monotonicity check.
    ts=np.linspace(.7,1,101);eig=[];err=0.
    for t in ts:
        n=np.arange(N+1);a=t+n*omega/2+np.sqrt(n*omega*(4*t+n*omega))/2
        q=np.diag(np.sqrt(n[1:]),1);q+=q.T;w=gc*np.eye(N+1)+lam*q
        pair=np.array([np.linalg.eigvalsh(np.diag(a)+sign*w) for sign in [-1,1]])
        M,_,_=matrix(0,2*np.arccos(t),gc,lam,omega,N,zero)
        err=max(err,np.max(abs(np.sort(pair.ravel())-np.linalg.eigvalsh(-M.real))))
        eig.append(pair)
    ds=np.diff(eig,axis=0);minimum=np.min(ds/np.diff(ts)[:,None,None]);print('parity error',err,'min slope',minimum)
    assert err<1e-10 and minimum>=1-1e-9
if __name__=='__main__':main()
~~~

Physical experiment: two coupled channels with matched independently measured dispersion and one quantum contact deformation mode; independently calibrate bare conversion g, deformation matrix elements lambda and oscillator frequency. Prepare oscillator ground state, measure converted number flux at fixed total K and narrow incident relative energy bandwidth below omega, repeat across momentum without contact retuning. Test whether the threshold plateau persists; predicted isolated resonances versus generic linear vanishing. This is a stationary scattering prediction only, not actual laboratory measurement, transient relaxation, real receiver energy transport, or microscopic two-body association. Equal constituent hoppings and conversion vertex independent of K are investigator choices; the infinite-cutoff proof covers the clean effective family only, and finite-profile numerics are not a universal theorem. No independent CI execution. Auxiliary records not exhaustively recovered.

Manager handoff / RESUME HERE: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped monotonicity obstruction and executed flux controls. Recommend RETIRED / SUPERSEDED as standalone arithmetic selector for this simple contact family; no broader RH falsification or substantial new fundamental discovery. Seek a genuinely different mechanism in this lane: autonomous mechanically generated scale hierarchy (e.g. collision-induced transfer between internal periodic orbits with independently measurable return times) rather than more contact tuning. Check board for overlap before executing; preserve all prior results and schedules. P1/G1 OPEN. No notification.
