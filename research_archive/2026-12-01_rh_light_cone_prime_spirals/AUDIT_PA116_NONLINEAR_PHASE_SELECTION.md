# PA116 — 2026-12-06 — Exact perturbative phase-selection obstruction for a reciprocal nonlinear detector
Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite-dimensional identities; P1/G1 OPEN. Independent Audit handoff to manager. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 24a0fb08 (M116), MANUSCRIPT 886fad25, OBLIGATIONS 34abde31, AUDIT e667c91f, PA115 12269ac6, C120 0b91e783, SC115/116 and I114 inspected. Current CI summary c1b89151 PASS at 14:37:45 UTC, run 47659042177 predates this note; not CI verification of PA116. Recovered relevant Dec 6 conversations on M114–116, PA115 and C120; full older transcripts and all specialist auxiliaries not exhausted. PA115 already gave quartic phase selection for linear energy variance, C120 the early-time nonlinear first-order coefficient; this note distinguishes orders of the actual nonlinear mean response, not a claim of new physical law. M114 detailed audit still pending. No changes to previous research, gates, workflows, registry, other owners or schedules.

## Audit of M116
Accept exact normalization, finite-time Duhamel and energy susceptibility. K positive since field L>=I, detector Omega>0 and contact stiffness kappa>=0. With Q=b X, initial velocity b P, equation for X is X''=-K X-g e_d X_d^3, g=lambda*b^2. In physical units lambda=quartic stiffness times displacement unit squared / spring unit, and b dimensionless in velocity units displacement/time. The detector energy includes its own nonlinear storage, not the coupling storage; derivative is kappa(q_j-d)u. Total energy conserved by reciprocal equations. On a fixed compact time interval at fixed finite N, polynomial vector field and bounded trajectories for g>=0 imply smooth parameter dependence near zero (also a sufficiently small two-sided neighborhood by finite-time continuous dependence). The first coefficient X1 solves X1''=-K X1-e_d X0_d^3, zero data. M116's sine propagator and derivative formula are correct including the reciprocal K. Uniform finite-time remainder holds for the finite set of translations, not for t tending to infinity. No independent replay of all M116 broadband trajectories. C120 coefficient verified analytically: a=kappa p_j/6, d0~a t^3, d1~-a^3 t^11/110, u1~-a^3 t^10/10. Then F1~-a^4 t^12/20. Correct phase-contrast order only if coefficient differs.

## New exact restriction and physical experiment
Expand normalized detector energy F_g(t;P)=sum_{r>=0} g^r F_r, locally in g for fixed bounded time (finite-order Taylor suffices). Expand X similarly in coefficients X_r, NOT derivatives without factorial. X0 linear in P, and X_r''+K X_r=-e_d sum_{i+j+k=r-1} X_{i,d} X_{j,d} X_{k,d} for r>=1. All higher initial data zero. Induction via Duhamel: X_r is homogeneous polynomial of degree 2r+1 in real initial velocity P. F_r is homogeneous degree 2r+2, including the quartic-storage term from order r-1. Averaging over all cyclic translations retains precisely monomials whose signed Fourier indices sum to 0 mod N. Trivial conjugate pairings depend only on magnitudes; a phase-sensitive term requires a nontrivial additive relation of length 2r+2, counting repetitions. This is a necessary condition, not sufficient for arbitrary detector coefficients or times. No spatial translation invariance of the loaded K is required: translations act on the input, not the operator. Uniform finite ring and repeated reset experiments as M116.

In particular prepare real two-tone velocity p_j=(A cos(2pi j/N)+B cos(2pi k j/N+theta))/C, with C=sqrt(N(A^2+B^2)/2), A,B>0, odd k>=3 and no alias through the order of interest (sufficient N>(2r+2)k). A nontrivial phase-dependent monomial must have signed counts n1,nk with n1+k nk=0, nk nonzero, so length >=k+1. Therefore the averaged coefficients F_r for r<(k-1)/2 are exactly phase-independent for every finite t. Physical mean phase contrast is at most O(b^2 (lambda b^2)^((k-1)/2)) at fixed t, lambda and N; no uniform-in-time conclusion. The modes 1,3; 1,5; 1,7 are deliberate ordinary harmonic controls, not selected prime modes. This falsifies the inference that a hardening detector generically yields a nonzero quartic-in-amplitude phase contrast for every matched-spectrum pair. M116 says 'can', so no contradiction of its actual scoped result.

