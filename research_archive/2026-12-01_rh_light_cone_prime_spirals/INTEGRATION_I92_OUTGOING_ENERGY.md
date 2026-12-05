# P-I92 — actual outgoing energy of the gyroscopic source and recurrence control (2026-12-05)

Status: scoped analytical candidate and executed local simulation, pending independent manager audit. P1/G1 OPEN. Sources I91 supplement 6bece38af1fdcd7f1f8b0a20fef8fb1dd5811b10, commit 3cbbc2f06b1e21a2e6e055d1cba825f126da2c6a; BOARD M92 0c85c53e96fe573f581e904f12aa8ef59c90c560 accepts I91 and explicitly requests initial-value flux/recurrence. MANUSCRIPT f9312155d29b00b6d0b94cd36e780d204b2fae83 and OBLIGATIONS f1b44be5ee2c7b0fa229a4c16d5741637a84dc4b tails reviewed. Root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd excerpts checked; old CI summary d091cccc (run 47531957197 at e17829a) predates this work. Full historical transcripts and other auxiliary files not exhaustively retrieved. Prior work remains unchanged. No claim of literature novelty.

## Actual radiated energy, not merely spectral absorption

Use I91's q''+Gq'+Kq=0, positive block diagonal K with source cutoff D and two full-line uniform rails with cutoffs D, Da, 0<Da<D<Da+4. K_j=cut_j+discrete Laplacian. G_0j=g a_j^T, G_j0=-g a_j, real fixed finite-support contacts, no other coupling. Initial q=0,v=e0. Normalize physical energy by initial energy 1/2; all reported fractions use norm squared. Units as I91, time in reference inverse frequency. Energy variables u=K^(1/2)q,v=q', H=i[[0,K^(1/2)],[-K^(1/2),-G]], H0 same with G=0, f=e_v0. H-H0 finite rank. Kato–Rosenblum wave operators W_+=s-lim exp(iHt)exp(-iH0t)P_ac(H0) exist and are complete for bounded self-adjoint trace-class perturbations. Consequently s-lim exp(iH0t)exp(-iHt)P_ac(H)f=W_+^* f. The finite-support rail Green functions Q_j(E)=a_j^T(E-K_j)^(-1)a_j are algebraic (one square root per rail, finite powers of its root). Source scalar resolvent m(w)=w/F(w²), F(E)=E-D-g²E sum Q_j(E). Its algebraic boundary values are analytic except finitely many branch points/poles/zeros of nonidentically-zero denominators; away from these isolated points the source spectral measure is absolutely continuous by Stieltjes inversion. A singular measure supported on finitely many points can only be atomic. Thus no singular continuous contribution for f; no claim for arbitrary unrelated states needed.

Let P_j project to free rail j (both energy coordinates). The Abel average of P_j exp(iH0t)exp(-iHt)f converges strongly to P_j W_+^* f: for the ac part use the strong wave-operator limit and bounded convergence; for each eigenvector of H with eigenvalue lambda use the free rail spectral theorem, multiplier epsilon/(epsilon-i(H0-lambda)) tends strongly to zero since the free rail has no eigenvalues. Extend to the pp part by norm approximation. Duhamel with P_j f=0 gives this average exactly as -i integral_0^infty exp(-epsilon t) P_j exp(iH0t) (H-H0)exp(-iHt)f dt. In free rail spectral coordinates at real w the amplitude is i g m(w+i epsilon) times the free spectral vector of a_j in velocity coordinates (sign phase irrelevant); this follows from integral exp(i(w-H)t-epsilon t)=i(w-H+i epsilon)^(-1) and the rank-one source-to-rail coupling. Strong L² convergence plus a subsequence and a.e. boundary values identify the outgoing state with i g m(w+i0) times that vector, no unsupported interchange of an improper integral and squared norm. The free velocity spectral measure of a_j has density |w|[-Im Q_j(w²+i0)]/pi on either sign of w (folding to w² gives the K_j measure). Therefore the outgoing normalized rail energy is exactly

    ||P_j W_+^* f||² = integral_{cut_j}^{cut_j+4} g² E [-Im Q_j(E+i0)]/(pi |F(E+i0)|²) dE.

This is a theorem for the stated infinite linear model, with possible finite-g bound-state energy excluded from the outgoing fractions. It turns I91's audited spectral partial weights into actual radiated energy. The two weak-coupling limits are 1/3 high rail and 2/3 low rail, under I91's nonzero contact Fourier factor and exact shared bare cutoff assumptions. No arithmetic was encoded or emerges.

