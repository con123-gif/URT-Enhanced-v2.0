# PSI59 — 2026-12-04 — reciprocal finite-coupling branch statistics and exact bright-mode null

Preflight: root AGENTS.md, RESEARCH_STATE 91e1c96f, research log 4fccb595, protocol ca67d897, continuity 61459cfd (openings), manager BOARD fac2ab393 M68 tail and assignment "calibrated many-channel escape joint distribution", PSI58 full diff c16767d8839e02195188bb44e6d28f4dcdce50b4 and SPIRAL_INTERACTIONS 63cdcb79 (retrieved text ends PSI21; newer separate files). Previous PSI58 is a weak-coupling one-phonon energy coefficient, not a finite-coupling result. No historical transcripts beyond supplied records recovered; no old queues, gates, workflows, schedules or manager-owned file edited.

## Independently specified physical model and exact control

Use PSI58's local single-strain particle interaction in two acoustic chains, with identical masses and lattice spacings, independently specified spring constants c_b^2, J=1/2, hbar=1 and conserved total crystal momentum P=pi/2. The fixed-momentum fiber has H= -cos(P-Q)+ sum_(b,q) omega_b(q) n_bq + sum_(b,q) g_bq (a_bq + a_bq^dagger), where Q=sum q n_bq, q=2pi j/N, q=0 removed, omega_b(q)=2 c_b |sin(q/2)|, g_bq=D_b sqrt(2|sin(q/2)|/(2N c_b)). A mode phase rotation makes local strain coupling real without affecting number/momentum. This is the exact Lee-Low-Pines fiber for one impurity on the periodic lattice. Bare initial vacuum, constant Hamiltonian, no external clock or arithmetic frequency inputs. The finite-mode model is bounded below by -1-sum g_bq^2/omega_b(q) by oscillator square completion. Project to total phonon count <=L for propagation (not a per-branch cutoff). H remains Hermitian and total momentum fixed. Finite ring recurrence is not irreversible escape.

If c1=c2, let r=D2/D1, p=1/(1+r^2). Rotate for every q to bright creation B^dagger=sqrt(p) a1^dagger+sqrt(1-p) a2^dagger and dark A^dagger=-sqrt(1-p) a1^dagger+sqrt(p) a2^dagger (positive r here; signed amplitudes generalize). Both total momentum and free energy depend only on the sum of occupancies at each q, so the rotation commutes with these and with the total-count projection. Interaction involves B alone. Dark occupancy is exactly conserved and remains zero from the vacuum, irrespective of recoil, D, L or time; for finite N this also holds without cutoff. Arbitrary bright occupation patterns can be entangled with the impurity momentum, but conditional on total number m, branch-1 number is Binomial(m,p). Proof: expansion of each B_q creation power gives independent binomial splitting for distinct q conditional on occupation, the convolution is binomial with total m, and distinct total q patterns cannot interfere in a branch-number measurement since their individual total q occupations differ. Thus

E[N1]=p E[m]; E[N1(N1-1)]=p^2 E[m(m-1)]; E[N1 N2]=p(1-p)E[m(m-1)]; E[N2(N2-1)]=(1-p)^2 E[m(m-1)].

Cov(N1,N2)=p(1-p)(Var(m)-E[m]); anticorrelation is possible despite *exact absence of dark-channel excitation*, simply from a sub-Poisson total count. Branch energies satisfy E[E1]=p E[E1+E2] when dispersions coincide. Joint branch occupancy or negative number covariance alone therefore does not demonstrate interaction-induced mode conversion or independently generated spectral hierarchy. A physical discriminator is the conditional binomial statistics together with a phase-sensitive measurement of dark occupancy. For unequal c, the free acoustic term has a cross entry sqrt(p(1-p))(omega2-omega1)(B^dagger A + A^dagger B), using the same rotation; if p varies with q use the corresponding p_q (here ratio g2/g1 is still q-independent but includes sqrt(c1/c2)). The recoil term still commutes with the rotation; branch mismatch produces bright-dark mixing even without an arithmetic structure. Number-only deviation from the matched-speed control at fixed bare D ratio is NOT a direct dark-population measurement. In the numerical unequal cases we deliberately retain the equal-speed p as the experimental reference, not the true bright rotation weight; no claim of direct conversion rate.