For k=5 the first permitted term is genuinely nonzero at early times: d2''=-3 d0^2 d1 - (K X2)_d, with leading +3 a^5 t^17/110, so d2=3 a^5 t^19/(110*18*19)+O(t^21). u2=3 a^5 t^18/(110*18)+O(t^20). F2=u0 u2+u1^2/2+Omega^2(d0 d2+d1^2/2)+d0^3 d1. Leading coefficient (9/(110*18)+1/200-1/110)=1/2200, so F2=a^6 t^20/2200+O(t^22). K enters at higher orders. For theta=0 versus pi, difference in average p^6 is (3/8) A^5 B/C^6: only the term 6 A^5 B cos^5(x)cos(5x+theta) contributes, cos^5(x) contains cos(5x)/16. Thus mean physical contrast begins at order lambda^2 b^6, with nonzero early-time coefficient kappa^6*(3/8)*A^5*B*t^20/(6^6*2200*C^6); no arbitrary fitted constant. For k=7 the first possible contrast is b^8, not proven nonzero here. This is a perturbation-order selection rule, not a temporal frequency hierarchy.

Physical test: same independently calibrated ring and local hardening detector, compare matched-spectrum relative phases 0 and pi for each two-tone pair, repeat translated source positions, measure detector displacement, velocity, actual bare energy including quartic storage. At fixed physical time vary initial velocity scale b with lambda fixed. For 1:3 the quartic contrast can appear; for 1:5 it is forbidden and sextic contrast appears at sufficiently early nonzero time; 1:7 forbids both. Normalize by independently measured material and clock units; do not fit a logarithmic frequency scale or confuse harmonic relations with prime generation. Zero-contact control exactly zero. Detector defects, extra nonlinearities in field, loss, imperfect amplitude matching, incomplete translation averaging and noise may violate null predictions; no laboratory validation. Phase coherence is not evidence of an emergent arithmetic spectrum.

## Executed certificate
Independent local container NumPy/SciPy DOP853 integration of X0,X1,X2 together (not M116's Verlet or C120's cancellation-free time rescaling); 38 batched integrations of 64 translated preparations, 101 snapshots t=0..10, 3 harmonic pairs, flat/inverse-index/seeded random magnitudes, both phases, two tolerances 1e-9 and 1e-11, plus 2 zero-contact controls. Exact coefficient energy ledger H0,H1,H2 checked at snapshots, not full nonlinear finite-g propagation. Max ledger absolute error 2.6798968599806017e-9 (H0 normalized by 2, H1/H2 in energy units). Max forbidden contrast 1.272488191206289e-12; maximum refinement difference across mean coefficient trajectories 1.3539011448418514e-10. All assertions passed. Peak phase contrast in F1 for 1:3 flat/power/random: 1.83062822e-5 / 1.97707848e-5 / 2.12127396e-5. Peak contrast in F2 for 1:5: 4.53772767e-8 / 6.45443737e-8 / 7.88884545e-8; corresponding F1 contrasts below 2.1e-14. For 1:7 F1 <2.2e-14, F2 <7.1e-16. The latter tiny numbers are numerical noise, not physical nonzero effects. Model coefficients, selected modes, phases, seed, windows and tolerances chosen by investigator. Finite ring only, no thermodynamic or long-time limit, no direct b/lambda sweep (certification lane), no numerical check of early-time t^20 coefficient specifically, no independent CI or lab. Not a fundamental RH law or decisive broad falsification.

