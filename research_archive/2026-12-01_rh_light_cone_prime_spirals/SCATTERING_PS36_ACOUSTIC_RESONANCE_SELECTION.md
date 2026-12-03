# PS36 — acoustic versus massive reciprocal mode selection on the slow energy-transfer time
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite Hamiltonian and fixed-cutoff weak-coupling averaging result; P1 OPEN. No routine notification. Manager audit requested.

Continuity: read root AGENTS (8db0201d), CONTINUITY_PROTOCOL (61459cfd), BOARD (ca3a1292, through M42), SCATTERING.md (9a87e999), PS35 (63c4cea3), directory and PS8–25 opening sections. The current board's rotor separatrix obligation was already executed in PS8; PS22 and PS24 extend it and retire generic torque as arithmetic selector. Preserve them. PS35 nonlinear backreaction was a strong-coupling instability experiment; this note instead addresses a different regime: weak coupling, independently measured elastic mass and dispersion, resonant intermode energy transfer rather than prepared uniform-state instability. Manager M3–4 tested four/six-wave arithmetic in stipulated log dispersion and local traps, not the PS35 density–elastic mechanism. Board also mentions other triad experiments; no exhaustive auxiliary peer scan, full historical transcripts or unrelated Cathedral ledgers recovered. Separate user-directed project; no prior files, gates, workflows or schedules changed. Known general background on nonresonant cascading: Hagmann et al. Phys Rev A 77 023809 (2008), https://doi.org/10.1103/PhysRevA.77.023809 (search abstract only). No priority claim for averaging or wave resonance.

## Exact physical model and prediction

Use PS35's reflection-even Galerkin circular envelope coupled to real cosine elastic coordinates. All units as PS35: time inverse envelope frequency, q,p scaled to unit mechanical inertia, H energy unit. No zeta, prime or golden inputs. Wave modes n=-N..N, mechanical m=1..M (no zero elastic mode), E=diag(e_n), C_m projected multiplication by sqrt(2) cos(m theta), entries 1/sqrt(2) at |i-j|=m. Independent elastic spectrum Omega_m=sqrt(m²+mu²), with mu=0 acoustic or mu=1 massive; same speed parameter in both. For complex canonical b_m=(Omega_m q_m+i p_m)/sqrt(2 Omega_m),
H=sum e_n |a_n|²+sum Omega_m |b_m|²+g sum [(b_m+b_m*)/sqrt(2 Omega_m)] a* C_m a.
i a_dot=E a+g sum q_m C_m a; i b_dot=Omega b+g a*C_m a/sqrt(2 Omega_m).
H and sum|a|² exactly conserved; at unit norm H bounded below by -g² sum 1/Omega_m² by completing mechanical squares. On bounded energy sublevels, a,b bounded uniformly for bounded g. This is not a finite-speed hyperbolic PDE; it is a conservative envelope plus elastic finite-mode system.

Remove free rotations A_i=exp(i e_i t)a_i, B_m=exp(i Omega_m t)b_m, slow time tau=g t (g>0). The exact interaction-picture RHS is a finite sum of quadratic terms times exp(i Delta tau/g), with Delta=e_i-e_j +/- Omega_m. Its averaged equation retains only Delta=0. For fixed N,M, fixed frequencies and finite tau interval, error O(g) in the full interaction-frame vector: all trajectories stay on a bounded set by exact energy/norm, and averaged trajectories likewise (the averaged Hamiltonian commutes with free H0 and norm). Integrate each discarded term f(A,B) exp(i Delta tau/g) by parts; its integral is bounded by (g/|Delta|)(2 sup|f|+tau_max sup|df/dtau|), derivatives bounded independently of g on the bounded set. Subtract averaged integral equations and use Gronwall on their smooth bounded-domain Lipschitz constants. Constants depend on cutoffs, minimum nonzero detuning and interval; no uniform continuum or t>>1/g assertion. This is standard first-order averaging, not a proof of higher-order stability.

For native e_n=n², nonzero C_m requires i-j=+/-m, so e_i-e_j=(i-j)(i+j). Acoustic Omega_m=m gives resonance exactly |i+j|=1. Equivalently odd m only, and the two modes lie on opposite sides of zero (or one is zero). This is a parity rule from independently generated quadratic wave dispersion and acoustic sound speed, not an arithmetic prime selection. For massive mu=1, m²<m²+1<(m+1)², so Omega_m is not integer; no exact resonant pair at any integer cutoff. Massive detuning at i+j=+/-1 is sqrt(m²+1)-m=1/(sqrt(m²+1)+m), which tends to zero as m grows; the fixed-cutoff weak-coupling theorem cannot be made uniform by declaring a spectral gap. A continuously variable speed or mass changes resonance conditions without changing wave norm or total energy conservation. Controls: cubic-power and seeded randomized monotone even spectra, with acoustic elastic field unchanged.

Exact falsifiable prediction for the declared finite model: prepare equal real wave amplitudes 1/2 at n=+/-1,+/-2, all mechanical modes initially at rest. In acoustic native case the only populated resonant edge initially connects -2 to +1 and -1 to +2, exciting m=3; the resonant m=1 edges involving n=0 stay inactive because A_0=B_1=0 is invariant for this preparation. At N=M=4, cubic control has resonant m=1 edges only and they stay inactive too. Massive and random controls have no retained resonant terms in this cutoff. Thus acoustic m=3 mechanical action remains nonzero at tau=2 as g goes to zero, while other controls' mechanical amplitudes go to zero; compare measured amplitude against independently calibrated dispersions and coupling, not a fit to zeta. Mechanical energy is Omega_m |b_m|² in these units, measured separately from the interaction energy. The fixed initial standing wave is deliberately prepared and not an autonomous seed-selection demonstration. Generic phase matching is the mechanism, not a fundamental arithmetic law.

