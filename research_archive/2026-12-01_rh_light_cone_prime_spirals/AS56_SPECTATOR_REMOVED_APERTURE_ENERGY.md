# AS56 — spectator-removed multiple-emission dynamics and aperture energy (2026-12-03)

Prior work: AS55 e90b1f408de0e68abbff274f15c231c3569f2be9 exact uniform density spectator factorization, artificial global-cutoff correlation; AS54 one-quantum thresholds; manager M50 bca6ae584ada222b8d499be88f4c06ee4cff1468 microscopic association lane. Root AGENTS, initial sections of state/log/protocol/continuity consulted. Dedicated AGENTS missing; auxiliary archive and newest peer board not exhaustively recovered. Distinct research project, no Cathedral gates or protected files changed.

Hypothesis: energy measured beyond a moving material aperture is not necessarily outgoing receiver-wave energy; independently remove the spectator q=0 oscillator exactly before imposing cutoff and test local energy transport. Two distinguishable attractive Hubbard particles and harmonic receiver on odd periodic ring. E0, hbar/E0, lattice spacing a. J=1, U=5, g=.35, gap sqrt(41)-4 cos(.9) inherited AS55, no primes or zeta modes. All nonzero receiver momenta retained up to total cap 1,2,3. Total K=0, basis (p,S) with sorted occupation tuple S. Matter matrix h_S(p,p') = -2[cos p + cos(-sum S-p)] delta - U/L. Receiver diagonal sum omega_q. Density emission q moves first momentum p to p or p-q with amplitude g sqrt(n_q+1)/sqrt(L). Hermitian finite Hamiltonian; constituent number and total momentum exact; energy conserved. Uniform oscillator removed analytically, not deleted from an already truncated coupled system. Physical full free receiver energy would include spectator and cross terms in local measurements; here the observable is explicitly the nonzero-mode filtered field.

Define C_x as receiver annihilation relative to second particle: removes q, leaves first p unchanged and multiplies sqrt(n_q/L) exp(i q x). W_x same with omega_q factor. This uses anchored relative coordinate, not a fixed lab aperture. Free receiver local energy e_x=Re <C_x psi,W_x psi>; sum_x e_x=<F> by Fourier orthogonality. It is symmetrized quadratic free energy density, not necessarily pointwise positive; not full local interaction energy. A=sum over min(x,L-x)>2 e_x. For X=M,F,V define D_X=Re sum outside [<C_x(-iX psi),W_x psi>+<C_x psi,W_x(-iX psi)>]. Exact time derivative A'=D_M+D_F+D_V. D_F is redistribution due to receiver Hamiltonian, D_M due to motion of material reference, D_V direct interaction contribution. For flat dispersion F=omega0 N, C_x^dag W_x commutes with N (C_x lowers one), so D_F=0 exactly, even with nonzero outside energy. This falsifies inference of outgoing receiver-wave transport from outside energy alone in this model, not any arithmetic hypothesis. Removing q0 gives projected local field with nonlocal subtraction, so no claim of strict causality in filtered field. Also first particle may be outside reference aperture and directly emit there.

17 final sparse unitary trajectories locally executed, sizes 9/13/17, up to 2601 states, 3 power-law and 4 seeded random receiver hopping profiles normalized sum .5, zero coupling, zero receiver hopping, 3-quantum cap at L9 and time refinement. At L13 cap2 baseline final A=.0482613034, integrated M=.0040197424,F=.0154474969,V=.0288255259 (81 samples). At 161 samples balance error 1.84704e-6 vs 3.14618e-5, and D_F integral .0154476049. Zero hopping A=.0472466120, M=.0219645156,F=-2.07e-18,V=.0252935544. Thus comparable outside energy without receiver propagation. L13 cap2 random/power controls F integral .0003252934–.0157007405, A=.0319849038–.0487753904; peak bare bound plus nonzero receiver quanta .0071979202–.0107394143. Baseline L9 cap1/2/3 peak bound .02386676/.03625442/.03654789; L13 cap1/2 .00782725/.00692689; L17 .00705633/.01082166. Two-quantum sector peak at L17 .000483791 despite bound observable substantial cutoff dependence. Finite-size convergence inadequate; no asymptotic capture estimate. Max total energy error 1.54588e-12, norm error 4.67626e-13, free-energy sum discrepancy 2.22045e-16, integration balance max 3.20579e-5. Preliminary diagnostic mistakenly called ex(F) instead of ex(FY); assertion failed; corrected operator application and reran entire suite. All final assertions executed locally. No independent CI or laboratory test. No spectral arithmetic discovery. No claim of literature novelty.

Reproduction: save Python block below as as56.py; OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as56.py. Outputs all rows including seeded profiles and exact receipts.

~~~python
import numpy as np
from itertools import combinations_with_replacement
from scipy.sparse import coo_matrix,diags,block_diag
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh
import json

def run(L,cap,w,g=.35,T=8,nt=81):
 p=2*np.pi*np.fft.fftfreq(L); a=np.arange(L); modes=range(1,L); U=5.; om0=np.sqrt(41)-4*np.cos(.9)
 om=om0+sum(2*v*(1-np.cos((j+1)*p)) for j,v in enumerate(w)); occ=[()]+[s for k in range(1,cap+1) for s in combinations_with_replacement(modes,k)]; idx={s:i for i,s in enumerate(occ)}; D=L*len(occ)
 h=[]; B=[]; diag=[]; rr=[];cc=[];vv=[]
 for i,s in enumerate(occ):
  K=-p[list(s)].sum(); ee=-2*(np.cos(p)+np.cos(K-p)); hm=np.diag(ee)-U/L; h.append(hm); B.append(eigh(hm,subset_by_index=[0,0])[1][:,0]);diag.extend([om[list(s)].sum()]*L)
  if len(s)==cap:continue
  for q in modes:
   j=idx[tuple(sorted(s+(q,)))]; v=g*np.sqrt(s.count(q)+1)/np.sqrt(L)
   for out in [a,(a-q)%L]:
    rr.extend(j*L+out);cc.extend(i*L+a);vv.extend([v]*L)
 V=coo_matrix((vv,(rr,cc)),shape=(D,D)).tocsr(); V=V+V.T; M=block_diag(h,format='csr'); F=diags(diag,format='csr'); H=M+F+V
 B=np.array(B);dist=lambda x:np.angle(np.exp(1j*x));z=(np.exp(-dist(p-.9)**2/(2*.24**2))+np.exp(-dist(p+.9)**2/(2*.24**2)))*np.cos(5*p);z-=B[0]*np.dot(B[0],z);z/=np.linalg.norm(z);y0=np.zeros(D);y0[:L]=z
 ts=np.linspace(0,T,nt); Y=expm_multiply(-1j*H,y0,start=0,stop=T,num=len(ts),traceA=-1j*H.diagonal().sum()).T
 HY=H@Y; MY=M@Y; FY=F@Y; VY=V@Y; ex=lambda x:np.sum((Y.conj()*x).real,axis=0); E=ex(HY); n=ex(Y); b=abs(np.einsum('sp,spt->st',B,Y.reshape(len(occ),L,-1)))**2
 # Local receiver energy density relative to particle 2. b_y lowers q while keeping momentum of particle 1 fixed.
 # Energy in aperture is Re <b_y psi,b_y^omega psi>. Its time derivative is decomposed into the free matter, free receiver and interaction contributions.
 R=2; ys=[x for x in range(L) if min(x,L-x)>R]; A=0.; deriv=[0.,0.,0.]; full=0.
 for x in range(L):
  r=[];c=[];v=[];vE=[]
  for i,s in enumerate(occ):
   for q in set(s):
    t=list(s);t.remove(q);j=idx[tuple(t)];coef=np.sqrt(s.count(q)/L)*np.exp(1j*p[q]*x)
    r.extend(j*L+a);c.extend(i*L+a);v.extend([coef]*L);vE.extend([coef*om[q]]*L)
  C=coo_matrix((v,(r,c)),shape=(D,D)).tocsr(); W=coo_matrix((vE,(r,c)),shape=(D,D)).tocsr(); CY=C@Y;WY=W@Y
  loc=np.sum((CY.conj()*WY).real,axis=0);full+=loc
  if x in ys:
   A+=loc
   for j,X in enumerate([MY,FY,VY]):
    deriv[j]+=np.sum(((C@(-1j*X)).conj()*WY+CY.conj()*(W@(-1j*X))).real,axis=0)
 from scipy.integrate import simpson
 totals=[float(simpson(d,x=ts)) for d in deriv]; bal=abs(A[-1]-A[0]-sum(totals)); err=max(abs(E-E[0])); norm=max(abs(n-1)); ledger=max(abs(full-ex(FY))); print(L,cap,err,norm,ledger,bal, file=__import__("sys").stderr); assert err<1e-8 and norm<1e-8 and ledger<1e-8
 return dict(L=L,nt=nt,cap=cap,w=list(w),g=g,D=D,peak_bound=float(b[1:].sum(axis=0).max()),final_bound=float(b[1:,-1].sum()),two=float(np.sum(abs(Y.reshape(len(occ),L,-1)[[len(s)==2 for s in occ]])**2,axis=(0,1)).max()),phonon=float(ex(FY)[-1]),outside=float(A[-1]),matter_aperture=totals[0],receiver_aperture=totals[1],source_aperture=totals[2],balance=float(bal),energy_error=float(err),norm_error=float(norm),density_sum_error=float(ledger))
if __name__=='__main__':
 rng=np.random.default_rng(561203); rows=[]
 for L in [9,13,17]:
  for cap in [1,2]:rows.append(run(L,cap,[.5]))
 for w in [np.arange(1,4.)**(-k) for k in [.5,2,4]]+[rng.uniform(.1,1,3) for _ in range(4)]:
  rows.append(run(13,2,.5*w/w.sum()))
 rows.append(run(13,2,[.5],0)); rows.append(run(9,3,[.5])); rows.append(run(13,2,[0.])); rows.append(run(13,2,[.5],nt=161)); assert all(r["balance"]<4e-5 for r in rows); assert abs(rows[-2]["receiver_aperture"])<1e-12; print(json.dumps(rows,indent=2))
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for aperture decomposition and flat-band null; numerical kinetics provisional. Manager handoff: do not infer transport from free receiver energy or a reference-attached aperture. Next experiment: lab-fixed packet with both particles localized, restore spectator analytically in local full-field observables or use explicit full real-space receiver, calculate total energy continuity across a fixed bond with interaction energy included; use finite-size and cutoff controls before interpreting outgoing association. No arithmetic spectrum emerged; no substantial fundamental discovery or decisive broader falsification. No routine notification. Schedules unchanged.