At fixed t and finite N, the leading weak-D branch energy from vacuum is sum omega_bq |g_bq t sinc(t d_bq/2)|^2 with d=-cos(P-q)+cos P+omega. Compare directly against full projected evolution, no fitted exponents. The full energy ledger is <H> conserved, not just the perturbative identity. Actual phonon energies bounded by available bare energy plus interaction contribution, so indefinite linear radiation is not implied.

## Executed finite experiment

36 local Python/SciPy sparse matrix exponentials (41 physical time points each, t=0..40). Four independent coupling ratios 1, phi^-1, 2^-0.7 and seeded uniform .5780828655347932; two speed pairs (.8,.8),(.8,1.2); N=16 and L=1,2,3. Additional six coupling-sweep runs at D=.02,.04,.12 with L=2,3 and six N=24,32,48 runs L=2. Largest dimension 5456. All programmed assertions passed. Maximum norm discrepancy 3.2371882952020314e-12, conserved total energy discrepancy 6.47946072503769e-14, equal-speed binomial moment discrepancy 1.0308420783644578e-13. For D=.08, ratio 1, N=16,L=3, equal speeds: branch energies (.27139825,.27139825), joint probability .03853354, number covariance -.08473556 (consistent with the exact binomial law, not evidence of branch conversion). Unequal speeds: energies (.34248267,.02819062), joint probability .00265247, covariance -.01455678. Corresponding first-order energies (.44534797,.03706357) overestimate finite-coupling values; vector relative error .2310363. D=.02,.04,.12 errors .0169481,.0655714,.4296864, respectively (L=3); total cutoff-sector max populations 1.7991e-7,1.07135e-5,.00372829. Small cutoff population is a diagnostic, not a rigorous error bound. At D=.08 L=2 vs L=3 energy differences small for N=16 but joint count more sensitive. Larger N=32,48 L=2 unequal-speed energies (.40442886,.02167943),(.40464680,.02044548); no controlled simultaneous thermodynamic and Fock-cutoff limit. Golden/power/random equal-speed controls obey the same exact partition identities, no unique golden ratio. No prime detector claimed, no spectral hierarchy extracted. A clean actual experiment: independently calibrate two phonon polarizations and couplings, prepare one mobile excitation, detect branch-resolved phonon number coincidences and phase-sensitive bright/dark population; vary velocity mismatch and initial excitation while monitoring interaction energy and finite-size recurrence. This is a generic conventional bosonic bright/dark null, not a literature-novel physical law or a falsification of all RH-physics hypotheses.

Reproduction (local executed algorithm, same inputs; removes an unused false conditional from the original line):
~~~python
import numpy as np
from itertools import combinations_with_replacement
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply

def run(N,L,c,ratio,D,T=40,nt=41):
 q0=2*np.pi*np.fft.fftfreq(N)[1:]; q=np.tile(q0,2); M=len(q0); a=2*abs(np.sin(q/2)); speed=np.repeat(c,M); om=speed*a
 g=D*np.repeat([1,ratio],M)*np.sqrt(a/(2*N*speed)); P=np.pi/2
 states=[()]+[s for l in range(1,L+1) for s in combinations_with_replacement(range(2*M),l)]
 idx={s:i for i,s in enumerate(states)}; n=len(states)
 occ=np.array([[sum(i<M for i in s),sum(i>=M for i in s)] for s in states]); e=np.array([[sum(om[i] for i in s if i<M),sum(om[i] for i in s if i>=M)] for s in states]); kin=np.array([-np.cos(P-sum(q[i] for i in s)) for s in states]); diag=kin+e.sum(1)
 I=list(range(n));J=I.copy();V=list(diag)
 for j,s in enumerate(states):
  if len(s)==L:continue
  for k in range(2*M):
   i=idx[tuple(sorted(s+(k,)))]; val=g[k]*np.sqrt(s.count(k)+1);I.extend([i,j]);J.extend([j,i]);V.extend([val,val])
 H=coo_matrix((V,(I,J)),shape=(n,n)).tocsr(); z=np.zeros(n,complex);z[0]=1
 Z=expm_multiply(-1j*H,z,start=0,stop=T,num=nt,traceA=-1j*sum(diag)); prob=abs(Z)**2
 norm=np.max(abs(prob.sum(1)-1)); energy=np.max(abs(np.sum(Z.conj()*(H@Z.T).T,axis=1).real-diag[0])); assert max(norm,energy)<2e-10
 mu=prob@occ; mix=prob@(occ[:,0]*occ[:,1]); fac1=prob@(occ[:,0]*(occ[:,0]-1));fac2=prob@(occ[:,1]*(occ[:,1]-1)); total=occ.sum(1); fac=prob@(total*(total-1)); p=1/(1+ratio**2)
 err=max(np.max(abs(mu[:,0]-p*mu.sum(1))),np.max(abs(mix-p*(1-p)*fac)),np.max(abs(fac1-p*p*fac)),np.max(abs(fac2-(1-p)**2*fac)))
 if c[0]==c[1]:assert err<2e-10
 gap=-np.cos(P-q)+om+np.cos(P); t=np.linspace(0,T,nt); born=(g[None,:]*t[:,None]*np.sinc(t[:,None]*gap/(2*np.pi)))**2
 eb=np.stack([born[:,:M]@om[:M],born[:,M:]@om[M:]],axis=1)
 E=prob@e; popcut=np.max(prob[:,total==L].sum(1)); rel=np.linalg.norm(E[-1]-eb[-1])/max(1e-15,np.linalg.norm(eb[-1])); cov=mix-mu[:,0]*mu[:,1]
 return dict(N=N,L=L,c=c,ratio=ratio,D=D,n=n,norm=norm,energy=energy,bright=err,E=E[-1].tolist(),born=eb[-1].tolist(),bornrel=rel,cut=popcut,mix=mix[-1],cov=cov[-1],joint=prob[-1,(occ[:,0]>0)&(occ[:,1]>0)].sum()),E
if __name__=='__main__':
 rng=np.random.default_rng(591204); phi=(1+np.sqrt(5))/2
 rows=[]
 for ratio in [1,1/phi,2**(-.7),rng.uniform(.3,1.2)]:
  for c in [(.8,.8),(.8,1.2)]:
   for L in [1,2,3]:
    r,E=run(16,L,c,ratio,.08);rows.append(r);print(r,flush=True)
 for D in [.02,.04,.12]:
  for L in [2,3]:
   r,E=run(16,L,(.8,1.2),1,D);rows.append(r);print(r,flush=True)
 for N in [24,32,48]:
  for c in [(.8,.8),(.8,1.2)]:
   r,E=run(N,2,c,1,.08);rows.append(r);print(r,flush=True)
 print('count',len(rows),'max_norm',max(r['norm'] for r in rows),'max_energy',max(r['energy'] for r in rows),'equal_bright_error',max(r['bright'] for r in rows if r['c'][0]==r['c'][1]))
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact equal-dispersion null and finite projected model numerics; P1/G1 OPEN. No laboratory evidence, independent audit or CI replay. Manager handoff: two branches can show substantial anticorrelation without any dark-channel conversion, so retire number-coincidence-only evidence for interacting hierarchy. Next distinct question: direct phase-sensitive bright/dark conversion and whether actual resonant *frequency* selection survives when local calibrated dispersions and recoil are varied, rather than more number-only sweeps. No substantial discovery notification.