Spatial meaning: the free ac asymptote evolves in each rail independently. In a fixed finite region both q and v tend to zero weakly against the finitely many coordinate tests (free AC spectral theorem and bounded K_j^-1/2); the corresponding local energy vanishes. The interacting ac trajectory differs from its free asymptote by a norm tending to zero, hence same local and total rail conclusions. Pure-point orbit is precompact by finite eigenvector approximation, so its physical exterior energy tends uniformly to zero as exterior radius R grows; cross terms with ac exterior are bounded by Cauchy–Schwarz and vanish uniformly in that outer limit. Therefore double limit R→infty after t→infty (using limsup/liminf if bound-state oscillations remain) of full exterior energy equals the outgoing fraction. No assertion that the *total* full-state rail energy has a fixed-t→infty limit when several bound modes persist.

Exact local physical ledger: for interior site n normalized energy e_n=v_n²+cut q_n²+[(q_n-q_(n-1))²+(q_(n+1)-q_n)²]/2, J_(n→n+1)=-(v_n+v_(n+1))(q_(n+1)-q_n). Then e_n'=J_(n-1→n)-J_(n→n+1)+2g a_j(n)v_0 v_n. Source derivative is -2g v_0 sum_j <a_j,v_j>; summing gives conservation. For any exterior region beyond contact support, energy gain equals integrated net outward boundary flux, so exterior measurement is not just local absorptive density. Finite Dirichlet rails carry endpoint half-bond correction to allocate full boundary spring energy. No time integral of J separately executed.

## Executed finite-time physical model certificate

Local scipy.sparse.linalg.expm_multiply on original real first-order generator, no spectral response used as dynamical input. Initial run with T=8/g², g=.12 uniform failed predeclared 0.08 channel target and 0.03 source residual conditions: final source .06134081, high .42989027, low .50876892 vs high/low spectral .38038179/.61955719. Retained failure; extended observation to 24/g² without loosening those conditions, chose fewer weaker-g profiles for runtime. Final run exit 0: four g=.12 geometries (uniform, inverse-power, golden, seeded random), one weaker g=.08 uniform, one short-rail recurrence control. N per rail 3835 or 8627; short N=81. Five sampled time points per trajectory. Max total normalized energy discrepancy 2.9953817204386723e-13 in long runs. Max final channel difference from independently evaluated infinite-rail spectral reference .003867420367853369. Final reference quadrature for random profile emitted roundoff warning (requested epsabs 2e-9, epsrel 2e-8); approximate reference only, not certified error bound. Final assertions unchanged. No timestep/refinement or explicit long-rail length convergence executed, no laboratory or independent CI replay. Dirichlet chain radius chosen > time in reference units (maximum free group velocity <=1); not an exact finite-speed support theorem. Short-rail recurrence gives much different terminal source/rail energies; no inference from finite numerics to infinite-time theorem.

Rows: g, profile, spectral high/low, final [source,high,low,high exterior,low exterior] beyond 30 sites:
.12 uniform: [.38038179,.61955719], [.00230629,.38200394,.61568977,.38020971,.61503441]
.12 inverse power: [.37682495,.62311370], [.00215113,.37845371,.61939516,.37664774,.61877731]
.12 golden: [.37661046,.62332833], [.00213060,.37824396,.61962544,.37643459,.61901273]
.12 random: [.37821957,.62170939], [.00219061,.37986325,.61794614,.37805594,.61731852]
.08 uniform: [.37112507,.62886086], [.00225505,.37254671,.62519823,.37109499,.62495034]
.12 uniform N=81 short: [.30553366,.51564484,.17882150,.05429770,.06293422].
For .12 uniform t=T/4, T/2, 3T/4 source energies .09244604,.02720188,.00773060; low rail energies .45604376,.57231385,.60597454. No special golden response. The finite-g reference high/low sums can be below one; never assume no remote bound poles. The predicted weak-coupling split is asymptotic with a prescribed structural identity; not independent material selection.

Final replay (first attempt replace 24 by 8, use all profiles, and 1.15 by 1.6):
~~~python
import numpy as np
from scipy.sparse import diags,block_diag,bmat,csr_matrix,eye
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import quad
from scipy.optimize import brentq
D=1.25; Da=.5; phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(921205)
profiles=[np.ones(4),1/np.arange(1,5),phi**-np.arange(4),rng.uniform(.2,2,4)]
profiles=[a/a.sum() for a in profiles];b=np.array([.5,.2,.4]);b/=b.sum()
def Q(E,cut,a):
 z=complex(E-cut);s=np.sqrt(z)*np.sqrt(z-4);r=(2-z+s)/2
 return (a@(r**abs(np.arange(len(a))[:,None]-np.arange(len(a))[None,:]))@a)/s