## Local execution receipts

Executed in Python NumPy/SciPy DOP853: 12 full solves and 12 averaged solves at g=.04,.02,.01 for four models, plus four full and four averaged solves with tightened tolerance at .01; 32 integrations total (averaged solves repeat same model for independent paired comparison). N=M=4, 201 samples over tau=0..2. No failed assertions. Maximum sampled absolute energy drift 2.8553063e-8, norm drift 3.5691361e-9. Refined drift max 1.5867486e-10. Max interaction-frame vector discrepancy against averaged prediction:
 acoustic .01414692379, .00712331126, .00350174943
 massive .07187232133, .03696691057, .01829312756
 cubic .00838600270, .00422712777, .00207804340
 random .14314852066, .07771623736, .03825951324.
At g=.01 max sampled |b_m| by m=1..4:
 acoustic [.00276650,.00189584,.28785440,.00061947] (averaged [0,0,.28787511,0])
 massive [.00263329,.00149575,.01773172,.00059717] (averaged all zero)
 cubic [.00083314,.00176775,.00070651,.00062499] (averaged all zero)
 random [.03437465,.00176941,.00205932,.00062496] (averaged all zero).
The random near-resonance shows greater finite-g leakage than the massive model at g=.01; no claim of universal uniform suppression. Refined error changes below 2e-7 asserted, as were amplitude changes. Directed e_i-e_j=Omega_m entries in C: acoustic 4, massive 0, cubic 2, random 0. No continuum cutoff refinement, material calibration, empirical or CI validation. Seeded controls synthetic, not named Cathedral operators.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=M=4; n=np.arange(-N,N+1); m=np.arange(1,M+1); J=len(n)
C=np.array([(abs(n[:,None]-n[None,:])==k)/np.sqrt(2) for k in m])
rng=np.random.default_rng(361203); levels=np.r_[0,np.cumsum(rng.uniform(.5,1.5,N))**2]
a0=np.zeros(J,complex);a0[np.isin(abs(n),[1,2])]=.5
z0=np.r_[a0,np.zeros(M,complex)]; taus=np.linspace(0,2,201)
def run(e,O,g,tol):
    d=e[:,None]-e[None,:]; w=C/np.sqrt(2*O[:,None,None]); minus=w*(abs(d[None,:,:]-O[:,None,None])<1e-12); plus=w*(abs(d[None,:,:]+O[:,None,None])<1e-12)
    def averaged(t,z):
        a,b=z[:J],z[J:];return -1j*np.r_[np.einsum('m,mij,j->i',b,minus,a)+np.einsum('m,mij,j->i',b.conj(),plus,a),np.einsum('i,mij,j->m',a.conj(),plus,a)]
    def full(t,z):
        a,b=z[:J],z[J:]; q=(b+b.conj())/np.sqrt(2*O); return -1j*np.r_[e*a+g*np.einsum('m,mij,j->i',q,C,a),O*b+g*np.einsum('i,mij,j->m',a.conj(),w,a)]
    avg=solve_ivp(averaged,(0,2),z0,t_eval=taus,rtol=2e-11,atol=2e-13,method='DOP853');s=solve_ivp(full,(0,2/g),z0,t_eval=taus/g,rtol=tol,atol=tol*.01,method='DOP853'); assert avg.success and s.success
    a,b=s.y[:J],s.y[J:]; q=(b+b.conj())/np.sqrt(2*O[:,None]); H=e@abs(a)**2+O@abs(b)**2+g*np.real(np.einsum('mt,it,mij,jt->t',q,a.conj(),C,a)); norm=np.sum(abs(a)**2,axis=0); inter=s.y*np.exp(1j*np.r_[e,O][:,None]*s.t); err=np.max(np.linalg.norm(inter-avg.y,axis=0)); B=np.max(abs(b),axis=1); drift=max(abs(H-H[0])); nd=max(abs(norm-1)); assert drift<2e-7 and nd<2e-7,(drift,nd)
    return np.count_nonzero(minus),err,B,drift,nd,np.max(abs(avg.y[J:]),axis=1)
for name,e,O in [('acoustic',n*n,m),('massive',n*n,np.sqrt(1+m*m)),('cubic',abs(n)**3,m),('random',levels[abs(n)],m)]:
    rr=[]
    for g in [.04,.02,.01]:
        v=run(e,O,g,1e-10);rr.append(v);print(name,g,*v,flush=True)
    assert rr[-1][1]<rr[0][1]
    v=run(e,O,.01,1e-12);print('refined',name,*v,flush=True);assert abs(v[1]-rr[-1][1])<2e-7 and max(abs(v[2]-rr[-1][2]))<2e-7
~~~

RESUME HERE: manager audit parity, interaction-picture signs, fixed-cutoff averaging and numerical counts. P1 OPEN. The chosen geometry supports a clean odd-mode filter but not prime selection; this is not an arithmetic-specific discovery. Do not repeat phase matching sweeps. A distinct next question is whether high-mode near resonances invalidate this filtering in the joint large-cutoff/weak-coupling limit under physically calibrated finite total energy; derive energy-weighted bounds before attempting any further dynamics, or retire if covered by other lanes. No user notification warranted.