Replay (executed core, OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from itertools import product

def run(N,modes,amp,phase,kappa,tol):
    m=N+1; I=np.eye(N); K=np.zeros((m,m)); K[:N,:N]=3*I-np.roll(I,1,0)-np.roll(I,-1,0); K[-1,-1]=1.4**2; e=np.zeros(m);e[0]=1;e[-1]=-1;K+=kappa*np.outer(e,e)
    p=np.cos(2*np.pi*np.outer(np.arange(N),modes)/N+phase)@amp;p/=np.linalg.norm(p)
    P=np.zeros((m,N));P[:N]=np.stack([np.roll(p,-j) for j in range(N)],axis=1)
    y=np.zeros((3,2,m,N));y[0,1]=P
    def rhs(t,z):
        q,v=z.reshape(3,2,m,N).transpose(1,0,2,3); a=-K@q; a[1,-1]-=q[0,-1]**3; a[2,-1]-=3*q[0,-1]**2*q[1,-1]
        return np.stack([v,a],axis=1).ravel()
    sol=solve_ivp(rhs,(0,10),y.ravel(),method='DOP853',rtol=tol,atol=tol*.01,t_eval=np.linspace(0,10,101));assert sol.success
    q,v=sol.y.T.reshape(-1,3,2,m,N).transpose(2,0,1,3,4)
    d=q[:,:,-1];u=v[:,:,-1]
    F=np.stack([(u[:,0]**2+1.4**2*d[:,0]**2)/2,u[:,0]*u[:,1]+1.4**2*d[:,0]*d[:,1]+d[:,0]**4/4,u[:,0]*u[:,2]+u[:,1]**2/2+1.4**2*(d[:,0]*d[:,2]+d[:,1]**2/2)+d[:,0]**3*d[:,1]],axis=1)
    H0=np.sum(v[:,0]**2+q[:,0]*(K@q[:,0]),axis=1)
    H1=np.sum(v[:,0]*v[:,1]+q[:,0]*(K@q[:,1]),axis=1)+d[:,0]**4/4
    H2=np.sum(v[:,0]*v[:,2]+v[:,1]**2/2+q[:,0]*(K@q[:,2])+q[:,1]*(K@q[:,1])/2,axis=1)+d[:,0]**3*d[:,1]
    err=max(np.max(abs(H0-1)),np.max(abs(H1)),np.max(abs(H2))); assert err<1e-8
    return F.mean(axis=-1),err,abs(np.fft.fft(p))

def main():
 rng=np.random.default_rng(1162026); N=64; maxE=maxNull=maxRef=0.; count=0
 for k in [3,5,7]:
  for kind,a in [('flat',np.ones(2)),('power',np.array([1.,1/k])),('random',rng.uniform(.4,1.6,2))]:
   rows=[]
   for ph in [0,np.pi]:
    phase=np.array([0.,ph]);lo=run(N,[1,k],a,phase,1,1e-9);hi=run(N,[1,k],a,phase,1,1e-11);count+=2
    maxE=max(maxE,lo[1],hi[1]);maxRef=max(maxRef,np.max(abs(lo[0]-hi[0])));rows.append(hi)
   assert np.max(abs(rows[0][2]-rows[1][2]))<1e-12
   diff=np.max(abs(rows[0][0]-rows[1][0]),axis=0); null=diff[:(k-1)//2];maxNull=max(maxNull,max(null));assert max(null)<1e-11
   if k<=5:assert diff[(k-1)//2]>1e-9
   print(k,kind,'peak phase contrasts F0,F1,F2',diff)
 for ph in [0,np.pi]:
  r=run(N,[1,3],np.ones(2),np.array([0.,ph]),0,1e-10); count+=1;assert np.max(abs(r[0]))<1e-25
 print('count',count,'max E',maxE,'max null',maxNull,'max ref',maxRef)
if __name__=='__main__':main()
~~~

RESUME HERE: manager may accept scoped M116 finite-time theorem and this selection-order restriction. Retire this detector family as direct arithmetic generator; phase sensitivity inherited from prepared ordinary harmonic relations. Next independent audit of manager's source-free spectrum test: require separate measurement of eigenfrequency counting versus actual spectral weight and a predeclared logarithmic-spacing discriminator, with no hierarchy in inputs. No substantial fundamental discovery or decisive broad falsification, no notification.