def spectral(g,a,b):
 def F(E):return E-D-g*g*E*(Q(E,D,a)+Q(E,Da,b))
 s=(D*a.sum()**2/2)**(2/3)*g**(4/3)
 cen=brentq(lambda E:F(E).real,D-3*s,D-.2*s)
 def weight(c,w):
  def f(t):
   E=c+4*np.sin(t)**2
   return -g*g*E*Q(E,c,w).imag/(np.pi*abs(F(E))**2)*4*np.sin(2*t)
  points=[D,Da+4]+[cen+k*g*g for k in [-100,-10,-1,0,1,10,100]]+[D+s*k for k in [.1,1,10,100]]
  pts=sorted(set([0,np.pi/2]+[np.arcsin(np.sqrt((x-c)/4)) for x in points if c<x<c+4]))
  return sum(quad(f,l,r,epsabs=2e-9,epsrel=2e-8,limit=100)[0] for l,r in zip(pts[:-1],pts[1:]))
 return np.array([weight(D,a),weight(Da,b)])
def run(g,a,b,N,T):
 dim=1+2*N; mid=N//2
 rail=lambda c:diags([-np.ones(N-1),np.full(N,c+2),-np.ones(N-1)],[-1,0,1],format='csr')
 K=block_diag([csr_matrix([[D]]),rail(D),rail(Da)],format='csr')
 ids=np.r_[1+mid+np.arange(len(a)),1+N+mid+np.arange(len(b))];w=g*np.r_[a,b]
 G=csr_matrix((np.r_[w,-w],(np.r_[np.zeros(len(ids),int),ids],np.r_[ids,np.zeros(len(ids),int)])),shape=(dim,dim))
 A=bmat([[None,eye(dim)],[-K,-G]],format='csr');y=np.zeros(2*dim);y[dim]=1
 out=expm_multiply(A,y,start=0,stop=T,num=5,traceA=0)
 rows=[]
 for Y in out:
  q,v=Y[:dim],Y[dim:];dens=v*v+q*(K@q); energies=np.array([dens[0],dens[1:1+N].sum(),dens[1+N:].sum()])
  ext=[]
  for c,cut in [(1,D),(1+N,Da)]:
   x=q[c:c+N];u=v[c:c+N];bond=np.diff(np.r_[0,x,0])**2;local=u*u+cut*x*x+(bond[:-1]+bond[1:])/2;local[0]+=bond[0]/2;local[-1]+=bond[-1]/2
   assert abs(local.sum()-dens[c:c+N].sum())<1e-10
   ext.append(local[abs(np.arange(N)-mid)>30].sum())
  rows.append(np.r_[energies,ext])
 return np.array(rows)
err=0; rows=[]
for g in [.12,.08]:
 T=24/g**2;N=2*int(np.ceil(1.15*T))+1
 for j,a in enumerate(profiles if g==.12 else profiles[:1]):
  target=spectral(g,a,b);r=run(g,a,b,N,T);err=max(err,max(abs(r[:,:3].sum(1)-1)));rows.append((g,j,target.tolist(),r[-1].tolist()))
  print(g,j,'N',N,'T',T,'target',target,'time rows',r,flush=True)
  assert max(abs(r[-1,1:3]-target))<.08
  assert r[-1,0]<.03
short=run(.12,profiles[0],b,81,24/.12**2); print('short',short,flush=True)
print('max ledger',err,'max final spectral difference',max(max(abs(np.array(x[2])-np.array(x[3][1:3]))) for x in rows),flush=True)
assert err<2e-9
~~~

Lab discriminator: release single local velocity impulse into independently calibrated two-rail conservative gyrator device; integrate net energy flux at fixed contacts outside the source and compare two channel fractions as g decreases. Increase observation time as g^-2 and detector/rail length to avoid returns; short reflective termination is a control. Measure bare source/edge detuning separately, do not fit it to the fractions; test detuned and lower-channel node controls in subsequent run. Ideal gapped rails and gyroscopic coupler are selected model, not a claim of natural occurrence.

RESUME HERE: manager audit requested of Kato–Rosenblum use, Abel amplitude, folded density normalization, physical exterior limit and local flux. Next obligation: independently generate shared bare threshold or test a native symmetry that protects it under independent perturbations; derive whether actual energy fractions persist, not another stationary spectral sweep. P1/G1 OPEN. No substantial fundamental discovery or decisive broad falsification. No old gates or protected workflow edits.