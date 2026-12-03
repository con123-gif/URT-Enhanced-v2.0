# AS55 — finite-packet momentum-conserving association and uniform receiver factorization (2026-12-03)

Manager M50 commit bca6ae584ada222b8d499be88f4c06ee4cff1468 assigns microscopic mobile association/recoil receiver kinetics, not prepared cluster counts or static spectra. AS54 commit 3e72973755f8d92ba69b95bdf7fe8d31c4f0dbd0 derived distinct one-emission density and pair-modulation threshold exponents. AS53 uniform density selection and AS46 generic Fano threshold already covered; do not claim these anew. Root AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd (opening sections) and latest manager board update retrieved. Auxiliary archives and full peer records not exhaustively recovered. Separate RH-as-physics research, no Cathedral gate, registry, or protected workflow edits. No claim of literature novelty; related established band-edge dressed state physics: John and Quang, Phys Rev A 50, 1764 (1994), https://doi.org/10.1103/PhysRevA.50.1764 (abstract consulted).

## Hypothesis and exact discriminator

A soft receiver mode may carry energy while providing no information about microscopic association. Test finite-time unitary motion, not a single prepared precursor or golden-rule spectrum. Two distinguishable mobile particles on an odd periodic L-site lattice, attraction -U, hopping J, one conserved total crystal momentum zero. Receiver dispersion omega_q=omega0+2 sum_j W_j(1-cos jq), all W_j positive. Units E0, hbar/E0, lattice spacing a. Hamiltonian in sector K, matter momentum p: h_K(p,p')=-2J[cos p+cos(K-p)]delta_pp'-U/L. No primes, log energies, zeta modes or golden ratio used as inputs.

Full untruncated density interaction g sum_x n_x(b_x+b_x^dagger) has a uniform mode interaction f(b_0+b_0^dagger), f=2g/sqrt(L) exactly on the two-particle sector. The q=0 harmonic oscillator therefore factors from all matter and q!=0 receivers: H=H_rest tensor I + I tensor [omega0 b0^dagger b0 + f(b0+b0^dagger)]. Starting with uniform oscillator vacuum and arbitrary independent rest state, coherent amplitude alpha(t)=-(f/omega0)(1-exp(-i omega0 t)); occupation 4 f^2/omega0^2 sin^2(omega0 t/2). Its free energy and interaction expectation cancel exactly because initial total uniform energy is zero. All connected correlations between any uniform oscillator observable and rest observables vanish at every time. Thus a uniform receiver count cannot be an association signal in this density model; it is a spectator displacement. No analogous factorization for pair-modulation coupling g sum_x n_up,x n_down,x (b_x+b_x^dagger), since total double occupancy is not conserved at nonzero J. This is a direct physical calibration/null experiment: compare receiver occupation conditioned on a dimer detector versus unconditional occupation; independently measure oscillator quadrature and energy. Assumes exact spatial uniformity and independent initial oscillator state; no assertion for nonuniform coupling or initial entanglement.

## Truncated finite-time experiment and analytic cutoff warning

Keep ALL zero- and one-phonon matter states (not only a dimer or a single incoming scattering state) at total K=0. Emission q changes matter K to -q. Density block V_q=g/sqrt(L)(I+S_q) where (S_q)_{p',p}=delta_{p',p-q}; pair block V_q=g/sqrt(L) P with P the rank-one all-ones/L contact projector. Hermitian H=[h0,V^dagger; V, blockdiag(h_-q+omega_q)]. This preserves total crystal momentum, matter number and energy exactly by construction. Initially even unbound relative wavepacket z: two wrapped Gaussian momentum lobes at +/-0.9, width .24, times cos(5p), projected orthogonally to the bare ground dimer b0 and normalized. This is a finite relative standing packet, not a flux-normalized incoming scattering state. Initial mean energy differs with L. Bare dimer population in each q channel is |b_q^dagger y_q|², not dressed irreversible capture. Receiver energy sum_q omega_q ||y_q||²; dimer-associated receiver energy sum_q omega_q |b_q^dagger y_q|²; recoil sum_q (E_b(-q)-E_b(0)) |b_q^dagger y_q|². These are energies, not measured real-space outgoing flux. Both signs of momentum are present. Nominal g identical but vertex norms not equal.

AS54 density direct q0 transition from unbound to bound is zero. In global one-phonon truncation it need NOT remain zero at higher order. Since h0 preserves b0 orthogonality, H and H² have zero matrix element to |b0,1_q0>. At third order the sole term is V_0 V^dagger V z, with V_0=2g/sqrt(L) I and V^dagger V=2g²(I+P) by the exact sum over cyclic shifts. Thus <b0,1_q0|H³|z,0>=4g³/sqrt(L)<b0|P|z>. Initial joint population is |this|² t^6/36+O(t^8) for real initial state and H. Verified across all density cases. The global cutoff introduces artificial coupling between uniform oscillator and other modes (forbids simultaneous occupation), so a nonzero q0 joint population is not evidence of causal binding-energy reception. Full factorization remains exact; uniform occupation in global cutoff is not the full coherent-state expectation.

## Executed numerical receipts

Local Python/NumPy/SciPy, sparse expm_multiply. Preliminary 25/49/81 size run with 81 time samples timed out and yielded no complete receipt. Reduced sizes to 17/25/33 and 41 samples, final 26 trajectories (up to 1122 states), four random positive hopping profiles, three finite-range power-law profiles, two detunings for each coupling, no-coupling controls. All W sum to .5. J=1,U=5,g=.35, t=0..8. Final assertions executed successfully. Max normalization error 9.4669e-13, energy error 2.4337e-12, energy ledger error 1.4078e-14; maximum H³ identity absolute discrepancy 2.4326e-15. Direct q0 density scattering matrix element norm below 1e-12 in every control. Maximum deviation of global-cutoff q0 occupation from exact full oscillator formula .00162345.

Baseline peak bare dimer + one receiver quantum probability:
L | density | pair
17 | .0069210 | .0431048
25 | .0051539420 | .0248851248
33 | .0049980 | .0107420
Pair size convergence clearly inadequate; even density size comparison only finite-window diagnostic, not continuum extrapolation. At L25 baseline density peak t=8: total receiver probability .02302078985; total free receiver energy .10526490910; dimer-associated receiver energy .02475269180; dimer recoil .00303566575; peak q0 dimer probability .00002725494 vs peak q0 receiver probability .00492062214. Pair: .02490026034, .10266065186, .10259607986, .00332035332, .00450450450 and .00450573417 respectively. At L25 all controls peak density .0036816–.0083367, pair .0123258–.0343711 (excluding zero coupling). No coupling produces zero to numerical accuracy. Pair and density produce different energy partition even with comparable receiver count, but not a converged quantitative prediction of physical capture. No independently arising arithmetic spectrum. Bare energy ledger includes interaction, no inferred irreversibility.

## Reproduce (exact final executed script, Python)

Save as as55.py; OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as55.py. Outputs all 26 rows with numerical receipts, random profiles and errors.

~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix,diags,bmat,block_diag
from scipy.sparse.linalg import expm_multiply
import json

def run(L,w,g,kind,det=.0,T=8.):
 p=2*np.pi*np.fft.fftfreq(L); U=5.; k=.9; J=1.; om0=np.sqrt(U*U+16)-4*np.cos(k)-det
 omega=om0+sum(2*v*(1-np.cos((j+1)*p)) for j,v in enumerate(w))
 a=np.arange(L); contact=-U*np.ones((L,L))/L; mats=[]; bs=[]; eb=[]
 for q in p:
  h=np.diag(-2*(np.cos(p)+np.cos(-q-p)))+contact
  e,b=eigh(h,subset_by_index=[0,0]); eb.append(e[0]); bs.append(b[:,0]);mats.append(csr_matrix(h))
 B=np.array(bs);eb=np.array(eb); H0=mats[0]; H1=block_diag([h+omega[j]*diags(np.ones(L)) for j,h in enumerate(mats)],format='csr')
 blocks=[]
 for j in a:
  if kind=='density':
   v=csr_matrix((np.ones(L),(a,a)),shape=(L,L))+csr_matrix((np.ones(L),((a-j)%L,a)),shape=(L,L))
  else:v=csr_matrix(np.ones((L,L))/L)
  blocks.append(v*g/np.sqrt(L))
 from scipy.sparse import vstack
 V=vstack(blocks,format='csr');H=bmat([[H0,V.T],[V,H1]],format='csr')
 # normalized even relative-coordinate packet, unbound at preparation
 def dist(x):return np.angle(np.exp(1j*x))
 z=(np.exp(-dist(p-k)**2/(2*.24**2))+np.exp(-dist(p+k)**2/(2*.24**2)))*np.cos(5*p)
 z-=B[0]*np.dot(B[0],z);z/=np.linalg.norm(z)
 y0=np.r_[z,np.zeros(L*L)]; ts=np.linspace(0,T,41)
 ys=expm_multiply(-1j*H,y0,start=0,stop=T,num=len(ts),endpoint=True,traceA=-1j*H.diagonal().sum())
 hys=(H@ys.T).T;norm=np.sum(abs(ys)**2,axis=1);E=np.sum((ys.conj()*hys).real,axis=1)
 zt=ys[:,:L]; y=ys[:,L:].reshape(-1,L,L); qp=np.sum(abs(y)**2,axis=2); bp=abs(np.einsum('qp,tqp->tq',B,y))**2
 m0=np.sum((zt.conj()*(H0@zt.T).T).real,axis=1);m1=np.sum((y.reshape(-1,L*L).conj()*((H1-diags(np.repeat(omega,L)))@y.reshape(-1,L*L).T).T).real,axis=1)
 ph=qp@omega;inter=2*np.sum((y.reshape(-1,L*L).conj()*(V@zt.T).T).real,axis=1)
 zbound=abs(zt@B[0])**2;assoc=bp.sum(axis=1); ix=np.argmax(assoc)
 assert np.max(abs(norm-1))<2e-10 and np.max(abs(E-E[0]))<2e-10
 assert np.max(abs(E-m0-m1-ph-inter))<2e-10
 assert np.max(bp-qp)<1e-12
 h3=y0
 for _ in range(3):h3=H@h3
 h3q0=abs(B[0]@h3[L:2*L]);pred=abs(4*g**3/np.sqrt(L)*(B[0].sum()*z.sum()/L))
 if kind=='density':assert abs(h3q0-pred)<1e-12
 exact_q0=16*g*g/(L*om0**2)*np.sin(om0*ts/2)**2
 q0err=np.max(abs(qp[:,0]-exact_q0)) if kind=='density' else None
 return dict(h3q0=float(h3q0),h3pred=float(pred),q0err=None if q0err is None else float(q0err),L=L,kind=kind,g=g,det=det,w=list(w),peak=float(assoc[ix]),tpeak=float(ts[ix]),final=float(assoc[-1]),peak_bare0=float(zbound.max()),phonon_at_peak=float(qp[ix].sum()),bound_q0=float(bp[:,0].max()),phonon_q0=float(qp[:,0].max()),phonon_energy_at_peak=float(ph[ix]),bound_receiver_energy_at_peak=float(bp[ix]@omega),recoil_at_peak=float(bp[ix]@(eb-eb[0])),initial_energy=float(E[0]),norm_err=float(np.max(abs(norm-1))),energy_err=float(np.max(abs(E-E[0]))),ledger_err=float(np.max(abs(E-m0-m1-ph-inter))),vertex_q0_bound_from_scattering=float(np.linalg.norm((B[0]@V[:L].toarray())@(np.eye(L)-np.outer(B[0],B[0])))))

def main():
 rng=np.random.default_rng(551203); rows=[]
 for L in [17,25,33]:
  for kind in ['density','pair']:
   rows.append(run(L,[.5],.35,kind))
 for kind in ['density','pair']:
  for det in [-.25,.25]:rows.append(run(25,[.5],.35,kind,det))
  rows.append(run(25,[.5],0,kind))
 for w in [np.arange(1,5,dtype=float)**(-p) for p in [.5,2,4]]+[rng.uniform(.1,1,4) for _ in range(4)]:
  w=.5*w/w.sum()
  for kind in ['density','pair']:rows.append(run(25,w,.35,kind))
 assert all(r['vertex_q0_bound_from_scattering']<1e-12 for r in rows if r['kind']=='density')
 assert all(r['peak']<1e-18 for r in rows if r['g']==0)
 print(json.dumps(rows,indent=2))
if __name__=='__main__':main()
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact factorization and truncated short-time identity; finite-size kinetics PROVISIONAL. No substantial new fundamental law or decisive RH-as-physics falsification. Manager handoff: remove spectator oscillator analytically before truncating nonzero modes, use relative-coordinate sparse contact rather than dense momentum rank-one blocks for larger L, compare one/two receiver quanta with finite packet and outgoing energy current through a relative aperture. Need independent convergence and CI, no laboratory test. No user notification; no schedule changes.